"""sound of ZERO REELS"""
import sys, os; sys.path.append(os.path.dirname(os.path.abspath(__file__)) + "/fk")
from mixlib import *
T2, T3, T4, T7, T8, T9, T11 = (S[k] for k in ('k1', 'k2', 'k3', 'k4', 'k5', 'k6', 'k7')); PULL = at('the plug') + .32; Z1, Z2 = at('Zero.', 1) + .12, at('Zero.', 2) + .05; UP = at('looked up'); TIM = MK['may2'][0]; SOUP, SONGS = at('soup'), at('songs'); HER = SONGS + 1.35; ON = at('Only one'); FF = at('Fifty'); M1, M2 = MK['mum1'][0], MK['mum2'][0]; PN, EV = at("That's the part"), at('Every reel'); YO = at('Yours')
if SONG is not None:
    lay(0, ON - .25, 13.95, .01, .9); lay(ON - .1, PN + .3, 70.2, .5, .8); lay(PN, T8 + .1, .2, .6, .5); lay(T8, PULL + .02, 6.4, .2, .01); lay(Z2 + 1.0, TIM + .02, 71.9, 1.2, .05); lay(TIM - .02, YO + .02, 79.75, .02, .03)
    level([(0, -3), (ON - 1.5, -3), (ON, -1), (PN, 1), (T7, 2), (T8, 3), (PULL, 5), (PULL + .1, 0), (TIM - .1, 1), (TIM, -3), (T11, -3), (TOTAL, -3)])
