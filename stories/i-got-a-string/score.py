"""sound of I GOT A STRING: a sound for everything you see; the song stops dead for the string, the bus, the teacher, Nope, Hard, Good boy and He let go"""
from mixlib import *
def voiced(f, d, form, br=.15): n = len(f); ph = 2 * np.pi * np.cumsum(f) / SR; x = sum(np.sin(k * ph) / k ** .7 for k in range(1, 12)).astype(np.float32) + br * noise(d)[:n]; return sum(g * bf(x, 'band', [lo, hi]) for lo, hi, g in form).astype(np.float32)
def woof(p=1.): d = .17; t = tt(d); f = p * (330 + 240 * np.sin(np.pi * np.minimum(t / d * 1.3, 1)) - 130 * t / d); return (voiced(f, d, ((350, 1000, 1.2), (1100, 2300, .7)), .5) * env(len(t), .008, .07) * 1.2).astype(np.float32)
def whine(d=.5, p=1.): t = tt(d); f = p * (760 + 200 * np.sin(np.pi * t / d) + 14 * np.sin(2 * np.pi * 9 * t)); return (np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), .06, .2)).astype(np.float32)
def squawk(p=1.): d = .28; t = tt(d); f = p * (950 - 420 * t / d + 60 * np.sin(2 * np.pi * 34 * t)); return (voiced(f, d, ((900, 2200, 1.), (2400, 4200, .7)), .3) * env(len(t), .01, .08) * .9).astype(np.float32)
def fart(d=1.0):                                                          # a balloon losing its air
    t = tt(d); f = (170 + 60 * np.sin(2 * np.pi * 5 * t) + 110 * (t / d) ** 2); x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR) - .35) * (.6 + .4 * np.sin(2 * np.pi * 27 * t)); return (bf(x.astype(np.float32), 'band', [180, 2600]) * env(len(t), .02, .1) * .6 + bf(noise(d), 'band', [1500, 6000]) * .25 * env(len(t), .02, .1)).astype(np.float32)
