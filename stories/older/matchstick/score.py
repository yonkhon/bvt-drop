"""Sound for 'Matchstick': voice + music + effects -> mix.wav (48 kHz stereo). Fire crackle under everything; silence when the lamps die; the fight carries the music."""
import os, sys, math, json, re, numpy as np
import snd, words as WT
from words import at, ate
from snd import *
from scipy.io import wavfile
TOTAL = WT.TOTAL; snd.init(TOTAL); NS = snd.NS; R = snd.R
SHL = [(a, float(b), float(b) + float(c)) for a, b, c in re.findall(r'^([sf]\w+) ([\d.]+) ([\d.]+)$', open('shots.txt').read(), re.M)]; S = {a: b for a, b, c in SHL}; E_ = {a: c for a, b, c in SHL}
M = lambda x, t, g=1., p=0.: snd.place(snd.mus, x, t, g, p) if t >= 0 else None
X = lambda x, t, g=1., p=0.: snd.place(snd.sfx, x, t, g, p) if t >= 0 else None
A = lambda x, t, g=1., p=0.: snd.place(snd.amb, x, t, g, p) if t >= 0 else None
def verb(x, d=1.1, g=.35):
    n = int(d * SR); ir = R.normal(0, 1, n).astype(np.float32) * np.exp(-np.arange(n) / SR * (5 / d)); ir = bf(ir, 'low', 2500); ir /= np.sqrt((ir ** 2).sum()); from scipy.signal import fftconvolve
    w = fftconvolve(x, ir).astype(np.float32); y = np.zeros(len(w), np.float32); y[:len(x)] = x; return y + g * w
def boom(t, g=1., p=0.): X(impact(1.6, 95, 26), t, g, p); X(taiko(), t, g * .7, p); X(crackfx(), t + .01, g * .5, p); X(bf(noise(.7), 'low', 500) * np.exp(-tt(.7) * 6), t, g * .5, p)
def shing(t, g=.3, p=0., f=96): X(bell(m2f(f), 1.1), t, g * .5, p); X(bell(m2f(f + 7.3), .8), t + .01, g * .35, p); X(sweep(.35, 2500, 9500, lambda u: (1 - u) ** 1.5), t, g, p)
def hums(d, f=98, g=1.): t = tt(d); x = sum(a * np.sin(2 * np.pi * f * k * t + .6 * np.sin(2 * np.pi * 6 * t)) for k, a in ((1, 1.), (2, .6), (3, .35), (5, .2))); return (x * env(len(t), .06, .15) * g * .3).astype(np.float32)
def clang(t, g=.5, p=0., m=52): [X(bell(m2f(m + q), .9 - .1 * i), t, g * v, p) for i, (q, v) in enumerate(((0, .6), (8.6, .45), (15.2, .35), (21.7, .25)))]; X(knock(.12), t, g, p)
def crackle(d, dens=16):                              # a torch
    x = np.zeros(int(d * SR), np.float32); 
    for t in np.sort(R.uniform(0, max(.01, d - .05), int(d * dens))): i = int(t * SR); c = click() * R.uniform(.2, 1.); x[i:i + len(c)] += c[:len(x) - i]
    return x + bf(noise(d), 'low', 420) * .35 * env(len(x), .1, .1)
