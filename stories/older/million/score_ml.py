"""Sound for 'Saving a life pays one million dollars': voice + side line + music + effects -> mix.wav (48 kHz stereo)."""
import os, sys, math, json, numpy as np
sys.argv = ['score_ml.py', 'x']
import film_ml as F, words_ml as WT, story, snd
from words_ml import at, ate
from snd import *
TOTAL = WT.TOTAL; snd.init(TOTAL); NS = snd.NS; R = snd.R
S = {s['name']: s['t0'] for s in F.SH}; E = {s['name']: s['t1'] for s in F.SH}; O = WT.CUT
M = lambda x, t, g=1., p=0.: snd.place(snd.mus, x, t, g, p)
X = lambda x, t, g=1., p=0.: snd.place(snd.sfx, x, t, g, p)
A = lambda x, t, g=1., p=0.: snd.place(snd.amb, x, t, g, p)
def pulse(t0, t1, beat, root, g=.13, tick=True):
    k = 0; t = t0
    while t < t1 - .05:
        M(bass(m2f(root + (0, 0, 3, 0)[k % 4]), .3), t, g); 
        if tick: M((click() * 3).astype(np.float32), t + beat / 2, .07, .3)
        t += beat; k += 1
def ostinato(t0, t1, beat, notes, g=.07, cut=1500):
    k = 0; t = t0
    while t < t1 - .04: M(saw(m2f(notes[k % len(notes)]), beat * .9, cut, .005, .06), t, g, (-.25, .25)[k % 2]); t += beat; k += 1

