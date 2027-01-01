"""THINGS from MINE IS A CHICKEN, all in props.geos() already (use them by name):
sun1 sun2 sun3 sun4 = a sunny house wall 8.4 x 5.6 m, front at y 0 looking along -y, stand people at y -2 to -4 (good for big shadows; sky('day', L=(.42, -.78, .46)) puts the sun on it)
swall = a white stage wall with lights and flags; ltri + lhead = a big lamp on three legs (light leaves along -y; hold lhead in two hands with grab); lbeam, ldisc = its light in the air / on a wall (thing(..), glow); blast = a ball of light
hen(F, T_, look, laugh_, peck) = a real chicken; pram; truck = fire engine (front along -y); corn, cpile = a heap of corn; ctab = cafe table with soup; sunb = the sun as a ball
room: HEN = T(1000, 0, 0), draw ('henhouse', HEN, None, 0): straw floor, nests, door at x 1.9, window left"""
from geo import *; from places_shell import shell
G_ = {}
def B(n, *f):
    b = Buf(); [g(b) for g in f]; G_[n] = b
def sunwall(b, c, c2, w=8.4, h=5.6):
    b.box((w, .5, h), T(0, .25, h / 2), c); b.box((w + .1, .56, .7), T(0, .25, .35), c2, pt=(4, 1.2, 3., 0), c2='#8A7A6A'); b.box((w + .5, 1.0, .18), T(0, .15, h + .05), '#F6F1E4'); b.roof(1.6, w + .6, .9, T(0, .3, h + .12) @ RZ(PI / 2), '#B8452F', pt=(5, 2.2, 2.6, 0), c2='#7A2E22')
    for x in (-w / 2 + .35, w / 2 - .35): b.rev([(.01, 0), (.26, 0), (.36, .5), (.30, .5), (.01, .42)], T(x, -.45, 0), '#C2653E'); [b.sph(.24, T(x + .16 * math.cos(q), -.45 + .16 * math.sin(q), .75), ['#5FA83C', '#7CC24A', '#EE6F8E'][q % 3]) for q in range(5)]
B('sun1', lambda b: sunwall(b, '#FFF0CF', '#D9B98A')); B('sun2', lambda b: sunwall(b, '#BFE3EE', '#8FA8B4')); B('sun3', lambda b: sunwall(b, '#FBD3C4', '#C99A8A')); B('sun4', lambda b: sunwall(b, '#FBE08A', '#C9A25A'))
def stagewall(b):
    b.box((9.4, .3, 6.2), T(0, .15, 3.5), '#FFFDF4'); [b.box((.3, .5, 7.0), T(x, .15, 3.5), '#C8453A') for x in (-4.85, 4.85)]; b.box((10.2, .5, .35), T(0, .15, 6.8), '#C8453A'); b.box((10.2, 1.6, .4), T(0, -.2, .2), '#A8703E', pt=(3, 2.4, 0, 0), c2='#7A4E2E'); [b.sph(.16, T(-4.4 + .8 * i, -.12, 6.8), '#FFE9B0', em=.9) for i in range(12)]
    [b.raw([(x - .3, -.13, 6.62), (x + .3, -.13, 6.62), (x, -.13, 6.05)], [(0, -1, 0)] * 3, np.zeros((3, 2)), [(0, 2, 1)], np.eye(4), ['#E84A3E', '#F6C23E', '#3E8AC8', '#6FBF4A'][i % 4]) for i, x in enumerate(np.linspace(-4.3, 4.3, 13))]
B('swall', stagewall); B('ldisc', lambda b: b.rev([(.001, 0), (1., 0)], RX(PI / 2), '#FFE9B8', n=72)); B('blast', lambda b: b.sph(1., np.eye(4), '#FFF6D0'))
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
def geos(): return G_
