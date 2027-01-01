"""naughty list: jingle -> stamp -> montage -> NICE! -> creepy reveal -> mix.wav"""
import math,os,numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
import film8 as F
from words_n import *
SR=48000;NS=int((TOTAL+.2)*SR);R=np.random.default_rng(13)
SHT={s['name']:s['t0'] for s in F.SH}
mus=np.zeros((NS,2),np.float32);sfx=np.zeros((NS,2),np.float32);amb=np.zeros((NS,2),np.float32)
def place(buf,x,t,gn=1.,pan=0.):
    i=int(t*SR)
    if i>=NS or gn==0 or len(x)==0:return
    if i<0:x=x[-i:];i=0
    x=x[:NS-i]
    if x.ndim==1:l,r=math.cos((pan+1)*math.pi/4)*1.414,math.sin((pan+1)*math.pi/4)*1.414;buf[i:i+len(x),0]+=x*gn*l;buf[i:i+len(x),1]+=x*gn*r
    else:buf[i:i+len(x)]+=x*gn
def bf(x,k,f,o=2):return sosfilt(butter(o,f,k,fs=SR,output='sos'),x,axis=0).astype(np.float32)
def m2f(m):return 440.*2**((m-69)/12)
def tt(d):return np.arange(max(1,int(d*SR)),dtype=np.float32)/SR
def noise(d):return R.normal(0,1,max(1,int(d*SR))).astype(np.float32)
def env(n,a,r):e=np.ones(n,np.float32);ia=max(1,min(n,int(a*SR)));ir=max(1,min(n,int(r*SR)));e[:ia]=np.linspace(0,1,ia);e[-ir:]*=np.linspace(1,0,ir);return e
def mbox(f,d=1.4,det=0.):
    t=tt(d);f=f*(1+det);x=sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*(3.5+k*2.)) for k,a in ((1,1.),(2.,.35),(3.01,.2),(4.2,.12)));return (x*env(len(t),.002,.05)).astype(np.float32)
def bell(f,d=1.8):t=tt(d);x=sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*(2.+k*1.2)) for k,a in ((1,1.),(2.76,.5),(5.4,.25)));return (x*env(len(t),.002,.05)).astype(np.float32)
def impact(d=1.8,f0=95,f1=32):
    t=tt(d);fq=f1+(f0-f1)*np.exp(-t*12);x=np.sin(2*np.pi*np.cumsum(fq)/SR)*np.exp(-t*2.4);n=bf(noise(d),'low',1400)*np.exp(-t*16)*.7;return (x+n).astype(np.float32)
def sweep(d,f0,f1,shape):
    n=noise(d);o=np.zeros_like(n);fs=np.geomspace(f0,f1,8);x=np.linspace(0,7,len(n))
    for i,f in enumerate(fs):o+=bf(n,'band',[max(40,f*.7),min(SR/2-200,f*1.4)])*np.clip(1-np.abs(x-i),0,1)
    return o*shape(np.linspace(0,1,len(n))).astype(np.float32)
def whoosh(d=.4):return sweep(d,300,6000,lambda u:np.sin(np.pi*u)**1.5)*1.3
def reverse_swell(d):return sweep(d,500,9000,lambda u:u**3)*1.4
def cluster(fs,d,a=.02,r=.6):
    t=tt(d);x=np.zeros_like(t)
    for f in fs:
        for dt in (-.006,0,.007):ph=np.cumsum(np.full_like(t,f*(1+dt)))/SR;x+=2*(ph%1)-1
    x=bf(x/len(fs)/3,'low',2600)*(1+.3*np.sin(2*np.pi*6*t));return (x*env(len(t),a,r)).astype(np.float32)
def screech(d=1.2):
    t=tt(d);f=2200+1400*np.sin(np.pi*t/d)+300*np.sin(2*np.pi*11*t);x=np.sin(2*np.pi*np.cumsum(f)/SR)*(.6+.4*np.sin(2*np.pi*17*t));return (x*env(len(t),.01,.5)).astype(np.float32)
