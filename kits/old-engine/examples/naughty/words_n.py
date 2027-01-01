import json,os,re
_D=os.path.dirname(os.path.abspath(__file__))
_d=json.load(open(os.path.join(_D,'words.json')));N=[tuple(w) for w in _d['words']];VOICE=os.path.join(_D,_d['voice'])
def key(w):return re.sub(r'^[.…"“”\'(]+|[.,!?…:;"“”\')—-]+$','',w).lower()
def Wd(word,n=0):return [w for w in N if key(w[0])==word.lower()][n]
def after(word,n=0):
    i=N.index(Wd(word,n));return (N[i][2]+N[i+1][1])/2
LEAD=.3
CUTN=after('naughty',0)    # stamp sting after "Naughty."
CUTNICE=after('nice',1)    # cheer after "I was NICE!"
CUTNOTE=after('note',0)    # beat before the note is read
GAPS=[(CUTN,.55),(CUTNICE,.6),(CUTNOTE,.35)]
def g(t):return LEAD+t+sum(gl for c,gl in GAPS if t>=c)
def gstart(c):return LEAD+c+sum(gl for c2,gl in GAPS if c2<c)
STAMP_T=g(Wd('naughty',0)[1])+.05;NICE_T=g(Wd('nice',1)[1])+.05
END_CARD=2.4;SMIRK=1.8
VEND=g(N[-1][2]);TOTAL=round(VEND+.25+SMIRK+END_CARD,3)
def wt(word,n=0):return g(Wd(word,n)[1])
def we(word,n=0):return g(Wd(word,n)[2])
