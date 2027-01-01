"""raw narration + word times -> voice.wav (final speed, even loudness, story pauses) + voice.json (words on the film clock, marks)
python3 prep_ml.py raw.mp3 words.json [side.mp3]     words.json = [{text,start,end}] in raw seconds"""
import sys, re, json, subprocess, numpy as np
from scipy.io import wavfile
SR = 48000; raw, wj = sys.argv[1:3]; side = sys.argv[3] if len(sys.argv) > 3 else None
def dec(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
x = dec(raw); W = json.load(open(wj)); W = W.get('words', W); W = [w for w in W if w.get('type', 'word') == 'word' and w['text'].strip() and not w['text'].startswith('[')]
key = lambda w: re.sub(r"[^a-z']", '', w.lower())
# phrase, tempo, target loudness (dBFS), pause BEFORE it (film seconds)
P = [("In this town, saving a life pays one million dollars.", 1.36, -15.5, .05), ("So when a guy fell onto the subway tracks,", 1.17, -16, .07), ("everyone looked at Victor.", 1.26, -16, .07), ("Ninety lives saved.", 1.33, -16, .15), ("Ninety million dollars.", 1.42, -15.5, .12),
     ("Me?", 1.05, -17, .17), ("Zero.", 1.05, -18, .24), ("But today...", 1.26, -17, .2), ("the train was early.", 1.22, -16.5, .16), ("And Victor took a step back.", 1.12, -17.5, .16), ("So I jumped down!", 1.2, -14.5, .18),
     ("There was no time to pull him out.", 1.15, -15.5, .13), ("So I shoved him into the gap between the rails,", 1.14, -15.5, .07), ("and lay on top of him.", 1.12, -16, .06), ("The train went right over us.", 1.14, -16, .16), ("One inch above my head.", 1.18, -20, .17),
     ("Then my zero turned into one million dollars!", 1.33, -15, .60), ("The whole station went crazy!", 1.34, -15, .09), ("But the guy was still shaking.", 1.12, -17.5, .17), ("He pointed at Victor, and said...", 1.1, -16.5, .13), ("I didn't fall.", 1.06, -16.5, .24), ("He PUSHED me!", 1.06, -15, .20),
     ("And suddenly, ninety people remembered the same thing.", 1.28, -18.5, .40), ("A hand...", 1.1, -19, .20), ("on their back.", 1.05, -19.5, .16), ("That was the hole in the system.", 1.13, -15.5, .26), ("Push someone.", 1.26, -16, .15), ("Save them.", 1.3, -16, .07), ("Get paid.", 1.3, -15.5, .07), ("Ninety times!", 1.3, -15, .09),
     ("So the town took every dollar Victor had,", 1.18, -16.5, .16), ("and split it between the people he pushed.", 1.18, -16.5, .06), ("And my million?", 1.12, -16.5, .20), ("I gave it back.", 1.06, -17.5, .16), ("Because I would've done it for free.", 1.1, -17.5, .13), ("Would you?", .98, -17, .28)]
SIDEP = {"I didn't fall.", "He PUSHED me!"}
if side: P = [p for p in P if p[0] not in SIDEP]
if len(W) == 173 and side: W = [w for i, w in enumerate(W) if not (key(w['text']) in ("i", "didn't", "fall", "he", "pushed", "me") and 36.6 < w['start'] < 38.9)]
hop = SR // 200; n = len(x) // hop; E = 20 * np.log10(np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-7); nf = np.percentile(E, 3)
def quiet(a, b):                                                          # the quietest moment between two times
    i, j = int(max(0, a) * 200), max(int(a * 200) + 1, int(b * 200)); return (i + int(np.argmin(np.convolve(E[i:j], np.ones(3) / 3, 'same')))) / 200
out = []; words = []; marks = {}; t = 0.; k = 0
def rms(y): m = np.abs(y) > 10 ** ((nf + 14) / 20); return 20 * np.log10(np.sqrt((y[m] ** 2).mean()) + 1e-9) if m.any() else -60
def render(y, tempo, pitch=1.):
    f = f'rubberband=tempo={tempo}:pitch={pitch}:formant=shifted' if pitch != 1 else f'atempo={tempo}'
    r = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], input=y.astype(np.float32).tobytes(), capture_output=True, check=True); return np.frombuffer(r.stdout, np.float32).copy()
for phr, tempo, tgt, gap in P:
    ks = [key(w) for w in phr.split()]; assert [key(w['text']) for w in W[k:k + len(ks)]] == ks, (phr, [w['text'] for w in W[k:k + len(ks)]])
    ws = W[k:k + len(ks)]; a, b = ws[0]['start'], ws[-1]['end']; pa = W[k - 1]['end'] if k else 0.; nb = W[k + len(ks)]['start'] if k + len(ks) < len(W) else len(x) / SR
    s = quiet(max(pa - .05, a - .12), a + .02) if a - pa < .12 else max(pa, a - .04); e = quiet(b - .03, min(nb + .05, b + .12)) if nb - b < .12 else min(nb, b + .09)
    y = x[int(s * SR):int(e * SR)].copy(); fd = int(.006 * SR); y[:fd] *= np.linspace(0, 1, fd); y[-fd:] *= np.linspace(1, 0, fd)
    is_side = phr in SIDEP; z = render(y, tempo, 1.13 if is_side else 1.); g_ = np.clip(tgt - rms(z), -5, 13); z *= 10 ** (g_ / 20)
    if phr.startswith('Then my zero'): marks['silence'] = [round(t + .04, 3), round(gap - .04, 3)]
    t += gap
    if phr == "I didn't fall.": marks['side'] = round(t, 3)
    if phr == "He PUSHED me!": marks['side2'] = round(t, 3)
    out.append((t, z)); r_ = len(z) / SR / max(1e-6, (e - s))
    for w in ws: words.append([w['text'] if w['text'][-1:] in '.!?,…' or True else w['text'], round(t + max(0, w['start'] - s) * r_, 3), round(t + (min(w['end'], e) - s) * r_, 3)])
    # keep the script's own punctuation for the captions
    for q, tx in zip(words[-len(ks):], phr.split()): q[0] = tx
    print(f'{t:6.2f} +{len(z)/SR:4.2f}s  gain {g_:+5.1f} dB  {len(ks)/(len(z)/SR):4.1f} w/s  {phr}')
    t += len(z) / SR; k += len(ks)
    if side and phr.startswith('He pointed'):
        z = dec(side); m = np.where(np.abs(z) > .02)[0]; z = z[max(0, m[0] - 800):m[-1] + 2400]; z = render(z, 1.12); z *= 10 ** (np.clip(-16 - rms(z), -6, 12) / 20); t += .22; marks['side'] = round(t, 3); marks['side_len'] = round(len(z) / SR, 3); out.append((t, z)); print(f'{t:6.2f} +{len(z)/SR:4.2f}s  (side voice)'); t += len(z) / SR
v = np.zeros(int((t + .3) * SR), np.float32)
for t0, z in out: i = int(t0 * SR); v[i:i + len(z)] += z[:len(v) - i]
v = np.tanh(v * 1.2) / 1.2 if np.abs(v).max() > .98 else v; wavfile.write('voice.wav', SR, v); marks['end'] = round(t, 3)
json.dump(dict(words=words, marks=marks), open('voice.json', 'w')); print('words', len(words), 'end', round(t, 2), marks)
