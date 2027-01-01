"""The Six Part 2: score + SFX + voices -> mix.wav (helpers from score_6)"""
import math, os, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
import film_2 as F
from words_2 import *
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

# ---------------------------------------------------------------- epic instruments
at = F.at
MAIN = [(72, .5), (76, .5), (79, .5), (76, .5), (77, .5), (76, .5), (74, 1), (72, .5), (74, .5), (76, .5), (72, .5), (74, 1), (0, 1),
        (79, .5), (77, .5), (76, .5), (74, .5), (72, .5), (74, .5), (76, 1), (77, .5), (76, .5), (74, .5), (72, .5), (67, 1), (0, 1)]
CH = [48, 43, 45, 41]
def saw(f, d, cut=2400, a=.05, r=.3, det=.004):
    t = tt(d); x = sum(2 * ((f * (1 + dd) * t) % 1) - 1 for dd in (-det, 0, det)) / 3
    return (bf(x.astype(np.float32), 'low', cut) * env(len(t), a, r)).astype(np.float32)
def pad(fs, d, cut=1500, a=.6, r=.8): return sum(saw(f, d, cut, a, r, .006) for f in fs) / len(fs)
def brass(f, d, cut=1800): return saw(f, d, cut, .04, .15, .003) * 1.1
def taiko(): t = tt(.6); return (np.sin(2 * np.pi * np.cumsum(70 + 60 * np.exp(-t * 25)) / SR) * np.exp(-t * 7) + bf(noise(.6), 'low', 300) * np.exp(-t * 18) * .4).astype(np.float32)
def roll(d, g0=.2, g1=1.):
    o = np.zeros(int(d * SR), np.float32); n = int(d / .055)
    for k in range(n):
        u = k / max(n - 1, 1); x = snare() * (g0 + (g1 - g0) * u); i = int(k * .055 * SR); o[i:i + len(x)] += x[:len(o) - i]
    return o
def riser(d): return sweep(d, 200, 7000, lambda u: u ** 2) * .9
def shimmer(d=1.6):
    o = np.zeros(int(d * SR), np.float32)
    for k in range(14):
        f = m2f(84 + [0, 4, 7, 11, 12, 16, 19][k % 7]); x = bell(f, d - k * .05) * .4; i = int(k * .05 * SR); o[i:i + len(x)] += x[:len(o) - i]
    return o
def roar(d=1.4, f0=90, bright=1.):
    t = tt(d); fm = f0 * (1 + .3 * np.sin(2 * np.pi * 7 * t)) * (1 + .4 * np.exp(-t * 3))
    x = np.sign(np.sin(2 * np.pi * np.cumsum(fm) / SR)) * .5 + bf(noise(d), 'band', [150, 1800 * bright]) * 1.2
    return (bf(x.astype(np.float32), 'low', 2500 * bright) * env(len(t), .08, .5) * (1 + .5 * np.sin(2 * np.pi * 13 * t))).astype(np.float32)
def rumble(d): t = tt(d); return (bf(noise(d), 'low', 90) * 3. + np.sin(2 * np.pi * 38 * t) * .5).astype(np.float32) * env(len(t), .4, .8)
def crackfx(): t = tt(.5); return (bf(noise(.5), 'high', 1500) * np.exp(-t * 18) * 1.4 + bf(noise(.5), 'band', [300, 2000]) * np.exp(-t * 9)).astype(np.float32)
def hum(d, f=110): t = tt(d); return ((np.sin(2 * np.pi * f * t) + .5 * np.sin(4 * np.pi * f * t)) * env(len(t), .3, .3)).astype(np.float32)
def flap(): return sweep(.35, 200, 1500, lambda u: np.sin(np.pi * u) ** 2) * 1.2
def sneeze(): t = tt(.35); f = 900 * np.exp(-t * 4) + 300; x = np.sin(2 * np.pi * np.cumsum(f) / SR) * .4 * (t < .12) + bf(noise(.35), 'band', [1500, 6000]) * np.exp(-np.maximum(t - .12, 0) * 14) * (t >= .1); return x.astype(np.float32)
def click(): t = tt(.03); return (bf(noise(.03), 'band', [2000, 7000]) * np.exp(-t * 160)).astype(np.float32)
def murmur(d): t = tt(d); return (bf(noise(d), 'band', [250, 1200]) * (1 + .3 * np.sin(2 * np.pi * 3 * t)) * env(len(t), .4, .6) * .6).astype(np.float32)
def chords(seq, t0, t1, beat, gn=.07, cut=1500, oct=0):
    t_ = t0; k = 0
    while t_ < t1 - .05:
        fs = [m2f(m + oct) for m in seq[k % len(seq)]]; d = min(beat * 4, t1 - t_); place(mus, pad(fs, d + .3, cut, .3, .5), t_, gn, (-.2, .2)[k % 2]); t_ += beat * 4; k += 1
