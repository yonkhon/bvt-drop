"""'Mouse' (25 Dec 2026): the town where the strong walk loud, and the thing under the street that hunts by ear.
The beast is made of the street itself: asphalt head with the yellow line, manhole-cover eyes (it is blind), kerb-stone teeth, two huge ears."""
from props_rl import *
import props_rl as PR, common_ml as CM, story
from pophelp import _xadd
ASP, ASP2, ROAD, YL, KERB, TOOTH = '#59627A', '#464E64', '#5A6173', '#FFD23F', '#D9CBB0', '#F6EBD3'
PINK, PINK2 = '#FF8FB0', '#D9527E'
BAX, BAZ = -5.75, -1.5                      # the town bell's wooden arch (left footpath, faces +z)
GX, GZ = 60., 100.                          # the facade for grandma's windows
HC2 = ['#6FB7E8', '#F7C04A', '#F28C8C', '#8FD18A', '#B79BE8', '#FF9F6B', '#5EC7BE', '#F2A0C4']
RC2 = ['#3F5E8C', '#8C4A2A', '#6A3F8C', '#A63A3A', '#2F7A5B']
def mstatic():
    b = B(); r = np.random.default_rng(23); b.add((0, -.5, -20), (500, 1, 500), '#63C04C'); b.add((0, .01, -20), (9, .04, 130), ROAD)
    for z in np.arange(-84, 44, 4.): b.add((0, .04, z), (.22, .02, 2.), YL)
    for s in (-1, 1): b.add((s * 6., .08, -20), (3., .16, 130), '#EBDFC8', pat='tiles', col2='#DCCDB0'); b.add((s * 4.6, .1, -20), (.22, .22, 130), '#CDBE9F')
    for s in (-1, 1):
        z = -84.; k = 0
        while z < 44:
            w = float(r.uniform(8, 10)); house(b, s * 14.4, z + w / 2, face=-s, w=w - 1.2, d=7., h=float(r.uniform(4.8, 6.4)), col=HC2[(k * 3 + (s > 0) * 5) % 8], roof=RC2[(k * 2 + (s > 0)) % 5], door=['#2F6FDF', '#E23B3B', '#2FAF6F', '#F2C94C'][k % 4], seed=k + 9)
            if r.random() < .5 and abs(z + w / 2) > 7: tree(b, s * 8.9, z + w / 2 + w * .35, h=float(r.uniform(4, 5.5)), seed=k + 70)
            z += w; k += 1
    for i in range(9): cloud(b, r.uniform(-80, 80), r.uniform(34, 58), r.uniform(-200, -120), s=r.uniform(1.2, 2.), seed=i)
    for i in range(5): cloud(b, r.uniform(-80, 80), r.uniform(34, 58), r.uniform(120, 200), s=r.uniform(1.2, 2.), seed=i + 20)
    for q in (-1, 1):
        for i in range(12): b.add((r.uniform(-160, 160), -4, q * r.uniform(200, 260)), (r.uniform(60, 110), r.uniform(30, 50), 40), ['#4FA84A', '#5DB85C', '#6FC76B'][i % 3], mesh=SPH, fog=1.)
    # a red water tower at the end of the street
    for sx in (-1, 1):
        for sz in (-1, 1): b.add((sx * 2.1, 5., -52 + sz * 2.1), (.35, 10., .35), '#8D97A8')
    b.add((0, 4., -49.9), (4.6, .22, .2), '#8D97A8'); b.add((0, 12.4, -52), (7.4, 5.2, 7.4), '#E5484D', mesh=CYL); b.add((0, 15., -52), (7.7, .5, 7.7), '#FFFFFF', mesh=CYL); b.add((0, 9.9, -52), (7.7, .4, 7.7), '#FFFFFF', mesh=CYL); b.add((0, 15.6, -52), (6.6, 2.2, 6.6), '#C23A40', mesh=SPH)
    for x, z in ((6.9, -5.), (-6.9, 5.5), (6.9, 9.)): b.add((x, 2.1, z), (.14, 4.2, .14), '#2B2F48', mesh=CYL); b.add((x, 4.25, z), (.46, .46, .46), '#FFE9A8', mesh=SPH, emis=.7, fog=.3); b.add((x, .15, z), (.4, .3, .4), '#2B2F48', mesh=CYL)
    # the bell arch
    for sx in (-1, 1): b.add((BAX + sx * 1.2, 2.1, BAZ), (.28, 4.2, .28), '#8A5730'); b.add((BAX + sx * 1.2, .25, BAZ), (.6, .5, .6), '#B9B2A6'); b.addM(T((BAX + sx * .95, 3.75, BAZ)) @ Rm(rotZ(sx * .8)) @ Sc((.16, .8, .16)), '#6A3F20')
    b.add((BAX, 4.15, BAZ), (3., .28, .32), '#8A5730'); b.addM(T((BAX, 4.75, BAZ)) @ Sc((3.7, .95, 1.5)), '#C0392B', mesh=WEDGE)
    # grandma's street front
    x, z = GX, GZ; b.add((x, -.5, z), (60, 1, 60), '#63C04C'); b.add((x, .05, z + 3.), (40, .1, 6.), '#B79E78', pat='tiles', col2='#A8906C'); b.add((x, 3.4, z - 1.), (16, 6.8, 2.), '#F7C04A'); b.add((x, .35, z + .04), (16, .7, .1), '#C98F2A'); b.add((x, 6.8, z - .6), (16.6, .4, 3.), '#8C4A2A')
    for i in range(5): cloud(b, x + (i - 2) * 24, 26 + (i % 3) * 7, z - 90, s=1.4, seed=i)
    return b
