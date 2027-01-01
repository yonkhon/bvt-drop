"""sound for the fight -> fight.wav (all synthesised)"""
import sys; sys.path.insert(0, '../bve/mouse')
import numpy as np, snd
from snd import *
from scipy.io import wavfile
TOTAL = 10.; snd.init(TOTAL); R = snd.R
M = lambda x, t, g=1., p=0.: snd.place(snd.mus, x, t, g, p); X = lambda x, t, g=1., p=0.: snd.place(snd.sfx, x, t, g, p); A = lambda x, t, g=1., p=0.: snd.place(snd.amb, x, t, g, p)
def boom(t, g=1., p=0.): X(impact(1.6, 95, 26), t, g, p); X(taiko(), t, g * .7, p); X(crackfx(), t + .01, g * .5, p); X(bf(noise(.7), 'low', 500) * np.exp(-tt(.7) * 6), t, g * .5, p)
def shing(t, g=.3, p=0., f=96): X(bell(m2f(f), 1.1), t, g * .5, p); X(bell(m2f(f + 7.3), .8), t + .01, g * .35, p); X(sweep(.35, 2500, 9500, lambda u: (1 - u) ** 1.5), t, g, p)
def hums(d, f=98, g=1.): t = tt(d); x = sum(a * np.sin(2 * np.pi * f * k * t + .6 * np.sin(2 * np.pi * 6 * t)) for k, a in ((1, 1.), (2, .6), (3, .35), (5, .2))); return (x * env(len(t), .06, .15) * g * .3).astype(np.float32)
def clang(t, g=.5, p=0., m=52): [X(bell(m2f(m + q), .9 - .1 * i), t, g * v, p) for i, (q, v) in enumerate(((0, .6), (8.6, .45), (15.2, .35), (21.7, .25)))]; X(knock(.12), t, g, p)
A(bf(noise(10.), 'band', [150, 600]) * (.6 + .4 * np.sin(2 * np.pi * .23 * tt(10.))), 0, .10); M(pad([m2f(33), m2f(40), m2f(45)], 2.6, 500, .5, .4), 0, .22)
X(sweep(.5, 200, 3000, lambda u: np.sin(np.pi * u)), .34, .45, .2); X(roar(.9, 60, .8), .4, .35, .2); clang(.42, .22, .2, 60); boom(.98, .8, .2); clang(1.0, .22, .2, 40)
shing(1.14, .5, -.2); A(hums(5.5), 1.16, .16, -.2); X(whoosh(.3), 1.55, .35); shing(1.92, .4, -.2, 100); X(heartbeat(), 1.7, .7); X(heartbeat(), 2.2, .7)
snd.drums(2.5, 5.6, .16, .30); snd.chords([(45, 52, 57), (41, 48, 57), (43, 50, 59), (45, 52, 60)], 2.5, 5.62, .32, gn=.10, cut=2000); snd.melody([(69, 1), (72, 1), (76, 1), (74, .5), (72, .5), (71, 1), (69, 1), (76, 2)], 2.5, 5.6, .2, .08)
X(slide(.6, 90, 160), 2.6, .16, .3); X(roar(.7, 52, .8), 2.9, .4, .3); X(whoosh(.28), 3.34, .8, .1); X(whoosh(.2), 3.42, .4, -.3); boom(3.55, 1.25); clang(3.56, .4, 0, 38); [X(knock(.1), 3.75 + i * .09 + R.uniform(0, .04), .22 - .02 * i, R.uniform(-.6, .6)) for i in range(8)]; X(step(.1, 1.), 4.22, .8, -.1); clang(4.22, .25, -.1, 57)
[(clang(4.52 + i * .125, .16, 0, 64 + i), X(step(.08, 1.), 4.52 + i * .125, .5)) for i in range(5)]; X(roar(.5, 66, 1.), 4.95, .35, .2); X(whoosh(.5), 5.1, .7); X(step(.1, 1.), 5.12, .7)
M(choir([m2f(57), m2f(64), m2f(69), m2f(72)], 1.2), 5.62, .30) if 'choir' in globals() else None; X(shimmer(1.1), 5.65, .25); X(riser(1.1), 5.68, .30); X(revswell(1.0), 5.76, .3); X(heartbeat(), 5.9, .6); X(heartbeat(), 6.35, .7)
X(whoosh(.22), 6.72, 1.0); shing(6.8, .7, 0, 93); boom(6.875, 1.5); clang(6.88, .5, 0, 45); X(crackfx(), 6.9, .7); X(impact(1.2, 60, 20), 7.04, .6); X(step(.12, 1.), 7.18, .6); X(rustle(.5), 7.5, .35, -.1); X(step(.1, 1.), 7.5, .6)
[X(bell(m2f(103 + i), .3), 7.62 + i * .13, .05) for i in range(5)]; X(revswell(.75), 7.68, .35)
boom(8.42, 1.35); X(glass(1.2), 8.44, .4); [clang(8.5 + i * .11 + R.uniform(0, .05), .26 - .025 * i, R.uniform(-.6, .6), 44 + 3 * i) for i in range(7)]; M(stinger((33, 45, 52, 57), 1.7), 8.42, .4); M(brass(m2f(57), 1.3), 8.42, .14); M(brass(m2f(64), 1.3), 8.42, .11); M(brass(m2f(69), 1.3), 8.42, .11)
clang(9.04, .4, .2, 55); clang(9.38, .25, .3, 58); clang(9.6, .12, .35, 60); X(sweep(.35, 3000, 200, lambda u: 1 - u), 9.5, .3); X(slide(.3, 500, 120), 9.52, .10); X(bell(m2f(88), .9), 9.32, .14, -.1); X(bell(m2f(95), .9), 9.34, .1, -.1)
i, j = int(6.70 * SR), int(6.745 * SR); snd.mus[i:j] *= .1
x = snd.mus * .75 + snd.sfx * .8 + snd.amb * .7; x = np.tanh(x * 1.15); fo = int(.25 * SR); n = int(TOTAL * SR); x = x[:n]; x[-fo:] *= np.linspace(1, 0, fo)[:, None]; x = x / np.abs(x).max() * .9; wavfile.write('fight.wav', SR, (x * 32767).astype(np.int16)); print(round(20 * np.log10(np.sqrt((x ** 2).mean())), 1))
