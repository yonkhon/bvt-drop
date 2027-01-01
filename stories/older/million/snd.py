"""Synth instruments and cartoon effects (from kits/the-six/score_6.py), as a module: snd.init(total) first."""
import math, os, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR = 48000; NS = 0; R = np.random.default_rng(13); mus = sfx = amb = None
def init(total):
    global NS, mus, sfx, amb
    NS = int((total + .2) * SR); mus = np.zeros((NS, 2), np.float32); sfx = np.zeros((NS, 2), np.float32); amb = np.zeros((NS, 2), np.float32)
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
    while t_ < t1 - .1:
        d = min(3.2, t1 - t_); place(mus, choir([m2f(m) for m in seq[k % len(seq)]], d + .4), t_, gn, (-.2, .2)[k % 2]); t_ += 3.2; k += 1
# ---------------------------------------------------------------- new for this film
def chaching():
    """cash register: two bright bells + a drawer clunk"""
    o = np.zeros(int(1.1 * SR), np.float32)
    for m, t0, a in ((93, 0., .8), (98, .09, 1.)): x = bell(m2f(m), .9) * a; i = int(t0 * SR); o[i:i + len(x)] += x[:len(o) - i]
    x = knock(.12); o[:len(x)] += x * .7; return o * .6
def coins(d=1., n=26):
    o = np.zeros(int((d + .4) * SR), np.float32)
    for k in range(n): x = bell(R.uniform(3200, 7200), .35) * R.uniform(.12, .3); i = int(R.uniform(0, d) * SR); o[i:i + len(x)] += x[:len(o) - i]
    return o
def horn(d=1.2, f=(311., 370., 466.), cut=2600):
    """train horn: a loud three-note chord"""
    t = tt(d); x = sum(np.sign(np.sin(2 * np.pi * q * t)) * .4 + np.sin(2 * np.pi * q * t) for q in f) / len(f); return (bf(x.astype(np.float32), 'band', [180, cut]) * env(len(t), .03, .25)).astype(np.float32)
def trainrun(d, a0=0., a1=1., cut=420):
    """rolling thunder with rail clacks; volume goes a0 -> a1"""
    t = tt(d); x = bf(noise(d), 'low', cut) * 2.2 + np.sin(2 * np.pi * 47 * t) * .5; o = x.astype(np.float32); p = .0
    while p < d - .1:
        for q in (0., .085): c = knock(.12) * 1.3 + bf(noise(.12), 'band', [1200, 5200]) * np.exp(-tt(.12) * 45) * .5; i = int((p + q) * SR); o[i:i + len(c)] += c[:len(o) - i].astype(np.float32)
        p += .29
    return (o * np.linspace(a0, a1, len(o))).astype(np.float32)
def splashfx(): t = tt(.7); return (bf(noise(.7), 'band', [500, 6000]) * np.exp(-t * 7) * 1.1 + bf(noise(.7), 'low', 500) * np.exp(-t * 10) * 1.2).astype(np.float32)
def rollup(d, f0=500, f1=2000, rate=26):
    """slot machine ticks climbing in pitch"""
    o = np.zeros(int((d + .1) * SR), np.float32); n = int(d * rate)
    for k in range(n): f = f0 * (f1 / f0) ** (k / max(1, n - 1)); x = pop(f) * .8; i = int(k / rate * SR); o[i:i + len(x)] += x[:len(o) - i]
    return o
def revswell(d=1.): x = bell(m2f(57), d) + .6 * bell(m2f(64), d) + bf(noise(d), 'band', [400, 3000]) * np.exp(-tt(d) * 4) * .4; return x[::-1].astype(np.float32)
def stinger(ms=(38, 45, 50, 56), d=1.6): return (pad([m2f(m) for m in ms], d, 1500, .01, .9) * 1.3 + impact(d, 90, 30)[:int(d * SR)] * .9).astype(np.float32)
def applause(d=2., dens=70):
    o = np.zeros(int((d + .2) * SR), np.float32)
    for k in range(int(d * dens)): x = clap() * R.uniform(.2, .8); i = int(R.uniform(0, d) * SR); o[i:i + len(x)] += x[:len(o) - i]
    return (o * np.clip(np.minimum(np.linspace(0, d / .3, len(o)), np.linspace(d / .5, 0, len(o))), 0, 1)).astype(np.float32)
def piano(f, d=1.2): t = tt(d); x = sum(a * np.sin(2 * np.pi * f * k * (1 + .0004 * k * k) * t) * np.exp(-t * (1.6 + k * .9)) for k, a in ((1, 1.), (2, .55), (3, .28), (4, .16), (5, .08))); return (x * env(len(t), .003, .12)).astype(np.float32)