def tower_sign(): return wall_img(plate_img('SHHH', (229, 72, 77), (255, 255, 255), 900, 420, (229, 72, 77)), 0, 12.5, 4.6, -48.15)

# ================================================================== the beast
def ear_(b, M, k=1.):
    """one ear standing on its root point, dish facing local +z"""
    b.addM(M @ T((0, .35 * k, 0)) @ Sc((.7 * k, 1.1 * k, .42 * k)), ASP2, mesh=RBOX)
    for s_, d_, c in ((2.6, .34, ASP), (2.05, .42, PINK), (1.15, .5, PINK2), (.42, .56, '#8C2B52')): b.addM(M @ T((0, 1.95 * k, 0)) @ Rm(rotX(HPI)) @ Sc((s_ * .84 * k, d_ * k, s_ * 1.2 * k)), c, mesh=CYL)
def hole(b, p, r=1., seed=0, k=1.):
    """broken road round the place where it comes out"""
    if k <= .02: return
    b.add((p[0], .055, p[2]), (6.6 * r * k, .03, 5.4 * r * k), '#171225', mesh=CYL, fog=.2); rg = np.random.default_rng(seed + 5)
    for i in range(13):
        a = i / 13 * 2 * PI + rg.uniform(-.1, .1); q = (3.15 + rg.uniform(-.15, .35)) * r * k; w = rg.uniform(1.0, 1.7) * r
        b.addM(T((p[0] + math.sin(a) * q, .22 * k, p[2] + math.cos(a) * q * .82)) @ Rm(rotY(a)) @ Rm(rotX(-.55 * k + rg.uniform(-.15, .15))) @ Sc((w, .26, 1.0 * r)), ROAD if i % 3 else ASP2, mesh=RBOX)
