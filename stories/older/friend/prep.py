"""raw narration + word times -> voice.wav (final speed, even loudness, story pauses) + voice.json (words on the film clock, marks)
python3 prep_ms.py raw.mp3 words.json [side.mp3]     words.json = [{text,start,end}] in raw seconds"""
import sys, re, json, subprocess, numpy as np
from scipy.io import wavfile
SR = 48000; raw, wj = sys.argv[1:3]; side = sys.argv[3] if len(sys.argv) > 3 else None
def dec(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
x = dec(raw); W = json.load(open(wj)); W = W.get('words', W); W = [w for w in W if w.get('type', 'word') == 'word' and w['text'].strip() and not w['text'].startswith('[')]
key = lambda w: re.sub(r"[^a-z']", '', w.lower())
# phrase, tempo, target loudness (dBFS), pause BEFORE it (film seconds)
P = [("In this town,", 1.13, -16, .10), ("you can see what you are to someone.", 1.13, -16, .12), ("It floats right over your head.", 1.13, -16.5, .30),
     ("To my mum,", 1.12, -16, .36), ("I'm My Baby.", 1.08, -16, .10), ("To my dog?", 1.12, -16, .34), ("Food Guy.", 1.06, -16, .14), ("And to Mira...", 1.06, -16.5, .40), ("I'm Friend.", 1.02, -16.5, .40),
     ("Everyone's word changes.", 1.10, -16.5, .70), ("I was the only one whose never did.", 1.10, -16.5, .26), ("So I tried harder.", 1.12, -16, .40),
     ("I walked her home, every single night.", 1.12, -16, .26), ("I gave her my coat in the rain.", 1.12, -16, .62), ("And when she got sick, I stayed for nine days.", 1.12, -16.5, .58), ("@mira", 1.08, -16, .30),
     ("And it changed!", 1.10, -15.5, .60), ("Good Friend.", 1.06, -15.5, .14), ("I was so happy, I ran all the way home.", 1.14, -15.5, .22),
     ("Then one day,", 1.08, -16.5, .85), ("a new guy walked up to her and said...", 1.10, -16.5, .12), ("@hi", 1.0, -14, .32),
     ("That's it.", 1.04, -15, 2.55), ("That's all he said.", 1.06, -15, .34), ("I did everything.", 1.02, -14.5, .95), ("And he said hi.", 1.04, -15, .30),
     ("That night,", 1.04, -17, 4.60), ("I asked the mirror what I am to me.", 1.04, -17, .22), ("And there was one more word.", 1.05, -17, 3.30), ("The whole time.", 1.02, -17.5, .36), ("@girl", 1.0, -17.5, .80),
     ("I just never turned around.", 1.02, -17.5, .50), ("Because it's raining.", 1.06, -17, .85), ("And Mira forgot her umbrella again.", 1.08, -17, .34)]
SIDEP = set(); SIDET = {'@mira': ["Aww...", "you're", "such", "a", "good", "friend,", "Jake!"], '@hi': ["Hi."], '@girl': ["Jake...", "turn", "around."]}
SIDEW = {'@mira': [(.32, 1.12), (1.2, 1.52), (1.64, 1.76), (1.92, 2.03), (2.13, 2.24), (2.4, 2.64), (2.72, 3.28)], '@hi': [(.24, .88)], '@girl': [(.24, 1.2), (1.28, 1.44), (1.52, 2.4)]}
MARK = {}
hop = SR // 200; n = len(x) // hop; E = 20 * np.log10(np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-7); nf = np.percentile(E, 3)
def quiet(a, b):                                                          # the quietest moment between two times
    i, j = int(max(0, a) * 200), max(int(a * 200) + 1, int(b * 200)); return (i + int(np.argmin(np.convolve(E[i:j], np.ones(3) / 3, 'same')))) / 200
out = []; words = []; marks = {}; t = 0.; k = 0; seen = {}
def rms(y): m = np.abs(y) > 10 ** ((nf + 14) / 20); return 20 * np.log10(np.sqrt((y[m] ** 2).mean()) + 1e-9) if m.any() else -60
def render(y, tempo, pitch=1.):
    f = f'rubberband=tempo={tempo}:pitch={pitch}:formant=shifted' if pitch != 1 else f'atempo={tempo}'
    r = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], input=y.astype(np.float32).tobytes(), capture_output=True, check=True); return np.frombuffer(r.stdout, np.float32).copy()
for phr, tempo, tgt, gap in P:
    if phr[0] == '@':                                                     # another voice
        z = dec(f'dl/{phr[1:]}.mp3'); m = np.where(np.abs(z) > .012)[0]; s0 = max(0, m[0] / SR - .02); z = z[int(s0 * SR):m[-1] + 3000]; z = render(z, tempo); z *= 10 ** (np.clip(tgt - rms(z), -8, 14) / 20); t += gap; marks[phr[1:]] = [round(t, 3), round(t + len(z) / SR, 3)]; out.append((t, z)); print(f'{t:6.2f} +{len(z)/SR:4.2f}s  {phr}')
        for tx, (a, b) in zip(SIDET[phr], SIDEW[phr]): words.append([tx, round(t + max(0, a - s0) / tempo, 3), round(t + (b - s0) / tempo, 3), phr[1:]])
        t += len(z) / SR; continue
    ks = [key(w) for w in phr.split()]; assert [key(w['text']) for w in W[k:k + len(ks)]] == ks, (phr, [w['text'] for w in W[k:k + len(ks)]])
    ws = W[k:k + len(ks)]; a, b = ws[0]['start'], ws[-1]['end']; pa = W[k - 1]['end'] if k else 0.; nb = W[k + len(ks)]['start'] if k + len(ks) < len(W) else len(x) / SR
    s = quiet(max(pa - .05, a - .12), a + .02) if a - pa < .12 else max(pa, a - .04); e = quiet(b - .03, min(nb + .05, b + .12)) if nb - b < .12 else min(nb, b + .09)
    y = x[int(s * SR):int(e * SR)].copy(); fd = int(.006 * SR); y[:fd] *= np.linspace(0, 1, fd); y[-fd:] *= np.linspace(1, 0, fd)
    is_side = phr in SIDEP; z = render(y, tempo, 1.13 if is_side else 1.); g_ = np.clip(tgt - rms(z), -5, 13); z *= 10 ** (g_ / 20)
    seen[phr] = seen.get(phr, 0) + 1; mk_ = MARK.get(phr if seen[phr] == 1 else f'{phr}@{seen[phr]}')
    if mk_: marks[mk_] = [round(t + .03, 3), round(gap - .03, 3)]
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
