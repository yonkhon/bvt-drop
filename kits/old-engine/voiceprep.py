"""narration mp3 + ElevenLabs scribe words json -> narr.wav (long pauses trimmed, sped up) + words.json (timings mapped + snapped to audio)
usage (run in the video folder): python3 $BVE/engine/voiceprep.py narr.mp3 scribe_words.json [tempo=1.12]"""
import sys,os,json,subprocess,numpy as np
from scipy.io import wavfile
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from align2 import align
TEMPO=float(sys.argv[3]) if len(sys.argv)>3 else 1.12;KEEP=.36
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',sys.argv[1],'-ac','1','-ar','48000','-c:a','pcm_f32le','narr_orig.wav'],check=True);TH=-42;MIN=.4
sr,x=wavfile.read('narr_orig.wav');x=x.astype(np.float32)
o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','narr_orig.wav','-af',f'silencedetect=noise={TH}dB:d={MIN}','-f','null','-'],capture_output=True,text=True).stderr
import re
st=[float(a) for a in re.findall(r'silence_start: ([\d.]+)',o)];en=[float(a) for a in re.findall(r'silence_end: ([\d.]+)',o)]
sil=[(a,b) for a,b in zip(st,en) if a>.05]
# build trimmed audio + time map (orig -> trimmed)
pieces=[];mp=[(0.,0.)];pos=0;tpos=0.
for a,b in sil:
    ia=int((a+KEEP/2)*sr);ib=int((b-KEEP/2)*sr)
    pieces.append(x[pos:ia]);tpos+=(ia-pos)/sr;mp.append((a+KEEP/2,tpos));pos=ib;mp.append((b-KEEP/2,tpos))
pieces.append(x[pos:]);tpos+=(len(x)-pos)/sr;mp.append((len(x)/sr,tpos))
fd=int(.01*sr);y=[]
for p in pieces:
    p=p.copy()
    if len(p)>2*fd:p[:fd]*=np.linspace(0,1,fd);p[-fd:]*=np.linspace(1,0,fd)
    y.append(p)
y=np.concatenate(y);wavfile.write('narr_trim.wav',sr,y.astype(np.float32))
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i','narr_trim.wav','-af',f'atempo={TEMPO}','-c:a','pcm_f32le','narr.wav'],check=True)
M=np.array(mp)
def tmap(t):return float(np.interp(t,M[:,0],M[:,1]))/TEMPO
W=json.load(open(sys.argv[2]));W=W.get('words',W);words=[];buf=None
for w in W:
    t=w['text'].strip()
    if w.get('type','word')!='word' or not t:continue
    if t.startswith('[') or buf is not None:
        buf=(buf+' '+t) if buf else t
        if t.endswith(']'):buf=None
        continue
    words.append((t,round(tmap(float(w['start'])),3),round(tmap(float(w['end'])),3)))
out,rep,seg,en_,dt=align('narr.wav',words)
for r in rep:print(*r)
json.dump(dict(voice='narr.wav',words=out),open('words.json','w'))
print('orig',round(len(x)/sr,2),'trim',round(len(y)/sr,2),'final',round(len(y)/sr/TEMPO,2))