def beast(b, p, t, up=1., yaw=0., pitch=0., roll=0., jaw=.12, ears=((0., .35), (0., .35)), paws=True, lift=(0., 0.), hole_=True, breath=1., paw_z=2.1, paw_x=3.0, lamp=True):
    """p = ground point of the hole.  up 0..1 rises out of the road.  ears = ((yaw, tilt) left, right).  returns head matrix"""
    cy = -2.4 + 5.25 * up + .05 * math.sin(t * 2.2) * breath; HM = T((p[0], cy, p[2])) @ Rm(rotY(yaw)) @ Rm(rotX(pitch)) @ Rm(rotZ(roll)); A = lambda q, s, c, **k: b.addM(HM @ T(q) @ Sc(s), c, **k)
    if hole_: hole(b, p, 1., 0, clamp(up * 2.5))
    b.add((p[0], cy - 2.6, p[2] - 1.35), (3.5, 5.0, 2.3), ASP2, mesh=RBOX)
    A((0, .05, 0), (4.0, 2.2, 3.2), ASP, mesh=RBOX); A((0, 1.2, 0), (4.1, .34, 3.35), ROAD, mesh=RBOX)
    for z in (-1.15, 0, 1.15): A((0, 1.385, z), (.3, .03, .72), YL)
    for sx in (-1, 1): A((sx * 2.05, 1.2, 0), (.26, .5, 3.4), KERB, mesh=RBOX)
    for i, (cx_, cz_, a) in enumerate(((-1.1, .6, .6), (1.0, -.5, -.4), (-.9, -1.0, .2))): b.addM(HM @ T((cx_, 1.38, cz_)) @ Rm(rotY(a)) @ Sc((.9, .03, .06)), '#2E3344')
    for sx in (-1, 1):                                                         # manhole covers where the eyes should be
        E_ = HM @ T((sx * 1.02, .38, 1.6)); b.addM(E_ @ Rm(rotX(HPI)) @ Sc((1.12, .16, 1.12)), '#3A4154', mesh=CYL); b.addM(E_ @ Rm(rotX(HPI)) @ Sc((.98, .22, .98)), '#A9B2C4', mesh=CYL)
        for q in (-.26, 0., .26): b.addM(E_ @ T((0, q, .115)) @ Sc((.66 if q else .8, .09, .03)), '#5B6479', mesh=RBOX)
        b.addM(HM @ T((sx * 1.02, 1.0, 1.66)) @ Rm(rotZ(-sx * .16)) @ Sc((1.3, .26, .34)), ASP2, mesh=RBOX)
    A((0, -.12, 1.68), (.95, .5, .5), ASP2, mesh=RBOX); [A((sx * .22, -.12, 1.94), (.17, .2, .06), '#171225', mesh=SPH) for sx in (-1, 1)]
    A((0, -1.05, .1), (3.5, .5, 2.7), '#7E1236', mesh=RBOX, emis=.25)
    for i in range(7): x = -1.56 + i * .52; A((x, -1.16 - .06 * (i % 2), 1.42), (.44, .52 + .14 * (i % 2), .32), TOOTH, mesh=RBOX)
    for sx in (-1, 1): [A((sx * 1.72, -1.14, z), (.3, .46, .4), TOOTH, mesh=RBOX) for z in (.85, .3, -.25)]
    J = HM @ T((0, -1.1, -1.3)) @ Rm(rotX(jaw)) @ T((0, 0, 1.3)); b.addM(J @ T((0, -.62, .04)) @ Sc((3.8, .8, 3.0)), ASP2, mesh=RBOX); b.addM(J @ T((0, -.2, .1)) @ Sc((3.3, .12, 2.5)), '#7E1236', mesh=RBOX, emis=.2); b.addM(J @ T((0, -.1, .35)) @ Sc((1.7, .24, 2.1)), '#F0607C', mesh=RBOX)
    for i in range(6): b.addM(J @ T((-1.3 + i * .52, -.1, 1.36)) @ Sc((.42, .5, .3)), TOOTH, mesh=RBOX)
    for sx, (ey, et) in zip((-1, 1), ears): ear_(b, HM @ T((sx * 1.45, 1.15, -.35)) @ Rm(rotZ(-sx * et)) @ Rm(rotY(ey)))
    if lamp:                                                                   # things it took along on the way up
        b.addM(HM @ T((.3, 1.6, -1.2)) @ Rm(rotZ(.22)) @ Rm(rotX(-.3)) @ T((0, 1.1, 0)) @ Sc((.12, 2.3, .12)), '#2B2F48', mesh=CYL); b.addM(HM @ T((.3, 1.6, -1.2)) @ Rm(rotZ(.22)) @ Rm(rotX(-.3)) @ T((0, 2.35, 0)) @ Sc((.44, .44, .44)), '#FFE9A8', mesh=SPH, emis=1.)
        b.addM(HM @ T((-.95, 1.62, -.75)) @ Sc((.34, .6, .34)), '#E5283C', mesh=CYL); b.addM(HM @ T((-.95, 1.95, -.75)) @ Sc((.36, .3, .36)), '#E5283C', mesh=SPH); b.addM(HM @ T((-.95, 1.68, -.75)) @ Sc((.56, .16, .16)), '#FFD23F', mesh=RBOX)
    if paws and up > .3:
        k = clamp((up - .3) / .4)
        for i, sx in enumerate((-1, 1)): paw(b, (p[0] + sx * paw_x, -1.2 + 1.2 * k + lift[i], p[2] + paw_z), sx * -.12, frm=(p[0] + sx * 1.75, cy - 1.6, p[2] - .4))
    return HM
