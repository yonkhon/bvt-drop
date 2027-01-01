"""PROPS: ready geometry by name (see geos() at the end).  Put one in a shot with ('loaf', T(x, y, z) @ RZ(a) @ S(size)); in a hand with ('cup', in_hand(J, 'r')).  A new one: b = Buf(); b.rbox(..); NAME = geometry('name', b) at the top of film.py"""
from geo import *; from town import fishm, cloud, stall, boat, tree
def bed():
    b = Buf(); IR = '#F2C24E'; W = '#F6F1E6'; b.rbox((1.9, 3.0, .22), T(0, 0, .74), '#B8703E', .05); b.rbox((1.84, 2.94, .34), T(0, 0, 1.0), W, .14); b.rbox((1.5, .62, .24), T(0, 1.12, 1.26), '#FFFFFF', .11)
    for y, h in ((1.52, 1.35), (-1.52, .62)):                                                     # brass ends
        for x in (-.93, .93): b.cyl(.055, h, T(x, y, .74 + h / 2), IR); b.sph(.10, T(x, y, .78 + h), IR)
        b.tube([(-.93, y, .60 + h), (-.5, y, .74 + h), (0, y, .80 + h), (.5, y, .74 + h), (.93, y, .60 + h)], .045, IR); [b.cyl(.028, h - .12, T(x, y, .72 + h / 2), IR) for x in (-.6, -.3, 0, .3, .6)]
    for x in (-.86, .86):
        for y in (-1.22, 1.22): b.box((.10, .14, .42), T(x, y, .50), '#7A4A2E')
    b.cyl(.04, 2.1, T(0, 1.22, .36) @ RY(PI / 2), '#3A4254'); b.cyl(.04, 2.1, T(0, -1.22, .36) @ RY(PI / 2), '#3A4254'); return b
def wheel():
    b = Buf(); M = RY(PI / 2); b.rev([(.36, -.07), (.40, -.05), (.40, .05), (.36, .07), (.30, .06), (.30, -.06), (.36, -.07)], M, '#2C3444', n=24); b.cyl(.09, .20, M, '#F2C24E'); [b.box((.05, .05, .62), RX(i * PI / 4), '#E8694A') for i in range(4)]; return b
def blanket(T_, amp=1., y0=-1.35, pull=0.):
    b = Buf(); n, m = 15, 17; G = np.zeros((n, m, 3))
    for i in range(n):
        for j in range(m):
            u, v = i / (n - 1), j / (m - 1); y = y0 + 1.95 * u; x = (v - .5) * 2.5; over = max(0, abs(x) - .93); w = amp * (.05 + .16 * u) * math.sin(T_ * 26 - u * 5 + v * 4) + amp * .07 * math.sin(T_ * 41 + v * 9)
            G[i, j] = (math.copysign(min(abs(x), .96), x) * (1 + .02 * over), y + pull * u, 1.22 - over * 1.5 + (abs(w) if over == 0 else .3 * w) + .12 * math.exp(-((u - .75) / .3) ** 2))
    b.cloth(G[::-1], '#3E8AC8', pt=(8, 2.2, 0, 0), c2='#F6F1E6'); return b
def clock():
    b = Buf(); b.cyl(.20, .16, RX(PI / 2), '#E84A3E'); b.cyl(.165, .175, RX(PI / 2), '#FFFFFF'); b.box((.02, .01, .12), T(0, -.092, .05), '#14161C'); b.box((.09, .01, .02), T(.04, -.092, 0), '#14161C'); [b.sph(.075, T(x, 0, .20), '#F2C24E') for x in (-.10, .10)]; [b.cyl(.022, .10, T(x, 0, -.20), '#F2C24E') for x in (-.10, .10)]; return b
