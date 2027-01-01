"""My Pet Tiger: bouncy comedy score + cartoon SFX + voices -> mix.wav"""
import math, os, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
import film_t as F
from words_t import *
SR = 48000; NS = int((TOTAL + .2) * SR); R = np.random.default_rng(13)
S = {s['name']: s['t0'] for s in F.SH}; E = {s['name']: s['t1'] for s in F.SH}
mus = np.zeros((NS, 2), np.float32); sfx = np.zeros((NS, 2), np.float32); amb = np.zeros((NS, 2), np.float32)
def place(buf, x, t, gn=1., pan=0.):
    i = int(t * SR)
    if i >= NS or gn == 0 or len(x) == 0: return
    if i < 0: x = x[-i:]; i = 0
    x = x[:NS - i]
    if x.ndim == 1: l, r = math.cos((pan + 1) * math.pi / 4) * 1.414, math.sin((pan + 1) * math.pi / 4) * 1.414; buf[i:i + len(x), 0] += x * gn * l; buf[i:i + len(x), 1] += x * gn * r
    else: buf[i:i + len(x)] += x * gn
def bf(x, k, f, o=2): return sosfilt(butter(o, f, k, fs=SR, output='sos'), x, axis=0).astype(np.float32)
def m2f(m): return 440. * 2 ** ((m - 69) / 12)
def tt(d): return np.arange(max(1, int(d * SR)), dtype=np.float32) / SR
def noise(d): return R.normal(0, 1, max(1, int(d * SR))).astype(np.float32)
def env(n, a, r): e = np.ones(n, np.float32); ia = max(1, min(n, int(a * SR))); ir = max(1, min(n, int(r * SR))); e[:ia] = np.linspace(0, 1, ia); e[-ir:] *= np.linspace(1, 0, ir); return e
# ---------------------------------------------------------------- instruments
def pluck(f, d=.5, bright=1.):
    t = tt(d); x = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * (6 + k * 3.)) for k, a in ((1, 1.), (2, .5 * bright), (3, .3 * bright), (4, .15 * bright)))
    return (x * env(len(t), .002, .04)).astype(np.float32)
def marimba(f, d=.6):
    t = tt(d); x = np.sin(2 * np.pi * f * t) * np.exp(-t * 7) + .35 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 22) + .15 * np.sin(2 * np.pi * f * 10 * t) * np.exp(-t * 40)
    return (x * env(len(t), .001, .05)).astype(np.float32)
def bass(f, d=.35): t = tt(d); x = np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t); return (x * np.exp(-t * 5) * env(len(t), .004, .05)).astype(np.float32)
def kick(): t = tt(.25); return (np.sin(2 * np.pi * np.cumsum(55 + 90 * np.exp(-t * 30)) / SR) * np.exp(-t * 14)).astype(np.float32)
def hat(): t = tt(.06); return (bf(noise(.06), 'high', 7000) * np.exp(-t * 70)).astype(np.float32)
def snare(): t = tt(.18); return (bf(noise(.18), 'band', [900, 6000]) * np.exp(-t * 22) * .8 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * .5).astype(np.float32)
def song(mel, chords, t0, t1, beat, gn=.12, inst=marimba, oct=0, drums=True, bassg=.16):
    t_ = t0; bar = 0
    while t_ < t1 - .05:
        pos = 0.
        for m, dur in mel:
            tn = t_ + pos * beat
            if tn >= t1 - .05: break
            if m: place(mus, inst(m2f(m + oct)), tn, gn, .2)
            pos += dur
        for k in range(int(pos)):
            tk = t_ + k * beat
            if tk >= t1 - .05: break
            root = chords[(bar * int(pos) + k) // 4 % len(chords)]
            if k % 2 == 0: place(mus, bass(m2f(root)), tk, bassg, -.1)
            if drums:
                if k % 4 == 0: place(mus, kick(), tk, .22)
                if k % 4 == 2: place(mus, snare(), tk, .1)
                place(mus, hat(), tk + beat / 2, .05, .3)
        t_ += pos * beat; bar += 1
# ---------------------------------------------------------------- cartoon sfx
def sweep(d, f0, f1, shape):
    n = noise(d); o = np.zeros_like(n); fs = np.geomspace(f0, f1, 8); x = np.linspace(0, 7, len(n))
    for i, f in enumerate(fs): o += bf(n, 'band', [max(40, f * .7), min(SR / 2 - 200, f * 1.4)]) * np.clip(1 - np.abs(x - i), 0, 1)
    return o * shape(np.linspace(0, 1, len(n))).astype(np.float32)
def whoosh(d=.4): return sweep(d, 300, 6000, lambda u: np.sin(np.pi * u) ** 1.5) * 1.3
def pop(f=900): t = tt(.09); return (np.sin(2 * np.pi * np.cumsum(f * (1 + 2.5 * np.exp(-t * 60))) / SR) * np.exp(-t * 45)).astype(np.float32)
def boing(d=.5): t = tt(d); f = 180 + 120 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 4) + 200 * t; return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 4)).astype(np.float32)
def impact(d=1.2, f0=95, f1=32):
    t = tt(d); fq = f1 + (f0 - f1) * np.exp(-t * 12); x = np.sin(2 * np.pi * np.cumsum(fq) / SR) * np.exp(-t * 2.6); n = bf(noise(d), 'low', 1400) * np.exp(-t * 16) * .7; return (x + n).astype(np.float32)
