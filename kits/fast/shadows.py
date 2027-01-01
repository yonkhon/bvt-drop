"""SHADOWS that live: flat dark cartoon shadows on a wall, a street or the sky.  All drawn in the frame F: x right, z up (on the ground: F @ RX(-PI/2) makes "up" point along +y, away from someone who looks down the street).
hand(F, o, beak, size)  o=0 a chicken's head made by a hand .. o=1 an open hand with five fingers; beak 0-1 opens the beak; arm = length of the arm below it
giant(F, up, wave, size) the whole shadow person, 1 = its height in metres; beast(kind, F) bear wolf snail cat rhino giraffe goose mouse elephant, still(kind, F) = the cheap one for crowds; noshade(things) = things that throw no shadow of their own"""
from kit import *
INK = '#1B1830'
def noshade(L): return [(x[0], x[1], x[2] if len(x) > 2 else None, 0, *x[4:]) for x in L]
def _cap(b, p, q, r0, r1, c=INK, y=0.):
    """a round-ended stroke from p to q (x, z)"""
    p, q = np.array(p, float), np.array(q, float); d = q - p; L = np.linalg.norm(d) + 1e-6; d /= L; n = np.array([-d[1], d[0]]); P = [p + r0 * (n * math.cos(a) - d * math.sin(a)) for a in np.linspace(0, PI, 24)] + [q + r1 * (-n * math.cos(a) + d * math.sin(a)) for a in np.linspace(0, PI, 24)]
    V = [(x, y, z) for x, z in P]; m = (p + q) / 2; V.append((m[0], y, m[1])); k = len(P); b.raw(np.array(V, np.float32), [(0, -1, 0)] * (k + 1), np.zeros((k + 1, 2)), [(k, i, (i + 1) % k) for i in range(k)], np.eye(4), c, em=.35)
def _dot(b, p, r, c, y=-.02, em=1.): _cap(b, (p[0] - .001, p[1]), (p[0] + .001, p[1]), r, r, c, y)
def hand_buf(o=0., beak=.25, arm=2.2, eye=True):
    b = Buf(); m = lambda a, c: a + (c - a) * o; _cap(b, (0, -arm), (0, -.25), m(.20, .26), m(.19, .24)); _cap(b, (-.05, -.10), (.02, .16), .36, .36)                           # arm, palm
    # five fingers: (where it starts, angle closed, angle open, length closed, length open, thick)
    for i, (sx, sz, a0, a1, l0, l1, r) in enumerate(((.20, .30, 1.42 + .45 * beak, .30, .50, .92, .125), (.03, .42, .34, .05, .24, 1.02, .115), (-.13, .40, .02, -.18, .27, .95, .11), (-.28, .30, -.34, -.45, .24, .78, .10), (.26, -.02, 1.78 - .25 * beak, 1.02, .40, .66, .12))):
        a = m(a0, a1); l = m(l0, l1); q = (sx + .55 * l * math.sin(a), sz + .55 * l * math.cos(a)); bend = (1 - o) * (.10 if i in (0,) else -.35 if i == 4 else .25); _cap(b, (sx, sz), q, r * 1.05, r); _cap(b, q, (q[0] + .5 * l * math.sin(a + bend), q[1] + .5 * l * math.cos(a + bend)), r, r * (.75 if o > .5 else .34 + .4 * o if i in (0, 4) else .85))
    if o < .5: _cap(b, (.26, -.16), (.29, -.34), .085 * (1 - 1.6 * o) + .02, .10 * (1 - 1.6 * o) + .02)                    # the red thing under a chin
    if eye and o < .6: _dot(b, (.10, .22), .06 * (1 - o), '#FFF6D8')
    return b
def hand(F, o=0., beak=.25, size=1., arm=2.2, name='hand', eye=True): return [(dyn(name, hand_buf(o, beak, arm, eye))[0], F @ S(size), None, 0)]
def giant_buf(T_, wave=0., grin=0., blinkk=0.):
    """2 units wide, 3 high, standing at z 0; its right hand is the chicken hand"""
    b = Buf(); s = .03 * math.sin(T_ * 1.6); _cap(b, (-.28, -.2), (-.24, .9), .20, .24); _cap(b, (.28, -.2), (.24, .9), .20, .24); _cap(b, (0, .9), (0, 1.75 + s), .50, .58); _cap(b, (0, 2.0), (0, 2.5 + s), .44, .42); [_cap(b, (x, 2.75 + s), (x * 1.35, 3.10 + s), .10, .03) for x in (-.28, .28)]
    e = (.95 + .1 * math.sin(T_ * 2), 1.45 + .35 * wave); h = (1.15 + .25 * math.sin(T_ * 7) * wave, 2.0 + .75 * wave); _cap(b, (.45, 1.85), e, .19, .16); _cap(b, e, h, .16, .13); [_cap(b, h, (h[0] + .34 * math.sin(a), h[1] + .34 * math.cos(a)), .075, .055) for a in (-.7, -.3, .08, .45, 1.1)]; _cap(b, (-.45, 1.85), (-.95, 1.25), .19, .16); _cap(b, (-.95, 1.25), (-.75, .75), .16, .15)
    for x in (-.17, .17): _dot(b, (x, 2.52 + s), .095 * (1 - blinkk) + .01, '#FFF2A8')
    if grin: [_cap(b, (.24 * math.sin(a), 2.28 + s - .13 * grin * math.cos(a)), (.24 * math.sin(a + .25), 2.28 + s - .13 * grin * math.cos(a + .25)), .028, .028, '#FFF2A8', -.02) for a in np.arange(-1.2, 1.0, .25)]
    return b