def lever(): b = Buf(); b.cyl(.035, .62, T(0, 0, .0), '#C9D4DE'); b.sph(.085, T(0, 0, .34), '#E84A3E'); b.box((.09, .05, .10), T(0, 0, -.32) @ RY(.5), '#8A94A4'); return b
def loaf(): b = Buf(); b.sph((.30, .15, .13), np.eye(4), '#D9923E', low=.35); [b.box((.03, .20, .02), T(x, 0, .125) @ RZ(.5), '#F6E0B0') for x in (-.14, 0, .14)]; return b
def fish(c='#7FB2CC'): b = Buf(); fishm(b, np.eye(4), c, 1.15); return b
def plank(c='#A8703E'): b = Buf(); b.box((.9, .16, .05), np.eye(4), c); return b
def tray():
    b = Buf(); b.box((1.0, .7, .05), np.eye(4), '#A8703E'); return b
def puff(c='#EDE4D4'): b = Buf(); b.sph(1., np.eye(4), c, em=.12); return b
def streak(): b = Buf(); b.box((.022, 1., .022), np.eye(4), '#FFFFFF', em=.7); return b
def spark(c='#FFD24A'): b = Buf(); b.box((.05, .22, .05), np.eye(4), c, em=1.2); return b
def bloomers():
    b = Buf(); pt = (9, 5.5, 0, 0); b.rbox((.70, .62, .44), T(0, 0, .20), '#FFFFFF', .16, pt=pt, c2='#E84A3E'); [b.rbox((.34, .56, .40), T(x, 0, .52) @ RY(x * .9), '#FFFFFF', .13, pt=pt, c2='#E84A3E') for x in (-.24, .24)]; b.box((.72, .64, .05), T(0, 0, .0), '#F2B2C4'); return b
def sheet(T_, w, h, c, wind=.12, lift=0., c2=None):
    n, m = 9, 11; G = np.array([[((j / (m - 1) - .5) * w, wind * (i / (n - 1)) * math.sin(T_ * 5 + j * .7 + i * .4) - lift * (i / (n - 1)) ** 1.3 * h, -h * (i / (n - 1)) * math.sqrt(max(.02, 1 - .92 * lift ** 2))) for j in range(m)] for i in range(n)]); b = Buf(); b.cloth(G, c, pt=(9, 2.2, 0, 0) if c2 else None, c2=c2); return b
def gull():
    b = Buf(); b.sph((.16, .42, .15), np.eye(4), '#FFFFFF'); b.cone(.05, .2, T(0, -.42, 0) @ RX(PI / 2), '#F2B23E'); return b
def desk():
    b = Buf(); b.rbox((1.25, .75, .08), T(0, 0, .84), '#D9A05E', .03); [b.box((.07, .07, .82), T(x, y, .42), '#3E6E8C') for x in (-.54, .54) for y in (-.3, .3)]; b.box((1.1, .55, .16), T(0, 0, .70), '#C48A4A'); return b
