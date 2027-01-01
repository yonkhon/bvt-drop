"""music + sfx + voice for film4 -> mix.wav"""
import math,os,sys,numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
import film4 as F
from words2 import *
SR=48000;NS=int((TOTAL+.3)*SR);R=np.random.default_rng(11)
SHT={s['name']:s['t0'] for s in F.SH}
mus=np.zeros((NS,2),np.float32);sfx=np.zeros((NS,2),np.float32);amb=np.zeros((NS,2),np.float32)
def place(buf,x,t,gn=1.,pan=0.):
    i=int(t*SR)
    if i>=NS or gn==0:return
    if i<0:x=x[-i:];i=0
    x=x[:NS-i]
    if x.ndim==1:l,r=math.cos((pan+1)*math.pi/4)*1.414,math.sin((pan+1)*math.pi/4)*1.414;buf[i:i+len(x),0]+=x*gn*l;buf[i:i+len(x),1]+=x*gn*r
    else:buf[i:i+len(x)]+=x*gn
def bf(x,k,f,o=2):return sosfilt(butter(o,f,k,fs=SR,output='sos'),x,axis=0).astype(np.float32)
def m2f(m):return 440.*2**((m-69)/12)
def tt(d):return np.arange(int(d*SR),dtype=np.float32)/SR
def noise(d):return R.normal(0,1,int(d*SR)).astype(np.float32)
def env(n,a,r):e=np.ones(n,np.float32);ia=max(1,int(a*SR));ir=max(1,int(r*SR));e[:ia]=np.linspace(0,1,ia);e[-ir:]*=np.linspace(1,0,ir);return e
def sine(f,d,dec=0.):t=tt(d);return (np.sin(2*np.pi*f*t)*np.exp(-t*dec)*env(len(t),.004,.02)).astype(np.float32)
def piano(f,d=2.2,vel=1.):
    t=tt(d);x=sum(np.sin(2*np.pi*f*k*t*(1+.0004*k*k))*np.exp(-t*(1.1+k*.9))/k**1.6 for k in range(1,7))
    x+=np.sin(2*np.pi*f*t)*np.exp(-t*12)*.4;return (x*env(len(t),.003,.15)*vel).astype(np.float32)
def ep(f,d=1.4,vel=1.):
    t=tt(d);x=sum(np.sin(2*np.pi*f*k*t+np.sin(2*np.pi*f*t)*.6*(k==1))*np.exp(-t*(1.6+k*1.1))/k**1.3 for k in range(1,6));return (x*env(len(t),.006,.08)*vel).astype(np.float32)
def pad(fs,d,a=.8,r=1.2,lp=1800):
    t=tt(d);x=np.zeros_like(t)
    for f in fs:
        for dt in (-.004,0,.005):ph=np.cumsum(np.full_like(t,f*(1+dt)))/SR;x+=(2*(ph%1)-1)
    x=bf(x/len(fs)/3,'low',lp);return (x*env(len(t),a,r)).astype(np.float32)
def bell(f=1180,d=1.8):
    t=tt(d);x=sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*(2.+k*1.2)) for k,a in ((1,1.),(2.76,.5),(5.4,.25),(8.9,.12)));return (x*env(len(t),.002,.05)).astype(np.float32)
def pop(f=900,d=.12):t=tt(d);fq=f*(1+1.6*np.exp(-t*60));return (np.sin(2*np.pi*np.cumsum(fq)/SR)*np.exp(-t*38)).astype(np.float32)
def impact(d=1.6,f0=110,f1=38):
    t=tt(d);fq=f1+(f0-f1)*np.exp(-t*14);x=np.sin(2*np.pi*np.cumsum(fq)/SR)*np.exp(-t*3.);n=bf(noise(d),'low',1600)*np.exp(-t*20)*.6;return (x+n).astype(np.float32)
def sweep(d,f0,f1,shape):
    n=noise(d);o=np.zeros_like(n);fs=np.geomspace(f0,f1,8);x=np.linspace(0,7,len(n))
    for i,f in enumerate(fs):o+=bf(n,'band',[max(40,f*.7),min(SR/2-200,f*1.4)])*np.clip(1-np.abs(x-i),0,1)
    return o*shape(np.linspace(0,1,len(n))).astype(np.float32)
