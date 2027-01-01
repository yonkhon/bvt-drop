"""I GOT A STRING: in this town everyone is born with a balloon.  Jake only got a string .. the moon hangs on the other end."""
from kit import *
from balloons import *; import balloons
from town import COAST
from shadows import noshade
# ---------------------------------------------------------------- people
MIA = person('mia', '#5DB6A0', '#3A4A66', hair='bob', hcol='#7A3E2A', skin='#EFC09A'); DEX = person('dex', '#D8483E', '#23283C', hair='messy', hcol='#1D1A22', skin='#C98E62', shoe='#F2C24E', size=1.06)
wear(DEX, 'tor', Buf().box((.78, .05, .12), T(0, -.20, .42), '#F2C24E'), 'stripe')
TEA = person('teach', '#8A6A4A', '#4B5563', hair='short', hcol='#D8D4CC', skin='#E8B08A'); TE0 = person('teach0', '#8A6A4A', '#4B5563', hair='messy', hcol='#6B4426', skin='#E8B08A'); TE0.fc = 'crowd3'
wear(TEA, 'tor', Buf().box((.13, .05, .52), T(0, -.20, .42), '#C8453A'), 'tie'); wear(TE0, 'tor', Buf().box((.13, .05, .52), T(0, -.20, .42), '#C8453A'), 'tie')
KID = person('kid', '#F0D060', '#3E8AC8', hair='pig', hcol='#D9A24A', skin='#F2C8A4', size=.68); BAB = person('baby', '#8FD0F0', '#8FD0F0', hair=None, skin='#F2C8A4', size=.62); BAB.fc = 'kid'; MUM = person('mum', '#E8A24A', '#3A4A66', hair='pony', hcol='#5A3622', skin='#EDB98A'); MUM.fc = 'mia'
wear(BAB, 'head', Buf().rev([(.25, .30), (.262, .36), (.24, .46), (.15, .54), (.001, .57)], np.eye(4), '#F6F1E4').sph(.07, T(0, 0, .60), '#8FD0F0'), 'cap')
CR = crowd(14, 9)
# ---------------------------------------------------------------- frames
P = town.PLAZA; R = town.roof_frame() @ T(0, 1.5, 0); JT = T(-62, COAST - 2, 5.06); JE = JT @ T(0, -45, 0); QB = T(-62, COAST + 3.2, 5.07); SQ = T(0, town.SCH[1] + 12, town.SCH[2] + .02); TW = P @ T(-7, 26, 0); L0 = town.LOOK
FAR = dict(fn=200, ff=1700)
# ---------------------------------------------------------------- helpers
def up(k='r', f=2.45, o=.16, e=.35): return {k + 'a': (f, o, e, 0)}                                     # one hand up, holding a string
def fly(T_, seed=0, k='r'): w = T_ * 3.1 + seed * 1.9; o = 'l' if k == 'r' else 'r'; return {k + 'a': (2.95, .12, .08, 0), o + 'a': (.5 + .3 * math.sin(w), .55, .5, 0), 'rl': (.35 + .35 * math.sin(w), .10, .55), 'll': (.35 - .35 * math.sin(w), .10, .75), 'roll': .08 * math.sin(w * .7), 'hair': .05}
def hb(av, kind, T_, seed=0, k='r', L=1.6, size=1., **o): return bal(kind, av.hand(k), T_, seed, L, size, **o)
def js(T_, k='r', d=(.0, 10., 60.), r=.021, slack=.10, h=None):
    """his red string: up and away, nothing on it"""
    h = np.array(J.hand(k) if h is None else h, float); d = np.array(d, float); n = nrm(d); q = [h + n * t + np.array((slack * math.sin(t * 1.7 + T_ * 2.5), slack * .6 * math.cos(t * 1.4 + T_ * 2), 0)) * min(1, t) * max(0, 1 - t / 7) for t in np.linspace(0, 7, 22)]; return rope(q + [h + d], r, 'segr')
def folkb(F, L_, T_, L=1.5):
    """L_ = (person, x, y, yaw, balloon or None, pose, face, how high)"""
    o = []
    for i, (a, x, y, yw, kd, p, f, z) in enumerate(L_): a.pose(F, x=x, y=y, **{**p, 'z': p.get('z', 0) + z, 'yaw': yw, 'face': f}); o += draw(a) + (hb(a, kd, T_, i, 'r', L, .8) if kd else [])
    return o
def dog(F, T_, run=0., wag=1., wet=False, balloon=False): o = pet('dog', F, T_, run, wag); return o + (bal('b_bone', fr(F, 0, .1, .66), T_, 3, 1.0, .8) if balloon else [])
def sea(T_, D=95., H=34., mood='angry', a=0., dz=0., x=0., base=JT, tail=False, sq=1., **k): dyn('wave', wavebuf(T_, mood, **k)); M = base @ T(x, -D, -5.2 + dz) @ RZ(PI + a) @ S(H / sq ** .5, H / sq ** .5, H * sq); tail and dyn('wtail', tailbuf(T_)); return [('wave', M, None, 0)] + ([('wtail', M, None, 0)] if tail else [])
def spray(c, T_, n=40, R_=20, H=14, k=1.): return [('drop', T(c[0] + R_ * (hh(i, 1) - .5) * 2, c[1] + R_ * (hh(i, 2) - .5), c[2] + H * (4 * v * (1 - v))) @ S(k * (1.2 + 2 * hh(i, 4)) * (1 - v)), None, 0) for i, v in enumerate([(T_ * 1.1 + hh(i, 3)) % 1 for i in range(n)])]
def bunt(F, w=9., z=4.6, seed=0):
    o = [line(fr(F, -w, 0, 0), fr(F, -w, 0, z + .3), .05), line(fr(F, w, 0, 0), fr(F, w, 0, z + .3), .05)]
    for i in range(17): t = (i + .5) / 17; o.append(('flg%d' % ((i + seed) % 4), F @ T(-w + 2 * w * t, 0, z - 1.0 * 4 * t * (1 - t) * .9)))
    return o + sagline(fr(F, -w, 0, z), fr(F, w, 0, z), .9, 12, .015, 'seg')
for i_, c_ in enumerate(('#E84A3E', '#F6C23E', '#3E8AC8', '#6FBF4A')): geometry('flg%d' % i_, Buf().raw([(-.3, 0, 0), (.3, 0, 0), (0, 0, -.6)], [(0, -1, 0)] * 3, np.zeros((3, 2)), [(0, 1, 2)], np.eye(4), c_, em=.1))
geometry('mbit', Buf().sph((.05, .04, .05), np.eye(4), '#F2414A', em=.15)); geometry('sdrop', Buf().sph(.075, np.eye(4), '#F2862E', em=.25)); geometry('wetdk', Buf().cyl(1., .01, np.eye(4), '#7F9CB4')); geometry('lid', Buf().cyl(.7, .05, np.eye(4), '#8A94A4').sph(.08, T(0, 0, .06), '#23283C'))
def yw(x, y): return math.atan2(-x, y)
S0 = lambda n: next(s['t0'] for s in SH if s['name'] == n)
# ================================================================= 1. everyone has a balloon
@shot('a1', 0.)
def a1(T_, u, d):
    sky('day'); F = street(44); k = ease(u / d); J.pose(F, x=-.42, y=0, **{**idle(T_), **up('l', 2.2, .22, .55), 'hy': -.25 + .25 * EZ['back'](ramp(u, .55, .85)), 'face': 'upsad' if u < .6 else 'plead', 'ln': .04, 'sq': 1 + .03 * math.sin(T_ * 9)})
    L = [(CR[0], 1.25, 2.6, .15, 'b_heart', walk(T_ * 9), 'haha', 0), (CR[3], -2.0, 3.4, -.1, 'b_yel', {**walk(T_ * 9 + 1), **up()}, 'grin', 0), (CR[5], 2.6, 5.4, .1, 'b_fish', {**walk(T_ * 9 + 2), **up()}, 'haha', 0), (CR[7], .2, 7.0, 0, 'b_grn', fly(T_, 1), 'grin', .8 + 1.3 * u), (CR[9], -2.4, 9.5, 0, 'b_rocket', fly(T_, 2), 'smile', 1.6 + 1.5 * u), (CR[11], 2.1, 12, 0, 'b_cat', fly(T_, 3), 'smile', 3 + 1.5 * u), (CR[2], -.6, 16, 0, 'b_red', fly(T_, 4), 'smile', 4.4 + 1.5 * u)]; L = [(a, x, y - .9 * u, w, b, {**p, **(up('r') if z == 0 else {})}, f, z) for a, x, y, w, b, p, f, z in L]
    return hill() + draw(J) + js(T_, 'l', (.6, 8, 60)) + folkb(F, L, T_), mv(fr(F, -.9 + .9 * k, -3.5 + .2 * k, 1.35), fr(F, .05, 0, 2.05), 54, roll=.03)
@shot('a2', at('is born') - .04)
def a2(T_, u, d):                                                   # the baby takes off
    sky('day'); F = street(66); z = .15 + 1.7 * ease(u / d); M = F @ T(-.1, 0, z) @ RY(.12 * math.sin(T_ * 5)) @ RX(-.10); BAB.pose(M, **{**SIT, 'z': .42, 'face': 'grin', 'ra': (2.7, .3 + .3 * math.sin(T_ * 17), .2, 0), 'la': (2.7, .3 + .3 * math.sin(T_ * 15), .2, 0)}); MUM.pose(F, x=1.35, y=.5, yaw=-.7, z=.25 * abs(math.sin(T_ * 9)), **{**reach(.9), 'face': 'pop'}); return hill() + [('pram', M)] + draw(BAB, MUM) + bal('b_heart', fr(M, 0, .5, 1.15), T_, 2, 1.5, 1.7) + dust(fr(F, 0, 0, .1), u, 0, 8, .16, 2), mv(fr(F, -1.6 + 1.2 * u, -5.6, .9 + .5 * u), fr(F, .3, 0, 1.6 + .9 * z * .7), 56, roll=-.05)
@shot('a3', at('Dex') - .04)
def a3(T_, u, d):
    sky('day'); F = street(70); q = EZ['back'](ramp(u, .1, .35)); DEX.pose(F, x=-.55, **{**idle(T_), 'ra': (mix(1., 2.6, q), .2, .3, 0), 'la': (.35, .75 * q, 1.9 * q, 0), 'yaw': .15, 'hp': .12, 'face': 'smirk', 'sq': 1 + .05 * math.sin(PI * ramp(u, .1, .35))}); k = ease(u / d); return hill() + draw(DEX) + hb(DEX, 'b_whale', T_, 1, 'r', 1.15, 1.25 * mix(.8, 1., q), yaw=.35, pitch=.42), mv(fr(F, 1.3 - .7 * k, -6.4 + .5 * k, .55), fr(F, .1, 0, 2.7), 58, roll=.06 - .05 * k)
@shot('a4', at('Mia') - .04)
def a4(T_, u, d): sky('day'); F = P @ T(0, -9, 0); MIA.pose(F, x=.1, **{**idle(T_), **up('l'), 'z': .10 * abs(math.sin(T_ * 6)), 'hr': .12, 'face': 'smile', 'ra': (.9, .3, 1.5 + .4 * math.sin(T_ * 12), 0)}); return hill() + draw(MIA) + hb(MIA, 'b_star', T_, 2, 'l', .95, .95) + folkb(F, [(CR[4], -2.8, 5, .3, 'b_org', {**walk(T_ * 9), **up()}, 'smile', 0), (CR[6], 3.0, 6, -.3, 'b_blu', {**walk(T_ * 9), **up()}, 'smile', 0)], T_), orbit(fr(F, .1, 0, 2.05), 5.2, .55, -.25, -.5, ease(u / d), 56)
@shot('a5', at('Even the dog') - .04)
def a5(T_, u, d): sky('day'); F = street(86); z = .15 + 1.0 * EZ['io'](u / d) + .08 * math.sin(T_ * 7); M = F @ T(0, 0, z) @ RZ(-.75) @ RY(.06 * math.sin(T_ * 5)); return hill() + pet('dog', M, T_, 1., 1.) + bal('b_bone', fr(M, 0, .05, .66), T_, 1, .85, 1.0) + folkb(F, [(CR[8], 2.2, 3.4, .2, 'b_pnk', {**clapping(T_)}, 'grin', 0)], T_), mv(fr(F, -.7 + .5 * u, -3.4, .55 + .3 * u), fr(F, .05, 0, .95 + .72 * z), 50)
@shot('a6', at('And me') - .05)
def a6(T_, u, d): sky('day'); F = street(44); J.pose(F, **{**idle(T_), 'face': 'grin' if u < .55 else 'side', 'hr': .10, 'ra': (.35, -.25, 1.2, 0), 'la': (.35, -.25, 1.2, 0), 'sq': 1 + .04 * math.sin(PI * ramp(u, .1, .4))}); return hill() + draw(J) + folkb(F, [(CR[0], -1.7, 3.5, .3, 'b_heart', {**idle(T_), **up()}, 'grin', 0), (CR[3], 1.9, 3.7, -.3, 'b_yel', {**idle(T_, 2), **up()}, 'side', 0)], T_), close(J, .28 - .35 * ease(u / d), 2.5 - .35 * ease(u / d), -.05, 42)
@shot('a7', at('I got a') - .04)
def a7(T_, u, d):                                                   # up the string .. and there is nothing
    sky('day'); F = street(44); q = EZ['back'](ramp(u, .02, .24)); k = ease(ramp(u, .35, 1.2)); J.pose(F, x=-.15, **{**idle(T_), 'ra': (mix(.6, 2.75, q), .15, .2, 0), 'face': 'smile' if u < .75 else 'sadsmile', 'hp': .35 * k, 'sq': 1 + .06 * math.sin(PI * ramp(u, .02, .24))}); return hill() + draw(J) + js(T_, 'r', (.2, 14, 60), .024, .16) + folkb(F, [(CR[0], -2.0, 3.5, .3, 'b_heart', {**idle(T_), **up()}, 'pop', 0), (CR[3], 1.9, 3.7, -.3, 'b_yel', {**idle(T_, 2), **up()}, 'blank', 0), (CR[5], 2.7, 6, -.2, 'b_fish', {**idle(T_, 3), **up()}, 'side', 0)], T_), mv(fr(F, .5, -5.2 - .8 * k, .9), lerp(fr(F, -.1, 0, 1.9), fr(F, -.2, 1.5, 6.2), k * .75), 56)
