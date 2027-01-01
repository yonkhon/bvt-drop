"""horror soundtrack + voice for film5 -> mix.wav"""
import math,os,numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
import film6 as F
from words_x import *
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
# ---------------------------------------------------------------- christmas cues
def jingle(d=.12):t=tt(d);return (bf(noise(d),'high',6000)*np.exp(-t*30)+sum(np.sin(2*np.pi*f*t)*np.exp(-t*25)*.15 for f in (5200,6700,8100))).astype(np.float32)
def crack(d=.5):t=tt(d);return (bf(noise(d),'band',[600,7000])*np.exp(-t*28)*1.2+np.sin(2*np.pi*70*t)*np.exp(-t*20)).astype(np.float32)
def scratch(d=.45):t=tt(d);f=1800*np.exp(-t*7)+120;x=np.sin(2*np.pi*np.cumsum(f)/SR)*.5+bf(noise(d),'band',[800,4000])*.6;return (x*env(len(t),.005,.1)).astype(np.float32)
def knock(d=.16):t=tt(d);return (bf(noise(d),'band',[180,1400])*np.exp(-t*45)*.9+np.sin(2*np.pi*150*t)*np.exp(-t*40)*.8).astype(np.float32)
def creak(d=1.3):t=tt(d);f=180+90*np.sin(2*np.pi*.9*t)+40*t;ph=np.cumsum(f)/SR;x=np.sign(np.sin(2*np.pi*ph))*(np.random.default_rng(1).random(len(t))>.35);return (bf(x.astype(np.float32),'band',[300,2200])*env(len(t),.1,.3)*.6).astype(np.float32)
def powerdown(d=1.):t=tt(d);f=220*np.exp(-t*2.5)+30;return (np.sin(2*np.pi*np.cumsum(f)/SR)*env(len(t),.01,.2)).astype(np.float32)
tSc=wt('not');tTurn=SHT['x08'];tSil=wt('whole');tEnd=SHT['x19']
# jingle bells (public domain) on music box + sleigh bells, two passes, stops on "NOT"
mel=[(64,1),(64,1),(64,2),(64,1),(64,1),(64,2),(64,1),(67,1),(60,1.5),(62,.5),(64,4),(65,1),(65,1),(65,1.5),(65,.5),(65,1),(64,1),(64,1),(64,.5),(64,.5),(64,1),(62,1),(62,1),(64,1),(62,2),(67,2)]
bass={0:48,8:48,12:53,16:48,20:43,24:43};beat=.27;t_=.15
for rep in range(3):
    pos=0.
    for m,dur in mel:
        if t_+pos*beat>=tSc-.05:break
        place(mus,mbox(m2f(m+12),1.2),t_+pos*beat,.13,.15)
        pos+=dur
    for k in range(int(pos)):
        tk=t_+k*beat
        if tk>=tSc-.05:break
        place(sfx,jingle(),tk,.05 if k%2==0 else .03,-.3)
        if k in bass:place(mus,mbox(m2f(bass[k]),2.),tk,.16)
    t_+=pos*beat
    if t_>=tSc:break
place(sfx,scratch(),tSc-.05,.22)
# crackers
for tb in (wt('paper'),wt('first'),BANG_T):
    place(sfx,crack(),tb,.45);[place(sfx,bell(m2f(m),.9),tb+.05+i*.04,.04,(-.3,.3)[i%2]) for i,m in enumerate((84,88,91))]
# fire crackle under the dinner
D=SHT['x15'];cr=np.zeros(int(D*SR),np.float32);r=np.random.default_rng(5)
for k in range(int(D*14)):
    i=int(r.uniform(0,D-.05)*SR);n_=int(.012*SR);cr[i:i+n_]+=r.normal(0,1,n_).astype(np.float32)*np.exp(-np.arange(n_)/n_*5)*r.uniform(.2,1)
place(amb,bf(cr,'band',[700,6000]),0,.05,-.4)
# tension from "my turn": low pulse + rising cluster, dead silence on "silent"
t_=tTurn
while t_<BANG_T:place(sfx,heartbeat(.45,.8),t_,.4);t_+=.55
place(mus,cluster([m2f(45),m2f(52),m2f(57)],BANG_T-tTurn+.2,1.,.05),tTurn,.08)
for k in range(int((SHT['x11']-tSil)/.5)+1):place(sfx,tick(1.2),tSil+.25+k*.5,.09,.3)
# the slip: stinger
tS=SHT['x11'];place(sfx,reverse_swell(.5),tS-.45,.1);place(sfx,impact(1.8,90,30),tS+.05,.4);place(mus,cluster([m2f(50),m2f(51),m2f(56),m2f(57)],2.4,.01,1.),tS+.05,.12)
# she runs: chair scrape + steps
t0=wt('grabbed');place(sfx,bf(noise(.35),'band',[300,1500])*env(int(.35*SR),.02,.15),t0+.2,.12)
for k in range(5):place(sfx,step(.1,1.3),wt('ran')+k*.19,.2,(-.2,.2)[k%2])
# grandpa: dark drone
place(mus,cluster([m2f(38),m2f(45),m2f(50)],SHT['x15']-SHT['x14']+.4,.6,.4),SHT['x14'],.1)
# hallway: knocks, creak, her line in near silence, power down
tk=wt('knocked')
for k in range(3):place(sfx,knock(),tk+k*.17,.5,-.2)
place(sfx,creak(SHT['x17']-SHT['x16']+.2),SHT['x16']+.1,.2,.1)
place(amb,np.stack([cluster([m2f(33),m2f(39)],SHT['x19']-SHT['x15'],1.,.3)]*2,1),SHT['x15'],.06)
to=wt('out');place(sfx,powerdown(1.1),to-.85,.3);place(sfx,impact(2.,70,26),to,.45)
gz=bf(noise(.6),'band',[2000,6000])*np.repeat(np.random.default_rng(2).random(40)<.5,int(.6*SR/40)+1)[:int(.6*SR)];place(sfx,gz,to-.8,.06)
g_=bf(noise(.35),'band',[400,6000])*np.repeat(np.random.default_rng(3).random(30)<.6,int(.35*SR/30)+1)[:int(.35*SR)];place(sfx,g_,tEnd,.18);place(sfx,impact(2.,60,24),tEnd,.35)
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
sx=load('sis.wav');i=int(SIS_T0*SR);v[i:i+len(sx)]+=(sx+.25*np.concatenate([np.zeros(int(.07*SR),np.float32),sx])[:len(sx)])[:NS-i]*.95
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