def chair(): b = Buf(); b.rbox((.5, .5, .07), T(0, 0, .48), '#D9A05E', .02); b.rbox((.5, .07, .42), T(0, .24, .84), '#D9A05E', .02); [b.box((.05, .05, .48), T(x, y, .24), '#3E6E8C') for x in (-.2, .2) for y in (-.2, .2)]; return b
def mop(): b = Buf(); b.cyl(.03, 1.6, T(0, 0, .8), '#D9A05E'); [b.sph((.05, .05, .16), T(.13 * math.cos(i * .8), .13 * math.sin(i * .8), .10), '#F6F1E6') for i in range(8)]; b.cyl(.12, .1, T(0, 0, .22), '#3E8AC8'); return b
def bucket(): b = Buf(); b.rev([(.01, 0), (.22, 0), (.30, .42), (.27, .42), (.2, .05)], np.eye(4), '#3E8AC8'); return b
def door(): b = Buf(); b.box((1.8, .12, 3.4), T(.9, 0, 1.7), '#2F6B66', pt=(3, 3., 0, 0), c2='#17302E'); b.sph(.08, T(1.65, -.12, 1.6), '#F2C24E'); b.box((.7, .14, .9), T(.9, 0, 2.55), '#BFE6F2', em=.4); return b
def classroom():
    """origin = middle of the floor; the double door is in the +y wall, the blackboard on the -y side"""
    b = Buf(); W, D, H = 11., 12., 4.6; b.box((W, D, .2), T(0, 0, -.1), '#C98E56', pt=(3, 2.4, 0, 0), c2='#7A4E2E'); wl = '#F4DFAE'; gr = '#6FAE9E'
    for x in (-W / 2, W / 2):
        b.box((.2, D, 1.3), T(x, 0, .65), gr); b.box((.24, D, .1), T(x, 0, 1.33), '#FFF7E8')
        if x < 0:
            b.box((.2, D, 1.0), T(x, 0, H - .5), wl); [b.box((.2, 1.0, 2.4), T(x, y, 2.4), wl) for y in (-5.5, -2.0, 1.5, 5.2)]; [b.box((.05, 2.7, 2.3), T(x - .05, y, 2.45), '#BFE9FA', pt=(13, 0, 0, 0), c2='#25306A') for y in (-3.75, -.25, 3.3)]; [(b.box((.12, .08, 2.3), T(x + .05, y, 2.45), '#FFF7E8'), b.box((.12, 2.7, .08), T(x + .05, y, 2.45), '#FFF7E8')) for y in (-3.75, -.25, 3.3)]
        else: b.box((.2, D, H - 1.3), T(x, 0, 1.3 + (H - 1.3) / 2), wl); [b.box((.06, 1.0, .72), T(x - .12, y, 2.5 + .25 * (i % 2)) @ RX(.06 * (i - 2)), c) for i, (y, c) in enumerate(((-4, '#E8694A'), (-2.6, '#5DB6C9'), (-1.2, '#F2C24E'), (.4, '#8CC56A'), (1.8, '#EE8FA4')))]; [b.sph((.02, .22, .22), T(x - .17, y, 2.5 + .25 * (i % 2)), '#FFFFFF') for i, y in enumerate((-4, -2.6, -1.2, .4, 1.8))]
    for x in (-3.65, 3.65): b.box((3.7, .2, 1.3), T(x, D / 2, .65), gr); b.box((3.7, .2, H - 1.3), T(x, D / 2, 1.3 + (H - 1.3) / 2), wl)
    b.box((3.6, .2, H - 3.5), T(0, D / 2, 3.5 + (H - 3.5) / 2), wl); [b.box((.18, .3, 3.5), T(x, D / 2, 1.75), '#FFF7E8') for x in (-1.88, 1.88)]; b.box((3.9, .3, .18), T(0, D / 2, 3.56), '#FFF7E8'); b.box((W, D, .2), T(0, 0, H + .1), '#FFF7E8')
    b.box((W, .2, H), T(0, -D / 2, H / 2), wl); b.box((5.4, .12, 1.9), T(0, -D / 2 + .16, 2.2), '#2F5A4A'); b.box((5.7, .10, 2.2), T(0, -D / 2 + .13, 2.2), '#A8703E'); b.box((5.4, .3, .08), T(0, -D / 2 + .26, 1.2), '#A8703E'); b.cyl(.42, .10, T(3.9, D / 2 - .16, 3.7) @ RX(PI / 2), '#FFFFFF'); b.box((.04, .02, .28), T(3.9, D / 2 - .23, 3.82), '#22262E'); b.box((.22, .02, .04), T(4.0, D / 2 - .23, 3.7), '#22262E')
    b.box((9, 9, .1), T(0, D / 2 + 4.6, -.1), '#D3C6B2', pt=(2, 1.2, 1.8, 0), c2='#A2947F'); b.box((90, .1, 40), T(0, 60, 14), '#8ED2FA', em=.6); b.box((90, 40, .1), T(0, 32, -1.0), '#2AA3CF', em=.2); return b

