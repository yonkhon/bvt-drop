"""In this town... The Reflection (horror). python3 film5.py render h01,h02 | sheet | still h05:1.0"""
import sys,os,re,math,subprocess,numpy as np,cv2
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
import sys,os
sys.path.insert(0,os.environ.get('BVE_ENGINE',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','engine')))
from kit4 import *
from words_x import *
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
X=HOUSE_X
ORDER=['uncle','aunty','old','mom','sis','me']
def table(dy,T_,skip=(),expr=None,laugh=0.,heads=None,arms=None,crowns=True):
    out={}
    for i,nm in enumerate(ORDER):
        if nm in skip:continue
        ex=(expr or {}).get(nm,'smile');m=laugh*(.45+.4*abs(math.sin(T_*15+i))) if laugh else 0.
        o=seat(dy,nm,expr=ex,mouth=m,head=(heads or {}).get(nm,(0,.05*math.sin(T_*7+i)*laugh,0)),arms=(arms or {}).get(nm,{'l':(-1.2,-.1),'r':(-1.2,.1)}),blink=blink(T_,i),jump=.02*abs(math.sin(T_*9+i))*laugh)
        if crowns:crown(dy,o,CROWN[i])
        out[nm]=o
    return out
def pull(dy,T_,a,b,tb,col):
    """a pulls with its 'r' hand, b with 'l' (neighbours on the same side). returns hands-based cracker + sparks"""
    oa,ob=a,b;sp=clamp((T_-tb)/.25)
    pa=oa['r'][:3,3];pb=ob['l'][:3,3]
    cracker(dy,pa,pb,col,split=1. if T_>=tb else 0.)
    if 0<=T_-tb<.35:
        mid=(pa+pb)/2;r=np.random.default_rng(3)
        for k in range(12):
            d=r.normal(0,1,3);d/=np.linalg.norm(d);p=mid+d*(.08+.6*eo((T_-tb)/.35))
            dy.add(tuple(p.tolist()),(.04,.04,.04),'#FFE08A',mesh=SPH,emis=4.)
def arms_pull(T_,tb,side):
    # arms reach toward neighbour, yank outward on the bang
    yank=.25*eo((T_-tb)/.15) if T_>=tb else 0.
    return {'r':(-1.45,.32-yank)} if side=='r' else {'l':(-1.45,.32-yank)}
@shot('x01',0.)
def x01(T_,u,d):
    dy=B();table(dy,T_,expr={'uncle':'happy','old':'happy'},laugh=.25)
    k=ease(u/d);cam=dict(eye=lerp((CX-3.25,2.75,CZ),(CX-2.8,2.5,CZ),k),tgt=lerp((CX+1.2,.85,CZ),(CX+.9,1.0,CZ),k),fov=58)
    return dict(dyn=dy,cam=cam,env=XMAS(),tone='xmas')
@shot('x02',wt('you')-.08)
def x02(T_,u,d):
    dy=B();tb=wt('paper',0);A={'aunty':arms_pull(T_,tb,'r'),'old':arms_pull(T_,tb,'l')}
    o=table(dy,T_,arms=A,expr={'aunty':'shock' if T_>tb else 'smile','old':'happy'})
    pull(dy,T_,o['aunty'],o['old'],tb,'#C62828')
    cam=dict(eye=lerp((CX+.55,2.2,CZ+1.75),(CX+.55,2.1,CZ+1.5),ease(u/d)),tgt=(CX+.55,1.35,CZ-.85),fov=50)
    return dict(dyn=dy,cam=cam,env=XMAS(),tone='xmas',bang=tb,slip=('This paper never lies.',tb+.15,'ink'))
@shot('x03',wt('uncle')-.08)
def x03(T_,u,d):
    dy=B();tb=wt('first');A={'uncle':arms_pull(T_,tb,'r'),'aunty':arms_pull(T_,tb,'l')}
    o=table(dy,T_,arms=A,expr={'uncle':'happy','aunty':'smile'})
    pull(dy,T_,o['uncle'],o['aunty'],tb,'#2E7D32')
    cam=dict(eye=lerp((CX-.55,2.2,CZ+1.75),(CX-.55,2.1,CZ+1.5),ease(u/d)),tgt=(CX-.55,1.35,CZ-.85),fov=50)
    return dict(dyn=dy,cam=cam,env=XMAS(),tone='xmas',bang=tb)
@shot('x04',wt('ate')-.12)
def x04(T_,u,d):
    dy=B();o=table(dy,T_,arms={'uncle':{'l':(-1.3,-.1),'r':(-1.3,.1)}},expr={'uncle':'happy'},laugh=.4)
    p=(o['uncle']['l'][:3,3]+o['uncle']['r'][:3,3])/2;dy.addM(T(tuple((p+np.array([0,.03,.05])).tolist()))@Rm(rotX(-1.))@Sc((.3,.01,.1)),'#FFFDF4')
    cam=dict(eye=lerp((CX-1.7,2.38,CZ+1.5),(CX-1.68,2.32,CZ+1.32),ease(u/d)),tgt=(CX-1.1,1.55,CZ-.85),fov=42)
    return dict(dyn=dy,cam=cam,env=XMAS(),tone='xmas',slip=("Ate Grandma's last pudding.",wt('ate')-.05,'ink'))
@shot('x05',wt('everyone')-.08)
def x05(T_,u,d):
    dy=B();table(dy,T_,expr={nm:'happy' for nm in ORDER},laugh=1.)
    cam=dict(eye=lerp((CX+2.9,2.4,CZ+2.4),(CX+2.6,2.25,CZ+2.1),ease(u/d)),tgt=(CX-.3,1.15,CZ),fov=56)
    return dict(dyn=dy,cam=cam,env=XMAS(),tone='xmas')
@shot('x06',wt("mum's")-.08)
def x06(T_,u,d):
    dy=B();o=table(dy,T_,arms={'mom':{'l':(-1.3,-.1),'r':(-1.3,.1)}},expr={'mom':'smile'},laugh=.15)
    p=(o['mom']['l'][:3,3]+o['mom']['r'][:3,3])/2;dy.addM(T(tuple((p+np.array([0,.03,-.05])).tolist()))@Rm(rotX(1.))@Sc((.3,.01,.1)),'#FFFDF4')
    cam=dict(eye=lerp((CX-1.7,2.38,CZ-1.5),(CX-1.68,2.32,CZ-1.32),ease(u/d)),tgt=(CX-1.1,1.55,CZ+.85),fov=42)
    return dict(dyn=dy,cam=cam,env=XMAS(),tone='xmas',slip=("Re-gifted Aunty's present...\nfrom last year.",wt('re-gifted')-.05,'ink'))
@shot('x07',wt('aunty')-.08)
def x07(T_,u,d):
    dy=B();tn=wt('not');table(dy,T_,expr={'aunty':'angry','uncle':'worried','old':'worried','mom':'worried'},heads={'mom':(0,.25,0)})
    pz=eo((T_-tn)/.15)
    cam=dict(eye=lerp((CX+.38,2.05,CZ+1.5),(CX+.36,2.0,CZ+1.3),ease(u/d)),tgt=(CX,1.58,CZ-.85),fov=44-9*pz)
    return dict(dyn=dy,cam=cam,env=XMAS(),tone='xmas')
@shot('x08',wt('then',0)-.08)
def x08(T_,u,d):
    dy=B();tb=BANG_T;A={'me':arms_pull(T_,tb,'r'),'sis':arms_pull(T_,tb,'l')}
    o=table(dy,T_,arms=A,expr={'me':'worried','sis':'neutral'})
    pull(dy,T_,o['me'],o['sis'],tb,'#6A1B9A')
    k=ease(u/d);cam=dict(eye=lerp((CX+.55,2.25,CZ-2.05),(CX+.55,2.05,CZ-1.75),k),tgt=(CX+.55,1.45,CZ+.85),fov=52)
    return dict(dyn=dy,cam=cam,env=XMAS(),tone='xmas',bang=tb)
@shot('x09',wt('fell')-.35)
def x09(T_,u,d):
    dy=B()
    f=eo(u/1.1);p=(CX+.55,1.45-.44*f,CZ+.45-.2*f)
    dy.addM(T(p)@Rm(rotY(u*3.))@Rm(rotX(.6*(1-f)))@Sc((.3,.01,.1)),'#FFFDF4')
    cam=dict(eye=(CX+.15,1.55,CZ-.3),tgt=(CX+.55,1.0,CZ+.3),fov=46)
    return dict(dyn=dy,cam=cam,env=XMAS(),tone='xmas')
@shot('x10',wt('whole')-.3)
def x10(T_,u,d):
    dy=B();tt_=CX+.55
    look={nm:(0,.35,0) for nm in ORDER};table(dy,T_,expr={nm:'worried' for nm in ORDER},heads=look)
    dy.addM(T((tt_,1.0,CZ+.25))@Rm(rotY(.5))@Sc((.3,.01,.1)),'#FFFDF4')
    cam=dict(eye=lerp((CX-3.0,2.5,CZ+.5),(CX-2.7,2.4,CZ+.4),ease(u/d)),tgt=(CX+.6,1.0,CZ),fov=54)
    return dict(dyn=dy,cam=cam,env=XMAS(.85),tone='xmas')
@shot('x11',wt('it',1)-.08)
def x11(T_,u,d):
    dy=B();table(dy,T_,expr={nm:'worried' for nm in ORDER},heads={nm:(0,.35,0) for nm in ORDER})
    dy.addM(T((CX+.55,1.0,CZ+.25))@Rm(rotY(.5))@Sc((.3,.01,.1)),'#FFFDF4')
    cam=dict(eye=lerp((CX+.6,1.6,CZ+.05),(CX+.58,1.45,CZ+.15),ease(u/d)),tgt=(CX+.55,1.0,CZ+.25),fov=40)
    return dict(dyn=dy,cam=cam,env=XMAS(.8),tone='xmas',slip=("Your sister is lying\nabout who she is.",wt('your')-.05,'red'))
@shot('x12',wt('she',1)-.08)
def x12(T_,u,d):
    dy=B();tg=wt('grabbed');tr=wt('ran');
    o=table(dy,T_,skip=('sis',),expr={'me':'shock','mom':'worried','old':'neutral','aunty':'worried','uncle':'worried'})
    x0,z0,yw=SEATS['sis'];k=clamp((T_-tr)/1.1)
    if T_<tr:
        st=ease((T_-tg)/.3);o2=char(dy,(x0,-.01+.01*st,z0+.15*st),yw,'sis',sit=1.-st,expr='angry',arms={'r':(-1.4*st-.2,0.)})
    else:
        px=x0+2.8*eo(k);pz=z0+.55;o2=char(dy,(px,0.,pz),math.pi/2,'sis',walk=wp(2.8*eo(k)),swing=1.3,lean=.15,expr='angry',arms={'r':(-1.5,0.)})
    crown(dy,o2,CROWN[4])
    cam=dict(eye=lerp((CX+3.05,1.95,CZ+2.5),(CX+2.9,1.9,CZ+2.35),ease(u/d)),tgt=(CX+.6,1.2,CZ+.9),fov=54)
    return dict(dyn=dy,cam=cam,env=XMAS(.85),tone='xmas')
@shot('x13',wt('mum')-.08)
def x13(T_,u,d):
    dy=B();table(dy,T_,skip=('sis',),expr={'mom':'sad','me':'worried'},heads={'mom':(0,.42,0)})
    cam=dict(eye=lerp((CX-1.75,2.3,CZ-1.35),(CX-1.7,2.25,CZ-1.15),ease(u/d)),tgt=(CX-1.1,1.5,CZ+.85),fov=40)
    return dict(dyn=dy,cam=cam,env=XMAS(.8),tone='xmas')
@shot('x14',wt('grandpa')-.08)
def x14(T_,u,d):
    dy=B();t0=wt("it's");t1=we('knew');m=.3+.3*abs(math.sin((T_-t0)*17)) if t0<=T_<=t1 else 0.
    table(dy,T_,skip=('sis','old'))
    o=seat(dy,'old',expr='neutral',mouth=m,lean=.1,head=(0,.1,0));crown(dy,o,CROWN[2])
    k=ease(u/d);f=.65+.35*flick(T_,.4,5)
    cam=dict(eye=lerp((CX+1.7,2.38,CZ+1.5),(CX+1.68,2.3,CZ+1.28),k),tgt=(CX+1.1,1.58,CZ-.85),fov=42)
    return dict(dyn=dy,cam=cam,env=XMAS(f),tone='xmas')
def hall(dy,T_,ang=0.):
    door_(dy,ang)
@shot('x15',wt('that')-.08)
def x15(T_,u,d):
    dy=B();door_(dy,0.);tk=wt('knocked');kn=0.
    for k in range(3):
        q=(T_-tk-k*.17)/.14
        if 0<=q<1:kn=math.sin(q*math.pi)
    char(dy,(X+3.95,0.,1.65),-math.pi/2,'me',arms={'r':(-1.75+.35*kn if T_>tk-.25 else -.2,-.05)},expr='worried',head=(.1,0,0))
    cam=dict(eye=lerp((X+3.3,1.85,4.9),(X+3.3,1.8,4.55),ease(u/d)),tgt=(X+3.65,1.55,1.65),fov=46)
    return dict(dyn=dy,cam=cam,env=HALL_NIGHT(),tone='night')
@shot('x16',wt('she',2)-.08)
def x16(T_,u,d):
    dy=B();ang=1.05*ease(u/max(d,1e-3));door_(dy,ang)
    char(dy,(X+3.95,0.,1.65),-math.pi/2,'me',expr='worried')
    char(dy,(X+2.25,0.,1.6),math.pi/2,'sis',expr='neutral',eyes=0.)
    cam=dict(eye=lerp((X+5.0,1.8,2.55),(X+4.75,1.75,2.35),ease(u/d)),tgt=(X+3.0,1.55,1.6),fov=46)
    return dict(dyn=dy,cam=cam,env=HALL_NIGHT(.9),tone='night')
@shot('x17',SIS_T0-.15)
def x17(T_,u,d):
    dy=B();door_(dy,1.05);m=.25+.3*abs(math.sin(u*15)) if u<3.2 else 0.
    char(dy,(X+2.25,0.,1.6),math.pi/2,'sis',expr='neutral',mouth=m,eyes=0.,head=(0,-.03,0))
    k=ease(u/d);cam=dict(eye=lerp((X+3.75,1.75,1.75),(X+3.5,1.74,1.68),k),tgt=(X+2.25,1.72,1.6),fov=40)
    return dict(dyn=dy,cam=cam,env=HALL_NIGHT(.75),tone='night')
@shot('x18',wt('then',1)-.08)
def x18(T_,u,d):
    dy=B();door_(dy,1.05);to=wt('out')
    char(dy,(X+3.95,0.,1.65),-math.pi/2,'me',expr='shock')
    f=1. if T_<to-.9 else (flick(T_,.9,9) if T_<to else 0.)
    cam=dict(eye=(X+2.6,1.72,1.75),tgt=(X+3.95,1.7,1.65),fov=42)
    return dict(dyn=dy,cam=cam,env=HALL_NIGHT(max(f,0.)),tone='night',black=(to,.15))
@shot('x19',VEND+.45)
def x19(T_,u,d):return dict(card=True)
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
HL={'truth','cracker','pudding','not','lying','silent','knew','out','paper','christmas','rule','sister'}
CW=[dict(t=re.sub(r'^\.+','',w).strip(','),s=g(s),e=g(e)) for w,s,e in N]
for i,c in enumerate(CW):c['e2']=min(CW[i+1]['s'] if i+1<len(CW) else 1e9,c['e']+.35)
@lru_cache(maxsize=512)
def cap_img(word,hl):
    f=F(FD+'InterDisplay-Black.otf',92);sw=10;pad=sw+14;bb_=f.getbbox(word,stroke_width=sw)
    im=Image.new('RGBA',(bb_[2]-bb_[0]+2*pad,bb_[3]-bb_[1]+2*pad+8),(0,0,0,0));d=ImageDraw.Draw(im)
    d.text((pad-bb_[0],pad-bb_[1]+7),word,font=f,fill=(0,0,0,160),stroke_width=sw,stroke_fill=(0,0,0,160))
    d.text((pad-bb_[0],pad-bb_[1]),word,font=f,fill=(255,214,40,255) if hl else (255,255,255,255),stroke_width=sw,stroke_fill=(0,0,0,255));return pil2np(im)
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
    if 'bang' in o:draw_bang(fr,T_,o['bang'])
    if 'slip' in o:draw_slip(fr,T_,*o['slip'])
    if 'black' in o:
        tb_,fd_=o['black'];a_=clamp((T_-tb_)/fd_)
        if a_>0:fr=(fr.astype(np.float32)*(1-a_)).astype(np.uint8)
    if u<3/FPS and s['name']!='x01':
        z=1.03-.03*(u*FPS/3);fr=cv2.resize(fr,None,fx=z,fy=z,interpolation=cv2.INTER_LINEAR);oy=(fr.shape[0]-H)//2;ox=(fr.shape[1]-W)//2;fr=np.ascontiguousarray(fr[oy:oy+H,ox:ox+W])
    captions(fr,T_)
    if T_<.3:fr=(fr.astype(np.float32)*clamp(T_/.3)).astype(np.uint8)
    return fr
_E=None
def engine():
    global _E
    if _E is None:
        st,_=sets_xmas();_E=Engine();_E.static(st.arr())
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
        e=engine() if any(s['name']!='x19' for s in need) else None
        for s in need:
            f0=int(round(s['t0']*FPS));f1=int(round(s['t1']*FPS));tmp=f"scenes/{s['name']}.tmp.mp4"
            p=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-g','60',tmp],stdin=subprocess.PIPE)
            for fi in range(f0,f1):p.stdin.write(frame(e,s,fi/FPS,fi).tobytes())
            p.stdin.close()
            if p.wait()==0:os.replace(tmp,f"scenes/{s['name']}.mp4");print(s['name'],f1-f0,'frames',flush=True)
        if e:e.close()
if __name__=='__main__':run(sys.argv[1],sys.argv[2:])
