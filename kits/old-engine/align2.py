"""snap ElevenLabs scribe word times to the real audio: phrases (split at sentence punctuation) -> speech segments -> linear map -> energy-dip boundaries"""
import sys,re,json,subprocess,numpy as np
from scipy.io import wavfile
def load(p):
    sr,x=wavfile.read(p);x=x.astype(np.float32);return sr,(x/32768 if np.abs(x).max()>2 else x)
def segments(p,th=-40,d=.12):
    o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af',f'silencedetect=noise={th}dB:d={d}','-f','null','-'],capture_output=True,text=True).stderr
    st=[float(a) for a in re.findall(r'silence_start: ([\d.]+)',o)];en=[float(a) for a in re.findall(r'silence_end: ([\d.]+)',o)]
    sr,x=load(p);D=len(x)/sr;seg=[];pos=0.
    if st and st[0]<=.01:pos=en[0];st,en=st[1:],en[1:]
    for a,b in zip(st,en+[D]*(len(st)-len(en))):
        if a>pos+.03:seg.append([pos,a])
        pos=b
    if pos<D-.05:seg.append([pos,D])
    return seg,sr,x
def align(wav,words):
    """words: [(text,s,e)] without tags. returns [(text,s,e)] snapped"""
    seg,sr,x=segments(wav)
    ph=[];cur=[]
    for i,w in enumerate(words):
        cur.append(i)
        nxt=words[i+1] if i+1<len(words) else None
        if re.search(r'[.?!…]["\'”’]*$',w[0]) or (nxt and nxt[1]-w[2]>.3) or not nxt:ph.append(cur);cur=[]
    # ordered match of phrase breaks (scribe) to real pauses (audio): sequence alignment, so drift can't steal audio
    pauses=[((seg[i][1]+seg[i+1][0])/2,seg[i][1],seg[i+1][0]) for i in range(len(seg)-1)]
    bnd=[(words[ph[k][-1]][2]+words[ph[k+1][0]][1])/2 for k in range(len(ph)-1)]
    m,n=len(bnd),len(pauses);INF=1e9;SKB,SKP=.7,.25
    D=np.full((m+1,n+1),INF);D[0,:]=np.arange(n+1)*SKP;D[:,0]=np.arange(m+1)*SKB;bk={}
    for i in range(1,m+1):
        for j in range(1,n+1):
            c=abs(bnd[i-1]-pauses[j-1][0]);opts=[(D[i-1,j-1]+(c if c<1.3 else INF),'m'),(D[i-1,j]+SKB,'b'),(D[i,j-1]+SKP,'p')]
            D[i,j],bk[i,j]=min(opts,key=lambda o:o[0])
    i,j=m,n;match={}
    while i>0 and j>0:
        o=bk[(i,j)]
        if o=='m':match[i-1]=j-1;i-=1;j-=1
        elif o=='b':i-=1
        else:j-=1
    groups=[];cur=[];lo=seg[0][0];spans=[]
    for k in range(len(ph)):
        cur+=ph[k]
        if k in match or k==len(ph)-1:
            hi=pauses[match[k]][1] if k in match else seg[-1][1]
            groups.append(cur);spans.append((lo,hi));cur=[]
            if k in match:lo=pauses[match[k]][2]
    ph=groups;SS=[[s_ for s_ in seg if s_[0]>=a-1e-3 and s_[1]<=b+1e-3] for a,b in spans]
    h=int(.005*sr);en=np.sqrt(np.convolve(x**2,np.ones(int(.012*sr))/int(.012*sr),'same'))[::h]
    def snap(t,w=.05):
        i0=int(max(0,t-w)*sr/h);i1=int((t+w)*sr/h)+1;return (i0+int(np.argmin(en[i0:i1])))*h/sr
    out=list(words);rep=[]
    for k,p in enumerate(ph):
        ss=sorted(SS[k])
        a0=words[p[0]][1];a1=words[p[-1]][2]
        if not ss:rep.append((k,' '.join(words[i][0] for i in p),'NO SEGMENT'));continue
        t0=ss[0][0];t1=ss[-1][1]
        M=lambda t:t0+(t-a0)*(t1-t0)/max(a1-a0,1e-3)
        TT=[[M(words[i][1]),M(words[i][2])] for i in p];TT[0][0]=t0;TT[-1][1]=t1
        for j in range(len(TT)-1):
            gap=[g for g in zip([s[1] for s in ss[:-1]],[s[0] for s in ss[1:]])]
            bnd=(TT[j][1]+TT[j+1][0])/2
            # a pause inside the phrase: put the boundary on it if one is near
            near=[g for g in gap if abs((g[0]+g[1])/2-bnd)<.35]
            if near:TT[j][1]=near[0][0];TT[j+1][0]=near[0][1]
            else:c=snap(bnd);TT[j][1]=c;TT[j+1][0]=c
        for i,(s_,e_) in zip(p,TT):out[i]=(words[i][0],round(s_,3),round(max(e_,s_+.05),3))
        rep.append((k,' '.join(words[i][0] for i in p),f'scribe {a0:.2f}-{a1:.2f}  audio {t0:.2f}-{t1:.2f}  segs {len(ss)}'))
    return out,rep,seg,en,h/sr
def quiet_before(en,dt,t,lim=.6,db=-48):
    """latest time before t where energy is below db (for a clean splice)"""
    th=10**(db/20);i=int(t/dt)
    for k in range(i,max(0,i-int(lim/dt)),-1):
        if en[k]<th and en[k-1]<th and en[k-2]<th:return k*dt
    return t-.05
if __name__=='__main__':
    from words2 import N
    out,rep,seg,en,dt=align(sys.argv[1],N)
    for r in rep:print(*r)
    for a,b_ in zip(N,out):
        if abs(a[1]-b_[1])>.12:print('moved',a[0],a[1],'->',b_[1])
