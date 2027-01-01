"""MINE IS A CHICKEN: in this town your shadow is an animal and shows how strong you are.  Jake's is a chicken .. made by a hand."""
from kit import *
from shadows import *; from shadows import _cap, _dot
from places import shell
WL = dict(L=(.42, -.78, .46))                                          # the sun straight on the walls
# ---------------------------------------------------------------- people
MIA = person('mia', '#5DB6A0', '#3A4A66', hair='bob', hcol='#7A3E2A', skin='#EFC09A'); DEX = person('dex', '#D8483E', '#23283C', hair='messy', hcol='#1D1A22', skin='#C98E62', shoe='#F2C24E', size=1.08)
TEA = person('teach', '#7A5AA8', '#3A3A4C', hair='bun', hcol='#B8B8C4', skin='#E8B08A', dress=('#7A5AA8', .55, .56)); MUM = person('mum', '#E8A24A', '#3A4A66', hair='pony', hcol='#5A3622', skin='#EDB98A'); BAB = person('baby', '#8FD0F0', '#8FD0F0', hair=None, skin='#F2C8A4', size=.62)
CR = crowd(12, 7); KD = ['giraffe', 'goose', 'cat', 'elephant', 'snail', 'mouse', 'goose', 'cat', 'giraffe', 'mouse', 'elephant', 'snail']
wear(DEX, 'tor', Buf().box((.78, .05, .12), T(0, -.20, .42), '#F2C24E'), 'stripe')
wear(BAB, 'head', Buf().rev([(.25, .30), (.262, .36), (.24, .46), (.15, .54), (.001, .57)], np.eye(4), '#F6F1E4').sph(.07, T(0, 0, .60), '#8FD0F0'), 'cap')
# ---------------------------------------------------------------- new things
def B(n, *f):
    b = Buf(); [g(b) for g in f]; geometry(n, b)
def sunwall(b, c, c2, w=8.4, h=5.6):
    b.box((w, .5, h), T(0, .25, h / 2), c); b.box((w + .1, .56, .7), T(0, .25, .35), c2, pt=(4, 1.2, 3., 0), c2='#8A7A6A'); b.box((w + .5, 1.0, .18), T(0, .15, h + .05), '#F6F1E4'); b.roof(1.6, w + .6, .9, T(0, .3, h + .12) @ RZ(PI / 2), '#B8452F', pt=(5, 2.2, 2.6, 0), c2='#7A2E22')
    for x in (-w / 2 + .35, w / 2 - .35): b.rev([(.01, 0), (.26, 0), (.36, .5), (.30, .5), (.01, .42)], T(x, -.45, 0), '#C2653E'); [b.sph(.24, T(x + .16 * math.cos(q), -.45 + .16 * math.sin(q), .75), ['#5FA83C', '#7CC24A', '#EE6F8E'][q % 3]) for q in range(5)]
B('sun1', lambda b: sunwall(b, '#FFF0CF', '#D9B98A')); B('sun2', lambda b: sunwall(b, '#BFE3EE', '#8FA8B4')); B('sun3', lambda b: sunwall(b, '#FBD3C4', '#C99A8A')); B('sun4', lambda b: sunwall(b, '#FBE08A', '#C9A25A'))
def stagewall(b):
    b.box((9.4, .3, 6.2), T(0, .15, 3.5), '#FFFDF4'); [b.box((.3, .5, 7.0), T(x, .15, 3.5), '#C8453A') for x in (-4.85, 4.85)]; b.box((10.2, .5, .35), T(0, .15, 6.8), '#C8453A'); b.box((10.2, 1.6, .4), T(0, -.2, .2), '#A8703E', pt=(3, 2.4, 0, 0), c2='#7A4E2E'); [b.sph(.16, T(-4.4 + .8 * i, -.12, 6.8), '#FFE9B0', em=.9) for i in range(12)]
    [b.raw([(x - .3, -.13, 6.62), (x + .3, -.13, 6.62), (x, -.13, 6.05)], [(0, -1, 0)] * 3, np.zeros((3, 2)), [(0, 2, 1)], np.eye(4), ['#E84A3E', '#F6C23E', '#3E8AC8', '#6FBF4A'][i % 4]) for i, x in enumerate(np.linspace(-4.3, 4.3, 13))]
B('swall', stagewall); B('ldisc', lambda b: b.rev([(.001, 0), (1., 0)], RX(PI / 2), '#FFE9B8', n=72)); import geo as _g; _lo = _g.SPH; _g.SPH = _g._sph(48, 32); B('blast', lambda b: b.sph(1., np.eye(4), '#FFF6D0')); _g.SPH = _lo
def lhead(b): b.rev([(.01, -.30), (.20, -.28), (.30, -.10), (.44, .30), (.47, .34), (.41, .34), (.01, .20)], RX(PI / 2), '#3E8AC8', n=24); b.cyl(.38, .02, T(0, -.30, 0) @ RX(PI / 2), '#FFF6C8', em=1.2); b.tube([(-.26, .1, .30), (0, .1, .56), (.26, .1, .30)], .035, '#2C3444'); b.cyl(.10, .08, T(.36, .06, 0) @ RY(PI / 2), '#E84A3E'); b.box((.03, .03, .13), T(.41, .06, .04), '#FFFFFF')
B('lhead', lhead); B('ltri', *[lambda b, a=a: b.tube([(0, 0, 1.75), (.75 * math.cos(a), .75 * math.sin(a), 0)], .045, '#2C3444') for a in (.5, 2.6, 4.7)], lambda b: b.cyl(.07, .5, T(0, 0, 1.85), '#2C3444'))
B('lbeam', lambda b: b.rev([(.38, 0), (1.6, 1.)], RX(PI / 2), '#FFF0B8', n=24))
def hen_(b): b.sph((.24, .32, .24), T(0, 0, .40), '#FFFDF4', low=.2); [b.cone(.13, .34, T(.07 * k, .26, .48) @ RX(-.7) @ RY(.3 * k), '#FFFDF4') for k in (-1, 0, 1)]; [b.sph((.06, .20, .14), T(x * .22, .02, .42), '#EFE6D2') for x in (-1, 1)]; [b.box((.03, .03, .20), T(x * .09, 0, .10), '#F2A23E') for x in (-1, 1)]; [b.box((.12, .16, .025), T(x * .09, -.04, .013), '#F2A23E') for x in (-1, 1)]
def henh(b): b.sph((.13, .14, .17), T(0, -.02, .10), '#FFFDF4'); [b.sph(.055, T(0, -.06 + .07 * i, .28), '#E0362E') for i in range(3)]; b.sph((.035, .03, .07), T(0, -.14, -.02), '#E0362E'); [b.sph(.032, T(x * .085, -.115, .15), '#1D1A22') for x in (-1, 1)]; b.cone(.05, .15, T(0, -.13, .09) @ RX(PI / 2), '#F2B23E')
B('henb', hen_); B('henh', henh); B('henj', lambda b: b.cone(.045, .12, T(0, -.12, .045) @ RX(PI / 2 + .5), '#E8922E'))
def hen(F, T_, look=0., laugh_=0., peck=0.): M = F; H = F @ T(0, -.22, .58) @ RZ(look) @ RX(.9 * peck - .5 * laugh_ * abs(math.sin(T_ * 14))); return [('henb', M), ('henh', H), ('henj', H @ RX(.5 * laugh_))]
def henhouse(b):
    shell(b, 6.4, 5.4, 3.1, '#C98A54', floor='#E8C468', low='#A8683C', trim='#F6E6C4', win=((-1, (.3,)),), door=1.9); b.box((6.4, 5.4, .03), T(0, 0, .012), '#EFCB6A', pt=(12, 6., .2, 0), c2='#C9963E')
    for r in range(2):
        for i in range(3): M = T(-2.55 + 1.15 * i, 2.35, .75 + .95 * r); b.box((1.1, .7, .06), M @ T(0, 0, -.28), '#8A5A34'); [b.box((.06, .7, .8), M @ T(x, 0, .1), '#8A5A34') for x in (-.55, .55)]; b.rbox((.96, .56, .22), M @ T(0, -.04, -.14), '#F2D27A', .10); [b.sph((.08, .08, .10), M @ T(-.2 + .2 * k, -.2, .02), '#FFFDF4') for k in range(2 + i % 2)] if (i + r) % 2 else 0
    [b.sph((.5, .4, .28), T(x, y, .02), '#F2D27A') for x, y in ((-2.4, -1.6), (2.5, -1.7), (2.7, .4), (-.2, 1.5))]; b.box((2.2, .1, .1), T(-1.5, 1.1, 1.9), '#8A5A34')
HEN = T(1000, 0, 0); B('henhouse', henhouse)
def pram(b):
    b.rev([(.01, 0), (.34, .02), (.50, .22), (.52, .42), (.46, .42), (.40, .20), (.01, .12)], T(0, 0, .55) @ S(1, 1.25, 1), '#3E6EB8', n=24); [b.cyl(.20, .05, T(x, y, .20) @ RY(PI / 2), '#2C3444') for x in (-.38, .38) for y in (-.4, .4)]; [b.cyl(.06, .07, T(x, y, .20) @ RY(PI / 2), '#F2C24E') for x in (-.38, .38) for y in (-.4, .4)]; b.tube([(-.38, -.4, .2), (0, 0, .62), (.38, .4, .2)], .025, '#C9D4DE'); b.tube([(.38, -.4, .2), (0, 0, .62), (-.38, .4, .2)], .025, '#C9D4DE'); b.tube([(-.3, .55, .8), (-.3, .95, 1.15), (.3, .95, 1.15), (.3, .55, .8)], .028, '#C9D4DE')
    n, m = 14, 8; G = np.zeros((n, m, 3))
    for i in range(n):
        for j in range(m): a = PI * i / (n - 1); t = 1.15 * j / (m - 1); G[i, j] = (.54 * math.cos(a), .02 + .64 * math.sin(t) * .95, .95 + .60 * math.sin(a) * math.cos(t * .9)) if False else (.54 * math.cos(a), .66 * math.sin(t), .95 + .58 * math.sin(a) * math.cos(t))
    b.cloth(G, '#2E5698')
B('pram', pram)
def truck(b):
    b.rbox((2.1, 4.6, 1.5), T(0, .5, 1.35), '#E0362E', .10); b.rbox((2.1, 1.7, 2.1), T(0, -2.4, 1.6), '#E0362E', .16); b.box((1.8, .06, .8), T(0, -3.27, 2.05), '#BFE9FA', em=.25); b.box((2.14, .9, .7), T(0, -2.5, 2.1), '#BFE9FA', em=.2); b.box((2.16, 6.4, .18), T(0, -.2, 1.05), '#FFFDF4'); [b.cyl(.46, .3, T(x, y, .46) @ RY(PI / 2), '#23283C') for x in (-.95, .95) for y in (-2.2, 1.6)]; [b.cyl(.2, .34, T(x, y, .46) @ RY(PI / 2), '#C9D4DE') for x in (-.95, .95) for y in (-2.2, 1.6)]
    [b.box((.09, 5.4, .09), T(x, .3, 2.45), '#F6F1E4') for x in (-.4, .4)]; [b.box((.8, .07, .07), T(0, -2.1 + .6 * i, 2.45), '#F6F1E4') for i in range(9)]; b.box((1.5, .4, .24), T(0, -2.5, 2.78), '#3E8AC8', em=.8); [b.sph(.17, T(x, -3.27, 1.0), '#FFF6C8', em=1.) for x in (-.7, .7)]; b.box((2.2, .2, .3), T(0, -3.3, .6), '#C9D4DE')
B('truck', truck)
def corn_(b, M=np.eye(4)): b.sph((.11, .11, .30), M @ T(0, 0, .22), '#F6C93A', pt=(8, 14., 0, 0), c2='#E8A82A'); [b.cone(.09, .42, M @ T(.05 * math.cos(a), .05 * math.sin(a), -.06) @ RY(.35 * math.cos(a)) @ RX(-.35 * math.sin(a)), '#6FBF4A') for a in (0, 2.1, 4.2)]
B('corn', corn_)
def cpile(b):
    rg = np.random.default_rng(4)
    for i in range(110): r = 1.5 * rg.uniform() ** .6; a = rg.uniform(0, 2 * PI); corn_(b, T(r * math.cos(a), r * math.sin(a), max(.06, 1.25 * (1 - r / 1.55)) * rg.uniform(.7, 1.)) @ RZ(rg.uniform(0, 6)) @ RX(rg.uniform(.9, 2.2)))
B('cpile', cpile)
B('ctab', lambda b: b.cyl(.62, .06, T(0, 0, .92), '#F6F1E4'), lambda b: b.cyl(.05, .9, T(0, 0, .45), '#2C3444'), lambda b: b.cyl(.34, .05, T(0, 0, .03), '#2C3444'), lambda b: b.rev([(.01, 0), (.12, 0), (.24, .14), (.21, .14), (.01, .06)], T(0, -.05, .95), '#3E8AC8'), lambda b: b.cyl(.20, .02, T(0, -.05, 1.06), '#E8743A'))
B('sunb', lambda b: b.sph(1., np.eye(4), '#FFE27A', em=1.2))
# ---------------------------------------------------------------- frames
P = town.PLAZA; SW = P @ T(0, -4.7, 0); LP = P @ T(-3.0, -11.2, 0); W0 = T(26, -238.0, 5.06); W2 = T(-15, -238.0, 5.06); W1 = P @ T(9.2, -5.6, 0) @ RZ(-.9)
def bill(p, eye): d = np.array(p, float) - np.array(eye, float); d[2] = 0; y = nrm(d); return basis(np.cross(y, (0, 0, 1)), y, (0, 0, 1), p)
def gr(F, x, y, a=-.4): return F @ T(x, y, .035) @ RZ(a) @ RX(-PI / 2)                               # a frame lying on the ground: up = away from the camera
def N(*A): return noshade(draw(*A))
def folk(F, L, T_):
    """L = (person, x, y, yaw, animal or None, pose, face)"""
    o = []
    for a, x, y, yw, k, p, f in L: a.pose(F, x=x, y=y, **{**p, 'yaw': yw, 'face': f}); o += N(a) + (still(k, gr(F, x + .35, y + .3), .75 if k in ('giraffe', 'elephant') else .85) if k else [])
    return o
