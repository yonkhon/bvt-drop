import json,os,re
_D=os.path.dirname(os.path.abspath(__file__))
_d=json.load(open(os.path.join(_D,'words.json')));N=[tuple(w) for w in _d['words']];VOICE=os.path.join(_D,_d['voice'])
def key(w):return re.sub(r'^[.…"“”\'(]+|[.,!?…:;"“”\')—-]+$','',w).lower()
def Wd(word,n=0):return [w for w in N if key(w[0])==word.lower()][n]
def after(word,n=0):
    i=N.index(Wd(word,n));return (N[i][2]+N[i+1][1])/2
LEAD=1.45                    # PART 2 title card before the narration
EMMA_LEN=5.17
CUTFROZE=after('froze',0);CUTWHY=after('why',0);CUTGLOW=after('glowing',0)
GAPS=[(CUTFROZE,.3),(CUTWHY,EMMA_LEN+.55),(CUTGLOW,.35)]
def g(t):return LEAD+t+sum(gl for c,gl in GAPS if t>=c)
def gstart(c):return LEAD+c+sum(gl for c2,gl in GAPS if c2<c)
EMMA_T0=gstart(CUTWHY)+.25;EMMA_GP=EMMA_T0+3.45
END_CARD=2.4;REACT=1.8
VEND=g(N[-1][2]);TOTAL=round(VEND+.25+REACT+END_CARD,3)
def wt(word,n=0):return g(Wd(word,n)[1])
def we(word,n=0):return g(Wd(word,n)[2])
