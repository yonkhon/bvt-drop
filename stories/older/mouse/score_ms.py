"""Sound for 'Mouse': voice + music + effects -> mix.wav (48 kHz stereo). A tiptoe bed; everything stops when Jake stomps; the bell is the lead instrument."""
import os, sys, math, json, numpy as np
sys.argv = ['score_ms.py', 'x']
import film_ms as F, words_ms as WT, story, snd
from words_ms import at, ate
from snd import *
from scipy.io import wavfile
TOTAL = WT.TOTAL; snd.init(TOTAL); NS = snd.NS; R = snd.R; HP = 0.
S = {s['name']: s['t0'] for s in F.SH}; E = {s['name']: s['t1'] for s in F.SH}; O = WT.CUT
M = lambda x, t, g=1., p=0.: snd.place(snd.mus, x, t, g, p)
X = lambda x, t, g=1., p=0.: snd.place(snd.sfx, x, t, g, p)
A = lambda x, t, g=1., p=0.: snd.place(snd.amb, x, t, g, p)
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
B0 = .29
def dingx(t, g=.5, p=0., m=69, d=2.2):
    """the town bell"""
    X(bell(m2f(m), d), t, g, p); X(bell(m2f(m - 12), d * 1.2), t, g * .55, p); X(bell(m2f(m + 7.1), d * .6), t, g * .3, p); X(knock(.06), t, g * .5, p)
