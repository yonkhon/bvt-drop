"""The Six: epic score + SFX + voices -> mix.wav (helpers from the Ring of Light kit)"""
import math, os, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
import film_6 as F
from words_6 import *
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
    while t_ < t1 - .1:
        d = min(3.2, t1 - t_); place(mus, choir([m2f(m) for m in seq[k % len(seq)]], d + .4), t_, gn, (-.2, .2)[k % 2]); t_ += 3.2; k += 1
# ---------------------------------------------------------------- cue sheet
A = at
EP = [(45, 52, 57, 64), (41, 48, 57, 65), (43, 50, 55, 62), (40, 47, 55, 64)]
# 0. cold open: big drums + choir, impacts on the hook and on 'stood up'
put_choir(EP, 0., S['g_fire'], .09); drums(0., S['g_fire'] - .1, .4, .32)
place(sfx, impact(1.5, 95, 30), 0., .42); place(sfx, whoosh(.4), .05, .14); place(sfx, shimmer(1.2), .2, .1)
place(sfx, impact(1.2, 110, 36), 1.62, .35); place(sfx, roar(1.0, 60, .5), 1.62, .12)
place(sfx, riser(1.0), A('stood') - 1.0, .16); place(sfx, impact(1.6, 120, 30), A('stood'), .45); place(sfx, shimmer(1.4), A('stood') + .05, .14)
# 1. the six pop in: one taiko + pop + choir stab each, rising chord
for k, (n, t0) in enumerate(F.GOD_T):
    place(sfx, taiko(), t0 + .04, .38); place(sfx, pop(700 + k * 90), t0 + .06, .22); place(sfx, whoosh(.25), t0 - .12, .1)
    place(mus, choir([m2f(57 + [0, 2, 4, 5, 7, 9][k]), m2f(64 + [0, 2, 4, 5, 7, 9][k])], .8), t0 + .05, .12)