AUD = [(-1.5, -10.6), (1.5, -10.7), (-2.9, -10.2), (3.0, -10.3), (-.4, -11.9), (1.0, -12.1), (-2.2, -12.0), (2.5, -12.0), (-3.9, -11.7), (4.1, -11.6), (0.2, -13.4), (-1.6, -13.5)]
def aud(T_, mode='watch', n=12, pull=None, skip=()):
    L = []
    for i in range(n):
        if i in skip: continue
        x, y = AUD[i]; yw = PI + math.atan2(x, -(y + 5)) * .7
        p, f = dict(watch=(idle(T_, i), ('calm', 'smile', 'wow', 'soft')[i % 4]), laugh=(laugh(T_, 1.2, i) if i % 3 else {**laugh(T_, 1.3, i), **point('r' if x < 0 else 'l')}, 'haha'), cheer=(cheer(T_, 1, i), ('grin', 'wow', 'haha')[i % 3]), panic=(panic(T_ + i), 'yell'), up=({**idle(T_, i), 'hp': .5, 'ln': -.12}, 'pop'), wow=({**idle(T_, i), 'hp': .35, 'ra': (.9, .2, 1.8, 0), 'la': (.9, .2, 1.8, 0)}, 'wow'))[mode]; L.append((CR[i], x, y, yw, KD[i] if mode not in ('up', 'panic') else None, p, f))
    return folk(P, L, T_)
def down(T_, n=12):
    """everybody lies flat without a shadow"""
    o = []
    for i in range(n): x, y = AUD[i]; CR[i].pose(P, x=x * 1.05, y=y, yaw=i * 1.3, **{**LIE, 'face': ('dizzy', 'sleep', 'tired')[i % 3]}); o += N(CR[i])
    return o
def stage(T_, on=1., sh=0., tri=True):
    """the white wall and the big lamp; on = light on the wall"""
    q = .10 * sh * math.sin(T_ * 47); L = LP @ T(0, 0, 0) @ RY(q); o = [('swall', SW)] + ([('ltri', L), ('lhead', L @ T(0, 0, 2.35) @ RZ(PI - .42) @ RX(.02 + q))] if tri else [])
    if on > 0: o += [thing('ldisc', SW @ T(0, -.02, 3.5) @ S(3.0, 1, 3.0), .42 * on, True, 0), thing('ldisc', SW @ T(0, -.03, 3.5) @ S(2.8, 1, 2.8), .30 * on, True, 0)]; tri and o.append(thing('lbeam', L @ T(0, 0, 2.35) @ RZ(PI - .42) @ RX(-.12) @ T(0, -.35, 0) @ S(1.3, 6.4, 1.3), .16 * on, True)); lamp(fr(SW, 0, -2.5, 3.2), 9 * on, '#FFE9B0', 9)
    return o
def onwall(x, z, y=-.05): return SW @ T(x, y, z)
def dark(k=1., **o): sky('golden', 'storm', k, **{**dict(fn=60, ff=700), **o})
def hero(k=.8, **o): sky('storm', 'sunset', k, **{**dict(fn=300, ff=1500, lit=1.), **o})
def suck(kind, p0, p1, k, eye, size=1.): k = clamp(k); p = lerp(p0, p1, k ** 2.2); p[2] += .35 * math.sin(PI * k); return beast(kind, bill(p, eye) @ RY(-1.0 * k) @ S(1 + .7 * math.sin(PI * k), 1, 1 - .35 * math.sin(PI * k)), k * 9, size * (1 - .8 * k ** 2))
def held(T_, on=1., dz=.0, big=1.):
    """the lamp in both his hands, shining on himself"""
    p = J.at('tor', 0, -.72, .30 + dz); M = T(*p) @ basis(J.M['tor'][:3, 0] / np.linalg.norm(J.M['tor'][:3, 0]), nrm(J.M['tor'][:3, 1]), (0, 0, 1), (0, 0, 0)) @ RZ(PI) @ RX(.25); J.grab('r', fr(M, .30, .05, .0)); J.grab('l', fr(M, -.30, .05, .0)); on > 0 and lamp(p + (0, -.25, .15), 6.5 * on, '#FFE9B0', 11 * big)
    return [('lhead', M)] + (glow(fr(M, 0, -.32, 0), .26 * on, .30, 'orbw') if on > .2 else [])
SOCK = lambda u: keys(u, (0, dict(ra=(.3, .3, .3, 0), la=(.3, .3, .3, 0))), (.22, dict(cr=.02, sq=1.06, ra=(.1, .1, .1, 0), la=(.1, .1, .1, 0))), (.45, dict(cr=.34, ln=.75, hp=-.7, sq=.92, ra=(.5, .1, .1, 0), la=(.5, .1, .1, 0), rl=(.5, .1, 1.2), ll=(.5, .1, 1.2))), (.72, dict(cr=.0, ln=0., hp=-.1, rl=(.1, .2, .1), ll=(.1, .2, .1), flip=1.48, z=-.62, sq=.86), 'inn'), (.85, dict(sq=1.05), 'out'), (1, dict(sq=1.)))
# ================================================================= 1. the rule
@shot('a1', 0.)
def a1(T_, u, d):                                                   # his face, his shadow
    sky('day', **WL); k = ease(u / d); J.pose(W0, x=-.66, y=-3.7, **{**idle(T_), 'yaw': .10, 'hy': .75 - 1.2 * EZ['back'](ramp(u, .55, .8)), 'face': 'sideL' if u < .55 else 'plead', 'ra': (.5, .2, 1.3, 0), 'ln': .08}); o = folk(W0, [(CR[2], 1.75, -1.7, -.9, None, {**laugh(T_), **point('r', .25)}, 'haha'), (CR[5], -1.95, -1.4, .9, None, {**laugh(T_, 1, 2), **point('l', .3)}, 'haha')], T_)
    return hill() + [('sun1', W0)] + o + N(J) + hand(W0 @ T(.35, -.06, 2.75), 0, .5 + .5 * math.sin(T_ * 13), 2.2, 1.3), mv(fr(W0, .35 - .5 * k, -8.1 + .5 * k, 1.75), fr(W0, .0, 0, 2.55), 55, roll=.02)
@shot('a2', at('shows how strong') - .05)
def a2(T_, u, d):                                                   # a street full of people and their animals
    sky('day'); k = ease(u / d); L = [(CR[0], -2.0, .4, .3, 'giraffe'), (CR[3], 1.2, 1.4, -.2, 'elephant'), (CR[1], .2, -2.6, .2, 'goose'), (CR[4], -2.2, -4.4, .5, 'snail'), (CR[7], 1.7, -4.8, -.5, 'cat'), (CR[10], -.4, 5.2, 0., 'elephant'), (CR[5], 2.4, 4.4, 0, 'mouse')]; F = P @ T(0, -9, 0); q = [(a, x, y - 1.5 * u, yw, kd, walk(T_ * 9 + i, .5), ('smile', 'proud', 'calm')[i % 3]) for i, (a, x, y, yw, kd) in enumerate(L)]
    return hill() + folk(F, q, T_), mv(fr(F, 3.2 - 2.2 * k, -9.0 + 1.0 * k, 9.2 - 3.4 * k), fr(F, 0, -.6, .2), 48, roll=-.10 + .12 * k, sr=30)
@shot('a3', at('Dex') - .03)
def a3(T_, u, d):
    sky('day', **WL); q = EZ['back'](ramp(u, .05, .25)); DEX.pose(W2, x=-.62, y=-2.2, **{**idle(T_), 'yaw': .15, 'ra': (mix(.3, .2, q), mix(.1, 1.45, q), mix(.3, 2.2, q), 0), 'la': (mix(.3, .2, q), mix(.1, 1.45, q), mix(.3, 2.2, q), 0), 'face': 'smirk', 'sq': 1 + .06 * math.sin(PI * ramp(u, .05, .3))})
    return hill() + [('sun2', W2)] + N(DEX) + beast('bear', W2 @ T(.1, -.06, 1.75) @ RY(-.35 * q), T_ * 3, 1.45), mv(fr(W2, -.1 + .5 * u, -7.4 + .7 * ease(u / d), .7), fr(W2, .0, 0, 2.45), 58, roll=.08, sk=shk(u, .2, .10))
@shot('a4', at('Mia') - .03)
def a4(T_, u, d):
    sky('day', **WL); L = T(15, -238.0, 5.06); k = ease(u / d); MIA.pose(L, x=.6, y=-2.3, **{**idle(T_), 'yaw': -.25, 'hr': .1, 'face': 'smile', 'ra': (2.5, .5, .9, 0) if u > .3 else (.8, .2, 1.2, 0)}); return hill() + [('sun3', L)] + N(MIA) + beast('wolf', L @ T(-.25, -.06, 1.85) @ RY(-.35 * EZ['back'](ramp(u, .3, .5))), T_ * 3, 1.25), orbit(fr(L, .1, -1.2, 2.0), 6.0, .5, -.2, .2, k, 57)
@shot('a5', at('The baby next') - .03)
def a5(T_, u, d):                                                   # a very small baby
    sky('day', **WL); L = T(-26, -238.0, 5.06); BAB.pose(L, x=0, y=-2.4, **{**SIT, 'z': .42, 'yaw': .15, 'hr': .12 * math.sin(T_ * 6), 'face': 'smile', 'ra': (1.6 + .5 * math.sin(T_ * 18), .2, .4, 0), 'la': (1., .3, 1., 0)}); return hill() + [('sun4', L), ('pram', L @ T(0, -2.4, 0) @ RZ(.15))] + N(BAB), mv(fr(L, .5 - .3 * u, -4.9, 1.5), fr(L, 0, -2.4, 1.22), 40)
@shot('a6', at('has a rhino') - .02)
def a6(T_, u, d):                                                   # and what it has
    sky('day', **WL); L = T(-26, -238.0, 5.06); k = EZ['snap'](ramp(u, 0, .35)); BAB.pose(L, x=0, y=-2.4, **{**SIT, 'z': .42, 'yaw': .15, 'face': 'grin', 'ra': (2.6, .3, .2, 0), 'la': (2.6, .3, .2, 0)}); MUM.pose(L, x=1.25, y=-2.2, **{**idle(T_), 'yaw': -.6, 'hp': .35, 'face': 'proud'}) ; return hill() + [('sun4', L), ('pram', L @ T(0, -2.4, 0) @ RZ(.15))] + N(BAB) + beast('rhino', L @ T(-.25, -.06, 1.75 + .12 * abs(math.sin(T_ * 12))), T_ * 3, 1.32), mv(fr(L, .3, -4.9 - 4.6 * k, 1.5 - .3 * k), fr(L, 0, -1.5, 1.22 + 1.5 * k), 40 + 16 * k, sk=shk(u, .3, .12))
@shot('a7', at('And me') - .03)
def a7(T_, u, d):
    sky('day', **WL); J.pose(W0, x=-.4, y=-3.0, **{**idle(T_), 'hy': -.1, 'hr': .1, 'face': 'side' if u < .3 else 'sad', 'cr': .03}); return hill() + [('sun1', W0)] + N(J), close(J, .35 - .2 * u, 2.5 - .25 * u, .0, 40)
@shot('a8', at('I have a') - .05)
def a8(T_, u, d):                                                   # a chicken
    sky('day', **WL); J.pose(W0, x=-.95, y=-2.0, **{**shrug(clamp(u * 1.2)), 'yaw': .2, 'face': 'sad'}); q = pop(u, .35, .25); return hill() + [('sun1', W0)] + N(J) + hand(W0 @ T(.45, -.06, 2.45 + .1 * math.sin(T_ * 9)), 0, .3 + .5 * abs(math.sin(T_ * 7)), 1.8 + .3 * q, 1.3), mv(fr(W0, -.9 + 1.2 * u, -7.4, 1.5), fr(W0, .1, 0, 2.3), 54, roll=-.04)
@shot('a9', ate('I have a chicken') + .08)
def a9(T_, u, d):                                                   # bok
    sky('day', **WL); b = 1. if .10 < u < .22 or .28 < u < .42 else 0.; word('bok.', fr(W0, .55, -.4, 4.5), pop(u, .10, .12), .62, '#FFE27A', rot=-6); return hill() + [('sun1', W0)] + hand(W0 @ T(-.35, -.06, 2.6) @ RY(.06 * b), 0, .1 + .9 * b, 2.2, 1.2), mv(fr(W0, .1, -6.2 + .5 * u, 2.4), fr(W0, .15, 0, 2.9), 50, sk=shk(u, .10, .05))
# ================================================================= 2. the laughing
@shot('b1', at('Everyone laughed') - .02)
def b1(T_, u, d):
    sky('day'); F = P @ T(0, -8.8, 0); L = []; J.pose(F, **{**idle(T_), 'ln': .2, 'hp': -.25, 'yaw': .4, 'face': 'sad'})
    for i in range(8): a = i * .72 + .55; x, y = 2.5 * math.sin(a), 2.5 * math.cos(a); L.append((CR[i], x, y, math.atan2(-x, y) , None, {**laugh(T_, 1.2, i), **(point('r', .1) if i % 2 else {})}, 'haha'))
    return hill() + folk(F, L, T_) + N(J) + hand(gr(F, .5, .5, -.5), 0, .5, .9, .6), orbit(fr(F, 0, 0, 1.2), 7.2, -.5, .75, (3.6, 2.4), ease(u / d), 54)