def whoosh(d=.45):return sweep(d,300,6000,lambda u:np.sin(np.pi*u)**1.5)*1.3
def riser(d):return sweep(d,180,7000,lambda u:u**2.4)*1.2
def knock(d=.16):t=tt(d);return (bf(noise(d),'band',[180,1400])*np.exp(-t*45)*.9+np.sin(2*np.pi*150*t)*np.exp(-t*40)*.8).astype(np.float32)
def step(d=.1,hard=1.):t=tt(d);return (bf(noise(d),'band',[150,2200])*np.exp(-t*50)*hard+np.sin(2*np.pi*90*t)*np.exp(-t*45)*.5*hard).astype(np.float32)
def sadtrombone(t0):
    for k,(m,d) in enumerate(((58,.32),(57,.32),(56,.32),(55,1.1))):
        tq=tt(d);f=m2f(m)*(1+.012*np.sin(2*np.pi*5.5*tq)*(k==3));ph=np.cumsum(f)/SR;x=bf((2*(ph%1)-1)*env(len(tq),.03,.12),'low',1400)
        place(sfx,x.astype(np.float32),t0+k*.3,.18)
def chirp(t0,pan):
    for k in range(int(R.integers(2,4))):
        d=.08;tq=tt(d);f=3200+1400*np.sin(np.pi*tq/d)+R.uniform(-300,300);place(amb,(np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*tq/d)**2).astype(np.float32),t0+k*.11,.035,pan)