def heartbeat(d=.5,g=1.):
    t=tt(d);x=np.zeros_like(t)
    for o,a in ((0,1.),(.16,.7)):
        i=int(o*SR);tq=t[:len(t)-i];x[i:]+=np.sin(2*np.pi*(48+30*np.exp(-tq*30))*tq)*np.exp(-tq*22)*a
    return (x*g).astype(np.float32)
def tick(hi=1.):t=tt(.05);return (bf(noise(.05),'band',[2500,7000])*np.exp(-t*160)*hi).astype(np.float32)
def step(d=.1,hard=1.):t=tt(d);return (bf(noise(d),'band',[120,1800])*np.exp(-t*45)*hard+np.sin(2*np.pi*80*t)*np.exp(-t*40)*.6*hard).astype(np.float32)
def chirp(t0,pan,g=.03):
    for k in range(int(R.integers(2,4))):
        d=.08;tq=tt(d);f=3300+1300*np.sin(np.pi*tq/d)+R.uniform(-300,300);place(amb,(np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*tq/d)**2).astype(np.float32),t0+k*.11,g,pan)
# ---------------------------------------------------------------- naughty list cues
def jingle(d=.12):t=tt(d);return (bf(noise(d),'high',6000)*np.exp(-t*30)+sum(np.sin(2*np.pi*f*t)*np.exp(-t*25)*.15 for f in (5200,6700,8100))).astype(np.float32)
def crack(d=.5):t=tt(d);return (bf(noise(d),'band',[600,7000])*np.exp(-t*28)*1.2+np.sin(2*np.pi*70*t)*np.exp(-t*20)).astype(np.float32)
def scratch(d=.45):t=tt(d);f=1800*np.exp(-t*7)+120;x=np.sin(2*np.pi*np.cumsum(f)/SR)*.5+bf(noise(d),'band',[800,4000])*.6;return (x*env(len(t),.005,.1)).astype(np.float32)
def knock(d=.16):t=tt(d);return (bf(noise(d),'band',[180,1400])*np.exp(-t*45)*.9+np.sin(2*np.pi*150*t)*np.exp(-t*40)*.8).astype(np.float32)
def creak(d=1.3):t=tt(d);f=180+90*np.sin(2*np.pi*.9*t)+40*t;ph=np.cumsum(f)/SR;x=np.sign(np.sin(2*np.pi*ph))*(np.random.default_rng(1).random(len(t))>.35);return (bf(x.astype(np.float32),'band',[300,2200])*env(len(t),.1,.3)*.6).astype(np.float32)
def powerdown(d=1.):t=tt(d);f=220*np.exp(-t*2.5)+30;return (np.sin(2*np.pi*np.cumsum(f)/SR)*env(len(t),.01,.2)).astype(np.float32)

tMine=wt('mine');tSo=wt('so');tEve=wt('on',1);tRan=wt('ran');tBut=wt('but');tTop=wt('top',1);tCard=SHT['n20'];tSm=SHT['n19']
def tune(mel,t0,t1,beat,oct=12,gn=.13,bassmap=None,det=0.,bells=True,low=None):
    t_=t0
    while t_<t1-.05:
        pos=0.
        for m,dur in mel:
            tn=t_+pos*beat
            if tn>=t1-.05:return
            place(mus,mbox(m2f(m+oct),1.2,det=det*float(R.normal())),tn,gn,.15)
            pos+=dur
        if bells or bassmap:
            for k in range(int(pos)):
                tk=t_+k*beat
                if tk>=t1-.05:break
                if bells:place(sfx,jingle(),tk,.045 if k%2==0 else .028,-.3)
                if bassmap and k in bassmap:place(mus,mbox(m2f(bassmap[k]),2.),tk,.15)
                if low:place(mus,step(.12,.6),tk,low)
        t_+=pos*beat
