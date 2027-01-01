import math,base64,os,numpy as np,cv2
from playwright.sync_api import sync_playwright
W,H=1080,1920
CUBE,CYL,SPH,WEDGE,RBOX=0,1,2,3,4
NMESH=5
def hexc(h):
    if not isinstance(h,str):return np.asarray(h,np.float32)
    h=h.lstrip('#')
    if len(h)==3:h=''.join(c*2 for c in h)
    return np.array([int(h[i:i+2],16)/255 for i in (0,2,4)],np.float32)
def rotX(a):c,s=math.cos(a),math.sin(a);return np.array([[1,0,0],[0,c,-s],[0,s,c]],np.float32)
def rotY(a):c,s=math.cos(a),math.sin(a);return np.array([[c,0,s],[0,1,0],[-s,0,c]],np.float32)
def rotZ(a):c,s=math.cos(a),math.sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1]],np.float32)
def T(p):M=np.eye(4,dtype=np.float32);M[:3,3]=p;return M
def Rm(R):M=np.eye(4,dtype=np.float32);M[:3,:3]=R;return M
def Sc(s):return np.diag(np.array(list(s)+[1],np.float32))
def M4(pos=(0,0,0),R=None,S=(1,1,1)):return T(pos)@(Rm(R) if R is not None else np.eye(4,dtype=np.float32))@Sc(S)
PAT=dict(stripes=1,diag=2,plaid=3,knit=4,knitstripes=5,brick=6,planks=7,tiles=8)   # brick/planks/tiles: col2 = mortar / seam colour
class B:
    def __init__(s):s.rows=[[] for _ in range(NMESH)]
    def _grow(s,k):
        while len(s.rows)<=k:s.rows.append([])
    def addM(s,M,col,mesh=CUBE,tex=0.,texres=8.,emis=0.,fog=1.,face=None,pat=None,col2='#000000'):
        c=hexc(col)
        if mesh>=len(s.rows):s._grow(mesh)
        if face is not None:f=np.array(face,np.float32)
        elif pat is not None:f=np.concatenate([[-float(PAT[pat])],hexc(col2)]).astype(np.float32)
        else:f=np.zeros(4,np.float32)
        s.rows[mesh].append(np.concatenate([M.T.reshape(-1),c,[1.],[tex,texres,emis,fog],f]).astype(np.float32));return s
    def add(s,pos,size,col,R=None,**k):return s.addM(M4(pos,R,size),col,**k)
    def arr(s):
        s._grow(NMESH_NOW()-1);return [np.stack(r).astype(np.float32) if r else np.zeros((0,28),np.float32) for r in s.rows]
    def extend(s,o):
        s._grow(len(o.rows)-1)
        for k in range(len(o.rows)):s.rows[k]+=o.rows[k]
def b64(a):return base64.b64encode(np.ascontiguousarray(a,np.float32).tobytes()).decode() if len(a) else None
def persp(fov,asp,n,f):t=1/math.tan(math.radians(fov)/2);return np.array([[t/asp,0,0,0],[0,t,0,0],[0,0,(f+n)/(n-f),2*f*n/(n-f)],[0,0,-1,0]],np.float32)
def ortho(l,r,b,t,n,f):return np.array([[2/(r-l),0,0,-(r+l)/(r-l)],[0,2/(t-b),0,-(t+b)/(t-b)],[0,0,-2/(f-n),-(f+n)/(f-n)],[0,0,0,1]],np.float32)
def look(eye,tgt,up=(0,1,0)):
    e=np.asarray(eye,np.float32);f=np.asarray(tgt,np.float32)-e;f/=np.linalg.norm(f);r=np.cross(f,up);r/=np.linalg.norm(r);u=np.cross(r,f);M=np.eye(4,dtype=np.float32);M[0,:3]=r;M[1,:3]=u;M[2,:3]=-f;M[:3,3]=-M[:3,:3]@e;return M
def project(VP,p):
    v=VP@np.array([*p,1.],np.float32)
    if v[3]<=0:return None
    return ((v[0]/v[3]*.5+.5)*W,(1-(v[1]/v[3]*.5+.5))*H,v[3])
