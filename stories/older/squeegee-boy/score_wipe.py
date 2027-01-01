"""Fork Boy: score + SFX + voices -> mix.wav (helpers from score_nv / score_6)"""
import math, os, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
import film_wipe as F
from words_wipe import *
SR = 48000; NS = int((TOTAL + .2) * SR); R = np.random.default_rng(13)
import story as _ST
S = {s['name']: s['t0'] for s in _ST.SH}; E = {s['name']: s['t1'] for s in _ST.SH}; S['outro'] = S['s41']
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
at = at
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
A = at; RR = F.Z.R
def clank(t, g=.2):
    pn = R.uniform(-.3, .3); place(sfx, bell(R.uniform(300, 520), .5) * .6, t, g, pn); place(sfx, step(.1, 1.4), t, g, pn)
def servo(d=.45, f0=300, f1=900): return sweep(d, f0, f1, lambda u: np.sin(np.pi * u) ** .6) * .9
def stomp(t, g=.35): place(sfx, impact(.7, 80, 30), t, g); place(sfx, step(.15, 2.), t, g * .6)
def weld(d): t = tt(d); return (bf(noise(d), 'high', 2500) * (.6 + .4 * np.abs(np.sin(2 * np.pi * 17 * t))) * env(len(t), .02, .1)).astype(np.float32)
def beep(f=1400, d=.12): t = tt(d); return (np.sign(np.sin(2 * np.pi * f * t)) * .25 * env(len(t), .005, .03)).astype(np.float32)
def powerup(d=1.0): return sweep(d, 120, 2400, lambda u: u ** 1.4) * .9
def powerdown(d=1.0): return sweep(d, 1800, 60, lambda u: (1 - u) ** .7) * 1.0

EPIC = [(45, 52, 57, 64), (41, 48, 57, 65), (43, 50, 55, 62), (40, 47, 55, 64)]
TENSE = [(38, 45, 50), (39, 46, 51)]
NIGHT = [(57, 64, 69), (53, 60, 65), (55, 62, 67), (52, 59, 64)]
def anvil(t, g=.12, f=None):
    f = f or R.uniform(1500, 2300); place(sfx, bell(f, .35) * .7, t, g, R.uniform(-.5, .5)); place(sfx, knock(.12), t, g * .8)
def swish(t, g=.12): place(sfx, sweep(.28, 900, 3500, lambda u: np.sin(np.pi * u) ** 2) * .9, t, g, R.uniform(-.3, .3))
def wind(d): t = tt(d); return (bf(noise(d), 'band', [200, 1400]) * (.6 + .4 * np.sin(2 * np.pi * .7 * t)) * env(len(t), .4, .6)).astype(np.float32)
def lava_bub(d): t = tt(d); x = sum(bf(noise(d), 'band', [60 + 40 * k, 300 + 60 * k]) * (np.sin(2 * np.pi * (1.3 + .7 * k) * t) > .7) for k in range(3)); return (x * env(len(t), .3, .4)).astype(np.float32)
def cough(t, g=.12):
    for k in range(2): x = bf(noise(.16), 'band', [300, 2200]) * np.exp(-tt(.16) * 18); place(sfx, x.astype(np.float32), t + k * .22, g)

def fireb(d=.8): t = tt(d); return (bf(noise(d), 'band', [150, 2500]) * (1 - np.exp(-t * 20)) * np.exp(-t * 2.5) * 1.6).astype(np.float32)
def ding(t, g=.25):
    for k, m in enumerate((60, 67, 72)): place(sfx, bell(m2f(m), 2.6), t + k * .01, g)
def flaps(t0, n, g=.12, per=.32):
    for k in range(n): place(sfx, flap(), t0 + k * per, g, R.uniform(-.4, .4))
def shing(t, g=.14, f=None):
    f = f or R.uniform(2600, 3600); place(sfx, bell(f, .5) * .5, t, g, R.uniform(-.4, .4)); place(sfx, sweep(.25, 1500, 6000, lambda u: np.sin(np.pi * u) ** 2) * .6, t - .08, g)
def shatter(t, g=.3):
    place(sfx, crackfx(), t, g); place(sfx, glass(1.0), t + .02, g * .8)
    for k in range(6): place(sfx, bell(R.uniform(2500, 5000), .3) * .4, t + .03 + k * .05, g * .4, R.uniform(-.6, .6))