def scratch(d=.45): t = tt(d); f = 1800 * np.exp(-t * 7) + 120; x = np.sin(2 * np.pi * np.cumsum(f) / SR) * .5 + bf(noise(d), 'band', [800, 4000]) * .6; return (x * env(len(t), .005, .1)).astype(np.float32)
def tromb(f, d): t = tt(d); vib = 1 + .012 * np.sin(2 * np.pi * 5.5 * t) * np.clip(t / d * 2 - .3, 0, 1); x = sum(a * np.sin(2 * np.pi * f * k * np.cumsum(vib) / SR) for k, a in ((1, 1.), (2, .6), (3, .4), (4, .25), (5, .15))); return (bf(x.astype(np.float32), 'low', 1800) * env(len(t), .04, .12)).astype(np.float32)
def sad_tromb(t0, g=.2):
    for k, (m, d) in enumerate(((58, .35), (57, .35), (56, .35), (55, 1.1))): place(sfx, tromb(m2f(m), d), t0 + k * .37, g)
def slide(d, f0, f1): t = tt(d); f = np.geomspace(f0, f1, len(t)); return (np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), .02, .1) * (1 + .1 * np.sin(2 * np.pi * 6 * t))).astype(np.float32)
def clap(): t = tt(.12); return (bf(noise(.12), 'band', [900, 5000]) * (np.exp(-t * 40) + .6 * np.exp(-np.maximum(t - .012, 0) * 40) * (t > .012))).astype(np.float32)
def gasp(d=.45):
    o = np.zeros(int(d * SR), np.float32)
    for k in range(9):
        dd = d * R.uniform(.6, .95); t = tt(dd); x = bf(noise(dd), 'band', [R.uniform(700, 1100), R.uniform(2500, 4200)]) * (t / dd) ** 2 * (t < dd * .97)
        i = int(R.uniform(0, d - dd) * SR); o[i:i + len(x)] += x[:len(o) - i]
    return o * .5
def laugh(d=1.6, n=7):
    o = np.zeros(int(d * SR), np.float32)
    for k in range(n):
        f0 = R.uniform(260, 520); st = R.uniform(0, .3); rate = R.uniform(5.5, 7.)
        t = tt(d - st); f = f0 * (1 - .15 * t / d); x = np.sin(2 * np.pi * np.cumsum(f) / SR) + .5 * np.sin(4 * np.pi * np.cumsum(f) / SR)
        x = bf(x.astype(np.float32), 'band', [300, 2500]) * np.clip(np.sin(2 * np.pi * rate * t), 0, 1) ** 2 * env(len(t), .05, .4)
        i = int(st * SR); o[i:i + len(x)] += x[:len(o) - i] * .35
    return o