GFX=dict(ao=float(os.environ.get('BVE_AO','1.6')),aor=float(os.environ.get('BVE_AOR','.55')))   # GFX v2: SSAO strength (0 = off) and radius (m)
CUSTOM=[]      # custom meshes [(V float32 Nx6 pos+normal, I uint32 Mx3)] registered at engine start, mesh ids 5,6,...
def NMESH_NOW():return NMESH+len(CUSTOM)
def add_mesh(V,I):CUSTOM.append((np.ascontiguousarray(V,np.float32),np.ascontiguousarray(I,np.uint32)));return NMESH+len(CUSTOM)-1
ATLAS=[None]   # path of the clothing atlas (4096x4096, 4x4 tiles) set by robloxfit.py before the engine starts
class Engine:
    def __init__(s):
        s.pw=sync_playwright().start();s.b=s.pw.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);s.p=s.b.new_page(viewport={'width':W,'height':H})
        msgs=[];s.p.on('pageerror',lambda e:msgs.append(str(e)));s.p.goto('file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'engine2.html')))
        try:s.p.wait_for_function('window.ready===true',timeout=15000)
        except Exception:raise RuntimeError('engine failed: '+' | '.join(msgs))
        for V_,I_ in CUSTOM:s.p.evaluate('([v,i])=>addMesh(v,i)',[base64.b64encode(V_.tobytes()).decode(),base64.b64encode(I_.tobytes()).decode()])
        if ATLAS[0]:
            with open(ATLAS[0],'rb') as f_:s.p.evaluate('u=>setAtlas(u)','data:image/jpeg;base64,'+base64.b64encode(f_.read()).decode())
    def static(s,arrs):return s.p.evaluate('l=>setStatic(l)',[b64(a) for a in arrs])
    def render(s,dyn,cam,env,q=.93):
        eye,tgt,fov=cam['eye'],cam['tgt'],cam.get('fov',45);V=look(eye,tgt);Pm=persp(fov,W/H,.2,500);VP=Pm@V;s.VP=VP
        L=np.asarray(env['L'],np.float32);L/=np.linalg.norm(L);c=np.asarray(env.get('shc',tgt),np.float32);r=env.get('shr',30.)
        LV=look(c+L*120,c);LP=ortho(-r,r,-r,r,float(env.get('shn',1.)),260)@LV   # env shn: near plane of the sun (120 = the centre), so a ceiling above the action casts no shadow
        o=dict(vp=VP.T.reshape(-1).tolist(),lvp=LP.T.reshape(-1).tolist(),L=L.tolist(),sun=list(env['sun']),sky=list(env['sky']),gnd=list(env['gnd']),fog=list(env['fog']),fogd=env.get('fogd',160.),cam=list(map(float,eye)),amb=env.get('amb',1.),shs=env.get('shs',1.),spec=env.get('spec',.3),
               pl=[float(v) for L_ in env.get('lights',[]) for v in (*L_[0],L_[1])],pc=[float(v) for L_ in env.get('lights',[]) for v in (*L_[2],1.)],
               rim=[float(v) for v in env.get('rim',np.asarray(env['sky'],np.float32)*.10)],wrap=float(env.get('wrap',.22)),top=list(env['top']),mid=list(env['mid']),hor=list(env['hor']),hy=env.get('hy',-.1),sp=list(env.get('sp',(0,.6))),sc=list(env.get('sc',(0,0,0))),sr=env.get('sr',.05),ao=float(env.get('ao',GFX.get('ao',0.))),aor=float(env.get('aor',GFX.get('aor',.55))))
        s.p.evaluate('([d,o])=>frame(d,o)',[[b64(a) for a in dyn],o])
        u,dp=s.p.evaluate('q=>grab(q)',q);a=np.frombuffer(base64.b64decode(u.split(',',1)[1]),np.uint8);img=cv2.cvtColor(cv2.imdecode(a,cv2.IMREAD_COLOR),cv2.COLOR_BGR2RGB)
        d=np.frombuffer(base64.b64decode(dp),np.uint8).reshape(480,270,2).astype(np.float32);depth=(d[...,0]/255+d[...,1]/255/255)*200.;depth=depth[::-1]
        s._last_dep=depth;return img,depth
    def close(s):s.b.close();s.pw.stop()
def dof(img,depth,focus,strength=1.,near=1.):
    """soft focus: blur grows with distance from the focus plane (in metres)"""
    coc=np.clip(np.abs(1/np.maximum(depth,.3)-1/max(focus,.3))*focus*strength*2.2,0,1)
    coc=cv2.GaussianBlur(cv2.resize(coc,(W,H),interpolation=cv2.INTER_LINEAR),(0,0),6)[...,None]
    sm=cv2.resize(img,(W//3,H//3),interpolation=cv2.INTER_AREA);b1=cv2.resize(cv2.GaussianBlur(sm,(0,0),2.2),(W,H),interpolation=cv2.INTER_LINEAR);b2=cv2.resize(cv2.GaussianBlur(sm,(0,0),6),(W,H),interpolation=cv2.INTER_LINEAR)
    a=np.clip(coc*2,0,1);b=np.clip(coc*2-1,0,1)
    out=img*(1-a)+b1*a;out=out*(1-b)+b2*b;return np.clip(out,0,255).astype(np.uint8)