def drip(t, g=.12): place(sfx, pop(1900), t, g); place(sfx, bell(m2f(96), .3) * .5, t + .02, g * .5)
FIRE_ = fireb
# ---- Candle Boy event section
def zapfx(t, g=.2, d=.35):
    """electric zap: buzzing crackle + bright snap"""
    t_ = tt(d); x = bf(noise(d), 'high', 1800) * (np.sin(2 * np.pi * 55 * t_) > -.2) * np.exp(-t_ * 7) + np.sign(np.sin(2 * np.pi * 110 * t_)) * .25 * np.exp(-t_ * 9)
    place(sfx, x.astype(np.float32), t, g, R.uniform(-.4, .4)); place(sfx, crackfx(), t, g * .5)
def puff(t, g=.2): place(sfx, bf(noise(.35), 'band', [300, 2600]) * np.exp(-tt(.35) * 11), t, g); place(sfx, pop(500), t + .02, g * .7)
def crackle(d, g=1.):
    x = np.zeros(int(d * SR), np.float32)
    for k in range(int(d * 16)):
        c = click() * R.uniform(.2, 1.); i = int(R.uniform(0, max(.01, d - .05)) * SR); x[i:i + len(c)] += c[:len(x) - i]
    return x * g + bf(noise(d), 'band', [200, 900]) * .05
def stepbig(t, g=.4): place(sfx, impact(1.0, 70, 24), t, g); place(sfx, step(.2, 2.), t, g * .5)
def ringfx(t, g=.2):
    """a light arrow: string thwack + bright zip"""
    place(sfx, sweep(.3, 1200, 5200, lambda u: np.sin(np.pi * u) ** 2) * .8, t, g, R.uniform(-.4, .4)); place(sfx, knock(.08), t, g * .5); place(sfx, bell(m2f(88), .4) * .4, t + .05, g * .4, R.uniform(-.4, .4))
def floof(t, g=.3): place(sfx, boing(.45) * .8, t, g); place(sfx, pluck(196, .5), t, g * .9); place(sfx, slide(.35, 700, 260), t + .02, g * .3)
def windup(t, d=1.2, g=.3): place(sfx, sweep(d, 200, 2400, lambda u: np.sin(np.pi * u) ** 1.2) * .8, t, g)
def kazoo(d=.5, f0=330., g_=1., vib=6., sad=False):
    """(Fork Boy) a watery SWIRL: band-passed noise whose centre spins up and down + a bubbly sine (sad = it gurgles down and dies)"""
    t_ = tt(d); n_ = noise(d); x = np.zeros_like(t_, dtype=np.float32)
    for k, fc in enumerate((f0 * 1.5, f0 * 3, f0 * 6)): x += bf(n_, 'band', [max(60, fc * .7), min(SR / 2 - 300, fc * 1.3)]) * (.5 + .5 * np.sin(2 * np.pi * (vib + 2 * k) * t_ + k)) * (1 if k else .8)
    f = f0 * (1 + (-.5 if sad else .4) * t_ / d); ph = np.cumsum(f) / SR; x += .3 * np.sin(2 * np.pi * ph) * (.5 + .5 * np.sin(2 * np.pi * 9 * t_))
    x = x.astype(np.float32) * env(len(t_), .04, .15); return (x * g_ * .6).astype(np.float32)
def kz(t, d=.5, f0=330., g=.3, sad=False):
    """a squeegee squeak on glass (sad = a short wet squelch that drops)"""
    f1, f2 = (f0 * 5, f0 * 3.2) if sad else (f0 * 5.5, f0 * 7.5)
    x = sweep(d, f1, f2, lambda u: np.sin(np.pi * u) ** .6) * .6; x = x * (1 + .5 * np.sign(np.sin(np.linspace(0, d * 60 * np.pi, len(x)))))
    place(sfx, x.astype(np.float32), t, g * .5)
def hornfx(t, g=.2, f=110.):
    """a laser sword ignition: a rising hum + a bright vwoom"""
    place(sfx, sweep(.45, f * 1.5, f * 6, lambda u: np.sin(np.pi * u) ** 2) * .7, t, g, R.uniform(-.4, .4)); place(sfx, hum(.5, f * 2), t + .05, g * .5)
