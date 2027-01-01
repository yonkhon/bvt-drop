"""RUNAWAY BED (23 s, our own story): the finished example of the fast style.  Every trick is in here: a moving thing with a rider (bedset), fast camera, collisions with flying things, slow motion, a crash, a comic end.
Read it for HOW shots are built; do not reuse its story.  Try it: cp example_film.py film.py, cp example_cfg.py cfg.py .. (see GUIDE)"""
from kit import *
import props, town
from town import LEN
from props import blanket, sheet
FIN = person('finch', '#9A6BB0', hair='bun', hcol='#B8B8C4', dress=('#9A6BB0', .52, .56), shoe='#5A3A6A'); BAK = person('baker', '#F6F1E6', '#4A6A8A', hair='short', hcol='#C9BEAE', skin='#E8B08A', shoe='#7A5236'); FIS = person('fishy', ('#3E8AC8', '#F6F1E6', 1.25), '#F2B23E', hair='beanie', hcol='#D8483E', skin='#8A5A3E', shoe='#F2B23E')
CLE = person('clean', '#5DB6A0', '#3A4A66', hair='bob', hcol='#7A3E2A', skin='#EFC09A'); P1, P2, P3 = crowd(3, 4)
def st(s, x=0., flat=False): return street(s, x, flat)
def hit(u, u0, a=.3, d=7.): v = u - u0; return 0. if v < 0 else a * math.exp(-v * d)
def bump(u, u0, d=.16): return pop(u, u0, d)
b_ = Buf(); b_.box((3.0, 1.0, .07), T(0, -.44, 0) @ RX(.4), '#8A5AB0', pt=(3, 2.6, 0, 0), c2='#F6F1E4'); b_.box((3.0, 1.0, .07), T(0, .44, 0) @ RX(-.4), '#8A5AB0', pt=(3, 2.6, 0, 0), c2='#F6F1E4'); geometry('awn', b_); b_ = Buf(); b_.tube([(x, 0, 0) for x in np.linspace(-6, 6, 9)], .016, '#F6F1E4', 5); geometry('line', b_)
# ---- the bed with everything on it: B = its frame (local -y = forward)
def bedset(B, T_, spin=24., amp=1., clock=True, blanket=True, pull=0., bounce=1., wob=1.):
    j = .05 * bounce * abs(math.sin(T_ * 19)) + .03 * bounce * abs(math.sin(T_ * 31 + 1)); M = B @ T(0, 0, j) @ RY(.025 * bounce * math.sin(T_ * 23)) @ RX(.02 * bounce * math.sin(T_ * 17 + 1)); o = [('bed', M)]
    for i, (x, y) in enumerate(((-1.04, -1.22), (1.04, -1.22), (-1.04, 1.22), (1.04, 1.22))): o.append(('wheel', B @ T(x, y, .40 + j * .3) @ RZ(.10 * wob * math.sin(T_ * 29 + i * 2)) @ RX(-T_ * spin)))
    if blanket: dyn('blanket', props.blanket(T_, amp, pull=pull)); o.append(('blanket', M))
    if clock: o.append(('clock', M @ T(.93, 1.62, 1.72) @ RY(.5 * math.sin(T_ * 14)) @ T(0, 0, -.32)))
    return o, M
SITB = dict(z=.60, y=.55, rl=(1.45, .10, .20), ll=(1.45, .10, .20))
def flail(T_, a=1.): return dict(ra=(2.2 + .5 * a * math.sin(T_ * 21), .55 + .25 * math.sin(T_ * 17), .5 + .4 * math.sin(T_ * 25), 0), la=(2.2 + .5 * a * math.sin(T_ * 23 + 2), .55 + .25 * math.sin(T_ * 19 + 1), .5 + .4 * math.sin(T_ * 27 + 1), 0))
def grip(T_): return dict(ra=(.95 + .06 * math.sin(T_ * 22), .10, .25, 0), la=(.95 + .06 * math.sin(T_ * 20 + 1), .10, .25, 0))
def jake(M, T_, face='yell', hair=.22, sq=1., **k): d = dict(SITB, ln=.18 + .05 * math.sin(T_ * 18), hy=.10 * math.sin(T_ * 13), hr=.06 * math.sin(T_ * 17), face=face); d.update(k); J.pose(M, sq=sq, hair=hair + .06 * math.sin(T_ * 27), **d)
def stand(av, s, x, yaw, T_=0., flat=True, dz=.0, **k): av.pose(street(s, x, flat) @ T(0, 0, dz), yaw=yaw, **k)
TOWN = [('town', I4)]
def crowd_run(T_, s0, seeds, phase=0.):
    """townspeople jumping out of the way at the sides of the street"""
    A = []
    for i, (av, ds, sx) in enumerate(seeds): w = T_ * 15 + i * 2; h = abs(math.sin(T_ * 6 + i)) * .45; stand(av, s0 + ds, sx * (3.55 + .25 * math.sin(T_ * 5 + i)), -sx * .9, dz=h, face='yell', ra=(2.6, .5, .2, 0), la=(2.6, .5, .2, 0), rl=(.5 * math.sin(w), .2, .5), ll=(-.5 * math.sin(w), .2, .5), ln=-.1); A.append(av)
    return A