def boomx(t, g=.8, p=0.): X(impact(1.1, 105, 30), t, g, p); X(taiko(), t, g * .55, p); X(crackfx(), t + .02, g * .4, p); X(impact(.4, 60, 25), t + .1, g * .3, p)
def growl(d=1.4, f=52): return roar(d, f, .6)
def tiptoe(t0, t1, beat, root=57, g=1.): sneaky(t0, t1, beat, [root - 24, root - 24, root - 21, root - 25], MEL, g, root)
MEL = [(0, 1.), (3, .5), (2, .5), (0, .5), (-2, .5), (0, 1.), (7, .5), (6, .5), (3, 1.), (0, 2.)]
bl = at('boom', 0), at('boom', 1), at('boom', 2)
# ---- hook: everybody is frozen, the ear is listening
dingx(0., .30); A(verb(growl(1.7, 48), 1., .4), 0., .34); X(gasp(.5), .02, .4, -.3); X(gasp(.45), .08, .3, .4); dingx(at('bell rings') - .02, .34, .2); [X(heartbeat(), .55 + i * .6, .34) for i in range(2)]; tiptoe(.3, S['s05'] - .06, B0, 57, .85)
z = S['s02']; X(whoosh(.2), z, .2); X(scratch(.2), z, .16); [X(bf(noise(.05), 'band', [2500, 7000]) * 1., z + .05 + i * .07, .16, .3) for i in range(4)]; X(snd.pop(1500), z + .32, .3); [X(slide(.06, 2600 + 300 * (i % 2), 3300), z + .55 + i * .16, .09, .2) for i in range(4)]; X(slide(.5, 500, 420), z + .3, .06, -.2)
z = S['s03']; A(rumble(S['s04'] - z + .1), z, .5); X(growl(1.4, 44), z + .1, .28); [X(crackfx(), z + .12 + i * .26, .2 + .04 * i, R.uniform(-.4, .4)) for i in range(5)]
z = S['s04']; X(impact(.7, 110, 40), z + .06, .5); X(crackfx(), z + .06, .35); X(boing(.3), z + .2, .14); X(slide(.3, 300, 700), z + .1, .08); X(step(.09, .8), z + .82, .5); X(gasp(.35), z + .95, .25); [X(slide(.12, 900, 1300), z + .3 + i * .28, .05, .4) for i in range(4)]
# ---- the strong are loud
z = S['s05']; snd.drums(z, S['s09'] - .02, .24, .26); snd.chords([(57, 60, 64), (53, 57, 60), (55, 59, 62), (52, 56, 59)], z, S['s09'] - .02, .24, gn=.08, cut=2300); snd.melody([(69, 1), (72, 1), (76, 1), (74, .5), (72, .5), (71, 1), (69, 1), (68, 2)], z, S['s09'] - .04, .24, .08)
X(whoosh(.4), z, .25); X(cheer(1.3), z + .1, .2); [X(bell(m2f(88 + i * 3), .3), z + .3 + i * .12, .06, .3) for i in range(3)]
c = S['s06'] + .42; X(revswell(.4), c - .4, .16); boomx(c, 1.); X(scream(.5, 5), c + .1, .14)
[boomx(S['s07'] + i * .33, .62, (-.25, .25)[i % 2]) for i in range(4)]; [X(boing(.2), S['s07'] + .05 + i * .33, .08, .4) for i in range(3)]
z = S['s08']; [X(glass(1.0), z + .1 + .3 * .9 * i + r * .07, .34, (-.4, -.1, .2, .4)[i]) for i in range(4) for r in range(2)]; [boomx(z + i * .3, .42) for i in range(4)]
# ---- Jake: the music trips over and dies
z = S['s09']; X(scratch(.35), z - .03, .28); X(snd.pop(1100), z + .05, .2)
st = S['s10'] + .62; X(slide(.55, 350, 900), S['s10'] + .02, .10); X(whoosh(.4), S['s10'] + .3, .14)
A((bf(noise(1.2), 'band', [3900, 4700]) * (np.sin(2 * np.pi * 10 * tt(1.2)) > .35) * .3).astype(np.float32), st + .10, .22); X(snore(.9), st + .05, .13, .4); X(snd.pop(700), st + .32, .26); X(tromb(m2f(50), .22), st + .34, .07)
z = S['s11']; tiptoe(z, S['s16'] - .06, .27, 60, .85); X(snore(1.0), z + .1, .14, .2)
z = S['s12']; X(boing(.3), z + .28, .16); X(snd.pop(900), z + .28, .3); X(laugh(1.0, 6), z + .36, .28, .2); X(laugh(.9, 5), z + .42, .2, -.3); [X(slide(.07, 1500, 2300), z + .42 + i * .12, .12, .2) for i in range(2)]
z = S['s13']; X(snd.pop(1300), z + .43, .22); c = z + .5; X(scream(.7, 4), c, .34); X(boing(.4), c, .16); X(slide(.35, 400, 1500), c, .10); X(rustle(.5), c + .05, .22)
z = S['s14']; c = z + .24; X(scream(.6, 7), c, .3); X(whoosh(.4), c, .35); X(slide(.4, 300, 2400), c, .12); X(knock(.1), c + .35, .3); X(knock(.1), c + .42, .25)
z = S['s15']; X(snd.pop(1200), z + .1, .25); X(gasp(.4), z + .15, .25, .3); [X(knock(.05), z + i * .07, .14, .3) for i in range(8)]
# ---- last night
z = S['s16']; X(sweep(.4, 2500, 150, lambda u: 1 - u), z - .02, .22); M(pad([m2f(45), m2f(52), m2f(57)], S['s17'] + 1.0 - z, 900, .3, .3), z, .14); c = at('the bell rang') - .1
[dingx(c + i * .37, .5 - .05 * i, (-.1, .1)[i % 2]) for i in range(4)]
z = S['s17']; f_ = at('everybody froze') + .05; snd.drums(z, f_ - .05, .16, .2); [X(step(.08, .9), z + i * .07, .16, R.uniform(-.6, .6)) for i in range(int((f_ - z) / .07))]; X(scratch(.3), f_ - .02, .3); X(gasp(.4), f_ + .02, .4); [X(heartbeat(), f_ + .35 + i * .55, .4) for i in range(2)]
A((bf(noise(2.4), 'band', [3900, 4700]) * (np.sin(2 * np.pi * 9 * tt(2.4)) > .4) * .3).astype(np.float32), f_ + .1, .10)
def ringtone(t, n=2, g=.2, p=.2):
    for r in range(n):
        for i, m in enumerate((88, 91, 95, 91, 88, 91)): X(marimba(m2f(m), .2), t + r * .54 + i * .075, g, p); X(bell(m2f(m + 12), .1), t + r * .54 + i * .075, g * .25, p)
