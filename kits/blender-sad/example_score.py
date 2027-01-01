"""EXAMPLE: the mix of FOUR SEASONS, rewritten for mixlib.  Song map (72 bpm, bar 3.333 s): 0-13.33 one guitar | 13.33 band | 46.7-50.0 silence | 50.0 climax | ~75-82 one guitar again."""
from mixlib import *
# ---------------------------------------------------------------- the song, cut on its bars
BAR = 10 / 3; BAND = 20.0; CLX = TOTAL - 6 * BAR; SOFT = TOTAL - 2 * BAR; PC = at('went out') + .02
c_ = .03; lay(0, 2 * BAR + c_, 2 * BAR, .004, c_); lay(2 * BAR, PC, 0., c_, .002); dies(PC, PC - 2 * BAR); lay(CLX, SOFT + c_, 50.0, .003, c_); lay(SOFT, TOTAL, 0., c_, .004)
AU = [(0, -7.5), (S['p03'], -7.5), (S['p08'], -9), (S['p10'], -9.5), (BAND - .02, -8.5), (BAND, -6), (S['p12'], -8), (S['p14'], -6.5), (S['p15'], -8), (S['p16b'], -7), (S['p17'], -10), (S['p20'], -9), (S['p22'], -6.5), (S['p23'], -8), (PC, -6), (PC + 1, -5), (CLX - .1, 1.), (S['p31'] - .15, 1.), (S['p31'] + .4, -5.5), (S['p33'], -5), (S['p34'], -5.5), (SOFT, -6.5), (SOFT + .3, -7.5), (TOTAL, -7.5)]
level(AU)
# ---------------------------------------------------------------- the places
PARKS = [('p01', 'p02'), ('p10', 'p13'), ('p22', 'p22'), ('p31', 'p32a'), ('p32c', 'p32c'), ('p37', 'p37')]
for i, (a, b) in enumerate(PARKS): t0, t1 = S[a], E_[b]; air(t0, t1, 400, 2600, .012, .003 if t0 == 0 else .15, .003 if t1 > TOTAL - .1 else .15, .4); birds(t0 + (.4 if t0 == 0 else 0), t1, i + 3)
air(S['p03'], E_['p04'], 200, 900, .03); crickets(S['p14'], E_['p14']); air(S['p15'], E_['p16b'], 500, 5000, .02, .15, .15, .6); air(S['p17'], E_['p19'], 250, 1100, .045, .2, .2, .5); air(S['p26'], S['p30'], 200, 700, .022, .3, .3, .4); air(S['p34'], E_['p34b'], 250, 1200, .05, .1, .15, .5); birds(S['p30'] + .9, E_['p30'], 21, .04)
for k in ('p08', 'p09', 'p32b', 'p35'): A(murmur(E_[k] - S[k]), S[k], .07)
# ---------------------------------------------------------------- shot by shot
X(shimmer(1.4), .05, .07); z = S['p03']
for q, p in zip((.55, .85, 1.10, 1.30, 1.48), (-.5, .5, 0, .6, -.6)): X(pop(300), z + q, .30, p); X(slide(.22, 700, 260), z + q, .05, p)
[X(pop(420 - 40 * i), S['p04'] + .05 + .06 * i, .16) for i in range(4)]
z = S['p05']; [(X(whoosh(.16), z + q - .08, .22), X(pop(340), z + q, .28) if i else None, bl((76, 79, 81, 83)[i], z + q + .02, .07)) for i, q in enumerate((0., .58, 1.06, 1.52))]
z = S['p06']; [X(verb(drip(800 + 90 * i), .5, .3), z + .15 + .37 * i, .16, .2) for i in range(4)]
z = S['p07']; gone(z + .12, .42); X(revswell(.4), z - .32, .10); [X(step(.08, .8), z + .95 + .39 * k, .16, .3 + .2 * k) for k in range(2)]
z = S['p08']; [X(pop(420 - 30 * i), z + .10 + .06 * i, .10) for i in range(4)]; X(knock(.06), z + 1.25, .22); X(rustle(.2), z + .6, .12); [X(step(.08, .8), S['p09'] + 1.1 + .42 * k, .15, .2 + .2 * k) for k in range(3)]
X(crunch(), S['p10'] + .62, .55, -.2); X(rustle(.18), S['p10'] + .15, .10, -.2)
z = S['p11']; [X(step(.08, 1.), z + .08 + .143 * k, .22, .7 - .15 * k) for k in range(4)]; X(whoosh(.22), z + .50, .22, .3); X(knock(.14), z + .80, .55, .2); X(boing(.35), z + .82, .05, .2); [lit(z + 1.05 + .16 * i, m, .15) for i, m in enumerate((72, 76, 79, 84))]; X(shimmer(1.), z + 1.55, .10)
g = at('stole'); X(whoosh(.16), g - .10, .35, .1); X(pop(1000), g + .05, .26, .1); X(crunch(), MK['h2'][1] + .05, .40, .2); X(whoosh(.2), S['p13'] + .62, .25, -.1)
z = S['p14']; [X(step(.07, .8), z + .10 + .36 * k, .14, (-.3, .3)[k % 2]) for k in range(8)]; X(pop(340), z + .02, .22); X(laugh(.7, 5), z + 1.9, .035, .3)
z = S['p15']; X(pop(340), z + .02, .22); X(rustle(.9), z + .1, .10, .4); X(rustle(.7), z + 1.2, .07, -.4); [X(heartbeat(), S['p16b'] + .02 + .42 * i, .42) for i in range(2)]; X(shimmer(1.1), S['p16b'] + .4, .12)
z = S['p17']; X(shimmer(1.2), z + .05, .10); gone(z + .40, .26); z = S['p18']; X(rustle(.25), z + .1, .16); bl(84, z + 1.2, .14); bl(88, z + 1.28, .12); X(pop(1200), z + 1.2, .22); X(laugh(.8, 6), S['p19'] + .5, .05, .1)
z = S['p20']; X(pop(180), z + .03, .5); X(hiss(.3), z + .05, .10); A(hum2(2.15), z + .05, .05); X(knock(.1), z + .80, .40); X(click(), z + .80, .4); X(whoosh(.25), z + 1.98, .20); X(impact(.35, 120, 60), z + 2.20, .55); X(click(), z + 2.21, .6)
z = S['p21']; X(pop(180), z, .35); A(hum2(1.0), z, .05); X(whoosh(.18), z + .28, .25); X(shimmer(.9), z + .4, .12)
z = S['p22']; d = E_['p22'] - z; [(X(click(), z + (d - .55) * i / 11, .75), bl(72 + (0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24)[i] // 2, z + (d - .55) * i / 11, .035, .5)) for i in range(11)]; X(laugh(.8, 5), z + .5, .035, -.2)
# ---------------------------------------------------------------- the power cut, the run, the last drop
X(buzz(.08), PC - .22, .06); X(impact(.9, 100, 32), PC, .70); X(powerdown(), PC, .28); [X(knock(.12), PC + .14 * i, .45, (-.5, 0, .5)[i]) for i in range(3)]
z = S['p24']; A(hum2(.14), z, .06); X(click(), z + .10, .7); X(powerdown(.5), z + .10, .16); X(gasp(.4), z + .22, .12); X(verb(drip(), .7, .5), z + .45, .28)
z, zz = S['p25'], E_['p25']; [X(step(.09, 1.1), z + .06 + .2027 * k, .34, (-.2, .2)[k % 2]) for k in range(9)]; [X(verb(drip(700 + 60 * k), .5, .3), z + .25 + .42 * k, .16, .2) for k in range(4)]; air(z, zz + .1, 250, 1500, .07, .1, .3, .3); [X(heartbeat(), z - .55 + .4167 * k, .42) for k in range(8)]; [X(gasp(.25), z + .3 + .55 * k, .05) for k in range(3)]
z = S['p26']; [X(step(.09, .9), z - .05 + .2 * k, .20 - .06 * k) for k in range(2)]; [X(gasp(.3), z + .35 + .75 * k, .04, -.3) for k in range(2)]; [X(heartbeat(), z + .3 + .75 * i, .20) for i in range(2)]
z = S['p27']; [X(heartbeat(), z + .10 + .95 * i, .34 - .1 * i) for i in range(2)]; X(revswell(1.0), z + .75, .09); X(verb(drip(620), 2.2, .9), z + 1.75, .55); gone(z + 1.78, .40); X(impact(1.4, 60, 26), z + 1.77, .45)
t_ = S['p28']; d = S['p30'] - t_; q = tt(d); A((np.sin(2 * np.pi * 2350 * q) * env(len(q), .4, .8)).astype(np.float32), t_, .006); A((np.sin(2 * np.pi * 55 * q) * env(len(q), .6, .6)).astype(np.float32), t_, .05); X(heartbeat(), S['p29'] + .35, .34); X(heartbeat(), S['p29'] + 1.35, .26)
X(revswell(.7), CLX - .72, .16); X(impact(1.6, 85, 28), CLX, .75); X(shimmer(2.4), CLX + .3, .16); [X(step(.08, .9), S['p30'] + .25 + .413 * k, .16, .2 + .1 * k) for k in range(7)]
z = S['p31']; [(X(knock(.07), z + .28 * i + .02, .42, .2), X(click(), z + .28 * i + .02, .6, .2), X(whoosh(.10), z + .28 * i - .05, .13)) for i in range(6)]; bl(79, z + 1.42, .08)
for k, m in (('p32a', 76), ('p32b', 79), ('p32c', 83)): X(whoosh(.18), S[k] - .06, .24); bl(m, S[k] + .04, .07); X(rustle(.2), S[k] + .1, .08, -.3)
z = S['p33']; d = (E_['p33'] - z) / 6; [(X(whoosh(.16), z + d * i - .07, .26), X(click(), z + d * i, .6), bl((72, 74, 76, 79, 81, 84)[i], z + d * i, .06)) for i in range(6)]
z = S['p34']; gone(z + .20, .36); X(rustle(.35), z + .35, .22); [X(rustle(.14), S['p34b'] + .15 + .42 * k, .22, .1 * k) for k in range(4)]
z = S['p35']; X(knock(.05), z + .15, .20); bl(76, z + 1.0, .05); z = S['p36']; d = (E_['p36'] - z) / 4; [(X(whoosh(.12), z + d * i - .06, .16), bl((76, 79, 81, 84)[i], z + d * i, .08)) for i in range(4)]
z = S['p37']; [X(step(.08, .8), z + .10 + .42 * k, .14, -.5 + .15 * k) for k in range(2)]; X(rustle(.35), TOTAL - .5, .10, .3)
mixdown(LOUD=dict(p30=8.))
