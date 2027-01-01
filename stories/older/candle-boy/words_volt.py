import json,os,re,wave
_D=os.path.dirname(os.path.abspath(__file__))
_d=json.load(open(os.path.join(_D,'words.json')));N=[tuple(w) for w in _d['words']];VOICE=os.path.join(_D,_d['voice'])
def key(w):return re.sub(r'^[.…"“”\'(\[]+|[.,!?…:;"“”\')\]—-]+$','',w).lower()
K=[key(w[0]) for w in N]
def idx(phrase,n=0):
    p=[key(x) for x in phrase.split()];hits=[i for i in range(len(K)-len(p)+1) if K[i:i+len(p)]==p];return hits[n]
def ph_s(phrase,n=0):return N[idx(phrase,n)][1]
def ph_e(phrase,n=0):i=idx(phrase,n)+len(phrase.split())-1;return N[i][2]
def aft(phrase,n=0):
    i=idx(phrase,n)+len(phrase.split())-1;return (N[i][2]+N[i+1][1])/2 if i+1<len(N) else N[i][2]+.05
def Wd(word,n=0):return [w for w in N if key(w[0])==word.lower()][n]
def wlen(f):
    with wave.open(os.path.join(_D,f)) as w:return w.getnframes()/w.getframerate()
COLD=0.                       # frame 0 = Jake's zero happening (ACTIVE LESSON 2)
LEAD=.05
WHO=('kane','wick','emma')
SL={k:wlen(k+'.wav') for k in WHO}
C_K=aft('shoved me out');C_W=aft('through the gate');C_E=aft('came home');C_BR=aft('a deep breath',1)
GAPS=sorted([(aft('a candle'),.25),(aft('volt zero'),.35),(C_K,SL['kane']+.3),(aft('scared of me'),.25),(C_W,SL['wick']+.35),(aft('lamp outside the wall lit up'),.3),
             (aft('and swallowed it'),.35),(aft('right over emma'),.15),(aft('opened its mouth',1),.2),(C_BR,.55),(aft('keeps growing'),.2),(aft('million sparks'),.35),
             (C_E,SL['emma']+.3),(aft('to max'),.5),(aft('city roared'),.35),(aft('got a fizzle'),.15)])
def g(t):return LEAD+t+sum(gl for c,gl in GAPS if t>=c)
def gstart(c):return LEAD+c+sum(gl for c2,gl in GAPS if c2<c)
SIDE_T=dict(kane=gstart(C_K)+.15,wick=gstart(C_W)+.18,emma=gstart(C_E)+.15)
SIDE=[dict(who=k,at=SIDE_T[k],dur=SL[k]) for k in WHO]
def wt(word,n=0):return g(Wd(word,n)[1])
def we(word,n=0):return g(Wd(word,n)[2])
def at(phrase,n=0):return g(ph_s(phrase,n))
def ate(phrase,n=0):return g(ph_e(phrase,n))
CUT=round(ate('lit a candle back')+.95,3)
VEND=g(N[-1][2]);OUT=round(CUT+.35,3);END_CARD=2.0;TOTAL=round(OUT+END_CARD,3)
if __name__=='__main__':
    print('TOTAL',TOTAL,'CUT',CUT,'OUT',OUT,'VEND',VEND,'fast',round(OUT/1.15+END_CARD,1));print(SIDE)
    for w,s,e in N:print(f'{g(s):.1f} {w}',end=' ')