# ================================================================= 2. they laugh, they float
@shot('b1', MK['d1'][0] - .06)
def b1(T_, u, d): sky('day'); F = street(47); J.pose(F, x=1.0, y=-.7, yaw=PI + .4, **{**idle(T_), **up('r', 2.2, .3, .5), 'face': 'sad'}); DEX.pose(F, x=-.35, y=1.2, yaw=.2, **{**laugh(T_, .5), 'ln': -.05, 'hp': .30 if u < .8 else .05, 'la': (2.35, -.55, 1.55, 0), 'ra': (1.7, .1, .1, 0) if u > .75 else (.4, .5, 1.6, 0), 'face': 'up' if u < .35 else tk(T_, *MK['d1'], 'grin', 'haha')}); return hill() + draw(J, DEX) + js(T_, 'r', (6, 10, 60)) + folkb(F, [(CR[5], 1.7, 3.0, -.35, 'b_fish', {**laugh(T_, 1, 2)}, 'haha', 0), (CR[2], -2.1, 3.4, .3, 'b_red', {**laugh(T_, 1, 1)}, 'haha', 0)], T_), mv(fr(F, 1.1 - .5 * u, -5.0 + .4 * u, 2.2), fr(F, .05, 1, 1.75), 50, roll=.03)
@shot('b2', MK['d1'][0] + 1.25)
def b2(T_, u, d):                                                   # the whole street, the dog too
    sky('day'); F = street(47); k = ease(u / d); J.pose(F, y=-1.2, **{**idle(T_), **up('l'), 'cr': .05, 'hp': -.25, 'face': 'sad'}); L = [(CR[i], x, y, yw(x, -(y + 1.2)) * .0 + (-.4 if x > 0 else .4), kd, {**laugh(T_, 1.3, i), **(point('r' if x < 0 else 'l', .0) if i % 2 else {})}, 'haha', 0) for i, x, y, kd in ((0, -1.7, 1.0, 'b_heart'), (1, 1.75, .8, 'b_blu'), (2, -.7, 2.6, 'b_red'), (3, .8, 2.8, 'b_yel'), (5, -2.4, 3.4, 'b_fish'), (6, 2.5, 3.4, 'b_cat'))]; return hill() + draw(J) + js(T_, 'l') + folkb(F, L, T_) + dog(F @ T(1.35, -1.5, .25 + .12 * abs(math.sin(T_ * 12))) @ RZ(-.7), T_, .4), mv(fr(F, -1.6 + 1.4 * k, -6.9, 3.0 - .7 * k), fr(F, 0, 0, 1.5), 54)
@shot('b3', at('Everyone floats') - .04)
def b3(T_, u, d):                                                   # a street full of people taking off
    sky('day'); F = street(150); k = ease(u / d); L = [(CR[i % 14], -2.6 + 5.2 * hh(i, 1), 13 - 4.6 * i + 2 * hh(i, 2), .2 * math.sin(i), KIND[i % 11], fly(T_, i), ('grin', 'smile', 'haha', 'proud')[i % 4], 1.6 + 1.1 * i + 2.6 * u) for i in range(9)]; return hill() + folkb(street(150, 0, True), L, T_, 1.4), mv(fr(street(172, 0, True), 1.6 - 2.4 * k, 0, 4.0 + 3.0 * k), fr(street(150, 0, True), 0, 0, 6.4 + 1.5 * k), 60, roll=.05 - .08 * k, sr=40)
@shot('b4', at('to school') + .02)
def b4(T_, u, d):                                                   # and landing at school
    sky('day'); F = SQ @ RZ(PI); k = ease(u / d); L = [(CR[i], (-1.5, 1.2, -2.8, 2.9, .1)[i % 5], (2.5, 4.5, 8, 9, 13)[i % 5] - 3.2 * u, 0, KIND[(i * 3) % 11], fly(T_, i), ('grin', 'haha', 'smile')[i % 3], max(0, (.9, 2.0, 3.2, 4.4, 5.6)[i % 5] - 1.7 * u)) for i in range(5)]; return hill() + folkb(F, L, T_, 1.4) + dust(fr(F, -1.5, 1.2, .1), u, .5, 9, .14, 2), mv(fr(F, -.8 + 1.4 * k, -4.4, 1.0), fr(F, 0, 5, 3.6 - .8 * k), 60)
@shot('b5', at('I take the') - .04)
def b5(T_, u, d):
    sky('day'); F = street(100, 0, True); q = EZ['out'](ramp(u, -.1, .75)); M = street(100 - 13 * (1 - q), -.9) @ RX(-.05 * math.sin(PI * ramp(u, .55, .95))); J.pose(F, x=1.75, y=-2.9, yaw=-.45, **{**idle(T_), **up('l'), 'hy': -.4 * (1 - ramp(u, .3, .6)), 'face': 'grin' if u > .4 else 'smile'}); return hill() + [('bus', M), ('busbal', M @ T(0, 0, 3.7)), ('busstop', F @ T(2.75, -1.2, .05))] + draw(J) + js(T_, 'l', (4, 8, 60)) + [line(fr(M, x, y, 2.6), fr(M, x * .3, y * .5, 4.2), .03) for x in (-1, 1) for y in (-2.3, 2.3)] + dust(fr(M, 0, -3, .1), u, .5, 7, .14, 2), mv(fr(F, 2.9 - .6 * u, -9.0 + .3 * u, 1.4), fr(F, .55, -2, 1.75), 58, sk=shk(u, .72, .05))
@shot('b6', at('The bus floats') - .10)
def b6(T_, u, d):                                                   # the bus goes up without him
    sky('day'); F = street(100, 0, True); z = 5.2 * ease(ramp(u, .05, 1.45)) ** 1.1; M = street(100, -.9) @ T(0, 0, z) @ RY(.06 * math.sin(T_ * 4)) @ RX(-.10 * ramp(u, 0, .5)); J.pose(F, x=1.55, y=-3.4, yaw=PI - .35 if False else -.35, **{**idle(T_), **up('l'), 'hy': .5 * ramp(u, .2, .4), 'hp': .55 * ramp(u, .3, .9), 'face': 'pop' if u < .9 else 'blank'}); return hill() + [('bus', M), ('busbal', M @ T(0, 0, 3.7)), ('busstop', F @ T(2.75, -1.2, .05))] + draw(J) + js(T_, 'l', (4, 8, 60)) + [line(fr(M, x, y, 2.6), fr(M, x * .3, y * .5, 4.2), .03) for x in (-1, 1) for y in (-2.3, 2.3)] + dust(fr(F, -.9, 0, .1), u, .1, 12, .16, 3), mv(fr(F, 3.0 - .5 * u, -9.6, .7), fr(F, .4, -1.5, 2.0 + .52 * z), 62, roll=-.04)
# ================================================================= 3. never let go
@shot('c1', at('And you never') - .04)
def c1(T_, u, d): sky('day'); F = street(118); KID.pose(F, **{**idle(T_), 'face': 'grit', 'cr': .03, 'ln': -.05 + .02 * math.sin(T_ * 20)}); g = KID.at('tor', 0, -.56, .50); KID.grab('r', g + (0, 0, -.05)); KID.grab('l', g + (0, 0, .12)); return hill() + draw(KID) + bal('b_cat', g + (0, 0, -.12), T_, 1, 1.35, .9), mv(fr(F, -.5 + .4 * u, -2.5 + .2 * u, 1.15), fr(F, 0, 0, 1.25 + .1 * u), 46, roll=.04)
@shot('c2', at('ever let go') + .30)
def c2(T_, u, d):                                                   # she tries, mum is faster
    sky('day'); F = street(118); q = EZ['snap'](ramp(u, .30, .42)); KID.pose(F, x=-.35, **{**idle(T_), 'la': (2.3, .2, .3, 0), 'hp': .3 * q, 'face': 'sly' if u < .3 else 'pop'}); h = KID.hand('l'); MUM.pose(F, x=.85, y=.25, yaw=-.55, **{**idle(T_), 'ln': .3 * q, 'face': 'calm' if u < .25 else 'yell'}); MUM.grab('r', lerp(MUM.at('tor', -.5, -.4, .3), h, q)); z = .12 * math.sin(PI * ramp(u, .1, .38)); return hill() + draw(KID, MUM) + bal('b_cat', h + (0, 0, z), T_, 1, 1.0, .9) + burst(h, fr(F, 0, -5, 1.5), u, .38, 10, .8), mv(fr(F, .5 - .3 * u, -4.2, 1.25), fr(F, .2, 0, 1.55), 50, sk=shk(u, .38, .07))
@shot('c3', at('My teacher') - .04)
def c3(T_, u, d):                                                   # long ago, on the hill
    sky('golden'); F = L0 @ T(-5, 2.8, 0); q = EZ['back'](ramp(u, .55, .72)); TE0.pose(F, **{**idle(T_), 'ra': (2.6 - .2 * q, .2 + .25 * q, .25, .5 * q), 'face': 'smile' if u < .6 else 'pop', 'hp': .4 * q}); h = TE0.hand('r'); z = max(0, u - .6); return hill() + draw(TE0) + bal('b_rocket', h + (.2 * z, 0, 3.8 * z ** 1.3), T_, 1, 1.0, 1.0), mv(fr(F, 1.3 - .5 * u, -4.9, 1.2), fr(F, 0, 0, 2.05 + .5 * ramp(u, .6, 1.2)), 54, roll=-.04)
@shot('c4', at('In nineteen') - .04)
def c4(T_, u, d): sky('golden'); F = L0 @ T(-5, 2.8, 0); TE0.pose(F, **{**idle(T_), 'ra': (2.9, .2, .1, 0), 'la': (2.9, .2, .1, 0), 'hp': .9, 'ln': -.12, 'z': .25 * abs(math.sin(T_ * 9)), 'face': 'yell'}); return hill() + draw(TE0) + bal('b_rocket', fr(F, -.25 + .2 * u, -1.0, 3.6 + 3.4 * u), T_, 1, 1.0, 1.0), mv(fr(F, 1.1, -3.6, 9.2 + 1.0 * u), fr(F, .1, 0, 1.0 + 1.2 * u), 56, roll=.2 * u, sr=30)
@shot('c5', at('He still') - .06)
def c5(T_, u, d):                                                   # today, in class
    inside('day'); C = CLASS; k = ease(u / d); TEA.pose(C, x=-.1, y=-4.0, yaw=PI - .25 if False else .0, **{**idle(T_), 'hp': 1.0, 'ln': -.14, 'ra': (.1, .1, .1, 0), 'la': (.1, .1, .1, 0), 'face': 'up'}); o = [('desk', C @ T(x, y, 0) @ RZ(PI)) for x in (-1.6, 1.6) for y in (-.6, 1.6)]; TEA.pose(C, x=.0, y=1.4, yaw=0, **{**idle(T_), 'hp': .60, 'hy': .15, 'ln': -.10, 'ra': (.12, .12, .15, 0), 'la': (.12, .12, .15, 0), 'face': 'upsad'}); q = []
    for i, (x, y) in enumerate(((-1.05, -.75), (1.1, -.6))): a = CR[4 + i]; a.pose(C, x=x, y=y, yaw=PI - .1 * x, **{**SIT, 'hy': 0, 'ra': (2.9, .1, .1 + .1 * math.sin(T_ * 14), 0) if i == 0 else (.8, .1, 1.2, 0), 'face': 'blank'}); q += draw(a) + [('chair', C @ T(x, y, 0) @ RZ(PI)), ('desk', C @ T(x, y + .85, 0))]
    return room_class() + q + draw(TEA) + [('door', C @ T(-1.8, 6, 0)), ('door', C @ T(1.8, 6, 0) @ RZ(PI))], mv(fr(C, .3 - .3 * k, -5.2 + .9 * k, 1.75), fr(C, 0, 1, 1.75), 56, sr=12)