def scream(d=1.6, n=8):
    o = np.zeros(int(d * SR), np.float32)
    for k in range(n):
        st = R.uniform(0, .4); dd = d - st; t = tt(dd); f = R.uniform(700, 1200) * (1 + .1 * np.sin(2 * np.pi * R.uniform(5, 8) * t)) * (1 - .25 * t / dd)
        x = bf((np.sin(2 * np.pi * np.cumsum(f) / SR) + .4 * np.sin(4 * np.pi * np.cumsum(f) / SR)).astype(np.float32), 'band', [500, 4000]) * env(len(t), .03, .5)
        i = int(st * SR); o[i:i + len(x)] += x[:len(o) - i] * .2
    return o
def cheer(d=2.):
    t = tt(d); x = bf(noise(d), 'band', [500, 3500]) * env(len(t), .3, .8) * .7
    for k in range(10): place(sfx, clap(), 0, 0)
    return x.astype(np.float32)
def rustle(d=.6): t = tt(d); return (bf(noise(d), 'band', [1500, 7000]) * np.abs(np.sin(2 * np.pi * 13 * t)) * env(len(t), .01, .3)).astype(np.float32)
def snore(d=1.6): t = tt(d); x = bf(noise(d), 'band', [80, 500]) * (np.sin(np.pi * t / d) ** 2) * (1 + .5 * np.sin(2 * np.pi * 28 * t)); return x.astype(np.float32)
def hiss(d=.5): t = tt(d); return (bf(noise(d), 'high', 3000) * env(len(t), .02, .3)).astype(np.float32)
def meow(d=.55): t = tt(d); f = 520 + 380 * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .6 - 150 * (t / d); x = sum(a * np.sin(2 * np.pi * f * k * t) for k, a in ((1, 1.), (2, .5), (3, .3))); return (bf(x.astype(np.float32), 'band', [400, 3500]) * env(len(t), .05, .2)).astype(np.float32)
def bell(f, d=1.4): t = tt(d); x = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * (2. + k * 1.2)) for k, a in ((1, 1.), (2.76, .5), (5.4, .25))); return (x * env(len(t), .002, .05)).astype(np.float32)
def buzz(d): t = tt(d); x = np.sign(np.sin(2 * np.pi * 220 * t)) * .3 + np.sin(2 * np.pi * 440 * t) * .3; return (bf(x.astype(np.float32), 'band', [200, 3000]) * env(len(t), .1, .2)).astype(np.float32)
def step(d=.1, hard=1.): t = tt(d); return (bf(noise(d), 'band', [120, 1800]) * np.exp(-t * 45) * hard + np.sin(2 * np.pi * 80 * t) * np.exp(-t * 40) * .6 * hard).astype(np.float32)
def knock(d=.16): t = tt(d); return (bf(noise(d), 'band', [180, 1400]) * np.exp(-t * 45) * .9 + np.sin(2 * np.pi * 150 * t) * np.exp(-t * 40) * .8).astype(np.float32)
def chirp(t0, pan, g=.03):
    for k in range(int(R.integers(2, 4))):
        d = .08; tq = tt(d); f = 3300 + 1300 * np.sin(np.pi * tq / d) + R.uniform(-300, 300); place(amb, (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tq / d) ** 2).astype(np.float32), t0 + k * .11, g, pan)
def drone_amb(fs, d, a=.5, r=.6):
    t = tt(d); x = sum(np.sin(2 * np.pi * f * t) for f in fs) / len(fs); return (x * env(len(t), a, r)).astype(np.float32)

# ---------------------------------------------------------------- music
MAIN = [(72, .5), (76, .5), (79, .5), (76, .5), (77, .5), (76, .5), (74, 1), (72, .5), (74, .5), (76, .5), (72, .5), (74, 1), (0, 1),
        (79, .5), (77, .5), (76, .5), (74, .5), (72, .5), (74, .5), (76, 1), (77, .5), (76, .5), (74, .5), (72, .5), (67, 1), (0, 1)]