def giant(F, T_, size=60., wave=0., grin=0., blinkk=0., a=1.): return [(dyn('giant', giant_buf(T_, wave, grin, blinkk))[0], F @ S(size / 3.1), None, 0, a, 0)]
def beast_buf(kind, T_=0.):
    b = Buf(); w = .05 * math.sin(T_ * 5)
    if kind == 'bear': _cap(b, (-.8, .75), (.45, .85), .62, .55); [_cap(b, (x, .6), (x, .1), .20, .19) for x in (-1.05, -.55, .2, .65)]; _cap(b, (.95, 1.35 + w), (1.15, 1.30 + w), .40, .30); _cap(b, (1.3, 1.22 + w), (1.5, 1.2 + w), .18, .16); [_dot(b, (x, 1.75 + w), .14, INK, 0) for x in (.72, 1.12)]; _dot(b, (1.1, 1.42 + w), .05, '#FFF6D8')
    if kind == 'wolf': _cap(b, (-.8, .85), (.45, .95), .36, .40); [_cap(b, (x, .7), (x + .06, .06), .13, .09) for x in (-1.0, -.72, .35, .62)]; _cap(b, (.55, 1.1), (.95, 1.5 + w), .28, .26); _cap(b, (1.0, 1.52 + w), (1.55, 1.42 + w), .22, .07); [_cap(b, (x, 1.7 + w), (x - .05, 2.05 + w), .10, .02) for x in (.82, 1.05)]; _cap(b, (-1.1, .95), (-1.75, 1.25 + 2 * w), .10, .17); _dot(b, (1.08, 1.58 + w), .045, '#FFF6D8')
    if kind == 'snail': _cap(b, (-.9, .14), (.8, .14), .14, .14); _dot(b, (-.1, .62), .52, INK, 0); _cap(b, (.75, .2), (.95, .75), .12, .10); [_cap(b, (.95, .8), (.95 + x, 1.12 + w), .03, .03) for x in (-.08, .14)]
    if kind == 'cat': _cap(b, (-.5, .6), (.35, .65), .30, .30); [_cap(b, (x, .5), (x, .06), .09, .08) for x in (-.7, -.45, .25, .5)]; _dot(b, (.62, 1.05 + w), .28, INK, 0); [_cap(b, (x, 1.2 + w), (x, 1.45 + w), .09, .02) for x in (.46, .78)]; _cap(b, (-.75, .7), (-1.1, 1.4 + 2 * w), .08, .06)
    if kind == 'rhino': _cap(b, (-.95, .95), (.55, 1.0), .72, .66); [_cap(b, (x, .7), (x, .12), .24, .22) for x in (-1.3, -.7, .35, .85)]; _cap(b, (.9, 1.15 + w), (1.75, .95 + w), .48, .30); _cap(b, (1.88, 1.10 + w), (2.18, 1.95 + w), .17, .02); _cap(b, (1.50, 1.34 + w), (1.62, 1.72 + w), .12, .02); _cap(b, (.95, 1.55 + w), (.90, 1.90 + w), .13, .05); _cap(b, (-1.6, 1.2), (-1.95, .7 + 2 * w), .06, .05); _dot(b, (1.36, 1.20 + w), .055, '#FFF6D8')
    if kind == 'giraffe': _cap(b, (-.6, 1.5), (.35, 1.65), .38, .36); [_cap(b, (x, 1.4), (x, .06), .12, .08) for x in (-.85, -.6, .3, .55)]; _cap(b, (.45, 1.7), (.95, 3.3 + w), .22, .13); _cap(b, (.98, 3.4 + w), (1.45, 3.25 + w), .18, .11); [_cap(b, (x, 3.5 + w), (x - .03, 3.78 + w), .04, .05) for x in (.90, 1.04)]; _dot(b, (1.05, 3.45 + w), .045, '#FFF6D8')
    if kind == 'goose': _cap(b, (-.45, .75), (.25, .7), .34, .38); _cap(b, (-.7, .9), (-1.05, 1.15), .16, .03); _cap(b, (.4, .85), (.55, 1.65 + w), .15, .10); _cap(b, (.58, 1.72 + w), (.66, 1.72 + w), .16, .15); _cap(b, (.75, 1.70 + w), (1.12, 1.64 + w), .08, .03); [_cap(b, (x, .4), (x, .05), .04, .04) for x in (-.15, .1)]; _dot(b, (.66, 1.78 + w), .035, '#FFF6D8')
    if kind == 'mouse': _cap(b, (-.3, .32), (.15, .30), .26, .22); _cap(b, (.25, .36 + w), (.55, .28 + w), .18, .06); _dot(b, (.18, .62 + w), .16, INK, 0); _cap(b, (-.5, .2), (-1.05, .42 + 2 * w), .04, .02); _dot(b, (.36, .42 + w), .03, '#FFF6D8')
    if kind == 'elephant': _cap(b, (-.8, 1.15), (.45, 1.2), .72, .70); [_cap(b, (x, .8), (x, .14), .24, .22) for x in (-1.1, -.55, .3, .75)]; _cap(b, (1.0, 1.65 + w), (1.15, 1.6 + w), .52, .45); _cap(b, (1.45, 1.5 + w), (1.75, .75 + w), .20, .13); _cap(b, (1.75, .75 + w), (2.05, .55 + w), .13, .10); _cap(b, (.72, 1.75 + w), (.66, 1.45 + w), .42, .34, '#2B2748', -.01); _dot(b, (1.30, 1.75 + w), .05, '#FFF6D8')
    return b