# 2. the world: grand choir, slow drums, offering shimmer
put_choir(EP, S['s04'], S['s09'], .08); drums(S['s04'], S['s09'] - .1, .6, .2, half=True)
place(sfx, murmur(2.), A('kneels') - .6, .25); place(sfx, shimmer(1.6), A('light', 0) - .1, .16)
for k in range(5): place(sfx, pop(1400 + k * 120), A('light', 0) + k * .06, .08, R.uniform(-.5, .5))
place(sfx, shimmer(1.4), A('offering', 0), .12); place(sfx, pop(1000), A('offering', 0) - .05, .12)
# 3. the rule: tension, guards, the gate
place(mus, pad([m2f(38), m2f(45)], S['s12'] - S['s09'], 700, .3, .5), S['s09'], .12)
place(sfx, impact(.8, 140, 50), A('stop') + .02, .25); place(sfx, gasp(.5), A('stop') + .1, .2)
for k in range(8): place(sfx, step(.1, 1.2), A('march') + k * .34, .25, -.3)
place(sfx, hum(4., 55), S['s10'], .08); place(sfx, reverse_swell(1.0) if 'reverse_swell' in dir() else riser(1.0), A('nobody') - .7, .14)
place(sfx, impact(1.3, 80, 28), A('nobody') + .75, .38); place(sfx, whoosh(.5), A('nobody') + .55, .2)
# 4. Jake's first Offering: mysterious music box over a soft pad
place(mus, pad([m2f(45), m2f(52), m2f(57)], S['s22'] - S['s12'], 1100, .5, .6), S['s12'], .08)
MB = [(76, .5), (79, .5), (81, 1), (79, .5), (76, .5), (74, 1), (72, .5), (74, .5), (76, 2)]
melody(MB, S['s12'], A('i raised') - .1, .32, gn=.05, inst=lambda f, d: bell(f, d + .6))
place(sfx, shimmer(1.0), A('light', 1) - .05, .14); place(sfx, slide(.6, 900, 1500), A('light', 1), .05)
place(sfx, slide(.5, 1500, 500), A('came back') - .1, .08); place(sfx, impact(.6, 160, 60), A('came back') + .45, .2)
place(sfx, crackfx(), A('cracked', 0) - .02, .45); place(sfx, impact(1.1, 90, 30), A('cracked', 0), .35)
place(sfx, heartbeat(), A('i hid'), .25); place(sfx, heartbeat(), A('i hid') + .8, .2)
for k in range(int((S['s22'] - S['s20']) / .5)): place(mus, bass(m2f(33), .3), S['s20'] + k * .5, .1)
# 5. the clues: ticking pulse, a sting + pop on each clue card
for k in range(int((S['s29'] - S['s22']) / .25)): place(mus, (click() * 3).astype(np.float32), S['s22'] + k * .25, .1, .3)
for k in range(int((S['s29'] - S['s22']) / .5)): place(mus, bass(m2f(33 + (0, 0, 3, 5)[(k // 4) % 4]), .35), S['s22'] + k * .5, .12)
place(mus, pad([m2f(45), m2f(52)], S['s29'] - S['s22'], 900, .4, .5), S['s22'], .07)
for nm in ('one', 'two', 'three', 'and four'):
    t0 = A(nm, 1 if nm == 'three' else 0); place(sfx, impact(.7, 150, 60), t0, .2); place(sfx, pop(1200), t0 + .02, .16); place(sfx, whoosh(.3), t0 - .15, .12)
place(sfx, powerdown if False else slide(.6, 600, 150), A('dimmer') - .1, .1)
for k in range(5): place(sfx, scratch(.2), A('painted') + k * .3, .04)
for k in range(10): place(sfx, step(.08, .5), A('footprints') - .2 + k * .09, .1, -.2)
# 6. the Six notice: dread drone, stinger, heartbeat climb
place(mus, pad([m2f(36), m2f(43), m2f(48)], S['s38'] - S['s29'], 600, .4, .4), S['s29'], .14)
place(sfx, impact(1.3, 70, 25), A('only one') + .15, .4); place(sfx, roar(1.2, 55, .5), A('only one') + .15, .15)
place(sfx, rumble(2.), A('stood up', 1) - .6, .4); place(sfx, impact(1.6, 60, 22), A('stood up', 1) - .1, .45); place(sfx, gasp(.6), A('stood up', 1), .25)
place(sfx, impact(.8, 130, 50), A('at me') - .05, .28)
put_choir([(36, 43, 48, 55)], SIDE_T['god1'] - .3, SIDE_T['god1'] + 3., .06)
for k in range(int((S['s36'] - S['s33']) / .62)): place(sfx, heartbeat(), S['s33'] + k * .62, .3)
for k in range(14): place(sfx, step(.1, .8), S['s33'] + .2 + k * .38, .18)
place(sfx, impact(1.4, 110, 35), A('kneel') - .1, .42); place(sfx, shimmer(1.0), A('kneel'), .08)
# 7. the revolution: roar + fire, drums build, heroic theme, the crowd stands
place(sfx, roar(1.8, 70), A('roared') - .1, .38); place(sfx, impact(1.5, 80, 28), A('roared'), .35)
place(sfx, sweep(2.2, 120, 2500, lambda u: np.sin(np.pi * u) ** .5) * 1.4, A('blasted') - .1, .3)
place(mus, pad([m2f(38), m2f(45), m2f(50)], S['s40'] - S['s38'], 900, .2, .4), S['s38'], .12); drums(S['s38'], S['s40'], .3, .3)
place(sfx, riser(1.5), A('brighter') - 1.5, .2); place(sfx, impact(1.6, 120, 30), A('brighter') - .15, .45); place(sfx, shimmer(1.6), A('brighter'), .16)
HEROIC = [(EP[0], 0), (EP[1], 0), (EP[2], 0), (EP[3], 0)]
chords([(45, 52, 57, 64), (41, 48, 57, 65), (43, 50, 55, 62), (45, 52, 57, 64)], S['s41'], S['s48'] - .05, .42, gn=.1, cut=2400)
put_choir(EP, S['s41'], S['s48'], .08); drums(S['s41'], S['s48'] - .1, .42, .32)
melody(HERO, A('emma stood') + .2, S['s48'] - .1, .21, gn=.07)
place(sfx, impact(1.0, 120, 40), EMMA_UP if False else F.EMMA_UP, .35); place(sfx, boing(.4), F.EMMA_UP, .05)
place(sfx, crowd_swell(3.4), A('then one'), .5); place(sfx, cheer(2.5), A('then the whole') + .3, .45)
for k in range(10): place(sfx, step(.12, 1.), A('then one') + k * .15, .12, R.uniform(-.6, .6))
place(sfx, impact(1.2, 100, 35), A('then the whole'), .3)
place(sfx, sweep(.8, 6000, 300, lambda u: np.sin(np.pi * u)) * 1.2, F.SNAP, .25); place(sfx, shimmer(2.0), F.SNAP + .5, .2)
for k in range(16): place(sfx, pop(1300 + k * 70), F.SNAP + .55 + k * .05, .06, R.uniform(-.7, .7))
place(sfx, shimmer(2.4), A('the plaza lit'), .18); place(sfx, cheer(2.5), A('the plaza lit') + .3, .3)
# 8. the thrones crack, the gods shrink
place(sfx, riser(.9), F.CRK - .9, .18); place(sfx, impact(2.2, 70, 20), F.CRK, .55); place(sfx, glass(1.6), F.CRK + .02, .35); place(sfx, crackfx(), F.CRK, .4)
place(sfx, slide(.8, 900, 180), F.SHR, .14); place(sfx, puff if False else whoosh(.4), F.SHR + .05, .15)
for k in range(6): place(sfx, knock(.16), F.MSK + .45 + k * .07, .3, R.uniform(-.5, .5)); place(sfx, pop(600), F.SHR + .1 + k * .04, .1)
place(mus, pad([m2f(57), m2f(60), m2f(64)], S['s53'] - S['s49'], 1400, .5, .5), S['s49'], .06)
MB2 = [(72, 1), (69, 1), (65, 2), (67, 1), (64, 1), (60, 2)]
melody(MB2, S['s49'] + .2, S['s53'], .35, gn=.04, inst=lambda f, d: bell(f, d + .5))
for k in range(3): place(sfx, knock(.2), F.DROP + .35 + k * .08, .35, (k - 1) * .5)
put_choir(EP, S['s53'], S['f1'], .07); drums(S['s54'], S['f1'] - .1, .42, .25)
for nm in ('s54', 's55', 's56'): place(sfx, pop(1000), S[nm] + .05, .18)
place(sfx, cheer(2.4), F.CHEER, .55)
for k in range(6): place(sfx, impact(.6, 200, 80), F.CHEER + k * .18 + .1, .12, (k - 2.5) * .25); place(sfx, shimmer(.8), F.CHEER + k * .18 + .15, .05)
# 9. the twist: fast blue flashback (whoosh + tick per cut, reversed swell)
place(sfx, impact(1.4, 120, 30), F.TW, .45); place(sfx, sweep(.6, 5000, 400, lambda u: u), F.TW - .1, .2)
place(mus, pad([m2f(45), m2f(49), m2f(52)], S['n1'] - S['f1'], 1200, .3, .5), S['f1'], .1)
for k in range(int((S['n1'] - S['f1']) / .25)): place(mus, (click() * 3).astype(np.float32), S['f1'] + k * .25, .12, -.3)
for nm in ('f2', 'f3', 'f4', 'f5', 'f6'): place(sfx, whoosh(.35), S[nm] - .15, .2); place(sfx, impact(.5, 180, 70), S[nm], .15)
# 10. the sting: night, the seventh throne, low ominous hum
place(amb, np.stack([bf(noise(S['outro'] - S['n1']), 'band', [150, 700]) * .05] * 2, 1), S['n1'], 1.)
place(sfx, cheer(3.), S['n1'], .15)
place(mus, pad([m2f(33), m2f(40)], S['outro'] - S['n2'], 500, .6, .8), S['n2'], .16)
place(sfx, impact(2.0, 60, 22), F.SEVEN_T, .5); place(sfx, hum(S['outro'] - F.SEVEN_T, 55), F.SEVEN_T, .14); place(sfx, shimmer(1.6), F.SEVEN_T + .05, .16)
place(mus, choir([m2f(45), m2f(48), m2f(52)], S['outro'] - F.SEVEN_T), F.SEVEN_T + .2, .05)
for k in range(int((S['outro'] - A('down below')) / .9)): place(sfx, heartbeat(), A('down below') + k * .9, .18)
place(sfx, impact(1.2, 70, 25), A("they're kneeling") - .05, .25)
place(sfx, whoosh(.35), A('should i') - .1, .15); place(sfx, pop(1000), A('should i') + .05, .2)
# pops / whooshes for overlays and cuts
for s_ in F.SH:
    o = F.FN[s_['name']](s_['t0'] + .02, .02, s_['t1'] - s_['t0'])
    for b_ in o.get('bubbles', ()): bub(b_[1])
    if 'label' in o: place(sfx, pop(1100), o['label'][1], .12)
    if 'clue' in o and o['clue'][1] >= s_['t0'] - .1: place(sfx, pop(1250), o['clue'][1] + .02, .1)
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
cuts = [0.] + [c for c, _ in GAPS] + [len(n) / SR]
for a, b_ in zip(cuts[:-1], cuts[1:]):
    x = n[int(a * SR):int(b_ * SR)].copy()
    if len(x) > 2 * fd: x[:fd] *= np.linspace(0, 1, fd); x[-fd:] *= np.linspace(1, 0, fd)
    i = int(g(a) * SR) if a > 0 else int(LEAD * SR); v[i:i + len(x)] += x[:NS - i]
for f_, t_, gn in [(k + '.wav', SIDE_T[k], .9) for k in SIDE_T]:
    x = load(f_)
    if f_.startswith('god') and f_ != 'god3.wav':   # the god's voice: big hall echo
        y = np.zeros(len(x) + int(.6 * SR), np.float32); y[:len(x)] += x
        for dl, a in ((.07, .35), (.15, .25), (.26, .16), (.4, .1)): j = int(dl * SR); y[j:j + len(x)] += bf(x, 'low', 2500) * a
        x = y / np.abs(y).max() * np.abs(x).max()
    i = int(t_ * SR); v[i:i + len(x)] += x[:NS - i] * gn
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
