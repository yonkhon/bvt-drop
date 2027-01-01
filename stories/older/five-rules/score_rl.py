"""Sound for 'Five crazy rules': voice + music + effects -> mix.wav (48 kHz stereo). The hummed tune (MOT) is ours: Jake hums it in major, his shadow in minor."""
import os, sys, math, json, numpy as np
sys.argv = ['score_rl.py', 'x']
import film_rl as F, words_rl as WT, story, snd
from words_rl import at, ate
from snd import *
from scipy.io import wavfile
TOTAL = WT.TOTAL; snd.init(TOTAL); NS = snd.NS; R = snd.R; HP = 0.
S = {s['name']: s['t0'] for s in F.SH}; E = {s['name']: s['t1'] for s in F.SH}; O = WT.CUT
M = lambda x, t, g=1., p=0.: snd.place(snd.mus, x, t, g, p)
X = lambda x, t, g=1., p=0.: snd.place(snd.sfx, x, t, g, p)
A = lambda x, t, g=1., p=0.: snd.place(snd.amb, x, t, g, p)
MOT = [(0, 1.), (4, 1.), (2, .5), (-1, .5), (0, 1.5), (-5, 1.)]; MOTM = [(0, 1.), (3, 1.), (2, .5), (-1, .5), (0, 1.5), (-5, 1.)]
def humv(notes, root, beat, bright=1., vib=.012, breath=.02):
    """a closed-mouth hum: glides between notes, soft formants, a little breath"""
    d = sum(b for _, b in notes) * beat; t = tt(d); f = np.zeros(len(t), np.float32); a = np.zeros(len(t), np.float32); p = 0.; prev = notes[0][0]
    for n, b in notes:
        i, j = int(p * SR), min(len(t), int((p + b * beat) * SR)); u = np.arange(j - i) / SR; g = np.clip(u / .07, 0, 1); f[i:j] = prev + (n - prev) * g * g * (3 - 2 * g); a[i:j] = .55 + .45 * np.minimum(1, u / .06) * np.minimum(1, (b * beat - u) / .08); prev = n; p += b * beat
    fr = m2f(root + f) * (1 + vib * np.sin(2 * np.pi * 5.2 * t) * np.clip(t * 2, 0, 1)); ph = 2 * np.pi * np.cumsum(fr) / SR; x = np.zeros(len(t), np.float32)
    for k, g in ((1, 1.), (2, .55 * bright), (3, .28 * bright), (4, .13 * bright), (5, .06 * bright)): x += g * np.sin(ph * k + k * .3)
    x = x * a + breath * bf(noise(d), 'band', [300, 1500])[:len(t)]; return (x * env(len(t), .05, .15) * .4).astype(np.float32)
def verb(x, d=1.1, g=.35):
    n = int(d * SR); ir = R.normal(0, 1, n).astype(np.float32) * np.exp(-np.arange(n) / SR * (5 / d)); ir = bf(ir, 'low', 2500); ir /= np.sqrt((ir ** 2).sum()); from scipy.signal import fftconvolve
    w = fftconvolve(x, ir).astype(np.float32); y = np.zeros(len(w), np.float32); y[:len(x)] = x; return y + g * w