def twang(f=196, d=1.2): t = tt(d); return (sum(np.sin(2 * np.pi * f * k * t * (1 + .015 * np.exp(-t * 6))) * np.exp(-t * (2.2 + k)) / k for k in range(1, 8)) * env(len(t), .002, .1)).astype(np.float32)
def creak(d=.8): t = tt(d); return (bf(np.sign(np.sin(2 * np.pi * np.cumsum(60 + 50 * t / d) / SR)).astype(np.float32), 'band', [500, 2200]) * env(len(t), .05, .2) * .5).astype(np.float32)
def growl(d=1.4, f0=55): return verb(roar(d, f0), 1.2, .35)
def horde(t, d=1.4, g=.22): [X(laugh(d, int(5 + i)), t + .07 * i, g * (.9 - .1 * i), (-.7, .6, -.2, .35)[i % 4]) for i in range(4)]
def seawash(t, d, g=.3): x = bf(noise(d), 'band', [150, 2600]) * env(int(d * SR), d * .35, d * .5); X(x, t, g)
s = S; e = E_
# ---- song
lay(0, s['a7'] + .40, 0., .005, .03); lay(s['b2'] + .1, s['b6'] + .42, 8.0, .02, .03); lay(s['c1'], s['c5'] + .02, 12.8, .02, .03)
lay(s['d1'] + .2, s['d4'] + .3, 25.6, .3, .25); lay(s['d6'], s['d9'] + .06, 16.0, .01, .03); lay(s['e2'], s['e6'] + .02, 19.2, .02, .02); lay(s['e7'], at('For four'), 24.0, .01, .03); lay(s['f1'], s['f4'] + .22, 28.8, .02, .03)
lay(s['f5'] + .9, s['g7'] + .1, 40.0, .4, .03); lay(s['g8'], s['g10'] + .30, 44.8, .01, .02)
lay(s['k1'], s['l8'] + 1.75, 64.6 - (s['l8'] + 1.75 - s['k1']), .5, .2)
lay(s['m2'], s['m4'] - .02, 3.2, .05, .03); lay(s['m5'], s['n5'] + .28, 8.0, .01, .02)
level([(0, 0), (s['d1'] - .1, -1), (s['d1'], -8), (s['d6'] - .05, -8), (s['d6'], 0), (s['f5'], 0), (s['f5'] + .5, -5), (s['g7'], -4), (s['g8'], 0), (s['k1'], 0), (s['k1'] + 1.5, 2.5), (s['l8'] + 1.7, 2.5), (s['m2'], -2), (TOTAL, -2)])
# ---- 1 everyone has one
birds(0, 7, 1, .025); steps(0, 1.2, 3., .08); X(laugh(.9, 5), .1, .12, .5); X(whoosh(.35), 0, .2); X(rustle(.3), .5, .12)
X(whoosh(.5), s['a2'], .3); X(slide(1.1, 320, 900), s['a2'] + .1, .12); X(gasp(.35), s['a2'] + .35, .25, .4); X(laugh(.5, 5), s['a2'] + .7, .14, -.2); X(boing(.4), s['a2'], .15)
X(whoosh(.35), s['a3'], .3); X(pop(240), s['a3'] + .25, .5); X(creak(.6), s['a3'] + .3, .14); X(whine(.6, .35), s['a3'] + .5, .12); X(shimmer(1.), s['a4'] + .1, .22); bl(84, s['a4'] + .15, .1); bl(88, s['a4'] + .28, .1)
[X(woof(1.05), s['a5'] + q, .5, .1) for q in (.25, .47, .95)]; X(slide(1.0, 260, 620), s['a5'] + .1, .08); [X(whoosh(.14), s['a5'] + .1 + .18 * i, .12) for i in range(6)]
X(pop(700), s['a6'] + .1, .25); X(whoosh(.25), s['a7'], .4); X(pop(420), s['a7'] + .2, .5); X(twang(262, .8), s['a7'] + .24, .22); wind(s['a7'] + .5, e['b1'], .06)
# ---- 2 they laugh, they float
X(laugh(.5, 5), s['b1'] - .02, .12, -.3); horde(s['b2'] - .05, 1.1, .26); [X(woof(1.3), s['b2'] + .1 + .16 * i, .3, .5) for i in range(4)]
[X(slide(.5, 300 + 60 * i, 800 + 60 * i), s['b3'] + .09 * i, .07, .7 * math.sin(i * 2)) for i in range(7)]; X(cheer(1.4), s['b3'], .2); wind(s['b3'], e['b4'], .06); [X(pop(300 + 70 * i), s['b4'] + .2 + .14 * i, .3, .5 * math.sin(i * 3)) for i in range(4)]; X(bell(1100, .7), s['b4'] + .1, .10); X(bell(1100, .7), s['b4'] + .35, .10)
rattle(s['b5'], s['b5'] + .75, .20, 21); X(horn(.35, (392., 494.)), s['b5'] + .12, .14); X(hiss(.45), s['b5'] + .72, .35); X(knock(), s['b5'] + .74, .4); X(bell(1500, .5), s['b5'] + .95, .12)
X(hiss(.5), s['b6'] + .05, .25); X(slide(1.25, 200, 640), s['b6'] + .1, .16); X(creak(1.0), s['b6'] + .2, .18); wind(s['b6'] + .4, e['b6'], .08); X(horn(.3, (392., 494.)), s['b6'] + 1.05, .07, .4)
# ---- 3 never let go
X(creak(.7), s['c1'] + .2, .14); X(whoosh(.2), s['c1'], .2); X(rustle(.3), s['c1'] + .5, .12); X(slide(.2, 400, 700), s['c2'] + .1, .12); X(clap(), s['c2'] + .37, .8); X(gasp(.35), s['c2'] + .36, .3)
birds(s['c3'], e['c4'], 4, .03); X(pop(500), s['c3'] + .6, .45); X(slide(1.3, 380, 1300), s['c3'] + .65, .14); X(gasp(.4), s['c3'] + .72, .28); X(whoosh(.5), s['c4'], .25); steps(s['c4'], e['c4'], 5., .14); X(scream(.7, 4), s['c4'] + .1, .07)
X(bell(1600, .2), s['c5'] + .15, .05); [X(click(), s['c5'] + .2 + .5 * i, .7, .4) for i in range(3)]; crickets(s['c5'] + .1, e['c5'], .03); X(rustle(.2), s['c5'] + .85, .08)
# ---- 4 one night
crickets(s['d1'], s['d6'], .022); X(whoosh(.4), s['d1'] - .1, .2); X(rustle(.3), s['d1'] + .3, .10); X(shimmer(1.6), s['d2'] + .1, .16); [bl(m, s['d2'] + .15 * i, .05) for i, m in enumerate((69, 76, 81))]
X(rustle(.25), s['d3'] + .05, .15); X(twang(147, 1.3), s['d3'] + .40, .60); X(whoosh(.2), s['d3'] + .3, .35); X(rumble(1.8), s['d4'] + .2, .6); X(impact(1.4, 85, 28), s['d4'] + .46, .8); X(creak(.7), s['d4'] + .2, .35); X(gasp(.45), s['d5'] + .05, .4); X(heartbeat(), s['d5'] + .4, .4)
seawash(s['d6'] - .1, 2.2, .45); X(splashfx(), s['d6'] + .15, .5); X(splashfx(), s['d6'] + .72, .6); X(impact(.7, 80, 30), s['d6'] + .72, .6); [X(woof(.62), s['d6'] + q, .7) for q in (.35, .60)]
[X(hiss(.13), s['d7'] + .05 + .19 * i, .35) for i in range(4)]; X(woof(.6), s['d7'] + .5, .7); seawash(s['d7'], 2.4, .4); [X(splashfx(), s['d8'] + .02 + .33 * i, .42, .5 * (-1) ** i) for i in range(4)]; X(scream(1.1, 5), s['d8'], .2); rattle(s['d8'], e['d8'], .16, 11); X(woof(.62), s['d8'] + .7, .5)
[X(drip(700 + 130 * (i % 3)), s['d9'] + .1 + .21 * i, .35, .4 * (-1) ** i) for i in range(6)]; birds(s['d9'], e['e1'], 6, .03); X(whine(.55), s['d9'] + .85, .16); X(slide(.12, 600, 500), s['d9'] + .4, .05)
[X(slide(.2, f, f * 1.02), s['e1'] + .85 + .2 * i, .10) for i, f in enumerate((1318, 1175, 1480))]; X(rustle(.25), s['e1'] + .1, .16)
# ---- 5 Balloon Day
X(cheer(2.2), s['e2'], .38); X(applause(1.8, 60), s['e2'], .12); X(horn(.7), s['e2'], .08); X(whoosh(.5), s['e2'], .3); [X(pop(300 + 60 * i), s['e2'] + .4 + .12 * i, .2, .6 * math.sin(i)) for i in range(6)]
[X(slide(.7, 280 + 50 * i, 900 + 70 * i), s['e3'] + .15 + .07 * i, .08, .6 * math.sin(i * 2)) for i in range(7)]; X(whoosh(.6), s['e3'] + .1, .3); X(cheer(1.1), s['e3'], .2)
X(rustle(.25), s['e4'] + .1, .2); X(pop(380), s['e4'] + .5, .4); X(whoosh(.25), s['e5'], .35); X(slide(.3, 500, 900), s['e5'], .10); X(slide(.35, 900, 200), s['e5'] + .30, .20); X(crunch(), s['e6'] - .02, 1.); X(splashfx(), s['e6'], .35); X(knock(.2), s['e6'], .8); X(drip(500), s['e6'] + .4, .2)
X(whoosh(.25), s['e7'], .25); [X(squawk(1. + .1 * i), s['e7'] + q, .38, .3) for i, q in enumerate((.15, .5, .9))]; X(pop(400), s['e7'] + .3, .25); [X(flap(), t, .45) for t in np.arange(s['e8'], s['f1'], .42)]; X(whoosh(.5), s['e8'], .35); X(laugh(.8, 6), s['e8'] + .15, .22); wind(s['e8'], e['e9'], .08); X(squawk(1.1), s['e8'] + .7, .25)
[X(bell(880 + 110 * i, .35), s['e9'] + .29 * i, .26) for i in range(4)]
X(splashfx(), s['f1'] + .12, .4, -.4); X(whoosh(.35), s['f1'] + .5, .2); X(pop(800), s['f1'] + .2, .2); X(squawk(1.25), s['f1'] + .65, .45); X(slide(.62, 1300, 260), s['f2'], .22); X(scream(.6, 3), s['f2'] + .02, .16); X(twang(110, 1.6), s['f2'] + .62, .9); X(impact(.9, 90, 30), s['f2'] + .62, .8)
X(creak(1.0), s['f3'] + .1, .5); X(riser(.6), s['f3'], .3); X(impact(1.8, 80, 24), s['f3'] + .58, 1.); X(rumble(2.), s['f3'] + .3, .8); X(whoosh(.5), s['f3'] + .3, .5); X(slide(.2, 700, 200), s['f4'], .15); X(knock(.2), s['f4'] + .22, .9); X(impact(.6), s['f4'] + .22, .5); X(boing(.4), s['f4'] + .3, .18); X(squawk(.8), s['f4'] + .7, .2, .5)
# ---- 6 the sea
seawash(s['f5'] - .1, 2.4, .9); X(rumble(3.4), s['f5'], 1.); X(splashfx(), s['f5'] + .3, .5); X(growl(1.6, 52), s['f5'] + 1.0, .65); X(gasp(.4), s['f5'] + .85, .2)
[X(taiko(), t, .5) for t in np.arange(s['g1'], s['g7'], .8)]; [X(taiko(), t + .2, .28) for t in np.arange(s['g1'], s['g7'], .8)]; X(growl(1.6, 46), s['g1'], .5); seawash(s['g1'], 3.0, .6); X(whoosh(.8), s['g2'], .4)
X(scream(1.2, 7), s['g3'], .20); [X(slide(.8, 260 + 40 * i, 1100 + 80 * i), s['g3'] + .12 + .04 * i, .09, .7 * math.sin(i * 2)) for i in range(9)]; X(whoosh(.6), s['g3'] + .1, .5); wind(s['g3'], e['g5'], .08); X(rumble(1.8), s['g4'] + .3, .8); seawash(s['g4'] + .3, 1.6, .7); X(gasp(.5), s['g4'] + .6, .35); X(growl(.9, 50), s['g4'] + .7, .4)
X(impact(.9), s['g5'] + .62, .9); X(boing(.6), s['g5'] + .62, .45); X(verb(bell(330, 1.8), 1.4, .4), s['g5'] + .62, .45); X(verb(bell(330, 1.8), 1.4, .4), s['g6'] + .55, .2); X(creak(.8), s['g6'] + .1, .4); X(hiss(.7), s['g6'] + .3, .2); X(whine(.5, .5), s['g6'] + .4, .2)
X(fart(1.0), s['g7'] + .08, .95); X(pop(150), s['g7'] + .06, .7); X(scream(.8, 2), s['g7'] + .2, .14); X(fart(.85), s['g8'] + .02, .5, -.4); X(fart(1.15), s['g9'] + .02, .55, .3); [X(whoosh(.3), s['g9'] + q, .5, (-.5, .5, 0)[i]) for i, q in enumerate((0, .35, .75))]; X(scream(.9, 2), s['g9'] + .1, .12); [X(bell(700 + 200 * i, .3), s['g9'] + .24 * i, .16) for i in range(3)]
X(slide(.32, 1100, 180), s['g10'], .22); X(splashfx(), s['g10'] + .30, 1.); X(knock(.2), s['g10'] + .30, .9); X(bell(240, .9), s['g10'] + .32, .4); [X(bub_, s['g10'] + .7 + .16 * i, .25) for i, bub_ in enumerate((drip(300), drip(360), drip(280), drip(420)))]; X(fart(.35), s['g10'] + 1.1, .12)
# ---- 7 down here
wind(s['h1'], s['i5'], .05, 200, 1200); X(rumble(6.), s['h1'], .28); X(piano(m2f(65), 1.8), s['h1'] + .05, .22); X(piano(m2f(69), 1.8), s['h1'] + .65, .18); X(shimmer(1.2), s['h1'] + .75, .14); X(slide(.9, 380, 900), s['h1'] + .8, .06); X(piano(m2f(72), 1.8), s['h2'] + .1, .2); X(piano(m2f(62), 2.), s['h3'] + .05, .22); X(piano(m2f(57), 2.), s['h4'] + .05, .22)
seawash(s['h3'], 1.6, .4); X(growl(1.2, 44), s['h6'], .55); X(rumble(1.4), s['h6'], .6); seawash(s['h5'], 1.8, .5)
X(rustle(.3), s['i1'] + .1, .12); [X(heartbeat(), t, .55) for t in np.arange(s['i1'] + .3, s['i5'], .72)]; X(piano(m2f(60), 2.), s['i2'], .2); X(piano(m2f(58), 2.), s['i3'], .2); X(whine(.7, .9), s['i4'] + .45, .13, -.3); X(piano(m2f(53), 2.2), s['i4'], .22); [X(drip(700), s['i4'] + .3 * i, .2) for i in range(4)]
X(heartbeat(), s['i5'] + .1, .8); X(heartbeat(), s['i5'] + .62, .9); X(whoosh(.3), s['i6'] + .22, .6); X(twang(73, 2.2), s['i6'] + .42, 1.3); X(impact(2., 105, 26), s['i6'] + .42, 1.1); X(crackfx(), s['i6'] + .44, .6); X(rumble(2.2), s['i6'] + .5, .6)
X(twang(98, 1.6), s['i7'], .35); X(riser(1.2), s['i7'], .22); X(hum2(1.2), s['i7'], .08)
# ---- 8 he does have a balloon
A(verb(pad([m2f(m) for m in (53, 60, 65, 69)], 4.6, 1300, 1.2, 1.2), 1.6, .4), s['j1'] - .1, .30); X(whoosh(1.2), s['j1'], .4); wind(s['j1'], e['j2'], .08); X(shimmer(2.4), s['j1'] + .8, .30); [bl(m, s['j1'] + .9 + .16 * i, .09) for i, m in enumerate((77, 81, 84, 89))]; X(shimmer(1.8), s['j2'] + .1, .22); X(rumble(3.4), s['j2'] + 1.0, .7); X(creak(1.2), s['j2'] + 1.3, .25)
X(whoosh(1.2), s['k1'], .8); X(rumble(4.4), s['k1'], .8); X(impact(2.2, 70, 22), e['k1'] - .15, 1.); X(gasp(.6), s['k2'] + .1, .35); X(splashfx(), s['k3'] + .05, .5); X(pop(260), s['k3'] + .1, .4); X(bell(500, .5), s['k3'] + .2, .15); X(hum2(3.), s['k3'], .06); X(creak(.9), s['k4'] + .2, .2); X(whine(.35, .4), s['l0'] + .05, .30)
steps(s['l1'], e['l2'], 4.6, .30); [X(whoosh(.35), s[n], .35) for n in ('l1', 'l2')]; X(growl(1.1, 48), s['l2'] + .05, .4); X(whoosh(1.4), s['l3'], .8); X(rumble(1.8), s['l3'], .6); [X(crackfx(), s['l3'] + .15 + .13 * i, .28, .5 * math.sin(i)) for i in range(7)]; [X(knock(), s['l3'] + .2 + .11 * i, .3) for i in range(9)]
X(whoosh(.8), s['l4'], .9); X(whoosh(.6), s['l5'], 1.); X(scream(.6, 5), s['l5'], .12); X(whoosh(1.0), s['l6'], .9); X(whoosh(.7), s['l6'] + .5, .7); X(creak(.6), s['l6'] + .3, .3); X(whoosh(.5), s['l7'] + .1, 1.); X(impact(1.4, 100, 28), s['l7'] + .28, .9); X(twang(98, 1.2), s['l7'] + .3, .5); X(slide(1.8, 900, 260), s['l8'] + .05, .12); X(whoosh(1.4), s['l8'], .6); X(rustle(1.2), s['l8'] + .3, .12)
# ---- 9 good boy
seawash(s['m1'] - .2, 1.4, .4); X(slide(.25, 500, 260), s['m1'] + .02, .12); [X(click(), s['m1'] + q, .9) for q in (.60, .70)]; X(whine(.5, .45), s['m1'] + .78, .30); seawash(s['m2'], 1.2, .55); X(whoosh(.7), s['m2'] + .1, .5); X(woof(.55), s['m2'] + .85, .8)
[X(splashfx(), s['m3'] + .02 + .42 * i, .5 - .07 * i) for i in range(5)]; [X(woof(.6), s['m3'] + q, g) for q, g in ((.15, .7), (.4, .6), (1.0, .45), (1.25, .35))]; [X(whoosh(.14), s['m3'] + .185 * i, .16) for i in range(10)]; X(rustle(.2), s['m4'] + .45, .18); X(whine(.3, 1.1), s['m4'] + .75, .10, .4)
X(cheer(2.2), s['m5'] - .02, .5); X(applause(2.0, 80), s['m5'], .2); [X(pop(300 + 60 * i), s['m5'] + .1 + .08 * i, .25, .6 * math.sin(i * 2)) for i in range(9)]
# ---- 10 one second
X(cheer(1.4), s['n1'], .18); X(shimmer(1.6), s['n1'] + .1, .2); X(creak(.8), s['n1'] + .5, .10); X(murmur(1.5), s['n2'], .4); steps(s['n2'], e['n2'], 2.4, .12); [X(gasp(.25), s['n2'] + .3 + .4 * i, .08, .5) for i in range(3)]; X(rustle(.3), s['n3'] + .9, .22); X(pop(500), s['n3'] + 1.15, .25); X(creak(.5), s['n4'] + .1, .10); X(whoosh(.2), s['n4'] + .85, .15)
X(pop(620), s['n5'] + .30, .7); X(slide(1.6, 420, 1900), s['n5'] + .34, .16); X(gasp(.4), s['n5'] + .85, .25); wind(s['n5'] + .4, TOTAL, .05); crickets(s['n6'], s['n6'] + 1.1, .03)
seawash(s['n7'] - .3, 1.5, .5); [X(woof(.62), s['n7'] + q, g) for q, g in ((.12, .5), (.36, .42), (.95, .28))]; [X(slide(.07, 500 + 80 * (i % 3), 300), s['n7'] + .1 + .13 * i, .12, .6 * math.sin(i * 2)) for i in range(13)]; gulls(s['n7'] + .4, .06, -.5); X(tromb(233, .3), s['n7'] + 1.05, .16); X(tromb(185, .55), s['n7'] + 1.38, .18)
mixdown(LOUD={'l3': 8, 'l1': 8, 'l2': 8, 'l6': 8, 'l7': 8, 'l8': 8})