JB=[(64,1),(64,1),(64,2),(64,1),(64,1),(64,2),(64,1),(67,1),(60,1.5),(62,.5),(64,4),(65,1),(65,1),(65,1.5),(65,.5),(65,1),(64,1),(64,1),(64,.5),(64,.5),(64,1),(62,1),(62,1),(64,1),(62,2),(67,2)]
JBm=[(m-1 if m==64 else m,d) for m,d in JB]
BASS={0:48,8:48,12:53,16:48,20:43,24:43}
# 1. happy jingle until "Mine?"
tune(JB,.15,tMine-.05,.26,bassmap=BASS)
# 2. "Mine?" held suspense, then the stamp: scratch + thud + sad trombone
place(mus,cluster([m2f(60),m2f(67)],STAMP_T-tMine,.1,.1),tMine,.07)
place(sfx,scratch(),STAMP_T-.12,.24);place(sfx,impact(1.,110,45),STAMP_T,.45);place(sfx,crack(.3),STAMP_T,.2)
def tromb(f,d):t=tt(d);vib=1+.012*np.sin(2*np.pi*5.5*t)*np.clip(t/d*2-.3,0,1);x=sum(a*np.sin(2*np.pi*f*k*np.cumsum(vib)/SR) for k,a in ((1,1.),(2,.6),(3,.4),(4,.25),(5,.15)));return (bf(x.astype(np.float32),'low',1800)*env(len(t),.04,.12)).astype(np.float32)
for i,(m,dd) in enumerate(((58,.38),(57,.38),(56,.38),(55,1.3))):place(mus,tromb(m2f(m),dd),STAMP_T+.42+i*.4,.11)
# 3. sad minor music box: school + grandpa
tune(JBm,STAMP_T+2.3,tSo-.1,.42,oct=12,gn=.1,bells=False,det=.004)
place(amb,np.stack([cluster([m2f(45),m2f(52)],tSo-STAMP_T-1.,1.,.6)]*2,1),STAMP_T+1.,.04)
# 4. montage: Deck the Halls, bouncy
DH=[(67,1.5),(65,.5),(64,1),(62,1),(60,1),(62,1),(64,1),(60,1),(62,.5),(64,.5),(65,.5),(62,.5),(64,1.5),(62,.5),(60,1),(59,1),(60,2)]
tune(DH,tSo,tEve-.1,.22,gn=.14,bassmap={0:48,4:43,8:48,12:43},low=.12)
place(sfx,bell(m2f(100),.5),wt('dishes'),.05,.3);place(sfx,bell(m2f(103),.4),wt('dishes')+.12,.04,-.2)
def meow(d=.55):t=tt(d);f=520+380*np.sin(np.pi*np.clip(t/d,0,1))**.6-150*(t/d);x=sum(a*np.sin(2*np.pi*f*k*t) for k,a in ((1,1.),(2,.5),(3,.3)));return (bf(x.astype(np.float32),'band',[400,3500])*env(len(t),.05,.2)).astype(np.float32)
place(sfx,meow(),wt('cat')+.05,.12,.3)
for k in range(5):place(sfx,tick(1.5),wt('board')+k*.07,.12,(-.3,.3)[k%2])
# 5. Christmas Eve: drum roll build -> NICE! fanfare + cheer
roll=bf(noise(NICE_T-tEve),'band',[150,2500])*(np.abs(np.sin(np.pi*np.arange(int((NICE_T-tEve)*SR))/SR*14))**8)*np.linspace(.2,1.,int((NICE_T-tEve)*SR))
place(sfx,roll.astype(np.float32),tEve,.14);place(sfx,reverse_swell(1.),NICE_T-1.,.1)
for f in (60,64,67,72):place(mus,tromb(m2f(f),1.4),NICE_T,.07)
for i,m in enumerate((84,88,91,96)):place(sfx,bell(m2f(m),1.2),NICE_T+i*.06,.05,(-.3,.3)[i%2])
place(sfx,crack(.4),NICE_T,.3);place(sfx,crack(.4),NICE_T+.15,.18,.4);place(sfx,crack(.4),NICE_T+.27,.15,-.4)
ch=bf(noise(1.8),'band',[500,3000])*env(int(1.8*SR),.15,.9)*(1+.4*np.sin(np.arange(int(1.8*SR))/SR*2*np.pi*7));place(amb,ch.astype(np.float32),NICE_T+.05,.07)
# 6. run to sister: fast jingle, record scratch on "but"
tune(JB,NICE_T+.9,tBut-.05,.2,bassmap=BASS)
place(sfx,scratch(),tBut-.06,.24)
# 7. creepy reveal: drone + broken music box + heartbeat
place(amb,np.stack([cluster([m2f(33),m2f(39),m2f(44)],tCard-tBut,1.2,.4)]*2,1),tBut,.07)
creep=[(75,1),(74,1),(72,1),(71,2),(70,1),(67,3)]
tune(creep,tBut+.5,tSm,.5,oct=0,gn=.09,bells=False,det=.02)
t_=tTop-.3
while t_<tSm-.2:place(sfx,heartbeat(.45,.7),t_,.3);t_+=.6
place(sfx,impact(1.6,85,30),tTop+.25,.32);place(mus,cluster([m2f(50),m2f(51),m2f(56)],2.,.01,1.),tTop+.25,.08)
rs=bf(noise(.35),'band',[1500,7000])*env(int(.35*SR),.01,.2);place(sfx,rs,wt('note')-.02,.1)
# 8. the smirk + card
place(sfx,impact(2.2,70,26),tSm,.42)
for i,m in enumerate((79,78,75)):place(mus,mbox(m2f(m),1.6,det=-.02),tSm+.35+i*.42,.14)
bz=bf(noise(SHT['n20']-tSm),'band',[90,140])*.5+bf(noise(SHT['n20']-tSm),'band',[2000,5000])*(np.random.default_rng(4).random(int((SHT['n20']-tSm)*SR))<.002);place(amb,bz.astype(np.float32),tSm,.05)
g_=bf(noise(.35),'band',[400,6000])*np.repeat(np.random.default_rng(3).random(30)<.6,int(.35*SR/30)+1)[:int(.35*SR)];place(sfx,g_,tCard,.16);place(sfx,impact(2.,60,24),tCard,.3)
# ---------------------------------------------------------------- voice
def load(p):
    sr,x=wavfile.read(p);x=x.astype(np.float32);x=x/32768 if np.abs(x).max()>2 else x
    return x if x.ndim==1 else x.mean(1)
