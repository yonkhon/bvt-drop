"""raw narration + word times -> voice.wav (final speed, even loudness, story pauses) + voice.json (words on the film clock, marks)
python3 prep_ms.py raw.mp3 words.json [side.mp3]     words.json = [{text,start,end}] in raw seconds"""
import sys, re, json, subprocess, numpy as np
from scipy.io import wavfile
SR = 48000; raw, wj = sys.argv[1:3]; side = sys.argv[3] if len(sys.argv) > 3 else None
def dec(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
x = dec(raw); W = json.load(open(wj)); W = W.get('words', W); W = [w for w in W if w.get('type', 'word') == 'word' and w['text'].strip() and not w['text'].startswith('[')]
key = lambda w: re.sub(r"[^a-z']", '', w.lower())
# phrase, tempo, target loudness (dBFS), pause BEFORE it (film seconds)
P = [("In this town, when the bell rings...", 1.260, -15.5, .05), ("NOBODY moves.", 1.176, -15, .16), ("Because the thing under the street...", 1.260, -16, .16), ("can HEAR you walk.", 1.176, -16, .12),
     ("And here, the stronger you are,", 1.302, -15.5, .2), ("the LOUDER you walk!", 1.260, -15, .06), ("Rico cracks the road.", 1.260, -15.5, .22), ("Grandma breaks windows!", 1.260, -15.5, .22),
     ("Me?", 1.103, -16.5, .34), ("Nothing.", 1.134, -17, 1.0), ("Not one sound.", 1.155, -17, .2), ("They call me Mouse.", 1.176, -16.5, .3),
     ("I scare everybody.", 1.208, -15.5, .32), ("By accident.", 1.208, -16, .42), ("Every day!", 1.208, -15.5, .3),
     ("Then last night, the bell rang.", 1.208, -16.5, .4), ("Everybody froze.", 1.176, -17, .6), ("And my sister's phone...", 1.155, -17, .5), ("started ringing.", 1.134, -17, .3),
     ("The whole street opened up!", 1.239, -15, .75), ("Rico ran to save her.", 1.260, -15.5, .5), ("Boom!", 1.155, -15, .14), ("Boom!", 1.155, -15, .14), ("BOOM!", 1.134, -14.5, .14), ("Bad idea.", 1.103, -17, .6),
     ("So I walked.", 1.092, -18, .7), ("Past its claws.", 1.103, -18, .45), ("Past its teeth.", 1.103, -18, .45), ("Right up to its giant ear.", 1.134, -18, .4), ("It didn't hear a thing.", 1.134, -17.5, .5),
     ("So I grabbed the bell...", 1.208, -16, .38), ("and tied it to its TAIL!", 1.208, -15, .16), ("Now every time it moves,", 1.239, -15.5, .4), ("DING!", 1.103, -15, .14), ("It scares ITSELF!", 1.176, -15, .3),
     ("And Rico?", 1.176, -16, .5), ("He's taking walking lessons.", 1.208, -16, .2), ("From ME.", 1.134, -15.5, .12), ("And that's why...", 1.103, -17, .5)]
SIDEP = set()
MARK = {"Nothing.": 'stomp', "Everybody froze.": 'bell', "And my sister's phone...": 'still', "The whole street opened up!": 'ring', "Bad idea.": 'flick', "So I walked.": 'hush', "It scares ITSELF!": 'ding'}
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
