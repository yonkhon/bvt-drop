"""sound of MINE IS A CHICKEN: a sound for everything you see; the song stops dead for bok, for the henhouse, for Badly, for Sorry"""
from mixlib import *
def voiced(f, d, form, br=.15):
    """a throaty animal note: f = pitch curve (array), form = formant bands"""
    n = len(f); ph = 2 * np.pi * np.cumsum(f) / SR; x = sum(np.sin(k * ph) / k ** .7 for k in range(1, 12)).astype(np.float32) + br * noise(d)[:n]; return sum(g * bf(x, 'band', [lo, hi]) for lo, hi, g in form).astype(np.float32)
def bok(p=1., long=False):
    d = .30 if long else .11; t = tt(d); f = p * ((430 + 260 * np.minimum(t / .10, 1) ** 2 - 120 * np.maximum(0, t - .16) / .14) if long else (400 + 120 * np.sin(np.pi * t / d))); y = voiced(f, d, ((600, 1100, 1.), (1700, 2600, .7))); return (y * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .5 * 1.1).astype(np.float32)
def bokbok(t, g=.5, pan=0., p=1., n=2): [X(bok(p), t + .15 * i, g * .8, pan) for i in range(n - 1)]; X(bok(p, True), t + .15 * (n - 1), g, pan)
def quack(p=1.): d = .24; t = tt(d); return (voiced(p * (300 - 70 * t / d), d, ((900, 1500, 1.2), (2300, 3200, .6)), .3) * env(len(t), .01, .08) * (1 + .3 * np.sin(2 * np.pi * 42 * t)) * 1.2).astype(np.float32)
def howl(d=1.1): t = tt(d); f = 330 + 300 * np.minimum(t / .35, 1) ** 1.2 + 10 * np.sin(2 * np.pi * 5.5 * t) - 160 * np.maximum(0, t - .7) / .4; return verb((voiced(f, d, ((300, 800, 1.), (800, 1400, .5)), .05) * env(len(t), .06, .3) * .7).astype(np.float32), 1.3, .4)
def siren(d): t = tt(d); return (np.sin(2 * np.pi * np.cumsum(700 + 260 * np.sin(2 * np.pi * 1.7 * t)) / SR) * env(len(t), .1, .3)).astype(np.float32)
def horde(t, d=1.4, g=.22): [X(laugh(d, int(5 + i)), t + .07 * i, g * (.9 - .1 * i), (-.7, .6, -.2, .35)[i % 4]) for i in range(4)]
s = S
# ---- song
lay(0, s['a9'] + .06, 0., .005, .03); lay(s['b1'], s['b7'] - .02, 8.0, .02, .05); lay(s['b8'], s['c3'] - .06, 12.8, .03, .03); lay(s['c4'], s['d1'], 16.0, .1, .3)
lay(s['d1'], s['f1'], 25.6, .2, .05); lay(s['f1'], at('Badly') - .32, 9.6, .01, .04); lay(s['g1'], s['g11'], 40.0, .01, .05); lay(s['g13'], s['h1'] + .05, 17.6, .01, .02); dies(s['h1'] + .05, 20.0, .8)
lay(s['i1'], s['i12'], 27.2, .3, .3); lay(s['l2'], s['m5'] - .02, 51.2, .01, .03); lay(s['n1'], s['q1'], 64.0 - (s['q1'] - s['n1']) + .05, .02, .15); lay(s['q1'] + .3, at('It was making') - .15, 25.6, .4, .2)
level([(0, 0), (s['d1'] - .1, -1), (s['d1'], -3), (s['f1'] - .05, -3), (s['f1'], 0), (s['i1'] - .1, 0), (s['i1'], -3), (s['i12'], -3), (s['l2'] - .05, 1.5), (s['m5'], 1.), (s['n1'], -1), (s['q1'], -1), (s['q1'] + .3, -5), (TOTAL, -5)])
# ---- 1 the rule
wind(0, 1.2, .03); X(whoosh(.3), .5, .2); gulls(.2, .03, .6); X(laugh(.9, 5), .15, .10, .6); bokbok(.25, .22, .3)
X(whoosh(.4), s['a2'] - .1, .3); steps(s['a2'], E_['a2'], 3., .12); [X(pop(420 + 90 * i), s['a2'] + .12 * i + .1, .16, .6 * math.sin(i * 2)) for i in range(6)]
X(roar(.9, 85), s['a3'] + .12, .42); X(impact(.7), s['a3'] + .2, .3); X(howl(.8), s['a4'] + .25, .22); X(whoosh(.3), s['a4'], .2)
[X(click(), s['a5'] + .07 * i, .5, .2) for i in range(11)]; X(boing(.3), s['a5'] + .1, .12); X(whoosh(.35), s['a6'], .4); X(impact(1.2, 80, 26), s['a6'] + .3, .7); X(roar(.6, 60), s['a6'] + .35, .3)
X(slide(.4, 700, 420), s['a7'] + .1, .10); X(pop(500), s['a8'] + .35, .4); bokbok(s['a9'] + .10, .75, .1, 1., 2)
# ---- 2 the laughing
horde(s['b1'], 1.3, .25); X(whoosh(.35), s['b2'] - .1, .25); X(laugh(.7, 6), s['b2'], .25, -.3); [X(knock(), s['b3'] + .06 + .286 * i, .5) for i in range(2)]; X(laugh(.8, 6), s['b3'], .28, .1); horde(s['b4'], .8, .18)
bokbok(s['b5'] + .05, .45, 0, 1.1, 4); bokbok(s['b5'] + .62, .45, 0, 1.2, 3); [X(bok(1.25 + .1 * (i % 2)), s['b6'] + .1 * i, .4) for i in range(4)]; X(slide(.3, 900, 300), s['b6'] + .12, .12); X(knock(.2), s['b6'] + .42, .7); [X(bok(1.3), s['b6'] + .55 + .1 * i, .33) for i in range(5)]
X(whoosh(.2), s['b7'] + .75, .3); horde(s['b7'] + .1, .8, .10); X(pop(300), s['b8'] + .2, .35); X(slide(.3, 900, 260), s['b8'] + .24, .14); X(pop(220), s['b8'] + .5, .4); bokbok(s['b8'] + .62, .4, .3, .9); horde(s['b8'] + .7, .8, .12)
# ---- 3 henhouse
X(whoosh(.25), s['c1'], .25); X(knock(), s['c1'] + .3, .3); steps(s['c2'], E_['c2'], 2.9, .25); bokbok(s['c2'] + .3, .2, .5, 1.2); X(slide(.35, 1200, 500), s['c3'] + .25, .10); X(pop(320), s['c3'] + .60, .5); bokbok(s['c3'] + .75, .4, 0, 1., 3); [bokbok(s['c3'] + .1 + .9 * i, .10, (-.7, .6, -.4)[i % 3], 1.1 + .1 * i, 2) for i in range(4)]
X(rustle(.4), s['c4'] + .1, .15); steps(s['c4'], E_['c4'], 2.9, .16); X(rustle(.3), s['c5'] + .1, .22); X(pop(260), s['c5'] + .28, .3); bl(76, s['c5'] + .5, .08); bl(80, s['c5'] + .62, .07)
# ---- 4 the secret
crickets(s['d1'], s['f1'], .022); X(rustle(.25), s['d1'] + .05, .12); X(rustle(.25), s['d1'] + .35, .12); X(meow(.4), s['d2'] + .3, .10, .4); X(powerdown(.6), s['d3'] + .55, .14); X(click(), s['d3'] + .55, .8)
[X(crackfx()[:int(.05 * SR)], s['d5'] + .57 + .075 * i, .22, -.3 + .15 * i) for i in range(5)]; X(riser(.5), s['d5'] + .1, .16); X(shimmer(1.2), s['d5'] + .7, .14); X(gasp(.4), s['d6'] + .12, .3); X(whoosh(.15), s['d6'] + .47, .35); X(pop(300), s['d6'] + .55, .4); bokbok(s['d6'] + .60, .25, .3, .9, 1)
X(rustle(.3), s['e1'] + .1, .14); X(pop(700), s['e1'] + .3, .16); X(whoosh(.5), s['e3'] + .1, .18); X(pop(240), s['e3'] + .5, .35); X(pop(300), s['e3'] + .56, .3); X(stinger((38, 45), 1.3), s['e3'] + .48, .20); steps(s['e4'], E_['e4'], 2.6, .16); X(rumble(.9), s['e4'], .35); X(pop(180), s['e4'] + .22, .5); X(gasp(.3), s['e4'] + .3, .08)
# ---- 5 hiding
X(flap(), s['f1'] + .33, .6); X(pop(500), s['f1'] + .45, .4); steps(s['f2'], E_['f2'], 5.7, .2); air(s['f3'], E_['f3'], 300, 1200, .05); gulls(s['f3'] + .2, .05, -.4)
for i, q in enumerate((0, .283, .566, .85)): X(whoosh(.18), s['f4'] + q - .06, .3)
rain(s['f4'] + .28, s['f4'] + .56, .16); wind(s['f4'] + .56, s['f4'] + .85, .10); bl(79, s['f4'] + .85, .10); steps(s['f5'], E_['f5'], 2.9, .22); bl(84, s['f5'], .07); bokbok(s['f6'] + .5, .30, .3, 1.9, 2)
X(click(), s['f7'] + .48, 1.); X(hum(.7, 120), s['f7'] + .5, .05); X(gasp(.35), s['f7'] + .55, .25); X(whoosh(.25), s['f8'], .3); bokbok(s['f8'] + .15, .35, .4); [X(step(.1), s['f9'] + .13 * i, .3, .3 * (-1) ** i) for i in range(9)]; X(boing(.3), s['f9'] + .26, .15); X(boing(.3), s['f10'] + .2, .15); X(whoosh(.4), s['f10'], .25); X(scratch(.4), at('Badly') - .34, .35); X(clap()[:int(.1 * SR)], at('Badly') + .75, .10, .5); crickets(at('Badly'), E_['f11'], .035)
# ---- 6 Shadow Day
X(cheer(1.8), s['g1'], .40); X(applause(1.6, 60), s['g1'], .14); X(horn(.8), s['g1'], .06); X(whoosh(.4), s['g2'], .25); steps(s['g2'], E_['g2'], 6., .08); X(click(), s['g3'] + .45, 1.); X(impact(.8), s['g3'] + .45, .4); X(hum2(.8), s['g3'] + .45, .10); X(cheer(1.6), s['g4'], .32); X(applause(1.5, 50), s['g4'], .10)
X(roar(1.5, 70), s['g5'] + .12, .60); X(impact(1.4, 90, 26), s['g5'] + .34, .6); wind(s['g6'], E_['g6'], .30); X(scream(.8, 6), s['g6'], .10); [X(bell(900 + 260 * (i % 3), .2), s['g7'] + .06 * i, .12 * .9 ** i, .3 * (-1) ** i) for i in range(18)]; rattle(s['g7'], E_['g7'], .22, 17); X(hiss(.3), s['g7'], .15)
X(howl(1.5), s['g8'] + .18, .55); X(whoosh(.3), s['g8'], .25); [X(glass(.9), s['g10'] + .05 + .13 * i, .42, -.5 + .25 * i) for i in range(5)]; [X(crackfx(), s['g10'] + .06 + .13 * i, .3) for i in range(5)]; X(scream(.9, 4), s['g10'] + .3, .12)
[X(heartbeat(), s['g11'] + .1 + .55 * i, .55) for i in range(3)]; q = ate('My chicken went') + .42; bokbok(q, .55, .2, 1.15, 2); crickets(q + .35, s['g13'] - .05, .04)
horde(s['g13'], 1.6, .30); X(cheer(1.4), s['g13'] + .1, .12); [X(knock(), s['g13'] + .15 * i, .25, .5 * math.sin(i)) for i in range(5)]; X(siren(1.4), s['g14'] - .15, .10); X(whoosh(.5), s['g14'], .4); X(hiss(.4), s['g14'] + .4, .3); X(impact(.5), s['g14'] + .55, .3); horde(s['g14'] + .8, .8, .20)
# ---- 7 the Dim
X(powerdown(1.2), s['h1'] + .3, .35); X(gasp(.5), s['h1'] + .4, .3); X(rumble(1.8), s['h1'] + .2, .5); X(roar(.6, 60), s['h2'], .3); X(crackfx(), s['h2'] + .42, .6); X(impact(.8, 80, 28), s['h2'] + .42, .7); X(slide(.3, 900, 120), s['h3'], .14); crash(s['h3'] + .28, 1.); X(taiko(), s['h3'] + .28, .8)
X(roar(1.5, 48), s['h4'] - .02, .22); X(rumble(1.8), s['h4'], .4); [X(taiko(), t, .35) for t in np.arange(s['i1'], s['i12'], .8)]; [X(taiko(), t + .2, .18) for t in np.arange(s['i1'], s['i12'], .8)]
wind(s['i1'], E_['i1'], .16, 200, 1800); X(slide(1.2, 300, 1500), s['i1'] + .1, .10); X(scream(1.2, 6), s['i1'], .10); [X(pop(300 + 60 * i), s['i1'] + .75 + .09 * i, .2) for i in range(6)]
X(whoosh(.5), s['i2'] + .1, .3); X(powerdown(.6), s['i2'] + .5, .18); X(bell(1700, .3), s['i2'] + .95, .12); rattle(s['i3'], s['i3'] + .8, .10, 24); X(knock(.2), s['i3'] + .84, .8); X(pop(240), s['i3'] + .86, .3); X(bell(1500, .4), s['i3'] + .9, .12)
for n in ('i4', 'i8', 'i10'): X(whoosh(.7), s[n] + .1, .5); X(slide(.6, 1200, 240), s[n] + .1, .10)
X(crackfx(), s['i5'] + .28, .8); X(impact(.9), s['i5'] + .28, .8); X(pop(160), s['i5'] + .55, .6); X(knock(), s['i8'] + .84, .8); X(crackfx(), s['i8'] + .84, .5); X(knock(), s['i10'] + .82, .7)
X(slide(.5, 500, 160), s['i6'] + .2, .14); X(knock(.2), s['i6'] + .74, .9); X(rustle(.2), s['i6'] + .74, .4); [X(bell(2000 + 200 * i, .15), s['i7'] + .15 * i, .06, .5 * math.sin(i)) for i in range(5)]; X(snore(1.1), s['i9'] + .75, .5); X(boing(.35), s['i9'] + .3, .10); X(knock(.2), s['i11'] + .4, .7)
X(rumble(3.), s['i12'], .45); X(whoosh(.2), s['i12'] + .25, .3); X(stinger((36, 42), 1.2), s['i12'] + .3, .25); bokbok(s['i13'] + .55, .30, .2, 1.3, 2); X(impact(.7, 70, 28), s['i14'] + .3, .5); X(impact(.7, 70, 28), s['i14'] + 1.12, .5); X(roar(1., 50), s['i15'] + .1, .2)
# ---- 8 the promise
wind(s['j1'], s['j6'], .035, 200, 900); X(piano(m2f(62), 1.6), s['j1'] + .05, .16); X(piano(m2f(58), 1.8), s['j2'] + .05, .16); X(piano(m2f(65), 1.8), s['j2'] + .5, .12); X(piano(m2f(57), 1.8), s['j3'] + .05, .16); [X(heartbeat(), t, .5) for t in np.arange(s['j3'], s['j5'], .62)]; X(knock(.2), s['j4'] + .3, .7); X(whoosh(.3), s['j4'] + .35, .3); X(click(), s['j5'] + .22, 1.); X(click(), s['j5'] + .38, 1.); X(click(), s['j5'] + .54, 1.); X(riser(1.0), s['j5'] - .05, .45)
X(impact(1.8, 110, 30), s['j6'] + .13, .9); X(shimmer(2.), s['j6'] + .15, .30); X(hum2(7.0), s['j6'] + .3, .05); X(gasp(.4), s['k2'] + .1, .12); [X(heartbeat(), t, .45) for t in (s['k3'] + .1, s['k3'] + 1.2, s['k4'] + .1)]
# ---- 9 it opens
for i in range(5): X(taiko(), s['l1'] + .17 + .12 * i, .7 + .08 * i); X(crackfx()[:int(.06 * SR)], s['l1'] + .17 + .12 * i, .3)
X(riser(.8), s['l1'] + .15, .4); X(impact(2., 100, 26), s['l2'], 1.); X(crackfx(), s['l2'] + .1, .4); X(rumble(3.4), s['l2'], .8); X(impact(1.6, 80, 24), s['l3'], .8); X(roar(1.6, 40), s['l3'] + .1, .25); X(whoosh(1.), s['l4'] - .1, .4); X(pop(150), s['l5'] + .15, .8); X(pop(180), s['l5'] + .2, .7); X(impact(1.2, 70, 24), s['l5'] + .15, .8)
X(slide(.7, 500, 900), s['m1'] + .25, .08); X(whoosh(.6), s['m2'], .3); X(slide(.8, 700, 250), s['m3'], .12); X(whoosh(.5), s['m4'], .3); X(pop(900), s['m5'] - .02, .25)
[X(pop(300 + 70 * (i * 7 % 6)), s['n1'] + .08 + .055 * i, .5, .7 * math.sin(i * 2)) for i in range(10)]; [X(slide(.3, 400, 1300), s['n1'] + .1 + .11 * i, .06) for i in range(5)]; X(whoosh(.3), s['n2'], .3); X(knock(.2), s['n2'] + .3, .5); X(roar(.4, 110), s['n2'] + .4, .16); X(cheer(1.8), s['n2'] + .3, .24); X(shimmer(1.4), s['n3'] + .4, .14)
# ---- 10 the end
birds(s['o1'], s['p1'], 1, .03); X(whoosh(.5), s['o1'], .25); X(cheer(1.8), s['o1'] + .2, .18); gulls(s['o2'] + .2, .05, -.4); X(slide(.4, 900, 200), s['o3'] + .55, .16); X(pop(260), s['o3'] + .92, .4); X(laugh(.6, 5), s['o4'], .15, .3); steps(s['p1'], E_['p1'], 2.9, .22); X(rustle(.5), s['p1'] + .1, .16); X(whoosh(.2), s['p2'], .2); X(knock(), s['p2'] + .2, .3)
[X(pop(260 + 50 * (i % 5)), s['p3'] + .05 + .07 * i, .3, .6 * math.sin(i * 2)) for i in range(15)]; bokbok(s['p3'] + .3, .25, -.5, 1.1, 3); bokbok(s['p3'] + .75, .25, .5, 1.2, 2)
gulls(s['q1'] + .1, .05, .5); air(s['q1'], TOTAL, 200, 900, .05); birds(s['q1'], s['q3'], 3, .025); X(gasp(.4), s['q2'] + .16, .3); X(whoosh(.2), s['q2'] + .12, .25); X(rumble(1.8), s['q3'] + .1, .45); X(slide(1.2, 200, 420), s['q3'] + .2, .05)
q = ate('making a duck') + .06; X(quack(), q, .75, .2); X(quack(.94), q + .24, .8, .2); bokbok(s['q5'] + .30, .55, 0, 1.0, 2)
mixdown(ECHO=('m1', 'm2'), LOUD={'l1': 6})