@shot('b2', at('Everyone laughed') + .62)
def b2(T_, u, d):
    sky('day'); F = P @ T(0, -8.8, 0); DEX.pose(F, x=-.55, y=0, **{**laugh(T_, 1.4), 'yaw': .15, 'face': 'haha', 'ra': (1.5, .1, .1, 0)}); CR[1].pose(F, x=.75, y=.5, **{**laugh(T_, 1.4, 1), 'yaw': -.2, 'face': 'haha'}); return hill() + draw(DEX, CR[1]), mv(fr(F, .35, -4.5 + .4 * u, 1.35), fr(F, .1, 0, 1.45), 52, roll=.10)
@shot('b3', at('My teacher') - .03)
def b3(T_, u, d):
    inside('day'); C = CLASS; h = abs(math.sin(T_ * 11)); TEA.pose(C, x=.2, y=-4.3, **{**laugh(T_, 1.5), 'yaw': PI + .1, 'face': 'haha', 'ra': (1.2 + .8 * h, .1, .6, 0), 'ln': .35}); [c.pose(C @ T(x, -1.2, 0), **{**SIT, **{'yaw': PI, 'ra': (1.2, .3, .9, 0), 'face': 'haha', 'sd': .1 * math.sin(T_ * 9 + i)}}) for i, (c, x) in enumerate(((CR[2], -1.75), (CR[6], 1.9)))]
    return room_class() + draw(TEA, CR[2], CR[6]) + [('desk', C @ T(.2, -3.4, 0))] + [('chair', C @ T(x, -1.1, 0) @ RZ(PI)) for x in (-1.75, 1.9)] + [('book', C @ T(.5, -3.4, .95 + .18 * h) @ RZ(.4) @ RX(PI / 2))], mv(fr(C, -.9 + .9 * u, .9 - .7 * u, 2.2), fr(C, .15, -4.3, 1.45), 52, roll=-.05)
@shot('b4', ate('My teacher') + .1)
def b4(T_, u, d):
    inside('day'); C = CLASS; J.pose(C, x=.1, y=-1.4, **{**SIT, 'yaw': PI, 'ln': .35, 'hp': -.35, 'ra': (1.2, -.2, 1.2, 0), 'la': (1.2, -.2, 1.2, 0), 'face': 'cry' if False else 'down'}); [c.pose(C @ T(x, y, 0), **{**laugh(T_, 1.2, i), 'yaw': PI + s_, 'face': 'haha'}) for i, (c, x, y, s_) in enumerate(((CR[2], -1.35, .3, -.5), (CR[6], 1.45, .4, .5), (CR[9], .2, 1.7, 0.)))]
    return room_class() + draw(J, CR[2], CR[6], CR[9]) + [('desk', C @ T(.1, -2.3, 0)), ('chair', C @ T(.1, -1.3, 0) @ RZ(PI)), ('door', C @ T(-1.8, 6, 0)), ('door', C @ T(1.8, 6, 0) @ RZ(PI))], mv(fr(C, .5 - .4 * u, -4.9 + .4 * u, 1.6), fr(C, .1, -1.0, 1.35), 50)
FEN = T(-30, -236.6, 5.06)
@shot('b5', at('A real chicken') - .04)
def b5(T_, u, d):                                                   # a real one
    sky('day'); q = clamp(u * 3); return hill() + [('crate', FEN @ T(0, 0, 0) @ S(1.5))] + hen(FEN @ T(0, 0, .92) @ RZ(.35) @ RY(.12 * math.sin(T_ * 13) * q), T_, .3 * (1 - q), q), mv(fr(FEN, .25, -2.8 + .5 * u, 1.35), fr(FEN, 0, 0, 1.42), 40)
@shot('b6', at('A real chicken') + .82)
def b6(T_, u, d):                                                   # it falls over laughing
    sky('day'); q = ramp(u, .10, .42); a = PI * .94 * ease(q) + (.13 * math.sin(T_ * 16) if q >= 1 else 0); M = FEN @ T(0, 0, .92 + .42 * (1 - q) + .26 * q + 1.6 * q * (1 - q)) @ RY(-a) @ T(0, 0, -.40); return hill() + [('crate', FEN @ S(1.5))] + hen(M @ T(0, 0, .03 * abs(math.sin(T_ * 15)) * (q >= 1)), T_, 0, 1.) + dust(fr(FEN, 0, -.2, .95), u, .42, 7, .07, 1.4, .3), mv(fr(FEN, -.5 + .5 * u, -2.9, 1.65 - .2 * q), fr(FEN, 0, 0, 1.30 - .1 * q), 44, sk=shk(u, .42, .05))
@shot('b7', MK['d1'][0] - .02)
def b7(T_, u, d):                                                   # Do an egg!
    sky('day'); F = P @ T(0, -8.8, 0); DEX.pose(F, **{**laugh(T_, .8), 'yaw': .1, 'face': 'haha' if u < .75 or int(u * 9) % 2 else 'talk', 'ra': (1.5, .05, .05, 0), 'ln': .22}); [CR[i].pose(F, x=x, y=1.5, **{**laugh(T_, 1.1, i), 'face': 'haha'}) for i, x in ((3, -1.4), (0, 1.35))]; k = EZ['snap'](ramp(u, .75, .95)); return hill() + draw(DEX, CR[3], CR[0]), mv(fr(F, -.7, -4.4 + 1.2 * k, 1.0), fr(F, 0, 0, 1.62), 48 - 8 * k, roll=.12 * k)
@shot('b8', MK['d1'][0] + 1.28)
def b8(T_, u, d):
    sky('day', **WL); b = 1. if u > .55 and int(u * 11) % 2 else 0.; J.pose(W0, x=-.85, y=-1.7, **{**idle(T_), 'yaw': .3, 'hy': .5, 'face': 'tired' if u < .5 else 'shy', 'ln': .1}); k = ramp(u, .25, .5); return hill() + [('sun1', W0)] + N(J) + hand(W0 @ T(.45, -.06, 2.45), 0, .1 + .8 * b, 1.7, 1.3) + [('s_egg', W0 @ T(.95 + .2 * k, -.07, 1.9 - 1.75 * k ** 2) @ RY(k * 3))] * (u > .2), mv(fr(W0, -.4, -6.4 + .4 * u, 1.55), fr(W0, .1, 0, 2.0), 54)
b_ = Buf(); _cap(b_, (0, -.06), (0, .08), .22, .17); geometry('s_egg', b_)
# ================================================================= 3. the henhouse
@shot('c1', at('They even gave') - .03)
def c1(T_, u, d):
    inside('day'); C = CLASS; TEA.pose(C, x=-.9, y=-3.7, **{**idle(T_), 'yaw': PI - .9, 'face': 'angry', **{'ra': (1.6, .5, .0, 0)}, 'ln': .15}); J.pose(C, x=1.0, y=-2.8, **{**hold2(), 'yaw': PI - 2.2, 'hy': -.5, 'face': 'sad'}); return room_class() + draw(TEA, J) + [('chair', T(*J.at('tor', 0, -.65, .05)) @ RZ(.6))], mv(fr(C, .3 - .6 * u, 1.6 - .5 * u, 1.7), fr(C, .1, -3.4, 1.45), 60, roll=.05)
YD = town.LOOK @ T(-1.5, 1.5, 0)
@shot('c2', at('gave me my own') + .52)
def c2(T_, u, d):
    sky('day'); F = town.QUAY @ T(0, 23 - 1.9 * u, 0); J.pose(F, **{**walk(T_ * 9), 'face': 'sad', 'ra': (.95, -.10, .55, 0), 'la': (.95, -.10, .55, 0), 'hp': -.2}); return hill() + draw(J) + [('chair', T(*J.at('tor', 0, -.62, -.42)))] + hen(F @ T(.9, .5, 0) @ RZ(.2) @ T(0, 0, .05 * abs(math.sin(T_ * 11))), T_, .4, 0) + hen(F @ T(-.95, .9, 0) @ T(0, 0, .05 * abs(math.cos(T_ * 11))), T_, -.4, 0) + hen(F @ T(.3, 1.7, 0) @ T(0, 0, .05 * abs(math.cos(T_ * 12))), T_, 0, 0), lead(F, 1.1, 5.2, 1.0, (0, 0, 1.25), 52)
def roost(T_, a=1.): return [q for i, (x, y, z, r) in enumerate(((-2.55, 2.2, .62, 0), (-.25, 2.2, .62, .3), (-1.4, 2.2, 1.57, -.3), (-2.0, 1.1, 1.95, .5), (-1.1, 1.1, 1.95, -.2), (2.3, -.2, .02, .9))) for q in hen(HEN @ T(x, y, z) @ RZ(r), T_ + i, .5 * math.sin(T_ * 2 + i * 2), 0, max(0, math.sin(T_ * 6 + i * 2)) * (i == 5) * a)]
def seat(T_, face='blank', **k): J.pose(HEN, x=-.45, y=-.2, **{**SIT, 'yaw': .1, 'ra': (.9, -.1, .9, 0), 'la': (.9, -.1, .9, 0), 'face': face, **k}); return [('henhouse', HEN, None, 0), ('chair', HEN @ T(-.45, -.1, 0) @ RZ(.1)), ('desk', HEN @ T(-.45, -.95, 0) @ RZ(.1) @ S(.85))] + draw(J)
@shot('c3', at('In the henhouse') - .04)
def c3(T_, u, d):
    inside('day', hi=1.5); lamp(fr(HEN, 1, -1.5, 2.6), 8, '#FFD9A0'); q = EZ['back'](ramp(u, .45, .62)); o = seat(T_, 'blank', sq=1 - .10 * math.sin(PI * ramp(u, .55, .75))); h = J.at('head', 0, 0, .5); return o + roost(T_) + hen(T(h[0], h[1], h[2] + 1.6 * (1 - q)) @ RZ(.3), T_, .3 * math.sin(T_ * 4)), mv(fr(HEN, .5 - .5 * ease(u / d), -5.2 + .9 * ease(u / d), 1.75), fr(HEN, -.4, 0, 1.45), 54)
@shot('c4', at('Only Mia') - .04)
def c4(T_, u, d):
    inside('day', hi=1.5); lamp(fr(HEN, 1, -1.5, 2.6), 8, '#FFD9A0'); o = seat(T_, 'sideL', hy=-.7); h = J.at('head', 0, 0, .5); MIA.pose(HEN, x=1.9 - .35 * u, y=1.9 - 1.6 * u, **{**walk(T_ * 9, .5), 'yaw': -.25, 'face': 'smile', 'ra': (2.5, .4, .4 + .3 * math.sin(T_ * 14), 0)}); return o + roost(T_) + draw(MIA) + hen(T(*h) @ RZ(.3 - u), T_, 0), mv(fr(HEN, -.3 + .3 * u, -4.9, 1.75), fr(HEN, .45 + .15 * u, .4, 1.45), 58)
@shot('c5', at('sat down next') - .04)
def c5(T_, u, d):
    inside('day', hi=1.5); lamp(fr(HEN, 1, -1.5, 2.6), 8, '#FFD9A0'); q = EZ['back'](ramp(u, .05, .3)); o = seat(T_, 'sadsmile' if u > .4 else 'pop', hy=-.35); h = J.at('head', 0, 0, .5); MIA.pose(HEN, x=.72, y=-.2, **{**SIT, 'yaw': .15, 'hy': .45, 'z': mix(.25, -.06, q), 'face': 'smile', 'sq': 1 - .1 * math.sin(PI * ramp(u, .2, .4))}); return o + roost(T_) + draw(MIA) + [('crate', HEN @ T(.72, 0, 0) @ S(.95, .8, .8))] + hen(T(*h) @ RZ(.3), T_, -.4) , mv(fr(HEN, .15 + .25 * u, -4.5 + .3 * u, 1.65), fr(HEN, .10, -.2, 1.62), 54)
# ================================================================= 4. the secret
NW = BEDROOM @ T(.42, 3.08, 0)
def bed_night(T_, e=6.): inside('night', hi=.75); lamp(fr(BEDROOM, -2.2, 1.6, 1.5), e, '#FFC070', 9); lamp(fr(BEDROOM, -.2, -1.2, 1.2), e * .5, '#FFB060', 7); return room_bed() + [('candle', BEDROOM @ T(-.3, .2, 0))] * 0
@shot('d1', at("But there's something") - .04)
def d1(T_, u, d):
    o = bed_night(T_); J.pose(BEDROOM, x=-.5, y=-.4, **{**idle(T_), 'hy': (.8 if u < .3 else -.8 if u < .6 else 0), 'face': ('side' if u < .3 else 'sideL') if u < .6 else 'talk' if int(u * 8) % 2 else 'plead', 'ln': .15 + .15 * ease(ramp(u, .5, .8)), 'ra': (1.75, -.55, 1.55, 0) if u > .6 else (.3, .1, .6, 0)}); return o + draw(J), mv(fr(BEDROOM, .1, -3.15 + .3 * u, 1.6), J.at('head', 0, 0, .12), 48, roll=.04)
@shot('d2', at('nobody knows') + .1)
def d2(T_, u, d):                                                   # his window at night
    sky('night'); F = street(60); k = ease(u / d); lamp(fr(F, 2.4, -4, 2.6), 12); return hill() + pet('cat', F @ T(-1.2, -2.5, 0) @ RZ(-1.2) @ T(0, 0, 0), T_, .4), mv(fr(F, -1.6 + .6 * k, -7 + 3.5 * k, 1.2 + 1.2 * k), fr(F, 5.5, 3, 4.4), 52 - 12 * k)
