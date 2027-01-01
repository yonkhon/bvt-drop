"""mix.wav -> master.wav at -14 LUFS, limiter at -2.4 dB"""
import subprocess,re
def meas(f):
    o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true:framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',o)[-1])
g=-14-meas('mix.wav')[0]
for it in range(4):
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i','mix.wav','-af',f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.70:attack=3:release=60:level=false,aresample=48000','-c:a','pcm_s16le','master.wav'],check=True)
    i,p=meas('master.wav'); print(round(g,2),i,p); g+=-14-i
    if abs(-14-i)<.15: break
