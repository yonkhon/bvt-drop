"""the copy without music, cut to under 60 s, for adding a song inside TikTok / Instagram / YouTube: joined.mp4 + master_nomusic.wav -> 'Friend (no music).mp4'"""
import subprocess, re, numpy as np
from scipy.io import wavfile
FPS = 24; SH = [(a, float(b), float(c)) for a, b, c in re.findall(r'^(s\w+) ([\d.]+) ([\d.]+)', open('shots.txt').read(), re.M)]; N = round(67.375 * FPS); T0 = {a: round(b * FPS) for a, b, c in SH}; nm = [a for a, _, _ in SH]; T1 = {a: (T0[nm[i + 1]] if i + 1 < len(nm) else N) for i, a in enumerate(nm)}
DROP = {'s03', 's08', 's09', 's10'}; TRIM = {'s26': 20, 's24': 12}                     # whole shots, and frames off the end of quiet ones
SEG = []
for a in nm:
    if a in DROP: continue
    f0, f1 = T0[a], T1[a] - TRIM.get(a, 0)
    if SEG and SEG[-1][1] == f0: SEG[-1][1] = f1
    else: SEG.append([f0, f1])
tot = sum(b - a for a, b in SEG); out = lambda f: sum(min(b, f) - a for a, b in SEG if a < f) / FPS
print('segments', SEG, 'length', tot / FPS, 'LOVE lands at', round(out(T0['s19']), 2), 's; music quiet again at', round(out(T0['s25']), 2))
if __name__ == '__main__':
    sr, x = wavfile.read('master_nomusic.wav'); P = []; k = int(.012 * sr)
    for a, b in SEG: y = x[int(a / FPS * sr):int(b / FPS * sr)].astype(np.float32); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; P.append(y)
    wavfile.write('short.wav', sr, np.concatenate(P).astype(np.int16)); sel = '+'.join(f'between(n,{a},{b - 1})' for a, b in SEG)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'joined.mp4', '-i', 'short.wav', '-vf', f"select='{sel}',setpts=N/{FPS}/TB", '-r', str(FPS), '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-af', 'volume=-1.5dB', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', 'Friend (no music).mp4'], check=True)