@shot('d3', at('At night, when') - .03)
def d3(T_, u, d):                                                   # the lamp goes low
    q = ramp(u, .55, 1.1); o = bed_night(T_, 9 - 5 * q); L = BEDROOM @ T(-1.3, .2, 0); J.pose(BEDROOM, x=-.55, y=.45, **{**idle(T_), 'yaw': .7, 'ln': .2, 'hp': -.2, 'face': 'down'}); p = fr(L, 0, -.1, 1.30); J.grab('l', fr(L, .3, .0, 1.05)); return o + draw(J) + [('stool', L @ S(1, 1, 1.45)), ('lantern', L @ T(0, 0, 1.0))] + glow(fr(L, 0, 0, .98), .30 - .14 * q, .5), mv(fr(L, .5 - .3 * u, -3.0, 1.55), fr(L, .38, 0, 1.25), 56)
def wallhand(T_, o, beak, size=1.55, z=1.45, x=0.): return [thing('ldisc', NW @ T(x + .1, -.02, z + .2) @ S(1.2, 1, 1.2), .35, True, 0)] + hand(NW @ T(x, -.05, z), o, beak, size, 1.0)
@shot('d4', at('when the lamp') + .55)
def d4(T_, u, d):
    o = bed_night(T_, 4.5); J.pose(BEDROOM, x=-.85, y=1.1, **{**idle(T_), 'yaw': PI - .4, 'hy': .2, 'face': 'calm'}); return o + draw(J) + wallhand(T_, 0, .2 + .2 * math.sin(T_ * 5), 1.35, 1.6, .15), mv(fr(BEDROOM, -.2 + .4 * u, -2.6 + .7 * u, 1.55), fr(BEDROOM, 0, 3, 1.6), 56)
@shot('d5', at('my chicken has') - .03)
def d5(T_, u, d):                                                   # fingers
    o = bed_night(T_, 4.5); k = EZ['back'](ramp(u, .55, .95)); w = .12 * math.sin(T_ * 13) * k; return o + wallhand(T_, clamp(.02 + .62 * k + w, 0, 1), .2, 1.45, 1.5, 0.), mv(fr(BEDROOM, .5 - .25 * u, -.9 + .4 * u, 1.5), fr(NW, .1, 0, 1.8), 54, hand=.02, t=T_)
@shot('d6', at('has fingers') + .82)
def d6(T_, u, d):
    o = bed_night(T_, 5.); s = u > .48; J.pose(BEDROOM, x=-.40, y=.3, **{**idle(T_), 'yaw': .25, 'hy': mix(.9, 0, EZ['back'](ramp(u, .1, .3))) if not s else .5, 'face': 'pop' if u > .2 else 'side', 'sq': 1 + .08 * math.sin(PI * ramp(u, .15, .4)), 'ra': (.9, .2, 1.8, 0), 'la': (.9, .2, 1.8, 0)}); return o + draw(J) + wallhand(T_, .75 * (1 - EZ['snap'](ramp(u, .48, .60))), .2 if u < .7 else .7, 1.2, 1.7, .38), mv(fr(BEDROOM, .5, -2.9 + .3 * u, 1.55), fr(BEDROOM, .05, 1.2, 1.68), 56)
@shot('e1', at('And my mum') - .03)
def e1(T_, u, d):
    o = bed_night(T_, 7.); q = EZ['back'](ramp(u, .1, .35)); MUM.pose(BEDROOM, x=.62, y=-.2, **{**idle(T_), 'yaw': -1.0, 'hy': .3, 'cr': .16 * q, 'ln': .15, 'face': 'plead'}); J.pose(BEDROOM, x=-.72, y=-.2, **{**idle(T_), 'yaw': 1.0, 'hy': -.3, 'face': 'soft'}); c = (J.at('tor') + MUM.at('tor')) / 2 + (0, -.18, .35); MUM.grab('l', c + (.09, 0, 0)); J.grab('r', c - (.09, 0, 0)); return o + draw(J, MUM), mv(fr(BEDROOM, -.1 + .3 * u, -3.15, 1.55), fr(BEDROOM, 0, -.2, 1.42), 64)
@shot('e2', at('made me promise') + .15)
def e2(T_, u, d): o = bed_night(T_, 8.); lamp(fr(BEDROOM, -.2, -2.2, 1.9), 7, '#FFD9A8'); MUM.pose(BEDROOM, x=.62, y=-.2, **{**idle(T_), 'yaw': -.35, 'hy': .1, 'ln': .12, 'face': 'talk' if int(u * 9) % 2 else 'plead', 'ra': (1.0, .15, 1.9, 0)}); return o + draw(MUM), close(MUM, -.3 + .3 * u, 2.6 - .3 * u, .1, 42, roll=-.05)
@shot('e3', at('Never let them') - .03)
def e3(T_, u, d):                                                   # the arm goes on, up the wall and over the ceiling
    o = bed_night(T_, 5.); k = ease(ramp(u, .1, .65)); q = clamp(pop(u, .5, .14)); M = NW @ T(.30, -.05, 1.75); return o + [thing('ldisc', NW @ T(.2, -.02, 1.5) @ S(1.25, 1, 1.5), .3, True, 0)] + hand(M, 0, .2, 1.05, .5) + [('peek', NW @ T(-.15, -.055, 0)), ('peyes', NW @ T(-.15, -.08, .42) @ S(1, 1, max(.02, q)))], mv(fr(BEDROOM, .3, -1.7 + .5 * k, 1.5 - .6 * k), fr(NW, .08, 0, 1.95 - 1.3 * k), 50, roll=.10 * k)
b_ = Buf(); _cap(b_, (.45, 1.3), (.62, .62), .18, .22); _cap(b_, (.62, .62), (.40, .02), .22, .26); _cap(b_, (0, -.1), (0, .42), .50, .44); [_cap(b_, (x, .72), (x * 1.35, 1.10), .11, .03) for x in (-.27, .27)]; geometry('peek', b_); b_ = Buf(); [_dot(b_, (x, 0), .10, '#FFF2A8') for x in (-.17, .17)]; geometry('peyes', b_)
@shot('e4', at('the rest of') + .12)
def e4(T_, u, d):                                                   # somebody big looks in at the window
    sky('night', fog='#1A2A6A', fn=200, ff=1200); F = street(96); q = pop(u, .22, .16); J.pose(F, x=.4, y=-3.2, **{**walk(T_ * 8, .4), 'yaw': PI + .2, 'face': 'calm'}); return hill() + draw(J) + giant(F @ T(2, 34, 1), T_, 42., 0, 0, 1 - clamp(q) if u < .75 else 1.), mv(fr(F, -.5, -8.2, .9), fr(F, .8, 9, 8.6), 64, sr=30)
# ================================================================= 5. hiding it
def brolly(k='r', **o): h = J.hand(k); return [('umbrella', T(h[0], h[1], h[2] - .12) @ RY(o.get('a', 0.)) @ S(o.get('s', 1.)))]
@shot('f1', at('So I hid it') - .03)
def f1(T_, u, d):
    sky('day'); F = street(104); q = EZ['back'](ramp(u, .35, .5)); J.pose(F, **{**keys(u, (0, dict(ra=(.5, .1, 1.8, 0))), (.3, dict(ra=(.4, .1, 2., 0), cr=.12, sq=.94)), (.5, dict(ra=(2.7, .1, .15, 0), cr=0., sq=1.06), 'back'), (.7, dict(sq=1.))), 'face': 'sly'}); return hill() + N(J) + (brolly(s=max(.12, q)) if u > .3 else []) + dust(J.at('head', 0, 0, .9), u, .38, 8, .10, 2., .3, .3), mv(fr(F, .9 - .5 * u, -4.6, .9), fr(F, 0, 0, 1.75 + .3 * q), 52, sk=shk(u, .45, .06))
@shot('f2', at('I carried an') - .03)
def f2(T_, u, d):
    sky('day'); F = street(118 + 5.0 * u); J.pose(F, **{**sneak(T_ * 9), 'face': 'sideL' if int(u * 3) % 2 else 'side', 'ra': (2.6, .1, .2, 0)}); return hill() + N(J) + brolly(a=.08 * math.sin(T_ * 9)) + folk(street(127), [(CR[0], -2.4, 0, -.9, 'giraffe', idle(T_), 'blank'), (CR[4], 2.6, -1.5, .9, 'snail', shrug(clamp(u)), 'side')], T_), lead(F, -1.2 + .8 * u, 5.4, 1.5, (0, 0, 1.6), 54)
@shot('f3', at('In the sun') - .03)
def f3(T_, u, d):
    sky('day'); F = town.PIER @ T(0, -14, .09); J.pose(F, x=0, y=0, **{**FLOOR, 'face': 'blank', 'ra': (2.5, .1, .25, 0), 'la': (.3, .3, .3, 0)}); o = brolly(); CR[2].pose(F, x=-1.05, y=.5, **{**FLOOR, 'ln': -.4, 'yaw': .2, 'face': 'side'}); CR[7].pose(F, x=1.1, y=.6, **{**FLOOR, 'ln': -.4, 'yaw': -.2, 'face': 'side'}); return hill() + N(J, CR[2], CR[7]) + o, mv(fr(F, 1.2 - .6 * u, -4.8, 1.0), fr(F, .0, 0, 1.25), 52)
@shot('f4', at('For a year') - .03)
def f4(T_, u, d):                                                   # the seasons run past
    F = P @ T(0, -9, 0); s = int(clamp(u / d) * 3.999); sky(('golden', 'grey', 'snow', 'day')[s]); J.pose(F, **{**idle(T_), 'face': ('calm', 'tired', 'pop', 'proud')[s], 'ra': (2.55, .1, .2, 0), **({} if s != 2 else {'la': (.6, -.6, 1.5, 0), 'tw': .03 * math.sin(T_ * 40)})}); return hill() + N(J) + brolly() + (weather('leaf', fr(F, 0, 0, 0), T_, 60, 5) if s == 0 else weather('rain', fr(F, 0, 0, 0), T_, 140, 6) if s == 1 else weather('snow', fr(F, 0, 0, 0), T_, 140, 6) + [('puff', T(*(J.hand('r') + (0, 0, 1.25))) @ S(.8, .8, .22), None, 0)] if s == 2 else weather('petal', fr(F, 0, 0, 0), T_, 60, 5)), mv(fr(F, -.4 + .5 * u, -5.4, 1.2), fr(F, 0, 0, 1.75), 52, sk=sum(shk(u, d * i / 4, .06, 14) for i in (1, 2, 3)))
@shot('f5', at('I only went out') - .03)
def f5(T_, u, d):                                                   # straight from above at noon
    sky('day', L=(.05, -.08, .99)); F = P @ T(0, -9.5 - 1.7 * u, 0); J.pose(F, **{**walk(T_ * 9), 'face': 'proud', 'hp': .3}); return hill() + N(J) + hand(gr(F, .35, .1, -.9), 0, .4 + .4 * math.sin(T_ * 12), .42, .2) + folk(P @ T(0, -10, 0), [(CR[1], -2.2, 1.5, .4, None, walk(T_ * 9), 'smile'), (CR[3], 2.0, -2.2, 2., None, walk(T_ * 9, .5), 'smile')], T_), mv(fr(F, .8 - 1.6 * u / d, -3.4, 6.4 - .5 * u), fr(F, 0, 0, .8), 50, roll=.2 - .3 * u / d)
@shot('f6', at('shadows are small') - .22)
def f6(T_, u, d):                                                   # the smallest chicken in the world
    sky('day', L=(.05, -.08, .99)); F = P @ T(0, -11, 0); b = 1. if .5 < u < .62 or .72 < u < .84 else 0.; J.pose(F, x=0, y=.2, **{**idle(T_), 'ln': .55, 'hp': -.5, 'face': 'down' if u < .6 else 'smile', 'cr': .05}); word('bok', fr(F, .62, -.5, .62), pop(u, .5, .1), .13, '#FFE27A'); return hill() + N(J) + hand(gr(F, .42, -.72, -.3), 0, .1 + .9 * b, .42, .5), mv(fr(F, .5 - .2 * u, -2.6, 1.5), fr(F, .12, -.2, .55 + .25 * u), 56)
@shot('f7', at('And when somebody') - .03)
def f7(T_, u, d):
    k = u > .5; inside('evening' if k else 'dark'); H = HALL; TEA.pose(H, x=-1.15, y=-.6, **{**idle(T_), 'yaw': -1.2, 'face': 'side', 'ra': (1.6, .25, .1, 0)}); J.pose(H, x=.5, y=3.4, **{**sneak(T_ * 8), 'yaw': 0, 'face': 'side' if not k else 'pop'}); k and lamp(fr(H, 0, 1, 2.8), 12, '#FFE9B0', 9); return in_hall() + draw(TEA) + N(J), mv(fr(H, .7 - .3 * u, -4.6, 1.5), fr(H, -.25, 1, 1.45), 60)
@shot('f8', at('turned on a') + .28)
def f8(T_, u, d):
    inside('evening'); H = HALL; lamp(fr(H, 0, -1, 2.6), 14, '#FFE9B0', 11); J.pose(H, x=-.7, y=9.8, **{**idle(T_), 'yaw': .1, 'hy': .7 if .2 < u < .5 else 0, 'face': 'pop', 'sq': 1.05}); return in_hall() + N(J) + [('hwall', H @ T(0, 12.2, 0))] + hand(H @ T(.45, 12.1, 1.8), 0, .5 + .5 * math.sin(T_ * 15), 1.2, 1.3), mv(fr(H, .2, 4.9 + .6 * u, 1.6), fr(H, 0, 12, 1.75), 58, sk=shk(u, .05, .07))