# ---- 24 shots
@shot('a', 0.)
def a(T_, u, d):                                                  # the camera flees downhill in front of the bed
    s = 26 + 21 * u; B = street(s); o, M = bedset(B, T_); jake(M, T_, 'yell', **flail(T_)); A = crowd_run(T_, s, [(P1, 5.5 - 21 * u * .92, 1), (P2, 9 - 21 * u * .92 + 6, -1), (P3, 17 - 21 * u * .9 + 6, 1)]); k = ease(u / d); F = street(s + 2.95 + 1.7 * k); e = fr(F, -.8 + 1.7 * k, 0, 1.25 + .5 * k)
    return TOWN + o + draw(J, *A) + streaks(B, T_), mv(e, fr(B, 0, .1, 1.95), 60 - 4 * k, roll=.10 * math.sin(u * 4), hand=.05, t=T_ * 2)
@shot('b', 1.55)
def b(T_, u, d):                                                  # up over the roofs: the whole town, the sea, the school
    s = 55 + 22 * u; B = street(s); o, M = bedset(B, T_); jake(M, T_, 'yell', **flail(T_)); k = ease(u / d); F = street(s - 9 - 10 * k, flat=True); e = fr(F, -1.5 + 5 * k, 0, 4.5 + 17 * k ** 1.3); g = lerp(fr(B, 0, 0, 1), (0, -262, 6), .10 + .50 * k)
    return TOWN + o + draw(J), mv(e, g, 58, roll=-.10 + .12 * k, sr=46, sh=fr(B, 0, 0, 0), t=T_)
@shot('c', 3.10)
def c(T_, u, d):                                                  # over the lens, whip pan
    s = 76 + 34 * u; B = street(s); o, M = bedset(B, T_); jake(M, T_, 'yell', **flail(T_)); C = street(84.5); e = fr(C, 1.75, 0, .30); return TOWN + o + draw(J) + dust(fr(street(s - 1.5), 0, 0, .2), u, .0, 8, .35, seed=3), mv(e, fr(street(s), .4, 0, 1.2), 74, sk=shk(u, .22, .12, 9), roll=.25 * (u / d - .5))
@shot('d', 3.55)
def d_(T_, u, d):                                                 # he pulls the brake
    s = 86 + 17 * u; B = street(s); o, M = bedset(B, T_, amp=.8); p = ease(ramp(u, .12, .38)); q = ease(ramp(u, .42, .66)); jake(M, T_, 'grit' if u > .1 else 'pop', hair=.18, hy=.45, hp=-.12, ln=.30 - .50 * q, tw=.25, ra=(.9, .1, .3, 0), la=(.85 - .1 * q, .62, .3 + .9 * q, 0), sq=1 + .05 * q); h = J.hand('l'); o.append(('lever', T(*h) @ RX(.5 - .9 * q) @ T(0, 0, -.15)))
    F = street(s + 2.6); return TOWN + o + draw(J) + sparks(fr(B, 1.05, 1.0, .1), T_, 10, street(s)[:3, 1]), mv(fr(F, 2.5, 0, 1.75), fr(B, .25, .2, 1.85), 50, roll=-.08, hand=.05, t=T_ * 2)
@shot('e', 4.40)
def e_(T_, u, d):                                                 # it comes off in his hand
    s = 101 + 15 * u; B = street(s); o, M = bedset(B, T_, amp=.8); look = u > .34; jake(M, T_, 'pop' if look else 'blank', hair=.18, hy=0 if look else -.35, hp=.0 if look else -.2, ra=(1.75, .12, 1.15, 0), la=(.8, .1, .3, 0), ln=.05, sq=1 + .10 * pop(u, .34, .16) * math.exp(-max(0, u - .34) * 8)); h = J.hand('r'); o.append(('lever', T(*h) @ RY(.25 * math.sin(T_ * 9)) @ T(0, 0, .12)))
    F = street(s + 2.35); k = ease(ramp(u, .30, .42)); return TOWN + o + draw(J), mv(fr(F, -.25, 0, 2.0), fr(B, -.05, .4, 2.05), 52 - 12 * k, hand=.04, t=T_ * 2)