def paw(b, p, yaw=0., frm=None, s=1.):
    M = T(p) @ Rm(rotY(yaw)); b.addM(M @ T((0, .5 * s, 0)) @ Sc((1.6 * s, 1.0 * s, 1.7 * s)), ASP, mesh=RBOX); b.addM(M @ T((0, 1.02 * s, -.1 * s)) @ Sc((1.3 * s, .12 * s, 1.3 * s)), ROAD, mesh=RBOX)
    for x in (-.52, 0, .52): b.addM(M @ T((x * s, .34 * s, 1.0 * s)) @ Rm(rotX(.16)) @ Sc((.4 * s, .46 * s, 1.15 * s)), TOOTH, mesh=RBOX)
    if frm: beam(b, frm, (p[0], p[1] + .8 * s, p[2] - .4 * s), 1.05 * s, ASP2, emis=0., fog=0.)
def bez(P, u): a, c, d, e = [np.array(q, np.float64) for q in P]; return a * (1 - u) ** 3 + 3 * c * u * (1 - u) ** 2 + 3 * d * u * u * (1 - u) + e * u ** 3
def tail(b, P, bell_k=0., t=0., n=13, w0=1.1, w1=.42, swing=0.):
    """asphalt tail along a bezier, a traffic cone at the tip; bell_k: the town bell tied on with a red bow. returns the bell point"""
    pts = [bez(P, i / n) for i in range(n + 1)]
    for i in range(n): w = w0 + (w1 - w0) * i / n; beam(b, pts[i], pts[i + 1] + (pts[i + 1] - pts[i]) * .15, w, ASP if i % 2 else ASP2, emis=0., fog=0.)
    d = pts[-1] - pts[-3]; d /= np.linalg.norm(d) + 1e-9; q = pts[-1]
    for i, (r_, c) in enumerate(((.95, '#FF7A1A'), (.74, '#FF7A1A'), (.6, '#FFFFFF'), (.44, '#FF7A1A'), (.26, '#FF7A1A'))): e = q + d * (.05 + i * .24); beam(b, e, e + d * (.12 if i == 0 else .26), r_ * .8, c, emis=.12, fog=0.)
    if bell_k > .02:
        c = pts[-3]; s = bell_k; b.add(tuple(c), (w1 * 1.7 * s, .3 * s, w1 * 1.7 * s), '#E5283C', mesh=RBOX)
        for sx in (-1, 1): b.addM(T((c[0], c[1] + .1, c[2] + .3 * s)) @ Rm(rotZ(sx * .5)) @ T((sx * .34 * s, 0, 0)) @ Sc((.6 * s, .34 * s, .16 * s)), '#E5283C', mesh=RBOX)
        bell3(b, (c[0], c[1] - .25, c[2] + .1), .62 * s, swing)
        return (float(c[0]), float(c[1]) - .8, float(c[2]) + .2)
GOLD_, GOLD2 = '#FFC42E', '#E39A12'
def bell3(b, top, s=1., swing=0., yaw=0., M=None):
    """the golden bell, hanging from `top`; 1.0 = 1.5 m tall"""
    M = (T(top) @ Rm(rotY(yaw)) @ Rm(rotZ(swing))) if M is None else M; A = lambda y, d, h, c, m=CYL: b.addM(M @ T((0, y * s, 0)) @ Sc((d * s, h * s, d * s)), c, mesh=m, emis=.12)
    A(-.1, .22, .24, GOLD2); A(-.42, .84, .62, GOLD_, SPH); A(-.62, .9, .42, GOLD_); A(-.85, 1.0, .2, GOLD_); A(-1.0, 1.14, .16, GOLD_); A(-1.12, 1.32, .14, GOLD_); A(-1.24, 1.46, .13, GOLD2); A(-.72, .94, .07, GOLD2)
    b.addM(M @ Rm(rotZ(-swing * 1.6)) @ T((0, -1.33 * s, 0)) @ Sc((.3 * s, .32 * s, .3 * s)), '#8C5A12', mesh=SPH)