B('hwall', lambda b: b.box((4.2, .1, 3.3), T(0, .05, 1.65), '#FFE9B8'))
def crazy(T_, i): p = i % 3; return dance(T_ * 1.7) if p == 0 else {**dance(T_ * 1.7), 'ra': (2.9, .3, .1, 0), 'la': (-.6, .4, .3, 0), 'hr': .25 * math.sin(T_ * 12)} if p == 1 else {**cheer(T_ * 1.3), 'rl': (1.3, .3, .9), 'tw': .5 * math.sin(T_ * 11)}
@shot('f9', at('I danced') - .03)
def f9(T_, u, d):                                                   # the shadow dances too
    inside('evening'); H = HALL; lamp(fr(H, 0, 5, 2.6), 14, '#FFE9B0', 11); i = int(u / .26); J.pose(H, x=-.72, y=9.6, **{**crazy(T_, i), 'face': 'grin'}); return in_hall() + N(J) + [('hwall', H @ T(0, 12.2, 0))] + hand(H @ T(.5, 12.1, 1.75 + .2 * abs(math.sin(T_ * 11))) @ RY(.35 * math.sin(T_ * 11)), 0, .5 + .5 * math.sin(T_ * 22), 1.2, 1.3), mv(fr(H, .5 - .6 * u, 4.9, 1.3), fr(H, 0, 11, 1.7), 60, roll=.10 * math.sin(T_ * 8))
@shot('f10', ate('I danced') - .02)
def f10(T_, u, d):
    inside('evening'); H = HALL; lamp(fr(H, 0, 5, 2.6), 14, '#FFE9B0', 11); J.pose(H, x=0, y=6.0, **{**crazy(T_, 1 + int(u / .3)), 'yaw': T_ * 5, 'face': 'grin'}); return in_hall() + N(J), mv(fr(H, 0, 2.4, .5), fr(H, 0, 6, 1.45), 62, roll=-.12 + .3 * u)
@shot('f11', at('Badly') - .22)
def f11(T_, u, d):                                                  # nobody says a word
    inside('evening'); H = HALL; lamp(fr(H, 0, 2, 2.6), 14, '#FFE9B0', 11); J.pose(H, x=.55, y=2.2, **{'ra': (2.9, .3, .1, 0), 'la': (1.5, 1.2, .3, 0), 'rl': (1.2, .3, .9), 'yaw': PI + .2, 'hr': .2, 'face': 'grin'}); TEA.pose(H, x=-1.15, y=4.6, **{**idle(T_), 'yaw': .1, 'face': 'blank'}); DEX.pose(H, x=-.15, y=5.2, **{**idle(T_, 1), 'face': 'blank'}); CR[5].pose(H, x=1.1, y=4.9, **{**idle(T_, 2), 'yaw': -.1, 'face': 'blank' if (u % .6) > .1 else 'sleep'}); return in_hall() + draw(TEA, DEX, CR[5]) + N(J), mv(fr(H, .3, -2.4 + .3 * u, 2.5), fr(H, -.05, 4.5, 1.25), 54)
# ================================================================= 6. Shadow Day
@shot('g1', at('Then came Shadow') - .03)
def g1(T_, u, d): sky('golden'); k = ease(u / d); return hill() + stage(T_) + aud(T_, 'cheer') + weather('confetti', fr(P, 0, -9, 1), T_, 70, 7, 7), mv(fr(P, 7 - 5 * k, -23 + 4 * k, 11.5 - 8.3 * k), fr(P, 0, -6, 2.4 + .4 * k), 56, sr=40)
@shot('g2', at('One white wall') - .03)
def g2(T_, u, d): sky('golden'); k = ease(u / d); return hill() + stage(T_, .45, tri=False) + pet('cat', P @ T(-1.3 + 1.2 * u, -5.9, .40) @ RZ(PI / 2), T_, 1.), mv(fr(P, 3.4 - 1.8 * k, -10.6, .7), fr(P, .4, -4.7, 1.8 + 2.4 * k), 62, roll=.10 - .10 * k)
@shot('g3', at('One big lamp') - .03)
def g3(T_, u, d):
    sky('golden', 'dusk', .35); on = 1. if u > .45 else 0.; L = LP; return hill() + stage(T_, on) + (glow(fr(L, .15, .4, 2.35), .5 * math.exp(-max(0, u - .45) * 4) + .12, .45, 'orbw') if on else []) + aud(T_, 'watch', 4), mv(fr(P, -5.8 + .8 * u, -13.6, 1.1), fr(P, -2.4 + 1. * ease(ramp(u, .4, .8)), -9.6, 2.45), 52, sk=shk(u, .45, .08))
@shot('g4', at('The whole town') - .03)
def g4(T_, u, d): sky('golden'); k = ease(u / d); return hill() + aud(T_, 'cheer') + weather('confetti', fr(P, 0, -11, 1), T_, 60, 6, 6, 3), mv(fr(P, -2.5 + 4.6 * k, -5.8, 2.5), fr(P, -.8 + 1.4 * k, -12, 1.35), 58, roll=-.06 + .1 * k)
@shot('g5', at("Dex's bear") - .03)
def g5(T_, u, d):
    sky('golden'); q = EZ['back'](ramp(u, .1, .35)); DEX.pose(P, x=-1.15, y=-7.4, **{**idle(T_), 'yaw': PI - .5, 'hy': -1.0, 'ra': (.2, 1.45 * q + .1, 2.2 * q, 0), 'la': (.2, 1.45 * q + .1, 2.2 * q, 0), 'face': 'smirk'}); return hill() + stage(T_, tri=False) + N(DEX) + beast('bear', onwall(.0, 1.35 + .5 * q) @ RY(-.55 * q), T_ * 3, 1.7 + .5 * q), mv(fr(P, 1.9, -15.0 + .8 * u, .8), fr(P, 0, -5, 3.1), 56, roll=-.06, sk=shk(u, .35, .15))
@shot('g6', at('bear roared') + .35)
def g6(T_, u, d):                                                   # the wind of it in their faces
    sky('golden'); h = .35; L = [(CR[i], x, y, .0, None, {**idle(T_, i), 'ln': -.30, 'hair': .5 + .1 * math.sin(T_ * 40), 'ra': (-.5, .9, .3, 0), 'la': (-.5, .9, .3, 0), 'sd': .05 * math.sin(T_ * 40 + i)}, 'yell') for i, x, y in ((0, -.95, 0), (1, .1, .5), (3, 1.1, .1), (9, -.4, 1.5), (7, .8, 1.7))]; F = P @ T(0, -10, 0) @ RZ(PI); return hill() + folk(F, L, T_) + streaks(F @ T(0, -1, 0), T_ * 1.6, 22, 4), mv(fr(F, .2, -4.6 + .5 * u, 1.3), fr(F, .1, 0, 1.45), 54, sk=shk(u, .0, .10, 2.))
@shot('g7', at('The lamp shook') - .05)
def g7(T_, u, d): sky('golden'); s = math.exp(-u * 1.0); return hill() + stage(T_, .6 + .4 * abs(math.sin(T_ * 31)), 1.5 * s) + aud(T_, 'up', 3) + debris('spark', fr(LP, 0, 0, 2.3), u, .0, 14, (0, 0, 2), 2.), mv(fr(P, -1.0 - .6 * u, -14.0, 1.0), fr(LP, .3, .3, 2.25), 44, sk=shk(u, .0, .10, 2.5), roll=.05)
@shot('g8', at("Mia's wolf howled") - .03)
def g8(T_, u, d):
    sky('golden'); q = EZ['back'](ramp(u, .15, .4)); MIA.pose(P, x=1.2, y=-7.4, **{**idle(T_), 'yaw': PI + .5, 'hy': 1., 'hp': .5 * q, 'ra': (2.4, .3, .6, 0), 'la': (2.4, .3, .6, 0), 'face': 'wow'}); return hill() + stage(T_, tri=False) + N(MIA) + beast('wolf', onwall(-.2, 1.1 + .5 * q) @ RY(-.75 * q), T_ * 2, 1.6 + .5 * q), mv(fr(P, -2.0 + .5 * u, -14.6, 1.0), fr(P, 0, -5, 3.1), 56, roll=.07)
@shot('g9', at('wolf howled') + .55)
def g9(T_, u, d): sky('golden'); q = ease(u / d); return hill() + stage(T_, tri=False) + beast('wolf', onwall(-.3, -1.3) @ RY(-.6), T_ * 5, 2.9) + [thing('ring', T(*fr(SW, 1.6, -.4, 5.2)) @ RX(PI / 2) @ S(.3 + 1.5 * ((u * 3 + i / 3) % 1)), .6 * (1 - (u * 3 + i / 3) % 1), True) for i in range(3)], mv(fr(P, .8, -10.5, 2.2), fr(P, .2, -5, 3.9 + .3 * q), 52 - 5 * q, sk=shk(u, 0, .06, 1.))
@shot('g10', at('Windows broke') - .05)
def g10(T_, u, d):
    sky('golden'); F = street(46); c = fr(F, 5.9, -1, 3.2); o = []
    for i in range(5): p = fr(F, 5.6, 4 - 3.6 * i, 2.6 + 2.8 * (i % 2)); o += debris('glass', p, u, .06 + .13 * i, 16, (F[:3, 0] * -4)[:3] + np.array((0, 0, 2.5)), 2.2, seed=i, floor=fr(F, 3, 0, .2)[2] - .3, k=1.5) + burst(p, fr(F, -4, -8, 2), u, .06 + .13 * i, 12, 1.4)
    CR[2].pose(F, x=1.7, y=-2.5, **{**panic(T_), 'yaw': .5, 'cr': .15, 'face': 'yell'}); return hill() + o + draw(CR[2]), mv(fr(F, -3.6 + .7 * u, -9.6 - .8 * u, 1.5), fr(F, 3.6, 0, 3.0), 60, sk=sum(shk(u, .06 + .13 * i, .07) for i in range(5)))
@shot('g11', at('My chicken went') - .05)
def g11(T_, u, d): sky('golden'); J.pose(P, x=0, y=-7.8 , **{**idle(T_), 'cr': .03, 'face': 'lost' if u < .5 else 'grit', 'hr': .04 * math.sin(T_ * 30), 'ra': (.3, -.05, .5, 0), 'la': (.3, -.05, .5, 0)}); return hill() + stage(T_, tri=False) + N(J), close(J, .25 - .3 * u, 2.6 - .4 * u, -.2, 42)
@shot('g12', at('chicken went') + .55)
def g12(T_, u, d):                                                  # a very big wall, a very small sound
    sky('golden'); t = ate('My chicken went') + .42 - S0('g12'); b = 1. if t < u < t + .13 or t + .20 < u < t + .36 else 0.; J.pose(P, x=-1.25, y=-7.0, **{**idle(T_), 'yaw': PI - .6, 'hy': -.4, 'face': 'grit'}); word('bok.', fr(SW, 1.5, -.3, 4.2), pop(u, t, .12), .45, '#E0362E', rot=-5); return hill() + stage(T_, tri=False) + N(J) + hand(onwall(.5, 2.2) @ RY(.08 * b), 0, .05 + .95 * b, 1.25, 1.45), mv(fr(P, .1, -13.8 + .5 * u / d, 1.5), fr(P, .0, -5, 2.9), 56)
def S0(n): return next(s['t0'] for s in SH if s['name'] == n)
@shot('g13', at('They laughed so') - .04)
def g13(T_, u, d):                                                  # on the floor
    sky('golden'); o = []
    for i in range(9): x, y = AUD[i]; CR[i].pose(P, x=x, y=y, **({**LIE, 'z': -.62 + .08 * abs(math.sin(T_ * 12 + i)), 'yaw': i * 1.1, 'roll': .3 * math.sin(T_ * 6 + i), 'rl': (.9 + .7 * math.sin(T_ * 16 + i), .1, .8), 'll': (.9 - .7 * math.sin(T_ * 16 + i), .1, .8)} if i % 2 else {**laugh(T_, 1.5, i), 'yaw': .3 * (i - 4)}), face='haha'); o += N(CR[i])
    return hill() + o, mv(fr(P, -2.6 + 1.6 * u, -16.6 + .6 * u, 3.3 - .4 * u), fr(P, 0, -11.2, .7), 56, roll=.08)
@shot('g14', at('the fire brigade') - .06)
def g14(T_, u, d):                                                  # and the firemen too
    sky('golden'); q = EZ['out'](ramp(u, 0, .55)); M = P @ T(2.0, -6.8 + 11 * (1 - q) * 0 - 0, 0) @ T(5.0 * (1 - q), -9 * (1 - q), 0) @ RZ(-.55) ; M = P @ T(1.7 + 7 * (1 - q), -10.2 - .0, 0) @ RZ(-1.05) @ RX(-.06 * math.sin(PI * ramp(u, .4, .75))); CR[11].pose(P, x=-1.5, y=-13.0, **{**laugh(T_, 1.5), 'yaw': .2, 'face': 'haha'}); FM.pose(P, x=.3, y=-13.3 - .0, **{**(jump(.5) if u < .8 else laugh(T_, 1.5, 2)), 'z': .5 * math.sin(PI * ramp(u, .55, .85)), 'yaw': -.1, 'face': 'grit' if u < .85 else 'haha'}); return hill() + [('truck', M)] + draw(CR[11], *([FM] if u > .5 else [])) + dust(fr(M, 0, -3, .1), u, .45, 10, .09, 2.), mv(fr(P, -1.2 + .5 * u, -18.6, 1.2), fr(P, .4, -11, 1.6), 60, sk=shk(u, .5, .12))
FM = person('fire', '#E0362E', '#23283C', hair='cap_hat', hcol='#F2C24E', skin='#C98E62', shoe='#23283C'); FM.fc = 'crowd3'
# ================================================================= 7. The Dim
DP = P @ T(1.5, -8.6, 0)
def sunthing(k): return fr(P, 26, 150, 52)
@shot('h1', at('And then the sun') - .04)
def h1(T_, u, d):
    k = ease(ramp(u, .35, .8)); dark(k); return hill() + stage(T_, 1 - .8 * k) + aud(T_, 'laugh' if u < .4 else 'up', 8), mv(fr(P, 1.6 - .4 * u, -6.2, 1.2 + .1 * u), fr(P, 0, -11.5, 1.45 + .5 * k), 56, roll=-.05)
