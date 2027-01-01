import json,os,re,wave
_D=os.path.dirname(os.path.abspath(__file__))
_d=json.load(open(os.path.join(_D,'words.json')));N=[tuple(w) for w in _d['words']];VOICE=os.path.join(_D,_d['voice'])
def key(w):return re.sub(r'^[.…"“”\'(]+|[.,!?…:;"“”\')—-]+$','',w).lower()
K=[key(w[0]) for w in N]
def idx(phrase,n=0):
    """index of the first word of the nth occurrence of a phrase (space separated)"""
    p=phrase.lower().split();hits=[i for i in range(len(K)-len(p)+1) if K[i:i+len(p)]==p];return hits[n]
def ph_s(phrase,n=0):return N[idx(phrase,n)][1]
def ph_e(phrase,n=0):i=idx(phrase,n)+len(phrase.split())-1;return N[i][2]
def aft(phrase,n=0):
    i=idx(phrase,n)+len(phrase.split())-1;return (N[i][2]+N[i+1][1])/2 if i+1<len(N) else N[i][2]+.05
def Wd(word,n=0):return [w for w in N if key(w[0])==word.lower()][n]
def wlen(f):
    with wave.open(os.path.join(_D,f)) as w:return w.getnframes()/w.getframerate()
LEAD=.3
SIDE=dict(emma1=2.34,emma2=1.6237,god1=2.82,god2=2.06,god3=1.9096)   # fixed slot lengths (the clips fit inside their gaps)
C_UP=aft('i stood up');C_GATE=aft('comes back');C_BACK=aft('came back to me');C_EMMA=aft('three years');C_POINT=aft('pointed at me')
C_STEP=aft('pounded every step');C_BRIGHT=aft('burned brighter');C_ESTOOD=aft('emma stood up');C_STARS=aft('sea of stars');C_CRACK=aft('six thrones cracked')
C_THEM=aft('too big for them');C_CHEER=aft('city cheered');C_SEVEN=aft('found a seventh');C_TOME=aft('again to me')
GAPS=sorted([(C_UP,.45),(C_GATE,.3),(C_BACK,.45),(C_EMMA,SIDE['emma1']+.35),(C_POINT,SIDE['god1']+.35),(C_STEP,SIDE['god2']+.55),(C_BRIGHT,.3),
      (C_ESTOOD,SIDE['emma2']+.3),(C_STARS,.5),(C_CRACK,.7),(C_THEM,SIDE['god3']+.4),(C_CHEER,.7),(C_SEVEN,.55),(C_TOME,.45)])
def g(t):return LEAD+t+sum(gl for c,gl in GAPS if t>=c)
def gstart(c):return LEAD+c+sum(gl for c2,gl in GAPS if c2<c)
SIDE_T=dict(emma1=gstart(C_EMMA)+.15,god1=gstart(C_POINT)+.15,god2=gstart(C_STEP)+.2,emma2=gstart(C_ESTOOD)+.12,god3=gstart(C_THEM)+.18)
END_CARD=3.9;REACT=1.0
VEND=g(N[-1][2]);TOTAL=round(VEND+.25+REACT+END_CARD,3)
def wt(word,n=0):return g(Wd(word,n)[1])
def we(word,n=0):return g(Wd(word,n)[2])
def at(phrase,n=0):return g(ph_s(phrase,n))     # video time a phrase starts
def ate(phrase,n=0):return g(ph_e(phrase,n))    # video time a phrase ends
if __name__=='__main__':
    print('TOTAL',TOTAL,'VEND',VEND);print({k:(round(v,2),round(SIDE[k],2)) for k,v in SIDE_T.items()})
    for w,s,e in N:print(f'{g(s):7.2f} {w}',end=' | ')
