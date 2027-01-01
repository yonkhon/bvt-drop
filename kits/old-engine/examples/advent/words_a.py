import json,os,re
_D=os.path.dirname(os.path.abspath(__file__))
_d=json.load(open(os.path.join(_D,'words.json')));N=[tuple(w) for w in _d['words']];VOICE=os.path.join(_D,_d['voice'])
def key(w):return re.sub(r'^[.…"“”\'(]+|[.,!?…:;"“”\')—-]+$','',w).lower()
def Wd(word,n=0):return [w for w in N if key(w[0])==word.lower()][n]
def after(word,n=0):
    i=N.index(Wd(word,n));return (N[i][2]+N[i+1][1])/2
LEAD=.3
CUT24=after('open',1)      # sting after "door twenty-four... was already open."
CUTK=after('knocked',0)    # Mum outside the door
CUTM=after('me',0)         # "Don't." from the stairs
GAPS=[(CUT24,.5),(CUTK,4.6),(CUTM,1.25)]
def g(t):return LEAD+t+sum(gl for c,gl in GAPS if t>=c)
def gstart(c):return LEAD+c+sum(gl for c2,gl in GAPS if c2<c)
STING24=gstart(CUT24)+.05;KNOCK_T=gstart(CUTK)+.05;MUM_T0=gstart(CUTK)+.55;DONT_T0=gstart(CUTM)+.3
END_CARD=2.4
VEND=g(N[-1][2]);TOTAL=round(VEND+.45+END_CARD,3)
def wt(word,n=0):return g(Wd(word,n)[1])
def we(word,n=0):return g(Wd(word,n)[2])