def stepbig(t, g=.4): place(sfx, impact(1.0, 70, 24), t, g); place(sfx, step(.2, 2.), t, g * .5)
def crackrock(t, g=.4): place(sfx, crackfx(), t, g); place(sfx, impact(.9, 90, 30), t + .02, g); place(sfx, rumble(.8), t + .05, g * .5)
OP = A('out in the'); SD = A('on my light day'); KA = A('zane voltz'); GA = A('the gate slammed'); NI = A('out there'); MS = A('old pearl'); PR_ = A('so i washed')
HU = A('then the sky'); EV = A('zane ran'); FI = A('one stroke', 1); MX = A('my light went'); TW = A('pearl was right')
# 0. frame 0: horns everywhere, cheering; Jake's kazoo: a sad bzzt
place(sfx, impact(.9, 160, 60), 0., .32)
for k in range(8): hornfx(.0 + k * .24, .12, (98, 110, 123, 131)[k % 4])
place(sfx, cheer(1.6), .03, .13); kz(.2, .45, 290, .4, sad=True); place(sfx, boing(.5), A('a squeegee') + .3, .12)
song(MAIN, CH, .05, OP - .05, .2, gn=.1)
# 1. stakes
place(mus, pad([m2f(33), m2f(40), m2f(45)], SD - OP + .2, 700, .2, .3), OP, .17); place(amb, wind(SD - OP), OP, .3)
stepbig(OP + .3); stepbig(OP + 1.15); place(sfx, roar(1.5, 55, .8), A('smog titan') - .1, .5); place(sfx, impact(1.2, 80, 30), A('smog titan'), .4); place(sfx, rumble(1.5), A('smog titan'), .3)
heart_ = heartbeat(); place(sfx, whoosh(.35), A('wash the outside') - .15, .3); place(sfx, roar(1.2, 42, .4), A('of the wall') + .2, .3)
for k in range(3): place(sfx, heart_, A('wash the outside') + k * .5, .2)
# 2. horn day
place(sfx, step(.12, .8), SD + .1, .15); place(sfx, step(.12, .8), SD + .45, .15)
place(sfx, hum(2.5, 90), A('the glass tower'), .1); place(sfx, riser(RR('two hundred') - A('the glass tower')), A('the glass tower'), .22); drums(A('the glass tower'), RR('two hundred') + .1, .26, .13)
tbz = RR('two hundred'); place(sfx, bell(m2f(96), .4), tbz, .18); kz(tbz, .6, 260, .45, sad=True); place(sfx, gasp(.5), tbz + .55, .16); place(sfx, pop(1500), A('one yellow'), .25); place(sfx, bell(m2f(91), .5), A('one yellow') + .3, .06)
tz0 = RR(('light zero', 0)); place(sfx, impact(.8, 90, 40), tz0 - .02, .35); sad_tromb(tz0 + .15, .15); place(sfx, laugh(1.4, 6), tz0 + .35, .1)
# 3. the rival, the price
place(mus, pad([m2f(38), m2f(45), m2f(50)], GA - KA, 1100, .1, .3), KA, .12); drums(KA, A('and threw'), .3, .2)
tn = RR(('light ninety-nine', 0))
for k, m in enumerate((62, 65, 69, 74)): place(mus, brass(m2f(m), .3 if k < 3 else .8), tn + k * .1, .12)
tb = RR('sliced'); hornfx(tb, .6, 82); place(sfx, impact(1.4, 120, 30), tb + .05, .6); place(sfx, servo(.5, 200, 700), tb + .1, .25); place(sfx, gasp(.4), tb + .3, .12)
ts = RR('threw'); place(sfx, whoosh(.45), ts - .05, .5); place(sfx, impact(.7, 160, 60), ts + .05, .4); place(sfx, knock(.16), ts + .55, .4); place(sfx, boing(.4), ts + .55, .08)
place(sfx, laugh(2.0, 9), SIDE_T['zane'] + .2, .1); place(sfx, laugh(1.6, 8), SIDE_T['zane'] + SL['zane'] - .4, .2)
tg = RR('slammed'); place(sfx, impact(1.8, 90, 24), tg, .8); clank(tg, .4); clank(tg + .07, .25); place(sfx, rumble(1.0), tg, .3)
place(sfx, laugh(2.2, 10), A('the whole wall') + .3, .2)
SAD = [(69, 1), (67, .5), (64, 1.5), (62, 1), (64, .5), (60, 2)]
place(mus, pad([m2f(45), m2f(52), m2f(57)], NI - GA, 900, .5, .6), GA + .3, .1); melody(SAD, GA + .5, NI - .2, .5, .07, inst=lambda f, d: bell(f, 1.1))
# 4. the night: the hidden sign (waves on the rocks)
place(amb, wind(MS - NI), NI, .3); place(mus, pad([m2f(45), m2f(52), m2f(59)], MS - NI, 800, .5, .4), NI, .12)
tf_ = RR(('wiped', 0)); kz(tf_ + .1, .9, 350, .45); place(sfx, shimmer(1.2), tf_ + .2, .15)
tp = RR('vanished'); crackrock(tp, .55); place(sfx, shimmer(1.6), tp + .2, .2); place(sfx, gasp(.4), tp + .5, .1)
# 5. Pearl
MB = [(76, .5), (79, .5), (81, 1), (79, .5), (76, .5), (74, 1), (72, .5), (74, .5), (76, 2)]
place(mus, pad([m2f(48), m2f(55), m2f(60)], PR_ - MS, 1000, .4, .6), MS, .08); melody(MB, MS + .1, PR_ - .2, .42, .06, inst=lambda f, d: bell(f, .9))
# 6. the spark (one line: rocks, boulders, a whole cliff)
place(mus, pad([m2f(50), m2f(57), m2f(62)], HU - PR_, 800, .3, .4), PR_, .08); drums(PR_, HU - .1, .3, .16)
kz(PR_ + .4, .8, 330, .35)
for w_, f_, g_ in (('a smog cloud', 370, .4), ('storm', 415, .5), ('mountain', 494, .6)):
    tw_ = RR(w_); kz(tw_ - .25, .45, f_, g_ * .8); crackrock(tw_ + .25, g_)
