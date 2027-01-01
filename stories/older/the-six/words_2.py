"""The Six Part 2 timeline (8 Dec 2026). at(phrase, n) / ate(phrase, n) = video time a phrase starts / ends (count repeats!)."""
import json,os,re,wave
_D=os.path.dirname(os.path.abspath(__file__))
_d=json.load(open(os.path.join(_D,'words.json')));N=[tuple(w) for w in _d['words']];VOICE=os.path.join(_D,_d['voice'])
def key(w):return re.sub(r'^[.…"“”\'(]+|[.,!?…:;"“”\')—-]+$','',w).lower()
K=[key(w[0]) for w in N]
def idx(phrase,n=0):
    p=phrase.lower().split();hits=[i for i in range(len(K)-len(p)+1) if K[i:i+len(p)]==p];return hits[n]
def ph_s(phrase,n=0):return N[idx(phrase,n)][1]
def ph_e(phrase,n=0):i=idx(phrase,n)+len(phrase.split())-1;return N[i][2]
def aft(phrase,n=0):
    i=idx(phrase,n)+len(phrase.split())-1;return (N[i][2]+N[i+1][1])/2 if i+1<len(N) else N[i][2]+.05
def Wd(word,n=0):return [w for w in N if key(w[0])==word.lower()][n]
def wlen(f):
    with wave.open(os.path.join(_D,f)) as w:return w.getnframes()/w.getframerate()
LEAD=.3
SIDE=dict(mum1=wlen('mum1.wav'),mum2=wlen('mum2.wav'),mum3=wlen('mum3.wav'),emma1=wlen('emma1.wav'))
C_MIST=aft('was a mistake');C_MASK=aft('and a mask');C_NAME=aft('my name');C_BIG=aft('got bigger');C_GO=aft('let me go')
C_ME1=aft('mum and emma',0);C_LITTLE=aft('was little');C_STEEL=aft('steel mask');C_BACK=aft('looked back');C_LIGHT=aft('own light')
C_ME2=aft('spoke for me');C_SORRY=aft("i'm sorry");C_NOW=aft('say now');C_GP=aft('like grandpa')
GAPS=sorted([(C_MIST,.35),(C_MASK,.7),(C_NAME,.35),(C_BIG,.45),(C_GO,.3),(C_ME1,SIDE['mum1']+.45),(C_LITTLE,SIDE['mum2']+.4),(C_STEEL,SIDE['mum3']+.5),
      (C_BACK,.5),(C_LIGHT,.4),(C_ME2,.7),(C_SORRY,.6),(C_NOW,SIDE['emma1']+.35),(C_GP,.5)])
def g(t):return LEAD+t+sum(gl for c,gl in GAPS if t>=c)
def gstart(c):return LEAD+c+sum(gl for c2,gl in GAPS if c2<c)
SIDE_T=dict(mum1=gstart(C_ME1)+.2,mum2=gstart(C_LITTLE)+.2,mum3=gstart(C_STEEL)+.25,emma1=gstart(C_NOW)+.15)
SORRY=(Wd("i'm")[1]-.06,Wd('sorry')[2]+.08)      # voice-time span of the mask's line (cut out, pitched down, echoed in the score)
END_CARD=3.9;REACT=1.0
VEND=g(N[-1][2]);TOTAL=round(VEND+.25+REACT+END_CARD,3)
def wt(word,n=0):return g(Wd(word,n)[1])
def we(word,n=0):return g(Wd(word,n)[2])
def at(phrase,n=0):return g(ph_s(phrase,n))
def ate(phrase,n=0):return g(ph_e(phrase,n))
if __name__=='__main__':
    print('TOTAL',TOTAL,'VEND',VEND);print({k:(round(v,2),round(SIDE[k],2)) for k,v in SIDE_T.items()})
