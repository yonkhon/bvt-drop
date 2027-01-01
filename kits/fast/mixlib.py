"""THE MIX: `from mixlib import *`, lay the song, place the sounds, `mixdown()` -> mix.wav + mix_nomusic.wav.
S[shot] / E_[shot] = when a shot starts / ends (from shots.txt).  X(sound, t, gain, pan) = effect, A(...) = background, all of snd.py's sounds plus the ones below."""
import os, sys, math, json, re, subprocess, numpy as np
import snd, words as WT
from words import at, ate, MK
from snd import *
from scipy.io import wavfile
from scipy.signal import fftconvolve
TOTAL = WT.TOTAL; snd.init(TOTAL); NS = snd.NS; R = snd.R; NL = int(round(TOTAL * SR))
SHL = [(a, float(b), float(b) + float(c)) for a, b, c in re.findall(r'^(\w+) ([\d.]+) ([\d.]+)', open('shots.txt').read(), re.M)]; S = {a: b for a, b, c in SHL}; E_ = {a: c for a, b, c in SHL}
X = lambda x, t, g=1., p=0.: snd.place(snd.sfx, x, t, g, p) if t >= 0 else None
A = lambda x, t, g=1., p=0.: snd.place(snd.amb, x, t, g, p) if t >= 0 else None
def verb(x, d=1.4, g=.4): n = int(d * SR); ir = R.normal(0, 1, n).astype(np.float32) * np.exp(-np.arange(n) / SR * (5 / d)); ir = bf(ir, 'low', 3200); ir /= np.sqrt((ir ** 2).sum()); w = fftconvolve(x, ir).astype(np.float32); y = np.zeros(len(w), np.float32); y[:len(x)] = x; return y + g * w
def dec(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()

mus = np.zeros((NS, 2), np.float32); SONG = dec('dl/song.mp3') if os.path.exists('dl/song.mp3') else None
def lay(t0, t1, s0, fi=.02, fo=.02):
    """film t0..t1 plays the song from second s0 (cut on bars: overlap neighbours by .03 with fi/fo .03)"""
    i, j = int(round(t0 * SR)), min(NS, int(round(t1 * SR))); k = int(round(s0 * SR)); x = SONG[k:k + j - i].copy(); a, b = int(fi * SR), int(fo * SR); x[:a] *= np.linspace(0, 1, a)[:, None]; x[len(x) - b:] *= np.linspace(1, 0, b)[:, None]; mus[i:i + len(x)] += x
def dies(t, s0, d=.85):
    """the record slows down and stops: film time t, song position s0"""
    n = int(d * SR); r_ = np.linspace(1, .0, n) ** .8; ps = s0 * SR + np.cumsum(r_); i0 = np.floor(ps).astype(int); f_ = (ps - i0)[:, None]; x = (SONG[i0] * (1 - f_) + SONG[i0 + 1] * f_) * np.linspace(1, .25, n)[:, None]; i = int(round(t * SR)); mus[i:i + n] += x.astype(np.float32)
def level(AU):
    """music volume over the film: [(time, dB), ..]"""
    global mus; mus *= (10 ** (np.interp(np.arange(NS) / SR, [a for a, b in AU], [b for a, b in AU]) / 20)).astype(np.float32)[:, None]
# ---- places
def air(t0, t1, lo, hi, g, fi=.15, fo=.15, wob=.0):
    d = t1 - t0
    for p in (-.7, .7): x = bf(noise(d), 'band', [lo, hi]) * env(int(d * SR), fi, fo); x = x * (1 + wob * np.sin(2 * np.pi * (.45 * tt(d) + p)))[:len(x)]; A(x, t0, g, p)
def bird(f=3200, n=3): 
    y = np.zeros(int(.5 * SR), np.float32)
    for i in range(n): t = tt(.07); q = (np.sin(2 * np.pi * np.cumsum(f * (1 + .22 * np.sin(np.pi * t / .07) - .1 * i)) / SR) * np.sin(np.pi * t / .07)).astype(np.float32); k = int(i * .11 * SR); y[k:k + len(q)] += q
    return verb(y, .9, .35)
def birds(t0, t1, seed=0, g=.035):
    rg = np.random.default_rng(seed); t = t0 + rg.uniform(.1, .5)
    while t < t1 - .4: X(bird(rg.uniform(2600, 4200), int(rg.integers(2, 5))), t, g * rg.uniform(.6, 1.2), rg.uniform(-.8, .8)); t += rg.uniform(.7, 1.6)
def crickets(t0, t1, g=.02): d = t1 - t0; t = tt(d); x = np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 21 * t) > .1) * (np.sin(2 * np.pi * 1.7 * t) > -.2); A((x * env(len(t), .1, .1)).astype(np.float32), t0, g, .5); A((np.sin(2 * np.pi * 3900 * t) * (np.sin(2 * np.pi * 18 * t + 1) > .1) * (np.sin(2 * np.pi * 1.3 * t + 2) > 0) * env(len(t), .1, .1)).astype(np.float32), t0, g * .8, -.6)
# ---- small sounds
def bl(m, t, g=.10, d=1.4, p=0.): X(bell(m2f(m), d), t, g, p)
def gone(t, g=.30): X(pop(260), t, g); X(slide(.35, 620, 180), t, g * .16); bl(62, t, .05 * g / .3)                                 # one light going out
def lit(t, m, g=.12): bl(m, t, g); X(pop(m2f(m)), t, .14)
def drip(f=900): t = tt(.12); return (np.sin(2 * np.pi * np.cumsum(f + 1300 * t / .12) / SR) * np.exp(-t * 38)).astype(np.float32)
def crunch(): x = np.zeros(int(.22 * SR), np.float32); [x.__setitem__(slice(int(q * SR), int(q * SR) + len(click())), x[int(q * SR):int(q * SR) + len(click())] + click()) for q in (0, .03, .055, .09, .12, .15)]; return x + bf(noise(.22), 'band', [900, 4200]) * np.exp(-tt(.22) * 22) * .5
def hum2(d): return hum(d, 100) * .7 + bf(noise(d), 'low', 260) * .4
def powerdown(d=1.1): t = tt(d); f = 240 * np.exp(-t * 2.6) + 28; return ((np.sin(2 * np.pi * np.cumsum(f) / SR) + .4 * np.sign(np.sin(2 * np.pi * np.cumsum(f * 2) / SR)) * .5) * env(len(t), .01, .5)).astype(np.float32)
# ---- fast style: things that go on for a while, and one-word hits
def rattle(t0, t1, g=.16, rate=19.): d = t1 - t0; t = tt(d); x = bf(noise(d), 'band', [90, 900]) * (.35 + .65 * np.abs(np.sin(np.pi * rate * t)) ** 6) + .5 * bf(noise(d), 'low', 160); X(x * env(len(t), .02, .04), t0, g)            # wheels on stone
def wind(t0, t1, g=.05, lo=400, hi=2600): d = t1 - t0; t = tt(d); X(bf(noise(d), 'band', [lo, hi]) * (.7 + .3 * np.sin(t * 5)) * env(len(t), .08, .10), t0, g)
def steps(t0, t1, per=4.1, g=.28, hard=1.):
    """feet: per = steps a second (walk 2.9 = 9 / pi, run 4.1 = 13 / pi, sprint 4.8)"""
    t = t0; i = 0
    while t < t1: X(step(.1, hard), t, g * (.85 + .15 * (i % 2)), .12 * (-1) ** i); t += 1 / per; i += 1
