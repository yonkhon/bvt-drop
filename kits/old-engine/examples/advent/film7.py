"""In this town... The Reflection (horror). python3 film5.py render h01,h02 | sheet | still h05:1.0"""
import sys,os,re,math,subprocess,numpy as np,cv2
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
import sys,os
sys.path.insert(0,os.environ.get('BVE_ENGINE',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','engine')))
from kit5 import *
from words_a import *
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
def door_(bb,ang):
    H_=T((HOUSE_X+3.,0,1.0))@Rm(rotY(-ang))
    bb.addM(H_@T((0,1.13,.625))@Sc((.07,2.25,1.25)),'#FFFFFF');bb.addM(H_@T((0,1.13,.625))@Sc((.075,1.9,.95)),'#F3F1EC')
    for sx in (-.06,.06):bb.addM(H_@T((sx,1.05,1.1))@Sc((.08,.08,.08)),'#F2C94C',mesh=SPH)
SH=[];FN={}
def shot(name,t0):
    def deco(f):SH.append(dict(name=name,t0=t0));FN[name]=f;return f
    return deco
X=HOUSE_X;SX=SCHOOL_X
def ENV_IN(lights,amb=1.,sun=(.5,.48,.44),sky=(.92,.93,1.),gnd=(.6,.56,.5)):return dict(SUNNY_IN,L=(.3,.9,.2),amb=amb,sun=sun,sky=sky,gnd=gnd,spec=.3,lights=lights)
BED_WARM=ENV_IN([((X,2.9,0),7.,(.6,.5,.38))],amb=.85)
BED_EVE=ENV_IN([((X-1.,2.2,-2.3),6.,(.22,.28,.45)),((X-1.5,2.4,2.),4.,(.35,.3,.24))],amb=.5,sun=(.2,.22,.3),sky=(.5,.55,.75),gnd=(.3,.28,.3))
STAIRS_DARK=dict(STAIRS,amb=.32,lights=[((SX_,4.6,SZ_+2.5),5.,(.4,.38,.42)),((SX_,2.2,SZ_-2.4),4.5,(.35,.38,.5))])
KID_CAL=(X-1.5,0.,1.95)
@shot('a01',0.)
def a01(T_,u,d):
    dy=B()
    for i,(lk,x,z0,v) in enumerate((('me',-1.2,-6.,1.),('k1',1.6,-12.,-.9),('pink',-2.6,-15.,1.1),('kid',.6,-20.,-1.))):
        o=char(dy,(x,.02,z0+v*T_),0. if v>0 else math.pi,lk,walk=wp(abs(v)*T_)+i,swing=.5,arms={'l':(-1.2,.1),'r':(-1.2,-.1)},expr='smile')
        p=(o['l'][:3,3]+o['r'][:3,3])/2;dy.add(tuple((p+np.array([0,.12,0])).tolist()),(.5,.36,.1),'#B3262E')
    cam=dict(eye=lerp((0,5.5,8.),(0,2.6,3.),eo(u/d)),tgt=lerp((0,.9,-12.),(0,1.6,-12.),ease(u/d)),fov=50)
    return dict(dyn=dy,cam=cam,env=DUSK,tone='dusk')
@shot('a02',wt('behind',0)-.08)
def a02(T_,u,d):
    dy=B();char(dy,KID_CAL,0.,'me',expr='smile',arms={'r':(-1.9,.1)})
    cam=dict(eye=lerp((X-.15,1.78,.95),(X-.3,1.74,1.15),ease(u/d)),tgt=(X-1.5,1.52,2.65),fov=50)
    return dict(dyn=dy,cam=cam,env=BED_WARM,tone='lamp',cal=dict(opened=[],opening=(1,wt('door',0))),cal_t0=wt('door',0)-.35)
@shot('a03',wt('day',0)-.08)
def a03(T_,u,d):
    dy=B();o=char(dy,KID_CAL,0.,'me',expr='happy',arms={'l':(-1.3,-.1),'r':(-1.3,.1)})
    cam=dict(eye=lerp((X-.15,1.78,.95),(X-.3,1.74,1.15),ease(u/d)),tgt=(X-1.5,1.52,2.65),fov=50)
    return dict(dyn=dy,cam=cam,env=BED_WARM,tone='lamp',slip=("You'll find a coin.",wt("you'll")-.05,'ink'))
@shot('a04',wt('found')-.3)
def a04(T_,u,d):
    dy=B();k=ease(u/.6)
    char(dy,(5.9,.16,-20.),-math.pi/2-.6,'me',lean=.45*k,arms={'r':(-.6*k,.05)},expr='happy')
    coin(dy,(5.25,.2+.3*k*clamp((u-.5)/.4),-20.45),T_)
    cam=dict(eye=lerp((3.1,1.55,-17.7),(3.3,1.5,-17.9),ease(u/d)),tgt=(5.55,.75,-20.3),fov=46)
    return dict(dyn=dy,cam=cam,env=dict(SUNNY,shc=(5.9,0,-20)),tone='day')
@shot('a05',wt('day',1)-.08)
def a05(T_,u,d):
    dy=B();char(dy,KID_CAL,0.,'me',expr='worried',arms={'l':(-1.3,-.1),'r':(-1.3,.1)})
    cam=dict(eye=lerp((X-.15,1.78,.95),(X-.3,1.74,1.15),ease(u/d)),tgt=(X-1.5,1.52,2.65),fov=50)
    return dict(dyn=dy,cam=cam,env=BED_WARM,tone='lamp',slip=("Your best friend will lie to you.",wt('your')-.05,'ink'))
@shot('a06',wt('he')-.2)
def a06(T_,u,d):
    dy=B()
    char(dy,(SX,0.,-3.5),math.pi/2,'me',expr='smile')
    o=char(dy,(SX+1.0,0.,-3.5),-math.pi/2,'k1',expr='happy',mouth=.3+.3*abs(math.sin(u*14)),arms={'l':(.55,.12),'r':(-.4,.0)})
    h=o['l'];dy.addM(h@T((0,-.04,0))@Rm(rotZ(.5))@Sc((.03,.14,.03)),'#F2C9A0');dy.addM(h@T((0,-.04,0))@Rm(rotZ(-.5))@Sc((.03,.14,.03)),'#F2C9A0')
    cam=dict(eye=lerp((SX+3.5,1.6,-2.35),(SX+3.3,1.55,-2.45),ease(u/d)),tgt=(SX+.45,1.2,-3.5),fov=46)
    return dict(dyn=dy,cam=cam,env=dict(SUNNY_IN,amb=1.0,sun=(.62,.6,.55),lights=[((SCHOOL_X,3.2,0),9.,(.45,.45,.42))]),tone='day')
@shot('a07',wt('by')-.08)
def a07(T_,u,d):
    dy=B();k=ease(u/d)
    char(dy,KID_CAL,0.,'me',expr='worried',arms={'r':(-1.2-.6*k,.1)},head=(0,-.1,0))
    cam=dict(eye=lerp((X+.6,1.7,.2),(X+.05,1.72,.85),k),tgt=(X-1.5,1.5,2.65),fov=50)
    return dict(dyn=dy,cam=cam,env=BED_EVE,tone='night')
@shot('a08',wt('but')-.08)
def a08(T_,u,d):
    dy=B();char(dy,KID_CAL,0.,'me',expr='shock')
    cam=dict(eye=lerp((X-.15,1.78,.95),(X-.3,1.74,1.15),0.),tgt=(X-1.5,1.52,2.65),fov=50)
    return dict(dyn=dy,cam=cam,env=BED_EVE,tone='night',cal=dict(opened=list(range(1,25)),dark24=True,zoom=(wt('door',1),1.7)),cal_t0=-9)
@shot('a09',wt('note',1)-.2)
def a09(T_,u,d):
    dy=B();char(dy,KID_CAL,0.,'me',expr='shock',arms={'l':(-1.3,-.1),'r':(-1.3,.1)})
    cam=dict(eye=lerp((X-.15,1.78,.95),(X-.3,1.74,1.15),ease(u/d)),tgt=(X-1.5,1.52,2.65),fov=50)
    return dict(dyn=dy,cam=cam,env=BED_EVE,tone='night',slip=("Don't open the\nfront door tonight.",wt("don't")-.05,'red'))
@shot('a10',wt('at')-.08)
def a10(T_,u,d):
    dy=B();frosted(dy,.7);k=clamp(u/1.3);kn=0.
    for j in range(3):
        q=(T_-KNOCK_T-j*.22)/.12
        if 0<=q<1:kn=math.sin(q*math.pi)
    px=FD_X+.8-.75*eo(k);pz=FD_Z+2.1-1.35*eo(k)
    char(dy,(px,0.,pz),math.pi-.3*(1-k),'me',walk=wp(1.1*eo(k)),swing=.5 if k<1 else 0.,expr='shock' if T_>KNOCK_T else 'neutral')
    sh=.004*kn
    cam=dict(eye=(FD_X-1.3,1.65,FD_Z+4.1),tgt=(FD_X+.25+sh,1.2,FD_Z+.6),fov=52)
    return dict(dyn=dy,cam=cam,env=LIVING_NIGHT(),tone='night',clock=('12:00 AM',1e9,1e9))
@shot('a11',MUM_T0-.1)
def a11(T_,u,d):
    dy=B();frosted(dy,.75,shadow=ease(u/1.2))
    cam=dict(eye=lerp((FD_X+.25,1.6,FD_Z+1.9),(FD_X+.12,1.68,FD_Z+1.2),ease(u/d)),tgt=(FD_X,1.6,FD_Z),fov=44)
    return dict(dyn=dy,cam=cam,env=LIVING_NIGHT(),tone='night')
@shot('a12',wt('it',1)-.08)
def a12(T_,u,d):
    dy=B();frosted(dy,.75,1.);k=ease(clamp((T_-wt('reached'))/1.2))
    char(dy,(FD_X+.05,0.,FD_Z+.75),math.pi,'me',expr='worried',arms={'l':(-.3-1.15*k,0.)})
    cam=dict(eye=lerp((FD_X+1.1,1.75,FD_Z+2.5),(FD_X+1.05,1.68,FD_Z+2.2),ease(u/d)),tgt=(FD_X+.22,1.1,FD_Z+.2),fov=48)
    return dict(dyn=dy,cam=cam,env=LIVING_NIGHT(),tone='night')
@shot('a13',wt('then')-.08)
def a13(T_,u,d):
    dy=B();frosted(dy,.75,1.);tf=wt('footsteps')
    char(dy,(FD_X+.05,0.,FD_Z+.75),math.pi,'me',expr='shock',eyes=.9 if T_>tf else 0.,arms={'l':(-1.45,0.)},head=(-.3*ease((T_-tf)/.4),0,0))
    cam=dict(eye=lerp((FD_X+1.12,1.72,FD_Z+.2),(FD_X+1.08,1.7,FD_Z+.26),ease(u/d)),tgt=(FD_X+.05,1.45,FD_Z+.75),fov=62)
    return dict(dyn=dy,cam=cam,env=LIVING_NIGHT(),tone='night')
@shot('a14',DONT_T0-.15)
def a14(T_,u,d):
    dy=B();z=SZ_+.55;m=.25+.3*abs(math.sin((T_-DONT_T0)*14)) if DONT_T0<=T_<DONT_T0+.7 else 0.
    char(dy,(SX_,stair_y(z),z),math.pi,'mom',expr='neutral',mouth=m,arms={'r':(-2.55,-.55)},eyes=0.)
    cam=dict(eye=lerp((SX_+.25,1.2,SZ_-3.4),(SX_+.18,1.42,SZ_-2.7),ease(u/d)),tgt=(SX_,stair_y(z)+1.55,z),fov=46)
    return dict(dyn=dy,cam=cam,env=STAIRS_DARK,tone='night')
@shot('a15',wt('mum',0)-.08)
def a15(T_,u,d):
    dy=B();frosted(dy,.75,1.);k=ease(u/.6)
    char(dy,(FD_X+.05,0.,FD_Z+.75),math.pi,'me',expr='shock',head=(1.45*k,0,0),arms={'l':(-1.2,0.)})
    cam=dict(eye=lerp((FD_X-2.3,1.62,FD_Z+2.5),(FD_X-2.0,1.6,FD_Z+2.2),ease(u/d)),tgt=(FD_X+.18,1.58,FD_Z+.6),fov=46)
    return dict(dyn=dy,cam=cam,env=LIVING_NIGHT(),tone='night')
@shot('a16',VEND+.45)
def a16(T_,u,d):return dict(card=True)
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
HL={'advent','tomorrow','coin','lie','scared','twenty-four','open','don\'t','front','midnight','knocked','mum\'s','footsteps','stairs','mum'}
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
def draw_slip(fr,T_,txt,t0,style):
    if T_<t0:return
    u=T_-t0;s_=1.+.25*math.exp(-u*9)*math.cos(u*16);im=slip_img(txt,style)
    if style=='red':s_*=1+.04*u
    im=cv2.resize(im,None,fx=s_,fy=s_,interpolation=cv2.INTER_LINEAR);blit(fr,im,540,760,clamp(u/.12))
@lru_cache(maxsize=4)
def bang_img(sz):
    im=Image.new('RGBA',(sz,sz),(0,0,0,0));d=ImageDraw.Draw(im);c=sz/2
    pts=[(c+math.cos(a)*r,c+math.sin(a)*r) for k in range(28) for a,r in [(k*math.pi/14,sz*.48 if k%2==0 else sz*.3)]]
    d.polygon(pts,fill=(255,214,40,255),outline=(60,30,0,255));f=F(FD+'InterDisplay-Black.otf',int(sz*.2))
    d.text((c,c),'BANG!',font=f,fill=(220,30,30,255),anchor='mm',stroke_width=6,stroke_fill=(255,255,255,255));return pil2np(im)
def draw_bang(fr,T_,tb):
    u=T_-tb
    if 0<=u<.45:
        s_=.6+.6*eo(u/.12);im=cv2.resize(bang_img(520),None,fx=s_,fy=s_);blit(fr,im,540,880,clamp((.45-u)/.15))
        if u<.06:fr[:]=np.clip(fr.astype(np.int16)+90,0,255).astype(np.uint8)
@lru_cache(maxsize=64)
def cal_base(opened,dark24):
    W_,H_=860,640;im=Image.new('RGBA',(W_+24,H_+24),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rounded_rectangle([16,18,W_+16,H_+18],18,fill=(0,0,0,90));d.rounded_rectangle([0,0,W_,H_],18,fill=(179,38,46,255))
    d.rectangle([0,0,W_,86],fill=(30,107,58,255));d.text((W_/2,44),'ADVENT',font=F(FD+'InterDisplay-Black.otf',58),fill=(255,236,170,255),anchor='mm')
    fn=F(FD+'InterDisplay-Black.otf',44);cw,ch=126,118
    for i in range(24):
        r,c=divmod(i,6);x=34+c*(cw+8);y=110+r*(ch+8);n=i+1
        if n in opened:
            d.rectangle([x,y,x+cw,y+ch],fill=(40,14,16,255) if not (dark24 and n==24) else (12,6,8,255))
            if dark24 and n==24:d.rectangle([x+30,y+40,x+cw-30,y+ch-36],fill=(255,240,200,255))
            else:d.rectangle([x+38,y+44,x+cw-38,y+ch-44],fill=(235,226,205,255))
        else:
            d.rectangle([x,y,x+cw,y+ch],fill=(247,215,116,255) if (r+c)%2 else (242,230,201,255));d.text((x+cw/2,y+ch/2),str(n),font=fn,fill=(120,30,30,255),anchor='mm')
    return pil2np(im)
def cal_layer(fr,T_,spec,t0):
    a=clamp((T_-t0)/.25) if t0>-5 else 1.
    if a<=0:return
    im=cal_base(tuple(spec.get('opened',[])),spec.get('dark24',False)).copy()
    if 'opening' in spec:
        n,ts=spec['opening'];p=clamp((T_-ts)/.5);i=n-1;r,c=divmod(i,6);x=34+c*134;y=110+r*126
        im[y:y+118,x:x+126]=(np.array([40,14,16,255])*1).astype(np.uint8)
        im[y+44:y+74,x+38:x+88]=np.array([235,226,205,255],np.uint8)
        w=int(126*(1-p));
        if w>2:im[y:y+118,x:x+w]=np.array([247,215,116,255],np.uint8)
    cx,cy=540,860;s_=1.
    if 'zoom' in spec:
        tz,zz=spec['zoom'];k=ease((T_-tz)/1.6);s_=1+(zz-1)*k;cx=540-325*s_*k+325*0;cy=860-215*s_*k
        if T_>tz+.3:
            g_=int(40+40*abs(math.sin(T_*9)));im[110+3*126:110+3*126+118,34+5*134:34+5*134+126,0]=np.clip(im[110+3*126:110+3*126+118,34+5*134:34+5*134+126,0].astype(int)+g_,0,255).astype(np.uint8)
    im=cv2.resize(im,None,fx=s_,fy=s_,interpolation=cv2.INTER_LINEAR);blit(fr,im,cx,cy,a)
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
TONE=dict(xmas=((1.04,.99,.92),.98),day=((1.,1.,1.02),.9),eve=((1.04,.98,.95),.85),night=((.9,.98,1.1),.7),lamp=((1.06,.97,.86),.8),dusk=((1.,.95,1.05),.85),morning=((1.08,1.0,.88),.92))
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
    if 'cal' in o:cal_layer(fr,T_,o['cal'],o.get('cal_t0',-9))
    if 'bang' in o:draw_bang(fr,T_,o['bang'])
    if 'slip' in o:draw_slip(fr,T_,*o['slip'])
    if 'black' in o:
        tb_,fd_=o['black'];a_=clamp((T_-tb_)/fd_)
        if a_>0:fr=(fr.astype(np.float32)*(1-a_)).astype(np.uint8)
    if u<3/FPS and s['name']!='a01':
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
        while len(outs)%9:outs.append(np.zeros_like(outs[0]))
        cv2.imwrite('sheet.jpg',cv2.cvtColor(np.vstack([np.hstack(outs[k:k+9]) for k in range(0,len(outs),9)]),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,85]);e.close();return
    if mode=='still':
        e=engine()
        for a in args[0].split(','):
            nm,uu=a.split(':');s=[x for x in SH if x['name']==nm][0];T_=s['t0']+float(uu);fr=frame(e,s,T_,0);cv2.imwrite(f'still_{nm}_{float(uu):.2f}.jpg',cv2.cvtColor(fr,cv2.COLOR_RGB2BGR))
        e.close();return
    if mode=='render':
        names=args[0].split(',');need=[s for s in SH if s['name'] in names];os.makedirs('scenes',exist_ok=True)
        e=engine() if any(s['name']!='a16' for s in need) else None
        for s in need:
            f0=int(round(s['t0']*FPS));f1=int(round(s['t1']*FPS));tmp=f"scenes/{s['name']}.tmp.mp4"
            p=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-g','60',tmp],stdin=subprocess.PIPE)
            for fi in range(f0,f1):p.stdin.write(frame(e,s,fi/FPS,fi).tobytes())
            p.stdin.close()
            if p.wait()==0:os.replace(tmp,f"scenes/{s['name']}.mp4");print(s['name'],f1-f0,'frames',flush=True)
        if e:e.close()
if __name__=='__main__':run(sys.argv[1],sys.argv[2:])
