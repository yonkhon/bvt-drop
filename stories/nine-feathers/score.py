"""NINE FEATHERS mix.  Song (74 bpm, bar 3.2604 s): bars 0-7 music box, 8-11 band, 13-16 uneasy | silence | its own climax piece dl/clx.mp3 | the outro bars 22-24 run into bar 0."""
import mixlib as M
from mixlib import *
BAR = 3.2604; UN = 12 * BAR; SIL = S['s31'] + .05; CLX = ate('my horns fell off') + .03; SOFT = CLX + 3 * 3.2428; c_ = .03
lay(0, UN + c_, 0., .004, c_); lay(UN, SIL, 13 * BAR, c_, .5); M.SONG = dec('dl/clx.mp3'); lay(CLX, SOFT + .35, 0., .003, .45); M.SONG = dec('dl/song.mp3'); lay(SOFT, TOTAL, 22 * BAR + .06, .10, .004)
level([(0, 6.5), (S['s11'], 6.), (S['s12'], 3), (8 * BAR - .02, 3), (8 * BAR, 3.5), (S['s19'], 3.5), (UN, 0), (UN + .1, 7), (SIL, 7), (CLX - .1, -1.), (S['s34'] - .1, -1.), (S['s34'] + .4, -7.5), (S['s36'], -6.5), (S['s36'] + 1.9, -5), (SOFT, -7), (SOFT + .4, 9.), (TOTAL - .4, 9.5), (TOTAL, 9.5)])
# ---------------------------------------------------------------- places
ROOF = [('s01', 's03'), ('s13', 's13'), ('s27', 's30')]
air(0, E_['s03'], 300, 1800, .018, .003, .15, .5); air(S['s04'], E_['s07'], 400, 2600, .012, .15, .15, .4); birds(S['s04'], E_['s06'], 3, .030); birds(S['s13'], E_['s13'], 5, .035); air(S['s13'], E_['s13'], 400, 2600, .012); air(S['s15'], E_['s20'], 250, 1500, .022, .2, .3, .5); air(S['s27'], S['s31'], 250, 1500, .022, .2, .3, .5); air(S['s31'], CLX, 200, 700, .012, .3, .2, .5); air(CLX, E_['s33'], 250, 1500, .04, .05, .3, .4)
for a, b in (('s08', 's10'), ('s22', 's26'), ('s34', 's37')): air(S[a], E_[b], 120, 500, .012, .2, .2)
crickets(S['s14'], E_['s14'], .010); crickets(S['s21'], E_['s21'], .012); air(S['s38'], E_['s38'], 200, 900, .03, .15, .15, .5); air(S['s39'], TOTAL, 200, 700, .016, .2, .02, .4); crickets(S['s39'], TOTAL - .05, .010)
def flut(t, n=4, g=.2, p=0., dt=.09): [X(bf(flap(), 'high', 300), t + dt * i, g * (1 - .08 * i), p) for i in range(n)]
def fea(t, g=.10, p=0.): X(rustle(.16), t, g * .8, p); bl(88, t, .025, .9, p)
def creak(d=.35, f=210): t = tt(d); return (np.sin(2 * np.pi * np.cumsum(f * (1 + .25 * np.sin(2 * np.pi * 7 * t)) + 60 * t / d) / SR) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 31 * t))) * env(len(t), .03, .12)).astype(np.float32)
# ---------------------------------------------------------------- the rule
X(bf(flap(), 'high', 200), .0, .40, .3); X(rustle(.5), .02, .18, .2); X(whoosh(.3), .05, .20, .1); fea(S['s02'] + .5, .08, -.4)
z = S['s04']; flut(z + .05, 8, .17, .1, .27); X(laugh(.7, 5), z + .5, .035, .2); X(shimmer(1.), z + 1.0, .07); [X(step(.07, .6), z + .87 * k + .01, .10, .1) for k in (1, 2)]
z = S['s05']; X(whoosh(.18), z + .15, .16); X(pop(420), z + .45, .26, -.2); X(pop(500), z + .55, .26, .2)
z = S['s06']; X(rustle(.2), z + .1, .08); bl(79, z + .3, .05); bl(83, z + .45, .05)
z = S['s07']; X(pop(700), z + .05, .20, -.2)
for i, q in enumerate((at('one feather'), at('feather every'), at('every day'), at('day they'))): X(whoosh(.14), q - .10, .20, -.2); X(click(), q - .02, .5, -.2); X(pop(520 - 70 * i), q - .02, .30, -.2); bl((79, 76, 72, 67)[i], q, .08); fea(q + .05, .10, -.2)
z = S['s08']; X(creak(.3, 180), z + .25, .03, .3); z = S['s08b']; X(whoosh(.4), z, .08); bl(74, at('good thing') - .02, .06); bl(79, at('good thing') + .12, .05)
z = S['s09']; X(rustle(.2), z + .08, .10); [X(creak(.18, 300 + 40 * k), z + .42 + .2 * k, .05) for k in range(3)]; X(pop(240), z + 1.04, .22)
z = S['s10']; flut(z + .15, 7, .10, .4, .21); X(rustle(.2), z + .2, .08, -.2)
# ---------------------------------------------------------------- the ceiling
TC = ate('through my roof') - .30; [X(creak(.2, 150 + 20 * k), TC - .70 + .24 * k, .07, .3) for k in range(3)]; X(crackfx(), TC, .55, .3); X(impact(.7, 120, 45), TC, .55, .2); X(crackfx(), TC + .08, .30, .5); X(scream(.35, 3) if False else gasp(.3), TC + .06, .10, -.4); X(impact(.9, 90, 34), TC + .32, .75, .2); X(knock(.16), TC + .33, .5, .3); [X(knock(.08), TC + .42 + .09 * k, .30 - .04 * k, .2 + .15 * (k % 3)) for k in range(6)]; X(rustle(.8), TC + .4, .12, .2); [X(click(), TC + .7 + .11 * k, .35, .4) for k in range(5)]
z = S['s12']; X(pop(900), z + .28, .22, .3); [X(click(), z + .5 + .5 * k, .3, .5) for k in range(3)]; X(whoosh(.2), at('is this your') - .1, .12, .2); [X(knock(.05), at('ceiling') + .35 + .1 * k, .14, .5) for k in range(2)]
# ---------------------------------------------------------------- the good time
z = S['s13']; flut(z + .02, 11, .22, -.1, .095); X(slide(1.0, 900, 260), z + .02, .045, 0); X(knock(.16), z + 1.02, .75, .4); X(boing(.5), z + 1.04, .10, .4); X(impact(.5, 130, 60), z + 1.02, .45, .4); fea(z + 1.2, .14, .4); X(slide(.35, 500, 200), z + 1.42, .05, .4); X(knock(.14), z + 1.86, .30, .5)
z = S['s14']; X(hiss(.5), z + .1, .05, -.3); X(hiss(.4), z + .7, .06, -.3); X(pop(1100), z + 1.0, .26, 0); X(crunch(), z + 1.45, .22, .3); X(laugh(.6, 4), z + 1.5, .03, .3); [X(click(), z + .1 + .27 * k, .15, -.4) for k in range(7)]
z = S['s15']; flut(z + .02, 8, .30, 0, .15); X(whoosh(.9), z + .15, .22); X(shimmer(1.), z + .3, .08)
z = S['s16']; flut(z, 6, .24, 0, .24); A(bf(noise(1.6), 'band', [300, 2200]) * env(int(1.6 * SR), .1, .1), z, .05); X(gasp(.35), z + .8, .10, -.1); X(slide(.5, 700, 1300), z + 1.0, .03)
z = S['s17']; X(whoosh(.36), z - .02, .40, .4); X(impact(.5, 140, 60), z + .34, .55); X(bf(noise(.35), 'low', 900) * env(int(.35 * SR), .005, .3), z + .34, .35); X(boing(.7), z + .36, .12); X(rustle(.5), z + .36, .22)
z = S['s18']; [X(creak(.22, 240), z + .15 + .62 * k, .035, (-.3, .3)[k % 2]) for k in range(3)]; X(laugh(.9, 6), ate('washing line') + .08, .06, .3); fea(z + .3, .06)
z = S['s19']; bl(76, z + .82, .06); bl(81, z + .98, .06); X(rustle(.15), z + .5, .08); X(heartbeat(), z + .85, .30); X(heartbeat(), z + 1.45, .24); X(pop(700), z + .1, .14, .3); z = S['s20']; X(heartbeat(), z + .15, .22); X(rustle(.12), z + .4, .06)
z = S['s21']; X(snore(.8), z, .035, -.2); fea(z + .1, .08)
# ---------------------------------------------------------------- the coat
z = S['s22']; X(rustle(.5), z + .15, .20, -.3); fea(z + .95, .10, -.3); X(knock(.05), z + .85, .15, -.3); z = S['s23']; [X(rustle(.22), z + .08 + .13 * k, .20 * (1 - .05 * k), -.2 + .05 * (k % 4)) for k in range(12)]; X(bf(noise(1.4), 'band', [900, 4500]) * env(int(1.4 * SR), .1, .8), z + .1, .035, -.1); bl(65, z + .2, .06, 2.)
z = S['s24']; X(rustle(.3), z + .05, .16); X(gasp(.35), z + .95, .06); z = S['s25']; X(impact(1.0, 70, 32), at('nine left'), .42); X(pop(300), at('nine left'), .30); bl(57, at('nine left'), .10, 2.); X(snore(1.2), z + .1, .02, .3); z = S['s26']; [X(heartbeat(), z + .25 + .85 * k, .32) for k in range(3)]
# ---------------------------------------------------------------- the lie
z = S['s27']; X(impact(.8, 60, 30), at('joke'), .22); z = S['s28']; [X(rustle(.05), z + .12 * k, .06) for k in range(13)]; [X(heartbeat(), z + .2 + .7 * k, .26) for k in range(2)]; z = S['s29']; X(gasp(.3), ate('believed me') + .05, .07, .1); z = S['s30']; flut(z, 6, .20, .1, .23); flut(z + .9, 2, .07, .3, .25); fea(z + .5, .06, .3)
H1, H2 = ate('she flew home') + 1.38, ate('she flew home') + 1.86
X(creak(.12, 420), H1 - .13, .05, -.2); X(creak(.12, 460), H2 - .13, .05, .2)
for h, p in ((H1, -.3), (H2, .3)): X(knock(.14), h + .60, .85, p); X(click(), h + .60, .8, p); X(verb(knock(.09), 1.2, .5), h + .60, .35, p); X(knock(.07), h + .77, .28, p); X(knock(.05), h + .87, .14, p)
X(revswell(.5), CLX - .52, .12); X(impact(1.8, 85, 28), CLX, .70); X(shimmer(2.2), CLX + .2, .12)
# ---------------------------------------------------------------- every morning
z = S['s34']; X(rustle(.25), z + .45, .10, .2); fea(z + .6, .10, -.2); bl(83, z + .35, .06); birds(z + .6, E_['s34'], 9, .025)
z = S['s35']; d = (E_['s35'] - z) / 6; [(X(whoosh(.12), z + d * i - .06, .18), X(click(), z + d * i, .5), X(pop(560 - 45 * i), z + d * i + .02, .22), bl((84, 83, 79, 76, 74, 71)[i], z + d * i + .20, .07)) for i in range(6)]
z = S['s36']; X(rustle(.2), z + .1, .08); [X(heartbeat(), z + .5 + .8 * k, .26) for k in range(2)]; z = S['s37']; fea(z + .9, .12, .2); X(impact(1.1, 65, 30), z + 1.0, .36); X(pop(260), z + 1.0, .32); bl(60, z + 1.0, .10, 2.)
# ---------------------------------------------------------------- tonight
z = S['s38']; a0 = at("she'll try"); X(bf(flap(), 'high', 150), z + .18, .50, -.1); X(whoosh(.2), z + .15, .22); X(click(), z + .42, .5); [X(step(.08, .9), a0 + .10 + .2 * k, .24) for k in range(3)]; X(whoosh(.6), a0 + .6, .28); X(shimmer(1.2), a0 + .8, .12); A(bf(noise(1.0), 'band', [300, 1800]) * env(int(1.0 * SR), .3, .2), a0 + .75, .05)
z = S['s39']; [X(step(.09, .8), z + .08 + .28 * k, .16, -.4) for k in range(2)]; X(whoosh(.35), z + .42, .30); X(impact(.5, 95, 45), z + .85, .60, .2); X(bf(noise(.3), 'low', 700) * env(int(.3 * SR), .005, .25), z + .85, .35, .2); X(boing(.4), z + .88, .04, .2)
z = S['s40']; bl(79, z + .05, .06); bl(86, z + .15, .05); z = S['s41']; X(shimmer(1.8), z + .1, .10, .3); [bl(m, z + .3 + .22 * k, .045, 1.6, .4) for k, m in enumerate((81, 84, 88))]; X(rustle(.2), z + .15, .08); fea(S['s42'] + .6, .06, .2); bl(81, S['s42'] + .5, .04, 1.6, .3)
mixdown(LOUD=dict(s36=8.5, s34=9.))