def rain(t0, t1, g=.10): d = t1 - t0; [A(bf(noise(d), 'band', [900, 7500]) * env(int(d * SR), .1, .1), t0, g, p) for p in (-.6, .6)]
def gulls(t, g=.05, p=0.):
    for i in range(3): q = tt(.22); f0 = 1500 - 420 * q / .22 + 160 * np.sin(q * 60); e = env(len(q), .03, .08); c = 2 * np.pi * np.cumsum(f0) / SR; X(((np.sin(c) + .4 * np.sin(2 * c)) * e).astype(np.float32), t + i * .27, g, p)
def crash(t, g=.9): X(impact(1.6, 105, 28), t, g); X(crackfx(), t, .8 * g); X(crackfx(), t + .09, .5 * g); X(rumble(1.), t, .35 * g); [X(knock(), t + .12 + .085 * i, .45 * g * .9 ** i, .8 * math.sin(i * 2.3)) for i in range(9)]
def jump_(t, g=.3): X(whoosh(.3), t, g)
# ---- voices on top
def mixdown(ECHO=(), LOUD={}):
    """ECHO = other voices (names in MK) that echo; LOUD = {shot: dB the voice stands over everything else} (default 9.5; prints voice-over-bed / bed level per shot: keep 8+)"""
    def load(p):
        sr, x = wavfile.read(p); x = x.astype(np.float32); x = x / 32768 if np.abs(x).max() > 2 else x
        return x if x.ndim == 1 else x.mean(1)
    v = np.zeros(NS, np.float32); x = load('voice.wav'); v[:min(NS, len(x))] += x[:NS]; v = bf(v, 'high', 75, 2); 
    for nm in ECHO: i, j = int((MK[nm][0] - .05) * SR), int((MK[nm][1] + .05) * SR); w = verb(v[i:j].copy(), .9, .22); n = min(len(w), NS - i); v[i:j] = 0; v[i:i + n] += w[:n]
    e = np.abs(v); pk = np.maximum.reduceat(e, np.arange(0, NS, 48)); s_ = 0.; en = np.zeros(len(pk), np.float32); u48, d48 = np.exp(-1 / .008 / 1000), np.exp(-1 / .24 / 1000)
    for i_, x_ in enumerate(pk): c_ = u48 if x_ > s_ else d48; s_ = c_ * s_ + (1 - c_) * x_; en[i_] = s_
    envv = np.interp(np.arange(NS), np.arange(len(en)) * 48, en).astype(np.float32); ref = np.percentile(envv[envv > 1e-3], 60); envv = np.clip(envv / ref, 0, 1); vp = v / np.abs(v).max() * .9; act = envv > .4
    def out(name, withmusic):
        BED = snd.sfx * (1 - .45 * envv)[:, None] * .62 + snd.amb * (1 - .35 * envv)[:, None] * .75 + (mus * (1 - .55 * envv)[:, None] * .80 if withmusic else 0); G_ = np.ones(NS, np.float32)
        for nm, a, b_ in SHL:
            i, j = int(a * SR), int(b_ * SR); w = act[i:j]
            if w.any(): r = 20 * np.log10(np.sqrt((vp[i:j][w] ** 2).mean()) / np.sqrt((BED[i:j][w] ** 2).mean() + 1e-9)); t_ = LOUD.get(nm, 9.5); G_[i:j] = 10 ** (min(0, r - t_) / 20)
        k_ = int(.06 * SR); G_ = np.convolve(np.pad(G_, k_, 'edge'), np.ones(2 * k_ + 1, np.float32) / (2 * k_ + 1), 'valid')[:NS]; BED = BED * (1 - (1 - G_) * np.clip(envv * 1.6, 0, 1))[:, None]
        mix = (BED + np.stack([vp, vp], 1))[:NL]; mix = np.tanh(mix * 1.05) / np.tanh(1.05); mix = mix / np.abs(mix).max() * .94; wavfile.write(name, SR, (mix * 32767).astype(np.int16)); print(name, end=': ')
        for nm, a, b_ in SHL:
            i, j = int(a * SR), int(b_ * SR); w = act[i:j]; q = 20 * np.log10(np.sqrt((BED[i:j] ** 2).mean()) + 1e-9)
            print(nm, ('%.1f' % (20 * np.log10(np.sqrt((vp[i:j][w] ** 2).mean()) / np.sqrt((BED[i:j][w] ** 2).mean() + 1e-9))) if w.any() else '-') + '/%.0f' % q, end='  ')
        print()
    out('mix_nomusic.wav', False); out('mix.wav', True)