air(0, T4, 300, 1800, .010); birds(.4, 18, 3, .022); birds(T2, 39, 5, .020)
# 1 the town
steps(0, 6.9, 3.15, .16); A(murmur(6.), .1, .06, -.4); A(murmur(5.), 1.0, .05, .5)
for t in np.arange(.45, 6.8, .45): X(pop(1500 + 200 * (int(t * 10) % 3)), t, .06, .5 * math.sin(t * 9))
for t in (.35, 1.9, 3.6): X(rustle(.35), t, .10, .4 * math.sin(t * 5))
X(pop(900), 4.45, .22); bl(84, at('See the') + .8, .06); X(whoosh(.8), 6.0, .16)
steps(6.9, 14, 3.0, .20); C1 = at('Cars'); d = 2.6; t = tt(d); eng = bf(noise(d), 'low', 420) * np.linspace(.1, 1, len(t)) ** 2 + .5 * np.sin(2 * np.pi * 62 * t) * np.linspace(0, 1, len(t)) ** 2; A((eng * env(len(t), .3, .12)).astype(np.float32), C1 - 2.2, .30, -.2)
for k, dt in ((0, .0), (1, .52)): X(slide(.42, 1750 - 250 * k, 1250 - 200 * k) * (1 + .4 * np.sin(np.arange(int(.42 * SR)) / SR * 2 * np.pi * 37))[:len(slide(.42, 1750, 1250))], C1 - .12 + dt, .06, -.2); X(bf(noise(.4), 'band', [1200, 5000]) * env(int(.4 * SR), .02, .2), C1 - .12 + dt, .10, -.2); X(knock(), C1 + .28 + dt, .18, -.2)
X(whoosh(.9), at('The mayor') - .5, .20)
for t0, m, d in ((.0, 67, .13), (.15, 67, .13), (.30, 72, .55), (.88, 76, .7)): X(brass(m2f(m), d, 2200), at('The mayor') + .15 + t0, .075); X(brass(m2f(m - 5), d, 1800), at('The mayor') + .15 + t0, .045)
steps(12.2, 17.4, 3.1, .13); steps(12.35, 17.4, 3.1, .11); [X(slide(.16, 420, 330), t, .035, .3) for t in np.arange(12.6, 17.2, .72)]; X(whoosh(.7), 17.2, .14)
z = at('Zero.', 0); X(pop(330), z, .30); bl(55, z + .04, .10); bl(51, z + .30, .08); wind(z + .2, T2 + .2, .04)
# 2 the bakery
[X(bell(f, .12), T2 + .32 + .17 * i, .07) for i, f in enumerate((1210, 1336, 1477, 1210))]; no = at("doesn't serve"); X(buzz(.16), no + .1, .12); X(buzz(.26), no + .34, .12); steps(at('so I eat') - .2, at('so I eat') + 1.0, 3.0, .24); X(knock(), at('with the dog') - .1, .22); [X(crunch(), t, .16) for t in (at('with the dog') + .7, at('with the dog') + 1.25)]
[X(sweep(.13, 700, 1500, lambda u: np.sin(np.pi * u)), t, .035, .3) for t in np.arange(24.6, 27.6, .36)]; tw = at('twelve'); X(pop(1000), tw - .28, .34); X(chaching(), tw - .1, .11); bl(79, tw + .1, .07)
# 3 one, ten, a hundred
X(shimmer(1.8), T3 + .05, .20); bl(72, T3 + .1, .08); bl(76, T3 + .22, .08); bl(79, T3 + .34, .08); one, dg = at('One reel'), at('Ding'); X(whoosh(.7), one - 1.0, .12); X(whoosh(.22), dg - .36, .30); X(bell(2093, 1.4), dg, .30); X(bell(2637, 1.4), dg + .07, .22); X(pop(1200), dg, .3); X(shimmer(1.2), at('The baker smiled') + .3, .10)
steps(at('The baker smiled') + .8, at('Ten') + .1, 3.1, .22); tn = at('Ten reels'); X(rollup(.8, 600, 1400), tn - .85, .05); X(bell(1568, 1.), tn + .1, .20); X(pop(1000), tn + .1, .3); br = at('Free bread'); X(whoosh(.3), br - .1, .22); X(knock(.12), br + .3, .28); bl(84, br + .32, .08); hn = at('A hundred'); X(rollup(.6, 700, 1900), hn - .3, .07); X(bell(1568, 1.2), hn + .35, .2); X(bell(1976, 1.2), hn + .42, .2); X(chaching(), hn + .40, .14); steps(hn - .3, T4, 3.1, .22); [X(rustle(.3), hn + .8 + .4 * i, .12, .5 * math.sin(i * 3)) for i in range(4)]
# 4 the bench
l0, l1 = at('Not for lunch') + .15, FF - .15; t = l0; i = 0
while t < l1: X(click(), t, .35, .4 * (-1) ** i); X(sweep(.10, 700, 1700, lambda u: np.sin(np.pi * u)), t, .03); t += .20 - .13 * (t - l0) / (l1 - l0); i += 1
n = 3; c = (l1 - l0) / n
for k in range(n): crickets(l0 + c * (k + .32), l0 + c * (k + .68), .030); birds(l0 + c * k, l0 + c * (k + .3), k, .03)
[X(knock(.1), l0 + .2 + .5 * k, .20, .3) for k in range(7)]; X(riser(2.2), FF - 2.3, .22); X(rollup(1.6, 400, 2400), FF - 1.6, .07); X(impact(1.4), FF + .02, .62); X(chaching(), FF + .05, .28); X(cheer(2.6), FF + .1, .34, -.3); X(cheer(2.4), FF + .3, .26, .4); X(applause(3.6, 85), FF + .3, .34); [X(pop(500 + 90 * (i * 7 % 6)), FF + .05 + .08 * i, .20, .7 * math.sin(i * 3)) for i in range(12)]
X(applause(2.4, 40) * np.linspace(1, .1, len(applause(2.4, 40)))[:len(applause(2.4, 40))], FF + 3.7, .10); steps(ON + 1.35, M1 + .1, 2.4, .13); [X(pop(1400), t, .03, .6 * math.sin(t * 7)) for t in np.arange(M1, PN, .47)]; bl(65, M1 + 1.9, .06, 2.4); bl(60, at('Do I know') + 1.0, .06, 2.6); bl(56, M2 + 1.1, .09, 3.); X(heartbeat(), M2 + 1.25, .4); X(heartbeat(), M2 + 2.1, .4)
A(drone_amb([m2f(33), m2f(40)], T7 - PN, .8, .6), PN, .05) if True else None
for j, t0 in enumerate((EV + .05, EV + .45, EV + .85, EV + 1.25, EV + 1.6, at('memory') - .15)): X(whoosh(.35), t0, .20, .4 * (-1) ** j); bl(86 - 3 * j, t0 + .15, .09, 1.2); X(revswell(.55), t0 + .55, .16); X(pop(500), t0 + 1.16, .22)
# 5 the mayor
steps(T7, at('Sir', 1) + .05, 5.2, .30); X(whoosh(.6), T7, .22); m = MK['may1'][0]; [X(heartbeat(), t, .30 + .05 * i) for i, t in enumerate(np.arange(at('He looked'), m + 2.0, .86))]; bl(63, at('He looked', 1) + .85, .07, 2.4); bl(57, m + 2.15, .10, 3.)
# 6 the plug
wind(T8, PULL + 1.2, .07, 250, 1500); steps(T8 - .2, at('to the tower') + 1.2, 5.6, .24, .7); d = PULL - T8; t = tt(d); h = (np.sin(2 * np.pi * 50 * t) + .5 * np.sin(2 * np.pi * 100 * t) + .3 * np.sign(np.sin(2 * np.pi * 150 * t))) * np.linspace(.15, 1, len(t)) ** 1.5; X((h * env(len(t), .3, .005)).astype(np.float32), T8, .085); [X(sweep(.8, 300, 1200, lambda u: np.sin(np.pi * u) ** 2), t0, .05) for t0 in np.arange(T8 + .3, PULL - .8, .9)]
X(knock(), PULL - 1.0, .4); [X(slide(.20, 200 + 40 * i, 260 + 50 * i), PULL - .75 + .19 * i, .10) for i in range(4)]; X(riser(1.1), PULL - 1.1, .24); X(crackfx(), PULL, .9); X(crackfx(), PULL + .10, .5); X(impact(1.8, 105, 28), PULL, 1.0); X(powerdown(1.5), PULL + .12, .34); X(knock(), PULL + .42, .5); X(rumble(1.), PULL, .3); [X(click(), PULL + .1 + .07 * i, .3 * .85 ** i, .6 * math.sin(i * 4)) for i in range(14)]
# 7 zero
wind(T9, T9 + 2.0, .13, 300, 2400); X(whoosh(1.0), T9 + .3, .26); [X(click(), Z1 - .5 + .045 * i, .30) for i in range(12)]; X(pop(300), Z1, .55); X(impact(.8), Z1, .35); bl(60, Z1, .10); X(powerdown(.7), Z1 + .05, .12)
for k in range(10): X(pop(620 - 34 * k), Z2 + .07 * k - .15, .30, .7 * math.sin(k * 2.2)); bl(76 - k, Z2 + .07 * k - .15, .03, .6)
crickets(Z2 + .8, T11 - .2, .012); r = np.random.default_rng(3); [bl(int(r.choice([72, 76, 79, 83, 84, 88, 91])), t, .035, 2.2, r.uniform(-.7, .7)) for t in np.arange(Z2 + 1.0, TIM - .2, .36)]; X(shimmer(2.6), UP + .1, .16); put_choir([([m2f(60), m2f(64), m2f(67), m2f(71)], TIM - .1 - (UP - .8))], UP - .8, TIM - .1, .05) if False else X(choir([m2f(60), m2f(64), m2f(67)], TIM + .3 - UP, .8), UP - .4, .07)
[X(boing(.35), TIM + .1 + .51 * i, .12, .1) for i in range(4)]; [X(rustle(.25), TIM + .1 + .51 * i, .14) for i in range(4)]; X(shimmer(1.4), TIM + .05, .10); steps(SOUP - 1.9, SOUP - .5, 4.2, .20)
for t0, a in ((SOUP, 79), (SONGS, 83), (HER - .4, 86)): X(shimmer(1.2), t0 - .2, .09); bl(a, t0 + .45, .10, 2.); bl(a - 7, t0 + .5, .06, 2.)
X(rustle(.5), HER + .25, .22); steps(HER - .05, HER + .45, 4., .14)
# 8 morning
birds(T11 + .1, TOTAL - .3, 8, .03); air(T11, TOTAL, 300, 1800, .010); X(laugh(1.4), T11 + .5, .12, -.5); X(applause(3.0, 30), T11 + .3, .08, .4); X(laugh(1.2), T11 + 2.4, .10, .5); rs = at('respected'); bl(84, rs, .08); bl(88, rs + .09, .08); X(pop(1000), rs, .16); on = at('But one') + .55; X(whoosh(.6), on - .5, .16); X(pop(800), on + .02, .4); t = on + .02
while t < TOTAL - .05: X(click(), t, .55); X(pop(1700), t, .12); t += 1 / 2.6
X(impact(1.2, 80, 30), YO, .45); bl(48, YO, .14, 2.4); X(bell(2093, 1.2), TOTAL - .32, .16)
mixdown(LOUD={'k5': 8.5, 'k6': 8.5})
