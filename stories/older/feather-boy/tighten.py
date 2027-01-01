"""narr0.wav/words0.json -> narr.wav/words.json: fix words that share one start, shorten pauses early on, speed up the hook (pitch kept)"""
import json, subprocess, re, numpy as np
from scipy.io import wavfile
sr, x = wavfile.read('narr0.wav'); x = x.astype(np.float32); x = x / 32768 if np.abs(x).max() > 2 else x; x = x if x.ndim == 1 else x.mean(1)
J = json.load(open('words0.json')); W = [list(w) for w in J['words']]; raw = [w for w in json.load(open('dl/words.json'))['words'] if w.get('type') == 'word' and not w['text'].startswith('[')]
assert len(raw) == len(W)
# 1. runs of words with (nearly) the same start: spread them by their raw lengths up to the next real start
i = 0; fixed = 0
while i < len(W):
    j = i
    while j + 1 < len(W) and W[j + 1][1] - W[j][1] < .055: j += 1
    if j > i:
        nx = W[j + 1][1] if j + 1 < len(W) else W[j][2]; a = W[i][1]; b = min(nx, max(W[j][2], a + .12 * (j - i + 1))); L = [max(.06, len(re.sub(r'\W', '', W[k][0])) ** .8) for k in range(i, j + 1)]; t = a
        for k, l in zip(range(i, j + 1), L): W[k][1] = round(t, 3); t += (b - a) * l / sum(L); W[k][2] = round(t, 3)
        fixed += 1
    i = j + 1
for k in range(len(W) - 1): W[k][2] = min(W[k][2], W[k + 1][1])
# 2. pauses: keep at most P1 before E1, P2 later
E1, P1, P2 = 26.0, .2, .3; h = sr // 200; n = len(x) // h; e = 20 * np.log10(np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-7); q = e < -44; cuts = []; i = 0
while i < n:
    if q[i]:
        j = i
        while j < n and q[j]: j += 1
        d = (j - i) / 200; p = P1 if i / 200 < E1 else P2
        if d > p + .04 and i > 0 and j < n: m = (i + j) / 400; cuts.append((m - (d - p) / 2, m + (d - p) / 2))
        i = j
    else: i += 1
keep = []; a = 0.
for c0, c1 in cuts: keep.append((a, c0)); a = c1
keep.append((a, len(x) / sr))
def mp(t):
    o = 0.
    for a, b in keep:
        if t < a: return o
        if t <= b: return o + t - a
        o += b - a
    return o
fd = int(.004 * sr); seg = []
for a, b in keep:
    y = x[int(a * sr):int(b * sr)].copy(); y[:fd] *= np.linspace(0, 1, fd); y[-fd:] *= np.linspace(1, 0, fd); seg.append(y)
y = np.concatenate(seg); W = [[w, mp(s), mp(t)] for w, s, t in W]; print('words respaced', fixed, 'pauses cut', len(cuts), 'saved', round(len(x) / sr - len(y) / sr, 2), 's')
# 3. hook a bit faster, the setup slightly faster
K = [re.sub(r"[^a-z']", '', w[0].lower()) for w in W]; ib = K.index('below'); it = [k for k in range(len(K)) if K[k:k + 3] == ['the', 'gate', 'slammed']][0]
SG = [((W[ib - 1][2] + W[ib][1]) / 2, 1.2), ((W[it - 1][2] + W[it][1]) / 2, 1.07), (len(y) / sr, 1.)]
out = []; a = 0.; nw = 0.; mm = []
for b, k in SG:
    z = y[int(a * sr):int(b * sr)]; r = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-af', f'atempo={k}', '-f', 'f32le', '-'], input=z.tobytes(), capture_output=True).stdout if k != 1 else z.tobytes(); r = np.frombuffer(r, np.float32)
    out.append(r); mm.append((a, b, nw, (b - a) / (len(r) / sr))); nw += len(r) / sr; a = b
def m2(t):
    for a, b, o, k in mm:
        if t <= b: return round(o + (t - a) / k, 3)
    return round(nw, 3)
v = np.concatenate(out); wavfile.write('narr.wav', sr, (np.clip(v, -1, 1) * 32767).astype(np.int16)); J['words'] = [[w, m2(s), m2(t)] for w, s, t in W]; json.dump(J, open('words.json', 'w')); print('narr', round(len(v) / sr, 2), 'hook ends', J['words'][ib - 1], 'out', J['words'][it - 1])
