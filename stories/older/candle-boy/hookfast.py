"""speed up the opening of narr.wav (natural pitch): segments [(end_s, factor)] then the rest at 1.0; remaps words.json"""
import json,subprocess,shutil,os
SEG=[(3.42,1.22),(24.2,1.06)]
if not os.path.exists('narr0.wav'): shutil.copy('narr.wav','narr0.wav'); shutil.copy('words.json','words0.json')
D=float(subprocess.check_output('ffprobe -v error -show_entries format=duration -of csv=p=0 narr0.wav',shell=True))
a=0;fc='';n=0;mp=[]
new=0
for e,k in SEG+[(D,1.)]:
    fc+=f'[0:a]atrim={a}:{e},asetpts=PTS-STARTPTS,atempo={k}[s{n}];';mp.append((a,e,new,k));new+=(e-a)/k;a=e;n+=1
fc+=''.join(f'[s{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1[o]'
subprocess.run(['ffmpeg','-v','error','-y','-i','narr0.wav','-filter_complex',fc,'-map','[o]','-c:a','pcm_s16le','narr.wav'],check=True)
def m(t):
    for a,e,nw,k in mp:
        if t<=e: return round(nw+(t-a)/k,3)
    return new
w=json.load(open('words0.json'));w['words']=[(x,m(s),m(e)) for x,s,e in w['words']];json.dump(w,open('words.json','w'));print(new)