z = S['s18']; [X(heartbeat(), z + .1 + i * .5, .42) for i in range(3)]; c = at('phone'); X(buzz(.4), c, .16, .2); ringtone(c + .05, 1, .16)
z = S['s19']; ringtone(z, 2, .32, 0.); X(buzz(.35), z, .2); X(buzz(.35), z + .54, .2)
z = S['s19b']; X(whoosh(.18), z + .03, .4); X(gasp(.35), z + .16, .4); A(rumble(1.0), z + .05, .8); X(revswell(.6), z + .1, .2)
z = S['s20']; c = z + .12; boomx(c, 1.05); [X(crackfx(), c + .05 + i * .09, .5, R.uniform(-.5, .5)) for i in range(5)]; X(roar(1.6, 62, 1.5), c + .3, .8); X(scream(1.0, 6), c + .35, .28); M(stinger((33, 39, 45, 51), 1.6), c, .34); A(rumble(1.7), c, .5)
# ---- Rico, then the flick
z = S['s21']; snd.drums(z, S['s25'] - .1, .2, .3); snd.chords([(45, 52, 57), (41, 48, 57)], z, S['s25'] - .1, .2, gn=.09, cut=2200); [boomx(z + i * .27, .5, (-.2, .2)[i % 2]) for i in range(5)]
[boomx(b, 1.) for b in bl]; X(whoosh(.2), S['s23'], .4); X(growl(.6, 58), S['s23'] + .08, .4); X(growl(.9, 46), bl[2] + .3, .5)
c = S['s25'] + .12; X(whoosh(.25), c - .1, .5); X(impact(.7, 160, 50), c, .7); X(clap(), c, .6); X(slide(.75, 1500, 260), c + .02, .16); X(scream(.7, 3), c + .02, .3); X(bell(m2f(100), 1.0), c + .75, .22, .4); X(shimmer(.8), c + .75, .12, .4); X(tromb(m2f(48), .35), at('bad') + .55, .08)
# ---- the quiet one: almost nothing
z = S['s26']; A(rumble(S['s31'] - z), z, .10); [X(heartbeat(), z + .12 + i * .74, .34) for i in range(int((S['s31'] - z) / .74))]; A(verb(growl(1.6, 40), 1.2, .5), S['s27'] + .1, .22); A(verb(growl(1.5, 44), 1.2, .5), S['s28'] + .05, .28); X(snd.pop(1700), S['s28'] + .85, .10, -.3)
M(pad([m2f(45), m2f(52)], S['s29'] - z, 600, .8, .4), z, .08); X(slide(.2, 800, 1100), S['s29'] + .2, .05, .4); X(hiss(.45), S['s29'] + .86, .28)
z = S['s30']; song([(72, .5), (76, .5), (74, .25), (71, .25), (72, .75), (67, .5), (0, .25)], [48, 45], z + .02, S['s31'] - .04, .22, gn=.07, drums=False)
# ---- belling it
z = S['s31']; X(whoosh(.3), z + .05, .3); dingx(z + .28, .26, 0., 69, .7); snd.drums(z + .28, S['s34'] - .04, .25, .24); snd.chords([(45, 52, 57), (41, 48, 57), (43, 50, 59), (45, 52, 60)], z + .28, S['s34'] - .04, .25, gn=.08, cut=2000)
z = S['s32']; [X(rustle(.18), z + .15 + i * .2, .26, -.2) for i in range(4)]; c = at('tail'); X(impact(.5, 150, 60), c, .4); X(snd.pop(900), c, .35); X(shimmer(1.0), c + .02, .16); dingx(c + .04, .25, .1, 69, .8)
c = at('moves'); X(whoosh(.3), c, .3); X(growl(.6, 60), S['s33'] + .1, .3)
c = at('ding') - .01; dingx(c, .75, .1); X(gasp(.5), c + .12, .5); X(boing(.5), c + .1, .2); dingx(c + .48, .4, -.1); X(impact(.7, 90, 30), c + .52, .6)
z = S['s35']; snd.drums(z, S['s36'] - .04, .16, .3); song([(76, .5), (79, .5), (77, .5), (74, .5), (76, .5), (71, .5)], [48, 43], z, S['s36'] - .04, .2, gn=.1); [dingx(z + i * .24, .42 - .045 * i, (-.3, .3)[i % 2], 69 + (i % 2), .5) for i in range(7)]; [X(impact(.35, 90, 40), z + .12 + i * .24, .34 - .03 * i) for i in range(7)]; X(cheer(1.6), z + .05, .3); X(scream(.9, 9), z + .1, .12)
# ---- walking lessons
z = S['s36']; X(scratch(.2), z - .02, .12); tiptoe(z, S['s39'] + 1.15, .27, 60, 1.); X(slide(.2, 700, 500), z + .2, .06); [X(snd.pop(500), z + .1 + i * .52, .10) for i in range(6)]; X(tromb(m2f(55), .18), z + .4, .06)
X(snd.pop(1200), S['s37'] + .06, .2); X(knock(.06), S['s37'] + .5, .3, -.3); X(knock(.06), S['s37'] + .62, .3, -.3); X(shimmer(.8), S['s38'] + .1, .18); X(clap(), S['s38'] + .1, .2)
z = S['s39']; X(snd.pop(1100), z + .06, .2); X(snd.pop(1300), z + .16, .18); c = WT.CUT - .62; dingx(c - .03, .6, -.3); X(scratch(.2), c, .2); X(gasp(.4), c + .08, .4); boomx(c + .06, .7); [X(crackfx(), c + .1 + i * .09, .35) for i in range(4)]; A(verb(growl(1.0, 50), .8, .3), c + .15, .5)
for s_ in F.SH:
    if s_['t0'] > .1 and s_['name'] not in ('s10', 's26', 's27', 's28', 's29'): X(whoosh(.2), s_['t0'] - .09, .07, R.uniform(-.4, .4))