song(HERO, CH, PR_ + .2, HU - .15, .25, gn=.07, inst=marimba)
# 7. the crisis
place(sfx, roar(2.0, 45, .7), HU + .3, .65); place(sfx, impact(2.0, 60, 18), HU, .6); place(sfx, rumble(2.4), HU, .45); chords(TENSE, HU, EV - .05, .4, .1, 900); drums(A('the smog titan rose'), A('its fist'), .34, .22)
tw = RR('stepped over'); stepbig(tw, .8); place(sfx, rumble(2.), tw, .4); place(sfx, scream(1.6, 8), tw + .1, .2); place(sfx, wind(1.5), tw, .3)
hornfx(A('zane swung') + .2, .5, 82); tsh = RR('closed'); shatter(tsh, .55); place(sfx, impact(1.4, 140, 40), tsh, .55); place(sfx, gasp(.5), tsh + .3, .15)
for k in range(6): hornfx(A('then every sword') + .1 + k * .22, .12, (98, 110, 123)[k % 3])
for k in range(5): shatter(A('flickered out') + .1 + k * .2, .2)
place(sfx, powerdown(.8), A('flickered out') + .3, .2)
tl = A('its fist'); place(sfx, rumble(2.6), tl, .4); place(sfx, roar(1.8, 38, .5), tl + .4, .45); place(sfx, gasp(.5), RR('right over') + .1, .22)
for k in range(12): place(sfx, step(.08, .9), EV + k * .1, .12, R.uniform(-.5, .5))
place(sfx, scream(1.2, 7), EV + .05, .2)
# 8. HERO
for k in range(4): place(sfx, step(.12, 1.1), A('i stepped') + .05 + k * .26, .22)
for k in range(4): place(sfx, heart_, A('i stepped') + .1 + k * .6, .26)
place(mus, pad([m2f(38), m2f(45)], FI - A('i stepped'), 500, .5, .1), A('i stepped'), .12)
th = RR('and raised'); place(sfx, riser(FI - th + .2), th - .2, .3); kz(th + .05, FI - th + .6, 330, .5)
for f_ in (220, 330, 440, 554): kz(FI, 1.8, f_, .22)
for k in range(3): place(sfx, impact(1.4 + .4 * k, 110 - 20 * k, 28), FI + .2 + k * .45, .6); place(sfx, taiko(), FI + .2 + k * .45, .5)
place(sfx, powerup(1.4), FI, .3); place(sfx, wind(MX - FI), FI, .5); put_choir(EPIC, FI, MX + 1.0, .11); melody(HERO, FI + .3, MX + .8, .3, .09); drums(FI, MX - .2, .32, .3)
tsw = RR('wiped away'); place(sfx, whoosh(.8), tsw - .4, .8); place(sfx, impact(2.2, 100, 20), tsw + .1, .9)
tz = RR('a million'); place(sfx, impact(2.8, 90, 16), tz, 1.); place(sfx, wind(2.0), tz, .6); place(sfx, shimmer(1.8), tz + .3, .35)
for k in range(9): place(sfx, bell(m2f(72 + (0, 4, 7, 12, 16, 19, 24, 19, 24)[k]), .9), tz + .4 + k * .18, .1, R.uniform(-.5, .5))
# 9. max + one reaction
tmx = RR('to max'); place(sfx, crackfx(), RR('went from'), .3); place(sfx, riser(.9), tmx - .9, .24); place(sfx, crackfx(), tmx, .4); place(sfx, impact(1.8, 130, 30), tmx, .75); place(sfx, bell(m2f(91), .8), tmx + .02, .12)
place(sfx, cheer(3.4), tmx + .2, .5); place(sfx, taiko(), tmx, .5)
for k in range(14): place(sfx, clap(), tmx + .3 + k * .11, .12, R.uniform(-.6, .6))
song(MAIN, CH, tmx, CUT - .05, .2, gn=.08)
tst = RR('stared'); place(sfx, slide(.5, 500, 180), tst + .1, .16); place(sfx, knock(.12), tst + .5, .25)
# 10. the loop ending (frame 0 again, glowing)
for k in range(int((CUT - A('pearl was right')) / .24)): hornfx(A('pearl was right') + k * .24, .07, (98, 110, 123, 131)[k % 4])
kz(A('squeegees clean it') - .1, .5, 392, .25); place(sfx, cheer(2.), TW, .12)
place(sfx, impact(1.2, 160, 60), CUT, .35)
# pops / whooshes for overlays and cuts
for s_ in F.Z.story.SH:
    o = F.Z.story.FN[s_['name']](s_['t0'] + .02, .02, s_['t1'] - s_['t0'])
    for b_ in o.get('bubbles', ()): bub(b_[1])
    if 'label' in o and o['label']: place(sfx, pop(1100), o['label'][1], .12)
    if 'title' in o and s_['t0'] > .5: place(sfx, pop(800), o['title'][1], .2)
    if s_['t0'] > .5: place(sfx, whoosh(.22), s_['t0'] - .1, .05, R.uniform(-.4, .4))
