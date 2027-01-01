"""python3 songmap.py dl/song.mp3 [bpm you asked for]  -> real tempo, where the first beat is, loudness and bass per bar (find quiet part / drums in / silence / big part)"""
import sys, subprocess, numpy as np
sr = 22050; x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32); want = float(sys.argv[2]) if len(sys.argv) > 2 else 0
h = 220; n = len(x) // h; F = np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(np.pad(x, 512), 1024)[::h][:n] * np.hanning(1024), axis=1)); on = np.maximum(0, np.diff(np.log1p(F * 8), axis=0)).sum(1); on = on - np.convolve(on, np.ones(41) / 41, 'same'); on = np.maximum(on, 0); fps = sr / h
best = []
for bpm in np.arange(max(55, want * .94) if want else 60, (want * 1.06 if want else 170) + .01, .05):
    p = 60 / bpm * fps; ph = np.arange(0, p, 1.); t = np.arange(0, len(on) - p - 2, p)
    sc = [on[(t + q).astype(int)].sum() / len(t) for q in ph]; k = int(np.argmax(sc)); best.append((sc[k], bpm, ph[k] / fps))
s, bpm, off = max(best); off = off - 60 / bpm if off > 45 / bpm else off; off = max(off, 0.); bar = 240 / bpm; print(f'tempo {bpm:.2f}  beat {60 / bpm:.4f} s  bar (4 beats) {bar:.4f} s  first beat {off:.3f} s  length {len(x) / sr:.1f} s')
for i in range(int(len(x) / sr / bar) + 1):
    a = x[int((off + i * bar) * sr):int((off + (i + 1) * bar) * sr)]
    if len(a) > 2000: f = np.abs(np.fft.rfft(a)) ** 2; fr = np.fft.rfftfreq(len(a), 1 / sr); db = 10 * np.log10((a ** 2).mean() + 1e-9); lo = 10 * np.log10(f[fr < 120].sum() / f.sum() + 1e-9); print(f'bar {i:2d}  {off + i * bar:6.2f} s  {db:6.1f} dB  bass {lo:5.1f}  ' + '#' * max(0, int((db + 45) / 1.2)))