from extra1 import hen, HEN
def in_hand(av, k='r', *R): """the frame of a hand (z = away from the fingers); add a turn to taste"""; return av.M['ha_' + k] @ T(0, 0, -.12)
def B_(*f):
    b = Buf(); [g(b) for g in f]; return b
def pet(kind, F, T_, run=0., wag=1.):
    """a dog or a cat of our own at the frame F (looks along -y); run = 0 stands .. 1 runs"""
    w = T_ * 16; h = .05 * run * abs(math.sin(w)); M = F @ T(0, 0, h); o = [(kind + '_body', M @ RX(.10 * run * math.sin(w))), (kind + '_head', M @ T(0, -.34, .50) @ RX(-.10 + .10 * math.sin(T_ * 3)) @ RZ(.12 * math.sin(T_ * 1.7))), (kind + '_tail', M @ T(0, .32, .46) @ RY(.6 * wag * math.sin(T_ * (18 if kind == 'dog' else 3))))]
    return o + [(kind + '_leg', M @ T(x, y, .30) @ RX(.9 * run * math.sin(w + p))) for x, y, p in ((-.13, -.22, 0), (.13, -.22, .5), (-.13, .22, PI), (.13, .22, PI + .5))]
def _pet(c, c2, cat):
    I = np.eye(4); body = B_(lambda b: b.rbox((.40, .74, .36), T(0, 0, .42), c, .14, low=.2), lambda b: b.rbox((.42, .10, .38), T(0, -.27, .43), '#D8483E' if not cat else '#3E8AC8', .05))
    head = B_(lambda b: b.rbox((.40, .36, .36), T(0, -.10, .14), c, .13), lambda b: b.rbox((.22 if not cat else .16, .16, .15), T(0, -.31, .06), c2, .06), lambda b: b.sph((.045, .03, .035), T(0, -.40, .11), '#1D1A22'), *[lambda b, x=x: b.sph((.035, .02, .05), T(x * .10, -.275, .20), '#1D1A22') for x in (-1, 1)], *[lambda b, x=x: b.cone(.10, .20, T(x * .13, -.06, .28), c2) if cat else b.rbox((.10, .07, .24), T(x * .22, -.08, .14) @ RY(x * .25), c2, .03) for x in (-1, 1)])
    return dict(body=body, head=head, tail=B_(lambda b: b.rbox((.08, .08, .40 if cat else .30), T(0, .06, .16) @ RX(-.5), c, .035)), leg=B_(lambda b: b.rbox((.13, .14, .32), T(0, 0, -.15), c, .05)))