# ================================================================= 4. one night
MN = np.array((44., 95., 125.)); 
def rj(T_): return fr(R, 0, -1.2, 0)
@shot('d1', at('But nobody') - .05)
def d1(T_, u, d): sky('night', **FAR); F = R @ T(0, 0, 0); lamp(fr(F, 1.2, -3, 2.4), 9, '#BFD4FF'); J.pose(F, **{**idle(T_), 'hy': .5 * math.sin(T_ * 4.2), 'ln': .14, 'la': (.7, .1, 1.5, 0), 'ra': (1.2, -.35, 1.75, 0), 'face': 'sideL' if u < .45 else 'side' if u < .9 else 'soft'}); return hill() + draw(J) + moonat(MN, 17, None), close(J, .35 - .35 * ease(u / d), 3.3 - .6 * ease(u / d), -.25, 46)
@shot('d2', at('One night') - .05)
def d2(T_, u, d):                                                   # the string goes up to ..
    sky('night', **FAR); F = R; k = ease(u / d); lamp(fr(F, 1.6, -4, 2.4), 8, '#BFD4FF'); J.pose(F, x=-.6, **{**idle(T_), 'yaw': PI - .5, **up('r', 2.3, .1, .3), 'hp': .4, 'face': 'up'}); return hill() + draw(J) + moonat(MN, 17, J.hand('r'), .025), mv(fr(F, 1.5 - .8 * k, -5.4 + .4 * k, 1.25), fr(F, .7, 6, 4.6 + .8 * k), 64, roll=-.04, sr=30)
@shot('d3', at('my string') - .02)
def d3(T_, u, d):                                                   # one small pull
    sky('night', **FAR); F = R; lamp(fr(F, -1.4, -3, 2.2), 10, '#BFD4FF'); p = EZ['snap'](ramp(u, .30, .46)); J.pose(F, **{**idle(T_), 'yaw': .25, 'ra': (mix(2.85, 1.7, p), .15, mix(.1, 1.5, p), 0), 'la': (mix(2.6, 1.2, p), -.1, mix(.4, 1.6, p), 0), 'cr': .16 * p, 'ln': .12 * p, 'hp': .2, 'sq': 1 - .08 * math.exp(-max(0, u - .38) * 7) * (u > .38), 'face': 'sly' if u < .3 else 'grit'}); h = J.hand('r'); return hill() + draw(J) + js(T_, 'r', (20, 30, 90), .023, .05 + .15 * math.exp(-max(0, u - .4) * 4) * (u > .4)) + (burst(h, fr(F, 0, -5, 2), u, .42, 10, .8)), mv(fr(F, -1.0 + .7 * u, -4.6, .9), fr(F, .05, 0, 1.95), 54, sk=shk(u, .42, .06))
@shot('d4', at('And the moon') - .06)
def d4(T_, u, d):                                                   # the moon comes a step closer
    sky('night', **FAR); q = EZ['back'](ramp(u, .32, .62)); p = lerp(MN, fr(R, 9, 30, 38), .52 * q); return hill() + moonat(p, 17, fr(R, 0, 0, 2.5), .04, tilt=0) , mv(fr(R, .8, -6, 1.6), lerp(p, fr(R, 2, 20, 6), .22), 50, sk=shk(u, .5, .10), roll=.05 * q)
@shot('d5', at('moon moved') + .62)
def d5(T_, u, d): sky('night', **FAR); F = R; lamp(fr(F, -.8, -3, 2.4), 12, '#FFF1C9'); J.pose(F, x=-.25, **{**idle(T_), **up('l', 1.9, .3, 1.0), 'hr': .05 * math.sin(T_ * 30), 'hair': .2 * math.exp(-u * 4), 'face': 'pop', 'sq': 1.05}); return hill() + draw(J) + moonat(fr(R, 11, 48, 27), 15, J.hand('l'), .02), mv(fr(F, .1, -4.2 + .5 * u, 1.6), fr(F, .25, 0, 2.3), 52)
@shot('d6', at('The sea ran') - .05)
def d6(T_, u, d):                                                   # over the harbour wall, tail up
    sky('night', **FAR); q = u / d; h = abs(math.sin(q * PI * 1.6)); B_ = T(0, COAST - 1, 5.0); lamp((2, COAST + 11, 9), 40, '#BFE4FF', 30); return hill() + sea(T_, 8 - 11 * q, 9., 'happy', 0, 5.2 + 3.0 * h, base=B_, sq=1 + .14 * (h - .5), curl=.55, look=(0, .7), tongue=1) + spray((0, COAST + 1 + 8 * q, 5), T_, 34, 10, 5), mv((-1.6 - 1.2 * q, COAST + 26, 7.6), (0, COAST, 11.2), 60, sk=shk(u, .72, .15), sr=50)
@shot('d7', at('like a puppy') - .04)
def d7(T_, u, d): sky('night', **FAR); F = street(208, 0, True) @ RZ(PI); lamp(fr(F, 2, -10, 5), 30, '#BFE4FF', 20); return hill() + sea(T_, 0, 7.4, 'happy', -PI, 5.0 + .5 * abs(math.sin(T_ * 11)), base=F, w=1.0, curl=.6, look=(.5 * math.sin(T_ * 6), .3)), mv(fr(F, -1.4 + 1.0 * u, -13.2 + .8 * u, 2.6), fr(F, 0, 0, 4.0), 52, roll=.10 * math.sin(T_ * 9))
@shot('d8', at('Right through') - .04)
def d8(T_, u, d):                                                   # up the street, beds and all
    sky('night', **FAR); s = 150 - 20 * u; F = street(s, 0, True) @ RZ(PI); lamp(fr(F, 1, -12, 6), 30, '#BFE4FF', 22); o = []; M1 = street(s - 6.6, -1.3, True) @ T(0, 0, .5 + .3 * math.sin(T_ * 9)) @ RY(.2 * math.sin(T_ * 7)) @ RZ(.4); M2 = street(s - 8.4, 1.4, True) @ T(0, 0, .4 + .3 * math.cos(T_ * 8)) @ RY(.2 * math.cos(T_ * 6)) @ RZ(-.3); CR[6].pose(M1, z=.62, y=.3, **{**{k: v for k, v in SIT.items() if k != 'z'}, **panic(T_), 'yaw': 2.8, 'face': 'yell'}); CR[8].pose(M2, z=.62, y=.3, **{**{k: v for k, v in SIT.items() if k != 'z'}, **panic(T_, .4), 'yaw': 3.3, 'face': 'pop'}); return hill() + sea(T_, 0, 7.4, 'happy', -PI, 5.0 + .7 * abs(math.sin(T_ * 10)), base=F, w=1.0, curl=.6, look=(0, -.4)) + [('bed', M1), ('bed', M2)] + draw(CR[6], CR[8]) + spray(fr(F, 0, -4, .2), T_, 40, 5, 3), mv(fr(street(s - 17.0, 0, True), -.9 + 1.4 * u / d, 0, 3.4), fr(F, 0, -2, 3.0), 58, roll=-.05, hand=.05, t=T_ * 2)
@shot('d9', at('Everyone blamed') - .05)
def d9(T_, u, d):                                                   # the next morning
    sky('dawn'); F = P @ T(0, -9.5, 0); k = ease(u / d); L = [(CR[i], x, y, yw(x, y), None, {**idle(T_, i), **point('r' if x < 0 else 'l', -.55)}, 'angry', 0) for i, x, y in ((1, -1.45, 1.1), (2, 1.5, 1.0), (4, -2.3, 2.4), (6, 2.3, 2.5), (9, -.6, 2.6), (10, .7, 2.8))]; o = [('puddle', F @ T(x, y, .02) @ S(r, r * .7, 1), None, 0) for x, y, r in ((0, -.4, 1.2), (-2.2, -.6, .7), (2.2, .2, .9), (1.0, -2.2, .6))] + [('drop', T(*fr(F, .3 * (hh(i) - .5), -.2, .45 - .4 * ((T_ * 1.5 + hh(i, 2)) % 1))) @ S(.35), None, 0) for i in range(8)] + [('fish1', F @ T(-1.35, -1.2, .1 + .15 * abs(math.sin(T_ * 11))) @ RX(PI / 2 * .9) @ RZ(.4))]; return hill() + folkb(F, L, T_) + o + dog(F @ RZ(.1 + .15 * math.sin(T_ * 2)), T_, 0, .3), mv(fr(F, .5 - .5 * k, -4.1 + .9 * k, .75 - .1 * k), fr(F, 0, .4, 1.0 - .15 * k), 52)
@shot('e1', at('So I never') - .05)
def e1(T_, u, d):                                                   # and he stands there and whistles
    sky('dawn'); F = P @ T(3.3, -10.4, 0); J.pose(F, **{**idle(T_), 'yaw': .15, 'ra': (-.35, -.1, 1.1, 0), 'la': (-.35, -.1, 1.1, 0), 'hy': (-.55 if u < .8 else .1), 'hp': .12, 'face': 'sideL' if u < .75 else 'side' if u < 1.15 else 'shy', 'sd': .04 * math.sin(T_ * 5)}); q = fr(F, 0, .45, 1.0); o = rope([q, q + (.55, .15, .5), q + (.62, .25, 1.6), q + (.6, .4, 3.0), q + (.4, 10, 60)], .02, 'segr'); o += [('note', T(*(J.at('head', .42 + .16 * i, -.25, .25) + (.05 * math.sin(T_ * 6 + i), 0, .22 * i + .30 * max(0, u - .85 - .2 * i)))) @ RY(.2 * math.sin(T_ * 7 + i)) @ S(.55 * pop(u, .85 + .2 * i, .15)), None, 0) for i in range(3) if u > .87 + .2 * i]; [c.pose(P @ T(0, -9.5, 0), x=x, y=y, yaw=yw(x, y), **{**idle(T_, i), **point('l' if x > 0 else 'r', -.5), 'face': 'angry'}) for i, (c, x, y) in enumerate(((CR[2], 1.5, 1.0), (CR[6], 2.0, 2.3), (CR[1], -1.4, 1.1)))]; return hill() + draw(J, CR[2], CR[6], CR[1]) + o + dog(P @ T(0, -9.5, 0), T_, 0, .3), mv(fr(F, .9 - .6 * u, -4.4 + .5 * u, 1.55), fr(F, -.15, 0, 1.75), 46)