def glitch(d):
    t=tt(d);ph=np.cumsum(np.full_like(t,118.))/SR;x=np.sign(np.sin(2*np.pi*ph))*.5+bf(noise(d),'band',[2000,6000])*.4
    g_=np.repeat(R.random(int(d*60)+1)>.45,SR//60+1)[:len(t)].astype(np.float32);return bf(x*g_,'low',5000)*env(len(t),.005,.05)
def chords(buf,seq,t0,bar,gn=.16,inst=piano,arp=False,bass=True):
    t=t0
    for ch in seq:
        if arp:
            for k,m in enumerate(ch[1:]+ch[1:2][::-1]):place(buf,inst(m2f(m+12),bar*.9,.7),t+k*bar/4,gn*.8,-.3+k*.2)
        else:
            for k,m in enumerate(ch[1:]):place(buf,inst(m2f(m),bar*1.3),t+k*.02,gn,-.3+k*.2)
        if bass:place(buf,inst(m2f(ch[0]-12),bar*1.2,.9),t,gn*1.4)
        t+=bar
    return t
# ---------------------------------------------------------------- timeline anchors
tZero=wt('zero');tNoteEnd=g(CUTA)-.0;tAnd=SHT['s13'];tFl=wt('flickered');tOne=wt('one');tTwo=wt('two');tYou=[w for w in N if w[0].strip('.,!?')=='YOU'];tYou=g(tYou[0][1]) if tYou else wt('you',3)
# music A: curious, light piano arps (C G Am F) until "Zero"
CA=[[48,60,64,67],[43,59,62,67],[45,60,64,69],[41,60,65,69]]
bar=60/92*4;t=.0
while t<tZero-.3:
    for ch in CA:
        if t>=tZero-.3:break
        for k,m in enumerate([ch[1],ch[2],ch[3],ch[2]+12,ch[3],ch[2]]):
            tk=t+k*bar/6
            if tk<tZero-.25:place(mus,ep(m2f(m+12),.9,.55),tk,.17,-.4+k*.15)
        if t<tZero-.5:place(mus,piano(m2f(ch[0]),bar,.8),t,.2)
        t+=bar
# kill A softly into "Zero", sad trombone after
sadtrombone(tZero+.15)
# music B: sad piano (Am F C G) from after Zero to the note
CB=[[45,57,60,64],[41,57,60,65],[48,55,60,64],[43,55,59,62]]
bar=60/76*4;t=tZero+1.2
while t<tNoteEnd-.2:
    for ch in CB:
        if t>=tNoteEnd-.2:break
        for k,m in enumerate(ch[1:]):place(mus,piano(m2f(m+12),bar*.9,.8),t+k*bar/3,.13,-.2+k*.2)
        place(mus,piano(m2f(ch[0]),bar*1.1,.8),t,.2);t+=bar
place(mus,pad([m2f(57),m2f(60),m2f(64)],tNoteEnd-tZero-1.,a=1.5,r=1.5,lp=1200),tZero+1.,.05)
# note beat: single high notes + pad
for k,m in enumerate((76,72,74,71)):place(mus,piano(m2f(m),2.4,.7),tNoteEnd+.3+k*.95,.12,(-.2,.2)[k%2])
place(mus,pad([m2f(53),m2f(57),m2f(60),m2f(64)],GAPA+.8,a=1.,r=1.,lp=1100),tNoteEnd,.06)
# build: from "And" to the gasp
place(mus,pad([m2f(45),m2f(52),m2f(57),m2f(60)],tFl-tAnd+.3,a=1.8,r=.25,lp=1500),tAnd,.07)
for k in range(int((tFl-tAnd)/.5)):place(mus,piano(m2f([69,72,76,72][k%4]),.9,.6),tAnd+k*.5,.09,(-.3,.3)[k%2])
place(sfx,riser(tOne-tFl-.35),tFl,.12)
place(sfx,glitch(tOne-tFl-.2),tFl,.05,.1)
# ONE: impact + shimmer + bright music C
place(sfx,impact(),tOne,.5);place(sfx,whoosh(.5),tOne-.3,.15)
for k,m in enumerate((72,76,79,84,88)):place(sfx,bell(m2f(m),1.8),tOne+k*.07,.09,-.4+k*.2)
CC=[[48,60,64,67],[43,59,62,67],[45,60,64,69],[41,60,65,69]]
bar=60/88*4;t=tOne+.05
while t<TOTAL-1.4:
    for ch in CC:
        if t>=TOTAL-1.4:break
        for k,m in enumerate(ch[1:]):place(mus,piano(m2f(m+12),bar*1.1,.85),t+k*.015,.12,-.3+k*.3)
        place(mus,piano(m2f(ch[0]),bar*1.2,.9),t,.2)
        for k in range(8):
            m=ch[1+(k*2)%3]+24;place(mus,ep(m2f(m),.5,.5),t+k*bar/8,.05,(-.35,.35)[k%2])
        bb=60/88
        for k in range(4):
            place(mus,step(.12,1.6),t+k*bb,.12 if k in (0,2) else 0)
            place(mus,(bf(noise(.05),'high',7000)*np.exp(-tt(.05)*80)).astype(np.float32),t+k*bb+bb/2,.03,.2)
        t+=bar
place(mus,pad([m2f(48),m2f(55),m2f(64),m2f(67)],TOTAL-tOne,a=1.,r=2.,lp=2400),tOne,.05)
# final chord on "Two"
for k,m in enumerate((60,64,67,72,76)):place(mus,piano(m2f(m),3.5,.9),tTwo+k*.03,.12,-.3+k*.15)
for k,m in enumerate((84,88,91,96)):place(sfx,bell(m2f(m),2.),tTwo+.05+k*.06,.07,-.3+k*.2)
# ---------------------------------------------------------------- sfx
s01=F.FN['s01'];tp=wt('number')+.1
for j in range(14):place(sfx,pop(700+j*40),tp+.06*j,.07,(j%5-2)/3)
place(sfx,pop(820),wt('forty-one')+.05,.16);place(sfx,bell(1568,1.2),wt('forty-one')+.08,.05)
place(sfx,pop(760),wt('twelve')+.05,.16)
for k in range(5):place(sfx,bell(2093+k*180,.6),wt('love')+k*.18,.025,(-.3,.3)[k%2])
place(sfx,pop(300,.2),tZero,.18)
# school murmur
d=SHT['s08']-SHT['s06'];place(amb,np.stack([bf(noise(d),'band',[300,1800])*(.6+.4*np.sin(2*np.pi*tt(d)*3.1)) for _ in range(2)],1)*env(int(d*SR),.2,.3)[:,None],SHT['s06'],.05)
# knocks
tk=wt('knocked')
for k in range(3):place(sfx,knock(),tk+k*.17,.5,-.2)
place(sfx,impact(.8,90,40),wt('away')+.05,.18)
# sister walking away
for k in range(6):place(sfx,step(),SHT['s11']+.3+k*.57,.14,.1)
place(sfx,bf(noise(.35),'band',[1500,7000])*np.exp(-tt(.35)*9),SHT['s12']+.05,.12)
place(sfx,whoosh(.4),SHT['s17']-.2,.1);place(sfx,impact(.9,80,40),tYou,.16)
# running + hug
t0=SHT['s19'];tr=wt('hugged')+.05-1.05
for k in range(5):place(sfx,step(.09,1.2),tr+k*.21,.16,-.3)
place(mus,pad([m2f(60),m2f(64),m2f(67)],2.5,a=.6,r=1.2,lp=2000),wt('hugged'),.04)
# cut whooshes
for nm in ('s02','s05','s06','s09','s13','s15','s19'):place(sfx,whoosh(.35),SHT[nm]-.18,.05)
# outdoor ambience: birds + air
for nm,a,b_ in (('s01','s01','s05'),('s17','s17','s18')):
    d=SHT[b_]-SHT[a];place(amb,np.stack([bf(noise(d),'low',500)*.5 for _ in range(2)],1)*env(int(d*SR),.3,.3)[:,None],SHT[a],.04)
    for k in range(int(d*1.3)):chirp(SHT[a]+R.uniform(0,d-.4),R.uniform(-.7,.7))
# ---------------------------------------------------------------- voice (spliced around the two inserted pauses)
def load(p):
    sr,x=wavfile.read(p);x=x.astype(np.float32);x=x/32768 if np.abs(x).max()>2 else x
    return x if x.ndim==1 else x.mean(1)
v=np.zeros(NS,np.float32)
if VOICE and os.path.exists(VOICE):
    n=load(VOICE);a=int(CUTA*SR);c=int(CUTB*SR);fd=int(.03*SR)
    parts=[(n[:a],LEAD),(n[a:c],LEAD+CUTA+GAPA),(n[c:],LEAD+CUTB+GAPA+GAPB)]
    for x,t0 in parts:
        x=x.copy();x[:fd]*=np.linspace(0,1,fd);x[-fd:]*=np.linspace(1,0,fd);i=int(t0*SR);v[i:i+len(x)]+=x[:NS-i]
    if os.path.exists('sis48.wav'):
        sx=load('sis48.wav');i=int(SIS_T0*SR);v[i:i+len(sx)]+=sx[:NS-i]*.95
else:print('no voice yet')
v=bf(v,'high',75,2)
e=np.abs(v);up,dn=np.exp(-1/(.01*SR)),np.exp(-1/(.25*SR));s_=0.;envv=np.zeros_like(e)
for i_,x_ in enumerate(e):c_=up if x_>s_ else dn;s_=c_*s_+(1-c_)*x_;envv[i_]=s_
envv=np.clip(envv/(np.percentile(envv[envv>1e-4],60) if (envv>1e-4).any() else 1),0,1)
mdk=(1-.7*envv)[:,None];sdk=(1-.4*envv)[:,None]
vp=v/(np.abs(v).max()+1e-9)*.9
BED=mus*mdk*.55+sfx*sdk*.75+amb*sdk*.8
mix=BED+np.stack([vp,vp],1)
tail=np.ones(NS,np.float32);fo=int(1.0*SR);tail[-fo:]=np.linspace(1,0,fo);mix*=tail[:,None]
mix=np.tanh(mix*1.05)/np.tanh(1.05);mix=mix/np.abs(mix).max()*.94
wavfile.write('mix.wav',SR,(mix*32767).astype(np.int16))
act=envv>.4
if act.any():print('voice over bed %.1f dB'%(20*np.log10(np.sqrt((vp[act]**2).mean())/np.sqrt((BED[act]**2).mean()+1e-9))))
print('dur',round(NS/SR,2))