CH = [48, 43, 45, 41]
CHASE = [(69, .5), (72, .5), (76, .5), (75, .5), (74, .5), (72, .5), (69, .5), (68, .5), (69, .5), (72, .5), (76, .5), (79, .5), (77, .5), (76, .5), (74, .5), (71, .5)]
song(MAIN, CH, .2, S['s06'] - .05, .21, gn=.11)                        # class intro
place(sfx, scratch(), we('rock') + .02, .2); sad_tromb(wt('a', 4), .16)   # the rock
song(MAIN, CH, S['s09'], S['s11'] - .05, .21, gn=.09, drums=False)
place(mus, drone_amb([m2f(50), m2f(53)], S['s12'] - S['s10'], .3, .3), S['s10'], .06)
song(MAIN, CH, S['s13'], S['s14'] - .05, .2, gn=.1)
song([(m - 3 if m else 0, d) for m, d in MAIN], [45, 40, 41, 38], S['s14'], S['s20'] - .1, .25, gn=.08, drums=False, bassg=.12)   # worried at home
song(MAIN, CH, S['s20'], S['s28'] - .1, .2, gn=.11)                      # the plan + saturday
song([(m, d) for m, d in MAIN[:13]], CH, S['s28'], S['s33'] - .05, .3, gn=.05, drums=False, bassg=.06, inst=pluck)   # whisper
place(mus, drone_amb([m2f(45), m2f(46), m2f(52)], S['s35'] - S['s33'], .4, .2), S['s33'], .07)   # suspense
song(CHASE, [45, 45, 41, 40], S['s36'] - .05, S['s42'] - .05, .14, gn=.12, oct=0)   # chaos chase
place(mus, drone_amb([m2f(38), m2f(39)], S['s46'] - S['s44'], .3, .5), S['s44'], .09)
song(MAIN, CH, S['s46'], S['s51'] - .05, .19, gn=.12)                    # monday payoff
song([(m - 3 if m else 0, d) for m, d in MAIN[:13]], [45, 40], S['s51'], S['s52'] - .05, .27, gn=.07, drums=False)
song(MAIN[:13], CH, S['s52'], S['s53'], .21, gn=.08, drums=False)
for k, m in enumerate((72, 76, 79, 84)): place(mus, marimba(m2f(m), .9), S['s53'] + .05 + k * .09, .16)

# ---------------------------------------------------------------- sfx cues
place(sfx, whoosh(.35), .1, .15); place(sfx, pop(1100), .3, .25); place(sfx, bell(m2f(84), 1.), .35, .08)
for nm, t in (('s03', wt('show') - .1), ('s04', wt('noah')), ('s05', wt('lily')), ('s13', wt('miss') - .05), ('s17', wt('emma') - .05), ('s21', wt('mr') - .05), ('s22', wt('biscuit') - .05),
              ('s26', wt('saturday') - .05), ('s46', wt('monday') - .05)):
    place(sfx, pop(1000), t, .18, .2)
for o_ in ((F.FN, None),):
    pass
# bubbles pop in
for s in F.SH:
    o = F.FN[s['name']](s['t0'] + .02, .02, s['t1'] - s['t0'])
    for b in o.get('bubbles', ()): place(sfx, pop(1300), b[1], .16, .25)
