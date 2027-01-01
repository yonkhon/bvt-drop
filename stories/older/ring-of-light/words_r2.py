import json,os,re,wave
_D=os.path.dirname(os.path.abspath(__file__))
_d=json.load(open(os.path.join(_D,'words.json')));N=[tuple(w) for w in _d['words']];VOICE=os.path.join(_D,_d['voice'])
def key(w):return re.sub(r'^[.…"“”\'(]+|[.,!?…:;"“”\')—-]+$','',w).lower()
def Wd(word,n=0):return [w for w in N if key(w[0])==word.lower()][n]
def after(word,n=0):
    i=N.index(Wd(word,n));return (N[i][2]+N[i+1][1])/2 if i+1<len(N) else N[i][2]+.05
def wlen(f):
    with wave.open(os.path.join(_D,f)) as w:return w.getnframes()/w.getframerate()
LEAD=.3
SIDE=dict(prest1=wlen('prest1.wav'),prest2=wlen('prest2.wav'),mayor=wlen('mayor.wav'),emma=wlen('emma.wav'),dex1=wlen('dex1.wav'),dex2=wlen('dex2.wav'),keeper=wlen('keeper.wav'))
C_PREST=after('preston',0);C_MAYOR=after('square');C_EMMA=after('light',0);C_DEX=after('dex',1);C_LION=after('lion',1)
C_BEAM=after('amulet',3);C_SNEEZE=after('sneezed');C_ZERO=after('fake',1);C_KEEP=after('hand');C_EYE=after('opened');C_UP=after('up',1);C_STAND=after('stands')
GAPS=sorted([(C_PREST,SIDE['prest1']+.35),(C_MAYOR,SIDE['mayor']+.4),(C_EMMA,SIDE['emma']+.3),(C_DEX,SIDE['dex1']+.35),(C_LION,SIDE['prest2']+.9),
      (C_BEAM,.75),(C_SNEEZE,.8),(C_ZERO,SIDE['dex2']+.8),(C_KEEP,SIDE['keeper']+.4),(C_EYE,.9),(C_UP,.35),(C_STAND,.3)])
def g(t):return LEAD+t+sum(gl for c,gl in GAPS if t>=c)
def gstart(c):return LEAD+c+sum(gl for c2,gl in GAPS if c2<c)
SIDE_T=dict(prest1=gstart(C_PREST)+.15,mayor=gstart(C_MAYOR)+.2,emma=gstart(C_EMMA)+.12,dex1=gstart(C_DEX)+.15,prest2=gstart(C_LION)+.1,dex2=gstart(C_ZERO)+.35,keeper=gstart(C_KEEP)+.2)
END_CARD=3.9;REACT=1.0
VEND=g(N[-1][2]);TOTAL=round(VEND+.25+REACT+END_CARD,3)
def wt(word,n=0):return g(Wd(word,n)[1])
def we(word,n=0):return g(Wd(word,n)[2])
if __name__=='__main__':
    print('TOTAL',TOTAL,'VEND',VEND);print({k:(round(v,2),round(SIDE[k],2)) for k,v in SIDE_T.items()})
    for w,s,e in N:print(f'{g(s):7.2f} {w}',end=' | ')