def fwoosh(t, g=.6, d=.6, p=0.): X(bf(noise(d), 'low', 1100) * env(int(d * SR), .04, d * .7), t, g, p); X(sweep(d, 180, 1500, lambda u: np.sin(np.pi * u ** .5)), t, g * .5, p)
def poof(t, g=.3, p=0.): X(hiss(.45), t, g, p); X(bf(noise(.25), 'low', 700) * np.exp(-tt(.25) * 14), t, g, p)
def growl(d=1.4, f=52): return roar(d, f, .6)
def gstep(t, g=.6): X(impact(.9, 80, 28), t, g); X(clang_s(), t + .02, g * .25)
def clang_s(): return (bell(m2f(43), .5) * .6 + bell(m2f(50.4), .5) * .4)
def pizz(m, d=.35): return pluck(m2f(m), d)
def tiptoe(t0, t1, beat, root=57, g=1.):
    MEL = [(0, 1.), (3, .5), (2, .5), (0, .5), (-2, .5), (0, 1.), (7, .5), (6, .5), (3, 1.), (0, 2.)]; bl = [root - 24, root - 24, root - 21, root - 25]; k = 0; t = t0
    while t < t1 - .05:
        r = bl[(k // 4) % 4]
        if k % 2 == 0: M(bass(m2f(r + (0, 7)[(k // 2) % 2]), .3), t, .2 * g)
        else: M(pizz(r + 24 + (0, 3)[(k // 2) % 2]), t, .13 * g, -.25); M(pizz(r + 31), t, .1 * g, .25)
        M(hat(), t + beat / 2, .05 * g, .3); t += beat; k += 1
    t = t0; i = 0
    while t < t1 - .1: n, b = MEL[i % len(MEL)]; M(marimba(m2f(root + 12 + n)), t, .13 * g, .1); t += b * beat; i += 1
# ---- the picture the film opens on: wind, one spark, the lantern breathing
A(bf(noise(2.4), 'band', [200, 900]) * (.5 + .5 * np.sin(2 * np.pi * .7 * tt(2.4))), 0., .30); A(crackle(2.3, 10), 0, .22); A(verb(growl(1.7, 46), 1., .4), 0., .34); M(pad([m2f(33), m2f(40), m2f(46)], 3.6, 600, .02, .5), 0, .22); [X(heartbeat(), .1 + i * .62, .40) for i in range(3)]
X(whoosh(.22), .0, .7); X(roar(.9, 64, 1.2), .03, .75, .15); X(impact(1.0, 90, 30), .13, .85); X(taiko(), .13, .5); clang(.15, .22, .2, 40); X(gasp(.35), .16, .30, -.2)
c = at('goes') + .25; poof(c, .5, -.1); X(gasp(.4), c + .1, .35); X(sweep(.35, 200, 2500, lambda u: u ** 2), c + .15, .25)
z = S['s02']; c = at('comes') + .28; X(roar(1.2, 60, 1.2), z + .05, .7); X(whoosh(.3), c - .25, .5); boom(c, .95); clang(c + .02, .3, .2, 38); X(revswell(.4), E_['s02'] - .4, .15)
# ---- a warm street
z = S['s03']; A(crackle(S['s11'] - z, 26), z, .16); A(murmur(S['s08'] - z), z, .10); snd.drums(z, S['s08'] - .04, .235, .26); snd.chords([(57, 60, 64), (53, 57, 60), (55, 59, 62), (52, 56, 59)], z, S['s08'] - .04, .235, gn=.085, cut=2300); snd.melody([(69, 1), (72, 1), (76, 1), (74, .5), (72, .5), (71, 1), (69, 1), (68, 2)], z, S['s08'] - .06, .235, .085)
for t in (S['s04'] + .02, at('bigger'), at('fire', 1)): pass
[(fwoosh(t, g), X(pop(f), t, .25)) for t, g, f in ((S['s04'] + .02, .25, 1500), (at('bigger') - .02, .45, 1000), (at('fire', 1) - .04, .8, 650))]
z = S['s05']; boom(z + .06, .5); X(slide(.5, 260, 420), z + .02, .06, .3); [X(knock(.06), z + .35 + i * .16, .2, .3) for i in range(5)]; X(gasp(.4), z + .3, .25, -.4); M(brass(m2f(57), .4), z + .1, .10); M(brass(m2f(64), .4), z + .1, .08)
c = at('sun') - .02; X(riser(.5), c - .5, .25); fwoosh(c, 1.2, 1.1); X(impact(.9, 80, 30), c, .7); X(gasp(.4), c + .08, .35, .4); X(shimmer(.8), c, .14)
c = at('two') - .03; fwoosh(c - .1, .9, 1.2, -.3); fwoosh(c, .9, 1.2, .3); X(sweep(1.1, 200, 1800, lambda u: u ** .6), c, .28); X(cheer(1.0), c + .15, .2)
# ---- and me
z = S['s08']; X(scratch(.35), z - .03, .28); X(pop(1700), at('me', 0) + .42, .12, -.2)
A((bf(noise(3.6), 'band', [3900, 4700]) * (np.sin(2 * np.pi * 10 * tt(3.6)) > .35) * .3).astype(np.float32), z + .25, .14); A(crackle(3.4, 5), S['s09'], .10, -.2)
[(X(pop(700 + 260 * i), at(w, 0) - .03, .30), M(pizz(57 + (0, 3, 6, 11)[i]), at(w, 0) - .03, .30), X(whoosh(.14), at(w, 0) - .10, .12)) for i, w in enumerate(('one', 'tiny', 'blue', 'spark'))]
z = S['s10']; tiptoe(z, S['s11'] - .05, .27, 57, .8); c = at('matchstick') - .1; X(bf(noise(.9), 'band', [700, 3800]) * env(int(.9 * SR), .06, .3), c, .45, .2); X(laugh(1.0, 6), c + .3, .24, .3); X(laugh(.8, 5), c + .45, .18, -.4)
# ---- last night: the lamps die one by one
z = S['s11']; M(pad([m2f(45), m2f(52), m2f(57)], S['s13'] - z + .6, 900, .2, .4), z, .15); a = at('every', 0)
[(X(knock(.08), a + .22 * i, .55, (-.2, .2)[i % 2]), X(buzz(.12), a + .22 * i - .10, .10), M(bell(m2f(76 - 4 * i), .5), a + .22 * i, .12)) for i in range(4)]; X(sweep(.8, 1500, 80, lambda u: 1 - u), a + .7, .22)
z = S['s12']; [gstep(z + s_, .5 + .2 * i) for i, s_ in enumerate((.52, .98))]; X(gasp(.35), z + .58, .3); A(crackle(1.1, 12), z, .16)
z = S['s13']; X(sweep(.3, 200, 3000, lambda u: np.sin(np.pi * u)), z + .28, .5); X(shimmer(.6), z + .32, .12); [gstep(z + .62 + .32 + i * math.pi / 7.2, 1.0) for i in range(2)]; X(growl(1.3, 46), z + .4, .55); M(stinger((33, 39, 45, 51), 1.5), z + .32, .30)
# ---- it eats fire
z = S['s14']; c = at('eats'); A(rumble(1.6), z, .4); X(bf(noise(1.0), 'band', [250, 1600]) * (np.linspace(0, 1, SR) ** 1.4), c, .75, -.1); X(slide(.9, 260, 900), c, .10); X(gasp(.4), c + .1, .3, -.4); X(knock(.2), c + .96, .5); poof(c + .95, .25, -.3)
z = S['s15']; h = at('first') + .06; snd.drums(z, h - .05, .16, .28); X(whoosh(.35), h - .35, .7); fwoosh(h, 1.3, .9); boom(h, .9); clang(h, .35, .1, 45); X(roar(.8, 66, 1.), h + .15, .4)
z = S['s16']; c = at('gulp'); X(bf(noise(.3), 'band', [250, 1600]) * np.linspace(0, 1, int(.3 * SR)) ** 1.4, z, .6); X(slide(.22, 420, 110), c + .02, .5); X(pop(240), c + .20, .8); X(impact(.4, 90, 40), c + .02, .4); poof(c + .1, .2, -.3)
b = at('bigger', 1); [(boom(b + q, .55 + .22 * i), clang(b + q, .25, 0, 40 - 3 * i), M(brass(m2f(45 + 3 * i), .5), b + q, .14)) for i, q in enumerate((-.42, -.20, .04))]; X(roar(1.2, 48, 1.3), b + .1, .85); A(rumble(1.4), b, .6)
z = S['s18']; snd.drums(z, S['s20'] - .1, .15, .30); snd.chords([(45, 52, 57), (41, 48, 57)], z, S['s20'] - .1, .15, gn=.085, cut=2200); X(scream(1.0, 6), z + .02, .34); [X(step(.08, .9), z + i * .062, .18, R.uniform(-.6, .6)) for i in range(17)]; gstep(z + .3, .5); gstep(z + .72, .5)
h = at('tripped') + .02; X(whoosh(.2), h - .2, .3); X(impact(.4, 120, 50), h, .6); X(gasp(.35), h + .1, .4); [X(knock(.05), h + .05 + i * .11, .22 - .04 * i, -.4) for i in range(4)]; poof(h + .45, .22, -.4); gstep(h + .4, .8)
# ---- Jake steps in
z = S['s20']; c = at('stood') + .1; X(slide(.3, 700, 250), c - .15, .08); X(step(.12, 1.), c + .02, .8); X(rustle(.25), c - .1, .3); A(growl(1.6, 42), z, .35); M(pad([m2f(45), m2f(52), m2f(60)], S['s22'] - z, 800, .3, .4), z, .13); [X(heartbeat(), c + .25 + i * .62, .42) for i in range(6)]; A(crackle(3.6, 6), z + .4, .12)
[(X(pop(700 + 260 * i), t - .03, .22), M(pizz(57 + (0, 6, 11)[i]), t - .03, .28)) for i, t in enumerate((at('one', 1), at('tiny', 1), at('spark', 1)))]
z = at('laughed'); [X(roar(.17, 74 - 3 * i, .9) * env(int(.17 * SR), .02, .06), z + i * .209, .75, (-.1, .1)[i % 2]) for i in range(6)]; M(tromb(m2f(43), .25), z + .02, .06)
z = S['s23']; b = at('bite'); X(bf(noise(.8), 'band', [250, 1500]) * np.linspace(0, 1, int(.8 * SR)) ** 1.5, b - .55, .55); X(growl(.8, 50), z, .4); c = b + .30; X(knock(.16), c, 1.0); clang(c, .45, 0, 48); poof(c + .02, .2)
z = S['s24']; b = at('screamed') - .02; [X(bf(noise(.1), 'band', [2000, 6000]) * np.exp(-tt(.1) * 30), z + .1 + i * .07, .10 + .05 * i) for i in range(5)]; X(riser(.4), b - .4, .30); X(roar(1.7, 98, 1.6), b, .95); X(scream(1.3, 10), b + .02, .22); boom(b, .8); fwoosh(b, 1.1, 1.4); X(hiss(1.4) if False else bf(noise(1.4), 'high', 3000) * env(int(1.4 * SR), .05, 1.), b + .1, .16); X(glass(.9), b + .02, .25); X(slide(1.0, 420, 120), b + .25, .10)
# ---- blue fire
z = S['s25']; A(crackle(1.4, 9), z + .3, .22, -.1); X(shimmer(.9), at('told'), .16); M(piano(m2f(69), 1.2), at('told'), .22); M(piano(m2f(76), 1.2), at('told') + .3, .20)
b = at('blue', 1); h = at('hottest'); fwoosh(b, .8, 1.3); X(riser(h - b), b, .32); M(choir([m2f(57), m2f(64), m2f(69), m2f(72)], h - b + .9), b, .24); shing(h, .8, -.1); boom(h, 1.1); fwoosh(h, 1.1, 1.2); M(brass(m2f(57), 1.), h, .14); M(brass(m2f(64), 1.), h, .11); M(brass(m2f(69), 1.), h, .11)
FT = S['fC']; A(hums(FT + 5.6 - h), h, .14, -.1); shing(S['s27'] + .12, .45, -.2, 100); X(heartbeat(), S['s27'] + .3, .6)
# ---- the fight (times as in the 10 s test, moved)
Q = FT - 2.5
_X, _M = X, M
X = lambda x, t, g=1., p=0.: _X(x, t + Q, g, p)
M = lambda x, t, g=1., p=0.: _M(x, t + Q, g, p)
def boom2(t, g=1., p=0.): boom(t + Q, g, p)
def shing2(t, g=.3, p=0., f=96): shing(t + Q, g, p, f)
def clang2(t, g=.5, p=0., m=52): clang(t + Q, g, p, m)
snd.drums(2.5 + Q, 5.6 + Q, .16, .30); snd.chords([(45, 52, 57), (41, 48, 57), (43, 50, 59), (45, 52, 60)], 2.5 + Q, 5.62 + Q, .32, gn=.10, cut=2000); snd.melody([(69, 1), (72, 1), (76, 1), (74, .5), (72, .5), (71, 1), (69, 1), (76, 2)], 2.5 + Q, 5.6 + Q, .2, .08)
X(slide(.6, 90, 160), 2.6, .16, .3); X(roar(.7, 52, .8), 2.9, .4, .3); X(whoosh(.28), 3.34, .8, .1); X(whoosh(.2), 3.42, .4, -.3); boom2(3.55, 1.25); clang2(3.56, .4, 0, 38); [X(knock(.1), 3.75 + i * .09 + R.uniform(0, .04), .22 - .02 * i, R.uniform(-.6, .6)) for i in range(8)]; X(step(.1, 1.), 4.22, .8, -.1); clang2(4.22, .25, -.1, 57)
[(clang2(4.52 + i * .125, .16, 0, 64 + i), X(step(.08, 1.), 4.52 + i * .125, .5)) for i in range(5)]; X(roar(.5, 66, 1.), 4.95, .35, .2); X(whoosh(.5), 5.1, .7); X(step(.1, 1.), 5.12, .7)
M(choir([m2f(57), m2f(64), m2f(69), m2f(72)], 1.2), 5.62, .30) if 'choir' in globals() else None; X(shimmer(1.1), 5.65, .25); X(riser(1.1), 5.68, .30); X(revswell(1.0), 5.76, .3); X(heartbeat(), 5.9, .6); X(heartbeat(), 6.35, .7)
X(whoosh(.22), 6.72, 1.0); shing2(6.8, .7, 0, 93); boom2(6.875, 1.5); clang2(6.88, .5, 0, 45); X(crackfx(), 6.9, .7); X(impact(1.2, 60, 20), 7.04, .6); X(step(.12, 1.), 7.18, .6); X(rustle(.5), 7.5, .35, -.1); X(step(.1, 1.), 7.5, .6)

X, M = _X, _M
i, j = int((6.70 + Q) * SR), int((6.745 + Q) * SR); snd.mus[i:j] *= .1
TB = ate('lights out') + .10; [X(bell(m2f(103 + i), .3), TB - .8 + i * .13, .05) for i in range(5)]; X(revswell(.75), TB - .74, .35)
boom(TB, 1.35); X(glass(1.2), TB + .02, .4); fwoosh(TB, 1.0, 1.0); [clang(TB + .08 + i * .11 + R.uniform(0, .05), .26 - .025 * i, R.uniform(-.6, .6), 44 + 3 * i) for i in range(7)]; M(stinger((33, 45, 52, 57), 1.7), TB, .4); [M(brass(m2f(q), 1.3), TB, g) for q, g in ((57, .14), (64, .11), (69, .11))]
clang(TB + .62, .4, .2, 55); clang(TB + .96, .25, .3, 58); clang(TB + 1.18, .12, .35, 60)
# ---- a blue town
z = S['s33']; snd.drums(z, S['s34'] - .04, .235, .26); snd.chords([(57, 60, 64), (60, 64, 67), (55, 59, 62), (57, 60, 64)], z, S['s34'] - .04, .235, gn=.095, cut=2600); snd.melody([(76, .5), (79, .5), (81, 1), (79, .5), (76, .5), (74, 1), (76, 2)], z, S['s34'] - .06, .235, .10); X(cheer(1.9), z + .05, .34); [(fwoosh(z + .1 + .16 * i, .3, .4, (-.3, .3)[i % 2]), M(bell(m2f(76 + 4 * i), .6), z + .1 + .16 * i, .12)) for i in range(4)]; A(crackle(4.5, 20), z, .16)
z = S['s34']; tiptoe(z, S['s36'] - .06, .27, 60, .8); L = at('light', 1); X(scratch(.16), z, .10); fwoosh(L + .02, .35, .5, .2); X(shimmer(.7), L + .03, .16, .2); M(marimba(m2f(84)), L + .03, .14); M(marimba(m2f(88)), L + .14, .14)
# ---- the loop: wind, the lamps, the lantern
z = S['s36']; a = at('remember') + .1; A(bf(noise(1.75), 'band', [200, 900]) * np.linspace(.2, 1, int(1.75 * SR)), z, .34); [(X(knock(.08), a + .11 * i, .45), X(buzz(.08), a + .11 * i, .08)) for i in range(4)]; X(sweep(.5, 1300, 80, lambda u: 1 - u), a + .3, .2); g = TOTAL - .42; X(sweep(.3, 200, 3000, lambda u: np.sin(np.pi * u)), g, .5); X(growl(.5, 46), g + .05, .5); M(pad([m2f(33), m2f(40), m2f(46)], .6, 600, .05, .02), g - .1, .2)
for nm, a_, b_ in SHL:
    if a_ > .1 and nm not in ('s09', 's12', 's21', 's25', 'fC', 'fD', 'fE', 'fF', 'fG'): X(whoosh(.2), a_ - .09, .07, R.uniform(-.4, .4))
# ---------------------------------------------------------------- voices
def load(p):
    sr, x = wavfile.read(p); x = x.astype(np.float32); x = x / 32768 if np.abs(x).max() > 2 else x
    x = x if x.ndim == 1 else x.mean(1)
    if sr != SR: from scipy.signal import resample_poly; q = math.gcd(sr, SR); x = resample_poly(x, SR // q, sr // q).astype(np.float32)
    return x
v = np.zeros(NS, np.float32)
if os.path.exists('voice.wav'):
    x = load('voice.wav'); v[:min(NS, len(x))] += x[:NS]
    v = bf(v, 'high', 75, 2)
e = np.abs(v); up, dn = np.exp(-1 / (.008 * SR)), np.exp(-1 / (.22 * SR))
from scipy.signal import lfilter
pk = np.maximum.reduceat(e, np.arange(0, NS, 48)); s_ = 0.; en = np.zeros(len(pk), np.float32); u48, d48 = up ** 48, dn ** 48
for i_, x_ in enumerate(pk): c_ = u48 if x_ > s_ else d48; s_ = c_ * s_ + (1 - c_) * x_; en[i_] = s_
envv = np.interp(np.arange(NS), np.arange(len(en)) * 48, en).astype(np.float32); ref = np.percentile(envv[envv > 1e-4], 60) if (envv > 1e-4).any() else 1.; envv = np.clip(envv / ref, 0, 1)
mdk = (1 - .68 * envv)[:, None]; sdk = (1 - .5 * envv)[:, None]; vp = v / (np.abs(v).max() + 1e-9) * .9
act_ = envv > .4; GB = float(os.environ.get('BED', '.85')); BED = (snd.mus * mdk * .62 + snd.sfx * sdk * .66 + snd.amb * sdk * .5) * GB
TG = {'s01': 12., 'fG': 13., 's06': 7.5, 's07': 7.5, 's15': 7.5, 's17': 7.5, 's24': 7.5, 's26': 7.5, 's09': 11., 's21': 11., 's25': 11.}; G_ = np.ones(NS, np.float32)
for nm, a, b_ in SHL:
    i, j = int(a * SR), int(b_ * SR); w = act_[i:j]
    if not w.any(): continue
    r = 20 * np.log10(np.sqrt((vp[i:j][w] ** 2).mean()) / np.sqrt((BED[i:j][w] ** 2).mean() + 1e-9)); t_ = TG.get(nm, 9.)
    if r < t_: G_[i:j] = 10 ** ((r - t_) / 20)
_k = int(.05 * SR); G_ = np.convolve(np.pad(G_, _k, 'edge'), np.ones(2 * _k + 1, np.float32) / (2 * _k + 1), 'valid')[:NS]; es = np.clip(envv * 1.6, 0, 1); BED = BED * (1 - (1 - G_) * es)[:, None]
mix = BED + np.stack([vp, vp], 1); fo = int(.03 * SR); mix[-fo:] *= np.linspace(1, .0, fo)[:, None]
mix = np.tanh(mix * 1.05) / np.tanh(1.05); mix = mix / np.abs(mix).max() * .94; wavfile.write('mix.wav', SR, (mix * 32767).astype(np.int16))
act = envv > .4
if act.any(): print('voice over bed %.1f dB' % (20 * np.log10(np.sqrt((vp[act] ** 2).mean()) / np.sqrt((BED[act] ** 2).mean() + 1e-9))), 'dur', round(NS / SR, 2))
for nm, a, b_ in SHL:
    i, j = int(a * SR), int(b_ * SR); w = act[i:j]
    if w.any(): r = 20 * np.log10(np.sqrt((vp[i:j][w] ** 2).mean()) / np.sqrt((BED[i:j][w] ** 2).mean() + 1e-9)); print(nm, '%.1f' % r, end='  ')
print()
