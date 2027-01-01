"""In this town... The Naughty List. python3 film8.py render n01,n02 | sheet | still n05:1.0"""
import sys,os,re,math,subprocess,numpy as np,cv2
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
import sys,os
sys.path.insert(0,os.environ.get('BVE_ENGINE',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','engine')))
from kit5 import *
from words_n import *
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
SH=[];FN={}
def shot(name,t0):
    def deco(f):SH.append(dict(name=name,t0=t0));FN[name]=f;return f
    return deco
X=HOUSE_X;SX=SCHOOL_X;K=11.;BX_,BZ=BOARD[0],BOARD[2]
def ENV_IN(lights,amb=1.,sun=(.5,.48,.44),sky=(.92,.93,1.),gnd=(.6,.56,.5)):return dict(SUNNY_IN,L=(.3,.9,.2),amb=amb,sun=sun,sky=sky,gnd=gnd,spec=.3,lights=lights)
BED_WARM=ENV_IN([((X,2.9,0),7.,(.6,.5,.38))],amb=.85)
BED_DARK=ENV_IN([((X-1.,2.2,-2.3),6.,(.2,.25,.42)),((X+.2,1.4,1.4),2.6,(.55,.32,.2))],amb=.36,sun=(.15,.17,.25),sky=(.45,.5,.7),gnd=(.25,.24,.28))
KITCHEN=ENV_IN([((X,2.9,K),7.,(.55,.5,.42))],amb=.95)
CLASS=dict(SUNNY_IN,amb=1.0,sun=(.62,.6,.55),lights=[((SCHOOL_X,3.2,0),9.,(.45,.45,.42))])
HALL=ENV_IN([((X+5,2.9,2.5),5.,(.6,.52,.4)),((X+5,2.9,5.5),4.,(.5,.45,.36))],amb=.8)
DAYT=dict(SUNNY,shc=(BX_+1.,0,BZ))
NIGHT_T=dict(DUSK,L=(-.4,.5,-.5),sun=(.16,.18,.32),amb=.34,sky=(.22,.26,.45),gnd=(.12,.12,.16),fog=(.06,.07,.15),fogd=120.,top=(.01,.02,.07),mid=(.04,.06,.16),hor=(.12,.12,.26),sc=(.3,.35,.5),sr=.04,spec=.25,shs=.4,
    lights=[((BX_+1.3,2.6,BZ+.4),5.5,(1.2,.9,.55)),((BX_+3.5,3.,BZ-3.),5.,(.5,.4,.3))])
def fairy(dy,t,on=1.):
    for k in range(13):
        z=BZ-.95+k*.158;y=2.28-.05*math.sin(k*1.1);c=['#FF4D4D','#FFD54A','#4DD0FF','#66FF8A'][k%4]
        dy.add((BX_+.12,y,z),(.07,.07,.07),c,mesh=SPH,emis=(1.8+.8*math.sin(t*5+k))*on)
def glow_paper(dy,a):dy.add((BX_+.1,1.55,BZ),(.015,1.0,1.4),'#FFF6C8',emis=1.5*a)
def to_yaw(p,q):return math.atan2(q[0]-p[0],q[2]-p[2])
CROWD=[('k1',(-5.3,-11.1),0.),('k2',(-4.9,-12.6),.3),('k3',(-5.6,-13.3),.8),('pink',(-4.6,-11.7),.6),('kid',(-5.0,-10.4),1.2)]
def crowd(dy,T_,skip=()):
    for i,(lk,(x,z),ph) in enumerate(CROWD):
        if lk in skip:continue
        y=-math.pi/2+.25*math.sin(i*2.1);char(dy,(x,.16,z),y,lk,expr='happy' if i%2 else 'smile',blink=blink(T_,i),head=(.12*math.sin(T_*1.3+ph),0,0))
ME_B=(-5.55,.16,-12.35);SIS_B=(-5.45,.16,-11.45)
@shot('n01',0.)
def n01(T_,u,d):
    dy=B();crowd(dy,T_);fairy(dy,T_,.6)
    char(dy,(-2.4-1.9*eo(u/d),.16 if u>.5 else .0,-13.4+1.0*eo(u/d)),-math.pi/2+.3,'me',walk=wp(1.9*eo(u/d)),swing=.6,expr='happy')
    char(dy,(-2.2-1.8*eo(u/d),.16 if u>.5 else .0,-12.2+.6*eo(u/d)),-math.pi/2+.2,'sis',walk=wp(1.9*eo(u/d))+1,swing=.6,expr='smile')
    cam=dict(eye=lerp((1.8,3.3,-4.6),(-.6,2.6,-7.0),eo(u/d)),tgt=lerp((-6.,1.2,-12.),(-6.3,1.45,-12.),ease(u/d)),fov=52)
    return dict(dyn=dy,cam=cam,env=DAYT,tone='xmas')
@shot('n02',wt('and')-.08)
def n02(T_,u,d):
    dy=B();crowd(dy,T_,skip=('k1','pink','kid'));fairy(dy,T_,.6)
    cam=dict(eye=lerp((-3.9,1.85,-10.3),(-4.9,1.7,-11.3),ease(u/d)),tgt=(BX_+.1,1.55,BZ),fov=48)
    return dict(dyn=dy,cam=cam,env=DAYT,tone='xmas',clock=('DECEMBER 1',1e9,1e9))
@shot('n03',wt('my',0)-.08)
def n03(T_,u,d):
    dy=B();fairy(dy,T_,.6);k=ease((u-.25)/.4)
    cam_e=lerp((-2.2,1.8,-10.7),(-2.5,1.76,-11.0),ease(u/d))
    char(dy,SIS_B,to_yaw(SIS_B,cam_e)*.85-.2,'sis',expr='happy',arms={'l':(-2.7*k,.25)},blink=blink(T_,2),mouth=.25*k)
    char(dy,ME_B,-math.pi/2+.5,'me',expr='smile',head=(.5,0,0),blink=blink(T_))
    return dict(dyn=dy,cam=dict(eye=cam_e,tgt=(-5.5,1.55,-11.9),fov=48),env=DAYT,tone='xmas')
ME_P=(-4.75,.16,-12.2)
def pov_cam(u,d,push=.25):return dict(eye=lerp((-6.5,1.7,-12.0),(-6.5+push,1.68,-12.05),ease(u/d)),tgt=(ME_P[0],1.5,ME_P[2]),fov=52)
@shot('n04',wt('top',0)-.08)
def n04(T_,u,d):return dict(flat=dict(st='a',focus=lambda k:((230,560),1.55+.15*k),circle=('nice',0,wt('top',0)+.35,(214,160,30))))
@shot('n05',wt('mine')-.08)
def n05(T_,u,d):
    dy=B();char(dy,ME_P,-math.pi/2,'me',expr='smile',blink=blink(T_,3))
    char(dy,(-4.0,.16,-11.4),-math.pi/2-.4,'sis',expr='smile')
    return dict(dyn=dy,cam=pov_cam(u,d),env=DAYT,tone='xmas')
@shot('n06',wt('naughty',0)-.12)
def n06(T_,u,d):return dict(flat=dict(st='a',focus=lambda k:((690,620),1.6),stamp=('NAUGHTY','naughty',2,STAMP_T,(205,30,30))))
@shot('n07',wt('for')-.06)
def n07(T_,u,d):
    dy=B();k=ease(u/.3)
    char(dy,ME_P,-math.pi/2,'me',expr='shock',mouth=.6*k,eyes=.9,arms={'l':(-.4*k,.35*k),'r':(-.4*k,.35*k)})
    char(dy,(-3.95,.16,-11.45),-math.pi/2-.45,'sis',expr='smile',head=(-.2,0,0),blink=blink(T_,1))
    return dict(dyn=dy,cam=dict(eye=lerp((-6.5,1.68,-12.1),(-6.15,1.66,-12.15),eo(u/.5)),tgt=(ME_P[0],1.52,ME_P[2]),fov=50),env=DAYT,tone='xmas')
SEATS_C=[('k1',0,0),('k2',2,0),('pink',0,1),('k3',1,1),('kid',2,1),('sis',1,2),('k1',0,2)]
ME_C=(SCHOOL_X+3.1,0.,-2.9)
@shot('n08',wt('kids')-.08)
def n08(T_,u,d):
    dy=B()
    for i,(lk,c_,r_) in enumerate(SEATS_C):
        x=SCHOOL_X-2.4+c_*2.4;z=-1.2+r_*2.0+.75;p=(x,-.01,z);hy=to_yaw(p,ME_C)-math.pi
        hy=(hy+math.pi)%(2*math.pi)-math.pi;k=ease((u-.15-.12*i)/.35)
        char(dy,p,math.pi,lk,sit=1.,head=(hy*k,0,0),expr='smile' if lk=='sis' else ('angry' if i%3==0 else 'neutral'),blink=0. if k>0 else blink(T_,i))
    char(dy,ME_C,-.67,'me',expr='sad')
    cam=dict(eye=lerp((SCHOOL_X+4.35,2.25,-4.4),(SCHOOL_X+4.1,2.15,-4.1),ease(u/d)),tgt=(SCHOOL_X-1.2,1.0,2.4),fov=60)
    return dict(dyn=dy,cam=cam,env=CLASS,tone='day')
GP=(LX-.3,0.,LZ-.6)
@shot('n09',wt('even',0)-.08)
def n09(T_,u,d):
    dy=B();ce=lerp((LX+.7,1.75,LZ+2.25),(LX+.55,1.72,LZ+1.95),ease(u/d))
    char(dy,GP,to_yaw(GP,ce),'old',expr='sad',head=(.28*math.sin(u*5.5)*clamp(u/.3),0,0),blink=blink(T_,5))
    return dict(dyn=dy,cam=dict(eye=ce,tgt=(GP[0],1.5,GP[2]),fov=48),env=dict(LIVING,amb=.75),tone='eve')
ME_R=(X+.2,0.,.3)
@shot('n10',wt('so')-.08)
def n10(T_,u,d):
    dy=B();k=ease((u-.2)/.3)
    char(dy,ME_R,0.,'me',expr='angry',arms={'r':(-2.75*k,.15)},blink=blink(T_))
    cam=dict(eye=lerp((X+.3,.95,2.8),(X+.25,1.05,2.3),eo(u/d)),tgt=(X+.2,1.5,.3),fov=54)
    return dict(dyn=dy,cam=cam,env=BED_WARM,tone='lamp')
ME_K=(X-1.62,0.,K-.3)
@shot('n11',wt('did',0)-.08)
def n11(T_,u,d):
    dy=B();sc=math.sin(T_*16)
    dy.add((X-2.45,.95,K-.3),(.62,.05,.5),'#9AA3AD');dy.add((X-2.45,.975,K-.3),(.52,.02,.4),'#8FC6E8',emis=.15)
    for j in range(6):dy.add((X-2.35+.06*math.sin(j*2.3),1.0+.02*j,K-.4+.05*math.cos(j*1.7)),(.09,.09,.09),'#FFFFFF',mesh=SPH)
    for j in range(5):dy.add((X-2.5,.99+.025*j,K+.55),(.34,.02,.34),'#FFFFFF',mesh=CYL)
    o=char(dy,ME_K,-math.pi/2,'me',expr='smile',head=(.9,0,0),arms={'l':(-1.2+.08*sc,-.1),'r':(-1.2-.08*sc,.1)},blink=blink(T_,2))
    dy.addM(o['l']@T((0,-.28,.05))@Rm(rotX(math.pi/2))@Sc((.3,.02,.3)),'#FFFFFF',mesh=CYL)
    cam=dict(eye=lerp((X-2.3,1.8,K+2.3),(X-2.2,1.75,K+2.0),ease(u/d)),tgt=(X-1.95,1.2,K-.25),fov=52)
    return dict(dyn=dy,cam=cam,env=KITCHEN,tone='day')
@shot('n12',wt('fed')-.08)
def n12(T_,u,d):
    dy=B();k=ease(u/.5)
    char(dy,(5.95,.16,-20.),-math.pi/2-.55,'me',lean=.4*k,arms={'r':(-.75*k,.05)},expr='happy',blink=blink(T_))
    dy.add((5.32,.2,-20.35),(.2,.06,.2),'#D64545',mesh=CYL);dy.add((5.32,.235,-20.35),(.16,.02,.16),'#8A5A2B',mesh=CYL)
    cat(dy,(5.02,.16,-20.55),math.pi/3,T_)
    cam=dict(eye=lerp((2.7,1.75,-17.2),(2.9,1.7,-17.5),ease(u/d)),tgt=(5.4,.8,-20.2),fov=50)
    return dict(dyn=dy,cam=cam,env=dict(SUNNY,shc=(5.9,0,-20)),tone='day')
SG=(DX+.55,1.0,DZ)
@shot('n13',wt('even',1)-.08)
def n13(T_,u,d):
    dy=B();tw=wt('games')-.1;k=ease((T_-tw)/.25)
    dy.add((SG[0],SG[1],SG[2]),(.5,.03,.5),'#F4E7C8')
    for i in range(4):
        for j in range(4):
            if (i+j)%2:dy.add((SG[0]-.1875+i*.125,SG[1]+.018,SG[2]-.1875+j*.125),(.12,.01,.12),'#B3262E')
    for i,(px,pz,c) in enumerate(((-.19,-.06,'#1F1F24'),(.06,.19,'#F2F2F2'),(.19,-.19,'#1F1F24'),(-.06,.06,'#F2F2F2'))):dy.add((SG[0]+px,SG[1]+.05,SG[2]+pz),(.08,.05,.08),c,mesh=CYL)
    char(dy,(DX+.55,-.01,DZ-.85),0.,'sis',sit=1.,expr='happy',mouth=.45*k,arms={'l':(-2.9*k-.9*(1-k),.25*k),'r':(-2.9*k-.9*(1-k),.25*k)},jump=0.)
    char(dy,(DX+.55,-.01,DZ+.85),math.pi,'me',sit=1.,expr='smile',arms={'l':(-1.2,-.12-.1*abs(math.sin(T_*9))*k),'r':(-1.2,-.12-.1*abs(math.sin(T_*9))*k)},head=(-.25,0,0))
    cam=dict(eye=lerp((DX+1.4,2.2,DZ+2.15),(DX+1.3,2.15,DZ+1.95),ease(u/d)),tgt=(DX+.55,1.0,DZ-.25),fov=56)
    return dict(dyn=dy,cam=cam,env=DINING(),tone='eve')
@shot('n14',wt('on',1)-.08)
def n14(T_,u,d):
    dy=B();fairy(dy,T_);k=eo(u/1.3);glow_paper(dy,.4+.6*abs(math.sin(T_*3)) if T_>wt('updated')-.1 else .2)
    p=(-2.6-2.8*k,.16 if k>.3 else 0.,-9.3-2.7*k);char(dy,p,to_yaw(p,(BX_,0,BZ)),'me',walk=wp(3.6*k),swing=.9 if k<.98 else 0.,expr='happy')
    cam=dict(eye=lerp((-1.6,2.0,-7.6),(-3.2,1.8,-9.3),ease(u/d)),tgt=lerp((-4.,1.2,-10.5),(-6.,1.4,-11.9),ease(u/d)),fov=50)
    return dict(dyn=dy,cam=cam,env=NIGHT_T,tone='night')
@shot('n15',wt('was',0)-.2)
def n15(T_,u,d):return dict(flat=dict(st='b',focus=lambda k:((230,440),2.0+.15*k),write=('nice',0,wt('was',0)-.1),stamp=('NICE!','nice',0,NICE_T,(30,150,70)),confetti=NICE_T,star=('nice',0,NICE_T)))
ME_H0=1.0
@shot('n16',wt('ran')-.25)
def n16(T_,u,d):
    dy=B();z=ME_H0+3.0*u;p=(X+5.,0.,z)
    char(dy,p,0.,'me',walk=wp(3.0*u),swing=1.1,expr='happy',arms=None)
    cam=dict(eye=(X+5.35,1.7,6.65),tgt=(X+5.,1.25,min(z,5.2)),fov=52)
    return dict(dyn=dy,cam=cam,env=HALL,tone='eve')
@shot('n17',wt('but')-.08)
def n17(T_,u,d):return dict(flat=dict(st='b',focus=lambda k:((230,640),1.45),scan=('nice',wt('her')-.1,we('anymore')-.1)))
@shot('n18',wt('it',1)-.08)
def n18(T_,u,d):
    tp=wt('top',1)
    return dict(flat=dict(st='b',focus=lambda k:((460+230*ease((T_-wt('it',1))/.9),620-180*ease((T_-tp)/.8)),1.15+.6*ease((T_-tp)/.8)),circle=('naughty',0,tp+.25,(205,30,30)),pin=wt('note')),
        slip=('"She knows what\nshe did."',wt('she',0)-.06,'red',1080,1.3))
SIS_S=(X+.2,0.,.2)
@shot('n19',VEND+.25)
def n19(T_,u,d):
    dy=B();k=ease((u-.35)/.7)
    char(dy,SIS_S,0.,'sis',expr='smile' if k>.5 else 'neutral',eyes=.55*k,head=(-.15*k,0,.12*k),mouth=0.)
    cam=dict(eye=lerp((X+.22,1.7,2.15),(X+.2,1.7,1.6),ease(u/d)),tgt=(X+.2,1.6,.2),fov=42)
    return dict(dyn=dy,cam=cam,env=BED_DARK,tone='night',flicker=1)
@shot('n20',VEND+.25+SMIRK)
def n20(T_,u,d):return dict(card=True)
for i,s in enumerate(SH):s['t1']=SH[i+1]['t0'] if i+1<len(SH) else TOTAL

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
HL={"santa's",'real','nice','naughty','mine','ever','stared','grandpa','disappointed','everything','dishes','cat','win','christmas','updated','anymore','top','note','knows'}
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
LM='/usr/share/texmf/fonts/opentype/public/lm/lmmono10-regular.otf'
@lru_cache(maxsize=32)
def slip_img(txt,style):
    f=F(LM if os.path.exists(LM) else FD+'Inter-Medium.otf',58);lines=txt.split('\n');w=max(int(f.getlength(l)) for l in lines)+110;h=len(lines)*74+80
    im=Image.new('RGBA',(w+30,h+30),(0,0,0,0));d=ImageDraw.Draw(im);d.rectangle([22,24,w+22,h+24],fill=(0,0,0,80));d.rectangle([8,8,w+8,h+8],fill=(253,250,240,255))
    for k in range(0,w,26):d.line([(8+k,8),(8+k+8,8)],fill=(230,225,210,255),width=2)
    ink=(200,30,30,255) if style=='red' else (40,40,52,255)
    for i,l in enumerate(lines):d.text((8+55,8+40+i*74),l,font=f,fill=ink)
    return pil2np(im.rotate(-2.5,expand=True,resample=Image.BICUBIC))
def draw_slip(fr,T_,txt,t0,style,cy=760,sc=1.):
    if T_<t0:return
    u=T_-t0;s_=(1.+.25*math.exp(-u*9)*math.cos(u*16))*sc;im=slip_img(txt,style)
    if style=='red':s_*=1+.04*u
    im=cv2.resize(im,None,fx=s_,fy=s_,interpolation=cv2.INTER_LINEAR);blit(fr,im,540,cy,clamp(u/.12))
# ---------------------------------------------------------------- Santa's list (2D insert)
GF='/usr/share/fonts/truetype/google-fonts/'
def LORA(sz):
    f=ImageFont.truetype(GF+'Lora-Italic-Variable.ttf',sz)
    try:f.set_variation_by_name('Bold')
    except Exception:pass
    return f
LORA=lru_cache(maxsize=None)(LORA)
PW,PH,O=920,1300,12;COLX={'nice':230,'naughty':690}
def rowy(r):return 330+r*118
NAMES={'a':{'nice':['EMMA','NOAH','LILY','OLIVER','ZOE','MILO','AVA'],'naughty':['TYLER','BEN','JAKE']},
       'b':{'nice':['JAKE','NOAH','LILY','OLIVER','ZOE','MILO','AVA'],'naughty':['EMMA','TYLER','BEN']}}
@lru_cache(maxsize=4)
def paper_base():
    im=Image.new('RGBA',(PW+2*O+30,PH+2*O+30),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rectangle([O+18,O+22,O+PW+18,O+PH+22],fill=(0,0,0,110));d.rectangle([O,O,O+PW,O+PH],fill=(251,245,229,255))
    for i in range(9):y=O+rowy(i)+42;d.line([(O+40,y),(O+PW-40,y)],fill=(170,195,225,255),width=3)
    d.rectangle([O,O,O+PW,O+170],fill=(179,38,46,255));d.rectangle([O,O+160,O+PW,O+170],fill=(212,170,60,255))
    d.text((O+PW/2,O+78),"Santa's List",font=LORA(96),fill=(255,236,170,255),anchor='mm')
    d.text((O+PW/2,O+140),'OFFICIAL  ·  NORTH POLE',font=F(GF+'Poppins-Bold.ttf',28),fill=(255,220,200,255),anchor='mm')
    for c,txt,col in (('nice','NICE',(30,130,64,255)),('naughty','NAUGHTY',(196,30,30,255))):
        d.text((O+COLX[c],O+232),txt,font=F(GF+'Poppins-Bold.ttf',66),fill=col,anchor='mm');w=F(GF+'Poppins-Bold.ttf',66).getlength(txt)
        d.line([(O+COLX[c]-w/2,O+275),(O+COLX[c]+w/2,O+275)],fill=col,width=6)
    d.line([(O+PW/2,O+200),(O+PW/2,O+PH-40)],fill=(205,180,140,255),width=4)
    a=np.array(im);r=np.random.default_rng(7).normal(0,5,a.shape[:2]);m=a[...,3]>0
    a[...,:3]=np.clip(a[...,:3].astype(np.float32)+r[...,None]*m[...,None],0,255).astype(np.uint8);return Image.fromarray(a)
@lru_cache(maxsize=64)
def name_img(txt,col):
    f=LORA(78);bb_=f.getbbox(txt);im=Image.new('RGBA',(bb_[2]-bb_[0]+20,bb_[3]-bb_[1]+20),(0,0,0,0))
    ImageDraw.Draw(im).text((10-bb_[0],10-bb_[1]),txt,font=f,fill=col);return im
@lru_cache(maxsize=8)
def stamp_img(txt,col):
    f=F(GF+'Poppins-Bold.ttf',92);w=int(f.getlength(txt))+70;h=150;im=Image.new('RGBA',(w+20,h+20),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rounded_rectangle([10,10,w+10,h+10],22,outline=col+(235,),width=12);d.text((w/2+10,h/2+12),txt,font=f,fill=col+(235,),anchor='mm')
    a=np.array(im);r=np.random.default_rng(3).random(a.shape[:2]);a[...,3]=(a[...,3]*np.where(r<.18,.35,1.)).astype(np.uint8)
    return Image.fromarray(a).rotate(11,expand=True,resample=Image.BICUBIC)
@lru_cache(maxsize=2)
def star_img():
    sz=120;im=Image.new('RGBA',(sz,sz),(0,0,0,0));c=sz/2
    pts=[(c+math.sin(k*math.pi/5)*(56 if k%2==0 else 24),c-math.cos(k*math.pi/5)*(56 if k%2==0 else 24)) for k in range(10)]
    ImageDraw.Draw(im).polygon(pts,fill=(246,196,40,255),outline=(150,100,0,255));return im
@lru_cache(maxsize=2)
def cork():
    r=np.random.default_rng(11);b=np.zeros((H//6,W//6,3),np.float32)+np.array([126,88,56],np.float32)
    b+=r.normal(0,14,(H//6,W//6,1));b=cv2.GaussianBlur(cv2.resize(b,(W,H)),(0,0),3);b+=r.normal(0,6,(H,W,1))
    return np.clip(b,0,255).astype(np.uint8)
def paste(im,src,cx,cy,op=1.):
    if op<=0:return
    if op<1:a=np.array(src);a[...,3]=(a[...,3]*op).astype(np.uint8);src=Image.fromarray(a)
    im.alpha_composite(src,(int(cx-src.width/2),int(cy-src.height/2)))
def flat_frame(T_,u,d,sp):
    im=paper_base().copy();nm=NAMES[sp['st']];ink=(38,38,58,255)
    for c in ('nice','naughty'):
        for r,n in enumerate(nm[c]):
            src=name_img(n,ink)
            if 'write' in sp and sp['write'][:2]==(c,r):
                p=clamp((T_-sp['write'][2])/.5);w=int(src.width*p)
                if w<2:continue
                src=src.crop((0,0,w,src.height));paste(im,src,O+COLX[c]-name_img(n,ink).width/2+w/2,O+rowy(r))
            else:paste(im,src,O+COLX[c],O+rowy(r))
    dr=ImageDraw.Draw(im)
    if 'scan' in sp:
        c,t0,t1=sp['scan'];p=clamp((T_-t0)/(t1-t0))
        if T_>=t0:
            y=O+rowy(0)+p*(rowy(6)-rowy(0));ov=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(ov).rounded_rectangle([O+COLX[c]-200,y-48,O+COLX[c]+200,y+48],18,fill=(255,224,80,90));im.alpha_composite(ov)
    if 'circle' in sp:
        c,r,t0,col=sp['circle'];p=clamp((T_-t0)/.45)
        if p>0:
            x,y=O+COLX[c],O+rowy(r)
            for k in range(3):dr.arc([x-185+k,y-66+k,x+185-k,y+60-k],-200,-200+380*eo(p),fill=col+(255,),width=5)
    if 'star' in sp:
        c,r,t0=sp['star'];p=clamp((T_-t0)/.25)
        if p>0:s_=eo(p)*(1+.25*math.sin(clamp(p)*math.pi));st_=star_img().resize((max(2,int(120*s_)),max(2,int(120*s_))),Image.BICUBIC);paste(im,st_,O+COLX[c]+190,O+rowy(r)-8)
    if 'pin' in sp and T_>=sp['pin']:
        p=eo(clamp((T_-sp['pin'])/.25));nt=Image.new('RGBA',(150,130),(0,0,0,0));nd=ImageDraw.Draw(nt)
        nd.rectangle([8,14,146,126],fill=(0,0,0,70));nd.rectangle([0,6,138,118],fill=(253,250,238,255));nd.polygon([(98,6),(138,6),(138,46)],fill=(225,215,195,255))
        for k in range(4):nd.line([(16,40+k*18),(112-k*14,40+k*18)],fill=(200,40,40,255),width=4)
        nd.ellipse([56,0,80,24],fill=(210,30,30,255));nt=nt.rotate(8,expand=True,resample=Image.BICUBIC)
        paste(im,nt.resize((max(2,int(nt.width*p)),max(2,int(nt.height*p)))),O+COLX['naughty']+150,O+rowy(0)+95)
    if 'stamp' in sp:
        txt,c,r,t0,col=sp['stamp']
        if T_>=t0:
            q=eo(clamp((T_-t0)/.12));s_=2.4-1.4*q;st_=stamp_img(txt,col);st_=st_.resize((int(st_.width*s_),int(st_.height*s_)),Image.BICUBIC);paste(im,st_,O+COLX[c]+(95 if c=='nice' else 70),O+rowy(r)+(78 if c=='nice' else 62),clamp((T_-t0)/.06))
    (fx,fy),s_=sp['focus'](clamp(u/max(d,1e-3)))
    if 'stamp' in sp and 0<=T_-sp['stamp'][3]<.3:a_=(1-(T_-sp['stamp'][3])/.3)*14;fx+=a_*math.sin(T_*90);fy+=a_*math.cos(T_*77)
    cw,ch=im.size;cx=540-(fx+O-cw/2)*s_;cy=860-(fy+O-ch/2)*s_
    arr=pil2np(im);arr=cv2.resize(arr,None,fx=s_,fy=s_,interpolation=cv2.INTER_AREA if s_<1 else cv2.INTER_LINEAR)
    fr=cork().copy();blit(fr,arr,cx,cy)
    if 'confetti' in sp and T_>=sp['confetti']:
        tq=T_-sp['confetti'];r=np.random.default_rng(21);cols=[(255,70,70),(255,210,60),(70,200,255),(90,230,120),(255,120,220),(255,255,255)]
        for k in range(120):
            x0=r.uniform(-100,W+100);vy=r.uniform(500,1100);vx=r.uniform(-260,260);y=-60+vy*tq*(1-.1*tq)+r.uniform(-300,0)*(k%2)
            if tq<.5 and k%2==0:y=860-r.uniform(200,700)*eo(tq/.5)+300*tq*tq;x0=540+(x0-540)*eo(tq/.5)*.9
            x=x0+vx*tq;a=r.uniform(0,6)+tq*r.uniform(4,12);w_,h_=r.uniform(10,20),r.uniform(18,34)
            pts=np.array([[x+math.cos(a)*dx-math.sin(a)*dy*abs(math.cos(tq*6+k)),y+math.sin(a)*dx+math.cos(a)*dy*abs(math.cos(tq*6+k))] for dx,dy in ((-w_/2,-h_/2),(w_/2,-h_/2),(w_/2,h_/2),(-w_/2,h_/2))],np.int32)
            cv2.fillPoly(fr,[pts],cols[k%6])
        if tq<.08:fr[:]=np.clip(fr.astype(np.int16)+70,0,255).astype(np.uint8)
    return fr
yy_,xx_=np.mgrid[0:H,0:W];VIG=(255*(1-.5*np.clip(((xx_-W/2)/(W*.7))**2+((yy_-H/2)/(H*.66))**2,0,1)**1.3)).astype(np.uint16)[...,None];del yy_,xx_
GR=[np.random.default_rng(k).normal(0,2.4,(H,W,1)).astype(np.int16) for k in range(4)]
TONE=dict(xmas=((1.04,.99,.92),.98),day=((1.,1.,1.02),.9),eve=((1.04,.98,.95),.85),night=((.9,.98,1.1),.7),lamp=((1.06,.97,.86),.8),dusk=((1.,.95,1.05),.85),morning=((1.08,1.0,.88),.92))
def hgrade(fr,i,tone):
    tint,sat=TONE.get(tone,((1,1,1),1.));f=fr.astype(np.float32);gy=f.mean(-1,keepdims=True);f=gy+(f-gy)*sat;f*=np.array(tint,np.float32)
    f=np.clip(f,0,255).astype(np.uint16);f=((f*VIG)>>8).astype(np.int16)+GR[(i//2)%4];return np.clip(f,0,255).astype(np.uint8)

FLAT={'n04','n06','n15','n17','n18'}
def frame(e,s,T_,i):
    u=T_-s['t0'];d=s['t1']-s['t0'];o=FN[s['name']](T_,u,d)
    if o.get('card'):return end_card(T_,u)
    if 'flat' in o:fr=hgrade(flat_frame(T_,u,d,o['flat']),i,'lamp')
    else:img,dep=e.render(o['dyn'].arr(),o['cam'],o['env']);fr=hgrade(img,i,o.get('tone','day'))
    if o.get('flicker'):fr=(fr.astype(np.float32)*flick(T_,.8,3)).astype(np.uint8)
    if 'clock' in o:blit(fr,clock_img(o['clock'][0]),540,260)
    if 'slip' in o:draw_slip(fr,T_,*o['slip'])
    if u<3/FPS and s['name']!='n01':
        z=1.03-.03*(u*FPS/3);fr=cv2.resize(fr,None,fx=z,fy=z,interpolation=cv2.INTER_LINEAR);oy=(fr.shape[0]-H)//2;ox=(fr.shape[1]-W)//2;fr=np.ascontiguousarray(fr[oy:oy+H,ox:ox+W])
    captions(fr,T_)
    if T_<.3:fr=(fr.astype(np.float32)*clamp(T_/.3)).astype(np.uint8)
    return fr
_E=None
def engine():
    global _E
    if _E is None:
        st,_=sets_holiday();_E=Engine();_E.static(st.arr())
    return _E
def run(mode,args):
    if mode=='sheet':
        e=engine();outs=[]
        for s in SH:
            T_=s['t0']+(s['t1']-s['t0'])*.65;fr=frame(e,s,T_,0)
            cv2.putText(fr,f"{s['name']} {T_:.2f}",(30,90),cv2.FONT_HERSHEY_SIMPLEX,2.4,(255,0,255),5);outs.append(cv2.resize(fr,(270,480),interpolation=cv2.INTER_AREA))
        while len(outs)%10:outs.append(np.zeros_like(outs[0]))
        cv2.imwrite('sheet.jpg',cv2.cvtColor(np.vstack([np.hstack(outs[k:k+10]) for k in range(0,len(outs),10)]),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,85]);e.close();return
    if mode=='still':
        e=engine()
        for a in args[0].split(','):
            nm,uu=a.split(':');s=[x for x in SH if x['name']==nm][0];T_=s['t0']+float(uu);fr=frame(e,s,T_,0);cv2.imwrite(f'still_{nm}_{float(uu):.2f}.jpg',cv2.cvtColor(fr,cv2.COLOR_RGB2BGR))
        e.close();return
    if mode=='render':
        names=args[0].split(',');need=[s for s in SH if s['name'] in names];os.makedirs('scenes',exist_ok=True)
        e=engine() if any(s['name'] not in FLAT|{'n20'} for s in need) else None
        for s in need:
            f0=int(round(s['t0']*FPS));f1=int(round(s['t1']*FPS));tmp=f"scenes/{s['name']}.tmp.mp4"
            p=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-g','60',tmp],stdin=subprocess.PIPE)
            for fi in range(f0,f1):p.stdin.write(frame(e,s,fi/FPS,fi).tobytes())
            p.stdin.close()
            if p.wait()==0:os.replace(tmp,f"scenes/{s['name']}.mp4");print(s['name'],f1-f0,'frames',flush=True)
        if e:e.close()
if __name__=='__main__':run(sys.argv[1],sys.argv[2:])