@shot('h2', at('sun went out') - .02)
def h2(T_, u, d):                                                   # something bites the sun
    k = ease(ramp(u, .05, .42)); dark(k, dr=.0001, fn=300, ff=1500); c = np.array((-8., 40., 112.)); z = 1 - .85 * ramp(u, .42, .6); return hill() + ([thing('sunb', T(*c) @ S(13 * z), 1., False, 0)] if u < .6 else []) + noshade(dim(T(*(c + (34 * (1 - k) + 8, -22, -15))) @ RZ(-.45), T_, 1. if u < .40 else .15 + .3 * abs(math.sin(T_ * 22)), 17.)), mv((-30, -262, 14), (-8, -40, 78), 48, sk=shk(u, .42, .8, 6))
@shot('h3', at('sun went out') + .72)
def h3(T_, u, d):                                                   # it falls into the square
    dark(1.); t0 = .28; q = ramp(u, 0, t0); z = 16 * (1 - q * q); s = 1 - .28 * math.exp(-max(0, u - t0) * 7) * (u > t0); p = fr(DP, 0, 0, 0); return hill() + stage(T_, .2, .6 * (u > t0)) + dim(DP @ T(0, 0, z) @ S(1 / s ** .5, 1 / s ** .5, s), T_, .2, 2.1) + (dust(p, u, t0, 26, .30, 7) + cracks(p, u, t0, 5) + debris('stone', p, u, t0, 16, (0, 0, 5), 4)), mv(fr(P, -2.2, -17.6, .7), fr(P, .9, -8, 2.7), 62, sk=shk(u, t0, .40, 5), roll=.06)
@shot('h4', MK['m1'][0] - .03)
def h4(T_, u, d):                                                   # Hungry.
    dark(1.); lamp(fr(DP, -1, -5, 1.5), 9, '#B79CFF', 12); m = .25 + .65 * math.sin(PI * clamp((u - .15) / 1.1)) if u < 1.25 else .15; k = ease(u / d); return hill() + stage(T_, .2) + dim(DP @ RZ(-.15), T_, m, 2.3), mv(fr(DP, -1.2 + .5 * k, -8.2 + 2.0 * k, 1.0), fr(DP, 0, 0, 2.35), 52, roll=-.06 + .1 * k, hand=.04, t=T_ * 2)
@shot('i1', at('The Dim eats') - .03)
def i1(T_, u, d):                                                   # shadows slide over the ground to it
    dark(1.); lamp(fr(DP, -2, -5, 2), 9, '#B79CFF', 12); eye = fr(P, -1.5 + .4 * u, -18.5, 3.6); m = fr(DP, -.4, -3.0, 1.5); o = []
    for i, j in enumerate((0, 1, 2, 6, 4, 8)): x, y = AUD[j]; o += [(f's_{KD[(0, 4, 7, 3, 1, 9)[i]]}', (lambda F_: F_)(bill(lerp(fr(P, x, y, .1), m, clamp(u * 1.15 - .1 * i) ** 1.6), eye) @ RY(-2 * clamp(u * 1.15 - .1 * i)) @ S(max(.02, .95 * (1 - .85 * clamp(u * 1.15 - .1 * i) ** 2)))), None, 0)]
    return hill() + stage(T_, .7, tri=False) + dim(DP @ RZ(-.1), T_, .95, 2.2) + aud(T_, 'panic', 10, skip=(0, 1, 4, 5, 6, 7)) + o + streaks(DP @ RZ(.2), T_, 14, 3), mv(eye, fr(P, .6, -9, 2.0), 58, roll=.05)
@shot('i2', at('And without your') - .03)
def i2(T_, u, d):                                                   # a man at his soup
    dark(.85, si=1.4, hi=1.9); F = P @ T(-6.0, -9.5, 0) @ RZ(-.2); lamp(fr(F, -1, -2.5, 2.4), 8, '#FFD9A0'); eye = fr(F, .7 - .5 * u, -4.9, 1.7); q = clamp((u - .15) * 1.8); CR[3].pose(F, **{**keys(u, (0, dict(ra=(1.2, -.1, 1.1, 0), la=(.9, .2, .8, 0))), (.55, dict(ra=(1.4, -.1, 1.3, 0))), (.95, dict(ra=(.9, -.05, .5, 0), la=(.1, .1, .1, 0), ln=.22, cr=.06, hp=-.3), 'inn')), 'face': 'smile' if u < .4 else 'pop' if u < .9 else 'tired'}); return hill() + draw(CR[3]) + [('ctab', F @ T(0, -.85, 0)), ('spoon', in_hand(CR[3], 'r') @ RX(1.4))] + suck('elephant', fr(F, .7, .8, .3), fr(F, 5.5, -1, 2.5), q, eye, 1.0), mv(eye, fr(F, .1, -.3, 1.4), 50)
@shot('i3', at("can't even lift") - .03)
def i3(T_, u, d):                                                   # the spoon wins
    dark(.85, si=1.4, hi=1.9); F = P @ T(-6.0, -9.5, 0) @ RZ(-.2); lamp(fr(F, -1, -2.5, 2.4), 8, '#FFD9A0'); w = .03 * math.sin(T_ * 60) * (u < .8); f = u > .82; CR[3].pose(F, **({'ln': .30 + w, 'cr': .10, 'hp': -.1, 'ra': (1.0 + w, -.1, .55, 0), 'la': (1.0 - w, -.1, .55, 0), 'face': 'grit'} if not f else {'ln': .95, 'cr': .18, 'y': .15, 'hp': -.35, 'ra': (.7, .3, .4, 0), 'la': (.7, .3, .4, 0), 'face': 'dizzy'})); s = fr(F, .0, -1.02, 1.02 + abs(w)); not f and (CR[3].grab('r', s + (-.1, 0, .06)), CR[3].grab('l', s + (.1, 0, .06))); return hill() + draw(CR[3]) + [('ctab', F @ T(0, -.85, 0)), ('spoon', T(*(s + (-.05, -.05, 0))) @ RZ(PI / 2) @ RX(1.45) @ S(1.5) @ T(0, 0, -.18))] + dust(fr(F, 0, -.8, 1.0), u, .86, 7, .08, 1.2, .3), mv(fr(F, -.35 + .2 * u, -3.0, 1.75), fr(F, 0, -.6, 1.3), 44, sk=shk(u, .86, .05))
@shot('i4', at('It ate the bear') - .03)
def i4(T_, u, d):
    dark(1.); lamp(fr(DP, -3, -5, 2), 11, '#B79CFF', 12); eye = fr(P, -2.4 + .5 * u, -18.6, 1.4); DEX.pose(P, x=-2.5, y=-10.4, **{**idle(T_), 'yaw': 1.7, 'ln': -.2 + .3 * u, 'ra': (1.6, .3, .1, 0), 'la': (1.6, .3, .1, 0), 'face': 'yell'}); return hill() + stage(T_, .75, tri=False) + N(DEX) + dim(DP @ T(.3, 0, 0) @ RZ(-.45), T_, 1., 2.3) + suck('bear', fr(P, -2.3, -11.2, .5), fr(DP, -.75, -3.0, 1.3), u * 1.25, eye, 1.25) + streaks(DP @ RZ(.9), T_, 12, 3), mv(eye, fr(P, -.2, -9, 2.2), 58, roll=-.06)
@shot('i5', at('in one bite') - .05)
def i5(T_, u, d): dark(1.); lamp(fr(DP, -1, -5, 1.5), 9, '#B79CFF', 12); c = u > .3; return hill() + dim(DP @ RZ(.05), T_, 1. if u < .3 else .0 + .25 * abs(math.sin(T_ * 12)), 2.3, .25 * EZ['back'](ramp(u, .35, .6))) + (still('bear', bill(fr(DP, 0, -2.6, 1.2), fr(DP, 0, -9, 1)), .5 * (1 - u * 2)) if u < .28 else []), mv(fr(DP, .8 - .5 * u, -7.0, 1.2), fr(DP, 0, 0, 2.3), 50, sk=shk(u, .30, .22), roll=.08)
@shot('i6', at('Dex fell over') - .04)
def i6(T_, u, d): dark(1., si=1.2, hi=1.7); F = P @ T(-2.4, -10.4, 0); lamp(fr(F, 0, -3, 2), 9, '#D9C8FF'); DEX.pose(F, **{**SOCK(clamp(u / 1.0)), 'yaw': -.5, 'face': 'pop' if u < .2 else 'blank' if u < .6 else 'dizzy'}); return hill() + stage(T_, .2, tri=False) + N(DEX) + dust(fr(F, 0, -.8, .05), u, .74, 12, .10, 2.8), mv(fr(F, 1.2 - .5 * u, -4.8, 1.1), fr(F, 0, -.3, 1.25 - .55 * ease(ramp(u, .4, .8))), 50, sk=shk(u, .74, .10))
@shot('i7', at('like a sock') + .22)
def i7(T_, u, d): dark(1., si=1.2, hi=1.8); F = P @ T(-2.4, -10.4, 0); lamp(fr(F, 0, -2.4, 2), 9, '#D9C8FF'); DEX.pose(F, **{**LIE, 'z': -.62 + .03 * math.sin(T_ * 3), 'yaw': 2.0, 'hy': .3, 'ra': (.9, 1.3, .2, 0), 'la': (.2, .9, .9, 0), 'rl': (.1, .4, .1), 'll': (.1, .3, .7), 'face': 'dizzy'}); h = DEX.at('head'); return hill() + N(DEX) + [('star', T(*(h + (.5 * math.cos(T_ * 5 + i * 2.1), .5 * math.sin(T_ * 5 + i * 2.1), .55))) @ S(.6), None, 0) for i in range(3)], mv(fr(F, -.2 + .4 * u, -3.0, 3.1), (DEX.at('tor') + h) / 2, 50, roll=-.10 + .15 * u)
@shot('i8', at('It ate the rhino') - .03)
def i8(T_, u, d):
    dark(1.); lamp(fr(DP, -3, -5, 2), 11, '#B79CFF', 12); eye = fr(P, -.6 - .4 * u, -19.0, 1.0); F = P @ T(-1.6, -11.6, 0) @ RZ(-.7); BAB.pose(F, **{**SIT, 'z': .42, 'face': 'yell', 'ra': (2.6, .4, .2, 0), 'la': (2.6, .4, .2, 0)}); return hill() + stage(T_, .75, tri=False) + [('pram', F)] + N(BAB) + dim(DP @ T(.3, 0, 0) @ RZ(-.45), T_, 1., 2.3, .35) + suck('rhino', fr(P, -2.0, -11.2, .5), fr(DP, -.7, -3.0, 1.3), u * 1.0, eye, 1.15) + streaks(DP @ RZ(.9), T_, 12, 3), mv(eye, fr(P, .1, -9, 2.2), 58, roll=.09, sk=shk(u, .85, .15))
@shot('i9', at('The baby finally') - .03)
def i9(T_, u, d):
    dark(1., si=1.2, hi=1.9); F = P @ T(-1.6, -11.6, 0); lamp(fr(F, .6, -2.4, 2), 9, '#FFE0C0'); q = ramp(u, .3, .75); k = ease(u / d); BAB.pose(F, **{**SIT, 'z': .42 - .06 * q, 'face': 'blank' if u < .35 else 'tired' if u < .6 else 'sleep', 'hr': .35 * q, 'hp': -.25 * q, 'ra': (.6, .1, .6, 0), 'la': (.6, .1, .6, 0)}); [word('z', BAB.at('head', .35, -.2, .5) + (.28 * v, 0, .75 * v), pop(v, .02, .2), .15 + .12 * v, '#BFE9FA', a=1 - v ** 3) for v in [((u - .7) * .8 + i / 3) % 1 for i in range(3)] if u > .75]; return hill() + [('pram', F)] + N(BAB), mv(fr(F, .8 - .6 * k, -3.6 + 1.0 * k, 1.6), fr(F, 0, 0, 1.28), 44)
@shot('i10', at("It ate Mia's") - .03)
def i10(T_, u, d):
    dark(1.); lamp(fr(DP, -3, -5, 2), 11, '#B79CFF', 12); eye = fr(P, -3.4 + .7 * u, -18.2, 1.8); MIA.pose(P, x=-1.7, y=-11.0, **{**idle(T_), 'yaw': PI - .8, 'ln': -.1, 'face': 'yell', 'ra': (1.8, .3, .1, 0), 'la': (1.8, .3, .1, 0)}); return hill() + stage(T_, .75, tri=False) + N(MIA) + dim(DP @ T(.3, 0, 0) @ RZ(-.55), T_, 1., 2.4, .6) + suck('wolf', fr(P, -1.9, -11.4, .7), fr(DP, -.8, -3.1, 1.4), u * 1.15, eye, 1.25) + streaks(DP @ RZ(.9), T_, 12, 3), mv(eye, fr(P, .0, -9, 2.2), 58, roll=-.09)