def town_bell(b, swing=0., s=1.): bell3(b, (BAX, 4.02, BAZ), s, swing)
def hump(b, z, t, h=1.05, n=9, x=0.):
    """the road bulging as something moves along under it"""
    for i in range(n):
        q = (i - (n - 1) / 2) * .62; y = h * math.exp(-(q / 1.35) ** 2); sl = -2 * q / 1.35 ** 2 * y; rg = np.random.default_rng(i)
        for sx in (-1, 1): b.addM(T((x + sx * 1.02, y - .1, z + q)) @ Rm(rotX(math.atan(-sl) * .9 + .05 * math.sin(t * 30 + i))) @ Rm(rotZ(-sx * .24 * y)) @ Sc((2.0, .3, .6)), ROAD if (i + sx) % 3 else ASP2, mesh=RBOX)
        b.addM(T((x, y + .09, z + q)) @ Rm(rotX(math.atan(-sl) * .9)) @ Sc((.24, .05, .5)), YL)
def crack(b, p, seed=0, k=1., s=1., col='#22263A'):
    if k <= .02: return
    rg = np.random.default_rng(seed)
    for i in range(8):
        a = i / 8 * 2 * PI + rg.uniform(-.25, .25); x, z = p[0], p[2]
        for j in range(3): L_ = rg.uniform(.35, .7) * s * k; a2 = a + rg.uniform(-.5, .5); x2, z2 = x + math.sin(a2) * L_, z + math.cos(a2) * L_; b.addM(T(((x + x2) / 2, .066, (z + z2) / 2)) @ Rm(rotY(a2)) @ Sc(((.15 - .04 * j) * s, .03, L_ * 1.1)), col); x, z = x2, z2
    b.add((p[0], .065, p[2]), (.8 * s * k, .03, .8 * s * k), col, mesh=CYL)
def rubble(b, p, u, n=14, seed=0, v=4., s=1., col=None):
    if not (0 <= u < 1.3): return
    rg = np.random.default_rng(seed)
    for i in range(n):
        a = rg.uniform(0, 2 * PI); hv = rg.uniform(.3, 1.) * v * .5; up = rg.uniform(.6, 1.2) * v; y = p[1] + up * u - 7.5 * u * u
        if y < 0: continue
        r_ = rg.uniform(.14, .42) * s; b.addM(T((p[0] + math.sin(a) * hv * u, y, p[2] + math.cos(a) * hv * u)) @ Rm(rotY(a + u * 6)) @ Rm(rotX(u * rg.uniform(4, 11))) @ Sc((r_, r_ * .7, r_)), col or [ROAD, ASP2, KERB][i % 3], mesh=RBOX)
def shards(b, p, u, seed=0, n=16):
    if not (0 <= u < .9): return
    rg = np.random.default_rng(seed)
    for i in range(n):
        x = p[0] + rg.uniform(-.7, .7) * (1 + u); y = p[1] + rg.uniform(-.6, .8) + rg.uniform(-.5, 2.) * u - 5 * u * u; z = p[2] + rg.uniform(1., 3.6) * u; r_ = rg.uniform(.12, .32)
        if y > .1: b.addM(T((x, y, z)) @ Rm(rotY(i + u * 8)) @ Rm(rotX(u * 9 + i)) @ Sc((r_, r_ * 1.2, .03)), '#DDF3FF', emis=.5)
@lru_cache(maxsize=48)
def ring_img(col, a8):
    n = 512; y, x = np.mgrid[0:n, 0:n].astype(np.float32); r = np.hypot(x - n / 2, y - n / 2) / (n / 2); g = np.exp(-((r - .9) / .045) ** 2) + .45 * np.exp(-((r - .72) / .05) ** 2); g = np.clip(g, 0, 1) * a8 / 10
    o = np.zeros((n, n, 4), np.float32); o[..., :3] = np.array(col, np.float32) * g[..., None]; o[..., 3] = g * 255; return o.astype(np.uint8)
def ring(p, r, al=1., col=(255, 255, 255)):
    """a sound ring lying on the ground"""
    a = int(round(clamp(al) * 10)); return ground_img(ring_img(col, max(a, 1)), (p[0], 0, p[2] - r), 0., 2 * r, 2 * r, y=.12, tol=.7)