place(sfx, buzz(E['s05'] - S['s05']), S['s05'], .05, .3); place(sfx, whoosh(.45), wt('flips'), .2); place(sfx, pop(700), wt('flips') + .45, .15)
place(sfx, laugh(1.7, 9), wt('everyone') - .05, .5)
place(sfx, pop(1500), wt('me') + .1, .1)     # sweat
place(sfx, impact(.9, 120, 50), wt('tiger', 1), .3); place(sfx, gasp(.5), we('home') + .1, .55); place(sfx, whoosh(.3), we('home') + .2, .12)
for k in range(5): place(sfx, clap(), wt('clapped') + k * .2, .3, -.2)
place(sfx, slide(.7, 900, 300), wt('tiger', 2) - .1, .07)
place(sfx, pop(600), wt('goldfish') + .05, .2); place(sfx, bell(m2f(96), .5), wt('goldfish') + .12, .04)
for k in range(6): place(sfx, step(.1, .7), S['s16'] + .15 + k * .32, .16, (-.2, .2)[k % 2])
place(sfx, boing(.5), E['s19'] - .35, .12)
for k, m in enumerate((84, 88, 91, 96)): place(sfx, bell(m2f(m), .9), wt('genius') + k * .07, .06, (-.3, .3)[k % 2])
place(sfx, meow(.6), wt('biscuit') + .3, .14, .2)
for k in range(8): place(sfx, rustle(.25), wt('painted') + k * .27, .06)
place(sfx, step(.14, 1.2), S['s24'] + 1.05, .3); place(sfx, pop(500), S['s24'] + 1.08, .1)
for k in range(3): place(sfx, knock(), S['s25'] + .15 + k * .25, .25)
for w_, n_ in (('danger', 0), ('tiger', 3), ('do', 1)): place(sfx, impact(.6, 130, 60), wt(w_, n_) - .02, .18)
for k in range(10): chirp(S['s26'] + R.uniform(0, 14), R.uniform(-.8, .8), .025)
place(amb, np.stack([bf(noise(E['s45'] - S['s26']), 'band', [200, 1400]) * .04] * 2, 1), S['s26'], 1.)
place(sfx, snore(1.8), S['s30'] + .1, .25); place(sfx, snore(1.8), S['s30'] + 1.9, .2)
place(sfx, pop(400), wt('cat', 1), .12)
place(sfx, sweep(.6, 2000, 5000, lambda u: np.abs(np.sin(np.pi * u * 6))) * .5, wt('opened'), .12)          # zip
place(sfx, impact(1.4, 70, 30), wt('again') - .02, .35); place(sfx, scratch(), wt('again') - .1, .12)
place(sfx, impact(1., 150, 50), wt('snapped') - .02, .4); place(sfx, hiss(.5), wt('snapped') + .05, .2)
for k, t in enumerate((wt('lizard', 2), wt('biscuit', 2), wt('basket', 1), wt('paint', 1))): place(sfx, whoosh(.35), t - .05, .2, (-.4, .4)[k % 2])
place(sfx, boing(.6), wt('flew') - .05, .15); place(sfx, impact(.8, 110, 45), wt('biscuit', 2) + .05, .25)
place(sfx, scream(1.8, 10), wt('screamed') - .1, .35)
place(sfx, rustle(.7), we('hedge'), .4); place(sfx, impact(1.2, 90, 35), we('hedge') + .02, .35); place(sfx, bell(m2f(91), .8), we('hedge') + .4, .05); place(sfx, bell(m2f(95), .8), we('hedge') + .55, .05)
place(sfx, scratch(.6), wt('mr', 1) - .1, .22)
for k in range(3): place(sfx, step(.12, .9), S['s42'] + .2 + k * .35, .15)
place(sfx, impact(1.6, 60, 26), BELL_T + 2.3, .3)
place(sfx, impact(1.6, 55, 24), wt('everyone', 2), .3); place(sfx, slide(1.2, 600, 120), wt('swallow') - .05, .12)
place(sfx, cheer(2.2), wt('nobody') + .3, .35); [place(sfx, clap(), wt('nobody') + .4 + R.uniform(0, 1.8), .12, R.uniform(-.6, .6)) for _ in range(18)]
for k, m in enumerate((79, 84, 88, 91, 96)): place(sfx, bell(m2f(m), 1.), wt('two') + k * .12, .07, (-.3, .3)[k % 2])
place(sfx, impact(.7, 140, 60), wt('million'), .2)
place(sfx, cheer(1.6), wt('now', 1) + .2, .25)
sad_tromb(wt('for', 1), .16)
place(sfx, meow(.5), S['s53'] + .2, .2)

