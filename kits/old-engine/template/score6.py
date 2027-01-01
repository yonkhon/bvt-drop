"""horror soundtrack + voice for film5 -> mix.wav"""
import math,os,numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
import film5 as F
from words3 import *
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
# ---------------------------------------------------------------- bed
tNight=SHT['h08'];tNo=wt('no');tMorn=SHT['h15'];tEnd=SHT['h17']
D=tEnd;t=tt(D)
dr=(np.sin(2*np.pi*55*t)+.6*np.sin(2*np.pi*58.3*t)+.4*np.sin(2*np.pi*82.4*t)+.25*np.sin(2*np.pi*110.6*t))*(.75+.25*np.sin(2*np.pi*.13*t))
lvl=np.interp(t,[0,tNight-.5,tNight+1,tNo,tNo+.05,tNo+1.2,tMorn,tMorn+.5,tEnd-.1,tEnd],[.35,.4,.8,1.,.0,.0,.15,.5,.8,0.]).astype(np.float32)
place(amb,np.stack([dr*lvl,dr*lvl*.95],1).astype(np.float32),0,.08)
wind=bf(noise(D),'band',[180,900])*(.6+.4*np.sin(2*np.pi*.21*t+1))*lvl;place(amb,np.stack([wind,np.roll(wind,2400)],1),0,.05)
# music box (creepy waltz) until the night bathroom, warped again in the morning
mel=[69,72,76,74,72,71,69,64,69,68,71,76,74,72,71,69,67,64]
def mbox_line(t0,t1,tempo=.6,shift=0,det=.006,gn=.12,slow=1.):
    k=0;t_=t0
    while t_<t1-.3:
        m=mel[k%len(mel)]+shift;place(mus,mbox(m2f(m),1.6,det*math.sin(k*1.7)),t_,gn,(-.3,.3)[k%2]);k+=1;t_+=tempo*slow*(1+.04*math.sin(k))
mbox_line(.05,tNight-.2,.58,0,.004,.11)
mbox_line(tMorn+.2,tEnd-.3,.75,-3,.02,.09,1.25)
# little chimes when reflections slip
place(sfx,cluster([m2f(81),m2f(82),m2f(87)],1.2,.01,.9),wt("doesn't")-.02,.05)
for tt_ in (wt('blinked')+.45,wt('laughed')+.5):place(sfx,bell(m2f(88),1.2),tt_,.05,.2)
# grandpa: low tone on "never"
place(mus,cluster([m2f(33),m2f(39),m2f(45)],2.6,.05,1.2),wt('never')-.05,.12)
place(sfx,impact(1.4,70,30),wt('never'),.22)
# brushing
def scrub(t0,t1,rate,g):
    d=max(.05,t1-t0);tq=tt(d);x=bf(noise(d),'band',[1800,7500])*np.abs(np.sin(np.pi*rate*tq))**3;place(sfx,x*env(len(tq),.05,.08),t0,g,-.1)
ts=wt('stopped')+.05;td=wt("didn't",0)
scrub(SHT['h08'],ts,2.86,.05);scrub(SHT['h08'],td,2.86,.035);scrub(td,SHT['h11'],.64,.06)
# the "it didn't" stinger
place(sfx,reverse_swell(.55),STING_T-.55,.1);place(sfx,impact(1.6,85,30),STING_T,.3);place(mus,cluster([m2f(57),m2f(58),m2f(63),m2f(64)],1.8,.01,1.),STING_T,.12)
# heartbeat + ticking clock
tb0=SHT['h10'];tb1=wt('turned');t_=tb0
while t_<tb1:
    u=(t_-tb0)/(tb1-tb0);place(sfx,heartbeat(),t_,.5*(.5+.5*u));t_+=60/(70+45*u)
for k in range(int((SHT['h12']-SHT['h11'])/.5)):place(sfx,tick(1.5 if k%2==0 else .9),SHT['h11']+k*.5,.12,.35)
for tc in (wt('five'),wt('ten')):place(sfx,bell(m2f(76),.8),tc,.05,.35)
# look away whoosh, the empty mirror
place(sfx,whoosh(.35),wt('looked')-.1,.14,.3)
place(sfx,whoosh(.3),wt('turned')+.05,.1,-.3)
fl0=SHT['h13'];d=SHT['h14']-fl0;tq=tt(d);ph=np.cumsum(np.full_like(tq,120.))/SR;bz=(np.sign(np.sin(2*np.pi*ph))*.4+bf(noise(d),'band',[3000,6000])*.2)
gate=np.repeat(R.random(int(d*12)+2)<.3,SR//12+1)[:len(tq)].astype(np.float32);place(sfx,bf(bz*gate,'low',4000),fl0,.05,.1)
place(sfx,reverse_swell(.7),tNo-.7,.12);place(sfx,impact(2.,100,28),tNo,.45);place(sfx,screech(1.1),tNo+.02,.05);place(mus,cluster([m2f(52),m2f(53),m2f(58),m2f(59),m2f(64)],2.,.01,1.2),tNo,.14)
# stairs
t0=SHT['h14']
for k in range(8):place(sfx,step(.1,1.4),t0+.08+k*.19,.22,(-.2,.2)[k%2])
# morning: birds, then the reveal
for k in range(6):chirp(tMorn+R.uniform(0,tEnd-tMorn-.5),R.uniform(-.7,.7))
tMY=wt('my',3);place(sfx,reverse_swell(.5),tMY-.5,.1);place(sfx,impact(2.2,90,26),tMY,.5);place(mus,cluster([m2f(45),m2f(46),m2f(51),m2f(52)],2.,.01,1.),tMY,.12)
# end card: glitch burst + sub
g_=bf(noise(.35),'band',[400,6000])*np.repeat(R.random(30)<.6,int(.35*SR/30)+1)[:int(.35*SR)];place(sfx,g_,tEnd,.18);place(sfx,impact(2.,60,24),tEnd,.35)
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
mx=bf(load('max.wav'),'low',1700);mx=mx+.35*np.concatenate([np.zeros(int(.09*SR),np.float32),mx])[:len(mx)]+.2*np.concatenate([np.zeros(int(.17*SR),np.float32),mx])[:len(mx)]
i=int(MAX_T0*SR);v[i:i+len(mx)]+=mx*.5
mo=load('morning.wav');i=int(MORN_T0*SR);v[i:i+len(mo)]+=mo*.95
v=bf(v,'high',70,2)
e=np.abs(v);up,dn=np.exp(-1/(.01*SR)),np.exp(-1/(.25*SR));s_=0.;envv=np.zeros_like(e)
for i_,x_ in enumerate(e):c_=up if x_>s_ else dn;s_=c_*s_+(1-c_)*x_;envv[i_]=s_
envv=np.clip(envv/np.percentile(envv[envv>1e-4],60),0,1)
mdk=(1-.72*envv)[:,None];sdk=(1-.45*envv)[:,None]
vp=v/(np.abs(v).max()+1e-9)*.9
BED=mus*mdk*.42+sfx*sdk*.55+amb*sdk*.45
mix=BED+np.stack([vp,vp],1)
tail=np.ones(NS,np.float32);fo=int(.6*SR);tail[-fo:]=np.linspace(1,0,fo);mix*=tail[:,None]
mix=np.tanh(mix*1.05)/np.tanh(1.05);mix=mix/np.abs(mix).max()*.94
wavfile.write('mix.wav',SR,(mix*32767).astype(np.int16))
act=envv>.4;print('voice over bed %.1f dB'%(20*np.log10(np.sqrt((vp[act]**2).mean())/np.sqrt((BED[act]**2).mean()+1e-9))),'dur',round(NS/SR,2))