def rings(p, u, R=5., dur=.7, col=(255, 255, 255), n=2): return [ring(p, .3 + R * eo((u - i * .12) / dur), 1 - clamp((u - i * .12) / dur), col) for i in range(n) if 0 < u - i * .12 < dur]
def word(p, txt, u, col=YEL, h=1.0, hi=300, rot=0., dur=9.): return ('tag', (p, tag_img(txt, col), h, pop(u, 0., .13) * clamp((dur - u) / .12), 100, hi, rot))
def loud(o, n, k=1., up=1.05, h=.46, hi=150): return tag(over(o, up), f'LOUD {n}', RED if n == 0 else YEL, h, k, hi=hi)
def big(b, pos, s, yaw, look, **kw):
    """a scaled-up character (Rico); returns its scaled matrices"""
    tmp = B(); o = char(tmp, pos, yaw, look, **kw); G = T(pos) @ Sc((s, s, s)) @ T(tuple(-v for v in pos)); _xadd(b, tmp, G); return {k: (G @ v if hasattr(v, 'shape') and v.shape == (4, 4) else v) for k, v in o.items()}
RS = 1.42                                    # Rico's size
def rico(b, pos, yaw, **kw): return big(b, pos, RS, yaw, 'rico2', **kw)
def cat(b, p, yaw, t, s=1.):
    """a ginger cat curled up asleep"""
    M = T(p) @ Rm(rotY(yaw)); br = .03 * math.sin(t * 2.4); A = lambda q, d, c, m=SPH, **k: b.addM(M @ T(tuple(v * s for v in q)) @ Sc(tuple(v * s for v in d)), c, mesh=m, **k)
    A((0, .24, 0), (.95, .5 + br, .66), '#F29A3E'); A((.42, .26, .16), (.42, .38, .4), '#F29A3E'); [A((.42 + q, .47, .14), (.12, .16, .08), '#D97F22', RBOX) for q in (-.12, .12)]; A((.1, .12, .36), (.8, .16, .16), '#D97F22', RBOX); [A((x, .46 + br, 0), (.08, .06, .5), '#D97F22', RBOX) for x in (-.25, -.05, .15)]; A((.5, .2, .34), (.16, .12, .08), '#FFF1DC')
    [A((.42 + q, .28, .355), (.09, .02, .02), '#3A2415', RBOX) for q in (-.09, .09)]
def bird(b, p, t, s=1.):
    h = .05 * abs(math.sin(t * 9)); x, y, z = p; y += h; b.add((x, y + .13 * s, z), (.3 * s, .26 * s, .4 * s), '#4E8DF5', mesh=SPH); b.add((x, y + .3 * s, z + .13 * s), (.22 * s, .22 * s, .22 * s), '#4E8DF5', mesh=SPH); b.add((x, y + .28 * s, z + .27 * s), (.07 * s, .06 * s, .13 * s), '#FFB52B', mesh=RBOX)
    for sx in (-1, 1): b.add((x + sx * .075 * s, y + .33 * s, z + .22 * s), (.05 * s, .06 * s, .03 * s), '#171225', mesh=SPH); b.add((x + sx * .16 * s, y + .14 * s, z - .02), (.05 * s, .18 * s, .3 * s), '#2F66C8', mesh=SPH)
    b.add((x, y + .12 * s, z - .24 * s), (.14 * s, .05 * s, .24 * s), '#2F66C8', mesh=RBOX)
def lamp(b, p, h=4.4): b.add((p[0], h / 2, p[2]), (.16, h, .16), '#2B2F48', mesh=CYL); b.add((p[0], h, p[2]), (.5, .5, .5), '#FFE9A8', mesh=SPH, emis=.8, fog=.3); b.add((p[0], .15, p[2]), (.5, .3, .5), '#2B2F48', mesh=CYL)
@lru_cache(maxsize=4)
def phone_img(on=1):
    w, h = 620, 1180; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([6, 6, w - 6, h - 6], 84, fill=(24, 24, 34, 255), outline=(255, 143, 176, 255), width=22); d.rounded_rectangle([40, 44, w - 40, h - 44], 56, fill=(46, 58, 120, 255) if on else (60, 74, 150, 255))
    d.ellipse([w / 2 - 105, 190, w / 2 + 105, 400], fill=(229, 72, 77, 255)); d.text((w / 2, 296), '!', font=ImageFont.truetype(FB, 170), fill=(255, 255, 255, 255), anchor='mm')
    d.text((w / 2, 520), 'SPAM', font=ImageFont.truetype(FB, 140), fill=(255, 255, 255, 255), anchor='mm'); d.text((w / 2, 650), 'CALL', font=ImageFont.truetype(FB, 140), fill=(255, 255, 255, 255), anchor='mm')
    for x, c in ((180, (229, 72, 77, 255)), (w - 180, (60, 190, 92, 255))): d.ellipse([x - 82, 880, x + 82, 1044], fill=c); d.arc([x - 40, 930, x + 40, 1010], 200, 340, fill=(255, 255, 255, 255), width=20)
    return pil2np(im)