def beast(kind, F, T_=0., size=1.): return [(dyn(f'b_{kind}', beast_buf(kind, T_))[0], F @ S(size), None, 0)]
KINDS = ('bear', 'wolf', 'snail', 'cat', 'rhino', 'giraffe', 'goose', 'mouse', 'elephant')
def still(kind, F, size=1.): """the same without moving: cheap, for a crowd"""; return [(f's_{kind}', F @ S(size), None, 0)]
def duck(F, beak=.3, size=1., arm=2.2):
    """another hand, this one makes a duck: flat bill, no comb"""
    b = Buf(); _cap(b, (0, -arm), (0, -.25), .24, .22); _cap(b, (-.08, -.10), (-.02, .20), .33, .36); [_cap(b, (.15, .34 - .08 * i), (1.02 - .06 * i, .40 - .10 * i + .30 * beak), .13, .09) for i in range(2)]; _cap(b, (.18, .02), (.86, -.06 - .30 * beak), .14, .10); _cap(b, (-.22, .42), (-.42, .62), .10, .05); _dot(b, (.02, .30), .055, '#FFF6D8'); return [(dyn('duck', b)[0], F @ S(size), None, 0)]
import geo as _geo; _HI = _geo._sph(40, 26)
def dim(*a, **k):
    lo = _geo.SPH; _geo.SPH = _HI                                   # rounder balls: he fills the picture
    try: return _dim(*a, **k)
    finally: _geo.SPH = lo
def _dim(F, T_, mouth=0., size=1., fat=0., mood='evil'):
    """THE DIM, a hungry ball of dark, 2 m high at size 1, looks along -y; mouth 0-1, fat 0-1 after eating, mood evil | small (scared: big eyes)"""
    b = Buf(); w = 1 + .04 * math.sin(T_ * 7); r = 1.0 + .35 * fat; C_ = '#1E1936'; b.sph((r * w, r * w, .98 / w), T(0, 0, 1.0), C_, em=.10)
    for i in range(16): a = i * 2.4; z = -.75 + 1.6 * hh(i, 3); q = math.sqrt(max(.05, 1 - z * z)) * r; b.sph(.24 + .16 * hh(i, 4), T(q * math.cos(a + .08 * math.sin(T_ * 5 + i)), .25 + q * math.sin(a) * .8, 1.0 + .95 * z), '#2A2349', em=.10)
    [b.cone(.16, .75, T(x, 0, 1.75 + .05 * math.sin(T_ * 9 + x)) @ RY(.45 * (1 if x > 0 else -1)), C_, em=.10) for x in (-.55, .55)]
    y = -r * .93
    if mouth > .02:
        h = .52 * mouth; b.sph((.62, .16, h), T(0, y, .72), '#7A1230', em=.35); [b.cone(.075, .20 * min(1, mouth * 2), T(x, y - .13, .72 + h * .86 * math.sqrt(max(0, 1 - (x / .64) ** 2))) @ RX(PI), '#FFF7E8', em=.3) for x in (-.36, -.18, 0, .18, .36)]; [b.cone(.075, .18 * min(1, mouth * 2), T(x, y - .13, .72 - h * .86 * math.sqrt(max(0, 1 - (x / .64) ** 2))), '#FFF7E8', em=.3) for x in (-.27, -.09, .09, .27)]
    else: b.tube([(x, y - .06 + .10 * x * x, .70 + (.10 if mood == 'small' else -.10) * (1 - (x / .3) ** 2)) for x in np.linspace(-.3, .3, 9)], .03, '#FFF7E8')
    for x in (-.36, .36):
        if mood == 'evil': b.sph((.20, .10, .13), T(x, y + .04, 1.32) @ RY(.35 * (1 if x > 0 else -1) * -1), '#FFD23E', em=.9); b.sph((.05, .06, .10), T(x, y - .05, 1.31), '#1D1A22')
        else: b.sph((.24, .10, .26), T(x, y + .02, 1.30), '#FFFFFF', em=.4); b.sph((.08, .06, .09), T(x, y - .07, 1.36), '#1D1A22')
    return [(dyn('dim', b)[0], F @ S(size), None, 1)]

for _k in KINDS: geometry(f's_{_k}', beast_buf(_k))
