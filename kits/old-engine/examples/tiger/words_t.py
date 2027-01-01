import json,os,re
_D=os.path.dirname(os.path.abspath(__file__))
_d=json.load(open(os.path.join(_D,'words.json')));N=[tuple(w) for w in _d['words']];VOICE=os.path.join(_D,_d['voice'])
def key(w):return re.sub(r'^[.…"“”\'(]+|[.,!?…:;"“”\')—-]+$','',w).lower()
def Wd(word,n=0):return [w for w in N if key(w[0])==word.lower()][n]
def after(word,n=0):
    i=N.index(Wd(word,n));return (N[i][2]+N[i+1][1])/2
LEAD=.3
TEACH_LEN=3.79;EMMA_LEN=6.14;BELL_LEN=3.34;EMMA_L1=(0.,2.5);EMMA_L2=(2.85,6.14)
C_ROCK=after('rock');C_TIGER=after('home');C_TEACH=after('hands');C_EMMA=after('emma',0);C_AGAIN=after('again')
C_HEDGE=after('hedge');C_BELL=after('early');C_VIEWS=after('views')
GAPS=[(C_ROCK,.45),(C_TIGER,.7),(C_TEACH,TEACH_LEN+.3),(C_EMMA,EMMA_LEN+.3),(C_AGAIN,.35),(C_HEDGE,.55),(C_BELL,BELL_LEN+.35),(C_VIEWS,.45)]
def g(t):return LEAD+t+sum(gl for c,gl in GAPS if t>=c)
def gstart(c):return LEAD+c+sum(gl for c2,gl in GAPS if c2<c)
TEACH_T=gstart(C_TEACH)+.12;EMMA_T=gstart(C_EMMA)+.12;BELL_T=gstart(C_BELL)+.15
END_CARD=3.9;REACT=1.1   # END_CARD = story.OUTRO_LEN (subscribe outro)
VEND=g(N[-1][2]);TOTAL=round(VEND+.25+REACT+END_CARD,3)
def wt(word,n=0):return g(Wd(word,n)[1])
def we(word,n=0):return g(Wd(word,n)[2])
if __name__=='__main__':print('TOTAL',TOTAL,'VEND',VEND,'teach',TEACH_T,'emma',EMMA_T,'bell',BELL_T)
