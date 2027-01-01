"""raw narration + word times -> voice.wav (final speed, even loudness, story pauses) + voice.json (words on the film clock, marks)
python3 prep_ml.py raw.mp3 words.json [side.mp3]     words.json = [{text,start,end}] in raw seconds"""
import sys, re, json, subprocess, numpy as np
from scipy.io import wavfile
SR = 48000; raw, wj = sys.argv[1:3]; side = sys.argv[3] if len(sys.argv) > 3 else None
def dec(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
x = dec(raw); W = json.load(open(wj)); W = W.get('words', W); W = [w for w in W if w.get('type', 'word') == 'word' and w['text'].strip() and not w['text'].startswith('[')]
key = lambda w: re.sub(r"[^a-z']", '', w.lower())
# phrase, tempo, target loudness (dBFS), pause BEFORE it (film seconds)
P = [("In this town, there are five CRAZY rules.", 1.25, -15.5, .05), ("Break one...", 1.15, -16, .06), ("and by morning, you're gone.", 1.12, -17, .10),
     ("Rule one!", 1.12, -15, .30), ("Never be last in line.", 1.15, -15.5, .10), ("So everybody runs.", 1.2, -16, .16), ("Everywhere!", 1.15, -15, .10), ("Grandma put a rocket on her scooter.", 1.22, -15.5, .18), ("The mailman drags a dummy behind him.", 1.2, -16, .12),
     ("Me? I'm Jake.", 1.08, -16.5, .26), ("I'm so slow, I'm always last.", 1.15, -16.5, .12), ("But nothing ever happens to me.", 1.14, -16.5, .14),
     ("Rule two.", 1.12, -15.5, .34), ("If you hear humming behind you...", 1.12, -18, .14), ("don't turn around.", 1.08, -18, .22), ("I hum all the time!", 1.15, -15.5, .32), ("Nobody ever turns around to say hi.", 1.12, -17, .18),
     ("Rule three.", 1.12, -15.5, .38), ("At nine o'clock, lock the door.", 1.15, -16, .12), ("Mine has eleven locks!", 1.15, -15.5, .22), ("All on the outside.", 1.1, -16, .14), ("My sister says it's for safety.", 1.15, -16.5, .26),
     ("Rule four.", 1.12, -15.5, .38), ("On a full moon, the whole town hides in a bunker.", 1.18, -16, .12), ("They always forget to invite me.", 1.12, -17, .2), ("So I go to sleep in my bed...", 1.15, -16.5, .16), ("and wake up on top of the clock tower!", 1.2, -15, .28), ("Every time!", 1.15, -15, .10),
     ("And rule five?", 1.1, -16.5, .36), ("It's boarded up.", 1.1, -16.5, .2), ("And nobody will tell me what it says.", 1.17, -16.5, .14),
     ("Then last night, Rico the baker was last in line...", 1.16, -16.5, .32), ("right in front of me.", 1.1, -17, .2), ("This morning, his shop was empty.", 1.12, -17, .36),
     ("That's it!", 1.12, -15, .28), ("Something was taking people.", 1.15, -16, .1), ("And I was gonna catch it.", 1.15, -15.5, .1), ("So at midnight, I climbed out my window, and ripped off the boards.", 1.17, -16, .24),
     ("Rule five.", 1.05, -18, .6), ("Never...", 1.0, -18, .5), ("let Jake...", 1.0, -18, .32), ("find out.", 1.0, -18, .32), ("Then, right behind me...", 1.08, -18.5, .95), ("something started humming.", 1.06, -18.5, .22),
     ("Rule two.", 1.04, -19, 1.55), ("Don't turn around.", 1.04, -19, .16), ("I turned around.", 1.0, -19, .8)]
SIDEP = set()
MARK = {"Then, right behind me...": 'silence', "Rule two.@2": 'hum', "I turned around.": 'turn', "Rule five.": 'read'}
hop = SR // 200; n = len(x) // hop; E = 20 * np.log10(np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-7); nf = np.percentile(E, 3)
def quiet(a, b):                                                          # the quietest moment between two times
    i, j = int(max(0, a) * 200), max(int(a * 200) + 1, int(b * 200)); return (i + int(np.argmin(np.convolve(E[i:j], np.ones(3) / 3, 'same')))) / 200
out = []; words = []; marks = {}; t = 0.; k = 0; seen = {}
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