def geos():
    I = np.eye(4); q = dict(bed=bed(), wheel=wheel(), clock=clock(), lever=lever(), loaf=loaf(), fish0=fish(), fish1=fish('#E88A6A'), fish2=fish('#F2C24E'), tray=tray(), bloom=bloomers(), gull=gull(), desk=desk(), chair=chair(), mop=mop(), bucket=bucket(), door=door())
    q['cup'] = B_(lambda b: b.rev([(.01, -.12), (.075, -.12), (.10, .10), (.085, .10), (.06, -.08), (.01, -.08)], I, '#FFFDF4'), lambda b: b.cyl(.083, .02, T(0, 0, .07), '#6B4426')); q['book'] = B_(lambda b: b.box((.30, .40, .07), I, '#C8453A'), lambda b: b.box((.27, .41, .05), T(.015, 0, 0), '#FFFDF4')); q['phone'] = B_(lambda b: b.rbox((.16, .03, .30), I, '#22262E', .015), lambda b: b.box((.14, .034, .26), I, '#BFE9FA', em=.6)); q['letter'] = B_(lambda b: b.box((.36, .015, .24), I, '#FFFDF4'), lambda b: b.sph((.04, .02, .04), T(0, -.01, .0), '#D8483E')); q['key'] = B_(lambda b: b.rev([(.06, -.015), (.09, -.015), (.09, .015), (.06, .015)], T(0, 0, .14) @ RX(PI / 2), '#F2C24E'), lambda b: b.box((.03, .03, .26), T(0, 0, -.05), '#F2C24E'), lambda b: b.box((.08, .03, .03), T(.04, 0, -.16), '#F2C24E'))
    q['gift'] = B_(lambda b: b.rbox((.5, .5, .42), T(0, 0, .21), '#E84A3E', .03), lambda b: b.box((.52, .10, .44), T(0, 0, .215), '#FFF1C4'), lambda b: b.box((.10, .52, .44), T(0, 0, .215), '#FFF1C4'), *[lambda b, x=x: b.sph((.12, .05, .07), T(x * .11, 0, .48) @ RY(-x * .4), '#FFF1C4') for x in (-1, 1)]); q['crate'] = B_(lambda b: b.box((.8, .7, .6), T(0, 0, .3), '#C69A62', pt=(3, 6., 0, 0), c2='#7A5236')); q['lantern'] = B_(lambda b: b.cyl(.12, .26, T(0, 0, -.02), '#FFE9B0', em=.9), *[lambda b, z=z: b.cyl(.15, .04, T(0, 0, z), '#2C3444') for z in (-.16, .12)], lambda b: b.tube([(-.10, 0, .14), (0, 0, .28), (.10, 0, .14)], .012, '#2C3444')); q['candle'] = B_(lambda b: b.cyl(.06, .26, T(0, 0, .13), '#FFF7E8'), lambda b: b.cyl(.13, .03, T(0, 0, .015), '#F2C24E')); q['balloon'] = B_(lambda b: b.sph((.26, .26, .32), T(0, 0, 1.3), '#E84A3E'), lambda b: b.cyl(.006, 1.0, T(0, 0, .5), '#FFFFFF'))
    q['umbrella'] = B_(lambda b: b.rev([(1.05, .95), (.95, 1.12), (.65, 1.30), (.05, 1.40)], I, '#F2BE14', n=8), lambda b: b.cyl(.022, 1.5, T(0, 0, .65), '#5A3822')); q['backpack'] = B_(lambda b: b.rbox((.52, .26, .62), T(0, .33, .34), '#D9743C', .09), lambda b: b.rbox((.40, .10, .28), T(0, .48, .22), '#B8562A', .05), *[lambda b, x=x: b.box((.09, .42, .05), T(x * .22, .02, .73), '#B8562A') for x in (-1, 1)], *[lambda b, x=x: b.box((.09, .04, .52), T(x * .22, -.205, .46), '#B8562A') for x in (-1, 1)]); q['ball'] = B_(lambda b: b.sph(.18, I, '#E84A3E', pt=(9, 3., 0, 0), c2='#FFFFFF')); q['crown'] = B_(lambda b: b.rev([(.235, .46), (.25, .46), (.25, .58), (.235, .58)], I, '#F2C24E', em=.15), *[lambda b, a=a: b.cone(.06, .16, T(.243 * math.cos(a), .243 * math.sin(a), .56), '#F2C24E', em=.15) for a in np.linspace(0, 2 * PI, 7)[:-1]]); q['trophy'] = B_(lambda b: b.rev([(.01, 0), (.16, 0), (.16, .08), (.04, .12), (.04, .26), (.20, .46), (.22, .62), (.18, .62), (.01, .40)], I, '#F2C24E', em=.1))
    q['sword'] = B_(lambda b: b.rbox((.09, .03, 1.05), T(0, 0, .72), '#D6E2EE', .012, em=.12), lambda b: b.rbox((.34, .07, .07), T(0, 0, .17), '#F2C24E', .02), lambda b: b.cyl(.035, .26, T(0, 0, .02), '#5A3822')); q['shield'] = B_(lambda b: b.rev([(.01, -.10), (.25, -.08), (.42, 0), (.40, .03), (.01, .0)], RX(-PI / 2), '#3E8AC8', n=28), lambda b: b.sph((.10, .06, .10), T(0, -.09, 0), '#F2C24E')); q['hammer'] = B_(lambda b: b.rbox((.44, .26, .26), T(0, 0, .72), '#8A94A4', .05), lambda b: b.cyl(.035, .80, T(0, 0, .30), '#8A5A34')); q['spoon'] = B_(lambda b: b.sph((.09, .03, .13), T(0, 0, .36), '#C9D4DE'), lambda b: b.box((.035, .02, .34), T(0, 0, .10), '#C9D4DE')); q['sign'] = B_(lambda b: b.box((.10, .10, 1.7), T(0, 0, .85), '#8A5E3C'), lambda b: b.rbox((1.5, .09, .72), T(0, -.06, 1.55), '#C69A62', .03)); q['ladder'] = B_(*[lambda b, x=x: b.box((.07, .09, 3.2), T(x, 0, 1.6), '#B07A48') for x in (-.28, .28)], *[lambda b, i=i: b.box((.56, .06, .05), T(0, 0, .3 + .36 * i), '#B07A48') for i in range(8)]); q['table'] = B_(lambda b: b.rbox((1.8, 1.0, .09), T(0, 0, .86), '#B07A48', .03), *[lambda b, x=x, y=y: b.box((.10, .10, .84), T(x, y, .42), '#8A5A34') for x in (-.8, .8) for y in (-.4, .4)]); q['stool'] = B_(lambda b: b.cyl(.24, .07, T(0, 0, .52), '#D9A05E'), *[lambda b, a=a: b.cyl(.03, .5, T(.15 * math.cos(a), .15 * math.sin(a), .25), '#8A5A34') for a in (0., 2.1, 4.2)])
    q['bench'] = B_(lambda b: b.box((2.0, .55, .10), T(0, 0, .50), '#A8703E'), lambda b: b.box((2.0, .08, .50), T(0, .28, .85), '#A8703E'), *[lambda b, x=x: b.box((.10, .5, .5), T(x, 0, .25), '#2C3444') for x in (-.8, .8)]); q['cart'] = B_(lambda b: b.box((1.5, 2.3, .12), T(0, 0, .70), '#A8703E', pt=(3, 5., 0, 0), c2='#5E3A22'), *[lambda b, x=x: b.box((.08, 2.3, .40), T(x * .74, 0, .92), '#C69A62') for x in (-1, 1)], lambda b: b.box((1.5, .08, .40), T(0, 1.1, .92), '#C69A62'), *[lambda b, x=x: b.box((.07, 1.5, .07), T(x * .55, -1.8, .70), '#8A5A34') for x in (-1, 1)]); q['boatb'] = B_(lambda b: boat(b, I, '#F2B23E', sail=None)); q['boatr'] = B_(lambda b: boat(b, I, '#C8453A')); q['stall'] = B_(lambda b: stall(b, I, '#8A5AB0')); q['stall2'] = B_(lambda b: stall(b, I, '#E84A3E', fish=False)); q['tree'] = B_(lambda b: tree(b, np.random.default_rng(3), 0, 0, 0, 1.4)); q['apple'] = B_(lambda b: b.sph((.11, .11, .10), I, '#E03A34'), lambda b: b.cyl(.012, .08, T(0, 0, .12), '#5A3822')); q['flower'] = B_(lambda b: b.cyl(.015, .34, T(0, 0, -.05), '#4F8A38'), *[lambda b, a=a: b.sph((.06, .03, .06), T(.075 * math.cos(a), 0, .15 + .075 * math.sin(a)), '#FFFFFF') for a in np.linspace(0, 2 * PI, 7)[:-1]], lambda b: b.sph((.05, .035, .05), T(0, -.01, .15), '#F6C23E'))
    for k, c, c2, cat in (('dog', '#D9A05E', '#8A5A34', False), ('cat', '#8A94A4', '#F6F1E4', True)): q.update({f'{k}_{n}': b for n, b in _pet(c, c2, cat).items()})
    import extra1, balloons; q.update(extra1.geos()); q.update(balloons.geos()); return q