# ================================================================= 5. Balloon Day
def fest(T_, n=10, z=0., cheer_=True, skip=(), gap=3.4):
    o = bunt(QB @ T(0, 1.2, 0), 8.5, 5.2) + bunt(QB @ T(0, -3.0, 0), 8.5, 5.8, 2)
    for i in range(n):
        if i in skip: continue
        x = (-1) ** i * (gap + 1.25 * (i // 2)); y = .8 * math.sin(i * 2.3); o += folkb(QB, [(CR[i], x, y, 0, KIND[i % 11], {**(cheer(T_, .6, i) if cheer_ else fly(T_, i)), **up()}, ('grin', 'haha', 'smile', 'wow')[i % 4], z)], T_)
    return o
@shot('e2', at('Then came Balloon') - .05)
def e2(T_, u, d): sky('day'); k = ease(u / d); return hill() + [('jetty', JT)] + fest(T_, 14, gap=.7) + bal('b_whale', fr(QB, -1.3, 1.5, 3.0), T_, 0, 2.6, 1.6) + [('busbal', QB @ T(6, 6, 7 + .3 * math.sin(T_ * 2)))] + weather('confetti', fr(QB, 0, -4, 2), T_, 80, 7, 8), mv(fr(QB, 10 - 9 * k, -17 + 3 * k, 9.5 - 6.8 * k), fr(QB, 0, 0, 2.8 + .8 * k), 58, sr=40)
@shot('e3', at('Everyone has') - .05)
def e3(T_, u, d):                                                   # and up they go
    sky('day'); z = max(0, u - .1) ** 1.4 * 3.6; J.pose(QB, x=-.2, y=-1.2, **{**idle(T_), **up('l'), 'hy': .5 * math.sin(T_ * 4), 'hp': .5, 'face': 'upsad'}); DEX.pose(QB, x=1.75, y=.9, **{**fly(T_, 1), 'z': z * 1.2, 'face': 'smirk'}); MIA.pose(QB, x=-1.6, y=1.0, **{**fly(T_, 2), 'z': z * .9, 'la': (1.2, .5, .4 + .4 * math.sin(T_ * 12), 0), 'face': 'smile'}); return hill() + draw(J, DEX, MIA) + js(T_, 'l') + hb(DEX, 'b_whale', T_, 1, 'r', 1.1, .95) + hb(MIA, 'b_star', T_, 2, 'r', 1.0, .85) + fest(T_, 8, z, False), mv(fr(QB, .8 - .8 * u, -6.6, .7), fr(QB, 0, 0, 2.1 + z * .35), 60, roll=.04)
@shot('e4', at('I tied my') - .05)
def e4(T_, u, d): sky('day'); F = QB @ T(0, -1.5, 0); q = EZ['back'](ramp(u, .3, .55)); J.pose(F, x=0, **{**idle(T_), **hold2(mix(.0, 1.55, q)), 'hp': .25 * q, 'face': 'proud' if u < .7 else 'grin', 'sq': 1 + .06 * math.sin(PI * ramp(u, .3, .6))}); m = (J.hand('r') + J.hand('l')) / 2 + (0, 0, .16); return hill() + [('jetty', JT), ('melon', T(*m) @ RZ(.4))] + draw(J) + bunt(QB @ T(0, 1.2, 0), 8.5, 5.2) + rope([m + (0, 0, .24), m + (.1, .05, .9), m + (.05, .15, 2.0), m + (0, 8, 60)], .02, 'segr') + folkb(QB, [(CR[2], -2.3, 1.0, .5, 'b_red', idle(T_), 'side', 0), (CR[4], 2.3, 1.2, -.5, 'b_org', idle(T_, 1), 'side', 0)], T_), mv(fr(F, -1.3 + 1.1 * u, -4.5, 1.0), fr(F, 0, 0, 1.95), 54)
@shot('e5', at('to a melon') + .36)
def e5(T_, u, d):                                                   # it hangs in the air for a moment
    sky('day'); F = QB @ T(0, -1.5, 0); t = .30; z = 3.05 + .35 * math.sin(PI * min(1, u / t) * .5) if u < t else 3.4 - 9 * (u - t) ** 2 * 1.6; J.pose(F, x=0, **{**idle(T_), 'ra': (2.5, .5, .3, 0), 'la': (2.5, .5, .3, 0), 'hp': .55, 'face': 'wow' if u < t + .05 else 'pop'}); m = fr(F, 0, -.55, max(z, .3)); return hill() + [('jetty', JT), ('melon', T(*m) @ RX(3 * max(0, u - t)))] + draw(J) + rope([m + (0, 0, .24), m + (.12, .05, .9), m + (0, 8, 60)], .02, 'segr'), mv(fr(F, .9, -4.6, .8), fr(F, 0, 0, 2.2 - .6 * ramp(u, t, d)), 56)
@shot('e6', at('Nope') - .06)
def e6(T_, u, d): sky('day'); F = QB @ T(0, -1.5, 0); J.pose(F, x=0, y=.25, **{**idle(T_), 'hp': -.45, 'ln': .10, 'ra': (.1, .15, .1, 0), 'la': (.1, .15, .1, 0), 'face': 'blank'}); w = fr(F, 0, -.75, .06); return hill() + [('jetty', JT), ('mhalf', T(*(w + (-.36, 0, .22))) @ RY(-.5) @ S(1.25)), ('mhalf', T(*(w + (.36, .05, .22))) @ RY(.6) @ RZ(1) @ S(1.25))] + draw(J) + [('spark', T(*fr(F, .9 * (hh(i) - .5) * 2 * min(1, u * 6), -.8 + .7 * (hh(i, 2) - .5) * 2 * min(1, u * 6), .03)) @ S(1.6, .5, .5) @ RZ(i), None, 0) for i in range(0)] + debris('mbit', w + (0, 0, .2), u, 0, 16, (0, 0, 2.6), 1.6, floor=w[2] - .02) + rope([w + (0, 0, .3), w + (.3, .1, .9), w + (.2, .2, 2.4), w + (0, 9, 60)], .02, 'segr'), mv(fr(F, .15, -3.4 + .15 * u, 2.2), fr(F, 0, -.2, 1.05), 54, sk=shk(u, .0, .10))
@shot('e7', at('I tied it to a') - .05)
def e7(T_, u, d):                                                   # a very big seagull
    sky('day'); F = QB @ T(0, -1.5, 0); q = EZ['back'](ramp(u, .15, .4)); G = F @ T(.55, -.2, 1.0) @ RZ(.15); J.pose(F, x=-.75, yaw=.1, **{**idle(T_), 'la': (1.3, .5, .3, 0), 'ra': (1.25 * q, .15, 1.6 * q, 0), 'face': 'grin'}); b = fr(G, 0, 0, .35); return hill() + [('jetty', JT), ('crate', F @ T(.55, -.2, 0)), ] + gull2(G, T_, 0., -.7 if u < .5 else .5 if u < .85 else 0, .15 * math.sin(T_ * 9), 1.5) + draw(J) + rope([fr(G, 0, .1, .30), b + (.25, .2, .8), b + (.1, .3, 2.2), b + (0, 9, 60)], .02, 'segr') + sagline(J.hand('l'), b, .12, 5, .02) , mv(fr(F, -1.0 + 1.3 * u, -5.0 + .3 * u, 1.4), fr(F, .12, 0, 1.55), 54, roll=.03)
def ride_(F, T_, face='grin', flap=1., k=2.0, look=0.):
    """Jake hangs under the seagull at the frame F (feet about z 0)"""
    J.pose(F, **{**fly(T_, 1, 'r'), 'la': (2.95, .12, .08, 0), 'face': face, 'ln': .1}); G = F @ T(0, -.1, 4.1); h = (J.hand('r') + J.hand('l')) / 2; return draw(J) + gull2(G, T_, flap, look, 0, k) + rope([h + (0, 0, -.1), fr(G, 0, 0, -.35)], .025, 'segr')
@shot('e8', at('That worked') - .06)
def e8(T_, u, d): sky('day'); F = JT @ T(4 - 1.5 * u, -10 - 7 * u, 2.6 + 1.6 * u); o = ride_(F, T_, 'haha'); s = fr(F, 0, .1, 4.5); return hill() + [('jetty', JT)] + o + rope([s, s + (0, 2.5, 6), s + (0, 20, 60)], .02, 'segr') + folkb(QB, [(CR[i], -5 + 2.2 * i, 0, 0, KIND[i], cheer(T_, 1, i), 'wow', 0) for i in range(5)], T_), mv(fr(F, 2.6 - 1.2 * u, -7.4, .8), fr(F, 0, 0, 2.6), 62, roll=.10 * math.sin(T_ * 3), sr=30)
@shot('e9', at('For four') - .10)
def e9(T_, u, d):
    sky('day'); F = JT @ T(9 + 2.5 * u, -40 - 6 * u, 7 + .5 * math.sin(T_ * 6)); o = ride_(F, T_, 'grin'); s = fr(F, 0, .1, 4.5); n = min(4, int(u / .29) + 1); v = u - (n - 1) * .29; word(str(n), fr(F, 0, 0, 7.2), pop(v, 0, .12), 1.7, '#FFD640'); return hill() + [('jetty', JT)] + o + rope([s, s + (0, 2, 6), s + (-3, 20, 60)], .03, 'segr'), mv(fr(F, 3 - 1.5 * u, -15, 1.0), fr(F, 0, 0, 3.6), 56, roll=-.05, sr=50)
# ================================================================= 6. the sea stands up
@shot('f1', at('Then it saw') - .05)
def f1(T_, u, d):                                                   # a fish says hello
    sky('day'); F = JT @ T(12, -48, 9); q = ramp(u, .15, .95); G = F @ T(0, 0, 0) @ RZ(.25); f = fr(F, -1.6 + 1.9 * q, -1.5, -2.6 + 9.5 * q * (1 - q) ); s = fr(G, 0, .1, .5); return hill() + gull2(G, T_, .7, -.8 + 1.5 * q, -.1 - .7 * (1 - 4 * (q - .5) ** 2) * .0 + .5 * (1 - q), 2.4) + [('fish2', T(*f) @ RZ(PI - .2) @ RY(1.4 - 2.8 * q) @ S(1.5), None, 0)] + splash(fr(F, -1.6, -1.5, -2.6), u, .12, 14, .6) + rope([s, s + (0, 3, 8), s + (-3, 20, 60)], .025, 'segr'), mv(fr(F, -.6 + .5 * u, -4.8, .5), fr(F, 0, 0, .25), 50, hand=.03, t=T_ * 2)
@shot('f2', at('The string went') - .05)
def f2(T_, u, d):                                                   # down it dives, the string goes tight
    sky('day', **FAR); q = ramp(u, .05, .62); z = 11 - 9.0 * EZ['inn'](q); t_ = u > .62; F = JT @ T(11 - 1.5 * q, -44 - 5 * q, z) @ RY(.35 * q); s = fr(F, 0, 0, 4.4); J.pose(F, **{**falling(T_), 'ra': (2.95, .12, .05, 0), 'la': (2.95, .12, .05, 0), 'face': 'yell', 'sq': 1 + .25 * math.exp(-max(0, u - .62) * 6) * t_}); G = F @ T(0, -.1, 4.0) @ RX(1.1 * q * (not t_)); w = .25 * math.exp(-max(0, u - .62) * 3) * math.sin(u * 60) if t_ else 0; m = s + (w, 6, 18); mid = [s + (2.2 * math.sin(k * .55) * math.exp(-k * .06), 20 * (k / 22), 70 * (k / 22) ** 1.4) for k in range(23)] if not t_ else [s, s + (w, 2, 7), s + (-w, 6, 21), s + (0, 20, 70)]; h = (J.hand('r') + J.hand('l')) / 2; return hill() + draw(J) + gull2(G, T_ * 1.5, 1, 0, .4, 2.) + rope([h, fr(G, 0, 0, -.35)], .025, 'segr') + rope(mid, .035, 'segr') + burst(s, fr(F, 3, -14, 3), u, .62, 16, 3.), mv(fr(JT, 13 - 2 * u, -58, 5.5), lerp(fr(F, 0, 0, 3), fr(JT, 10, -46, 9), .5), 54, sk=shk(u, .62, .30), roll=.08, sr=50)
MD = np.array((-30., 190., 230.)); MD2 = np.array((-48., -40., 100.))
@shot('f3', at('It pulled the moon') - .05)
def f3(T_, u, d):                                                   # the moon gets a very big pull
    sky('day', **{**FAR, 'ff': 2600}); q = EZ['back'](ramp(u, .30, .75)); p = lerp(MD, MD2, q); return hill() + moonat(p, 40, fr(JT, 10, -46, 8), .10, yaw=.4 + .8 * q) + [('puff', T(*(lerp(MD, p, .55) + (26 * (hh(i) - .5) * 2, 0, 22 * (hh(i, 2) - .5) * 2))) @ S(7 * (1 - q) + .1), None, 0) for i in range(10) if q > .1], mv(fr(JT, 6, -60, 6), lerp((-40, 90, 118), (-52, -60, 88), q), 56, sk=shk(u, .62, 1.2, 5), roll=.10 * q, sr=60)
@shot('f4', at('Hard') - .08)
def f4(T_, u, d):                                                   # he comes down on the jetty.  it is far too near
    sky('day', **{**FAR, 'ff': 2600}); F = JE; q = ramp(u, .0, .22); J.pose(F, x=-.2, y=.5, **({**falling(T_), 'z': 3.0 * (1 - q * q), 'face': 'yell'} if q < 1 else {**keys(u - .22, (0, dict(cr=.38, sq=.80, ln=.5, hp=-.3)), (.35, dict(cr=.05, sq=1.03, ln=.0, hp=.1), 'back'), (.5, dict(sq=1.))), 'ra': (.3, .5, .4, 0), 'la': (.3, .5, .4, 0), 'hy': .9 * ramp(u, .55, .75), 'face': 'dizzy' if u < .55 else 'pop'})); return hill() + [('jetty', JT)] + moonat(MD2, 40, fr(F, 1.0, 1.5, 1), .10) + draw(J) + dust(fr(F, -.2, .4, .1), u, .22, 12, .18, 3) + gull2(F @ T(1.7, .8, .62) @ RZ(-.3), T_, 0, .5, 0, 1.4) + [('fish2', F @ T(1.62, .15, .85) @ RZ(.3))], mv(fr(F, .9 - .4 * u, -6.8, .9), fr(F, .1, 0, 2.9), 64, sk=shk(u, .22, .15), sr=60)
@shot('f5', at('And the sea') - .10)
def f5(T_, u, d):                                                   # behind him the sea gets up
    sky('day', 'storm', .30 * ease(u / d), **FAR); F = JE; q = ease(ramp(u, .1, 1.25)); J.pose(F, x=-.55, y=3.4, yaw=PI * (1 - EZ['io'](ramp(u, .75, 1.05))), **{**idle(T_), 'hp': .10 + .35 * ramp(u, .9, 1.2), 'hy': .5 * ramp(u, .4, .6) * (u < 1.0), 'ln': -.05, 'ra': (.4, .5, .5, 0), 'la': (.4, .5, .5, 0), 'face': 'pop'}); return hill() + [('jetty', JT)] + draw(J) + sea(T_, 100, 38 , 'angry', 0, -36 * (1 - q), blink=1 - ramp(u, 1.0, 1.15)) + spray(fr(JT, 0, -74, -4), T_, 46, 34, 16 * q + 2, 2.6), mv(fr(F, .9, 8.2 + .4 * q, 1.5), fr(F, 0, -10, 2.6 + 3.6 * q), 62, sk=shk(u, .1, .10, 1.2), sr=60)
# ================================================================= 7. everybody up
def wsky(k=.35): sky('day', 'storm', k, **FAR)
@shot('g1', at('A wave as') - .06)
def g1(T_, u, d): wsky(); k = ease(u / d); return hill() + [('jetty', JT)] + sea(T_, 92 - 5 * u, 44, 'angry', .06 * math.sin(T_ * 2), 0, look=(.3 * math.sin(T_ * 3), -.7)) + spray(fr(JT, 0, -56, -4), T_, 50, 34, 9, 3.), mv(fr(JT, 1.8, -17 , 1.6), fr(JT, 0, -74, 9 + 13 * k), 68, roll=.07 - .1 * k, sr=70)
@shot('g2', at('as a mountain') - .02)
def g2(T_, u, d): wsky(); k = ease(u / d); return hill() + [('jetty', JT)] + sea(T_, 92 - 26 * u, 66, 'angry', 0, 0, x=40) + spray(fr(JT, 40, -55, -4), T_, 60, 70, 14, 4.), mv((-210 + 26 * k, -150, 66 - 8 * k), (-58, -300, 22), 54, roll=-.04, sr=120)
@shot('g3', at('Everyone flew') - .06)
def g3(T_, u, d):                                                   # whoosh, all of them
    wsky(.25); z = .2 + 9.5 * ease(ramp(u, .12, 1.2)) ** 1.5; o = []
    for i in range(10): x = (-1) ** i * (1.0 + .95 * (i // 2)); o += folkb(QB, [(CR[i], x, .9 * math.sin(i * 2.1) + 1, 0, KIND[i % 11], fly(T_, i), ('yell', 'grin', 'pop', 'yell')[i % 4], z * (.75 + .5 * hh(i, 3)))], T_)
    return hill() + bunt(QB @ T(0, 3.0, 0), 8.5, 4.2) + o + dust(fr(QB, 0, .5, .1), u, .12, 18, .28, 5), mv(fr(QB, -1.2 + 1.8 * u, -8.8, .8), fr(QB, 0, 0, 2.0 + .62 * z), 66, roll=.05, sr=40)
@shot('g4', at('But the wave') - .06)
def g4(T_, u, d):                                                   # safe .. no
    wsky(); F = T(-62, COAST + 6, 46) @ RZ(PI); q = EZ['io'](ramp(u, .35, 1.2)); o = folkb(F, [(CR[i], x, y, w, kd, fly(T_, i), ('grin' if u < .55 else 'pop'), z) for i, x, y, w, kd, z in ((0, -1.5, 0, .1, 'b_heart', 0), (3, 1.35, .4, -.1, 'b_yel', .3), (7, -2.9, 1.2, 0, 'b_grn', -1.6), (5, 2.9, 3.0, 0, 'b_fish', -.4), (9, 3.3, 4.2, 0, 'b_rocket', 2.5))], T_); return hill() + o + sea(T_, 100, 74, 'angry', 0, 18 - 66 * (1 - q), look=(0, .1)) , mv(fr(F, .4 - .4 * u, -7.0, .8), fr(F, 0, 0, 1.9 + .8 * q), 60, sk=shk(u, .5, .10, 1.5), sr=40)
CT = fr(TW, 0, 0, 24.6)
def dexfly(F, T_, face, size=1., pose=None, squash=0.): DEX.pose(F, **{**(pose or fly(T_, 1)), 'face': face}); h = DEX.hand('r'); return draw(DEX) + rope([h, h + (.05, 0, 1.0)], .014) + [('b_whale', T(*(h + (.05, 0, .95))) @ RZ(.5) @ S(size * (1 + squash), size * (1 - squash), size))]
@shot('g5', at('Dex hit') - .06)
def g5(T_, u, d):                                                   # he looks behind him, not in front
    wsky(.2); h = .62; q = min(1, u / h); F = TW @ T(-5.6 + 4.3 * q - .9 * max(0, u - h), -5.2, 20.6) @ RY(-.12); return hill() + [('ctower', TW)] + dexfly(F @ RZ(-.3), T_, 'smirk' if u < h else 'pop', 1.0, squash=.35 * math.exp(-max(0, u - h) * 5) * math.sin((u - h) * 18) if u > h else 0) + burst(fr(F, 1.0, 0, 3.4), fr(TW, 0, -20, 22), u, h, 16, 2.6), mv(fr(TW, -2.4 + .8 * u, -17.6, 19.5), fr(TW, -2.0, -3, 22.6), 58, sk=shk(u, h, .30), roll=.05, sr=50)
@shot('g6', at('And his whale') - .05)
def g6(T_, u, d): wsky(.2); F = TW @ T(-2.6, -6, 23); s = 1 + .06 * math.sin(T_ * 40) * ramp(u, .3, .9) + .18 * ramp(u, .3, 1.0); return hill() + [('ctower', TW), ('b_whale', F @ RZ(.35 + .1 * math.sin(T_ * 30) * ramp(u, .4, 1)) @ S(1.5 * s))] + ([('star', F @ T(1.75, -.9, 1.7) @ RZ(.3) @ S(.9 * pop(u, .25, .12)), None, 0)] if u > .25 else []), mv(fr(F, .5 - .3 * u, -6.4 + .8 * u, 1.0), fr(F, 0, 0, 1.45), 48, roll=.04 * math.sin(T_ * 9))
def zoom(q, T_, face='yell', sz=.5):
    """Dex behind his leaking whale on a loop round the town: q = turns"""
    a = q * 2 * PI; c = fr(P, 1, -22, 22); rr = 6.2; p = c + (rr * math.cos(a), rr * math.sin(a), 5 * math.sin(a * 2)); t = nrm((-math.sin(a), math.cos(a), .4 * math.cos(a * 2))); X = nrm(np.cross(t, (0, 0, 1))); M = basis(X, -t, np.cross(X, -t), p); return M
def whoosher(M, T_, face='yell', size=1., w=.5):
    """the whale in front, tail first, Dex flat behind it"""
    DEX.pose(M @ T(0, 2.4, -.6) @ RX(-1.25), **{**falling(T_), 'ra': (2.95, .1, .05, 0), 'la': (2.95, .2, .1, 0), 'face': face}); h = DEX.hand('r'); W = M @ RY(T_ * 7) @ RX(-.0); return draw(DEX) + [('b_whale', W @ T(0, -.4, -.8 * size) @ S(size * (1 + .15 * math.sin(T_ * 40)), size, size * (1 - .15 * math.sin(T_ * 40))))] + rope([h, fr(M, 0, .6, 0)], .014)
@shot('g7', ate('And his whale went') + .04)
def g7(T_, u, d):                                                   # pfffffft
    wsky(.2); F = TW @ T(-1.3, -7.5, 21); q = ramp(u, .12, .95); M = F @ T(-1.0 + 3 * q * q, -2 - 10 * q ** 2, 2.0 + 2.6 * q * q) @ RZ(.3 + 2.2 * q) @ RX(-.9 + .4 * q); word('PFFFFT!', fr(F, .4, -1, 6.2 - .5 * u), pop(u, .10, .15), 1.15, '#FFFFFF', rot=8 * math.sin(T_ * 30)); return hill() + [('ctower', TW)] + whoosher(M, T_, 'yell', 1.05 - .4 * q) + [('puff', T(*(fr(M, 0, 1.0, 0) + np.array((hh(i) - .5, hh(i, 1) - .5, hh(i, 2) - .5)) * (1 + 5 * v) - M[:3, 1] * 0 + M[:3, 1] * 3 * v)) @ S(.5 * (1 - v)), None, 0) for i, v in enumerate([((T_ * 2.5 + i / 14) % 1) for i in range(14)])], mv(fr(F, 1.2, -16.5, .8), fr(F, .2, -2, 3.2 + 1.5 * q), 60, sk=shk(u, .12, .15, 2), sr=40)
@shot('g8', at('He flew around') - .06)
def g8(T_, u, d):                                                   # once round the tower ..
    wsky(.2); q = .15 + u * 1.15; M = zoom(q, T_); tr = [('puff', zoom(q - .025 * i, T_) @ T(0, 2, 0) @ S(.8 * (1 - i / 26) + .1), None, 0) for i in range(3, 26)]; return hill() + [('ctower', TW)] + whoosher(M @ S(1.7), T_, 'yell', 1.1) + tr, mv(fr(P, 5, -50, 26), fr(P, 0, -10, 20.5), 56, roll=.05 * math.sin(T_ * 3), sr=60)
@shot('g9', at('three times') - .10)
def g9(T_, u, d):                                                   # .. and down the street, close
    wsky(.2); s = 96 + 24 * u; F = street(s); M = F @ T(.75 + .3 * math.sin(T_ * 9), 0, 2.6 + .3 * math.sin(T_ * 11)) @ RZ(.75); n = int(clamp((u - .0) / .24, 0, 2)) + 1; word(str(n) + 'x', fr(F, 0, -1, 5.2), pop(u - (n - 1) * .24, 0, .1), .8, '#FFD640'); return hill() + whoosher(M, T_, 'yell', .8) + streaks(F, T_, 12) + [('puff', F @ T(.3 * (hh(i) - .5), 4 + 6 * v, 2.6 + .5 * (hh(i, 2) - .5)) @ S(.4 * (1 - v)), None, 0) for i, v in enumerate([((T_ * 3 + i / 9) % 1) for i in range(9)])] + folkb(street(108, 0, True), [(CR[12], -2.6, 0, .8, None, {**panic(T_)}, 'pop', 0), (CR[13], 2.7, -3, -.8, None, {**panic(T_ + 1)}, 'pop', 0)], T_), mv(fr(F, -1.0 + 1.6 * u, -6.4, 2.0), fr(F, 0, 0, 2.7), 62, roll=.22 * math.sin(T_ * 6), hand=.06, t=T_ * 2)
@shot('g10', at('And landed') - .06)
def g10(T_, u, d):                                                  # the soup of the day
    wsky(.15); F = street(127, 0, True); h = .30; q = min(1, u / h); o = []
    if q < 1: DEX.pose(F @ T(1.8 * (1 - q), 0, 4.5 - 3.6 * q) @ RY(.4 * (1 - q)), **{**falling(T_), 'flip': PI * .92, 'face': 'yell'}); o = draw(DEX)
    else: DEX.pose(F @ T(0, .05, .62), **{'flip': PI, 'z': -.05, 'ra': (.4, .3, .4, 0), 'la': (.4, .3, .4, 0), 'rl': (.25 + .5 * math.sin(T_ * 13), .3, .5 + .4 * math.sin(T_ * 13)), 'll': (.25 - .5 * math.sin(T_ * 13), .3, .5 - .4 * math.sin(T_ * 13)), 'face': 'dizzy'}); o = draw(DEX)
    CR[3].pose(F, x=-1.45, y=.35, yaw=.85, **{**idle(T_), 'ra': (1.1, .1, .9, 0), 'face': 'smile' if u < h else 'pop' if u < .9 else 'blank'}); return hill() + [('pot', F @ T(0, 0, 0) @ S(1.12)), ('spoon', in_hand(CR[3], 'r') @ RX(1.4) @ S(1.6))] + o + draw(CR[3]) + debris('sdrop', fr(F, 0, 0, 1.3), u, h, 34, (0, 0, 4.2), 2.2) + [('b_whale', F @ T(.8 + .1 * u, -1.2, max(.45, 2.6 - 2.2 * ramp(u, .5, 1.3))) @ RY(.5) @ RX(.4) @ S(.34, .34, .16))] , mv(fr(F, .6 - .4 * u, -5.4 + .3 * u, 1.5), fr(F, -.15, 0, 1.45), 52, sk=shk(u, h, .14))
# ================================================================= 8. down here
KF = QB @ T(3, -.5, 0)
@shot('h1', at('Mia gave her') - .06)
def h1(T_, u, d):
    wsky(.4); F = KF; k = ease(u / d); z = .45 * ease(ramp(u, .75, d)); MIA.pose(F, x=-.55, y=.1, yaw=.75, **{**KNEEL, 'face': 'soft', 'hy': .2}); KID.pose(F, x=.55, y=-.05, yaw=-.7, z=z, **{**up('r', 2.3, .1, .4), 'face': 'tear' if u < .8 else 'wow', 'la': (.4, .2, .5, 0)}); MIA.grab('l', KID.hand('r') + (0, 0, -.02)) if u < .95 else None; return hill() + [('jetty', JT)] + draw(MIA, KID) + hb(KID, 'b_star', T_, 1, 'r', 1.0, .9), mv(fr(F, -1.3 + 1.2 * k, -5.1, 1.2), fr(F, .05, 0, 1.7 + .4 * z), 50)
@shot('h2', at('little kid') + .20)
def h2(T_, u, d): wsky(.4); F = KF; z = .9 + 2.6 * u; MIA.pose(F, x=-.4, **{**idle(T_), 'hp': .55, 'ra': (2.5, .3 + .3 * math.sin(T_ * 12), .3, 0), 'face': 'sadsmile'}); KID.pose(F, x=.65, y=.3, yaw=-.2, **{**fly(T_, 1), 'z': z, 'la': (.9, .4, .4, 0), 'face': 'plead'}); return hill() + draw(MIA, KID) + hb(KID, 'b_star', T_, 1, 'r', 1.0, .9), mv(fr(F, .9 - .3 * u, -5.0, .6), fr(F, .1, 0, 2.0 + .3 * u), 58, roll=-.05)
@shot('h3', at('So now she') - .06)
def h3(T_, u, d):                                                   # from up there she is very small
    wsky(.45); F = QB @ T(1.0, -1, 0); k = ease(u / d); MIA.pose(F, x=0, yaw=0, **{**idle(T_), 'hp': .5, 'face': 'pop'}); J.pose(F, x=-1.6, y=.3, yaw=0, **{**idle(T_, 2), **up('r'), 'face': 'pop'}); return hill() + [('jetty', JT)] + draw(MIA, J) + js(T_, 'r', (0, 4, 60)) + sea(T_, 104 - 5 * u, 50, 'angry', 0, 0, x=4, look=(0, -.9)), mv(fr(F, 1.4, 11 + 3 * k, 7 + 3.5 * k), fr(F, -.3, -14, 6.5), 62, sr=60)
@shot('h4', at('With me') - .08)
def h4(T_, u, d): wsky(.45); F = JT @ T(0, -2, 0); q = EZ['back'](ramp(u, .25, .45)); MIA.pose(F, x=.72, **{**shiver(T_), 'hy': -.7 * q, 'face': 'pop'}); J.pose(F, x=-.62, **{**idle(T_), **up('r'), 'hy': .7 * q, 'face': 'pop' if u < .5 else 'sadsmile'}); return hill() + draw(MIA, J) + js(T_, 'r', (-2, 10, 60)), mv(fr(F, .3 - .3 * u, -5.0 + .4 * u, 1.7), fr(F, .05, 0, 1.75), 48)
@shot('h5', MK['m1'][0] - .05)
def h5(T_, u, d): wsky(.45); F = JT @ T(0, -2, 0); MIA.pose(F, **{**panic(T_, .5), 'ln': .2, 'hair': .15, 'face': 'yell' if u < .6 else 'pop', 'sq': 1.04}); return hill() + draw(MIA), close(MIA, .2 - .3 * u, 2.4 - .5 * u, .0, 44, sk=shk(u, .05, .05))
@shot('h6', MK['m1'][0] + .74)
def h6(T_, u, d):                                                   # it is nearly here
    wsky(.5); k = u / d; MIA.pose(JT, x=.7, y=-8, yaw=.75, **{**idle(T_), 'ln': -.2, 'ra': (2.2, .4, .6, 0), 'la': (2.2, .4, .6, 0), 'face': 'pop'}); J.pose(JT, x=-.7, y=-8, yaw=-.7, **{**idle(T_), **up('l'), 'ln': -.15, 'face': 'pop'}); return hill() + [('jetty', JT)] + draw(MIA, J) + js(T_, 'l', (0, 4, 60)) + sea(T_, 74 - 16 * k, 46, 'angry', .05 * math.sin(T_ * 5), 1.5 * abs(math.sin(T_ * 6)), look=(0, -.8)) + spray(fr(JT, 0, -50, -4), T_, 50, 30, 11, 3.), mv(fr(JT, .5, -2.8, 1.3), fr(JT, 0, -50, 15), 66, sk=shk(u, .0, .10, .8), roll=.05, sr=60)
# ================================================================= 9. the string
@shot('i1', at('I looked at') - .06)
def i1(T_, u, d): wsky(.5); F = JT @ T(0, -8, 0); k = ease(ramp(u, .3, d)); J.pose(F, **{**idle(T_), 'hp': -.28, 'ln': .06, 'hy': -.18, 'face': 'down'}); g = J.at('tor', .22, -.62, .34); J.grab('r', g); J.grab('l', g + (0, 0, .2)); return hill() + draw(J) + js(T_, 'r', (16, -1.5, 60), .016, .03, g + (0, -.05, -.25)), mv(fr(F, 1.0 - .8 * k, -2.9 - .3 * k, 1.35 + .3 * k), lerp(g, J.at('head', 0, 0, .1), k * .7), 46)
@shot('i2', at('If I pulled') - .06)
def i2(T_, u, d):                                                   # the whole town is watching
    wsky(.4); F = QB @ T(0, 2, 13); o = folkb(F, [(CR[i], x, y, .1 * x, kd, fly(T_, i), f, z) for i, x, y, kd, z, f in ((0, -1.7, 0, 'b_heart', .3, 'sad'), (1, 1.6, .3, 'b_blu', .1, 'lost'), (3, 0, 1.4, 'b_yel', 1.7, 'plead'), (5, -3.0, 2.4, 'b_fish', 1.5, 'lost'), (6, 3.1, 2.4, 'b_cat', 1.6, 'sad'), (9, -.9, 3.4, 'b_rocket', 3.4, 'pop'), (10, 1.5, 3.4, 'b_org', 3.5, 'pop'))], T_); return hill() + o + dog(F @ T(.1, -1.0, -1.5) @ RZ(-.2), T_, .4, .2, balloon=True), mv(fr(F, -1.0 + 1.0 * u, -7.4, -1.6), fr(F, 0, 0, 1.9), 60, roll=-.04)
@shot('i3', at('everyone would know') + .10)
def i3(T_, u, d): wsky(.5); F = JT @ T(0, -8, 0); J.pose(F, **{**idle(T_), **up('r', 1.9, .2, 1.1), 'hp': .1, 'hr': .08, 'face': 'upsad' if u < .5 else 'sad'}); return hill() + draw(J) + js(T_, 'r', (-3, 10, 60)), close(J, -.3 + .25 * ease(u / d), 2.6 - .5 * ease(u / d), -.15, 44)
@shot('i4', at('The flood was') - .06)
def i4(T_, u, d):                                                   # somebody small has known it all along
    sky('dawn', **FAR); F = P @ T(0, -9.5, 0); k = ease(u / d); J.pose(F, x=.75, y=1.1, yaw=-.25, **{**idle(T_), 'ra': (-.35, -.1, 1.1, 0), 'la': (-.35, -.1, 1.1, 0), 'hy': -.35, 'hp': -.25, 'face': 'shy' if u < .7 else 'sad'}); return hill() + draw(J) + [('puddle', F @ T(-.3, -.4, .02) @ S(1.5, 1.0, 1), None, 0)] + pet('dog', F @ T(-.45, -.3, 0) @ RZ(PI * .5 + .55), T_, 0, .15), mv(fr(F, -.9 + .5 * k, -4.0 + .4 * k, .8), fr(F, .15, .3, 1.05), 50)
@shot('i5', ate('The flood was me') + .10)
def i5(T_, u, d):                                                   # one second of nothing
    wsky(.55); F = JT @ T(0, -8, 0); J.pose(F, **{**idle(T_), **up('r', 2.3, .15, .5), 'la': (2.0, .0, .9, 0), 'cr': .04 + .06 * ramp(u, .4, .9), 'ln': .05, 'face': 'sleep' if u < .5 else 'angry', 'hair': .12 + .05 * math.sin(T_ * 14)}); return hill() + [('jetty', JT)] + draw(J) + js(T_, 'r', (-2, 10, 60), .022, .02), mv(fr(F, .15, -2.9 + .5 * ease(u / d), 1.7), fr(F, 0, 0, 1.95), 42)
@shot('i6', at('I pulled it anyway') - .06)
def i6(T_, u, d):                                                   # with everything he has
    wsky(.5); F = JT @ T(0, -8, 0); p = EZ['snap'](ramp(u, .28, .46)); J.pose(F, **{**idle(T_), 'yaw': .2, 'ra': (mix(2.95, 1.0, p), .1, mix(.05, .9, p), 0), 'la': (mix(2.95, .8, p), -.05, mix(.05, 1.0, p), 0), 'cr': mix(-.02, .30, p), 'ln': mix(-.12, .55, p), 'tw': -.3 * p, 'hp': .55 * p, 'rl': (mix(0, .7, p), .2, mix(.05, 1.2, p)), 'll': (mix(0, -.5, p), .2, mix(.05, .6, p)), 'hair': -.3 * p, 'sq': 1 - .10 * math.exp(-max(0, u - .4) * 6) * (u > .4), 'face': 'grit' if u < .4 else 'yell'}); g = fr(F, 0, 0, .05); return hill() + [('jetty', JT)] + draw(J) + js(T_, 'r', (-1, 8, 60), .026, .02 + .22 * math.exp(-max(0, u - .4) * 3) * abs(math.sin(u * 40)) * (u > .4)) + dust(g, u, .42, 14, .16, 4) + cracks(g, u, .42, 2.2), mv(fr(F, 1.2 - .9 * u, -4.9 - .4 * u, .6), fr(F, 0, -.1, 1.65), 58, sk=shk(u, .42, .25, 5), roll=.05)
@shot('i7', ate('I pulled it anyway') + .22)
def i7(T_, u, d):                                                   # the string hums, up and up
    wsky(.4); w = .06 * math.sin(u * 70); F = JT @ T(0, -8, 0); h = fr(F, 0, 0, 2); z = 6 + 26 * ease(u / d); return hill() + rope([h, h + (w, 2, 10), h + (-w, 5, 25), h + (w, 9, 45), h + (0, 24, 120)], .05, 'segr') + folkb(QB, [(CR[i], x, 6, .1 * x, kd, fly(T_, i), 'up', zz) for i, x, kd, zz in ((2, -3.2, 'b_red', 14), (4, 3.4, 'b_org', 19), (11, -2.8, 'b_pnk', 26))], T_), mv(fr(F, 1.6, -9, z), fr(F, 0, 3, z + 2.2), 58, sk=shk(u, 0, .08, 2), roll=.06)
# ================================================================= 10. he does have a balloon
MB = fr(JT, 6, 118, 150)
def cl(p, k, seed=0): return [('puff', T(p[0] + k * 2.2 * (hh(i, seed) - .5) * 2, p[1] + k * (hh(i, seed + 1) - .5), p[2] + k * .5 * (hh(i, seed + 2) - .5)) @ S(k * (.55 + .5 * hh(i, seed + 3)), k * .7, k * (.38 + .25 * hh(i, 4))), None, 0) for i in range(9)]
@shot('j1', at('See I do') - .06)
def j1(T_, u, d):                                                   # through the clouds along the string
    sky('day', 'golden', .3, **FAR); k = ease(u / d); h = fr(JT, 0, -8, 2); top = MB; e = lerp(h, top, .18 + .40 * k) + (5.5 - 2 * k, -11, -3); o = [('puff', T(*(lerp(h, top, .30 + .075 * i) + ((-1) ** i * (5.5 + 5 * hh(i, 5)), 4 * (hh(i, 6) - .5), 0) + np.array((3.4 * (hh(j, i) - .5) * 2, 0, 1.0 * (hh(j, i + 3) - .5))))) @ S(1.7 + 1.6 * hh(j, i + 1), 1.5, 1.1 + .7 * hh(j, i + 2)), None, 0) for i in range(6) for j in range(6)]; return hill() + o + moonat(top, 34, h, .10), mv(e, lerp(h, top, .55 + .42 * k), 58, roll=.10 - .16 * k, sr=60)
@shot('j2', at("It's just") - .06)
def j2(T_, u, d):                                                   # from behind the moon: the town is a toy down there
    sky('day', 'golden', .4, **{**FAR, 'ff': 3000}); k = ease(u / d); h = fr(JT, 0, -8, 2); p = MB + np.array((0, 60, 130.)); return hill() + [('jetty', JT)] + moonat(p, 40, h, .45, yaw=.4 + .15 * u) + cl(p + (-70, -110, -120), 13, 1) + cl(p + (52, -140, -135), 12, 7) + cl(p + (60, -60, -60), 9, 11), mv(p + (34 - 22 * k, 118 + 14 * k, 78), p + (6, -62, -66), 58, roll=.10 - .12 * k, sr=200)
@shot('k1', ate('very far away') + .10)
def k1(T_, u, d):                                                   # and now it comes down
    sky('day', 'golden', .6, **{**FAR, 'ff': 3000}); q = ease(u / d); p = lerp(MB + np.array((20, 60, -8)), fr(P, -14, -30, 60), q); return hill() + [('ctower', TW)] + moonat(p, 34, fr(JT, 0, -8, 2), .12, yaw=.5 + .5 * u) + cl(p + (0, 0, 45), 10, 3), mv(fr(P, 20, -118, 34), lerp(fr(P, -20, -30, 66), fr(P, -8, -30, 40), ease(u / d)), 62, sk=shk(u, d - .2, .5, 3), roll=.05, sr=120)
@shot('k2', S0('k1') + 1.25)
def k2(T_, u, d):                                                   # nobody says a word
    sky('golden', 'sunset', .4, **FAR); F = QB @ T(0, 2, 12); lamp(fr(F, 0, -4, 5), 16, '#FFF1C9', 14); DEX.pose(street(127, 0, True) @ T(0, 0, 0)); o = folkb(F, [(CR[i], x, y, .1 * x, kd, {**fly(T_, i), 'hp': .45}, f, z) for i, x, y, kd, z, f in ((0, -1.3, 0, 'b_heart', .0, 'pop'), (1, 1.25, .3, 'b_blu', .2, 'wow'), (3, 0, 1.6, 'b_yel', 1.4, 'pop'), (5, -2.7, 2.4, 'b_fish', 1.7, 'wow'), (6, 2.8, 2.6, 'b_cat', 1.5, 'pop'))], T_); return hill() + o, mv(fr(F, .8 - 1.2 * u, -5.6, .8), fr(F, 0, 0, 2.0), 58, roll=.06 - .08 * u)
@shot('k3', S0('k2') + 1.0)
def k3(T_, u, d):                                                   # Dex in the soup sees it too
    sky('golden', 'sunset', .4, **FAR); F = street(127, 0, True); lamp(fr(F, 0, -3, 3.5), 12, '#FFF1C9', 9); q = EZ['back'](ramp(u, .05, .3)); DEX.pose(F @ T(0, 0, -.35 + .75 * q), **{'ra': (.9, .5, .5, 0), 'la': (.9, .5, .5, 0), 'hp': .5 * ramp(u, .35, .55), 'face': 'dizzy' if u < .4 else 'pop'}); return hill() + [('pot', F @ S(1.12)), ('lid', DEX.M['head'] @ T(.05, 0, .52) @ RY(.25) @ S(.5))] + draw(DEX) + splash(fr(F, 0, 0, 1.2), u, .05, 14, .5) + moonat(fr(F, 26, 95, 78), 30), mv(fr(F, .4 - .3 * u, -4.4, 1.1), fr(F, .1, 0, 2.35), 56)
MH = fr(JT, 16, 60, 52)
@shot('k4', S0('k3') + .85)
def k4(T_, u, d):                                                   # very small boy, very big balloon
    sky('golden', 'sunset', .5, **{**FAR, 'ff': 3000}); k = ease(u / d); F = JT @ T(0, -40, 0); J.pose(F, **{**idle(T_), 'ra': (2.9, .15, .1, 0), 'la': (.35, .75, 1.9, 0), 'hair': .1, 'face': 'proud'}); return hill() + [('jetty', JT)] + moonat(MH + np.array((0, 0, 22 * (1 - k))), 40, J.hand('r'), .05, yaw=.6 + .2 * u) + draw(J), mv(fr(F, -2.2 + 1.0 * k, -11.5 - 1.5 * k, .9), fr(F, 4.2, 10, 11.0), 72, roll=.03, sr=60)
# ================================================================= 11. the run
def hero(k=.5): sky('golden', 'sunset', k, **{**FAR, 'ff': 3000})
@shot('l0', S0('k4') + 1.05)
def l0(T_, u, d):                                                   # even the wave looks up
    hero(.3); return hill() + sea(T_, 104, 46, 'wow', 0, 0, curl=.25, look=(-.1, .95)) + [('jetty', JT)], mv(fr(JT, 3 - 2 * u, -14, 5), fr(JT, 0, -70, 19), 62, sr=60)
@shot('l1', at('And then I') - .06)
def l1(T_, u, d):
    hero(); F = JT @ T(0, -8 - 5.7 * u, 0); J.pose(F, **{**sprint(T_ * 13), 'ra': (-.5, .35, .6, 0), 'face': 'yell'}); return hill() + [('jetty', JT)] + draw(J) + moonat(fr(F, 14, 62, 40), 32, J.hand('r'), .03) + streaks(F, T_, 14) + dust(fr(F, 0, 1, .1), u, .0, 8, .14, 2), lead(F, -.9 + .6 * u, 4.4, .75, (.5, 0, 2.2), 66, hand=.05, t=T_ * 2, sr=40, roll=.05)
@shot('l2', at('Straight at') - .06)
def l2(T_, u, d):
    hero(.4); F = JT @ T(0, -15 - 5.7 * u, 0); J.pose(F, **{**sprint(T_ * 13), 'la': (-.5, .35, .6, 0), 'face': 'yell'}); h = J.hand('l'); return hill() + [('jetty', JT)] + draw(J) + rope([h, h + (1.5, 9, 7), h + (5, 40, 40)], .024, 'segr') + sea(T_, 82 - 5 * u, 44, 'angry', 0, 1.2 * abs(math.sin(T_ * 6)), look=(0, -.8)) + spray(fr(JT, 0, -58, -4), T_, 50, 30, 10, 3.) + streaks(F, T_, 12), mv(fr(F, 1.1 - .5 * u, 5.0, 1.5), fr(F, 0, -30, 11), 66, hand=.06, t=T_ * 2, sr=50, roll=-.05)
@shot('l3', at('With the moon') - .06)
def l3(T_, u, d):                                                   # over the roofs it comes, roof tiles fly
    hero(.35); q = u / d; p = lerp(fr(P, -34, -60, 34), fr(JT, 8, 30, 30), ease(q)); return hill() + moonat(p, 30, fr(JT, 0, -24 - 5 * u, 2), .10, yaw=.4 + 1.2 * u) + debris(['plank', 'stone'], p + (10, 0, -29), u, .1, 26, (-6, -14, 12), 9, seed=3, k=2.4) + folkb(T(-42, -205, 24), [(CR[i], x, 0, 1.2, kd, {**fly(T_, i), 'roll': .5}, 'yell', z) for i, x, kd, z in ((2, 0, 'b_red', 2), (4, 6, 'b_org', 6), (8, -5, 'b_pnk', 9))], T_), mv(fr(JT, -58 + 8 * q, -62, 22), lerp(fr(JT, 25, 70, 24), fr(JT, 0, 8, 20), ease(q)), 60, roll=-.08, sr=110)
RC = fr(JE, 0, 0, 26)
def swing(a, r=66., z=0.): return RC + np.array((r * math.sin(a), r * math.cos(a), 12 + z))
def spin_(F, T_, a, face='grit'): J.pose(F, yaw=PI - a, **{'ra': (1.75, -.12, .05, 0), 'la': (1.75, -.12, .05, 0), 'ln': -.38, 'cr': .10, 'rl': (.45, .2, .5), 'll': (.0, .2, .3), 'hair': .25, 'face': face})
@shot('l4', at('I swung it') - .12)
def l4(T_, u, d):                                                   # round he goes
    hero(.3); a = -1.3 + 5.4 * ease(u / d) ; F = JE; spin_(F, T_, a); p = swing(a, 52, -6); return hill() + [('jetty', JT)] + draw(J) + moonat(p, 22, (J.hand('r') + J.hand('l')) / 2, .035) + dust(fr(F, 0, 0, .05), u, .1, 10, .14, 3), mv(fr(F, 1.2, -5.6, .55), fr(F, .2, 1.5, 3.3), 70, roll=.12 * math.sin(a), hand=.05, t=T_ * 2, sr=60)
@shot('l5', at('swung it once') + .62)
def l5(T_, u, d):                                                   # and everybody ducks
    hero(.3); F = QB @ T(0, 1.5, 0); q = ramp(u, .0, .8); p = fr(QB, -52 + 104 * q, 44, 38 - 12 * math.sin(PI * q)); w = math.sin(PI * q); o = []
    for i, (x, y) in enumerate(((-1.7, 0), (.1, .5), (1.8, .1), (-.9, 1.7), (1.2, 1.9))): c = clamp(math.sin(PI * clamp((q * 1.3 - .15 - .06 * x)))); CR[i].pose(F, x=x, y=y, **{**idle(T_), 'cr': .34 * c, 'ln': .55 * c, 'hp': .3, 'ra': (2.5 * c + .1, -.3, 1.6 * c, 0), 'la': (2.5 * c + .1, -.3, 1.6 * c, 0), 'hair': -.4 * w, 'face': 'yell'}); o += draw(CR[i])
    return hill() + o + moonat(p, 21) + debris('paper', fr(F, 0, 0, 2.2), u, .3, 10, (6, 0, 4), 3), mv(fr(F, .3, -6.4, .8), fr(F, 0, 0, 2.6), 64, sk=shk(u, .3, .12, 2.5), sr=50)
@shot('l6', at('I swung it', 1) - .06)
def l6(T_, u, d):                                                   # the whole town from the air
    hero(.3); a = .3 + 5.6 * (u / d); spin_(JE, T_, a); return hill() + [('jetty', JT)] + draw(J) + moonat(swing(a, 44, -4), 19, fr(JE, 0, 0, 2.3), .16) + [thing('orbw', T(*swing(a - .14 * i, 44, -4)) @ S(17 * (1 - i / 9)), .035 * (1 - i / 9), True) for i in range(1, 8)] + sea(T_, 132, 38, 'wow', 0, 0, curl=.3, look=(.8 * math.sin(a), .8)), mv(fr(JE, 44, 120, 100), fr(JE, 0, -18, 12), 60, roll=.06 * math.sin(a), sr=130)
@shot('l7', at('And I threw') - .06)
def l7(T_, u, d):                                                   # let it fly
    hero(.3); F = JE; p = EZ['snap'](ramp(u, .18, .38)); J.pose(F, yaw=.35 - .5 * p, **{'ra': (mix(-1.6, 2.1, p), .25, mix(.6, .02, p), 0), 'la': (mix(-1.2, 1.7, p), .1, mix(.6, .1, p), 0), 'tw': mix(.6, -.5, p), 'ln': mix(-.30, .45, p), 'rl': (mix(-.4, .5, p), .15, .4), 'll': (mix(.5, -.6, p), .15, .3), 'hair': mix(.3, -.4, p), 'z': .25 * math.sin(PI * ramp(u, .2, .6)), 'sq': 1 + .1 * math.sin(PI * ramp(u, .2, .5)), 'face': 'yell'}); q = ramp(u, .2, d); m = lerp(fr(F, 8, 50, 42), fr(F, -2, -34, 40), ease(q)); return hill() + [('jetty', JT)] + draw(J) + moonat(m, 24, J.hand('r'), .03) + dust(fr(F, 0, 0, .05), u, .25, 12, .15, 4), mv(fr(F, -1.4, -5.4, .7), fr(F, .3, 0, 3.0), 68, sk=shk(u, .28, .15), roll=-.08, sr=60)
@shot('l8', at('back over the') - .06)
def l8(T_, u, d):                                                   # over the head of the wave
    hero(.3); q = ease(ramp(u, 0, d)); F = JE; J.pose(F, x=-.6, y=2, yaw=.25, **{'ra': (1.9, .1, .05, 0), 'la': (2.1, .25, .05, 0), 'ln': .3, 'face': 'yell'}); m = lerp(fr(JE, 6, 6, 44), fr(JE, -12, -170, 128), q); return hill() + [('jetty', JT)] + draw(J) + moonat(m, 24, J.hand('r'), .03) + sea(T_, 112, 38, 'wow', 0, 0, curl=.3, look=(0, .3 + .65 * (1 - q))), mv(fr(F, .8, 7.6, 1.2), fr(F, 0, -18, 13 + 1 * q), 68, roll=.05 - .08 * q, sr=60)
# ================================================================= 12. good boy
@shot('m1', at('The wave stopped') - .06)
def m1(T_, u, d): hero(.2); k = math.exp(-u * 5); J.pose(JE, x=-.4, y=1.5, yaw=-.8, **{**idle(T_), 'ra': (1.0, .9, .3, 0), 'la': (2.4, .2, .3, 0), 'face': 'pop'}); return hill() + [('jetty', JT)] + draw(J) + js(T_, 'l', (0, -40, 26), .025, .05) + sea(T_, 104 - 3 * (1 - k), 38, 'sad' if u > .7 else 'wow', 0, 0, sq=1 + .14 * math.sin(u * 14) * k, curl=.3, look=(0, .8 if u < .75 else -.9), blink=1. if .60 < u < .70 else 0.) + spray(fr(JT, 0, -82, -4), T_, 30, 30, 4, 2.), mv(fr(JE, 1.5 - .7 * u / d, 7.6, 1.6), fr(JE, 0, -12, 5.6), 62, sr=60)
@shot('m2', at('It turned') - .06)
def m2(T_, u, d): hero(.15); q = EZ['io'](ramp(u, .1, .95)); return hill() + [('jetty', JT)] + sea(T_, 116 + 62 * q, 38, 'happy', PI * q, 2.5 * abs(math.sin(u * 9)), tail=True, curl=.4, look=(.9 * math.sin(PI * q), .5)) + spray(fr(JT, 0, -92, -4), T_, 40, 30, 9, 2.6) + moonat(fr(JE, -46, -230, 96), 26), mv(fr(JE, -3 + 3 * u, 5, 3.0), fr(JE, 0, -26, 9), 62, roll=.04, sr=60)
@shot('m3', at('And it ran') - .06)
def m3(T_, u, d):                                                   # with its tail in the air
    hero(.1); q = u / d; D = 128 + 120 * q ** 1.2; h = abs(math.sin(u * 7.5)); return hill() + [('jetty', JT)] + sea(T_, D, 32, 'happy', PI, 9 * h, x=-8 * math.sin(u * 3), tail=True, sq=1 + .12 * (h - .5), curl=.4) + spray(fr(JT, 0, -D + 24, -4), T_, 40, 24, 8, 2.6) + moonat(fr(JE, 14 + 6 * math.sin(u * 2), -200 - 130 * q, 88 + 8 * h), 26, fr(JE, 0, 0, 2), .05), mv(fr(JE, 3.0 - 2 * q, 8, 4.0), fr(JE, 2, -70, 22), 58, sr=60)
@shot('m4', at('Good boy') - .16)
def m4(T_, u, d):                                                   # and the real one is not amused
    hero(.0); F = JE @ T(0, 2, 0); J.pose(F, x=-.45, **{**idle(T_), 'ra': (.35, .75, 1.9, 0), 'la': (1.8, .25, .7, 0), 'hr': .1, 'face': 'proud' if u < .5 else 'smile'}); return hill() + [('jetty', JT)] + draw(J) + js(T_, 'l', (4, -30, 40)) + pet('dog', F @ T(.80, -.3, 0) @ RZ(-.75 + .9 * EZ['back'](ramp(u, .45, .65))), T_, 0, .4), mv(fr(F, .6 - .4 * u, -4.9 + .3 * u, 1.15), fr(F, .22, 0, 1.4), 54, sr=30)
@shot('m5', ate('Good boy') + .12)
def m5(T_, u, d):                                                   # everybody comes down
    hero(.0); F = QB @ T(0, -1, 0); z = max(0, 1 - u * 1.9); J.pose(F, y=-1.0, **{**cheer(T_, 1.0), 'face': 'haha', 'la': (2.75, .3, .2, 0)}); MIA.pose(F, x=1.35, y=-.6, yaw=-.4, **{**cheer(T_, .8, 2), 'face': 'grin'}); o = folkb(F, [(CR[i], x, y, .1 * x, kd, cheer(T_, .8, i) if z == 0 else fly(T_, i), 'haha', z * (2 + i % 3)) for i, x, y, kd in ((0, -1.7, .4, 'b_heart'), (1, 2.6, 1.0, 'b_blu'), (3, -.5, 1.8, 'b_yel'), (5, -2.9, 1.6, 'b_fish'), (6, 1.1, 2.2, 'b_cat'), (9, -1.8, 3.2, 'b_rocket'), (10, 3.0, 3.2, 'b_org'))], T_); return hill() + draw(J, MIA) + js(T_, 'l', (0, -8, 60)) + o + weather('confetti', fr(F, 0, 1.2, 2), T_, 90, 5, 7), mv(fr(F, 2.2 - 2.4 * u, -7.4, 1.0 + 1.2 * u), fr(F, 0, 0, 2.1), 58, sr=30)
# ================================================================= 13. just for one second
MP = fr(P, 3, 2, 27)
@shot('n1', at('Now nobody') - .06)
def n1(T_, u, d):                                                   # the biggest balloon in town
    sky('day', **FAR); k = ease(u / d); F = P @ T(0, -9, 0); J.pose(F, x=-.5, **{**idle(T_), **up('r', 2.7, .15, .2), 'la': (.35, .75, 1.9, 0), 'face': 'proud'}); o = folkb(F, [(CR[i], x, y, yw(x + .5, y) , kd, {**idle(T_, i), 'hp': .5, **up()}, f, 0) for i, x, y, kd, f in ((0, 1.6, .8, 'b_heart', 'wow'), (3, -2.3, 1.4, 'b_yel', 'wow'), (6, 2.6, 2.4, 'b_cat', 'heart'), (9, -3.0, 3.0, 'b_grn', 'wow'))], T_); return hill() + draw(J) + o + moonat(MP + np.array((0, 0, .8 * math.sin(T_ * 1.5))), 11.5, J.hand('r'), .025, yaw=.4 + .1 * T_), mv(fr(F, 2.6 - 3.0 * k, -9.5 - 2.5 * k, .8), fr(F, .6, 3, 8.2), 68, sr=50)
@shot('n2', at('Everyone wants') - .06)
def n2(T_, u, d):                                                   # a very long queue
    sky('day'); F = P @ T(0, -9, 0); k = ease(u / d); J.pose(F, x=-.62, y=-.4, yaw=0, **{**idle(T_), **up('r'), 'hy': .4, 'face': 'grin'}); o = []; Q = [TEA, MUM] + [CR[i] for i in (0, 3, 6, 9, 1, 5, 4, 8)]
    for i, a in enumerate(Q): x = .72 + .75 * math.sin(i * .75); y = .3 + 1.25 * i; a.pose(F, x=x, y=y, yaw=-.25, **{**idle(T_, i), 'z': .12 * abs(math.sin(T_ * 7 + i)), **reach(.2 + .3 * math.sin(T_ * 5 + i)), 'ln': .1, 'face': ('up', 'heart', 'wow', 'grin', 'smile')[i % 5]}); o += draw(a)
    return hill() + draw(J) + js(T_, 'r', (3, 8, 40)) + o, mv(fr(F, -1.7 + .8 * k, -5.2, 3.9), fr(F, .3, 2.2, 1.35), 56)
@shot('n3', at('So yesterday') - .06)
def n3(T_, u, d):                                                   # from hand to hand
    sky('day'); F = JT @ T(0, -30, 0); q = ease(ramp(u, .75, 1.15)); g = fr(F, .05, -.45, 1.75); J.pose(F, x=-.72, yaw=.75, **{**idle(T_), 'face': 'smile' if u < 1.2 else 'side'}); DEX.pose(F, x=.78, yaw=-.75, **{**idle(T_, 2), 'z': .06 * abs(math.sin(T_ * 9)), 'face': 'heart' if u < 1.1 else 'grin'}); J.grab('l', lerp(g, J.at('tor', .55, -.45, .3), ramp(u, 1.2, 1.5))); DEX.grab('r', lerp(DEX.at('tor', -.45, -.5, .45), g + (0, 0, .10), q)); return hill() + [('jetty', JT)] + draw(J, DEX) + js(T_, 'r', (6, 16, 60), .022, .06, g + (0, 0, -.2)), mv(fr(F, -.7 + .8 * ease(u / d), -4.6, 1.7), fr(F, 0, 0, 1.75), 50, sr=30)
@shot('n4', at('Just for one') - .06)
def n4(T_, u, d):                                                   # very careful.  then somebody waves
    sky('day', **FAR); F = JT @ T(0, -30, 0); w = u > .85; DEX.pose(F, x=-.1, **{**idle(T_), 'ra': (2.5, .15, .3, 0) if not w else (2.55, .25 + .0 * u, .35, 0), 'la': (2.2, -.25, .9, 0) if not w else (.4, .3, .4, 0), 'hp': .25 if not w else 0, 'hy': 0 if not w else .5, 'face': 'grit' if u < .45 else 'proud' if not w else 'smile'}); h = DEX.hand('r'); return hill() + [('jetty', JT)] + draw(DEX) + moonat(fr(F, 8, 26, 30), 11, h, .02) + folkb(QB, [(CR[2], -1.5, 0, .1, None, wave(T_), 'grin', 0), (CR[4], 1.4, 0, -.1, None, wave(T_, 'l'), 'grin', 0)], T_), mv(fr(F, -.9 + .5 * u, -4.7 + .2 * u, 1.0), fr(F, .3, 0, 2.7), 60, sr=30)
@shot('n5', at('He let go') - .22)
def n5(T_, u, d):                                                   # he waves back
    sky('day', **FAR); F = JT @ T(0, -30, 0); t = .30; o_ = .55 * math.sin((u - t) * 13) * (u > t); DEX.pose(F, x=-.05, **{**idle(T_), 'ra': (2.6, .28 + o_ * .6, .35, .4 * (u > t)), 'hr': .08, 'face': 'grin' if u < .95 else 'side'}); h = DEX.hand('r'); z = max(0, u - t); e = h + np.array((.25 * math.sin(u * 6), .3 * z, 2.6 * z ** 1.5)); return hill() + [('jetty', JT)] + draw(DEX) + rope([e + (.16 * math.sin(t * 2.2 - u * 7) * min(1, t * 1.5 + .2) * max(0, 1 - t / 7), .12 * t, t) for t in np.linspace(0, 7, 24)] + [e + (2, 12, 60)], .024, 'segr'), mv(fr(F, .35 - .3 * u, -4.1, 1.8), fr(F, -.22, 0, 2.15 + .25 * ramp(u, t, 1.0)), 50, sr=30)
@shot('n6', MK['d2'][0] - .20)
def n6(T_, u, d): sky('day', **FAR); F = JT @ T(0, -30, 0); DEX.pose(F, x=.25, y=0, **{**idle(T_, 1, .3), 'ra': (2.4, .2, .5, 0), 'cr': .03, 'hy': -.15, 'face': tk(T_, *MK['d2'], 'shy', 'pop')}); J.pose(F, x=-1.02, y=.9, **{**idle(T_, 1, .3), 'hy': -.45, 'face': 'blank'}); MIA.pose(F, x=1.38, y=1.1, **{**idle(T_, 3, .3), 'hy': .3, 'face': 'blank'}); return hill() + [('jetty', JT)] + draw(DEX, J, MIA), mv(fr(F, 0, -5.5 + .5 * ease(u / d), 1.85), fr(F, .08, 0, 1.85), 48, sr=30)
@shot('n7', MK['d2'][1] + .28)
def n7(T_, u, d):                                                   # the sea has run after it.  all of it
    sky('day', **{**FAR, 'ff': 3000}); F = JE @ T(0, 6, 0); q = u / d; h = abs(math.sin(u * 7)); o = []
    t_ = EZ['io'](ramp(u, 1.15, 1.45)); DEX.pose(F, x=.0, y=0, yaw=PI * t_, **{**idle(T_, 0, .4), 'hp': .3 * (1 - t_), 'ra': (2.5 - 1.5 * t_, .3, .3 + 1.5 * t_, 0), 'la': (.1 + .9 * t_, .1 + .2 * t_, .2 + 1.6 * t_, 0), 'face': 'pop' if u < 1.4 else 'shy'}); J.pose(F, x=-1.35, y=.3, yaw=0, **{**idle(T_, 1, .4), 'hp': .25, 'hy': 1.1 * ramp(u, .75, .95), 'face': 'blank'}); MIA.pose(F, x=1.35, y=.3, yaw=0, **{**idle(T_, 2, .4), 'hp': .25, 'hy': -1.1 * ramp(u, .85, 1.05), 'face': 'blank'}); TEA.pose(F, x=2.0, y=-2.4, yaw=0, **{**idle(T_, 3, .4), 'hp': .7, 'face': 'up'}); o = draw(DEX, J, MIA, TEA)
    fs = [(('fish0', 'fish1', 'fish2')[i % 3], T(*(fr(JE, -13 + 26 * hh(i, 1), -9 - 30 * hh(i, 2), -4.3 + .5 * abs(math.sin(T_ * 9 + i * 2))))) @ RZ(i) @ RX(.5 * math.sin(T_ * 14 + i)) @ S(2.2), None, 1) for i in range(16)]; bt = [('boatb', T(*fr(JE, 8.5, -26, -4.0)) @ RZ(.5) @ RY(.45) @ S(1.6)), ('boatr', T(*fr(JE, -9, -40, -3.9)) @ RZ(2.2) @ RY(-.5) @ S(2.0))]
    return hill() + [('jetty', JT), ('seabed', T(0, COAST - 1.6, .25))] + o + fs + bt + sea(T_, 190 + 60 * q, 26, 'happy', PI, 5 * h, x=6, tail=True, curl=.4) + moonat(fr(JE, 20 + 8 * q, -330 - 60 * q, 120 + 34 * q), 19, None) + [line(fr(JE, 20 + 8 * q, -330 - 60 * q, 100 + 34 * q), fr(JE, 12 + 8 * q + 3 * math.sin(u * 4), -320 - 60 * q, 52 + 34 * q), .35, 'segr')], mv(fr(F, .9 - .5 * q, 8.6 + 2.4 * ease(q), 2.7 + 1.5 * ease(q)), fr(F, .5, -30, 6.0 + 1.5 * q), 62, sr=60)
def cover():
    sky('day'); F = street(44); J.pose(F, x=-.30, **{'ra': (.35, .5, 1.6, 0), 'la': (2.5, .12, .30, 0), 'hr': .08, 'hy': .05, 'hp': .05, 'face': 'plead'}); h = J.hand('l'); L = [(CR[0], -1.55, 2.6, .30, 'b_heart', {**laugh(.3), **up('r', 2.4, .1)}, 'haha', 0), (CR[3], 1.42, 2.5, -.30, 'b_yel', {**laugh(.5), **up('r', 2.4, .1)}, 'haha', 0), (CR[5], .45, 5.2, -.1, 'b_fish', {**fly(1), **up()}, 'haha', 1.0), (CR[9], -.9, 6.6, .2, 'b_rocket', fly(2.), 'grin', 2.0)]; o = folkb(F, L, .3, 1.15); return hill() + draw(J) + rope([h + np.array((.10 * math.sin(t * 2.1) * min(1, t), 0, t)) for t in np.linspace(0, 7, 40)], .026, 'segr') + o, mv(fr(F, .15, -4.4, 1.35), fr(F, .12, 0, 2.45), 54)
if __name__ == '__main__': main()
