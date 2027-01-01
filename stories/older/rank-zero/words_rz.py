import json,os,re
_D=os.path.dirname(os.path.abspath(__file__))
_d=json.load(open(os.path.join(_D,'words_rz.json')));N=[tuple(w) for w in _d['words']];SIDE=_d['side']
def key(w):return re.sub(r'^[.…"“”\'(\[]+|[.,!?…:;"“”\')\]—-]+$','',w).lower()
K=[key(w[0]) for w in N]
def idx(phrase,n=0):
    p=[key(x) for x in phrase.split()];hits=[i for i in range(len(K)-len(p)+1) if K[i:i+len(p)]==p];return hits[n]
def g(t):return t
def gstart(c):return c
def Wd(word,n=0):return [w for w in N if key(w[0])==word.lower()][n]
def wt(word,n=0):return Wd(word,n)[1]
def we(word,n=0):return Wd(word,n)[2]
def at(phrase,n=0):return N[idx(phrase,n)][1]
def ate(phrase,n=0):return N[idx(phrase,n)+len(phrase.split())-1][2]
VEND=N[-1][2];CUT=125.2;TOTAL=126.2
if __name__=='__main__':
    print('VEND',VEND,'TOTAL',TOTAL,SIDE)
    for w,s,e in N:print(f'{s:7.2f} {w}',end=' | ')
