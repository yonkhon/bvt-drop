"""In this town... The Reflection (horror). python3 film5.py render h01,h02 | sheet | still h05:1.0"""
import sys,os,re,math,subprocess,numpy as np,cv2
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
import sys,os
sys.path.insert(0,os.environ.get('BVE_ENGINE',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','engine')))
from kit3 import *
from words3 import *
FPS=30;FD='/usr/share/fonts/opentype/inter/'
def clamp(x,a=0.,b=1.):return max(a,min(b,x))
def ease(x):x=clamp(x);return x*x*(3-2*x)
def eo(x):x=clamp(x);return 1-(1-x)**3
def lerp(a,b,u):return tuple(float(a_+(b_-a_)*u) for a_,b_ in zip(a,b))
def wp(d):return d/1.2*2*math.pi
def blink(t,seed=0.):return 1. if (t*.29+seed*.413)%1.<.04 else 0.
def shake(t,a,f=1.):return (a*(math.sin(t*23*f)+.6*math.sin(t*37*f+1)),a*(math.sin(t*19*f+2)+.5*math.sin(t*41*f)),0.)
def speaking(t,s,e):return .35+.45*abs(math.sin((t-s)*19)) if s<=t<=e else 0.
def flick(t,amt=1.,seed=0):
    r=np.random.default_rng(int(t*12)+seed*997);v=1.
    if r.random()<.18*amt:v=r.uniform(.25,.7)
    return 1-(1-v)*amt
K0=(BX-.22,0.,.72)
def brush(dy,o,hand,t,speed=18.,amp=1.):
    dy.addM(o[hand]@T((0,-.06,0))@Sc((.035,.26,.035)),'#5BC0EB');dy.addM(o[hand]@T((0,-.2,.04))@Sc((.05,.06,.05)),'#FFFFFF')
def brush_arm(t,speed=18.,amp=1.):return (-2.28+.07*amp*math.sin(t*speed),-.28+.07*amp*math.cos(t*speed))
def kid(dy,t,**kw):return char(dy,K0,math.pi,'me',**kw)
def refl(dy,t,**kw):return mirror_char(dy,K0,math.pi,'me',**kw)
SH=[];FN={}
def shot(name,t0):
    def deco(f):SH.append(dict(name=name,t0=t0));FN[name]=f;return f
    return deco
@shot('h01',0.)
def h01(T_,u,d):
    dy=B()
    for i,(lk,x,z0,v) in enumerate((('n1',-5.6,-8.,1.),('old',5.8,-14.,-.8),('kid',-5.9,-20.,1.2),('pink',6.0,-26.,-1.))):
        char(dy,(x,.16,z0+v*T_),0. if v>0 else math.pi,lk,walk=wp(abs(v)*T_)+i,swing=.8,expr='neutral')
    cam=dict(eye=lerp((0,7.,11.),(0,4.,4.),eo(u/d)),tgt=lerp((0,1.,-14.),(0,1.6,-14.),ease(u/d)),fov=50)
    return dict(dyn=dy,cam=cam,env=DUSK,tone='dusk')
@shot('h02',wt('your',0)-.05)
def h02(T_,u,d):
    dy=B();bath_window(dy,'#BFE6FF',.9);tf=wt("doesn't");w=math.sin(T_*9.)
    kw=math.sin(T_*9.) if T_<tf+.45 else math.sin((tf+.45)*9.)*math.exp(-(T_-tf-.45)*6)
    kid(dy,T_,arms={'r':(-2.7,.25+.3*kw)},expr='smile' if T_<tf+.3 else 'worried',blink=blink(T_,1))
    rw=w if T_<tf else math.sin(tf*9.)
    refl(dy,T_,arms={'r':(-2.7,.25+.3*rw)},expr='smile' if T_<tf else 'neutral',head=(0,0,.18*ease((T_-tf)/.6)),blink=0.)
    k=ease(u/d);cam=dict(eye=lerp((BX+.75,1.85,2.8),(BX+.6,1.8,2.35),k),tgt=(BX-.15,1.45,-1.2),fov=56)
    return dict(dyn=dy,cam=cam,env=DAY_BATH,sheen=True,tone='day')
@shot('h03',wt("everyone's")-.08)
def h03(T_,u,d):
    dy=B();bath_window(dy,'#BFE6FF',.9);S0=(BX+.15,0.,.75);tb=wt('blinked')
    bl=1. if tb<=T_<tb+.16 else 0.;bl2=1. if tb+.45<=T_<tb+.61 else 0.
    A={'r':(-2.95,.1+.05*math.sin(T_*3))}
    char(dy,S0,math.pi,'sis',arms=A,expr='neutral',blink=bl)
    mirror_char(dy,S0,math.pi,'sis',arms=A,expr='neutral',blink=bl2)
    k=ease((T_-(tb-1.))/1.);cam=dict(eye=lerp((BX+1.55,1.72,2.2),(BX+1.25,1.7,1.8),k),tgt=lerp((BX-.25,1.6,-.2),(BX-.15,1.62,-.1),k),fov=50)
    return dict(dyn=dy,cam=cam,env=DAY_BATH,sheen=True,tone='day')
@shot('h04',wt("mum's")-.08)
def h04(T_,u,d):
    dy=B();bath_window(dy,'#FFD9A8',.8);M0=(BX-.3,0.,.72);tl=wt('laughed')
    def laugh(t0):
        q=(T_-t0)/.9
        return (.45+.4*abs(math.sin((T_-t0)*15)),-.28*math.sin(q*math.pi)) if 0<=q<1 else (0.,0.)
    m1,p1=laugh(tl);m2,p2=laugh(tl+.5)
    A={'r':(-2.55,-.45)}
    o=char(dy,M0,math.pi,'mom',arms=A,expr='happy' if m1>0 else 'smile',mouth=m1,head=(0,p1,0),blink=blink(T_,2))
    r=mirror_char(dy,M0,math.pi,'mom',arms=A,expr='happy' if m2>0 else 'smile',mouth=m2,head=(0,p2,0))
    for oo,h in ((o,'r'),(r,'l')):dy.addM(oo[h]@T((0,-.02,.08))@Sc((.09,.2,.04)),'#1C1C22')
    cam=dict(eye=lerp((BX+1.5,1.74,2.2),(BX+1.25,1.72,1.85),ease(u/d)),tgt=(BX-.45,1.6,-.25),fov=50)
    return dict(dyn=dy,cam=cam,env=DAY_BATH,sheen=True,tone='eve')
FAM=[('mom',(DX-.55,-.01,DZ-.85),0.),('sis',(DX+.55,-.01,DZ-.85),0.),('old',(DX+.55,-.01,DZ+.85),math.pi),('me',(DX-.55,-.01,DZ+.85),math.pi)]
@shot('h05',wt('nobody')-.08)
def h05(T_,u,d):
    dy=B();window_dyn(dy,(DX-2.42,1.6,DZ-.6),1.2,1.0,'x','#0E1630',.3)
    for i,(lk,p,yw) in enumerate(FAM):
        ch=.5+.5*math.sin(T_*4+i*1.7)
        char(dy,p,yw,lk,sit=1.,expr='neutral',eyes=math.sin(T_*.9+i*2)*.8,head=(0,.18,0),arms={'l':(-1.25,-.15),'r':(-1.35-.15*ch,.15)},blink=blink(T_,i))
    cam=dict(eye=lerp((DX+2.35,2.3,DZ+.35),(DX+2.0,2.2,DZ+.25),ease(u/d)),tgt=(DX-.2,1.05,DZ),fov=52)
    return dict(dyn=dy,cam=cam,env=DINING(False,flick(T_,.3)),tone='night')
GP=(LX-.8,-.09,LZ-1.35)
@shot('h06',wt('grandpa')-.08)
def h06(T_,u,d):
    dy=B();t1=wt('one')
    up=ease((T_-t1+.1)/.25)
    char(dy,GP,0.,'old',sit=1.,expr='neutral',lean=.12,head=(0,.12,0),arms={'l':(-.8,-.2),'r':(-.8-1.95*up,.12)},blink=blink(T_,3))
    char(dy,(LX-.75,-.54,LZ+.4),math.pi,'me',sit=1.,expr='worried',head=(0,-.2,0),arms={'l':(-1.,-.2),'r':(-1.,.2)})
    cam=dict(eye=lerp((LX+.95,1.55,LZ+1.35),(LX+.7,1.5,LZ+1.05),ease(u/d)),tgt=(LX-.8,1.3,LZ-1.2),fov=50)
    return dict(dyn=dy,cam=cam,env=dict(LIVING,lights=[((LX+.35,1.5,LZ-1.7),5.,tuple(c*flick(T_,.25,3) for c in (1.1,.75,.4))),LIVING['lights'][1]]),tone='lamp')
@shot('h07',wt('if')-.08)
def h07(T_,u,d):
    dy=B();tn=wt('never');sv=T_>tn-.05
    char(dy,GP,0.,'old',sit=1.,expr='angry' if sv else 'neutral',lean=.12+.06*ease((T_-tn)/.4),head=(0,.1,0),arms={'l':(-.8,-.2),'r':(-.8,.15)},blink=0. if sv else blink(T_,3))
    pz=eo((T_-tn)/.15)
    cam=dict(eye=lerp((LX-.42,1.52,LZ+.4),(LX-.52,1.5,LZ+.1),ease(u/d)),tgt=(LX-.8,1.5,LZ-1.3),fov=40-7*pz)
    return dict(dyn=dy,cam=cam,env=dict(LIVING,lights=[((LX+.35,1.5,LZ-1.7),5.,tuple(c*flick(T_,.45,4) for c in (1.1,.75,.4))),LIVING['lights'][1]]),tone='lamp')
@shot('h08',wt('last')-.08)
def h08(T_,u,d):
    dy=B();bath_window(dy,'#0E1630',.35);A={'r':brush_arm(T_)}
    o=kid(dy,T_,arms=A,expr='neutral',blink=blink(T_,5));brush(dy,o,'r',T_)
    r=refl(dy,T_,arms=A,expr='neutral',blink=blink(T_,5));brush(dy,r,'l',T_)
    cam=dict(eye=lerp((BX+.7,1.82,2.4),(BX+.55,1.8,2.0),ease(u/d)),tgt=(BX-.2,1.6,-1.),fov=50)
    return dict(dyn=dy,cam=cam,env=NIGHT_BATH(flick(T_,.15,1)),sheen=True,tone='night')
@shot('h09',wt('stopped')-.3)
def h09(T_,u,d):
    dy=B();bath_window(dy,'#0E1630',.35);ts=wt('stopped')+.05;td=wt("didn't",0)
    A={'r':brush_arm(T_ if T_<ts else ts,18,1.)}
    o=kid(dy,T_,arms=A,expr='neutral' if T_<ts else 'worried');brush(dy,o,'r',T_)
    r=refl(dy,T_,arms={'r':brush_arm(T_,18 if T_<td else 9,1. if T_<td else 1.6)},expr='neutral' if T_<td else 'smile',head=(0,0,.12*ease((T_-td)/.5)));brush(dy,r,'l',T_)
    pz=eo((T_-td)/.18)
    cam=dict(eye=lerp((BX+.5,1.8,1.8),(BX+.4,1.78,1.6),ease(u/d)),tgt=(BX-.22,1.62,-.9),fov=48-9*pz)
    return dict(dyn=dy,cam=cam,env=NIGHT_BATH(flick(T_,.15,1)),sheen=True,tone='night')
@shot('h10',wt('kept')-.3)
def h10(T_,u,d):
    dy=B();bath_window(dy,'#0E1630',.35)
    r=refl(dy,T_,arms={'r':brush_arm(T_,4.,2.2)},expr='smile',head=(0,-.04,.15+.15*ease(u/d)),eyes=0.);brush(dy,r,'l',T_)
    k=ease(u/d);cam=dict(eye=lerp((K0[0],1.74,.95),(K0[0],1.74,.62),k),tgt=(K0[0],1.7,-.72),fov=38-6*k)
    return dict(dyn=dy,cam=cam,env=NIGHT_BATH(flick(T_,.12,2)),sheen=True,tone='night')
@shot('h11',wt('five')-.08)
def h11(T_,u,d):
    dy=B();bath_window(dy,'#0E1630',.35)
    o=kid(dy,T_,expr='worried',head=(0,-.03,0),eyes=0.)
    for k in range(2):
        q=((T_*.55+k*.5)%1.);dy.addM(o['head']@T((.17-k*.34,.36-q*.3,.2))@Sc((.03,.045,.03)),'#BFE6FF',mesh=SPH,emis=.5)
    k_=ease(u/d);cam=dict(eye=lerp((K0[0]+.1,1.74,-1.15),(K0[0]+.06,1.73,-.75),k_),tgt=(K0[0],1.7,1.),fov=40)
    t5=wt('five');t10=wt('ten');clk='11:42 PM' if T_<t5 else ('11:47 PM' if T_<t10 else '11:52 PM')
    return dict(dyn=dy,cam=cam,env=NIGHT_BATH(flick(T_,.1,2)),tone='night',clock=(clk,t5,t10))
@shot('h12',wt('then')-.08)
def h12(T_,u,d):
    dy=B();bath_window(dy,'#0E1630',.35);tl=wt('looked')
    ey=-.9 if T_>MAX_T0+.15 else 0.;turn=ease((T_-tl)/.18)
    kid(dy,T_,expr='worried',eyes=ey,head=(-1.3*turn,0,0))
    refl(dy,T_,expr='smile',head=(0,-.04,.28),eyes=0.)
    sh=shake(T_,.006*turn)
    cam=dict(eye=lerp((BX+.62,1.8,2.15),(BX+.5,1.78,1.85),ease(u/d)),tgt=(BX-.2+sh[0],1.6+sh[1],-1.),fov=50)
    return dict(dyn=dy,cam=cam,env=NIGHT_BATH(flick(T_,.2,1)),sheen=True,tone='night')
@shot('h13',wt('when')-.08)
def h13(T_,u,d):
    dy=B();bath_window(dy,'#0E1630',.35);tb=wt('turned');tn=wt('no')
    back=ease((T_-tb)/.3)
    kid(dy,T_,expr='shock',head=(-1.3*(1-back),0,0))
    k=ease(u/d);pz=eo((T_-tn)/.2)
    cam=dict(eye=lerp((BX+.55,1.8,2.1),(BX+.22,1.76,1.25),k),tgt=(BX-.25,1.62,-1.),fov=50-10*pz)
    return dict(dyn=dy,cam=cam,env=NIGHT_BATH(flick(T_,.55,7)),sheen=True,tone='night')
@shot('h14',wt('ran')-.25)
def h14(T_,u,d):
    dy=B();z=SZ_+2.7-4.9*clamp(u/(d*.95));y=stair_y(z) if z<SZ_+1.76 else 2.6
    char(dy,(SX_,y,z),math.pi,'me',walk=wp((SZ_+2.7-z)*1.3),swing=1.35,lean=.18,expr='shock',head=(0,-.1,0))
    sh=shake(T_,.035)
    cam=dict(eye=(SX_+.35+sh[0],1.2+sh[1],SZ_-3.5),tgt=(SX_+sh[0]*.5,y+1.4,z),fov=54)
    return dict(dyn=dy,cam=cam,env=STAIRS,tone='night')
DINE_CAM=(DX+2.35,1.95,DZ+2.35)
def dine_morning(dy,T_,imp_head=0.,imp_expr='neutral'):
    window_dyn(dy,(DX-2.42,1.6,DZ-.6),1.2,1.0,'x','#FFF2D6',1.1)
    m=speaking(T_,MORN_T0,MORN_T0+1.0)
    char(dy,(DX-.55,-.01,DZ-.85),0.,'mom',sit=1.,expr='happy',mouth=m,head=(0,.05,0),arms={'l':(-1.2,-.1),'r':(-1.2,.1)})
    char(dy,(DX-.55,-.01,DZ+.85),math.pi,'me',sit=1.,expr=imp_expr,head=(imp_head,0,0),arms={'l':(-1.2,-.1),'r':(-1.2,.1)})
@shot('h15',wt('mum',1)-.08)
def h15(T_,u,d):
    dy=B();dine_morning(dy,T_)
    cam=dict(eye=lerp(DINE_CAM,(DX+2.2,1.9,DZ+2.15),ease(u/d)),tgt=(DX-.5,1.35,DZ-.6),fov=46)
    return dict(dyn=dy,cam=cam,env=DINING(True),tone='morning')
@shot('h16',wt('to')-.15)
def h16(T_,u,d):
    dy=B();tm=wt('my',3);ht=ease((u-.35)/1.5)
    dine_morning(dy,T_,imp_head=-2.05*ht,imp_expr='smile' if ht>.6 else 'neutral')
    pan=ease(u/.8);pz=eo((T_-tm)/.15)
    cam=dict(eye=lerp((DX+2.2,1.9,DZ+2.15),(DX+1.6,1.75,DZ+2.0),ease(u/d)),tgt=lerp((DX-.5,1.35,DZ-.6),(DX-.55,1.55,DZ+.85),pan),fov=46-14*pz)
    return dict(dyn=dy,cam=cam,env=DINING(True),tone='morning')
@shot('h17',VEND+.55)
def h17(T_,u,d):return dict(card=True)
for i,s in enumerate(SH):s['t1']=SH[i+1]['t0'] if i+1<len(SH) else TOTAL
# ---------------------------------------------------------------- 2D
@lru_cache(maxsize=None)
def F(p,s):return ImageFont.truetype(p,s)
def pil2np(im):
    a=np.array(im.convert('RGBA')).astype(np.float32);a[...,:3]*=a[...,3:]/255;return np.clip(a,0,255).astype(np.uint8)
def blit(dst,s,cx,cy,op=1.):
    h,w=s.shape[:2];x0=int(round(cx-w/2));y0=int(round(cy-h/2));X0,Y0=max(x0,0),max(y0,0);X1,Y1=min(x0+w,dst.shape[1]),min(y0+h,dst.shape[0])
    if X1<=X0 or Y1<=Y0 or op<=0:return dst
    S=s[Y0-y0:Y1-y0,X0-x0:X1-x0]
    if op<1:S=(S.astype(np.float32)*op).astype(np.uint8)
    D=dst[Y0:Y1,X0:X1];ia=(255-S[...,3:]).astype(np.uint16);dst[Y0:Y1,X0:X1]=np.minimum(S[...,:3]+(D.astype(np.uint16)*ia+127)//255,255).astype(np.uint8);return dst
HL={'reflection','doesn\'t','never','look','away','first','didn\'t','staring','empty','me','my','blinked','laughed','stopped','boy'}
CW=[dict(t=re.sub(r'^\.+','',w).strip(','),s=g(s),e=g(e)) for w,s,e in N]
for i,c in enumerate(CW):c['e2']=min(CW[i+1]['s'] if i+1<len(CW) else 1e9,c['e']+.35)
@lru_cache(maxsize=512)
def cap_img(word,hl):
    f=F(FD+'InterDisplay-Black.otf',92);sw=10;pad=sw+14;bb_=f.getbbox(word,stroke_width=sw)
    im=Image.new('RGBA',(bb_[2]-bb_[0]+2*pad,bb_[3]-bb_[1]+2*pad+8),(0,0,0,0));d=ImageDraw.Draw(im)
    d.text((pad-bb_[0],pad-bb_[1]+7),word,font=f,fill=(0,0,0,160),stroke_width=sw,stroke_fill=(0,0,0,160))
    d.text((pad-bb_[0],pad-bb_[1]),word,font=f,fill=(240,38,38,255) if hl else (255,255,255,255),stroke_width=sw,stroke_fill=(0,0,0,255));return pil2np(im)
def captions(fr,T_):
    for c in CW:
        if c['s']-.02<=T_<c['e2']:
            hl=key(c['t']) in HL;im=cap_img(c['t'],hl);z=1+.16*math.exp(-(T_-c['s'])*28) if T_>=c['s'] else 1.16
            if abs(z-1)>.01:im=cv2.resize(im,None,fx=z,fy=z,interpolation=cv2.INTER_LINEAR)
            blit(fr,im,540,1300);return
@lru_cache(maxsize=16)
def clock_img(txt):
    f=F(FD+'InterDisplay-Black.otf',64);im=Image.new('RGBA',(520,130),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rounded_rectangle([10,10,510,120],22,fill=(10,10,14,210));d.text((260,66),txt,font=f,fill=(255,52,52,255),anchor='mm');return pil2np(im)
@lru_cache(maxsize=None)
def card_img(txt,sz):
    f=F(FD+'InterDisplay-Black.otf',sz);bb_=f.getbbox(txt,stroke_width=0);im=Image.new('RGBA',(bb_[2]-bb_[0]+40,bb_[3]-bb_[1]+40),(0,0,0,0))
    ImageDraw.Draw(im).text((20-bb_[0],20-bb_[1]),txt,font=f,fill=(255,255,255,255));return pil2np(im)
def end_card(T_,u):
    fr=np.zeros((H,W,3),np.uint8);r=np.random.default_rng(int(T_*30));a=eo(u/.25)
    im=card_img('PART 2?',190);gl=r.random()<.22;dx=int(r.integers(-18,18)) if gl else 0
    if gl:
        for off,t in ((-14,(1,0,0)),(14,(0,1,1))):
            t_=im.copy();t_[...,:3]=(t_[...,:3]*np.array(t)).astype(np.uint8);blit(fr,t_,540+off+dx,900,.7*a)
    blit(fr,im,540+dx,900,a)
    if u>.6:blit(fr,card_img('follow so you don\'t miss it',54),540,1080,clamp((u-.6)/.3)*.85)
    n=r.normal(0,7,(H//4,W//4,1)).astype(np.float32);fr=np.clip(fr.astype(np.float32)+cv2.resize(n,(W,H))[...,None],0,255).astype(np.uint8)
    return fr
def sheen(img,VP,eye,depth,a=.12):
    pts=[project(VP,(x,y,0.)) for x,y in ((MIR['x0'],MIR['y0']),(MIR['x1'],MIR['y0']),(MIR['x1'],MIR['y1']),(MIR['x0'],MIR['y1']))]
    if eye[2]<=0 or any(p is None or p[2]<=0 for p in pts):return img
    P=np.array([[p[0],p[1]] for p in pts],np.int32);m=np.zeros(img.shape[:2],np.uint8);cv2.fillPoly(m,[P],255)
    # only where the surface seen is behind the glass (depth beyond the mirror plane)
    h,w=depth.shape;iv=np.linalg.inv(VP);ys,xs=np.mgrid[0:h,0:w].astype(np.float32);nx=(xs+.5)/w*2-1;ny=1-(ys+.5)/h*2
    pn=np.stack([nx,ny,np.ones_like(nx),np.ones_like(nx)],-1)@iv.T;pw=pn[...,:3]/pn[...,3:];dvec=pw-np.array(eye,np.float32)
    t=(0.-eye[2])/np.where(np.abs(dvec[...,2])<1e-6,1e-6,dvec[...,2]);dist=t*np.linalg.norm(dvec,axis=-1)
    behind=(depth>dist+.03)&(t>0);bm=cv2.resize(behind.astype(np.uint8)*255,(img.shape[1],img.shape[0]),interpolation=cv2.INTER_LINEAR)
    mm=(m>0)&(bm>127)
    ov=img.astype(np.float32)*(1-a)+np.array([200,215,225],np.float32)*a
    yy,xx=np.mgrid[0:img.shape[0],0:img.shape[1]];c=P.mean(0);dd=((xx-c[0])*.6+(yy-c[1])*.8)
    ov+=255*(np.exp(-((dd+120)/40.)**2)*.09+np.exp(-((dd+40)/16.)**2)*.05)[...,None]
    out=img.copy();out[mm]=np.clip(ov[mm],0,255).astype(np.uint8);return out
yy_,xx_=np.mgrid[0:H,0:W];VIG=(255*(1-.5*np.clip(((xx_-W/2)/(W*.7))**2+((yy_-H/2)/(H*.66))**2,0,1)**1.3)).astype(np.uint16)[...,None];del yy_,xx_
GR=[np.random.default_rng(k).normal(0,2.4,(H,W,1)).astype(np.int16) for k in range(4)]
TONE=dict(day=((1.,1.,1.02),.9),eve=((1.04,.98,.95),.85),night=((.9,.98,1.1),.7),lamp=((1.06,.97,.86),.8),dusk=((1.,.95,1.05),.85),morning=((1.08,1.0,.88),.92))
def hgrade(fr,i,tone):
    tint,sat=TONE.get(tone,((1,1,1),1.));f=fr.astype(np.float32);gy=f.mean(-1,keepdims=True);f=gy+(f-gy)*sat;f*=np.array(tint,np.float32)
    f=np.clip(f,0,255).astype(np.uint16);f=((f*VIG)>>8).astype(np.int16)+GR[(i//2)%4];return np.clip(f,0,255).astype(np.uint8)
def frame(e,s,T_,i):
    u=T_-s['t0'];d=s['t1']-s['t0'];o=FN[s['name']](T_,u,d)
    if o.get('card'):return end_card(T_,u)
    img,dep=e.render(o['dyn'].arr(),o['cam'],o['env'])
    if o.get('sheen'):img=sheen(img,e.VP,o['cam']['eye'],dep)
    fr=hgrade(img,i,o.get('tone','day'))
    if 'clock' in o:
        txt,t5,t10=o['clock'];z=1+.25*max(math.exp(-max(0,T_-t5)*10) if T_>=t5 else 0,math.exp(-max(0,T_-t10)*10) if T_>=t10 else 0)
        im=clock_img(txt);im=cv2.resize(im,None,fx=z,fy=z) if z>1.01 else im;blit(fr,im,540,260)
    if u<3/FPS and s['name']!='h01':
        z=1.03-.03*(u*FPS/3);fr=cv2.resize(fr,None,fx=z,fy=z,interpolation=cv2.INTER_LINEAR);oy=(fr.shape[0]-H)//2;ox=(fr.shape[1]-W)//2;fr=np.ascontiguousarray(fr[oy:oy+H,ox:ox+W])
    captions(fr,T_)
    if T_<.3:fr=(fr.astype(np.float32)*clamp(T_/.3)).astype(np.uint8)
    return fr
_E=None
def engine():
    global _E
    if _E is None:
        st,_=sets();_E=Engine();_E.static(st.arr())
    return _E
def run(mode,args):
    if mode=='sheet':
        e=engine();outs=[]
        for s in SH:
            T_=s['t0']+(s['t1']-s['t0'])*.65;fr=frame(e,s,T_,0)
            cv2.putText(fr,f"{s['name']} {T_:.2f}",(30,90),cv2.FONT_HERSHEY_SIMPLEX,2.4,(255,0,255),5);outs.append(cv2.resize(fr,(270,480),interpolation=cv2.INTER_AREA))
        while len(outs)%9:outs.append(np.zeros_like(outs[0]))
        cv2.imwrite('sheet.jpg',cv2.cvtColor(np.vstack([np.hstack(outs[k:k+9]) for k in range(0,len(outs),9)]),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,85]);e.close();return
    if mode=='still':
        e=engine()
        for a in args[0].split(','):
            nm,uu=a.split(':');s=[x for x in SH if x['name']==nm][0];T_=s['t0']+float(uu);fr=frame(e,s,T_,0);cv2.imwrite(f'still_{nm}_{float(uu):.2f}.jpg',cv2.cvtColor(fr,cv2.COLOR_RGB2BGR))
        e.close();return
    if mode=='render':
        names=args[0].split(',');need=[s for s in SH if s['name'] in names];os.makedirs('scenes',exist_ok=True)
        e=engine() if any(s['name']!='h17' for s in need) else None
        for s in need:
            f0=int(round(s['t0']*FPS));f1=int(round(s['t1']*FPS));tmp=f"scenes/{s['name']}.tmp.mp4"
            p=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-g','60',tmp],stdin=subprocess.PIPE)
            for fi in range(f0,f1):p.stdin.write(frame(e,s,fi/FPS,fi).tobytes())
            p.stdin.close()
            if p.wait()==0:os.replace(tmp,f"scenes/{s['name']}.mp4");print(s['name'],f1-f0,'frames',flush=True)
        if e:e.close()
if __name__=='__main__':run(sys.argv[1],sys.argv[2:])