q0, q1 = st - .005, at('nothing')                    # the stomp: nothing at all
for b_ in (snd.mus, snd.sfx): i, j = int(q0 * SR), int((q0 + .28) * SR); b_[i:j] *= .0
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
TG = {'s01': 7.5, 's06': 7.5, 's07': 7.5, 's20': 7.5, 's21': 7.5, 's35': 7.5, 's26': 11., 's27': 11., 's28': 11., 's29': 11.}; G_ = np.ones(NS, np.float32)
for nm, a, b_ in [(s_['name'], s_['t0'], s_['t1']) for s_ in F.SH]:
    i, j = int(a * SR), int(b_ * SR); w = act_[i:j]
    if not w.any(): continue
    r = 20 * np.log10(np.sqrt((vp[i:j][w] ** 2).mean()) / np.sqrt((BED[i:j][w] ** 2).mean() + 1e-9)); t_ = TG.get(nm, 9.)
    if r < t_: G_[i:j] = 10 ** ((r - t_) / 20)
_k = int(.05 * SR); G_ = np.convolve(np.pad(G_, _k, 'edge'), np.ones(2 * _k + 1, np.float32) / (2 * _k + 1), 'valid')[:NS]; es = np.clip(envv * 1.6, 0, 1); BED = BED * (1 - (1 - G_) * es)[:, None]
mix = BED + np.stack([vp, vp], 1); fo = int(.03 * SR); mix[-fo:] *= np.linspace(1, .0, fo)[:, None]
mix = np.tanh(mix * 1.05) / np.tanh(1.05); mix = mix / np.abs(mix).max() * .94; wavfile.write('mix.wav', SR, (mix * 32767).astype(np.int16))
act = envv > .4
if act.any(): print('voice over bed %.1f dB' % (20 * np.log10(np.sqrt((vp[act] ** 2).mean()) / np.sqrt((BED[act] ** 2).mean() + 1e-9))), 'dur', round(NS / SR, 2))
for nm, a, b_ in [(s_['name'], s_['t0'], s_['t1']) for s_ in F.SH]:
    i, j = int(a * SR), int(b_ * SR); w = act[i:j]
    if w.any(): r = 20 * np.log10(np.sqrt((vp[i:j][w] ** 2).mean()) / np.sqrt((BED[i:j][w] ** 2).mean() + 1e-9)); print(nm, '%.1f' % r, end='  ')
print()