v=np.zeros(NS,np.float32);n=load(VOICE);fd=int(.025*SR)
cuts=[0.]+[c for c,_ in GAPS]+[len(n)/SR]
for a,b_ in zip(cuts[:-1],cuts[1:]):
    x=n[int(a*SR):int(b_*SR)].copy()
    if len(x)>2*fd:x[:fd]*=np.linspace(0,1,fd);x[-fd:]*=np.linspace(1,0,fd)
    i=int(g(a)*SR) if a>0 else int(LEAD*SR);v[i:i+len(x)]+=x[:NS-i]
v=bf(v,'high',70,2)
e=np.abs(v);up,dn=np.exp(-1/(.01*SR)),np.exp(-1/(.25*SR));s_=0.;envv=np.zeros_like(e)
for i_,x_ in enumerate(e):c_=up if x_>s_ else dn;s_=c_*s_+(1-c_)*x_;envv[i_]=s_
envv=np.clip(envv/np.percentile(envv[envv>1e-4],60),0,1)
mdk=(1-.72*envv)[:,None];sdk=(1-.45*envv)[:,None]
vp=v/(np.abs(v).max()+1e-9)*.9
BED=mus*mdk*.62+sfx*sdk*.65+amb*sdk*.5
mix=BED+np.stack([vp,vp],1)
tail=np.ones(NS,np.float32);fo=int(.6*SR);tail[-fo:]=np.linspace(1,0,fo);mix*=tail[:,None]
mix=np.tanh(mix*1.05)/np.tanh(1.05);mix=mix/np.abs(mix).max()*.94
wavfile.write('mix.wav',SR,(mix*32767).astype(np.int16))
act=envv>.4;print('voice over bed %.1f dB'%(20*np.log10(np.sqrt((vp[act]**2).mean())/np.sqrt((BED[act]**2).mean()+1e-9))),'dur',round(NS/SR,2))
