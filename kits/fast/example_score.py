"""sound of the example RUNAWAY BED: a sound for everything you see, music that stops dead for the joke"""
from mixlib import *
for a, b, s, fi, fo, g in [(0.0, 11.55, 0.0, 0.01, 0.12, 1.0), (15.34, 16.6, 21.74, 0.05, 0.05, 1.0), (21.45, 22.75, 23.35, 0.03, 0.2, 1.3)]: lay(a, b, s, fi, fo)
level([(0, -1), (TOTAL, -1)])
for t0, t1, g in ((0, 1.55, .20), (1.55, 3.1, .10), (3.1, 3.55, .30), (3.55, 6.75, .15), (7.3, 11.1, .16), (11.1, 11.34, .22)): rattle(t0, t1, g)
wind(0, 6.75, .05); wind(7.3, 11.5, .06); wind(11.55, 15.0, .05, 200, 900); wind(15.3, 16.45, .22, 500, 4200)
X(whoosh(.45), 3.14, .55); X(whoosh(.35), 1.5, .25); X(sweep(.35, 2500, 900, lambda u: np.sin(np.pi * u)), 3.62, .25); X(crackfx(), 4.02, .40); X(knock(), 4.02, .5); X(boing(.4), 4.74, .22); X(whoosh(.25), 5.62, .3)
X(impact(1.1), 6.05, .55); [X(pop(300 + 60 * (i * 7 % 5)), 6.05 + .045 * i, .22, .6 * math.sin(i * 3)) for i in range(13)]; X(whoosh(.5), 6.10, .35); X(slide(.35, 900, 400), 6.76, .10); X(pop(420), 6.97, .5); X(boing(.35), 6.99, .22)
X(impact(1.2), 7.60, .65); X(crackfx(), 7.60, .55); X(crackfx(), 7.66, .4); X(splashfx(), 7.62, .30); [X(clap(), 7.7 + .06 * i, .14, .7 * math.sin(i * 2)) for i in range(8)]
for t in (8.20, 8.44): X(clap(), t, .8, .3 if t < 8.3 else -.3); X(splashfx()[:int(.16 * SR)], t, .30)
X(pop(500), 8.58, .35); [X(flap(), 8.95 + .12 * i, .40, -.3 + .3 * i) for i in range(4)]; X(rustle(.5), 9.10, .4); X(whoosh(.4), 9.72, .42); X(pop(700), 9.82, .4); X(riser(.8), 10.2, .28)
X(knock(.2), 11.21, .9); X(impact(.6), 11.21, .4); X(whoosh(.7), 11.38, .55); X(shimmer(2.6), 11.6, .16); X(shimmer(2.), 13.2, .10); X(slide(.5, 1300, 320), 14.86, .13); X(whoosh(.6), 15.24, .4); X(slide(1.1, 1500, 170), 15.34, .10)
X(impact(1.8, 105, 28), 16.59, 1.0); X(crackfx(), 16.59, .8); X(crackfx(), 16.70, .5); X(rumble(1.0), 16.6, .35); [X(knock(), 16.72 + .085 * i, .5 * .9 ** i, .8 * math.sin(i * 2.3)) for i in range(11)]; X(step(.12), 17.62, .5); [X(click(), 17.7 + .13 * i, .2 * .85 ** i, .4) for i in range(7)]; X(pop(620), 18.05, .22)
X(pop(1100), 18.98, .10); X(whoosh(.3), 21.98, .2); X(rustle(.35), 22.02, .3); [X(bell(2100, .12), 22.36 + .045 * i, .13) for i in range(10)]
gulls(2.0, .03, .5); gulls(12.9, .05, -.5); gulls(13.9, .04, .5)
mixdown()
