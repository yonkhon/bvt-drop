"""In this town... (number of people who love you). Coded Roblox-style short. python3 film4.py render s01,s02 | sheet | still s05:1.2"""
import sys,os,re,math,subprocess,numpy as np,cv2
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import sys,os
sys.path.insert(0,os.environ.get('BVE_ENGINE',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','engine')))
from eng2 import *
from kit2 import *
from words2 import *
DOFK=0.   # depth-of-field strength (v1 was 1.0: too blurry)
FPS=30;X=HOUSE_X;SX=SCHOOL_X;K=11.
FD='/usr/share/fonts/opentype/inter/'
def clamp(x,a=0.,b=1.):return max(a,min(b,x))
def ease(x):x=clamp(x);return x*x*(3-2*x)
def eo(x):x=clamp(x);return 1-(1-x)**3
def lerp(a,b,u):return tuple(float(a_+(b_-a_)*u) for a_,b_ in zip(a,b))
def spring(u,k=9.,w=16.):return 0. if u<0 else 1-math.exp(-u*k)*math.cos(u*w)
def blink(t,seed=0.):return 1. if (t*.29+seed*.413)%1.<.04 else 0.
def wp(d):return d/1.2*2*math.pi           # walk phase from distance
def b(word,n=0,off=-.08):
    m=[w for w in N if w[0].strip('.,!?').lower()==word.lower()];return g(m[n][1])+off
def be(word,n=0,off=0.):
    m=[w for w in N if w[0].strip('.,!?').lower()==word.lower()];return g(m[n][2])+off
def ss(word,n=0,off=-.08):
    """start of the sentence that holds the nth occurrence of word"""
    ix=[i for i,w in enumerate(N) if w[0].strip('.,!?').lower()==word.lower()][n]
    while ix>0 and not re.search(r'[.?!]$|\.\.\.$|…$',N[ix-1][0]):ix-=1
    return g(N[ix][1])+off
def speaking(t,words):
    """mouth opening while inside any of the given (start,end) word spans"""
    for s,e in words:
        if s<=t<=e:return .35+.45*abs(math.sin((t-s)*19))
    return 0.
def span(w0,n0,w1,n1):
    a=[w for w in N if w[0].strip('.,!?').lower()==w0.lower()][n0];c=[w for w in N if w[0].strip('.,!?').lower()==w1.lower()][n1]
    i0=N.index(a);i1=N.index(c);return [(g(s),g(e)) for _,s,e in N[i0:i1+1]]
# ---------------------------------------------------------------- environments
DAY=dict(SUNNY)
GOLD=dict(SUNNY,L=(-.55,.38,-.55),sun=(1.3,.92,.62),amb=.62,sky=(.72,.62,.68),gnd=(.5,.42,.3),fog=(1.,.8,.62),fogd=200.,top=(.32,.42,.82),mid=(.98,.68,.52),hor=(1.,.82,.58),sp=(.25,.62),sc=(1.,.6,.3),sr=.07)
def indoor(lights,amb=1.,sun=(.55,.52,.48),sky=(.92,.93,1.),gnd=(.62,.56,.5)):
    return dict(SUNNY_IN,amb=amb,sun=sun,sky=sky,gnd=gnd,lights=lights)
BED_SAD=indoor([((X-1.,2.2,-2.3),6.,(.25,.32,.5)),((X+1.,2.9,1.),7.,(.25,.24,.22))],amb=.72,sun=(.3,.33,.42),sky=(.62,.68,.85),gnd=(.4,.38,.4))
BED_DAY=indoor([((X,2.9,0),7.,(.45,.42,.35))],amb=.95)
HALL=lambda flame=(X+3.6,1.3,1.6),f=1.:indoor([((X+5,3.,1.),6.,(.55,.45,.3)),((X+5,3.,5.),6.,(.5,.42,.3)),(flame,2.6,(.9*f,.55*f,.22*f))],amb=.85,sun=(.45,.4,.34))
KITCH=indoor([((X,3.,K),8.,(.55,.5,.4)),((X,2.,K+2.5),6.,(.5,.45,.3))],amb=1.05,sun=(.7,.64,.52))
CLASS=indoor([((SX,3.2,0),9.,(.45,.45,.42))],amb=1.0,sun=(.62,.6,.55))
# ---------------------------------------------------------------- props
def cake(bb,p,flame=True,t=0.,scale=1.):
    x,y,z=p;s=scale
    bb.add((x,y+.015*s,z),(.8*s,.03*s,.8*s),'#FFFFFF',mesh=CYL)
    bb.add((x,y+.15*s,z),(.6*s,.24*s,.6*s),'#F7A8C4',mesh=CYL);bb.add((x,y+.285*s,z),(.62*s,.05*s,.62*s),'#FFF6EE',mesh=CYL)
    for k in range(8):
        a=k/8*2*math.pi;bb.add((x+math.sin(a)*.3*s,y+.24*s,z+math.cos(a)*.3*s),(.07*s,.1*s,.07*s),'#FFF6EE',mesh=SPH)
    r=np.random.default_rng(3)
    for k in range(14):
        a=r.uniform(0,2*math.pi);rr=r.uniform(0,.25);bb.add((x+math.sin(a)*rr*s,y+.315*s,z+math.cos(a)*rr*s),(.03*s,.015*s,.03*s),['#5BC0EB','#F2C94C','#E05A5A','#7BD389'][k%4])
    bb.add((x,y+.39*s,z),(.035*s,.16*s,.035*s),'#8EC5FF',mesh=CYL)
    if flame:
        fl=1+.12*math.sin(t*23)+.06*math.sin(t*37);bb.add((x,y+.5*s,z),(.05*s,.1*s*fl,.05*s),'#FFB84C',mesh=SPH,emis=3.);bb.add((x,y+.49*s,z),(.025*s,.05*s,.025*s),'#FFF4C2',mesh=SPH,emis=4.)
def note_card(bb,M):
    bb.addM(M@Sc((.2,.012,.14)),'#FFFDF4');bb.addM(M@T((0,.008,0))@Sc((.07,.004,.05)),'#E86A9A')
def door(bb,ang):
    H_=T((X+3.,0,1.0))@Rm(rotY(-ang))
    bb.addM(H_@T((0,1.13,.625))@Sc((.07,2.25,1.25)),'#FFFFFF');bb.addM(H_@T((0,1.13,.625))@Sc((.075,1.9,.95)),'#F3F1EC')
    for sx in (-.06,.06):bb.addM(H_@T((sx,1.05,1.1))@Sc((.08,.08,.08)),'#F2C94C',mesh=SPH)
def bunting(bb,x0,x1,z,y=2.75,n=9):
    for k in range(n):
        u=(k+.5)/n;x=x0+(x1-x0)*u;sag=math.sin(u*math.pi)*.18
        bb.addM(T((x,y-sag-.1,z))@Rm(rotZ(math.pi))@Rm(rotY(math.pi/2))@Sc((.02,.22,.2)),['#E05A5A','#F2C94C','#5BC0EB','#7BD389'][k%4],mesh=WEDGE)
def mailbox(bb,p):
    x,y,z=p;bb.add((x,y+.5,z),(.1,1.,.1),'#8A5A3B');bb.add((x,y+1.08,z),(.34,.3,.5),'#2E5FAF');bb.add((x,y+1.23,z),(.34,.06,.5),'#2E5FAF',mesh=CYL);bb.add((x+.19,y+1.18,z+.12),(.03,.22,.06),'#E23B3B')
def tears(bb,o,t,seed=0.):
    hd=o['head']
    for side in (-1,1):
        u=((t*.9+seed+(.5 if side>0 else 0))%1.)
        p=hd@np.array([side*.1,.2-u*.22,.235,1.],np.float32);bb.add(tuple(p[:3]),(.035,.05,.035),'#9FD8FF',mesh=SPH,emis=.6)
def top(o,h=.97):return tuple((o['head'][:3,3]+np.array([0,h,0],np.float32)).tolist())
# ---------------------------------------------------------------- shots
SH=[];FN={}
def shot(name,t0):
    def deco(f):SH.append(dict(name=name,t0=t0));FN[name]=f;return f
    return deco
def N_(txt,p,k='y',pop=-9.,op=1.,fx=None,sz=1.):return dict(t=txt,p=p,k=k,pop=pop,op=op,fx=fx,sz=sz)
_W=[('k1',-1.3,1.25),('old',1.6,-.9),('n2',-2.6,1.05),('pink',.4,-1.15),('kid',2.7,1.4),('n1',-.6,-1.2),('k2',-3.3,1.2),('teacher',2.2,-1.0),('k3',-1.9,1.3),('mom',3.4,-1.1),('n1',-3.6,1.1),('kid',.9,-1.3),('pink',-1.0,1.0),('old',2.9,-.95)]
WALK=[(lk,x,-2.5-2.3*i-2*v,v) for i,(lk,x,v) in enumerate(_W)]
WNUM=['23','64','8','17','31','12','45','19','27','52','36','9','14','71']
def walkers(bb,T_,skip=(),dz=0.):
    out=[]
    for i,(lk,x,z0,v) in enumerate(WALK):
        if i in skip:continue
        z=z0+dz+v*T_;o=char(bb,(x,.02,z),yaw=0. if v>0 else math.pi,look=lk,walk=wp(abs(v)*T_)+i,swing=.8,expr='smile' if i%3 else 'happy',blink=blink(T_,i));out.append((i,o))
    return out
@shot('s01',0.)
def s01(T_,u,d):
    bb=B();ws=walkers(bb,T_)
    k=ease(u/d);cam=dict(eye=lerp((0,6.,7.),(0,2.6,3.),eo(u/d*1.05)),tgt=lerp((0,.8,-12.),(0,1.8,-12.),k),fov=50)
    tp=b('number',0,.1)
    nums=[N_(WNUM[i],top(o),pop=tp+.06*j) for j,(i,o) in enumerate(ws)]
    return dict(dyn=bb,cam=cam,env=DAY,foc=12.,ds=.35,nums=nums)
@shot('s02',ss('says'))
def s02(T_,u,d):
    bb=B();zc=-3.+1.05*u
    o1=char(bb,(5.55,.16,zc),0.,'n1',walk=wp(1.05*u),swing=.7,arms={'r':(-.12,.2)},expr='happy',blink=blink(T_,1))
    o2=char(bb,(6.25,.16,zc+.05),0.,'n2',walk=wp(1.05*u)+math.pi,swing=.7,arms={'l':(-.12,.2)},expr='happy',blink=blink(T_,2))
    ws=walkers(bb,T_,skip=(2,3),dz=-14.)
    cam=dict(eye=(5.1,1.75,zc+5.3-.3*u),tgt=(5.9,1.85,zc),fov=48)
    nums=[N_('27',top(o1),pop=-9),N_('33',top(o2),pop=-9)]+[N_(WNUM[i],top(o),op=.85) for i,o in ws]
    p=((np.array(top(o1,.55))+np.array(top(o2,.55)))/2).tolist()
    return dict(dyn=bb,cam=cam,env=DAY,foc=3.6,ds=1.,nums=nums,fx=[('hearts',p,b('love',0))])
@shot('s03',ss("sister's"))
def s03(T_,u,d):
    bb=B();w=math.sin(u*10.)
    o=char(bb,(-9.3,0.,-20.),math.pi/2-.3,'sis',arms={'r':(-2.75,.25+.25*w)},expr='happy',head=(-.12,-.05,.06*w),blink=blink(T_,3))
    cam=dict(eye=lerp((-4.6,1.95,-17.9),(-5.0,1.92,-18.2),ease(u/d)),tgt=(-9.3,1.85,-20.),fov=46)
    return dict(dyn=bb,cam=cam,env=dict(DAY,shc=(-9,0,-20)),foc=4.2,ds=1.,nums=[N_('41',top(o),pop=b('forty-one',0,.05),fx='big')])
@shot('s04',ss('mailman'))
def s04(T_,u,d):
    bb=B();mailbox(bb,(7.35,.16,-30.6));w=math.sin(u*9.)
    o=char(bb,(6.25,.16,-29.9),-math.pi/2+.4,'mail',arms={'l':(-2.7,.25+.25*w),'r':(-.5,.0)},expr='smile',blink=blink(T_,4))
    bb.addM(o['root']@T((.3,.85,.12))@Sc((.16,.4,.42)),'#7A4A2B')
    bb.addM(o['r']@T((0,-.05,.12))@Rm(rotX(1.2))@Sc((.22,.015,.14)),'#FFFDF4')
    cam=dict(eye=lerp((2.0,1.9,-27.4),(2.3,1.88,-27.7),ease(u/d)),tgt=(6.3,1.9,-30.1),fov=44)
    return dict(dyn=bb,cam=cam,env=dict(DAY,shc=(6,0,-30)),foc=3.4,ds=1.,nums=[N_('12',top(o),pop=b('twelve',0,.05))])
@shot('s05',ss('mine',0,-.12))
def s05(T_,u,d):
    bb=B();tz=b('zero',0,.0)
    sad=T_>tz
    o=char(bb,(5.3,.16,-50.),-math.pi/2+.45,'me',expr='sad' if sad else 'worried',head=(0,.2 if sad else .05,0),blink=blink(T_,5))
    for i,(lk,z0,v) in enumerate((('k2',-44.,-1.1),('pink',-57.,1.0),('n1',-41.,-1.2))):
        z=z0+v*u;oo=char(bb,(7.0,.16,z),0. if v>0 else math.pi,lk,walk=wp(abs(v)*u)+i,swing=.8,expr='smile')
    pz=eo((T_-tz)/.25)
    cam=dict(eye=lerp((1.9,1.98,-48.2),(2.2,1.96,-48.45),ease(u/d)),tgt=(5.3,2.05,-50.),fov=42-6*pz)
    return dict(dyn=bb,cam=cam,env=dict(DAY,shc=(5,0,-50)),foc=2.7,ds=1.2,nums=[N_('0',top(o),k='grey',pop=tz,fx='zero')])
KIDS=[('k1',(SX-1.2,2.5),'15'),('k2',(SX+1.2,4.25),'22'),('k3',(SX-1.25,4.25),'9'),('pink',(SX+2.4,4.4),'31'),('kid',(SX-2.45,4.4),'18')]
@shot('s06',ss('kids'))
def s06(T_,u,d):
    bb=B();hp=(SX,1.9,3.55)
    me=char(bb,(SX,0.,3.55),math.pi,'me',sit=1.,expr='sad',head=(0,.38,0),arms={'l':(-1.25,-.15),'r':(-1.25,.15)},blink=blink(T_,6))
    nums=[N_('0',top(me),k='grey')]
    for i,(lk,(x,z),n) in enumerate(KIDS):
        yaw=math.atan2(hp[0]-x,hp[2]-z);laugh=.5+.5*math.sin(u*14+i)
        o=char(bb,(x,0.,z),yaw,lk,arms={'r':(-2.05+.08*math.sin(u*12+i),0.)},expr='happy',mouth=laugh*.8,jump=.03*abs(math.sin(u*9+i)),head=(0,-.1,0),blink=blink(T_,i))
        nums.append(N_(n,top(o),op=.95))
    cam=dict(eye=lerp((SX+2.2,3.0,-.5),(SX+1.95,2.9,-.1),ease(u/d)),tgt=(SX-.35,1.55,3.6),fov=52)
    return dict(dyn=bb,cam=cam,env=CLASS,foc=4.6,ds=.8,nums=nums)
@shot('s07',ss('stopped',0))
def s07(T_,u,d):
    bb=B()
    me=char(bb,(SX+2.4,0.,1.55),math.pi,'me',sit=1.,expr='sad',head=(.15,.3,0),arms={'l':(-1.25,-.15),'r':(-1.25,.15)},blink=blink(T_,7))
    nums=[N_('0',top(me),k='grey')]
    c=(SX-.6,-3.25)
    for i,(lk,_,n) in enumerate(KIDS[:4]):
        a=i/4*2*math.pi+.4;x=c[0]+math.sin(a)*.85;z=c[1]+math.cos(a)*.85
        o=char(bb,(x,0.,z),math.atan2(c[0]-x,c[1]-z),lk,expr='happy',mouth=(.5+.5*math.sin(u*11+i*2))*.6 if i%2 else 0.,arms={'r':(-.6-.3*math.sin(u*6+i),.1)},blink=blink(T_,i+2))
        nums.append(N_(n,top(o),op=.9))
    cam=dict(eye=lerp((SX+3.55,2.35,4.6),(SX+3.4,2.3,4.3),ease(u/d)),tgt=(SX+.9,1.45,-1.6),fov=46)
    return dict(dyn=bb,cam=cam,env=CLASS,foc=3.3,ds=1.1,nums=nums)
@shot('s08',be('them',0,.04))
def s08(T_,u,d):
    bb=B();br=.02*math.sin(u*2.2)
    me=char(bb,(X-1.1,.33,-1.4),math.pi/2,'me',sit=1.,expr='sad',head=(0,.4+br,0),lean=.12,arms={'l':(-.9,-.1),'r':(-.9,.1)},blink=blink(T_,8))
    door(bb,0.)
    cam=dict(eye=lerp((X+2.55,2.8,2.6),(X+2.3,2.65,2.25),ease(u/d)),tgt=(X-1.0,.95,-1.35),fov=50)
    return dict(dyn=bb,cam=cam,env=BED_SAD,foc=4.6,ds=.7,nums=[N_('0',top(me),k='grey')])
@shot('s09',ss('birthday'))
def s09(T_,u,d):
    bb=B();door(bb,0.);bunting(bb,X+3.2,X+6.8,.2)
    tk=b('knocked',0,.0);kn=0.
    for k in range(3):
        q=(T_-tk-k*.17)/.14
        if 0<=q<1:kn=math.sin(q*math.pi)
    o=char(bb,(X+3.95,0.,1.65),-math.pi/2,'sis',arms={'l':(-1.45,-.35),'r':(-1.75+.35*kn if T_>tk-.25 else -.2,-.05)},expr='smile',head=(.1,0,0),blink=blink(T_,9))
    cp=(o['root']@np.array([-.12,.98,.56,1.],np.float32))[:3];hp=cp;cake(bb,tuple(cp.tolist()),t=T_,scale=.85)
    cam=dict(eye=lerp((X+3.3,1.9,5.0),(X+3.3,1.85,4.65),ease(u/d)),tgt=(X+3.65,1.6,1.65),fov=46)
    return dict(dyn=bb,cam=cam,env=HALL((hp[0],hp[1]+.45,hp[2])),foc=4.9,ds=.9,nums=[N_('41',top(o))])
@shot('s10',ss('told',0,-.12))
def s10(T_,u,d):
    bb=B();sp=span('go',0,'away',0);m=speaking(T_,sp);t_go=sp[0][0]
    sh=.012*math.sin(T_*70)*clamp((T_-t_go)*3)*clamp((sp[-1][1]+.3-T_)*3)
    me=char(bb,(X-1.1,.33,-1.4),.94,'me',sit=1.,expr='angry',mouth=m,lean=-.05+.12*clamp((T_-t_go)*4),head=(0,-.05,0),arms={'l':(-.6,-.1),'r':(-1.55 if T_>t_go-.1 else -.7,.05)},blink=blink(T_,10))
    door(bb,0.)
    cam=dict(eye=(X+1.0+sh,2.05,.45),tgt=(X-1.05,1.95+sh,-1.35),fov=46)
    return dict(dyn=bb,cam=cam,env=BED_DAY,foc=2.7,ds=1.,nums=[N_('0',top(me),k='grey')])
@shot('s11',ss('left'))
def s11(T_,u,d):
    bb=B();door(bb,0.);bunting(bb,X+3.2,X+6.8,.2);cake(bb,(X+3.5,0.,1.15),t=T_,scale=.85)
    note_card(bb,T((X+3.62,.03,.72))@Rm(rotY(.4)))
    z=2.1+1.05*u;o=char(bb,(X+4.35,0.,z),0.,'sis',walk=wp(1.05*u),swing=.6,expr='sad',head=(0,.15,0),blink=blink(T_,11))
    rf=ease((T_-b('with',1,0.))/.5)
    cam=dict(eye=(X+3.95,.4,-.55),tgt=lerp((X+4.2,1.0,3.5),(X+3.9,.55,2.5),rf*.6),fov=48)
    foc=3.6+(1.8-3.6)*rf
    return dict(dyn=bb,cam=cam,env=HALL((X+3.5,.55,1.15)),foc=foc,ds=1.2,nums=[N_('41',top(o),op=.9)])
@shot('s12',be('note',0,.06))
def s12(T_,u,d):
    bb=B();cake(bb,(X+3.5,0.,1.15),t=T_,scale=.85);note_card(bb,T((X+3.62,.03,.72))@Rm(rotY(.4)));door(bb,0.)
    cam=dict(eye=(X+4.2,1.0,-.15),tgt=(X+3.58,.05,.95),fov=46)
    return dict(dyn=bb,cam=cam,env=HALL((X+3.5,.55,1.15)),foc=1.3,ds=2.2,nums=[],fx=[('note',u,d)],static=True)
SIT=(X+3.2,-.54,1.8)
def me_sitting(bb,T_,expr='sad',head=(0,.25,0),mouth=0.,arms=None,tear=True):
    o=char(bb,SIT,math.pi/2,'me',sit=1.,expr=expr,head=head,mouth=mouth,arms=arms or {'l':(-1.05,-.3),'r':(-1.05,.3)},blink=blink(T_,12))
    p=(o['l'][:3,3]+o['r'][:3,3])/2;note_card(bb,T(tuple((p+np.array([.06,.03,0])).tolist()))@Rm(rotZ(-.9))@Rm(rotY(math.pi/2)))
    if tear:tears(bb,o,T_)
    return o
@shot('s13',ss('first'))
def s13(T_,u,d):
    bb=B();door(bb,1.45);cake(bb,(X+3.95,0.,1.05),t=T_,scale=.85)
    lift=ease((T_-b('said',0,0.))/.5)
    o=me_sitting(bb,T_,expr='sad',head=(0,.3-.38*lift,0))
    cam=dict(eye=lerp((X+6.1,1.55,2.6),(X+5.5,1.45,2.3),ease(u/d)),tgt=(X+3.3,1.3,1.75),fov=46)
    return dict(dyn=bb,cam=cam,env=HALL((X+3.95,.55,1.05)),foc=2.6,ds=1.,nums=[N_('0',top(o),k='grey')])
@shot('s14',ss('too',0,-.3))
def s14(T_,u,d):
    bb=B();door(bb,1.45);cake(bb,(X+3.95,0.,1.05),t=T_,scale=.85)
    sp=span('I',4,'too',0);m=speaking(T_,sp)
    o=me_sitting(bb,T_,expr='worried',head=(0,-.1,0),mouth=m)
    cam=dict(eye=lerp((X+5.95,1.3,2.25),(X+5.75,1.28,2.18),ease(u/d)),tgt=(X+3.25,1.15,1.78),fov=40)
    return dict(dyn=bb,cam=cam,env=HALL((X+3.95,.55,1.05)),foc=2.7,ds=1.3,nums=[])
@shot('s15',ss('flickered',0,-.12))
def s15(T_,u,d):
    bb=B();door(bb,1.45);cake(bb,(X+3.95,0.,1.05),t=T_,scale=.85)
    t_up=b('number',1,0.);t_fl=b('flickered',0,0.);t_one=b('one',0,0.)
    up=ease((T_-t_up)/.45);shock=T_>t_fl+.65;happy=T_>t_one+.3
    o=me_sitting(bb,T_,expr='happy' if happy else ('shock' if shock else 'worried'),head=(0,-.22*up,0),tear=not happy)
    if T_<t_fl:nm=N_('0',top(o),k='grey')
    elif T_<t_one:nm=N_('0',top(o),k='grey',fx=('flicker',t_fl,t_one))
    else:nm=N_('1',top(o),k='gold',pop=t_one,fx='burst')
    pz=eo((T_-t_one)/.2)
    cam=dict(eye=lerp((X+5.45,1.2,2.6),(X+5.25,1.17,2.5),ease(u/d)),tgt=(X+3.3,1.62,1.8),fov=50-4*pz)
    return dict(dyn=bb,cam=cam,env=HALL((X+3.95,.55,1.05)),foc=2.3,ds=.9,nums=[nm],flash=(t_one,.35))
@shot('s17',ss('never',0,-.1))
def s17(T_,u,d):
    bb=B();ws=walkers(bb,u+1.)
    cam=dict(eye=lerp((0,2.3,2.),(0,3.4,5.5),ease(u/d)),tgt=lerp((0,1.9,-10.),(0,1.7,-12.),ease(u/d)),fov=48)
    nums=[N_(WNUM[i],top(o),k='gold') for i,o in ws]
    return dict(dyn=bb,cam=cam,env=GOLD,foc=10.,ds=.35,nums=nums,bloom=.5)
@shot('s18',ss('counts'))
def s18(T_,u,d):
    bb=B();bunting(bb,X+3.2,X+6.8,.2);door(bb,1.45);cake(bb,(X+3.95,0.,1.05),t=T_,scale=.85)
    sw=.04*math.sin(u*3.)
    me=char(bb,(X+4.45,0.,3.0),math.pi/2,'me',expr='happy',arms={'l':(-1.3,-.45),'r':(-1.3,-.45)},head=(0,.1,sw),blink=blink(T_,13))
    si=char(bb,(X+5.02,0.,3.0),-math.pi/2,'sis',expr='happy',arms={'l':(-1.3,-.45),'r':(-1.3,-.45)},head=(0,.1,-sw),blink=blink(T_,14))
    ty=b('you',3,0.);pz=eo((T_-ty)/.12)
    cam=dict(eye=lerp((X+4.9,1.85,6.6),(X+4.85,1.8,6.3),ease(u/d)),tgt=(X+4.74,1.9,3.0),fov=46-7*pz)
    return dict(dyn=bb,cam=cam,env=HALL((X+3.95,.55,1.05)),foc=3.4,ds=.9,nums=[N_('1',top(me),k='gold',fx='pulse'),N_('41',top(si))])
MUM=(X+.7,0.,9.7)
def kitchen_hug(bb,T_,u,t_hug,run_from):
    k=clamp((T_-(t_hug-1.05))/1.05)
    x=run_from+(MUM[0]-.56-run_from)*eo(k);running=k<1.
    me=char(bb,(x,0.,MUM[2]),math.pi/2,'me',walk=wp((x-run_from)*1.1),swing=1.25 if running else 0.,lean=.15 if running else 0.,expr='happy',
             arms={'l':(-1.3,-.45),'r':(-1.3,-.45)} if not running else None,blink=blink(T_,15))
    op=ease((T_-(t_hug-.5))/.4)
    mu=char(bb,MUM,-math.pi/2,'mom',expr='happy' if T_>t_hug-.4 else 'shock',arms={'l':(-1.3*op-.1,-.45*op),'r':(-1.3*op-.1,-.45*op)},blink=blink(T_,16))
    return me,mu
@shot('s19',ss('downstairs'))
def s19(T_,u,d):
    bb=B();me,mu=kitchen_hug(bb,T_,u,b('hugged',0,.05),X-1.9)
    cam=dict(eye=lerp((X+2.5,1.95,13.4),(X+2.25,1.9,13.1),ease(u/d)),tgt=lerp((X-.3,1.6,9.7),(X+.3,1.65,9.7),ease(u/d)),fov=46)
    return dict(dyn=bb,cam=cam,env=KITCH,foc=3.1,ds=.8,nums=[N_('1',top(me),k='gold'),N_('58',top(mu))])
@shot('s20',b('two',0,-.3))
def s20(T_,u,d):
    bb=B();me,mu=kitchen_hug(bb,T_,u,b('hugged',0,.05),X-1.9)
    t2=b('two',0,0.);ks=clamp((T_-t2-.9)/1.6)
    si=char(bb,(X-1.9+1.1*eo(ks),0.,10.6),math.pi/2-.4,'sis',walk=wp(1.6*eo(ks)),swing=.7 if ks<1 else 0.,expr='happy',blink=blink(T_,17))
    pb=ease((T_-t2-.5)/2.6)
    cam=dict(eye=lerp((X+2.25,1.9,13.1),(X+2.4,2.55,13.7),pb),tgt=lerp((X+.3,1.65,9.7),(X-.3,1.45,9.95),pb),fov=46+5*pb)
    nums=[N_('1',top(me),k='gold') if T_<t2 else N_('2',top(me),k='gold',pop=t2,fx='burst'),N_('58',top(mu))]
    if ks>0:nums.append(N_('41',top(si),pop=t2+1.0))
    return dict(dyn=bb,cam=cam,env=KITCH,foc=3.2,ds=.7,nums=nums,flash=(t2,.3))
for i,s in enumerate(SH):s['t1']=SH[i+1]['t0'] if i+1<len(SH) else TOTAL
# ---------------------------------------------------------------- 2D layer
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
COL=dict(y=((255,214,40),(52,34,0)),grey=((222,224,232),(34,34,44)),gold=((255,222,70),(70,38,0)),pink=((255,120,170),(80,10,40)))
@lru_cache(maxsize=2048)
def num_img(txt,px,k):
    f=F(FD+'InterDisplay-Black.otf',px);fill,sf=COL[k];sw=max(3,int(px*.09));pad=sw+12
    bb_=f.getbbox(txt,stroke_width=sw);im=Image.new('RGBA',(bb_[2]-bb_[0]+2*pad,bb_[3]-bb_[1]+2*pad),(0,0,0,0))
    d=ImageDraw.Draw(im);d.text((pad-bb_[0],pad-bb_[1]+int(px*.05)),txt,font=f,fill=(0,0,0,90),stroke_width=sw,stroke_fill=(0,0,0,90))
    d.text((pad-bb_[0],pad-bb_[1]),txt,font=f,fill=fill+(255,),stroke_width=sw,stroke_fill=sf+(255,));return pil2np(im)
@lru_cache(maxsize=256)
def glow_img(txt,px,k):
    a=num_img(txt,px,k);p=int(px*.6);g_=np.zeros((a.shape[0]+2*p,a.shape[1]+2*p,4),np.float32);g_[p:p+a.shape[0],p:p+a.shape[1],3]=a[...,3]
    al=cv2.GaussianBlur(g_[...,3],(0,0),px*.22)*1.6;al=np.clip(al,0,255);c=np.array(COL[k][0],np.float32)
    out=np.zeros_like(g_);out[...,3]=al;out[...,:3]=c[None,None,:]*al[...,None]/255;return out.astype(np.uint8)
def star(sz,col=(255,240,170)):
    s=int(sz*2+4);im=Image.new('RGBA',(s,s),(0,0,0,0));d=ImageDraw.Draw(im);c=s/2
    pts=[(c+math.cos(a)*r,c+math.sin(a)*r) for k in range(8) for a,r in [(k*math.pi/4,sz if k%2==0 else sz*.28)]];d.polygon(pts,fill=col+(255,));return pil2np(im)
@lru_cache(maxsize=64)
def heart(sz,col=(255,92,140)):
    s=int(sz*2.2);im=Image.new('RGBA',(s,s),(0,0,0,0));d=ImageDraw.Draw(im)
    pts=[(s/2+sz*16*math.sin(t)**3/17,s/2-sz*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17) for t in np.linspace(0,2*math.pi,80)]
    d.polygon(pts,fill=(255,255,255,255));d2=Image.new('RGBA',(s,s),(0,0,0,0));ImageDraw.Draw(d2).polygon([(x,y) for x,y in pts],fill=col+(255,))
    im=Image.alpha_composite(im.filter(ImageFilter.MaxFilter(5)),d2);return pil2np(im)
def draw_num(fr,VP,n,T_):
    q=project(VP,n['p'])
    if not q:return
    x,y,w=q;px=int(clamp(150*3.0/max(w,.3),40,330)*n['sz'])
    s=spring(T_-n['pop']) if n['pop']>-5 else 1.
    if s<=.02:return
    fx=n['fx'];txt=n['t'];k=n['k'];op=n['op'];jx=jy=0
    y+=math.sin(T_*2.1+x*.01)*px*.04
    if fx=='zero':s*=1.+.12*math.exp(-max(0,T_-n['pop'])*5)
    if fx=='pulse':s*=1+.05*math.sin(T_*6)
    if fx=='big':s*=1+.15*math.exp(-max(0,T_-n['pop'])*4)
    if isinstance(fx,tuple) and fx[0]=='flicker':
        a,b_=fx[1],fx[2];r=np.random.default_rng(int(T_*30));inten=.4+.6*clamp((T_-a)/(b_-a))
        jx,jy=r.normal(0,px*.06*inten,2)
        if r.random()<.25*inten:op*=r.uniform(0,.4)
        if r.random()<.18*inten:txt='1';k='gold'
        if r.random()<.5:
            im=num_img(txt,max(20,int(px*s)),k);sh=int(px*.07*inten)
            for dx,tint in ((-sh,(0,1,1)),(sh,(1,0,0))):
                t_=im.copy();t_[...,:3]=(t_[...,:3]*np.array(tint)).astype(np.uint8);blit(fr,(t_*.45).astype(np.uint8),x+jx+dx,y-px*.0+jy,1.)
    pxs=max(16,int(px*s))
    if k=='gold':
        gl=glow_img(txt,max(16,int(px*min(s,1.4))//4*4),k);gk=.75+.25*math.sin(T_*5)
        if fx=='burst':gk+=1.5*math.exp(-max(0,T_-n['pop'])*2.5)
        blit(fr,(gl.astype(np.float32)*min(gk,1.)).astype(np.uint8),x,y)
        if fx=='burst' and T_-n['pop']<1.6:
            u=T_-n['pop'];r=np.random.default_rng(7)
            for j in range(14):
                a=j/14*2*math.pi+r.uniform(-.2,.2);dist=px*(.5+2.2*eo(u/1.2))*r.uniform(.7,1.2);sz=px*.12*r.uniform(.6,1.2)*(1-clamp(u/1.6))
                if sz>2:blit(fr,star(int(sz)),x+math.cos(a)*dist,y+math.sin(a)*dist*.8)
    blit(fr,num_img(txt,pxs,k),x+jx,y+jy,op)
def note_layer(fr,u,d):
    k=eo(u/.6);sc=.92+.08*k+.04*u/d
    im=Image.new('RGBA',(820,620),(0,0,0,0));dd=ImageDraw.Draw(im)
    dd.rounded_rectangle([18,24,812,612],14,fill=(0,0,0,70));dd.rounded_rectangle([8,8,800,596],12,fill=(255,252,240,255))
    for yy in range(150,580,72):dd.line([(60,yy),(760,yy)],fill=(170,200,235,255),width=3)
    dd.line([(110,30),(110,580)],fill=(240,150,160,255),width=3)
    f=F('/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf',62)
    lines=["I'll always love you,","even if your number","says zero."];ink=(32,52,128,255)
    rv=int(sum(len(l_) for l_ in lines)*clamp((u-.35)/2.2))
    yy=78;c=0
    for l_ in lines:
        vis=l_[:max(0,rv-c)];c+=len(l_)
        if vis:dd.text((140,yy),vis,font=f,fill=ink)
        yy+=72
    if rv>=c:
        f2=F(FD+'Inter-SemiBold.otf',50);dd.text((470,yy+20),'- sis',font=f2,fill=ink)
        hx,hy,hz=665,yy+52,30;dd.polygon([(hx+hz*16*math.sin(t)**3/17,hy-hz*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17) for t in np.linspace(0,2*math.pi,60)],fill=(232,70,120,255))
    im=im.rotate(-3.5,expand=True,resample=Image.BICUBIC);a=pil2np(im)
    a=cv2.resize(a,None,fx=sc*1.22,fy=sc*1.22,interpolation=cv2.INTER_LINEAR);blit(fr,a,540,820+60*(1-k),k)
def hearts_layer(fr,VP,p,t0,T_):
    q=project(VP,p)
    if not q:return
    r=np.random.default_rng(5)
    for j in range(7):
        st=t0-.6+j*.22;u=T_-st
        if 0<=u<1.6:
            x=q[0]+r.uniform(-70,70)+math.sin(u*4+j)*18;y=q[1]-u*260;s=int(26+r.uniform(0,16));blit(fr,heart(s),x,y,clamp(1.6-u)*clamp(u*5))
        else:r.uniform(0,1);r.uniform(0,1)
# captions
HL={'number','love','forty-one','twelve','Zero','One','Two','ONE','TWO','YOU','cake','note'}
CW=[dict(t=w.strip(',.'),s=g(s),e=g(e)) for w,s,e in N]
for i,c in enumerate(CW):c['e2']=min(CW[i+1]['s'] if i+1<len(CW) else 1e9,c['e']+.35)
@lru_cache(maxsize=512)
def cap_img(word,hl):
    f=F(FD+'InterDisplay-Black.otf',92);sw=10;pad=sw+14;bb_=f.getbbox(word,stroke_width=sw)
    im=Image.new('RGBA',(bb_[2]-bb_[0]+2*pad,bb_[3]-bb_[1]+2*pad+8),(0,0,0,0));d=ImageDraw.Draw(im)
    d.text((pad-bb_[0],pad-bb_[1]+7),word,font=f,fill=(0,0,0,150),stroke_width=sw,stroke_fill=(0,0,0,150))
    d.text((pad-bb_[0],pad-bb_[1]),word,font=f,fill=(255,214,40,255) if hl else (255,255,255,255),stroke_width=sw,stroke_fill=(0,0,0,255));return pil2np(im)
def captions(fr,T_):
    for c in CW:
        if c['s']-.02<=T_<c['e2']:
            hl=c['t'].strip('?!.,') in HL;im=cap_img(c['t'],hl);z=1+.18*math.exp(-(T_-c['s'])*28) if T_>=c['s'] else 1.18
            if abs(z-1)>.01:im=cv2.resize(im,None,fx=z,fy=z,interpolation=cv2.INTER_LINEAR)
            blit(fr,im,540,1270);return
yy_,xx_=np.mgrid[0:H,0:W];VIG=(255*(1-.32*np.clip(((xx_-W/2)/(W*.72))**2+((yy_-H/2)/(H*.68))**2,0,1)**1.4)).astype(np.uint16)[...,None];del yy_,xx_
GR=[np.random.default_rng(k).normal(0,1.2,(H,W,1)).astype(np.int16) for k in range(4)]
def grade(fr,i,bloom=.3):
    bloom*=.5
    if bloom>0:
        sm=cv2.resize(fr,(W//4,H//4),interpolation=cv2.INTER_AREA).astype(np.float32);bl=np.clip(sm-170,0,255)*1.4;bl=cv2.GaussianBlur(bl,(0,0),10)
        fr=np.clip(fr.astype(np.float32)+cv2.resize(bl,(W,H))*bloom,0,255).astype(np.uint8)
    fr=((fr.astype(np.uint16)*VIG)>>8).astype(np.uint8);return np.clip(fr.astype(np.int16)+GR[(i//2)%4],0,255).astype(np.uint8)
# ---------------------------------------------------------------- frame
def frame(e,s,T_,i,cache):
    u=T_-s['t0'];d=s['t1']-s['t0'];o=FN[s['name']](T_,u,d)
    if o.get('static') and 'bg' in cache:img,VP=cache['bg']
    else:
        img,dep=e.render(o['dyn'].arr(),o['cam'],o['env']);VP=e.VP
        if o.get('foc') and DOFK>0:img=dof(img,dep,o['foc'],o.get('ds',1.)*DOFK)
        if o.get('static'):cache['bg']=(img,VP)
    fr=img.copy()
    if o.get('static'):
        z=1+.05*u/d;fr=cv2.resize(fr,None,fx=z,fy=z,interpolation=cv2.INTER_LINEAR);oy=(fr.shape[0]-H)//2;ox=(fr.shape[1]-W)//2;fr=np.ascontiguousarray(fr[oy:oy+H,ox:ox+W])
    fr=grade(fr,i,o.get('bloom',.3))
    for n in sorted(o['nums'],key=lambda n:-(project(VP,n['p']) or (0,0,0))[2]):draw_num(fr,VP,n,T_)
    for fx in o.get('fx',[]):
        if fx[0]=='hearts':hearts_layer(fr,VP,fx[1],fx[2],T_)
        if fx[0]=='note':note_layer(fr,fx[1],fx[2])
    if 'flash' in o:
        tf,dur=o['flash'];a=clamp(1-(T_-tf)/dur) if T_>=tf else 0.
        if a>0:fr=np.clip(fr.astype(np.float32)+(255-fr.astype(np.float32))*a*.85,0,255).astype(np.uint8)
    if u<4/FPS and s['name']!='s01':
        z=1.045-.045*(u*FPS/4);fr=cv2.resize(fr,None,fx=z,fy=z,interpolation=cv2.INTER_LINEAR);oy=(fr.shape[0]-H)//2;ox=(fr.shape[1]-W)//2;fr=np.ascontiguousarray(fr[oy:oy+H,ox:ox+W])
    captions(fr,T_)
    if T_>TOTAL-.7:fr=(fr.astype(np.float32)*clamp((TOTAL-T_)/.7)).astype(np.uint8)
    if T_<.25:fr=(fr.astype(np.float32)*clamp(T_/.25)).astype(np.uint8)
    return fr
_E=None
def engine():
    global _E
    if _E is None:
        st=town();ins,_=interiors();st.extend(ins);_E=Engine();_E.static(st.arr())
    return _E
def run(mode,args):
    if mode=='sheet':
        e=engine();outs=[]
        for s in SH:
            T_=s['t0']+(s['t1']-s['t0'])*.6 if s['name'] not in ('s15','s20') else s['t1']-.5
            fr=frame(e,s,T_,0,{});cv2.putText(fr,f"{s['name']} {T_:.2f}",(30,90),cv2.FONT_HERSHEY_SIMPLEX,2.4,(255,0,255),5);outs.append(cv2.resize(fr,(270,480),interpolation=cv2.INTER_AREA))
        while len(outs)%7:outs.append(np.zeros_like(outs[0]))
        rows=[np.hstack(outs[k:k+7]) for k in range(0,len(outs),7)];cv2.imwrite('sheet.png',cv2.cvtColor(np.vstack(rows),cv2.COLOR_RGB2BGR));e.close();return
    if mode=='still':
        e=engine()
        for a in args[0].split(','):
            nm,uu=a.split(':');s=[x for x in SH if x['name']==nm][0];T_=s['t0']+float(uu);fr=frame(e,s,T_,0,{});cv2.imwrite(f'still_{nm}_{float(uu):.2f}.png',cv2.cvtColor(fr,cv2.COLOR_RGB2BGR))
        e.close();return
    if mode=='render':
        e=engine();os.makedirs('scenes',exist_ok=True);names=args[0].split(',')
        for s in SH:
            if s['name'] not in names:continue
            f0=int(round(s['t0']*FPS));f1=int(round(s['t1']*FPS));tmp=f"scenes/{s['name']}.tmp.mp4"
            p=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-g','60',tmp],stdin=subprocess.PIPE)
            cache={}
            for fi in range(f0,f1):p.stdin.write(frame(e,s,fi/FPS,fi,cache).tobytes())
            p.stdin.close()
            if p.wait()==0:os.replace(tmp,f"scenes/{s['name']}.mp4");print(s['name'],f1-f0,'frames',flush=True)
        e.close()
if __name__=='__main__':run(sys.argv[1],sys.argv[2:])