BS = 124.
def tower(M, u, w=1.):                                               # ten loaves on a tray
    o = [('tray', M @ T(0, 0, 0))]; [o.append(('loaf', M @ T(.20 * ((i % 2) * 2 - 1) + .05 * i * w * math.sin(u * 7), .05 * w * math.sin(u * 9 + i), .16 + .235 * (i // 2)) @ RZ(.4 * (i % 3 - 1)))) for i in range(12)]; return o
@shot('f', 5.05)
def f_(T_, u, d):                                                 # over Jake's shoulder: the baker steps out
    s = BS - 27 + 23 * u; B = street(s); o, M = bedset(B, T_); jake(M, T_, 'yell', ra=(2.7, .4, .2 + .3 * math.sin(T_ * 30), 0), la=(2.7, .4, .2 + .3 * math.sin(T_ * 33), 0), hair=.25, hy=0); w = u * 11; x = -2.6 + 2.5 * min(1, u / .55); see = u > .55
    stand(BAK, BS, x, 1.35 if not see else PI - .15, face='soft' if not see else 'yell', **({k: v for k, v in walk(w, .5).items() if k not in ('ra', 'la')} if not see else dict(cr=.06, ln=-.12)), ra=(1.45, .05, .35, 0), la=(1.45, .05, .35, 0)); BM = street(BS, x, True) @ RZ(1.35 if not see else PI - .15) @ T(0, -.62, 1.22); k = ease(ramp(u, .58, .80))
    F = street(s - 3.6 + 2.8 * k); return TOWN + o + tower(BM, T_, 1 + 2 * see) + draw(J, BAK) + streaks(B, T_, 10), mv(fr(F, 1.15 - .6 * k, 0, 3.1), lerp(fr(street(BS), .0, 0, 1.3), fr(street(BS), x, 0, 1.7), k), 58 - 32 * k, roll=.06, hand=.06, t=T_ * 2)
@shot('g', 6.00)
def g_(T_, u, d):                                                 # bread everywhere
    v = .10 + u * .62; s = BS - 2.6 + 15 * v; B = street(s); o, M = bedset(B, T_); jake(M, T_, 'pop', **flail(T_)); P0 = fr(street(BS), .1, 0, 1.9); f = -street(BS)[:3, 1]; h = .05; stand(BAK, BS, -2.1 - 1.4 * min(1, v * 3), 1.2 + 14 * v, dz=1.2 * math.sin(min(1, v * 2.2) * PI), face='yell', ra=(2.4, .8, .3, 0), la=(2.4, .8, .3, 0), rl=(.8, .3, .6), ll=(-.6, .3, .6), roll=.3 * math.sin(v * 9)); k = u / d; an = -1.05 + .85 * k
    C = street(BS + 2.0, flat=True); return TOWN + o + draw(J, BAK) + debris('loaf', P0, v, h, 26, f * 6 + (0, 0, 3.2), 3.4, seed=2, k=1.15) + debris('tray', P0, v, h, 1, f * 4 + (0, 0, 4), .5) + dust(P0, v, h, 12, .30, 5, 1.2, .5, 5), mv(fr(C, 1.75 + .25 * k, -2.6 - 3.2 * k, .8 + .9 * k), fr(street(BS + 1.5 + 4 * v), 0, 0, 1.7), 66, roll=-.14 + .2 * k, sk=shk(u, .0, .22, 6), t=T_)
@shot('h', 6.75)
def h_(T_, u, d):                                                 # the baker, still spinning
    stand(BAK, BS + 1, -.4, .12 + 9 * math.exp(-u * 9), face='dizzy', ra=(1.45, .05, .35, 0), la=(1.45, .05, .35, 0), hr=.22 * math.sin(T_ * 13), sd=.10 * math.sin(T_ * 11), sq=1 - .12 * math.exp(-u * 7)); BM = street(BS + 1, -.4, True) @ RZ(.12 + 9 * math.exp(-u * 9)) @ T(0, -.62, 1.22); hd = BAK.M['head'] @ T(0, 0, .62); q = min(1, u / .22); o = [('tray', BM), ('loaf', hd @ T(0, 0, 2.2 * (1 - q * q)) @ RZ(.4) @ S(1.2))]
    s = BS + 19 + 24 * u; B2 = street(BS - 12); return TOWN + o + draw(BAK) + debris('loaf', fr(street(BS), 0, 0, 5.5), u + .2, 0, 8, (0, 0, 0), 2.4, seed=9), mv(fr(street(BS + 4.4), .5, 0, 1.5), fr(street(BS + 1), -.35, 0, 1.55), 48, hand=.03, t=T_)
FS = 146.
@shot('i', 7.30)
def i_(T_, u, d):                                                 # straight through the fish market
    h = .30; v = u if u < h else h + (u - h) * .75; s = FS - 2.5 + 22 * (v - h); B = street(s); o, M = bedset(B, T_); jake(M, T_, 'yell', **flail(T_)); SM = street(FS, .2, True); hit_ = v > h
    if not hit_: o.append(('stall', SM))
    P0 = fr(SM, 0, 0, 1.3); f = -SM[:3, 1]; o += debris(['fish0', 'fish1', 'fish2'], P0, v, h, 30, f * 8 + (0, 0, 5.6), 4.6, seed=4, k=1.25) + debris('plank', P0, v, h, 16, f * 8 + (0, 0, 3.0), 4.6, seed=6, k=1.2) + dust(P0, v, h, 9, .5, 5, 1, .5, 7)
    if hit_: o.append(('awn', T(*(P0 + f * 7 * (v - h) + np.array((0, 0, 1.4 + 6 * (v - h) - 6 * (v - h) ** 2)))) @ RX(5 * (v - h)) @ RZ(2 * (v - h))))
    stand(FIS, FS - .5, 2.9 + .8 * min(1, max(0, v - h) * 5), 1.2, dz=.9 * math.sin(min(1, max(0, v - h) * 3.2) * PI), face='yell' if v > .15 else 'calm', ra=(2.7, .5, .2, 0), la=(2.7, .5, .2, 0)); k = u / d; C = street(FS + 5.2 + 5.4 * k)
    return TOWN + o + draw(J, FIS) + streaks(B, T_, 10), mv(fr(C, -1.9 + 1.2 * k, 0, .55), fr(street(max(FS - 1, s - 1)), .1, 0, 1.6), 64, roll=.12 - .2 * k, sk=shk(u, h, .28, 7), t=T_ * 2)
@shot('j', 8.10)
def j_(T_, u, d):                                                 # slapped left, right
    s = FS + 12 + 16 * u; B = street(s); o, M = bedset(B, T_, amp=.7); b1, b2 = .10, .34; r = 0
    hy = -.8 * hit(u, b1, 1, 9) + .9 * hit(u, b2, 1, 9); jake(M, T_, 'pop' if u < b1 + .12 else 'dizzy' if u < b2 + .1 else 'blank', hy=hy, hr=hy * .3, hair=.18, sq=1 - .10 * hit(u, b1, 1, 12) - .10 * hit(u, b2, 1, 12), **grip(T_)); hd = fr(M, 0, .48, 2.32)
    for t0, sg, g_n in ((b1, 1, 'fish0'), (b2, -1, 'fish1')):
        q = (u - t0) / .10; p = hd + M[:3, 0] * sg * (-.42 if q > 0 else (.32 - 2.4 * q)) * (1 if q <= 0 else -1 - 3.2 * q * .1) + M[:3, 2] * (.05 - (2.2 * max(0, u - t0) ** 2) + .3 * max(0, u - t0)) - M[:3, 1] * .22
        if -1.2 < q < 5: o.append((g_n, basis(-M[:3, 0] * sg, M[:3, 1] * -sg, M[:3, 2], p) @ RY(max(0, q) * 1.2) @ S(1.5)))
    o.append(('fish2', M @ T(-.02, .52, 2.80) @ RZ(.4) @ RX(PI / 2 * 0) @ RY(.12 * math.sin(T_ * 12)) @ S(1.25))) if u > b2 + .12 else None
    return TOWN + o + draw(J), mv(fr(street(s + 2.7), -.1, 0, 2.15), fr(B, 0, .45, 2.12), 42, hand=.05, t=T_ * 2, sk=shk(u, b1, .06, 10) + shk(u, b2, .06, 10))
WS = 186.
LINES = [(WS, '#FFFFFF', '#E88FA8'), (WS + 5, '#8FCDEB', '#FFF1C4'), (WS + 10, '#F6C24E', '#FFFFFF')]
def washing(T_, gone=0., s=None):
    o = []
    for i, (ws, c1, c2) in enumerate(LINES):
        F = street(ws, flat=True); passed = s is not None and s > ws - 1.2; L = min(1.35, max(0, (s - ws + 1.2) * .30)) if passed else 0.; L = L * math.exp(-max(0, s - ws - 5) * .10) if passed else 0
        o.append(('line', F @ T(0, 0, 3.55)))
        for j, (x, w, h, c) in enumerate(((-2.5, 1.7, 1.9, c1), (-.55, 1.5, 1.55, c2), (1.35, 1.7, 2.0, c1), (3.05, 1.1, 1.3, c2))):
            if gone and i == 0 and j == 1: continue
            n = f'sh{i}{j}'; dyn(n, props.sheet(T_ + j + i, w, h, c, lift=L * (.7 + .1 * j), c2='#E84A3E' if (i + j) % 3 == 1 else None)); o.append((n, F @ T(x, 0, 3.53)))
    return o
@shot('k', 8.72)
def k_(T_, u, d):                                                 # side by side with the bed, then the washing
    s = WS - 9 + 21 * u; B = street(s); o, M = bedset(B, T_); jake(M, T_, 'yell', hair=.22, **flail(T_)); stand(FIN, WS - 3, -3.5, PI / 2 + .2, face='pop' if u > .15 else 'soft', ra=(2.7, .2, .1, 0), la=(2.7, .2, .1, 0), dz=.17); k = ease(u / d); F = street(s - 5.2 + 1.0 * k)
    return TOWN + o + washing(T_, 0, s) + draw(J, FIN) + streaks(B, T_, 10), mv(fr(F, 2.6 - 2.4 * k, 0, 1.5 + .9 * k), fr(street(s + 3), -.4, 0, 1.9), 66, roll=.10 * math.sin(u * 5), hand=.06, t=T_ * 2)
@shot('l', 9.42)
def l_(T_, u, d):                                                 # a ghost .. no, only Jake
    s = WS + 14 + 14 * u; B = street(s); o, M = bedset(B, T_, amp=.8); off = .36; q = ease(ramp(u, off - .06, off + .16)); jake(M, T_, 'blank', hair=0, ra=(mix(2.3, 2.75, q), .3, .7 * (1 - q), 0), la=(mix(2.3, 2.75, q), .3, .7 * (1 - q), 0), hy=0, sq=1 + .12 * hit(u, off + .1, 1, 9)); hd = J.M['head']; q > 0 and o.append(('bloom', hd @ T(0, .02, .36) @ RX(-.12 + .1 * math.sin(T_ * 21)) @ S(1.02)))
    if q < 1:                                                          # the sheet over him, pulled away backwards
        n = 15; G = np.zeros((n, n, 3))
        for i in range(n):
            for j in range(n): a_, b_ = (i / (n - 1) - .5) * 2, (j / (n - 1) - .5) * 2; r = max(abs(a_), abs(b_)); z = 3.02 - .10 * r - 1.9 * max(0, r - .42) ** 1.1; G[i, j] = (b_ * (.80 + .24 * r) + .05 * math.sin(T_ * 24 + i), .46 + a_ * (.86 + .2 * r) + 5 * q * q + .06 * math.sin(T_ * 19 + j), z + 2.2 * q + .07 * r * math.sin(T_ * 23 + i + j))
        bb = Buf(); bb.cloth(G, '#FFFFFF'); [bb.sph((.095, .035, .13), T(*(G[2, 7 + 2 * sx] + (0, -.04, .06))) @ RX(-.35), '#22262E') for sx in (-1, 1)] if q < .5 else 0; dyn('ghost', bb); o.append(('ghost', M))
    return TOWN + o + draw(J), mv(fr(street(s + 3.6), .5, 0, 2.1), fr(B, 0, .3, 2.0), 50, hand=.05, t=T_ * 2)
RS = LEN - 16.
@shot('m', 10.15)
def m_(T_, u, d):                                                 # the street ends
    s = RS - 27 + 20 * u; B = street(s); o, M = bedset(B, T_); jake(M, T_, 'yell', hair=.1, **grip(T_)); k = ease(u / d); F = street(s - 5.6 + 1.0 * k); return TOWN + o + draw(J) + streaks(B, T_, 14), mv(fr(F, .3, 0, 4.0 + .2 * k), lerp(fr(street(RS + 6), 0, 0, 1.6), (0, -290, 6.5), .35), 62 - 14 * k, hand=.06, t=T_ * 2, sr=40)
@shot('n', 10.72)
def n_(T_, u, d):                                                 # his eyes
    s = RS - 14 + 14 * u; B = street(s); o, M = bedset(B, T_, amp=.7); jake(M, T_, 'pop', hair=.16, hy=0, hr=0, sq=1 + .06 * ease(u / d), **grip(T_)); k = ease(u / d); return TOWN + o + draw(J), mv(fr(street(s + 2.5 - .5 * k), 0, 0, 2.3), fr(B, 0, .45, 2.33), 40 - 13 * k, hand=.03, t=T_ * 3)
def ramp_frame(y):                                                    # y metres after the foot of the plank
    f = street(RS, flat=True); return f @ T(0, .6, 0.08) @ RX(-town.RAMP) @ T(0, -y, .0)
@shot('o', 11.10)
def o_(T_, u, d):                                                 # up the plank
    y = -3.0 + 27 * u; L = 9.0
    if y < 0: B = street(RS + y, flat=True) @ T(0, .6, 0)
    elif y < L: B = ramp_frame(y)
    else: t = (y - L) / 24.; B = ramp_frame(L) @ T(0, -(y - L), 0); B[2, 3] -= 4.9 * t * t
    o, M = bedset(B, T_, wob=2); jake(M, T_, 'yell', sq=1 - .14 * hit(u, .11, 1, 8), **flail(T_)); f = street(RS, flat=True); return TOWN + o + draw(J) + dust(fr(f, 0, .6, .1), u, .10, 9, .4, 3, 1, .4, 3) + sparks(fr(B, 1.05, 1.0, .1), T_, 8, B[:3, 1]), mv(fr(f, 3.9, -10.6 + 1.5 * u, .8), fr(B, 0, 0, 1.6), 68, roll=.18 - .5 * u, sk=shk(u, .11, .16, 7), sr=34)
A0 = fr(ramp_frame(9.0), 0, 0, 0); A1 = np.array((0., town.SCH[1] + 1.0, 7.2))
def air(q):                                                            # the jump: q 0..1 from the plank to the school door
    p = lerp(A0, A1, q); p[2] += 4 * 11.5 * q * (1 - q); return p
def airB(q, rx=0., ry=0., rz=0.): return T(*air(q)) @ RZ(rz) @ RX(rx) @ RY(ry)
FLOAT = [('fish0', (-1.5, -.9, 2.9), 1.3), ('fish1', (1.35, .5, 3.2), 1.3), ('loaf', (-1.2, 1.2, 3.5), 1.2), ('loaf', (1.9, 1.1, 2.7), 1.1), ('clock', (.5, -1.3, 3.3), 1.2), ('lever', (-1.7, .4, 2.2), 1.2), ('fish2', (.2, 1.7, 2.8), 1.2), ('loaf', (-.5, -1.9, 2.5), 1.)]
def floaters(B, T_, drop=0.):
    return [(n, B @ T(p[0] * 1.1, p[1] * 1.1, p[2] + .10 * math.sin(T_ * 2 + i) + drop) @ RZ(T_ * .9 + i) @ RX(T_ * .7 + i * 2) @ S(k)) for i, (n, p, k) in enumerate(FLOAT)]
def slowbed(B, T_, lift=.35, face='pop', **k):
    dyn('blanket', props.blanket(T_ * .12, 1.6, pull=.2)); o = [('bed', B), ('blanket', B @ T(0, .2, .28))] + [('wheel', B @ T(x, y, .34) @ RX(-T_ * 5)) for x in (-1.04, 1.04) for y in (-1.22, 1.22)] + floaters(B, T_); d = dict(SITB, z=.60 + lift, face=face, ra=(1.7 + .12 * math.sin(T_ * 2), .9, .3, 0), la=(1.7 + .12 * math.sin(T_ * 2 + 1), .9, .3, 0), rl=(1.2, .25, .5), ll=(1.35, .25, .4), ln=.05); d.update(k); J.pose(B, hair=-.10 + .05 * math.sin(T_ * 2.2), **d); return o
GUL = lambda T_: [('gull', T(3.6 * math.cos(T_ * .5 + i * 2.1), -252 + 5 * math.sin(T_ * .5 + i * 2.1), 19 + i * .7) @ RZ(T_ * .5 + i * 2.1 + PI) , None) for i in range(3)]
@shot('p', 11.55)
def p_(T_, u, d):                                                 # slow motion: everything floats, the camera goes round
    k = u / d; q = .16 + .16 * k; B = airB(q, .10 - .10 * k, .10 * math.sin(k * 3), 0); o = slowbed(B, T_, .30 + .12 * k, 'pop', hy=.25 * math.sin(k * 5), hp=.1); an = -2.45 - 1.55 * ease(k); r = 5.6 - .8 * k; return TOWN + o + draw(J), mv(fr(T(*air(q)), r * math.sin(an), -r * math.cos(an) * -1, .9 + 1.2 * k), fr(B, 0, 0, 1.9), 60, roll=.10 * math.sin(k * 3), sr=40, sh=air(q))
@shot('q', 12.95)
def q_(T_, u, d):                                                 # very small, very high
    k = u / d; q = .33 + .12 * k; B = airB(q, .02, .06 * math.sin(k * 4), 0); o = slowbed(B, T_, .40, 'sleep', hp=.05); return TOWN + o + draw(J), mv(air(q) + (12 - 5 * k, 15 - 2 * k, 9.5 - 1.5 * k), air(q) + (-2, -9, -2.2), 56, sr=60, sh=air(q))
@shot('r', 14.12)
def r_(T_, u, d):                                                 # what he sees
    k = u / d; q = .46 + .02 * k; p = air(q); o = [('boatb', T(1.2, p[1] - 1.0, .25) @ RZ(.5 + .1 * k)), ('boatr', T(-5.2, p[1] + 5, .25) @ RZ(2.0))]; P1.pose(T(1.0, p[1] - 1.4, .75) @ RX(-.0), face='up', yaw=PI + .3, hp=.9, ln=-.25, ra=(2.3, .3, .3 + .3 * math.sin(T_ * 9), 0)); return TOWN + o + draw(P1) + [('fish0', T(*(p + (-1.2, .6, 1 - 7 * k * k))) @ RX(4 * k) @ S(1.6)), ('loaf', T(*(p + (1.3, -.8, .5 - 6 * k * k))) @ RY(4 * k) @ S(1.6))], mv(p + (0, .0, 3.5 + 1.5 * k), p + (0, -.6, -8), 62 - 8 * k, roll=.12 * k, sr=30, sh=(0, p[1], 0))
@shot('s', 14.72)
def s_(T_, u, d):                                                 # he understands
    q = .49 + .01 * u; B = airB(q, .02, 0, 0); g0 = .30; f = max(0, u - g0); o = slowbed(B, T_, .40 + 1.6 * f * 1.2 - 0 * f, 'down' if u < .24 else 'pop', hp=-.35 * (1 - ease(ramp(u, .18, .28))), hy=0); k = ease(ramp(u, .22, .34)); return TOWN + o + draw(J), mv(fr(B, .15, -3.0 + .55 * k, 2.55), fr(B, 0, .4, 2.6 + 1.2 * f), 44 - 6 * k, hand=.015, t=T_)
@shot('t', 15.30)
def t_(T_, u, d):                                                 # down
    k = u / d; q = .52 + .48 * k ** 1.25; B = airB(q, .15 + .75 * k, .7 * math.sin(k * 5), .25 * math.sin(k * 6)); o, M = bedset(B, T_, amp=1.6, clock=False, bounce=0); jake(M, T_, 'yell', hair=-.5, z=.60 + .35 + .3 * math.sin(k * 3), ra=(3.0, .4 + .2 * math.sin(T_ * 25), .1, 0), la=(3.0, .4 + .2 * math.sin(T_ * 27), .1, 0), rl=(1.9, .3, .3), ll=(1.7, .3, .3)); bk = air(max(0, q - .10)); o += [(n, T(*(air(max(0, q - .03 - .02 * i)) + np.array(p) * .7)) @ RZ(T_ * 5 + i) @ RX(T_ * 6 + i) @ S(kk)) for i, (n, p, kk) in enumerate(FLOAT)]
    return TOWN + o + draw(J) + streaks(T(*air(q)) @ RX(.6 + .5 * k), T_, 18, 6, sp=3.4), mv(bk + (1.5 * math.sin(k * 4), 5.6 - 1.0 * k, 4.2 + 1.0 * k), lerp(air(q), A1, .35 + .3 * k), 64 + 10 * k, roll=.45 * math.sin(k * 4.2), hand=.10, t=T_ * 2, sr=36)
CX = np.array((400., 0., 0.)); C0 = T(*CX); DESKS = [(x, y) for y in (-3.4, -1.3, .8, 2.9) for x in (-3.3, 0., 3.3)]
def room(broken=True): return [('class', C0, None, 0)] + ([] if broken else [('door', C0 @ T(-1.8, 6, 0)), ('door', C0 @ T(1.8, 6, 0) @ RZ(PI))])
BY = -2.6                                                               # where the bed stops
def crash(T_, v, hard=1.):
    """v seconds after the doors burst: bed slides in from y 7 to BY, desks fly"""
    y = BY + (7.6 - BY) * math.exp(-v * 3.4) if v > 0 else 7.6 - v * 24; an = .9 * (1 - math.exp(-v * 2.5)); B = C0 @ T(.0, y, 0) @ RZ(an * .55) @ RY(.10 * math.sin(v * 9) * math.exp(-v * 3)); o = room() ; dd = 1 - math.exp(-v * 7)
    for sx in (-1, 1): o.append(('door', C0 @ T(sx * 1.8, 6 - .0, 0) @ (RZ(PI) if sx > 0 else I4) @ RZ((-1 if sx > 0 else 1) * -1.9 * dd) @ RY(.06 * math.sin(v * 30) * math.exp(-v * 4))))
    for i, (x, dy) in enumerate(DESKS):
        t = v - (7.0 - dy) / 17.; mid = abs(x) < 1
        if t < 0 or (not mid and i < 3): M = C0 @ T(x, dy, 0)
        else:
            sg = (1 if x > 0 else -1) if not mid else (1 if i % 2 else -1); k = 1 - math.exp(-t * (3.2 if mid else 5)); hgt = (2.3 if mid else .8) * 4 * max(0, min(1, t / .62)) * (1 - max(0, min(1, t / .62))); M = C0 @ T(x + sg * (4.0 if mid else 1.1) * k, dy - (3.2 if mid else 1.6) * k, hgt + (.45 if mid else 0)) @ RY(sg * (PI * .5 if mid else .15) * k + (0 if t > .62 else sg * t * 3)) @ RZ(sg * 1.3 * k)
        o.append(('desk', M)); t < 0 and o.append(('chair', M @ T(0, .85, 0)))
    o += debris(['plank', 'loaf', 'fish1', 'plank'], CX + (0, 5.6, 1.6), v, 0., 22, (0, -8.5, 3), 3.4, seed=11, floor=.06) + dust(CX + (0, 5.2, .8), v, 0, 16, .5, 5, 2.4, .8, 5, (0, -3, 0)) + dust(CX + (0, y - 1, .1), v, .15, 10, .5, 3, .8, .8, 8); return o, B
@shot('u', 16.45)
def u_(T_, u, d):                                                 # the doors go, the bed comes at us and stops at the lens
    inside('day')
    h = .14
    if u < h: o = room(False) + [(n, C0 @ T(x, y, 0) @ (T(0, .85, 0) if n == 'chair' else I4)) for x, y in DESKS for n in ('desk', 'chair')]; k = 0; return o, mv(CX + (.2, -5.3, 1.3), CX + (0, 3, 1.7), 66)
    v = (u - h) * 1.0; o, B = crash(T_, v); b, M = bedset(B, T_, spin=8, amp=1.2 * math.exp(-v * 2), clock=False, bounce=math.exp(-v * 3)); jake(M, T_, 'yell', hair=.3 * math.exp(-v * 3), sq=1 - .16 * math.exp(-v * 3) * abs(math.sin(v * 9)), **flail(T_, 1.2)); return o + b + draw(J), mv(CX + (.2, -5.45, 1.3), CX + (0, 1.5 - 1.5 * u, 1.75), 66, sk=shk(u, h, .30, 4), roll=.05 * math.sin(u * 9))
def after(T_, v=9., **k):
    o, B = crash(T_, v); dyn('blanket', props.blanket(0, .35, pull=-.1)); b = [('bed', B), ('blanket', B)] + [('wheel', B @ T(x, y, .40) @ RX(.4)) for x, y in ((-1.04, -1.22), (-1.04, 1.22), (1.04, 1.22))] + [('wheel', C0 @ T(3.3, -3.9 + .0, .08) @ RY(PI / 2))]; return o + b, B
@shot('v', 17.45)
def v_(T_, u, d):                                                 # dust.  a hand goes up
    inside('day')
    o, B = after(T_, 3 + u); up = ease(ramp(u, .55, .80)); b_ = EZ['back'](ramp(u, .55, .85)); J.pose(B, **dict(SITB, face='blank' if u < .5 else 'sadsmile', ln=.30 - .25 * up, hp=-.35 + .35 * up, hr=.18, ra=(mix(.4, 3.0, b_), .12, .25 * (1 - up) + .05, 0), la=(.3, .2, .2, 0)), hair=.05); hd = J.M['head']; o += [('bloom', hd @ T(.02, .02, .36) @ RY(.25)), ('fish0', B @ T(.55, -.4, 1.34) @ RZ(1.) @ S(1.2))]
    o += [('puff', T(*(CX + (4 * (hh(i) - .5) * 1.6, 1 + 5 * (hh(i, 2) - .5), .3 + 2.4 * hh(i, 3) - .35 * u))) @ S(.05 + .16 * hh(i, 4) * max(0, 1 - u * .8)), None, 0) for i in range(26)]; F = B; return o + draw(J), mv(CX + (.9 - .25 * u, -5.5, 1.75), fr(B, .0, .3, 1.95), 50 - 3 * u / d, hand=.01, t=T_)
@shot('w', 18.95)
def w_(T_, u, d):                                                 # there is only the cleaner
    inside('day')
    o, B = after(T_); J.pose(B, **dict(SITB, face='blank', ln=.05, hr=.18, hy=.25 + .55 * ease(ramp(u, .45, .65)), ra=(3.0, .12, .05, 0), la=(.3, .2, .2, 0))); hd = J.M['head']; o += [('bloom', hd @ T(.02, .02, .36) @ RY(.25))]; CLE.pose(C0, x=3.3, y=1.5, yaw=-.80, face=tk(T_, 19.45, 19.85, 'blank'), ra=(1.05, -.10, .55, 0), la=(1.05, -.35, .75, 0), ln=.10, hp=-.05, hr=.08); o += [('mop', C0 @ T(2.82, 1.02, 0) @ RY(-.06)), ('bucket', C0 @ T(4.2, 1.2, 0))]; return o + draw(J, CLE), mv(CX + (-4.8 + .2 * u, -3.3, 1.95), CX + (.4, -1.30, 1.62), 62, hand=.008, t=T_)
@shot('x', 20.05)
def x_(T_, u, d):
    inside('day')
    o, B = after(T_); CLE.pose(C0, x=3.3, y=1.5, yaw=-.55, face=tk(T_, 20.25, 21.10, 'blank'), ra=(1.05, -.10, .55, 0), la=(1.05, -.35, .75, 0), ln=.10 + .01 * math.sin(T_ * 3), hp=-.05, hr=.10); o += [('mop', C0 @ T(2.95, .98, 0) @ RY(-.06)), ('bucket', C0 @ T(4.1, 1.2, 0))]; return o + draw(CLE), mv(CX + (1.7, -2.2 + .25 * u, 1.85), CX + (3.22, 1.5, 1.66), 42, hand=.008, t=T_)
@shot('y', 21.35)
def y_(T_, u, d):                                                 # he goes back to bed
    inside('day')
    o, B = after(T_); q = EZ['out'](ramp(u, .62, .95)); c = ease(ramp(u, .70, 1.0)); J.pose(B, **dict(SITB, face='blank' if u < .55 else 'sleep', ln=.05 - 1.30 * q, y=.55 - .1 * q, hr=.18 * (1 - q), hp=0, ra=(mix(3.0, .5, q), .12, .05 + 1.2 * q, 0), la=(.3 + .2 * q, .2, .2 + 1.2 * q, 0))); hd = J.M['head']; o += [('bloom', hd @ T(.02, .02, .36) @ RY(.25))]; o.append(('clock', B @ T(.93, 1.62, 1.40) @ RY((.16 * math.sin(T_ * 95) if u > 1.0 else 0.)))); return o + draw(J), mv(CX + (1.6, -5.45, 2.35), fr(B, .12, .55, 1.45), 48, hand=.008, t=T_)
def cover(): sky('day'); s = 40; B = st(s); o, M = bedset(B, .3); jake(M, .3, 'yell', **flail(.3)); return TOWN + o + draw(J), mv(fr(st(s + 3.4), -.6, 0, 1.2), fr(B, 0, 0, 2.3), 62, roll=.06)
if __name__ == '__main__': main()