# ---- 1. the fall and the price
X(whoosh(.5), 0., .32); X(scream(.9, 5), .03, .3, -.2); X(chaching(), .06, .32, .2); X(horn(.9, cut=900), .75, .05, .3)
X(impact(1.1, 120, 38), F.S01_LAND, .5); X(knock(.2), F.S01_LAND, .5); X(gasp(.6), F.S01_LAND + .05, .4)
A(trainrun(S['s03'], .05, .16, 200), 0., 1.); pulse(.42, S['s03'], .36, 33, .15); M(pad([m2f(33), m2f(40), m2f(45)], S['s03'], 900, .1, .3), 0., .12)
ostinato(.42, S['s03'], .18, [57, 60, 64, 60], .045)
X(gasp(.5), S['s02'] + .1, .3, .3)
# ---- 2. Victor: shiny, rich
X(whoosh(.35), S['s03'] - .12, .22); X(shimmer(1.4), S['s03'] + .35, .13); M(brass(m2f(60), .5), S['s03'] + .05, .1); M(brass(m2f(64), .5), S['s03'] + .05, .08); M(brass(m2f(67), .7), S['s03'] + .25, .1)
song([(72, .5), (76, .5), (79, 1), (76, .5), (79, .5), (84, 1)], [48, 41, 43, 48], S['s04'], S['s05'] - .06, .2, gn=.075)
c = at('ninety million'); X(chaching(), c, .5); X(coins(1.1, 34), c + .05, .4); X(cheer(1.4), c + .02, .2); X(impact(.7, 150, 60), c, .22)
# ---- 3. Jake: zero
X(scratch(.4), S['s05'] - .05, .3); c = at("zero"); X(boing(.45), c + .02, .13); X(tromb(m2f(55), .28), c + .1, .12); X(tromb(m2f(50), .5), c + .36, .13)
# ---- 4. the train is early
c = at('early') - .08
for k in range(int((c - S['s06']) / .3)): X((click() * 3).astype(np.float32), S['s06'] + .05 + k * .3, .22 if k % 2 else .3)
M(pad([m2f(33), m2f(34)], S['s07'] - S['s06'] + .3, 700, .3, .2), S['s06'], .11)
X(buzz(.16), c, .4); X(buzz(.16), c + .22, .35); X(horn(1.3), c + .12, .3, .15); X(impact(1.2, 90, 30), c, .4); A(trainrun(S['s12'] - c + .2, .25, 1.05, 330), c, .62)
# ---- 5. he steps back
c = at('took'); X(slide(.5, 700, 260), c, .1); 
for k in range(3): X(heartbeat(), S['s07'] + .1 + k * .5, .3)
for k in range(3): X(step(.1, 1.), c + .05 + k * .17, .3, .2)
M(pad([m2f(38), m2f(41), m2f(44)], S['s08'] - S['s07'] + .1, 800, .1, .1), S['s07'], .1)
# ---- 6. the jump and the rescue: drums
X(riser(.6), S['s08'] - .5, .18); X(whoosh(.55), S['s08'] + .1, .42); X(impact(1., 130, 40), S['s08'] + .12, .4); X(scream(.8, 3), S['s08'] + .15, .22, -.4)
snd.drums(S['s08'] + .12, S['s12'], .27, .34); ostinato(S['s08'] + .12, S['s12'], .135, [45, 45, 52, 45, 53, 45, 52, 48], .085, 1900)
snd.chords([(45, 52, 57, 60), (41, 48, 57, 60), (43, 50, 55, 59), (40, 47, 52, 56)], S['s08'] + .1, S['s12'], .27, gn=.08, cut=1900)
X(impact(.7, 140, 50), S['s09'] + .02, .25); X(horn(1.0), S['s09'] + .9, .26, .1); X(horn(.8), S['s11'] + .25, .34)
c = at('into the gap'); X(whoosh(.3), c - .2, .3); X(knock(.2), c + .3, .55); X(impact(.8, 120, 40), c + .28, .4)
X(knock(.18), S['s11'] + .34, .45); X(impact(.6, 110, 45), S['s11'] + .33, .3); X(riser(1.2), S['s12'] - 1.0, .3)
# ---- 7. over them
h = S['s12'] + F.HIT
X(impact(2.2, 85, 22), h, .8); X(crackfx(), h, .3); X(sweep(.7, 6000, 200, lambda u: 1 - u) * 1.3, h, .32)
X(trainrun(S['s14'] - h + .06, 1.15, .95, 700), h, .62); X(whoosh(.5), S['s12b'] - .05, .25, .4); X(scream(1.1, 3), S['s12b'] + .04, .26, -.3)
for k in range(6): X(hiss(.18), S['s13'] + .05 + k * .16, .12, R.uniform(-.6, .6))
for k in range(3): X(heartbeat(), S['s13'] + .06 + k * .42, .5)
X(sweep(.35, 2500, 200, lambda u: 1 - u), S['s14'] - .02, .2)
# ---- 8. silence, then the money
A(bell(m2f(88), 1.6), S['s14'] + .06, .05); X(rustle(.25), S['s14'] + .3, .12)
c = at('one million', 1); X(rollup(.75, 500, 2400, 28), c - .72, .34); X(riser(.8), c - .75, .14)
X(chaching(), c + .1, .7); X(impact(1.4, 120, 34), c + .12, .5); X(coins(1.7, 60), c + .12, .5); X(shimmer(1.6), c + .14, .16)
X(cheer(S['s17'] - c), c + .25, .5); X(crowd_swell(1.), c - .6, .12)
song(snd.MAIN, snd.CH, c + .14, S['s17'] - .04, .19, gn=.12); X(applause(S['s17'] - S['s16'], 60), S['s16'], .22)
# ---- 9. he is still shaking
X(sweep(.4, 3000, 150, lambda u: 1 - u), S['s17'] - .05, .25); M(pad([m2f(33), m2f(40)], S['s19'] - S['s17'] + .3, 600, .2, .3), S['s17'], .15); A(cheer(1.8), S['s17'], .1)
for k in range(int((S['s19'] - S['s17']) / .62)): X(heartbeat(), S['s17'] + .15 + k * .62, .34)
c = at('pointed'); X(whoosh(.28), c - .05, .28); X(impact(.9, 110, 40), c + .16, .36); M(stinger((38, 44, 50), 1.2), c + .16, .16)
# ---- 10. he pushed me
M(pad([m2f(36), m2f(43), m2f(48)], F.SM - S['s19'], 500, .3, .1), S['s19'], .1)
X(impact(1.7, 80, 24), F.SM + .04, .62); M(stinger((36, 42, 48, 54), 2.0), F.SM + .04, .3); X(gasp(.7), F.SM + .3, .5); X(gasp(.6), F.SM + .55, .35, .4)
# ---- 11. ninety people remember
M(pad([m2f(33), m2f(39), m2f(45)], S['s23'] - S['s21'] + .2, 700, .3, .4), S['s21'], .15); c = at('ninety people') - .1
for k in range(10): X(slide(.09, 700, 1400), c + .13 * k, .13, R.uniform(-.6, .6)); X(pop(900 + 60 * k), c + .13 * k, .12, R.uniform(-.6, .6))
for k in range(int((S['s23'] - S['s21']) / .5)): X((click() * 3).astype(np.float32), S['s21'] + k * .5, .3)
rs = min(1.1, .9 + 0); X(revswell(rs), S['s22'] - rs + .12, .16); c = S['s22'] + F.S22_C; X(knock(.25), c, .7); X(impact(1.3, 70, 24), c, .5); A(bell(m2f(45), 2.), c, .12)
# ---- 12. the hole in the system
X(whoosh(.5), S['s23'] - .1, .25)
for k in range(16): X(step(.1, .9), S['s23'] + .04 + k * .05, .2, R.uniform(-.7, .7))
M(stinger((31, 38, 43, 46), 2.0), at('hole'), .24); X(impact(1.4, 75, 24), at('hole'), .42)
# ---- 13. push, save, paid: fast and cheeky
p0, p1 = S['s24'], S['s28']; k = 0; t = p0
while t < p1 - .04: M(pluck(m2f([60, 64, 67, 72, 67, 64][k % 6]), .3), t, .16, (-.3, .3)[k % 2]); M(bass(m2f([36, 41][(k // 4) % 2]), .25), t, .16) if k % 2 == 0 else M(hat(), t, .1); t += .155; k += 1
X(whoosh(.3), p0 + .1, .4); X(boing(.35), p0 + .16, .14); X(splashfx(), p0 + .66, .42); X(slide(.3, 400, 1200), S['s25'] + .02, .16); X(splashfx(), S['s25'] + .05, .22); X(pop(1200), S['s25'] + .34, .3)
X(chaching(), S['s26'] + .02, .75); X(coins(.8, 30), S['s26'] + .05, .4)
q = S['s27']; k = 0
while q < E['s27'] - .05: X(whoosh(.16), q, .3, R.uniform(-.4, .4)); X(splashfx() * .6, q + .1, .16); X(bell(m2f(84 + k * 2), .3), q + .02, .16); q += .155; k += 1
X(rollup(E['s27'] - S['s27'], 600, 2600, 30), S['s27'], .22)
# ---- 14. every dollar
c = at('took', 1); d = max(.4, E['s28'] - c - .25); X(impact(.9, 100, 36), S['s28'] + .02, .3); X(slide(d, 1300, 180), c, .13); X(coins(d, 46), c, .42); X(murmur(E['s28'] - S['s28']), S['s28'], .3)
X(rollup(d, 1800, 300, 26), c, .2)
for k, (m, dd) in enumerate(((58, .22), (56, .22), (53, .5))): X(tromb(m2f(m), dd), E['s28'] - .62 + k * .2, .15)
M(pad([m2f(41), m2f(48), m2f(53)], E['s28'] - S['s28'], 900, .1, .2), S['s28'], .1)
for k in range(10): X(bell(m2f([72, 74, 76, 79, 81, 84, 86, 88, 91, 93][k]), .6), S['s29'] + .12 + .12 * k, .22, R.uniform(-.6, .6)); X(pop(900 + 70 * k), S['s29'] + .12 + .12 * k, .2, R.uniform(-.6, .6))
X(cheer(E['s29'] - S['s29'] + .3), S['s29'] + .1, .42); X(coins(1.4, 34), S['s29'] + .15, .3); song([(72, .5), (76, .5), (79, .5), (84, .5), (79, .5), (76, .5)], [48, 53, 55, 48], S['s29'] + .05, E['s29'] - .04, .19, gn=.1)
# ---- 15. mine? piano
c = at('gave it'); X(rustle(.4), S['s30'] + .05, .12); X(whoosh(.45), c - .05, .32); X(coins(1.2, 30), c + .1, .26); X(gasp(.5), c + .2, .22); X(rollup(.35, 1500, 400, 26), c + .05, .16); X(pop(700), c + .42, .3)
t = S['s30']; PR = [(48, 60, 64, 67), (45, 57, 60, 64), (41, 57, 60, 65), (43, 55, 59, 62)]; k = 0; bt = max(.5, (S['s32'] - S['s30']) / 8)
while t < S['s32'] - .06:
    for j, m in enumerate(PR[(k // 2) % 4]): M(piano(m2f(m + (12 if k % 2 and j else 0)), 1.5), t + j * .02, .12 if j else .16, (-.2, 0, .15, .3)[j])
    t += bt; k += 1
M(pad([m2f(60), m2f(64), m2f(67)], S['s32'] - S['s31'] + .1, 1500, .4, .2), S['s31'], .06); X(applause(S['s32'] - S['s31'], 75), S['s31'] + .05, .26)
c = at('free'); X(impact(1., 130, 44), c + .05, .4); X(shimmer(1.6), c + .06, .22); M(choir([m2f(60), m2f(64), m2f(67), m2f(72)], max(.4, S['s32'] - c)), c + .05, .16); X(cheer(max(.4, S['s32'] - c - .02)), c + .06, .4)
# ---- 16. would you?  (the first picture again)
z = S['s32']; X(sweep(.35, 3500, 150, lambda u: 1 - u), z - .04, .3); X(horn(1.0, cut=1000), z + .12, .12, .3); A(trainrun(O - z, .5, 1.1, 300), z, .55); M(pad([m2f(33), m2f(40), m2f(45)], O - z + .05, 700, .1, .1), z, .14)
for k in range(int((O - z) / .5)): X(heartbeat(), z + .1 + k * .5, .5)
X(rollup(.28, 1600, 500, 26), z + F.S32_C - .28, .2); X(knock(.2), z + F.S32_C, .55); X(impact(1.2, 80, 26), z + F.S32_C, .5); X(riser(max(.4, O - z - F.S32_C - .1)), z + F.S32_C + .1, .16)
# every bubble pops, every cut breathes
for s_ in F.SH:
    o = F.FN[s_['name']](s_['t0'] + .3, .3, s_['t1'] - s_['t0'])
    for b_ in o.get('bubbles', ()): X(pop(1300), b_[1] + .02, .25, .2)
    if s_['t0'] > .1: X(whoosh(.2), s_['t0'] - .09, .07, R.uniform(-.4, .4))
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
act_ = envv > .4; GB = float(os.environ.get('BED', '.62')); BED = (snd.mus * mdk * .62 + snd.sfx * sdk * .66 + snd.amb * sdk * .5) * GB
# ---- under the train he only whispers: the world goes muffled, then every quiet line gets the room it needs
_i, _j = int((S['s13'] - .02) * SR), int((S['s14'] + .02) * SR); _fd = int(.09 * SR); _w = np.zeros(NS, np.float32); _w[_i:_j] = 1; _w = np.clip(np.convolve(_w, np.ones(_fd, np.float32) / _fd, 'same'), 0, 1)[:, None]
_mf = np.stack([bf(BED[:, 0].copy(), 'low', 330, 2), bf(BED[:, 1].copy(), 'low', 330, 2)], 1) * .55; BED = BED * (1 - _w) + _mf * _w
_wv = np.zeros(NS, np.float32); _wv[_i:_j] = 1; _wv = np.convolve(_wv, np.ones(_fd, np.float32) / _fd, 'same'); vp = np.clip(vp * (1 + .5 * _wv), -.98, .98)
TG = {'s12': 6.5, 's12b': 7., 's13': 9., 's32': 8.}; G_ = np.ones(NS, np.float32)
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
