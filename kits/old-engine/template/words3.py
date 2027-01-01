import json,os,re
_D=os.path.dirname(os.path.abspath(__file__))
_d=json.load(open(os.path.join(_D,'words.json')));N=[tuple(w) for w in _d['words']];VOICE=os.path.join(_D,_d['voice'])
def key(w):return re.sub(r'^[.…"“”\'(]+|[.,!?…:;"“”\')—-]+$','',w).lower()
def Wd(word,n=0):return [w for w in N if key(w[0])==word.lower()][n]
def after(word,n=0):
    i=N.index(Wd(word,n));return (N[i][2]+N[i+1][1])/2
LEAD=.3
CUT0=after("didn't",0)       # stinger beat after "It didn't."
CUT1=after('downstairs',0)  # Mum calls "Max?"
CUT2=after('smiling',0)      # Mum: "Morning, sweetie."
GAPS=[(CUT0,.4),(CUT1,1.15),(CUT2,1.5)]
def g(t):return LEAD+t+sum(gl for c,gl in GAPS if t>=c)
def gstart(c):return LEAD+c+sum(gl for c2,gl in GAPS if c2<c)
MAX_T0=gstart(CUT1)+.18;MORN_T0=gstart(CUT2)+.2;STING_T=gstart(CUT0)+.05
END_CARD=2.4
VEND=g(N[-1][2]);TOTAL=round(VEND+.55+END_CARD,3)
def wt(word,n=0):return g(Wd(word,n)[1])
def we(word,n=0):return g(Wd(word,n)[2])
