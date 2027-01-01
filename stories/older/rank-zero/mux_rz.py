import sys, os, subprocess, wave, numpy as np
sys.path.insert(0, '/home/claude/v1'); import post as Pst
import film_rz as F
SR = Pst.SR; total = F.TOTAL
cuts = [s['t0'] for s in F.SH[1:]]
events = [('pop', 31.6), ('hit', 29.9), ('zap', 70.3), ('zap', 71.6), ('zap', 72.9), ('zap', 73.9), ('hit', 78.6), ('boom', 86.8), ('pop', 90.5), ('pop', 91.0),
          ('hit', 93.2), ('pop', 56.4), ('hit', 51.5), ('hit', 84.1), ('hit', 104.9), ('pop', 4.5), ('pop', 15.2), ('pop', 34.3), ('pop', 67.6), ('pop', 81.7)]
music = Pst.score(total, cuts, events); vox = Pst.voice_track(total)
n = min(len(music), len(vox)); venv = np.convolve(np.abs(vox[:n]), np.ones(2048) / 2048, mode='same')
mix = vox[:n] + music[:n] * .55 * (1 - np.clip(venv * 6, 0, .55)); mix = mix / max(1e-6, np.abs(mix).max()) * .92
with wave.open('mix.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
open('list.txt', 'w').write(''.join(f"file 'scenes/{s['name']}.mp4'\n" for s in F.SH))
R = lambda *a: subprocess.run(list(a), check=True)
R('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'list.txt', '-c', 'copy', 'joined.mp4')
R('ffmpeg', '-v', 'error', '-y', '-i', 'joined.mp4', '-i', 'mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-ar', '44100', '-ac', '1', '-b:a', '192k', '-shortest', 'main.mp4')
o = '/mnt/user-data/uploads/5ee620f9-Subscribe_outro.mp4'
R('ffmpeg', '-v', 'error', '-y', '-i', o, '-vf', 'scale=1080:1920,fps=30,format=yuv420p', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-c:a', 'aac', '-ar', '44100', '-ac', '1', '-b:a', '192k', 'outro.mp4')
open('fin.txt', 'w').write("file 'main.mp4'\nfile 'outro.mp4'\n")
R('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'fin.txt', '-c:v', 'libx264', '-crf', '19', '-preset', 'veryfast', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', sys.argv[1])
print('DONE', sys.argv[1])
