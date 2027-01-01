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
WHO=('dax','tobin','emma')
SL={k:wlen(k+'.wav') for k in WHO}
C_D=aft('threw me out');C_T=aft('through the bars');C_E=aft('apart into clouds')
GAPS=sorted([(aft('a feather'),.25),(aft('grav zero'),.35),(C_D,SL['dax']+.3),(aft('floated with it'),.25),(C_T,SL['tobin']+.35),(aft('on the edge floated up'),.3),
             (aft('every hammer broke'),.25),(aft('right over emma'),.15),(aft('held up my feather'),.45),(aft('glowing purple'),.2),
             (C_E,SL['emma']+.3),(aft('to max'),.45),(aft('broken handle'),.2)])
def g(t):return LEAD+t+sum(gl for c,gl in GAPS if t>=c)
def gstart(c):return LEAD+c+sum(gl for c2,gl in GAPS if c2<c)
SIDE_T=dict(dax=gstart(C_D)+.15,tobin=gstart(C_T)+.18,emma=gstart(C_E)+.15)
SIDE=[dict(who=k,at=SIDE_T[k],dur=SL[k]) for k in WHO]
def wt(word,n=0):return g(Wd(word,n)[1])
def we(word,n=0):return g(Wd(word,n)[2])
def at(phrase,n=0):return g(ph_s(phrase,n))
def ate(phrase,n=0):return g(ph_e(phrase,n))
CUT=round(ate('a feather anymore')+.12,3)       # E7: cut right on the last word (loops into frame 0)
VEND=g(N[-1][2]);OUT=round(CUT+.3,3);END_CARD=2.0;TOTAL=round(OUT+END_CARD,3)
if __name__=='__main__':
    print('TOTAL',TOTAL,'CUT',CUT,'OUT',OUT,'VEND',VEND,'fast',round(OUT/1.15+END_CARD,1));print(SIDE)
    for w,s,e in N:print(f'{g(s):.1f} {w}',end=' ')
