"""python3 newvoice.py narr.mp3 transcript.json -> words.json (snapped to audio, splice points picked)
transcript.json: ElevenLabs scribe words [{text,start,end,type}] (tags like [softly] are dropped)"""
import sys,json,re,subprocess
import sys,os
sys.path.insert(0,os.environ.get('BVE_ENGINE',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','engine')))
from align2 import align,quiet_before
mp3,tj=sys.argv[1],sys.argv[2]
wav=re.sub(r'\.mp3$','',mp3)+'.wav'
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',mp3,'-ac','1','-ar','48000','-c:a','pcm_f32le',wav],check=True)
W=json.load(open(tj));W=W.get('words',W)
words=[];buf=None
for w in W:
    t=w['text'].strip()
    if w.get('type','word')!='word' or not t:continue
    if t.startswith('[') or buf is not None:
        buf=(buf+' '+t) if buf else t
        if t.endswith(']'):buf=None
        continue
    words.append((t,float(w['start']),float(w['end'])))
out,rep,seg,en,dt=align(wav,words)
for r in rep:print(*r)
i_note=[k for k,w in enumerate(out) if w[0].strip('.,!?…').lower()=='note'][0]
cutA=round((out[i_note][2]+out[i_note+1][1])/2,3)
i_one=[k for k,w in enumerate(out) if w[0].strip('.,!?').lower()=='one'][0]
# a gasp right before ONE can get merged into the same speech segment: split at the deepest dip
import numpy as np
w=out[i_one];k0=int((w[1]+.05)/dt);k1=int(min(w[2]-.15,w[1]+.7)/dt)
if k1>k0:
    seg_=20*np.log10(en[k0:k1]+1e-6);m=int(np.argmin(seg_))
    if seg_[m]<-42:
        k=k0+m
        while k<len(en)-1 and 20*np.log10(en[k]+1e-6)<-30:k+=1
        out[i_one]=(w[0],round(k*dt,3),w[2]);print('split gasp/ONE at',round((k0+m)*dt,3),'ONE starts',round(k*dt,3))
cutB=round(quiet_before(en,dt,out[i_one][1]-.02),3)
json.dump(dict(voice=wav,words=out,cutA=cutA,cutB=cutB),open('words.json','w'))
print('cutA',cutA,'cutB',cutB,'words',len(out))