def drums(t0, t1, beat, gn=.25, half=False):
    t_ = t0; k = 0
    while t_ < t1 - .05:
        if k % 4 == 0 or (k % 4 == 3 and not half): place(sfx, taiko(), t_, gn)
        if k % 2 == 1: place(mus, snare(), t_, gn * .3)
        place(mus, hat(), t_ + beat / 2, gn * .12, .3); t_ += beat; k += 1
HERO = [(67, 1), (72, 1), (74, .5), (76, 1.5), (74, .5), (72, .5), (74, 1), (67, 1), (0, 1), (69, 1), (72, 1), (76, .5), (79, 1.5), (77, .5), (76, .5), (74, 2)]
def melody(mel, t0, t1, beat, gn=.08, inst=None, oct=0):
    t_ = t0
    while t_ < t1 - .1:
        for m, du in mel:
            if t_ >= t1 - .1: break
            if m: place(mus, (inst or brass)(m2f(m + oct), du * beat * .95), t_, gn, .1)
            t_ += du * beat
def heartbeat():
    a = kick(); o = np.zeros(int(.5 * SR), np.float32); o[:len(a)] += a; o[int(.22 * SR):int(.22 * SR) + len(a)] += a * .7; return bf(o, 'low', 200) * 2
def bub(t): place(sfx, pop(1300), t, .14, .2)

def choir(fs, d, gn=1.):
    """soft 'aah' pad: detuned saws through a vowel band"""
    x = pad(fs, d, 2600, .5, .8); return (bf(x, 'band', [350, 1900]) * 1.6 * gn).astype(np.float32)
def glass(d=1.4):
    o = np.zeros(int(d * SR), np.float32)
    for k in range(18):
        f = R.uniform(2500, 7000); x = bell(f, R.uniform(.3, 1.0)) * .25; i = int(R.uniform(0, .5) * SR); o[i:i + len(x)] += x[:len(o) - i]
    return o + crackfx()[:len(o)] * 0 if False else o
def crowd_swell(d): t = tt(d); return (bf(noise(d), 'band', [400, 3000]) * (t / d) ** 1.5 * env(len(t), .05, .3) * .9).astype(np.float32)
def put_choir(seq, t0, t1, gn=.07):
    t_ = t0; k = 0
# ---------------------------------------------------------------- Part 2 instruments
def airy(fs, d, gn=1.):
    """airy shimmering pad (the lands between)"""
    t = tt(d); x = sum(np.sin(2 * np.pi * f * t + .3 * np.sin(2 * np.pi * .3 * t + i)) for i, f in enumerate(fs)) / len(fs)
    sh = bf(noise(d), 'band', [3000, 9000]) * .08 * (1 + np.sin(2 * np.pi * .7 * t))
    return ((x * .8 + sh) * env(len(t), 1.0, 1.2) * gn).astype(np.float32)
def piano(f, d=1.6):
    t = tt(d); x = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * (2.2 + k * 1.5)) for k, a in ((1, 1.), (2, .45), (3, .2), (4, .08)))
    return (x * env(len(t), .004, .2)).astype(np.float32)
def wind(d): t = tt(d); return (bf(noise(d), 'band', [200, 900]) * (.6 + .4 * np.sin(2 * np.pi * .13 * t) ** 2) * env(len(t), 1., 1.)).astype(np.float32)
def splash(d=1.4): t = tt(d); return (bf(noise(d), 'band', [600, 7000]) * np.exp(-t * 2.2) * env(len(t), .01, .3)).astype(np.float32)
def chime_fade(d=2.4):
    o = np.zeros(int(d * SR), np.float32)
    for k, m in enumerate((88, 84, 79, 76, 72)):
        x = bell(m2f(m), 1.4) * (.5 - k * .07); i = int(k * .3 * SR); o[i:i + len(x)] += x[:len(o) - i]
    return o