def pizz(m, d=.35): return pluck(m2f(m), d)
def sneaky(t0, t1, beat, bassline, mel=None, g=1., root=57):
    """tiptoe pizzicato bed: bass on the beat, offbeat plucks, the tune on marimba"""
    k = 0; t = t0
    while t < t1 - .05:
        r = bassline[(k // 4) % len(bassline)]; M(bass(m2f(r + (0, 7)[(k // 2) % 2]), .3), t, .2 * g) if k % 2 == 0 else None
        if k % 2: M(pizz(r + 24 + (0, 3)[(k // 2) % 2]), t, .13 * g, -.25); M(pizz(r + 31), t, .1 * g, .25)
        M(hat(), t + beat / 2, .05 * g, .3) if k % 4 != 3 else M(clap(), t, .05 * g, .2); t += beat; k += 1
    if mel:
        t = t0; i = 0
        while t < t1 - .1: n, b = mel[i % len(mel)]; M(marimba(m2f(root + 12 + n)), t, .13 * g, .1); t += b * beat; i += 1
B0 = .30
# ---- hook: the scream, the pool, the shoes
X(scream(1.0, 5), 0., .42, .15); X(whoosh(.5), 0., .3); X(gasp(.6), .02, .35, -.3)
for k in range(16): X(step(.09, 1.), .02 + k * .085, .26 * (1 - k / 20), R.uniform(-.7, .7))
M(stinger((33, 40, 45), 1.2), 0., .2); X(slide(1.35, 620, 120), .25, .16); X(roar(1.2, 58, .5), .35, .16); X(pop(500), 1.72, .5); X(impact(.8, 90, 34), 1.72, .4); X(knock(.14), 2.02, .4); X(knock(.12), 2.14, .3); X(boing(.3), 1.78, .1)
sneaky(.6, S['s04'] - .05, B0, [33, 33, 36, 32], MOTM, .8)
X(whoosh(.3), S['s02'] - .1, .25); X(impact(.7, 130, 50), S['s02'] + .02, .3)
c = at('gone') - .22; X(whoosh(.3), c - .4, .2); X(knock(.14), c, .45); X(knock(.12), c + .07, .3); X(pop(700), c, .25)
# ---- rule cards: stamp
for nm in ('s04', 's12', 's16', 's21', 's27'): X(impact(.6, 150, 60), S[nm] + .05, .42); X(knock(.16), S[nm] + .05, .5); M(stinger((45, 52, 57), .5), S[nm] + .04, .1)
# ---- rule 1
sneaky(S['s04'], S['s05'] - .04, B0, [33, 33], None, .9); c = S['s04'] + .95; X(gasp(.4), c + .05, .45); X(whoosh(.3), c + .42, .35); X(gasp(.35), c + .85, .35, .2); X(whoosh(.3), c + 1.2, .3); X(boing(.3), c, .12)
snd.drums(S['s05'], S['s09'] - .05, .2, .22); snd.chords([(57, 60, 64), (53, 57, 60), (55, 59, 62), (52, 56, 59)], S['s05'], S['s09'] - .05, .2, gn=.07, cut=2200)
k = 0; t = S['s05']
while t < S['s09'] - .1: n, b = MOTM[k % 6]; M(brass(m2f(69 + n), b * .2), t, .06); t += b * .2; k += 1
for q in np.arange(S['s05'], S['s09'] - .1, .062): X(step(.08, .9), q, .15, R.uniform(-.7, .7))
X(scream(1.1, 8), S['s05'] + .05, .26, -.2); X(cheer(.9), S['s06'], .12); [X(bell(m2f(96), .25), S['s06'] + .1 + .2 * i, .06, .3) for i in range(4)]
X(sweep(1.75, 300, 2600, lambda u: .5 + .5 * u) * 1.2, S['s07'], .3); X(roar(1.7, 70, 1.), S['s07'], .2); X(horn(.4, (523., 659., 784.)), S['s07'] + .9, .12, .2); X(cheer(.8), S['s07'] + .7, .15)
for i in range(7): X(knock(.12), S['s08'] + .15 + i * .26, .26, -.3); X(rustle(.2), S['s08'] + .1 + i * .26, .16, -.3)
X(boing(.35), S['s08'] + .5, .14)
# Jake strolls
c = S['s09']; X(scratch(.35), c - .06, .22); song([(72, .5), (76, .5), (74, .25), (71, .25), (72, .75), (67, .5), (0, .25)], [48, 45, 41, 43], c, S['s11'] - .02, .27, gn=.1)
X(snd.whoosh(.3), c + .25, .12, -.5); X(whoosh(.3), c + .7, .12, .5); X(pop(1100), c + .04, .25); [X(slide(.14, 900, 500), S['s10'] + .3 + i * .5, .05, .4) for i in range(4)]; c = at('last', 1); X(pop(800), c, .35); X(tromb(m2f(50), .3), c + .04, .09)
M(pad([m2f(38), m2f(44), m2f(50)], S['s12'] - S['s11'], 700, .4, .15), S['s11'], .17); X(revswell(.5), S['s11'] + .2, .14); A(verb(humv(MOTM[:3], 33, .32, 1.4), .8, .5), S['s11'] + .5, .3); X(slide(.25, 900, 300), S['s11'] + 1.5, .08)
# ---- rule 2: the humming
sneaky(S['s12'] + .1, at('humming') - .1, B0, [33], None, .7); c = at('humming') - .06
for i in range(8): X(step(.1, .8), S['s12'] + .1 + i * .24, .14, .1)
A(verb(humv(MOT, 57, .36, .9), .7, .3), c, .5, -.5); X(scratch(.25), c, .16); X(gasp(.4), c + .1, .35); M(pad([m2f(45), m2f(51)], S['s14'] - c, 900, .1, .1), c, .12)
for i in range(4): X(heartbeat(), S['s13'] - .15 + i * .42, .4)
c = S['s14']; song([(72, .5), (76, .5), (74, .25), (71, .25), (72, .75), (67, .5), (0, .25)], [48, 45, 41, 43], c, S['s15'] + 1.55, .25, gn=.1); A(humv(MOT + MOT, 57, .25, 1.), c + .02, .62, 0.)
c = at('say hi'); X(pop(1200), S['s15'] + .14, .3); X(tromb(m2f(55), .24), c + .15, .1); X(tromb(m2f(52), .4), c + .38, .11)
# ---- rule 3: nine o'clock
c = at('nine') + .1
for i in range(5): X(click() * 3, S['s16'] + .1 + i * .22, .25)
for i in range(3): X(bell(m2f(45), 2.2), c + i * .55, .34 - .06 * i); X(bell(m2f(57), 1.6), c + i * .55, .14)
sneaky(S['s16'] + .3, S['s18'], B0, [32, 33], None, .6); z = S['s17']; X(scream(.5, 6), z, .2); [X(step(.09, 1.), z + i * .06, .22) for i in range(7)]; X(impact(.8, 120, 40), z + .42, .6); X(knock(.2), z + .42, .7)
def clank(t, g=.4, p=0.): X(bell(m2f(R.integers(86, 98)), .22), t, g * .35, p); X(knock(.09), t, g, p); X(click() * 3, t + .03, g * .5, p)
for i in range(4): clank(z + .5 + i * .1, .34)
for i in range(11): clank(F.LK0 + .1 + i * .115, .42, (-.3, .3)[i % 2]); M(pizz(57 + i, .2), F.LK0 + .1 + i * .115, .15)
M(stinger((40, 47, 52), 1.), S['s19'] + .02, .13); X(whoosh(.5), S['s19'], .2); [X(bell(m2f(100 + i % 3), .15), S['s19'] + .5 + i * .07, .05, .4) for i in range(6)]
M(pad([m2f(57), m2f(60), m2f(64)], S['s21'] - S['s20'], 1300, .2, .2), S['s20'], .07); X(pop(1200), S['s20'] + .07, .28); c = S['s20'] + .95; X(impact(1., 95, 30), c, .7); X(knock(.2), c, .7); X(gasp(.4), c + .1, .45); [clank(c + .06 * i, .2) for i in range(4)]
# ---- rule 4: the moon
z = S['s21']; A(sum(humv([(0, 3.), (5, 2.), (3, 3.)], r, .32, 1.2, .02)[:int(2.4 * SR)] for r in (57, 57.12)), z + .15, .1); snd.drums(z + .1, S['s22'], .22, .2); snd.chords([(45, 48, 52), (44, 47, 52)], z + .1, S['s22'], .22, gn=.07, cut=1700)
for i in range(12): X(step(.09, 1.), z + .05 + i * .16, .22, R.uniform(-.6, .6)); X(whoosh(.18), z + .5 + i * .17, .14); X(pop(520 - 12 * i), z + .62 + i * .17, .16)
X(impact(.9, 90, 32), S['s22'] - .06, .5); X(bell(m2f(40), 1.4), S['s22'] - .06, .2); X(hiss(.45), S['s22'] + .16, .24); X(pop(1200), S['s22'] + .14, .2); [X(heartbeat(), S['s22'] + .1 + i * .5, .35) for i in range(2)]
c = S['s23']; X(knock(.14), c + .12, .3); X(pop(1100), c + .17, .25); A((bf(noise(1.7), 'band', [3800, 4600]) * (np.sin(2 * np.pi * 11 * tt(1.7)) > .3) * .3).astype(np.float32), c, .12)
for j, (n, t_) in enumerate(((72, 0.), (76, .3), (74, .6), (71, .75), (72, .9), (67, 1.35))): M(piano(m2f(n), 1.3), c + t_, .16)
M(pad([m2f(48), m2f(55)], S['s24'] - c, 900, .3, .3), c, .08)
z = S['s24']; X(snore(1.1), z + .1, .2, -.3); M(pad([m2f(38), m2f(44), m2f(50)], S['s25'] - z + .1, 800, .6, .1), z + .2, .18); A(verb(humv(MOTM[:4], 33, .3, 1.5), .9, .5), z + .85, .34); X(revswell(.9), S['s25'] - .9, .2)
z = S['s25']; X(scratch(.3), z + .22, .25); X(scream(.7, 3), z + .3, .3); X(boing(.4), z + .3, .16); X(impact(.7, 140, 50), z + .28, .35); X(pop(1200), z + .77, .25); A(bf(noise(3.2), 'band', [300, 900]) * .3, z, .2); snd.drums(z + .35, S['s27'] - .05, .25, .16); song([(76, .5), (79, .5), (77, .5), (74, .5), (76, .5), (71, .5)], [48, 43], z + .35, S['s27'] - .05, .25, gn=.09)
z = S['s26']; X(boing(.5), z + .02, .2); X(scream(1.0, 4), z + .1, .24); [X(click() * 3, z + .15 + i * .25, .25) for i in range(5)]; X(slide(.3, 500, 900), z + .5, .06)
# ---- rule 5
z = S['s27']; sneaky(z + .1, S['s29'] - .05, B0, [33, 32], MOTM, .7); X(whoosh(.4), z - .05, .2); c = at('boarded'); X(knock(.18), c, .5); X(knock(.18), c + .17, .5); X(knock(.18), c + .34, .5)
z = S['s28']; X(pop(1200), z + .04, .25); [(X(whoosh(.35), z + q, .24, p), X(scream(.3, 5), z + q, .1, p)) for q, p in ((.35, .2), (.85, .4), (1.3, .6))]; [X(step(.08, .9), z + .4 + i * .075, .18, .4) for i in range(16)]
# ---- Rico
z = S['s29']; M(pad([m2f(38), m2f(45), m2f(50), m2f(53)], S['s31'] - z, 800, .3, .1), z, .17); sneaky(z, S['s30'] - .05, .34, [38, 36], None, .55); [X(step(.1, .7), z + .15 + i * .3, .2, -.4) for i in range(5)]; X(pop(1000), at('rico'), .2); X(pop(800), at('last in', 1), .35); A(verb(humv(MOT[:5], 57, .3, .9), .6, .3), z + 1.4, .4, -.4)
z = S['s30']; X(impact(1.5, 75, 24), z + .1, .5); M(stinger((38, 44, 50), 1.4), z + .08, .24); X(revswell(.6), z - .5, .16); A(verb(humv(MOTM[:4], 33, .26, 1.6), .9, .6), z + .2, .42); X(gasp(.4), z + .25, .3)
z = S['s31']; A(bf(noise(2.4), 'band', [200, 700]) * .5, z, .3); [X(slide(.3, 340 + 30 * (i % 2), 420), z + .2 + i * .75, .05, .2) for i in range(3)]; [M(piano(m2f(n), 1.4), z + t_, .15) for n, t_ in ((69, .05), (72, .5), (71, .95), (68, 1.2), (69, 1.45))]; M(pad([m2f(45), m2f(52)], S['s32'] - z, 700, .2, .2), z, .1)
# ---- the hero decides
z = S['s32']; X(whoosh(.25), z + .02, .3); X(impact(.9, 140, 45), z + .22, .6); X(clap(), z + .22, .5); snd.drums(z + .22, S['s35'] - .02, .26, .3); snd.chords([(45, 52, 57), (41, 48, 57), (43, 50, 59), (45, 52, 60)], z + .22, S['s35'] - .02, .26, gn=.08, cut=2000)
snd.melody([(69, 1), (72, 1), (71, .5), (68, .5), (69, 1.5), (76, 1.5)], z + .3, S['s35'] - .05, .26, .09)
c = E['s33'] - .75; X(knock(.2), c, .6); X(impact(.6, 130, 50), c, .3); X(whoosh(.35), S['s34'], .35); X(shimmer(1.2), S['s34'] + .1, .14); X(click() * 4, S['s34'] + .15, .4)
# ---- midnight
z = S['s35']; X(sweep(.4, 2500, 150, lambda u: 1 - u), z - .02, .2); sneaky(z, S['s36'] - .02, .32, [33], MOTM, .6); [X(rustle(.25), z + .1 + i * .33, .2, .1) for i in range(5)]; [X(bell(m2f(45), 1.8), z + .02 + i * .6, .13) for i in range(3)]
c = at('ripped') + .06
for i, q in enumerate((0., .2, .42)): X(crackfx(), c + q, .55, (-.3, .3, 0)[i]); X(knock(.2), c + q, .5); X(whoosh(.35), c + q + .05, .35, (-.4, .4, 0)[i])
X(slide(.3, 260, 420), c - .28, .1); X(impact(.8, 110, 38), c, .35)
z = S['s37']; X(click() * 4, z + .05, .5); M(pad([m2f(33), m2f(39)], S['s39'] - z, 500, .8, .05), z, .2)
for i in range(int((S['s39'] - z) / .62)): X(heartbeat(), z + .1 + i * .62, .42 + .03 * i)
for nm in ('s38', 's38b', 's38c'): X(impact(1.0, 72, 26), S[nm] + .06, .42); M(pizz(33, .8), S[nm] + .05, .3)
c = S['s38c'] + .3; X(impact(1.8, 80, 22), c, .42); M(stinger((33, 39, 45, 51), 1.3), c, .2)
# ---- silence. the windows go dark one by one
for t_ in (.52, .66, .8, .92): X(click() * 5, S['s39'] + t_, .6, R.uniform(-.4, .4)); X(knock(.08), S['s39'] + t_, .2)
z = S['s40']; A(rumble(S['s42'] - z), z, .16); M(pad([m2f(33), m2f(34)], S['s42'] - z, 420, .8, .1), z, .13); [X(heartbeat(), z + .1 + i * .7, .4) for i in range(3)]; X(revswell(1.0), S['s41'] + .1, .15)
h = WT.MK['hum'][0] - .12; A(verb(humv(MOTM, 57, .30, 1.3, .02, .03), 1.6, .6), h, .40, .1); A(verb(humv(MOTM, 56.8, .30, 1.0, .03), 1.6, .8), h + .02, .22, .4); A(verb(humv(MOTM, 45, .30, 1.6, .02), 1.6, .6), h, .36, -.2); A(verb(humv(MOTM, 33, .30, 1.8, .02), 1.4, .5), h, .16, 0.)
X(impact(1.4, 70, 24), S['s41'] + .97, .4)
z = S['s42']; [X(heartbeat(), z + .05 + i * .5, .55) for i in range(8)]; [X(buzz(.05), z + q, .08) for q in (.3, .36, .9, 1.3)]; M(pad([m2f(33), m2f(39), m2f(40)], S['s43'] + 1.9 - z, 600, .3, .05), z, .17); X(riser(1.8), F.TURN - .6, .24); A(verb(humv(MOTM[:4], 57, .4, 1.2, .02), 1.4, .7), S['s43'] - .2, .22); A(verb(humv(MOTM[:4], 45, .4, 1.5, .02), 1.4, .7), S['s43'] - .2, .3)
c = ate('i turned around') + .04; X(roar(.75, 60, 1.6), c, .8); X(impact(1.6, 90, 20), c, .85); X(scream(.45, 9), c + .05, .32); M(stinger((33, 34, 39, 45), .9), c, .5); CUTB = c + .46
# every bubble pops, every cut breathes
for s_ in F.SH:
    if s_['t0'] > .1 and s_['name'] not in ('s39', 's40', 's42', 's43'): X(whoosh(.2), s_['t0'] - .09, .07, R.uniform(-.4, .4))
for b_ in (snd.mus, snd.sfx, snd.amb): i, j = int(CUTB * SR), int((O - .02) * SR); b_[i:j] *= .0
X(impact(1.6, 60, 20) * 1., CUTB - .02, .0)
for b_ in (snd.mus, snd.amb): i, j = int((S['s39'] + .02) * SR), int((S['s40'] - .02) * SR); b_[i:j] *= np.linspace(.25, .0, j - i)[:, None]
# ---- outro jingle (music only)
song(snd.MAIN, snd.CH, O, TOTAL - .05, .19, gn=.12); X(whoosh(.3), O - .05, .15); X(pop(1100), O + .08, .25); X(pop(1300), O + .28, .22); X(pop(900), O + .55, .2)
ck = O + story.OUTRO_CLICK; X(click(), ck - .02, .35); [X(pop(1500 + 160 * k), ck + .02 + k * .025, .05, R.uniform(-.6, .6)) for k in range(12)]; [X(bell(m2f(m), .5), ck + .12 + k * .1, .1, .4) for k, m in enumerate((88, 91, 88))]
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
TG = {'s01': 7.5, 's05': 7.5, 's07': 7.5, 's21': 8., 's25': 8., 's43': 9., 's38c': 7.}; G_ = np.ones(NS, np.float32)
for nm, a, b_ in [(s_['name'], s_['t0'], s_['t1']) for s_ in F.SH]:
    i, j = int(a * SR), int(b_ * SR); w = act_[i:j]
    if not w.any(): continue
    r = 20 * np.log10(np.sqrt((vp[i:j][w] ** 2).mean()) / np.sqrt((BED[i:j][w] ** 2).mean() + 1e-9)); t_ = TG.get(nm, 9.)
    if r < t_: G_[i:j] = 10 ** ((r - t_) / 20)
_k = int(.05 * SR); G_ = np.convolve(np.pad(G_, _k, 'edge'), np.ones(2 * _k + 1, np.float32) / (2 * _k + 1), 'valid')[:NS]; es = np.clip(envv * 1.6, 0, 1); BED = BED * (1 - (1 - G_) * es)[:, None]
mix = BED + np.stack([vp, vp], 1); fo = int(.18 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
mix = np.tanh(mix * 1.05) / np.tanh(1.05); mix = mix / np.abs(mix).max() * .94; wavfile.write('mix.wav', SR, (mix * 32767).astype(np.int16))
act = envv > .4
if act.any(): print('voice over bed %.1f dB' % (20 * np.log10(np.sqrt((vp[act] ** 2).mean()) / np.sqrt((BED[act] ** 2).mean() + 1e-9))), 'dur', round(NS / SR, 2))
for nm, a, b_ in [(s_['name'], s_['t0'], s_['t1']) for s_ in F.SH]:
    i, j = int(a * SR), int(b_ * SR); w = act[i:j]
    if w.any(): r = 20 * np.log10(np.sqrt((vp[i:j][w] ** 2).mean()) / np.sqrt((BED[i:j][w] ** 2).mean() + 1e-9)); print(nm, '%.1f' % r, end='  ')
print()