# ---------------------------------------------------------------- subscribe outro (copy this block into every score)
import story as STY
O = S['outro']
song(MAIN, CH, O, TOTAL - .1, .19, gn=.1)                                  # bouncy jingle under the outro
place(sfx, whoosh(.3), O - .05, .15); place(sfx, pop(1100), O + .08, .25); place(sfx, pop(1300), O + .28, .22)
place(sfx, pop(900), O + .55, .2); place(sfx, whoosh(.4), O + .78, .12, .4)
ck = O + STY.OUTRO_CLICK
t_ = tt(.03); place(sfx, (bf(noise(.03), 'band', [2000, 7000]) * np.exp(-t_ * 160)).astype(np.float32), ck - .02, .35)          # mouse click
for k in range(14): place(sfx, pop(1500 + 160 * k), ck + .02 + k * .025, .05, R.uniform(-.6, .6))                         # confetti sparkle
place(sfx, cheer(1.4), ck + .05, .18)
for k, m in enumerate((88, 91, 88, 91)): place(sfx, bell(m2f(m), .7), ck + .18 + k * .13, .1, .4)                         # notification bell ding

# ---------------------------------------------------------------- voices
def load(p):
    sr, x = wavfile.read(p); x = x.astype(np.float32); x = x / 32768 if np.abs(x).max() > 2 else x
    return x if x.ndim == 1 else x.mean(1)
v = np.zeros(NS, np.float32); n = load(VOICE); fd = int(.02 * SR)
cuts = [0.] + [c for c, _ in GAPS] + [len(n) / SR]
for a, b_ in zip(cuts[:-1], cuts[1:]):
    x = n[int(a * SR):int(b_ * SR)].copy()
    if len(x) > 2 * fd: x[:fd] *= np.linspace(0, 1, fd); x[-fd:] *= np.linspace(1, 0, fd)
    i = int(g(a) * SR) if a > 0 else int(LEAD * SR); v[i:i + len(x)] += x[:NS - i]
for f_, t_, gn in (('teacher.wav', TEACH_T, .85), ('emma2.wav', EMMA_T, .9), ('bell.wav', BELL_T, .85)):
    x = load(f_); i = int(t_ * SR); v[i:i + len(x)] += x[:NS - i] * gn
for f_, t_, who in STY.OUTRO_VOICE:                                          # outro voice lines (engine/outro/*.wav)
    x = load(os.path.join(STY.OUTRO_DIR, f_)); i = int((O + t_) * SR); v[i:i + len(x)] += x[:NS - i] * .9
v = bf(v, 'high', 70, 2)
e = np.abs(v); up, dn = np.exp(-1 / (.01 * SR)), np.exp(-1 / (.25 * SR)); s_ = 0.; envv = np.zeros_like(e)
for i_, x_ in enumerate(e): c_ = up if x_ > s_ else dn; s_ = c_ * s_ + (1 - c_) * x_; envv[i_] = s_
envv = np.clip(envv / np.percentile(envv[envv > 1e-4], 60), 0, 1)
mdk = (1 - .7 * envv)[:, None]; sdk = (1 - .4 * envv)[:, None]
vp = v / (np.abs(v).max() + 1e-9) * .9
BED = mus * mdk * .6 + sfx * sdk * .7 + amb * sdk * .5
mix = BED + np.stack([vp, vp], 1)
tail = np.ones(NS, np.float32); fo = int(.5 * SR); tail[-fo:] = np.linspace(1, 0, fo); mix *= tail[:, None]
mix = np.tanh(mix * 1.05) / np.tanh(1.05); mix = mix / np.abs(mix).max() * .94
wavfile.write('mix.wav', SR, (mix * 32767).astype(np.int16))
act = envv > .4; print('voice over bed %.1f dB' % (20 * np.log10(np.sqrt((vp[act] ** 2).mean()) / np.sqrt((BED[act] ** 2).mean() + 1e-9))), 'dur', round(NS / SR, 2))
