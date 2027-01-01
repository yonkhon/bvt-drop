"""The Naughty List PART 2. python3 film9.py render n01,n02 | sheet | still n05:1.0"""
import sys,os,re,math,subprocess,numpy as np,cv2
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
import sys,os
sys.path.insert(0,os.environ.get('BVE_ENGINE',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','engine')))
from kit5 import *
from words_p2 import *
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
sys.path.insert(1,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','naughty'))
import film8 as P1
from scipy.io import wavfile as _wf
_sr,_ew=_wf.read(os.path.join(os.path.dirname(os.path.abspath(__file__)),'emma.wav'));_ew=np.abs(_ew.astype(np.float32));_hop=_sr//30
_EENV=np.array([_ew[i:i+_hop].mean() for i in range(0,len(_ew),_hop)]);_EENV/=_EENV.max()+1e-9
def emma_mouth(t):
    i=int((t-EMMA_T0)*30)
    return float(np.clip(_EENV[i]*2.2-.15,0,.8)) if 0<=i<len(_EENV) else 0.


@lru_cache(maxsize=1)
def follow_img():
    f=F(FD+'InterDisplay-Black.otf',70);txt='FOLLOW FOR MORE';w=int(f.getlength(txt))+100;im=Image.new('RGBA',(w+20,150),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rounded_rectangle([10,10,w+10,140],65,fill=(255,214,64,255));d.text((w/2+10,77),txt,font=f,fill=(22,24,58,255),anchor='mm');return pil2np(im)
SH=[];FN={}
def shot(name,t0):
    def deco(f):SH.append(dict(name=name,t0=t0));FN[name]=f;return f
    return deco
X=HOUSE_X;K=11.;BX_,BZ=BOARD[0],BOARD[2]
def ENV_IN(lights,amb=1.,sun=(.5,.48,.44),sky=(.92,.93,1.),gnd=(.6,.56,.5)):return dict(SUNNY_IN,L=(.3,.9,.2),amb=amb,sun=sun,sky=sky,gnd=gnd,spec=.3,lights=lights)
BED_NIGHT=ENV_IN([((X-1.,2.2,-2.3),6.,(.22,.28,.5)),((X+.6,2.4,.3),4.5,(.75,.55,.32))],amb=.5,sun=(.16,.18,.28),sky=(.5,.55,.75),gnd=(.28,.26,.3))
BED_MOON=ENV_IN([((X-1.,2.3,-2.4),6.5,(.35,.42,.75)),((X+1.6,1.6,-1.6),3.,(.3,.3,.45))],amb=.5,sun=(.12,.14,.25),sky=(.4,.45,.7),gnd=(.2,.2,.26))
HALL_N=ENV_IN([((X+5,2.9,2.5),5.,(.62,.5,.36)),((X+5,2.9,5.5),4.,(.4,.36,.3))],amb=.55,sun=(.14,.14,.2),sky=(.5,.52,.7),gnd=(.3,.28,.3))
LIVING_W=dict(LIVING,amb=.85)
NIGHT_S=dict(P1.NIGHT_T,amb=.42,lights=[((BX_+1.3,2.6,BZ+.4),6.,(1.25,.95,.6)),((BX_+3.5,3.,BZ-3.),5.,(.6,.45,.32)),((-3.,3.2,-20.),7.,(.9,.7,.45)),((3.,3.2,-6.),7.,(.9,.7,.45))])
def fairy(dy,t,on=1.):
    for k in range(13):
        z=BZ-.95+k*.158;y=2.28-.05*math.sin(k*1.1);c=['#FF4D4D','#FFD54A','#4DD0FF','#66FF8A'][k%4]
        dy.add((BX_+.12,y,z),(.07,.07,.07),c,mesh=SPH,emis=(1.8+.8*math.sin(t*5+k))*on)
def street_lights(dy,t):
    """fairy lights along the house fronts and a couple of decorated trees, for night street shots"""
    cols=['#FF4D4D','#FFD54A','#4DD0FF','#66FF8A','#FF8AD8']
    for s in (-1,1):
        for k in range(46):
            z=-34+k*.75;dy.add((s*9.7,2.9+.15*math.sin(k*.9),z),(.2,.2,.2),cols[k%5],mesh=SPH,emis=1.7+.7*math.sin(t*4+k*.7+s))
def glow_paper(dy,a):dy.add((BX_+.1,1.55,BZ),(.015,1.0,1.4),'#FFF0B0',emis=2.2*a)
def to_yaw(p,q):return math.atan2(q[0]-p[0],q[2]-p[2])
def pen(b,M,t,spark=1.):
    b.addM(M@T((0,-.3,.08))@Rm(rotX(math.pi/2-.4))@Sc((.05,.34,.05)),'#9B3DE0',mesh=CYL,emis=.6)
    b.addM(M@T((0,-.3,.08))@Rm(rotX(math.pi/2-.4))@T((0,.19,0))@Sc((.055,.06,.055)),'#E9D2FF',mesh=CYL,emis=.8)
    for k in range(int(6*spark)):
        a=k*1.9+t*3;b.addM(M@T((.12*math.sin(a),-.3+.12*math.cos(a*1.3),.08+.1*math.cos(a)))@Sc((.025,.025,.025)),'#F4D9FF',mesh=SPH,emis=2.5*(.5+.5*math.sin(t*9+k)))
def pen_on_desk(b,p,t):
    x,y,z=p;b.add((x,y,z),(.05,.05,.36),'#9B3DE0',mesh=CYL,emis=.7);b.add((x,y,z-.2),(.055,.055,.06),'#E9D2FF',mesh=CYL,emis=.9)
    for k in range(9):
        a=k*2.3+t*2.;b.add((x+.14*math.sin(a),y+.05+.08*abs(math.sin(a*1.7+t)),z+.18*math.cos(a)),(.022,.022,.022),'#F4D9FF',mesh=SPH,emis=2.8*(.5+.5*math.sin(t*8+k)))
def phone(b,M,lit=1.):
    b.addM(M@T((0,-.3,.1))@Rm(rotX(-.9))@Sc((.16,.3,.025)),'#1C1C22');b.addM(M@T((0,-.3,.1))@Rm(rotX(-.9))@T((0,0,.014))@Sc((.14,.27,.005)),'#CFE8FF',emis=1.6*lit)
def gift(b,M,col='#2F9E5B'):
    b.addM(M@T((0,-.34,.25))@Sc((.38,.3,.38)),col);b.addM(M@T((0,-.34,.25))@Sc((.4,.32,.08)),'#FFD54A');b.addM(M@T((0,-.34,.25))@Sc((.08,.32,.4)),'#FFD54A')
def extras_walk(dy,T_,pts):
    for i,(lk,x,z0,dz,yw) in enumerate(pts):char(dy,(x,.16,z0+dz*T_*.4),yw,lk,walk=wp(abs(dz)*T_*.4),swing=.6,expr='smile')
# ------------------------------------------------ title + recap (Part 1 shots, frozen-ish, sepia)
@shot('p00',0.)
def p00(T_,u,d):return dict(title=True)
def p1shot(name,T1):
    s=[x for x in P1.SH if x['name']==name][0];return P1.FN[name](T1,T1-s['t0'],s['t1']-s['t0'])
@shot('p01',wt('previously')-.05)
def p01(T_,u,d):
    T1=P1.STAMP_T-.25+min(u,1.2)*.9;o=p1shot('n06',T1);o['fx']='sepia';o['p1']=True;o['T1']=T1;return o
@shot('p02',wt('on',1)-.06)
def p02(T_,u,d):
    T1=P1.NICE_T-.15+u*.7;o=p1shot('n15',T1);o['fx']='sepia';o['p1']=True;o['T1']=T1;return o
@shot('p03',wt('but',0)-.06)
def p03(T_,u,d):
    off=P1.wt('she',0)-wt('she',0);T1=T_+off;o=p1shot('n18',T1);o['fx']='sepia';o['p1']=True;o['T1']=T1;o['slip']=('"She knows what\nshe did."',wt('she',0)-.06,'red',1080,1.3);return o
# ------------------------------------------------ present: Christmas Eve night
@shot('p04',wt('so')-.06)
def p04(T_,u,d):
    dy=B();street_lights(dy,T_);extras_walk(dy,T_,[('n1',5.6,-26.,1.,0.),('k2',5.9,-24.6,1.,0.),('n2',-5.8,-15.,-1.,math.pi)])
    cam=dict(eye=lerp((-1.2,3.6,-40.),(-.9,3.2,-37.5),ease(u/d)),tgt=(0.,2.,-14.),fov=46)
    return dict(dyn=dy,cam=cam,env=dict(NIGHT_S,amb=.6,lights=NIGHT_S['lights']+[((-6.,3.5,-30.),9.,(.9,.7,.45)),((6.,3.5,-24.),9.,(.9,.7,.45))]),tone='eve',clock=('CHRISTMAS EVE',1e9,1e9))
ME_R=(X+.3,0.,.2)
@shot('p05',wt('i',1)-.06)
def p05(T_,u,d):
    dy=B();k=ease(u/.6)
    char(dy,(X+.9-1.0*eo(u/d),0.,.4),-math.pi/2+.4,'me',walk=wp(1.0*eo(u/d)),swing=.5,expr='worried',head=(.2,0,0))
    cam=dict(eye=lerp((X+.6,1.8,2.78),(X+.5,1.78,2.6),ease(u/d)),tgt=(X+.1,1.35,.2),fov=56)
    return dict(dyn=dy,cam=cam,env=BED_NIGHT,tone='lamp',label=('JAKE',T_-u+.2))
SEAT_BED=(X-.95,.28,-1.15)
@shot('p06',wt('i',2)-.06)
def p06(T_,u,d):
    dy=B();o=char(dy,SEAT_BED,math.pi/2,'me',sit=1.,expr='worried',head=(0,.25,0),arms={'l':(-1.05,-.2),'r':(-1.05,-.2)})
    phone(dy,o['r'])
    cam=dict(eye=lerp((X+.95,1.6,-.2),(X+.75,1.58,-.4),ease(u/d)),tgt=(X-.95,1.55,-1.15),fov=48)
    return dict(dyn=dy,cam=cam,env=dict(BED_NIGHT,lights=BED_NIGHT['lights']+[((X-.5,1.3,-1.15),1.6,(.4,.6,.9))]),tone='lamp')
def phone_focus(T_):
    z0=wt('zoomed');kf=[(0,(460,650),.95),(z0+.1,(460,650),.95),(z0+1.0,(690,566),2.3),(wt('every')-.05,(690,566),2.4),(wt('every')+.5,(250,520),1.6),(wt('mine')-.05,(250,520),1.65),(wt('mine')+.35,(690,566),2.7),(1e9,(690,566),2.9)]
    for (ta,pa,sa),(tb,pb,sb) in zip(kf,kf[1:]):
        if T_<=tb:
            q=ease((T_-ta)/max(tb-ta,1e-3));return (pa[0]+(pb[0]-pa[0])*q,pa[1]+(pb[1]-pa[1])*q),sa+(sb-sa)*q
@shot('p07',wt('zoomed')-.08)
def p07(T_,u,d):return dict(flat=dict(st='a',phone=True,glitter=('JAKE',),boost=wt('purple',0)-.05,focus=lambda k:phone_focus(T_)))
@shot('p08',wt('froze')-.08)
def p08(T_,u,d):
    dy=B();o=char(dy,SEAT_BED,math.pi/2,'me',sit=1.,expr='shock',eyes=.9,mouth=.35,head=(0,.1,0),arms={'l':(-1.1,-.2),'r':(-1.1,-.2)});phone(dy,o['r'])
    cam=dict(eye=lerp((X+.45,1.7,-1.0),(X+.3,1.68,-1.05),eo(u/.4)),tgt=(X-.95,1.68,-1.15),fov=44)
    return dict(dyn=dy,cam=cam,env=dict(BED_NIGHT,lights=BED_NIGHT['lights']+[((X-.4,1.3,-1.15),1.6,(.45,.65,1.))]),tone='lamp')
@shot('p07b',wt('every')-.08)
def p07b(T_,u,d):return dict(flat=dict(st='a',phone=True,glitter=('JAKE',),boost=wt('purple',0)-.05,focus=lambda k:phone_focus(T_)))
@shot('p09',wt('and',1)-.06)
def p09(T_,u,d):
    dy=B();pen_on_desk(dy,(X+1.35,.815,-2.3),T_)
    dy.add((X+2.05,.9,-2.4),(.14,.2,.14),'#4A90D9',mesh=CYL);[dy.add((X+2.05+.03*k,1.05,-2.4),(.02,.18,.02),c,mesh=CYL) for k,c in enumerate(('#E05A5A','#F2C94C','#66BB6A'))]
    dy.add((X+.95,.95,-2.5),(.3,.36,.04),'#F2E6C9');dy.add((X+.95,.95,-2.475),(.24,.3,.01),'#B8E0D2')
    cam=dict(eye=lerp((X+1.95,1.25,-1.45),(X+1.7,1.08,-1.75),ease(u/d)),tgt=(X+1.38,.84,-2.3),fov=40)
    return dict(dyn=dy,cam=cam,env=BED_MOON,tone='night')
EM_H=(X+5.,0.,3.4);ME_H=(X+5.,0.,2.15)
@shot('p10',wt('emma',2)-.06)
def p10(T_,u,d):
    dy=B();k=ease(u/.5)
    char(dy,EM_H,math.pi-1.2*(1-k),'sis',expr='neutral',head=(.3*(1-k),0,0),blink=blink(T_,2))
    cam=dict(eye=lerp((X+5.05,1.62,1.85),(X+5.03,1.62,2.05),ease(u/d)),tgt=(X+5.,1.58,3.4),fov=42)
    return dict(dyn=dy,cam=cam,env=HALL_N,tone='eve',label=('EMMA',T_-u+.15))
@shot('p11',wt('showed')-.06)
def p11(T_,u,d):
    dy=B();k=ease(u/.5);o=char(dy,ME_H,0.,'me',expr='angry',arms={'r':(-1.45*k,-.1)});phone(dy,o['r'])
    char(dy,EM_H,math.pi,'sis',expr='worried',head=(0,.15*k,0))
    cam=dict(eye=lerp((X+6.6,1.85,6.2),(X+6.5,1.82,6.0),ease(u/d)),tgt=(X+5.,1.35,2.8),fov=44)
    return dict(dyn=dy,cam=cam,env=HALL_N,tone='eve')
@shot('p12',wt('she',2)-.06)
def p12(T_,u,d):
    dy=B();char(dy,EM_H,math.pi,'sis',expr='sad',head=(.15,.3,0),eyes=0.,blink=blink(T_,4))
    cam=dict(eye=lerp((X+5.12,1.62,2.0),(X+5.08,1.6,2.2),ease(u/d)),tgt=(X+5.,1.5,3.4),fov=40)
    return dict(dyn=dy,cam=cam,env=HALL_N,tone='eve')
# ------------------------------------------------ flashback (blue): the night before Dec 1st
EM_BED=(X-.95,.28,-1.15)
@shot('p13',wt('night')-.2)
def p13(T_,u,d):
    dy=B();k=ease((u-.6)/.5);char(dy,EM_BED,math.pi/2,'sis',sit=1.,expr='neutral',head=(-.6*k,0,0),eyes=.4,blink=0.)
    cam=dict(eye=lerp((X+1.2,1.7,.5),(X+1.0,1.68,.3),ease(u/d)),tgt=(X-.95,1.6,-1.15),fov=46)
    return dict(dyn=dy,cam=cam,env=BED_MOON,tone='night',fx='blue',clock=('NOV 30 · 11:58 PM',1e9,1e9))
@shot('p14',wt('grabbed')-.06)
def p14(T_,u,d):
    dy=B();q=eo((u-.35)/.4);pen_on_desk(dy,(X+1.35,.815+1.3*q,-2.3+.35*q),T_)
    for k in range(8):
        tq=clamp(q-.08*k)
        if 0<tq<1:dy.add((X+1.35+.05*math.sin(k*2),.815+1.3*tq,-2.3+.35*tq),(.03,.03,.03),'#F4D9FF',mesh=SPH,emis=2.5)
    cam=dict(eye=lerp((X+1.95,1.25,-1.45),(X+1.85,1.3,-1.55),ease(u/d)),tgt=(X+1.38,.95+.3*q,-2.25),fov=44)
    return dict(dyn=dy,cam=cam,env=BED_MOON,tone='night',fx='blue')
@shot('p15',wt('snuck')-.06)
def p15(T_,u,d):
    dy=B();street_lights(dy,T_);fairy(dy,T_,.8);q=eo(u/d)
    p=(-3.4-1.9*q,.16 if q>.25 else 0.,-9.2-2.4*q);o=char(dy,p,to_yaw(p,(BX_,0,BZ)),'sis',walk=wp(3.*q),swing=.35,lean=.15,expr='smile',arms={'r':(-.5,-.1)});pen(dy,o['r'],T_,.6)
    cam=dict(eye=lerp((.2,2.3,-5.6),(-1.6,2.1,-7.6),ease(u/d)),tgt=lerp((-3.6,1.2,-9.6),(-5.6,1.3,-11.7),ease(u/d)),fov=50)
    return dict(dyn=dy,cam=cam,env=NIGHT_S,tone='night',fx='blue')
@shot('p16',wt('wrote')-.06)
def p16(T_,u,d):return dict(flat=dict(st='a',glitter=('JAKE',),write=('JAKE',wt('my',2)-.15),focus=lambda k:((690,520),1.9+.15*k)),fx='blue')
# ------------------------------------------------ present again: why?
@shot('p17',wt('asked')-.1)
def p17(T_,u,d):
    dy=B();char(dy,ME_H,0.,'me',expr='sad',head=(0,-.05,0),mouth=speaking(T_,wt('asked')-.1,we('why')),blink=blink(T_,1))
    cam=dict(eye=lerp((X+4.92,1.62,3.25),(X+4.95,1.6,3.05),ease(u/d)),tgt=(X+5.,1.55,2.15),fov=42)
    return dict(dyn=dy,cam=cam,env=HALL_N,tone='eve')
@shot('p18',EMMA_T0-.2)
def p18(T_,u,d):
    dy=B();char(dy,EM_H,math.pi,'sis',expr='sad',head=(-.1,.1,.06),mouth=emma_mouth(T_),blink=blink(T_,3))
    cam=dict(eye=lerp((X+5.1,1.62,2.05),(X+5.05,1.62,2.35),ease(u/d)),tgt=(X+5.,1.56,3.4),fov=40)
    return dict(dyn=dy,cam=cam,env=HALL_N,tone='eve')
GPL=(LX-.1,0.,LZ-.3);JKL=(LX+.6,0.,LZ-.05)
@shot('p19',EMMA_GP-.12)
def p19(T_,u,d):
    dy=B();k=ease(u/.6);og=char(dy,GPL,to_yaw(GPL,JKL),'old',expr='happy',arms={'l':(-1.25,-.15),'r':(-1.25,-.15)},mouth=.2)
    gift(dy,og['l'])
    char(dy,JKL,to_yaw(JKL,GPL),'me',expr='happy',jump=.12*abs(math.sin(T_*7)),arms={'l':(-1.3*k,.1),'r':(-1.3*k,.1)})
    cam=dict(eye=lerp((LX-.3,1.8,LZ+2.3),(LX-.25,1.76,LZ+2.1),ease(u/d)),tgt=(LX+.25,1.25,LZ-.15),fov=52)
    return dict(dyn=dy,cam=cam,env=LIVING_W,tone='eve',fx='sepia')
@shot('p20',wt("santa's",1)-.06)
def p20(T_,u,d):return dict(flat=dict(st='a',swap=wt('swapped')-.1,glitter=('JAKE',) if T_<wt('swapped') else (),focus=lambda k:((460,600),1.2+.12*k)))
@shot('p21',wt('then',1)-.06)
def p21(T_,u,d):
    dy=B();fairy(dy,T_);gk=clamp((T_-wt('glowing')+.2)/.4);glow_paper(dy,gk*(.75+.25*math.sin(T_*7)))
    char(dy,(-5.35,.16,-12.55),-math.pi/2+.25,'me',expr='shock' if gk>.5 else 'worried',eyes=.8*gk)
    char(dy,(-5.35,.16,-11.45),-math.pi/2-.25,'sis',expr='shock' if gk>.5 else 'worried',eyes=.8*gk)
    cam=dict(eye=lerp((-1.9,1.85,-10.4),(-2.5,1.8,-11.0),ease(u/d)),tgt=(-6.2,1.45,-12.),fov=48)
    env=dict(NIGHT_S,lights=NIGHT_S['lights']+[((BX_+.6,1.6,BZ),4.,(1.3*gk,1.05*gk,.5*gk))])
    return dict(dyn=dy,cam=cam,env=env,tone='night',clock=('12:00 AM',1e9,1e9))
@shot('p22',wt('both')-.06)
def p22(T_,u,d):return dict(flat=dict(st='b',fade=wt('fade')-.6,glow=0.,focus=lambda k:((460,520),1.3+.1*k)))
@shot('p23',wt('and',3)-.06)
def p23(T_,u,d):return dict(flat=dict(st='b',fade=-10.,glow=0.,pin2=wt('note',1)-.05,focus=lambda k:((460,700),1.05)),slip=('Fix it together...\nbefore Christmas morning.',wt('fix')-.08,'red',1080,1.15))
@shot('p24',VEND+.25)
def p24(T_,u,d):
    dy=B();fairy(dy,T_,.6);glow_paper(dy,.35+.2*math.sin(T_*6));k=ease((u-.2)/.5)
    char(dy,(-5.35,.16,-12.55),-math.pi/2+.25+1.0*k,'me',expr='worried',head=(.4*k,0,0))
    char(dy,(-5.35,.16,-11.45),-math.pi/2-.25-1.0*k,'sis',expr='worried',head=(-.4*k,0,0))
    cam=dict(eye=lerp((-1.2,1.75,-12.0),(-1.6,1.72,-12.0),ease(u/d)),tgt=(-5.35,1.6,-12.0),fov=44)
    return dict(dyn=dy,cam=cam,env=NIGHT_S,tone='night')
@shot('p25',VEND+.25+REACT)
def p25(T_,u,d):return dict(card=True)
SH.sort(key=lambda s:s['t0'])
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
HL={'naughty','nice','emma','froze','purple','glitter','pen','asleep','why','swapped','midnight','glowing','fade','together','christmas','knew'}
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
    im=card_img('PART 3?',190);gl=r.random()<.22;dx=int(r.integers(-18,18)) if gl else 0
    if gl:
        for off,t in ((-14,(1,0,0)),(14,(0,1,1))):
            t_=im.copy();t_[...,:3]=(t_[...,:3]*np.array(t)).astype(np.uint8);blit(fr,t_,540+off+dx,900,.7*a)
    blit(fr,im,540+dx,900,a)
    if u>.45:
        fm=follow_img();s2=1+.12*math.exp(-(u-.45)*9)*math.cos((u-.45)*20);blit(fr,cv2.resize(fm,None,fx=s2,fy=s2),540,1110,clamp((u-.45)/.15))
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
    im=paper_base().copy();ink=(38,38,58,255);sw=sp.get('swap')
    def pos(st,n):
        for c in ('nice','naughty'):
            if n in NAMES[st][c]:return c,NAMES[st][c].index(n)
    if sw is not None:
        p=ease((T_-sw)/.9);items=[]
        for n in NAMES['a']['nice']+NAMES['a']['naughty']:
            ca,ra=pos('a',n);cb,rb=pos('b',n);xa,ya=COLX[ca],rowy(ra);xb,yb=COLX[cb],rowy(rb)
            lift=-70*math.sin(math.pi*p) if n in ('JAKE','EMMA') else 0
            items.append((n,xa+(xb-xa)*p,ya+(yb-ya)*p+lift))
    else:
        nm=NAMES[sp['st']];items=[(n,COLX[c],rowy(r)) for c in ('nice','naughty') for r,n in enumerate(nm[c])]
    gl=sp.get('glitter',());fd=sp.get('fade')
    for n,x,y in items:
        col=(150,60,215,255) if n in gl else ink;src=name_img(n,col);op=1.
        if fd is not None and n in ('JAKE','EMMA') and T_>=fd:
            q=clamp((T_-fd)/2.2);op=max(.12,1-.85*q)*(.55+.45*abs(math.sin(T_*13+(n=='EMMA'))))
        if 'write' in sp and sp['write'][0]==n:
            p_=clamp((T_-sp['write'][1])/.9);w_=int(src.width*p_)
            if w_<2:continue
            paste(im,src.crop((0,0,w_,src.height)),O+x-src.width/2+w_/2,O+y,op)
            if p_<1:
                pd=ImageDraw.Draw(im);px=O+x-src.width/2+w_;pd.line([(px,O+y+10),(px+70,O+y-90)],fill=(155,61,224,255),width=16);pd.line([(px+70,O+y-90),(px+92,O+y-118)],fill=(233,210,255,255),width=18)
        else:paste(im,src,O+x,O+y,op)
        if n in gl:
            rr=np.random.default_rng(7);sd=ImageDraw.Draw(im);boost=2.2 if sp.get('boost') is not None and T_>=sp['boost'] else 1.
            for k in range(int(16*boost)):
                sx=O+x+rr.uniform(-160,160);sy=O+y+rr.uniform(-50,50);tw=.5+.5*math.sin(T_*7+k*1.7)
                if tw<.3:continue
                s_=(4+6*tw)*(1.3 if boost>1 else 1);a_=int(255*tw)
                sd.line([(sx-s_,sy),(sx+s_,sy)],fill=(255,240,255,a_),width=3);sd.line([(sx,sy-s_),(sx,sy+s_)],fill=(255,240,255,a_),width=3);sd.ellipse([sx-3,sy-3,sx+3,sy+3],fill=(210,140,255,a_))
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
    if 'pin2' in sp and T_>=sp['pin2']:
        p=eo(clamp((T_-sp['pin2'])/.3));nt=Image.new('RGBA',(300,220),(0,0,0,0));nd=ImageDraw.Draw(nt)
        nd.rectangle([14,20,292,214],fill=(0,0,0,70));nd.rectangle([0,8,280,200],fill=(255,244,214,255))
        for k in range(5):nd.line([(26,56+k*28),(250-k*22,56+k*28)],fill=(200,40,40,255),width=6)
        nd.ellipse([126,0,156,30],fill=(210,30,30,255));nt=nt.rotate(-5,expand=True,resample=Image.BICUBIC)
        paste(im,nt.resize((max(2,int(nt.width*p)),max(2,int(nt.height*p)))),O+460,O+rowy(6)+20)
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
    if 'glow' in sp and T_>=sp['glow']:
        a_=.22+.12*math.sin(T_*6);fr=np.clip(fr.astype(np.float32)+GLOWM*np.array([255,205,110],np.float32)*a_,0,255).astype(np.uint8)
    if sp.get('phone'):fr=in_phone(fr)
    return fr
_yy,_xx=np.mgrid[0:H,0:W];GLOWM=np.exp(-(((_xx-540)/430.)**2+((_yy-860)/640.)**2))[...,None].astype(np.float32);del _yy,_xx
@lru_cache(maxsize=1)
def phone_parts():
    r=np.random.default_rng(5);desk=np.zeros((H,W,3),np.float32)+np.array([92,62,40],np.float32)
    desk+=cv2.resize(r.normal(0,10,(H//40,W//4,1)).astype(np.float32),(W,H))[...,None];desk=np.clip(desk*.75,0,255).astype(np.uint8)
    body=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(body)
    d.rounded_rectangle([118,150,962,1690],78,fill=(0,0,0,110));d.rounded_rectangle([100,130,944,1670],78,fill=(24,24,30,255))
    hole=Image.new('L',(W,H),0);ImageDraw.Draw(hole).rounded_rectangle([132,170,912,1630],52,fill=255)
    a=np.array(body);a[...,3]=np.where(np.array(hole)>0,0,a[...,3]);body=Image.fromarray(a);ImageDraw.Draw(body).rounded_rectangle([450,186,594,214],14,fill=(10,10,14,255))
    return desk,pil2np(body)
def in_phone(fr):
    desk,body=phone_parts();out=desk.copy();sw,sh=780,1460;k=max(sw/W,sh/H);sc=cv2.resize(fr,(int(W*k)+1,int(H*k)+1),interpolation=cv2.INTER_AREA)
    y0=(sc.shape[0]-sh)//2;x0=(sc.shape[1]-sw)//2;out[170:170+sh,132:132+sw]=sc[y0:y0+sh,x0:x0+sw];blit(out,body,540,960);return out
SEP=np.array([[.393,.769,.189],[.349,.686,.168],[.272,.534,.131]],np.float32)
_yy,_xx=np.mgrid[0:H,0:W];VIGF=(1-.55*np.clip(((_xx-W/2)/(W*.62))**2+((_yy-H/2)/(H*.6))**2,0,1)**1.2)[...,None].astype(np.float32);del _yy,_xx
def apply_fx(fr,kind):
    f=fr.astype(np.float32)
    if kind=='sepia':f=f@SEP.T;f=f*.92+12
    elif kind=='blue':g_=f.mean(-1,keepdims=True);f=(g_*.55+f*.45)*np.array([.78,.92,1.18],np.float32)
    f*=VIGF;return np.clip(f,0,255).astype(np.uint8)
@lru_cache(maxsize=8)
def label_img(txt):
    f=F(FD+'InterDisplay-Black.otf',74);w=int(f.getlength(txt))+90;im=Image.new('RGBA',(w+20,140),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rounded_rectangle([10,10,w+10,130],60,fill=(255,214,64,245),outline=(22,24,58,255),width=7);d.text((w/2+10,72),txt,font=f,fill=(22,24,58,255),anchor='mm');return pil2np(im)
def draw_label(fr,T_,txt,t0):
    if T_<t0 or T_>t0+2.2:return
    u=T_-t0;s_=1+.3*math.exp(-u*10)*math.cos(u*18);a_=clamp(u/.1)*clamp((t0+2.2-T_)/.25)
    im=cv2.resize(label_img(txt),None,fx=s_,fy=s_,interpolation=cv2.INTER_LINEAR);blit(fr,im,540,330,a_)
def title_card(T_,u):
    r=np.random.default_rng(3);yy=np.linspace(0,1,H)[:,None,None];fr=((np.array([12,14,40],np.float32)*(1-yy)+np.array([40,18,40],np.float32)*yy)*np.ones((1,W,1),np.float32)).astype(np.uint8).copy()
    for k in range(90):
        x=int((r.uniform(0,W)+30*math.sin(T_*1.3+k))%W);y=int((r.uniform(0,H)+T_*r.uniform(60,140))%H);cv2.circle(fr,(x,y),int(r.uniform(2,6)),(235,240,255),-1)
    a=eo(u/.3);s_=1.15-.15*eo(u/.5)
    im=cv2.resize(card_img('PART 2',230),None,fx=s_,fy=s_);blit(fr,im,540,830,a)
    im2=card_img('THE NAUGHTY LIST',78).copy();im2[...,1]=(im2[...,1]*.22).astype(np.uint8);im2[...,2]=(im2[...,2]*.22).astype(np.uint8)
    blit(fr,im2,540,1020,clamp((u-.25)/.3));return fr

yy_,xx_=np.mgrid[0:H,0:W];VIG=(255*(1-.5*np.clip(((xx_-W/2)/(W*.7))**2+((yy_-H/2)/(H*.66))**2,0,1)**1.3)).astype(np.uint16)[...,None];del yy_,xx_
GR=[np.random.default_rng(k).normal(0,2.4,(H,W,1)).astype(np.int16) for k in range(4)]
TONE=dict(xmas=((1.04,.99,.92),.98),day=((1.,1.,1.02),.9),eve=((1.04,.98,.95),.85),night=((.9,.98,1.1),.7),lamp=((1.06,.97,.86),.8),dusk=((1.,.95,1.05),.85),morning=((1.08,1.0,.88),.92))
def hgrade(fr,i,tone):
    tint,sat=TONE.get(tone,((1,1,1),1.));f=fr.astype(np.float32);gy=f.mean(-1,keepdims=True);f=gy+(f-gy)*sat;f*=np.array(tint,np.float32)
    f=np.clip(f,0,255).astype(np.uint16);f=((f*VIG)>>8).astype(np.int16)+GR[(i//2)%4];return np.clip(f,0,255).astype(np.uint8)

def P1_flat(o,T1):
    s=[x for x in P1.SH if x['t0']<=T1<x['t1']];s=s[0] if s else P1.SH[0];return P1.flat_frame(T1,T1-s['t0'],s['t1']-s['t0'],o['flat'])
def frame(e,s,T_,i):
    u=T_-s['t0'];d=s['t1']-s['t0'];o=FN[s['name']](T_,u,d)
    if o.get('card'):return end_card(T_,u)
    if o.get('title'):fr=title_card(T_,u)
    elif 'flat' in o:fr=hgrade(P1_flat(o,o['T1']) if o.get('p1') else flat_frame(T_,u,d,o['flat']),i,'lamp')
    else:img,dep=e.render(o['dyn'].arr(),o['cam'],o['env']);fr=hgrade(img,i,o.get('tone','day'))
    if o.get('fx'):fr=apply_fx(fr,o['fx'])
    if 'clock' in o:blit(fr,clock_img(o['clock'][0]),540,250)
    if o.get('p1'):blit(fr,clock_img('PREVIOUSLY...'),540,250)
    if 'label' in o:draw_label(fr,T_,*o['label'])
    if 'slip' in o:draw_slip(fr,T_,*o['slip'])
    if 0<u<3/FPS and s['name']!='p00':
        z=1.03-.03*(u*FPS/3);fr=cv2.resize(fr,None,fx=z,fy=z,interpolation=cv2.INTER_LINEAR);oy=(fr.shape[0]-H)//2;ox=(fr.shape[1]-W)//2;fr=np.ascontiguousarray(fr[oy:oy+H,ox:ox+W])
    if not o.get('title'):captions(fr,T_)
    return fr
_E=None
def engine():
    global _E
    if _E is None:
        st,_=sets_holiday();_E=Engine();_E.static(st.arr())
    return _E
def needs3d(names):
    return any('dyn' in FN[s['name']](s['t0']+.1,.1,s['t1']-s['t0']) for s in SH if s['name'] in names)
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
        e=engine() if needs3d(names) else None
        for s in need:
            f0=int(round(s['t0']*FPS));f1=int(round(s['t1']*FPS));tmp=f"scenes/{s['name']}.tmp.mp4"
            p=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-g','60',tmp],stdin=subprocess.PIPE)
            for fi in range(f0,f1):p.stdin.write(frame(e,s,fi/FPS,fi).tobytes())
            p.stdin.close()
            if p.wait()==0:os.replace(tmp,f"scenes/{s['name']}.mp4");print(s['name'],f1-f0,'frames',flush=True)
        if e:e.close()
if __name__=='__main__':run(sys.argv[1],sys.argv[2:])