def rumble2(d): return (rumble(d) * 1.2 + bf(noise(d), 'band', [60, 300]) * np.abs(np.sin(np.arange(int(d * SR)) / SR * 2 * np.pi * 3.3)) * .8).astype(np.float32)
# ---------------------------------------------------------------- cue sheet
A = at
EP = [(45, 52, 57, 64), (41, 48, 57, 65), (43, 50, 55, 62), (40, 47, 55, 64)]
SAD = [(45, 52, 57, 60), (41, 48, 53, 57), (43, 50, 55, 59), (40, 47, 52, 55)]
# 0. cold open: regal choir + drums, impact on frame 1 and on 'mistake'
put_choir(EP, 0., S['r1'], .09); drums(0., S['s03'] - .1, .4, .3)
place(sfx, impact(1.5, 95, 30), 0., .42); place(sfx, shimmer(1.2), .15, .12); place(sfx, pop(800), .06, .2)
place(sfx, whoosh(.3), S['s02'] - .1, .15); place(sfx, crowd_swell(1.5), S['s02'], .12)
place(sfx, riser(.8), A('mistake') - .8, .14); place(sfx, impact(1.6, 70, 24), A('mistake'), .5); place(sfx, crackfx(), A('mistake') + .02, .18)
# 1. recap: fast, taiko on each cut
for nm in ('r1', 'r2', 'r3', 'r4'): place(sfx, taiko(), S[nm] + .02, .3); place(sfx, whoosh(.3), S[nm] - .12, .12)
place(mus, pad([m2f(45), m2f(52)], S['c1'] - S['r1'], 900, .2, .5), S['r1'], .1)
place(sfx, impact(1.0, 110, 40), A('stood') + .02, .3); place(sfx, slide(.5, 1200, 300), A('shrank'), .1); place(sfx, shimmer(1.4), A('a seventh'), .14)
# 2. the crowning
place(sfx, step(.12, 1.), F.T_SIT + .2, .3); place(sfx, riser(2.0), A('light wrapped') - .3, .14); place(sfx, shimmer(2.), A('light wrapped'), .12)
for t0 in (F.T_ROBE, F.T_HOOD): place(sfx, pop(900), t0, .25); place(sfx, whoosh(.3), t0 - .1, .14)
place(mus, choir([m2f(57), m2f(64), m2f(69), m2f(73)], 3.0), F.T_MASK, .16); place(sfx, impact(1.8, 90, 28), F.T_MASK, .45); place(sfx, glass(1.6), F.T_MASK + .02, .14)
place(sfx, pop(600), F.T_MASK, .3)
# 3. the happy montage: bouncy and bright
song(MAIN, CH, S['m1'], S['l1'], .2, gn=.1, inst=marimba)
place(sfx, shimmer(1.2), A('raised') + .4, .14); place(sfx, splash(1.6), A('burst'), .3); place(sfx, impact(.6, 150, 60), A('burst'), .2)
for i in range(3): place(sfx, pop(700 + i * 150), F.at('rebuilt') - .1 + i * .25, .25); place(sfx, knock(.2), F.at('rebuilt') + i * .25, .2)
for i in range(10): place(sfx, pop(1000 + i * 80), A('filled') - .05 + (i % 5) * .1 + (i // 5) * .05, .12, R.uniform(-.5, .5))
place(sfx, cheer(2.2), A('cheered') - .2, .3); place(sfx, crowd_swell(1.2), A('the whole city cheered') - .8, .12)
# 4. the rule: soft and warm, then the lands between
place(mus, pad([m2f(48), m2f(55), m2f(60)], S['l4'] - S['l1'], 1100, .5, .6), S['l1'], .08)
place(sfx, shimmer(1.2), A('our light') + .1, .14); place(sfx, pop(1200), A('our light') + .1, .15)
place(sfx, slide(.8, 900, 400), A('goes out'), .06); place(sfx, shimmer(2.0), A('they fade'), .12)
place(mus, airy([m2f(64), m2f(71), m2f(76)], S['l5'] - S['l4'] + .6), S['l4'] - .1, .16)
place(mus, pad([m2f(38), m2f(45)], S['k1'] - S['l5'], 600, .3, .4), S['l5'], .14); place(sfx, riser(1.4), A('bigger') - 1.4, .14); place(sfx, impact(1.5, 80, 26), A('bigger'), .45)
# 5. the clues: tense drone, a tick pulse, a pop per card
place(mus, pad([m2f(40), m2f(47), m2f(52)], S['n0'] - S['k1'], 800, .5, .5), S['k1'], .1)
for k in range(int((S['n0'] - S['k1']) / .5)): place(sfx, knock(.08), S['k1'] + k * .5, .05, .3)
for c in F.CL: place(sfx, pop(1250), c[1] + .02, .14); place(sfx, whoosh(.25), c[1] - .1, .1)
place(sfx, impact(1.2, 100, 30), F.T_ROOT + .6, .4); place(sfx, crackfx(), F.T_ROOT, .2); place(sfx, hum(1.5, 70), F.T_ROOT, .1)
place(sfx, scratch(.3), A('come off') - .2, .06); place(sfx, crackfx(), A('cracked'), .3); place(sfx, impact(1., 120, 40), A('cracked'), .3)
# 6. night: wind on the empty summit, footsteps, the lantern, a soft piano under Mum
place(amb, np.stack([wind(S['f1'] - S['n0'] + 1.)] * 2, 1), S['n0'], .14)
place(sfx, riser(1.0), A('strangest') - .4, .1); place(sfx, impact(1.2, 60, 22), A('night', 0), .3)
for k in range(10): place(sfx, step(.1, .6), A('lantern') - .4 + k * .38, .12, .2)
PIA = [69, 72, 76, 74, 72, 69, 67, 64, 65, 69, 72, 71]
for k, m in enumerate([m for _ in range(4) for m in PIA]):
    t_ = S['v0'] - .3 + k * .62
    if t_ > S['f1']: break
    place(mus, piano(m2f(m - 12), 1.6), t_, .09, -.15)
place(mus, pad([m2f(45), m2f(52), m2f(57)], S['f1'] - S['v0'], 900, 1., 1.), S['v0'], .05)
place(sfx, shimmer(1.0), A('mum held up') + .15, .08); place(sfx, pop(900), A('mum held up') + .15, .1); place(sfx, pop(700), A('a broken') - .1, .12)
# 7. flashback: airy pad, the mask breaking, dust, the lands between
place(mus, airy([m2f(57), m2f(64), m2f(69)], S['w1'] - S['f1'] + .5), S['f1'], .13)
place(sfx, glass(1.8), F.T_GBR, .3); place(sfx, impact(1.4, 90, 30), F.T_GBR, .35); place(sfx, cheer(1.6), A('free') - .3, .12)
place(sfx, shimmer(2.2), F.T_DUST, .14); place(mus, airy([m2f(64), m2f(71), m2f(76), m2f(83)], S['w1'] - S['f5'] + .4), S['f5'], .12)
# 8. the twist: impact, then the blue flashback whooshes
place(sfx, impact(1.8, 80, 24), F.T_UND + .05, .5); place(sfx, riser(1.2), F.T_UND - 1.2, .12)
place(mus, pad([m2f(38), m2f(45), m2f(50)], S['x1'] - S['w1'], 700, .3, .5), S['w1'], .12)
for nm in ('w2', 'w4', 'w5', 'w6', 'w7'): place(sfx, whoosh(.4), S[nm] - .15, .2); place(sfx, taiko(), S[nm], .2)
w3t = A('the throne is') + .45; place(sfx, impact(1.6, 60, 20), w3t, .45); place(sfx, roar(1.0, 55, .4), w3t, .1)
# 9. the choice: heartbeat + low drone, dark rumble for the evil vision, a fading chime for 'break it'
for k in range(int((S['x7'] - S['x1']) / .85)): place(sfx, heartbeat(), S['x1'] + k * .85, .2)
place(mus, drone_amb([m2f(33), m2f(40)], S['x9'] - S['x1']), S['x1'], .18)
place(sfx, pop(500), F.T_FUT, .2); place(sfx, pop(1300), F.T_FUT + .2, .2)
place(sfx, rumble2(S['x5'] - S['x2']), S['x2'], .4); place(sfx, impact(1.4, 70, 24), A('crumbles') - .1, .4)
for i in range(3): place(sfx, crackfx(), A('crumbles') + i * .25, .18)
place(sfx, chime_fade(2.6), S['x5'] + .1, .16); place(mus, airy([m2f(64), m2f(71)], S['x7'] - S['x5']), S['x5'], .1)
place(mus, pad([m2f(45), m2f(52)], S['x9'] - S['x7'], 800, .5, .5), S['x7'], .07)
# 10. near silence, a soft hum before the mask speaks; the mask's line is placed with the voices
place(sfx, hum(S['x11'] - S['x9'] + .3, 62), S['x9'] + .2, .1)
# 11. Emma, then the sting: a low hum + heartbeat under the question
place(mus, pad(SAD[0], S['y1'] - S['x11'], 900, .5, .5), S['x11'], .06)
place(sfx, hum(S['outro'] - S['y1'], 55), S['y1'], .12); place(mus, choir([m2f(45), m2f(52), m2f(57)], S['outro'] - S['y1']), S['y1'], .04)
for k in range(int((S['outro'] - S['y1']) / .9)): place(sfx, heartbeat(), S['y1'] + k * .9, .14)
place(sfx, rumble2(S['y4'] - S['y2']), S['y2'], .25); place(sfx, chime_fade(2.), S['y5'], .12)
place(sfx, impact(1.4, 70, 24), A('should i'), .35); place(sfx, whoosh(.35), A('should i') - .1, .15); place(sfx, pop(1000), A('should i') + .05, .2)
# pops / whooshes for overlays and cuts
for s_ in F.SH:
    o = F.FN[s_['name']](s_['t0'] + .02, .02, s_['t1'] - s_['t0'])
    for b_ in o.get('bubbles', ()): bub(b_[1])
    if 'label' in o: place(sfx, pop(1100), o['label'][1], .12)
    if 'title' in o: place(sfx, pop(800), o['title'][1], .2)
    place(sfx, whoosh(.22), s_['t0'] - .1, .05, R.uniform(-.4, .4))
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
# the mask's line: cut out of the narration, pitched down ~4 semitones (same length), cold echo
a_, b2 = int(SORRY[0] * SR), int(SORRY[1] * SR); mk = n[a_:b2].copy(); n[a_:b2] = 0.
import subprocess, tempfile
wavfile.write('mask_in.wav', SR, mk.astype(np.float32))
rt = 2 ** (-4 / 12)
subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', 'mask_in.wav', '-af', f'asetrate={int(SR * rt)},aresample={SR},atempo={1 / rt:.5f}', 'mask_out.wav'], check=True)
mk = load('mask_out.wav'); y = np.zeros(len(mk) + int(1.2 * SR), np.float32); y[:len(mk)] += mk
for dl, aa in ((.11, .45), (.23, .32), (.37, .22), (.55, .14), (.8, .08)): j = int(dl * SR); y[j:j + len(mk)] += bf(mk, 'low', 2200) * aa
y = bf(y, 'high', 120); y = y / (np.abs(y).max() + 1e-9) * np.abs(mk).max()
cuts = [0.] + [c for c, _ in GAPS] + [len(n) / SR]
for a, b_ in zip(cuts[:-1], cuts[1:]):
    x = n[int(a * SR):int(b_ * SR)].copy()
    if len(x) > 2 * fd: x[:fd] *= np.linspace(0, 1, fd); x[-fd:] *= np.linspace(1, 0, fd)
    i = int(g(a) * SR) if a > 0 else int(LEAD * SR); v[i:i + len(x)] += x[:NS - i]
i = int(g(SORRY[0]) * SR); v[i:i + len(y)] += y[:NS - i] * 1.1
for f_, t_, gn in [(k + '.wav', SIDE_T[k], .95) for k in SIDE_T]:
    x = load(f_); i = int(t_ * SR); v[i:i + len(x)] += x[:NS - i] * gn
for f_, t_, who in STY.OUTRO_VOICE:                                          # outro voice lines (engine/outro/*.wav)
    x = load(os.path.join(STY.OUTRO_DIR, f_)); i = int((O + t_) * SR); v[i:i + len(x)] += x[:NS - i] * .9
v = bf(v, 'high', 70, 2)
e = np.abs(v); up, dn = np.exp(-1 / (.01 * SR)), np.exp(-1 / (.25 * SR)); s_ = 0.; envv = np.zeros_like(e)
for i_, x_ in enumerate(e): c_ = up if x_ > s_ else dn; s_ = c_ * s_ + (1 - c_) * x_; envv[i_] = s_
envv = np.clip(envv / np.percentile(envv[envv > 1e-4], 60), 0, 1)
mdk = (1 - .7 * envv)[:, None]; sdk = (1 - .4 * envv)[:, None]
vp = v / (np.abs(v).max() + 1e-9) * .9
BED = (mus * mdk * .6 + sfx * sdk * .7 + amb * sdk * .5) * .58
mix = BED + np.stack([vp, vp], 1)
tail = np.ones(NS, np.float32); fo = int(.5 * SR); tail[-fo:] = np.linspace(1, 0, fo); mix *= tail[:, None]
mix = np.tanh(mix * 1.05) / np.tanh(1.05); mix = mix / np.abs(mix).max() * .94
wavfile.write('mix.wav', SR, (mix * 32767).astype(np.int16))
act = envv > .4; print('voice over bed %.1f dB' % (20 * np.log10(np.sqrt((vp[act] ** 2).mean()) / np.sqrt((BED[act] ** 2).mean() + 1e-9))), 'dur', round(NS / SR, 2))