@lru_cache(maxsize=2)
def lesson_img():
    w, h = 1100, 820; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([6, 6, w - 6, h - 6], 30, fill=(255, 255, 255, 255), outline=(141, 151, 168, 255), width=22); K_ = (22, 18, 34, 255)
    d.text((w / 2, 130), 'HOW TO WALK', font=_f(d, 'HOW TO WALK', 140, w - 120), fill=(196, 40, 44, 255), anchor='mm')
    for i, (n, t) in enumerate((('1', 'SOCKS ON'), ('2', 'ON YOUR TOES'), ('3', 'SHHH!'))): y = 300 + i * 170; d.ellipse([70, y - 62, 194, y + 62], fill=(78, 141, 245, 255)); d.text((132, y), n, font=ImageFont.truetype(FB, 92), fill=(255, 255, 255, 255), anchor='mm'); d.text((240, y), t, font=_f(d, t, 112, w - 320), fill=K_, anchor='lm')
    return pil2np(im)
def _f(d, t, s, w): return PR._fit(d, t, s, w)
def ears_on(b, hd):
    """the paper mouse ears they stick on Jake"""
    b.addM(hd @ T((0, .52, .0)) @ Sc((.56, .05, .1)), '#5B6479', mesh=RBOX)
    for sx in (-1, 1): b.addM(hd @ T((sx * .27, .68, .0)) @ Rm(rotX(HPI)) @ Sc((.36, .06, .36)), '#9AA3B5', mesh=CYL); b.addM(hd @ T((sx * .27, .68, .02)) @ Rm(rotX(HPI)) @ Sc((.23, .07, .23)), '#FFB3C8', mesh=CYL)
_d1 = story.draw_decal
def _dec2(fr, cam, img, cs):
    if isinstance(img, str) and img == 'sub':
        u, d = cs
        for txt, sz, col, t0_, cy in (('SUB', 130, (255, 255, 255), .0, 250), ('FOR MORE', 104, (255, 214, 64), .1, 385)):
            s_ = pop(u, t0_, .18) * clamp((d - u) / .14)
            if s_ > .05: blit(fr, cv2.resize(story.outro_word(txt, sz, col), None, fx=s_, fy=s_, interpolation=cv2.INTER_LINEAR), 540, cy)
        return
    if isinstance(img, str) and img == 'star':
        p, r_, k = cs; x, y = project(cam, p); pts = np.array([[x + math.cos(j * PI / 4) * r_ * k * (1. if j % 2 == 0 else .16), y + math.sin(j * PI / 4) * r_ * k * (1. if j % 2 == 0 else .16)] for j in range(8)], np.int32)
        if k > .03: cv2.fillPoly(fr, [pts], (255, 255, 255), cv2.LINE_AA)
        return
    return _d1(fr, cam, img, cs)
story.draw_decal = _dec2
# ================================================================== cast
L['rico2'] = dict(skin='#C98F62', hair='#17171C', hs='short', top='#E5283C', top2='#FFFFFF', tpat=None, sleeves='short', pants='#23263A', shoe='#FFFFFF', sole='#E5283C', lod='hi')
L['ricos'] = dict(L['rico2'], shoe='#8FD18A', sole='#8FD18A')
NITE2 = dict(NITE, sun=(.5, .58, .95), amb=.74, sky=(.42, .5, .88), gnd=(.26, .26, .4))
NL = [((-6.6, 4., 5.5), 9., (1.2, .85, .45)), ((6.6, 4., -5.), 9., (1.2, .85, .45)), ((6.6, 4., 9.), 9., (1.2, .85, .45))]