@shot('i11', at("ate Mia's wolf") + .8)
def i11(T_, u, d): dark(1., si=1.2, hi=1.8); F = P @ T(-1.7, -11.0, 0); lamp(fr(F, .4, -2.4, 2), 9, '#D9C8FF'); MIA.pose(F, **{**SOCK(clamp(.25 + u / .8)), 'yaw': .4, 'face': 'plead' if u < .4 else 'tired'}); return hill() + stage(T_, .2, tri=False) + N(MIA) + dust(fr(F, 0, -.8, .05), u, .4, 12, .10, 2.6), mv(fr(F, -1.0 + .3 * u, -4.4, .8), fr(F, .1, -.4, .95 - .4 * ease(ramp(u, .1, .5))), 50, sk=shk(u, .40, .08))
@shot('i12', at('And then it saw') - .03)
def i12(T_, u, d): dark(1.); lamp(fr(DP, -1, -5, 1.5), 10, '#B79CFF', 12); y = mix(.9, -.1, EZ['snap'](ramp(u, .25, .5))); return hill() + stage(T_, .2) + dim(DP @ RZ(y), T_, .14, 2.3, .7), mv(fr(DP, -.8, -9.6 + 1.6 * ease(ramp(u, .3, .8)), 1.0), fr(DP, 0, 0, 2.6), 50, sk=shk(u, .45, .05))
@shot('i13', at('saw my chicken') + .12)
def i13(T_, u, d):                                                  # what it sees
    dark(1., si=1.1, hi=1.6); lamp(fr(P, -1.5, -10, 2.4), 13, '#FFE9B0', 10); J.pose(P, x=-1.5, y=-7.0, **{**shiver(T_), 'yaw': .2, 'face': 'pop'}); return hill() + stage(T_, .75, tri=False) + down(T_, 9) + N(J) + hand(onwall(-.1, 2.3) @ RY(.03 * math.sin(T_ * 38)), 0, .3 + .3 * math.sin(T_ * 30), 1.5, 1.4), mv(fr(P, 1.7 - .5 * u, -14.4 + .8 * u, 4.4), fr(P, -.6, -5.5, 2.1), 54)
@shot('i14', MK['m2'][0] - .03)
def i14(T_, u, d): dark(1.); lamp(fr(DP, -2, -6, 1.5), 11, '#B79CFF', 13); h = max(math.sin(PI * clamp((u - .25) / .5)), math.sin(PI * clamp((u - 1.05) / .5)), 0); J.pose(P, x=-1.9, y=-11.2, **{**shiver(T_), 'yaw': PI - .8, 'face': 'pop'}); return hill() + stage(T_, .2) + N(J) + dim(DP @ T(.2, .3, .35 * h) @ RZ(-.5) @ RX(.12 * h), T_, .15 + .8 * h, 2.5, .8), mv(fr(P, -3.0 + .4 * u, -15.4, .9), fr(P, .3, -8.6, 2.5), 56, roll=.08, sk=shk(u, .35, .10) + shk(u, 1.15, .10))
@shot('i15', MK['m2'][0] + 1.62)
def i15(T_, u, d): dark(1.); lamp(fr(DP, -1, -5, 1.5), 10, '#B79CFF', 12); m = .3 + .6 * abs(math.sin(T_ * 9)) if u < 1.05 else .2; return hill() + dim(DP @ RZ(-.05) @ RY(.08 * math.sin(T_ * 11)), T_, m, 2.5, .8), mv(fr(DP, .5, -8.0 + 1.0 * u, .8), fr(DP, 0, 0, 2.5), 48, roll=-.12, hand=.05, t=T_ * 2)
# ================================================================= 8. the promise
@shot('j1', at('I could have run') - .04)
def j1(T_, u, d):                                                   # the empty street behind him
    dark(1., si=1.2, hi=1.7); k = ease(ramp(u, .1, .6)); lamp(fr(P, -2.2, -10.0, 2.2), 13, '#FFE0C0'); J.pose(P, x=-1.8, y=-12.2, **{**idle(T_), 'yaw': PI + .3, 'hy': -.3 + .9 * k, 'ln': .12, 'face': 'side'}); return hill() + N(J), mv(fr(P, -2.6 + .3 * u, -8.8, 2.0), fr(P, -.9, -22, .9), 56)
@shot('j2', at('But Mia was') - .04)
def j2(T_, u, d): dark(1., si=1.2, hi=1.8); F = P @ T(-1.7, -11.0, 0); lamp(fr(F, .4, -2.0, 2), 10, '#FFD9C0'); MIA.pose(F, **{**LIE, 'yaw': 1.9, 'hy': .25, 'ra': (1.2, .9, .3, 0), 'la': (.2, .5, .4, 0), 'rl': (.1, .2, .4), 'll': (.1, .2, .1), 'face': 'tired' if u < .7 else 'sleep'}); h = MIA.at('head'); return hill() + N(MIA) + down(T_, 0), mv(fr(F, -.5 + .5 * u, -2.9 + .3 * u, 2.7 - .3 * u), (MIA.at('tor') + h * 2) / 3, 48, roll=.06)
@shot('j3', at('So I broke') - .04)
def j3(T_, u, d): dark(1., si=1.2, hi=1.7); lamp(fr(P, -1.4, -14.2, 1.6), 11, '#FFE0B0'); q = EZ['back'](ramp(u, .3, .55)); J.pose(P, x=-1.8, y=-12.2, **{**idle(T_), 'hp': -.35 + .35 * q, 'face': 'down' if u < .32 else 'angry', 'ln': .1 - .05 * q}); return hill() + stage(T_, .2) + N(J), close(J, -.35 + .25 * u, 2.7 - .7 * ease(u / d), -.25, 42, roll=.05)
@shot('j4', at('I picked up') - .03)
def j4(T_, u, d):                                                   # he takes the lamp off its stand
    dark(1., si=1.2, hi=1.7); q = EZ['back'](ramp(u, .3, .6)); lamp(fr(LP, .6, -2.4, 2.2), 11, '#FFE0B0'); J.pose(LP, x=0, y=.85, **{'yaw': 0, 'ra': (2.0, .1, .3, 0), 'la': (2.0, .1, .3, 0), 'face': 'grit', 'ln': .1 - .2 * q, 'cr': .1 * (1 - q)}); h = LP @ T(0, .1 + .1 * q, 2.0 + .55 * q); J.grab('r', fr(h, -.32, .15, 0)); J.grab('l', fr(h, .32, .15, 0)); return hill() + N(J) + [('ltri', LP @ T(-.95, .5, 0) @ RY(-.35 * q)), ('lhead', h @ RZ(.25))] + sparks(fr(LP, 0, .1, 2.1), T_, 6) * (u > .3), mv(fr(LP, 1.2 - .4 * u, -5.0, .8), fr(LP, 0, .4, 1.9), 52, sk=shk(u, .35, .10))
JP = P @ T(-1.35, -8.3, 0)
@shot('j5', at('And I turned') - .03)
def j5(T_, u, d):                                                   # the red knob
    dark(1., si=1.2, hi=1.7); q = ramp(u, .2, .8); J.pose(JP, **{**hold2(), 'face': 'grit', 'yaw': .15}); o = held(T_, .15 + .6 * q); k = J.at('tor', .32, -.75, .32); return hill() + stage(T_, .3 + .5 * q, tri=False) + N(J) + o, mv(k + (.9 - .3 * u, -2.0, .35), k + (-.25, 0, .05), 46, roll=.08, sk=shk(u, .25, .02) + shk(u, .55, .03))
@shot('j6', at('all the way up') + .02)
def j6(T_, u, d):                                                   # white
    q = EZ['out'](ramp(u, .12, .5)); hero(.8 * q); J.pose(JP, **{**hold2(.15), 'face': 'yell', 'hair': .5 * q, 'ln': -.12}); o = held(T_, 1.3 * q + .2); p = J.at('tor', 0, -.9, .4); return hill() + stage(T_, .4 + .6 * q, tri=False) + N(J) + o + [thing('blast', T(*p) @ S(.3 + 13 * ramp(u, .12, .45)), .55 * (1 - ramp(u, .2, .75)), True)] + burst(p, fr(P, -1, -17, 1), u, .12, 20, 4., .4) + down(T_, 0), mv(fr(JP, .7 - .3 * u, -6.6 - 1.4 * q, .8), fr(JP, .5, 0, 2.0), 54, sk=shk(u, .14, .2)), dict(flash=0)
def hw(T_, o_, beak, size, z=2.4, x=.9, arm=1.6): return hand(onwall(x, z), o_, beak, size, arm)
@shot('k1', at('See, it was') - .30)
def k1(T_, u, d): hero(); k = ease(u / d); J.pose(JP, **{**hold2(), 'face': 'calm'}); o = held(T_, 1.); return hill() + stage(T_, 1., tri=False) + N(J) + o + hw(T_, 0, .25, 1.75, 2.4, .35), mv(fr(P, .0, -15.0 + 1.6 * k, 1.1), fr(P, -.45, -5, 2.5), 56)
@shot('k2', at('never a chicken') + .02)
def k2(T_, u, d): hero(); lamp(fr(DP, -3, -4, 2), 14, '#FFE9B0', 12); q = EZ['back'](ramp(u, .3, .6)); return hill() + dim(P @ T(3.4, -10.5, 0) @ RZ(-.35 + .1 * q) @ RY(.22 * q), T_, 0 if u < .3 else .12, 2.0, .6), mv(fr(P, 1.6, -19.4 + .8 * u, 1.6), fr(P, 3.4, -10.5, 2.1), 48)
@shot('k3', at('It was a hand') - .20)
def k3(T_, u, d): hero(); k = ease(u / d); return hill() + stage(T_, 1., tri=False) + hw(T_, .10 * EZ['back'](ramp(u, .45, .75)), .3 * (1 - k), 2.3, 2.5, .0, 1.6), mv(fr(P, 1.2 - 1.2 * k, -12.4 + 1.8 * k, 1.8), fr(P, .15, -5, 3.0), 48, roll=.04 * (1 - k))
@shot('k4', at('Making a chicken') - .12)
def k4(T_, u, d): hero(); J.pose(JP, **{**hold2(), 'face': 'sly' if u > .5 else 'calm', 'hp': -.05}); o = held(T_, 1., -.32); return hill() + stage(T_, 1., tri=False) + N(J) + o, close(J, .2 - .35 * u, 2.7 - .4 * u, -.10, 42)
@shot('l1', ate('Making a chicken') + .12)
def l1(T_, u, d):                                                   # the fingers open
    hero(); q = EZ['back'](ramp(u, .15, .75)); return hill() + stage(T_, 1., tri=False) + hw(T_, clamp(.1 + .9 * q, 0, 1.1) + .05 * math.sin(T_ * 17) * (u > .7), .2 * (1 - q), 2.4 + .6 * q, 2.6, .0, 1.6), mv(fr(P, .3, -11.2 - .9 * q, 1.2), fr(P, 0, -5, 3.4), 54, sk=sum(shk(u, .2 + .12 * i, .05, 12) for i in range(5)))
@shot('l2', ate('Making a chicken') + 1.10)
def l2(T_, u, d):                                                   # the wall is too small
    hero(); q = EZ['io'](u / d); J.pose(JP, **{**hold2(), 'face': 'calm'}); o = held(T_, 1.); return hill() + stage(T_, 1., tri=False) + N(J) + o + hand(SW @ T(.3, -.35, 2.8 + 5.5 * q), 1., 0, 3.0 + 5.5 * q, 2.5), mv(fr(P, -.8, -13.6 - 2.6 * q, .6), fr(P, 0, -5, 3.6 + 5 * q), 64, roll=.05 * q, sk=shk(u, .1, .10, 2))
@shot('l3', ate('Making a chicken') + 1.95)
def l3(T_, u, d):                                                   # it stands up behind the town
    hero(); q = EZ['io'](ramp(u, 0, .85)); J.pose(P, x=.5, y=-11.0, **{**hold2(), 'yaw': PI, 'face': 'calm'}); o = held(T_, 1.); return hill() + stage(T_, 1., tri=False) * 0 + N(J) + o + giant(P @ T(-11, 62, -62 + 60 * q), T_, 64., .0, 0, 1.), mv(fr(P, .9, -16.4, .35), fr(P, -2.8, 12, 6 + 13 * q), 72, sk=shk(u, .05, .14, 1.5), sr=30)