place(sfx, pop(800), .06, .2)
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
_rn = np.sqrt(np.mean(n[np.abs(n) > .02] ** 2))
for f_, t_, gn in [(k + '.wav', SIDE_T[k], .95) for k in SIDE_T]:
    x = load(f_); x = x * min(3., _rn / (np.sqrt(np.mean(x[np.abs(x) > .02] ** 2)) + 1e-6))
    if False:   # the god's voice: big hall echo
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
BED = (mus * mdk * .6 + sfx * sdk * .7 + amb * sdk * .5) * .43
# every spoken line gets at least 8 dB over the bed, shot by shot
_act = envv > .4; _G = np.ones(NS, np.float32); _rep = []
for _s in STY.SH:
    _i, _j = int(_s['t0'] * SR), min(NS, int(_s['t1'] * SR)); _w = _act[_i:_j]
    if not _w.any(): continue
    _r = 20 * np.log10(np.sqrt((vp[_i:_j][_w] ** 2).mean()) / np.sqrt((BED[_i:_j][_w] ** 2).mean() + 1e-9)); _rep.append(f"{_s['name']} {_r:.0f}")
    if _r < 8.: _G[_i:_j] = 10 ** ((_r - 8.) / 20)
print(' '.join(_rep)); _k = int(.05 * SR); _G = np.convolve(np.pad(_G, _k, 'edge'), np.ones(2 * _k + 1, np.float32) / (2 * _k + 1), 'valid')[:NS]
BED = BED * (1 - (1 - _G) * np.clip(envv * 1.6, 0, 1))[:, None]
mix = BED + np.stack([vp, vp], 1)
tail = np.ones(NS, np.float32); fo = int(.5 * SR); tail[-fo:] = np.linspace(1, 0, fo); mix *= tail[:, None]
mix = np.tanh(mix * 1.05) / np.tanh(1.05); mix = mix / np.abs(mix).max() * .94
wavfile.write('mix.wav', SR, (mix * 32767).astype(np.int16))
act = envv > .4; print('voice over bed %.1f dB' % (20 * np.log10(np.sqrt((vp[act] ** 2).mean()) / np.sqrt((BED[act] ** 2).mean() + 1e-9))), 'dur', round(NS / SR, 2))