@shot('l4', ate('Making a chicken') + 2.80)
def l4(T_, u, d): hero(.9); q = ease(u / d); return hill() + giant(T(-6, 40, 20 + 24 * q), T_, 116., .0, 0, 1.), mv((-52 + 8 * q, -292 + 6 * q, 7), (-12, -100, 56 + 8 * q), 66, sr=60, roll=.05 - .05 * q, sk=shk(u, 0, .5, 2))
@shot('l5', ate('Making a chicken') + 3.60)
def l5(T_, u, d): hero(.9); q = clamp(pop(u, .15, .12)); return hill() + giant(T(-6, 40, 44), T_, 116., .0, 0, 1 - q), mv((-20 + 4 * u, -160, 92), (-6, 40, 137), 40 - 4 * ease(u / d))
# ================================================================= 9. up and up
@shot('m1', at('The Dim looked') - .04)
def m1(T_, u, d): hero(); lamp(fr(DP, -3, -5, 3), 15, '#FFE9B0', 13); F = P @ T(1.2, -9.5, 0); return hill() + stage(T_, .8, tri=False) + dim(F @ RX(-.45 * EZ['back'](ramp(u, .25, .6))), T_, 0, 1.9 - .3 * u, .5, 'small'), mv(fr(F, -.6 + .3 * u, -6.0, 6.2), fr(F, 0, 0, 1.6), 46, roll=.05)
@shot('m2', at('And up') - .05)
def m2(T_, u, d): hero(); k = ease(u / d); F = P @ T(.55, -12.6, 0); return hill() + dim(F @ RZ(PI) , T_, 0, .42, .2, 'small') + giant(P @ T(-11, 58, -3), T_, 66., .15, 0, 0), mv(fr(P, -.2, -16.0, .7), lerp(fr(P, .8, -4, 2.4), fr(P, -11, 58, 50), k), 60, roll=-.04)
@shot('m3', at('And up', 1) - .05)
def m3(T_, u, d): hero(); k = ease(u / d); F = P @ T(0, -10, 0); return hill() + dim(F @ RX(-.5), T_, 0, 1.15 - .65 * k, .2, 'small') + down(T_, 9), mv(fr(P, .5 - .5 * k, -13.5, 5 + 7 * k), fr(P, 0, -10, .6), 50, roll=.25 * k)
@shot('m4', at('And up', 1) + .86)
def m4(T_, u, d): hero(.9); k = ease(u / d); return hill() + giant(P @ T(-10, 60, -14 - 8 * k) @ RY(.10 * k), T_, 78., 0, 0, 1. if .55 < u < .62 else 0), mv(fr(P, 0, -11, .8), fr(P, -10, 58, 42 - 6 * k), 58 - 8 * k)
@shot('m5', MK['m3'][0] - .12)
def m5(T_, u, d): hero(); F = P @ T(0, -10, 0); lamp(fr(F, -.6, -1.6, 1.4), 6, '#FFE9B0', 5); return hill() + dim(F @ RY(.03 * math.sin(T_ * 40)), T_, .16 if .12 < u < .5 else 0, .33, 0, 'small'), mv(fr(F, .15 - .1 * u, -2.0, .42), fr(F, 0, 0, .40), 40)
@shot('n1', at('And it spat') - .04)
def n1(T_, u, d):                                                   # popcorn
    sky('storm', 'day', ease(ramp(u, .1, .8))); F = P @ T(0, -10, 0); m = fr(F, 0, -.4, .6); eye = fr(P, -1.2 + .6 * u, -19, 2.4); o = []
    for i, k in enumerate(('bear', 'rhino', 'wolf', 'elephant', 'giraffe', 'goose', 'cat', 'mouse', 'snail', 'goose')): v = u - .08 - .055 * i; a = ((i * 7) % 10) / 4.5 - 1.0; v > 0 and o.extend(still(k, bill(m + np.array((4.0 * a * v, 1.5 * v * (hh(i) - .5) * 4, (7.6 + 1.6 * (i % 3)) * v - 5.4 * v * v)), eye) @ RY(5 * v * (1 if a > 0 else -1)), min(.62, .15 + 1.2 * v)))
    return hill() + dim(F @ S(1 + .15 * math.sin(T_ * 40)), T_, 1., .55, .3 * abs(math.sin(T_ * 30)), 'small') + down(T_, 9) + o, mv(eye, fr(P, 0, -9, 3.0 + .8 * ease(u / d)), 56, sk=shk(u, .1, .08, 2))
@shot('n2', ate('spat out everybody') - .72)
def n2(T_, u, d):                                                   # the bear is back
    sky('day'); F = P @ T(-1, -10.4, 0); q = ramp(u, 0, .3); z = 3.2 * (1 - q) ** 2; g = getup(clamp((u - .3) / .5)); DEX.pose(F, **{**g, 'yaw': .2, 'face': 'dizzy' if u < .32 else 'wow'}); return hill() + [('swall', SW)] + N(DEX) + (still('bear', bill(fr(F, .55, 1.6, z), fr(F, .4, -6, 1)), .8) if q < 1 else still('bear', gr(F, .5, 1.0), .9)) + dust(fr(F, .9, .6, .05), u, .3, 8, .08, 2.) + folk(P, [(CR[2], -3.4, -8.4, 0, 'cat', cheer(T_, 1, 1), 'grin'), (CR[0], 1.7, -7.8, 0, 'giraffe', cheer(T_, 1, 2), 'grin')], T_), mv(fr(F, 1.2 - .5 * u, -5.6, 1.5), fr(F, .3, 0, 1.2), 54, sk=shk(u, .3, .07))
@shot('n3', ate('spat out everybody') + .10)
def n3(T_, u, d):                                                   # Mia
    sky('day'); q = EZ['back'](ramp(u, .45, .75)); F = P @ T(0, -10.5, 0); J.pose(F, x=-.95 + .42 * q, **{**hug(), 'yaw': 1.15, 'face': 'sadsmile' if u < .5 else 'blink'}); MIA.pose(F, x=.95 - .42 * q, **{**hug(), 'yaw': -1.15, 'face': 'wow' if u < .5 else 'heart' if False else 'blink', 'ra': (1.5, -.3, .7, 0)}); return hill() + N(J, MIA) + still('wolf', gr(F, 1.0, .5), 1.0) + weather('confetti', fr(F, 0, 0, 1), T_, 50, 5, 6), orbit(fr(F, 0, 0, 1.45), 4.7, -.35, .25, .1, ease(u / d), 48)
# ================================================================= 10. the end
@shot('o1', at('Turns out my') - .04)
def o1(T_, u, d): sky('day', fn=300, ff=1600); k = ease(u / d); F = P @ T(0, -8, 0); J.pose(F, x=.5, y=-3.2, **{**wave(T_, 'l'), 'yaw': .1, 'face': 'grin'}); return hill() + N(J) + giant(P @ T(-9, 64, -4), T_, 66., 1., 1.), mv(fr(P, .3 - .3 * k, -15.4 - .6 * k, .5), fr(P, -2.6, 10, 11.5 + 1.5 * k), 74, sr=30)
@shot('o2', at('the biggest thing') + .18)
def o2(T_, u, d): sky('day', fn=300, ff=1800); k = ease(u / d); return hill() + giant(T(-6, 44, 44), T_, 122., 1., 1.) + [('gull', T(-34 + 9 * u + 3 * i, -262 - 3 * i, 24 + 2 * i) @ RZ(PI / 2 + .3) @ S(2.2)) for i in range(3)], mv((-54 + 8 * k, -308 + 4 * k, 12 + 6 * k), (-14, -100, 68), 64, sr=60)
@shot('o3', at("It's just really") - .30)
def o3(T_, u, d): sky('day', fn=300, ff=1800); q = EZ['back'](ramp(u, .55, .95)); return hill() + giant(T(-6 + 10 * q, 44, 44 - 74 * q), T_, 122., 1 - q, 1 - q, 1. if 1.2 < u < 1.28 else 0), mv((-30, -270, 30), (-10, -60, 66 - 4 * q), 58)
@shot('o4', at('really shy') + .55)
def o4(T_, u, d): sky('day'); F = P @ T(0, -9.5, 0); J.pose(F, x=-.55, **{**shrug(clamp(u * 1.4)), 'yaw': .1, 'face': 'shy'}); MIA.pose(F, x=.75, y=.2, **{**laugh(T_, .8), 'yaw': -.2, 'face': 'blink'}); return hill() + N(J, MIA) + still('wolf', gr(F, 1.2, .8), .9) + hand(gr(F, -.3, .8, .35), 0, .5 + .5 * math.sin(T_ * 12), 1.0, .5), mv(fr(F, .5 - .4 * u, -4.9, 1.5), fr(F, .05, 0, 1.42), 48)
@shot('p1', at('Now nobody laughs') - .04)
def p1(T_, u, d):                                                   # everybody bows
    sky('day'); F = street(70 + 1.9 * u); J.pose(F, **{**walk(T_ * 9), 'face': 'smirk'}); L = [(CR[i], sx * 2.1, -1.8 + 2.4 * j, -sx * 1.3, KD[i], {'ln': .75 + .1 * math.sin(T_ * 5 + i), 'hp': -.2, 'ra': (.5, .1, .3, 0), 'la': (.5, .1, .3, 0)}, 'soft') for i, (sx, j) in enumerate(((-1, 0), (1, 0), (-1, 1), (1, 1), (-1, 2), (1, 2)))]; return hill() + folk(street(71.5), L, T_) + N(J) + hand(F @ T(.55, .6, .035) @ RZ(-.3) @ RX(-PI / 2), 0, .5 + .5 * math.sin(T_ * 9), 1.3, .6), lead(F, .4 - .8 * u, 5.8, 2.2, (0, 0, 1.25), 56)
@shot('p2', at('laughs at my') + .32)
def p2(T_, u, d): sky('day'); F = street(82); DEX.pose(F, **{**idle(T_), 'ra': (2.35, -.35, 1.9, 0), 'face': 'grit' if u < .5 else 'smile', 'cr': 0, 'sq': 1.04, 'yaw': .1}); BAB.pose(F, x=1.05, y=-.1, **{**SIT, 'z': .42, 'yaw': -.1, 'face': 'grin', 'ra': (2.6, -.3, 1.4, 0)}); return hill() + N(DEX, BAB) + [('pram', F @ T(1.05, -.1, 0) @ RZ(-.1))], mv(fr(F, -.2 + .5 * u, -4.8, 1.1), fr(F, .38, 0, 1.38), 54, roll=.05)
@shot('p3', at('They bring it') - .04)
def p3(T_, u, d):                                                   # corn
    sky('day'); F = P @ T(0, -10, 0); J.pose(F, x=0, y=.35, **{**SIT, 'z': .55, 'face': 'blank' if u < .7 else 'grin', 'ra': (.9, .5, .9, 0), 'la': (.9, .5, .9, 0)}); return hill() + [('cpile', F)] + N(J) + debris('corn', fr(F, 0, .2, 5.0), u + .35, 0, 16, (0, 0, 0), 1.6, seed=3, floor=fr(F, 0, 0, .5)[2]) + hen(F @ T(-1.35, -.9, 0) @ RZ(-.6), T_, 0, 0, max(0, math.sin(T_ * 12))) + hen(F @ T(1.2, -1.2, 0) @ RZ(.5), T_, 0, 0, max(0, math.sin(T_ * 13 + 1))) + folk(F, [(CR[1], -1.9, 1.3, -.6, None, hold2(.2), 'smile'), (CR[7], 1.9, 1.4, .6, None, hold2(.2), 'smile')], T_) + [('corn', T(*CR[1].at('tor', 0, -.75, .5))), ('corn', T(*CR[7].at('tor', 0, -.75, .5)))], mv(fr(F, .6 - .8 * u, -5.6 + .4 * u, 1.6), fr(F, 0, 0, 1.25), 54)
Q1 = town.PIER @ T(0, -24, .08); HILL_ = (np.array((-74., 60., 80.)), np.array((14., 60., 84.)))
@shot('q1', at('But this morning') - .05)
def q1(T_, u, d): sky('dawn', fn=300, ff=1500); q = ease(ramp(u, .2, .8)); J.pose(Q1, **{'yaw': .1, 'ra': (2.8 * q, .5 * q + .1, .4, 0), 'la': (2.8 * q, .5 * q + .1, .4, 0), 'ln': -.15 * q, 'hp': .15 * q, 'sq': 1 + .05 * q, 'face': 'sleep' if u < .8 else 'smile'}); return hill() + N(J) + hen(Q1 @ T(.95, .1, 0) @ RZ(.3), T_, .4 * math.sin(T_ * 3)), mv(fr(Q1, 1.4 - .6 * ease(u / d), -5.2, .9), fr(Q1, .15, 0, 1.45), 50)
@shot('q2', at('there was a') - .02)
def q2(T_, u, d): sky('dawn', fn=300, ff=1500); q = EZ['back'](ramp(u, .15, .4)); J.pose(Q1, **{**idle(T_), 'yaw': .1 + .9 * q, 'hy': .6 * q, 'face': 'smile' if u < .15 else 'pop', 'sq': 1 + .07 * math.sin(PI * ramp(u, .2, .45))}); return hill() + N(J) + hen(Q1 @ T(.95, .1, 0) @ RZ(.3 + 2.0 * q), T_, .2), mv(fr(Q1, .5, -3.6 + .6 * ease(u / d), 1.55), fr(Q1, .1, 0, 1.62), 44, roll=.05)
@shot('q3', at('second shadow behind') + .1)
def q3(T_, u, d): sky('dawn', fn=300, ff=1500); q = EZ['io'](ramp(u, .1, .95)); J.pose(Q1, x=-.4, yaw=PI - .2, **{**idle(T_), 'hp': .15, 'face': 'pop'}); return hill() + draw(J) + hand(T(*HILL_[0]), 0, .3 + .3 * math.sin(T_ * 8 + 2), 34, arm=3.) + duck(T(*(HILL_[1] - (0, 0, 70 * (1 - q)))), .1, 34, 3.), mv(fr(Q1, .6, -5.6 + .4 * u, 1.3), (-28, -60, 48), 60, sr=30)
@shot('q4', at('It was making') - .12)
def q4(T_, u, d):
    sky('dawn', fn=300, ff=1500); t = ate('making a duck') - S0('q4') + .06; b = 1. if t < u < t + .16 or t + .24 < u < t + .42 else .12; word('quack.', HILL_[1] + (18, 0, 58), pop(u, t, .12), 11., '#FFE27A', rot=5); return hill() + duck(T(*HILL_[1]) @ RY(.05 * b), b, 36, 3.) + hand(T(*HILL_[0] ) @ T(10, 0, 0), 0, .15, 36, arm=3.), mv((-26 + 3 * u, -190, 62), (-16, 60, 92), 58 - 3 * ease(u / d))
@shot('q5', ate('making a duck') + .62)
def q5(T_, u, d): sky('dawn', fn=300, ff=1500); J.pose(Q1, **{**idle(T_), 'hy': .5 * (1 - EZ['back'](ramp(u, .2, .4))), 'face': 'pop' if u < .3 else 'blank'}); h = J.at('head', 0, 0, .5); return hill() + N(J) + hen(T(*h) @ RZ(.2), T_, .3 * math.sin(T_ * 6)), close(J, .15 - .15 * u, 3.0 - .3 * u, .30, 56)
def cover():
    sky('day', **WL); J.pose(W0, x=-.52, y=-4.3, yaw=.12, hy=.1, face='pop', ra=(1.75, -.35, 1.75, 0), la=(1.75, -.35, 1.75, 0)); return hill() + [('sun1', W0)] + N(J) + hand(W0 @ T(.25, -.06, 2.95), 0, .8, 2.3, 1.3), mv(fr(W0, .1, -8.4, 1.75), fr(W0, .1, 0, 2.55), 52)
if __name__ == '__main__': main()
