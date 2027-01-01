"""THINGS from I GOT A STRING (all in props.geos()): balloons b_whale b_star b_heart b_fish b_bone b_rocket b_cloud b_cat b_red b_blu b_yel b_grn b_pnk b_org (origin = the knot, use bal(kind, hand point, T_, seed)); melon; bus (front along -y) + busbal; busstop; ctower (clock tower 26 m, face along -y); pot (soup); jetty (stone pier 5 m wide, 46 m along -y, round end); moon (radius 1, red ribbon, knot at the bottom); seabed; sflip.
line(A, B, r, col) = a straight string, rope(points) = a bent one; water = a sea that is alive: dyn("wave", wavebuf(T_, mood)) then ("wave", JT @ T(0, -100, -5.2) @ RZ(PI) @ S(38), None, 0); moonat(p, r, hand) = the moon on a string; gull2() = a big seagull; bus, clock tower and jetty are drawn by name."""
from geo import *
from people import EZ, clamp, ease, ramp
G_ = {}
def B(n, *f):
    b = Buf(); [g(b) for g in f]; G_[n] = b
I = np.eye(4)
def knot(b, c, z=.0): b.cone(.07, .14, T(0, 0, z - .06), c)
import geo as _g; _lo = _g.SPH; _g.SPH = _g._sph(30, 20)
_SV, _, _, _SF = _g._sph(36, 26)
def _bv():
    V = np.array(_SV, float); t = (1 - V[:, 2]) / 2; r = np.sqrt(np.clip(1 - V[:, 2] ** 2, 0, 1)); z = 1.34 - 1.34 * t; q = np.clip(t, 0, 1); w = .49 * r ** .92 * (1 - .42 * np.clip((q - .45) / .55, 0, 1) ** 1.6); k = w / (r + 1e-9); return np.stack([V[:, 0] * k, V[:, 1] * k, z], 1)
_BV = _bv()
def ball(c, k=1.): return lambda b: (b.mesh(_BV, _SF, I, c, em=.10, low=.25), b.sph((.055, .04, .13), T(-.23, -.35, .96) @ RX(.35), '#FFFFFF', em=.4), knot(b, c))
for n, c in dict(b_red='#E8392E', b_blu='#2F8FE0', b_yel='#FFC928', b_grn='#4DB848', b_pnk='#F27BA6', b_org='#F2862E').items(): B(n, ball(c))
def eyes(b, x, y, z, r=.06, d=(0, -1)): [(b.sph((r * 1.5, r * .9, r * 1.7), T(s * x, y, z), '#FFFFFF', em=.2), b.sph((r * .8, r * .6, r * 1.0), T(s * x, y - r * .75, z), '#15161C')) for s in (-1, 1)]
def whale(b):
    c = '#2F7FD6'; b.sph((.95, 1.35, .82), T(0, .1, .95), c, em=.08, low=.2); b.sph((.80, 1.18, .60), T(0, -.02, .72), '#EAF4FC', em=.08); [b.sph((.16, .42, .50), T(s * 1.02, .1, .72) @ RY(s * .9), c, em=.08) for s in (-1, 1)]
    b.sph((.26, .60, .24), T(0, 1.45, 1.25) @ RX(.5), c, em=.08); [b.sph((.52, .30, .10), T(s * .42, 1.98, 1.62) @ RZ(s * .5) @ RX(.4), c, em=.08) for s in (-1, 1)]; eyes(b, .42, -1.02, 1.12, .10); b.tube([(-.34, -1.17, .80), (-.17, -1.25, .72), (0, -1.27, .70), (.17, -1.25, .72), (.34, -1.17, .80)], .025, '#15161C', 6); [b.cone(.12, .5, T(s * .10, 0, 1.70) @ RY(s * .5), '#BFE9FA') for s in (-1, 1)]; knot(b, c, .10)
B('b_whale', whale)
def star(b):
    n = 10; pr = [((.86 if i % 2 == 0 else .44) * math.sin(i * PI / 5), .82 + (.86 if i % 2 == 0 else .44) * math.cos(i * PI / 5)) for i in range(n)]
    V = [(0, -.30, .82)] + [(x, 0, z) for x, z in pr] + [(0, .30, .82)]; F = [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(11, 1 + (i + 1) % n, 1 + i) for i in range(n)]
    for f in F: q = np.array([V[k] for k in f]); b.raw(q, [nrm(np.cross(q[1] - q[0], q[2] - q[0])) * (1 if (q.mean(0)[1] < 0) == (np.cross(q[1] - q[0], q[2] - q[0])[1] < 0) else -1)] * 3, np.zeros((3, 2)), [(0, 1, 2)], I, '#FFCE2E', em=.22)
    eyes(b, .15, -.27, .92, .055); b.tube([(-.12, -.27, .72), (0, -.29, .67), (.12, -.27, .72)], .02, '#15161C', 6); knot(b, '#FFCE2E', .12)
B('b_star', star)
def heartb(b):
    n, m = 48, 12; V, F = [], []; k = .0445; t = np.linspace(0, 2 * PI, n, endpoint=False); cx = .60 * np.sin(t) ** 3; cz = k * (13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t))
    for sg in (-1, 1):
        o = len(V)
        for j in range(m + 1): a = j / m * PI / 2; r = math.sin(a); V += [(r * x, sg * .27 * math.cos(a), .84 + .06 * (1 - r) + r * z) for x, z in zip(cx, cz)]
        for j in range(m):
            for i in range(n): p, q = o + j * n + i, o + j * n + (i + 1) % n; F += [(p, p + n, q + n), (p, q + n, q)] if sg < 0 else [(p, q + n, p + n), (p, q, q + n)]
    F = np.array(F); V = np.array(V); f = F[0]; b.mesh(V, F if np.cross(V[F[n + 1][1]] - V[F[n + 1][0]], V[F[n + 1][2]] - V[F[n + 1][0]])[1] < 0 else F[:, ::-1], I, '#F0466A', em=.14); b.sph((.05, .03, .10), T(-.30, -.17, 1.12) @ RY(.5), '#FFFFFF', em=.4); knot(b, '#F0466A', .06)
B('b_heart', heartb)
def fishb(b): c = '#F2862E'; b.sph((.26, .72, .48), T(0, -.05, .62), c, em=.1, pt=(1, 0, 0, 0)); [b.sph((.05, .30, .22), T(0, .78, .62 + s * .20) @ RX(s * .7), '#FFD24A', em=.1) for s in (-1, 1)]; b.sph((.05, .34, .18), T(0, 0, 1.12), '#FFD24A', em=.1); [b.sph(.09, T(s * .22, -.46, .72), '#FFFFFF') for s in (-1, 1)]; [b.sph(.05, T(s * .29, -.50, .72), '#15161C') for s in (-1, 1)]; [b.box((.54, .10, .80), T(0, y, .62) @ S(1, 1, .9), '#FFF7E8') for y in ()]; knot(b, c, .14)
B('b_fish', fishb)
B('b_bone', lambda b: b.rbox((.95, .26, .26), T(0, 0, .55), '#FFF7E8', .12, em=.12), *[lambda b, s=s, q=q: b.sph(.21, T(s * .50, 0, .55 + q * .15), '#FFF7E8', em=.12) for s in (-1, 1) for q in (-1, 1)], lambda b: knot(b, '#FFF7E8', .38))
B('b_rocket', lambda b: b.rev([(.001, .1), (.22, .12), (.32, .5), (.32, 1.0), (.20, 1.45), (.001, 1.75)], I, '#F6F1E4', em=.1), lambda b: b.rev([(.21, 1.42), (.001, 1.77)], I, '#E8392E'), *[lambda b, a=a: b.sph((.06, .22, .32), T(.36 * math.cos(a), .36 * math.sin(a), .35) @ RZ(a + PI / 2), '#E8392E') for a in (0, 1.57, 3.14, 4.71)], lambda b: b.sph((.14, .06, .14), T(0, -.30, 1.0), '#5DB6E8'), lambda b: knot(b, '#E8392E'))
B('b_cat', lambda b: b.sph((.52, .42, .46), T(0, 0, .62), '#F27BA6', em=.1), *[lambda b, s=s: b.cone(.18, .34, T(s * .30, 0, .92) @ RY(s * .25), '#F27BA6', em=.1) for s in (-1, 1)], lambda b: eyes(b, .18, -.37, .72, .065), lambda b: b.sph(.05, T(0, -.43, .60), '#7A2F4A'), lambda b: knot(b, '#F27BA6', .14))
B('b_cloud', *[lambda b, x=x, z=z, r=r: b.sph(r, T(x, 0, z), '#FFFFFF', em=.2) for x, z, r in ((-.45, .55, .32), (0, .72, .46), (.45, .55, .34), (0, .45, .36))], lambda b: eyes(b, .16, -.42, .72, .05), lambda b: knot(b, '#DDE8F4', .08))
_g.SPH = _lo; KZ = dict(b_bone=.34, b_star=.08, b_fish=.10, b_cat=.10, b_cloud=.04, b_whale=.06)
KIND = ['b_red', 'b_rocket', 'b_heart', 'b_yel', 'b_fish', 'b_blu', 'b_cat', 'b_grn', 'b_cloud', 'b_pnk', 'b_org']
# --- strings
B('seg', lambda b: b.cyl(1., 1., T(0, 0, .5), '#FFFFFF', em=.35)); B('segr', lambda b: b.cyl(1., 1., T(0, 0, .5), '#F2261C', em=.55))
def line(A, Bp, r=.014, col='seg'):
    A, Bp = np.array(A, float), np.array(Bp, float); d = Bp - A; L = np.linalg.norm(d) + 1e-6; z = d / L; x = nrm(np.cross(z, (0, 1, 0)) if abs(z[1]) < .9 else np.cross(z, (1, 0, 0))); return (col, basis(x, np.cross(z, x), z, A) @ S(r, r, L), None, 0)
def rope(Pn, r=.014, col='seg'): return [line(a, b, r, col) for a, b in zip(Pn, Pn[1:])]
def sagline(A, Bp, sag, n=10, r=.02, col='segr', wig=0., T_=0.):
    A, Bp = np.array(A, float), np.array(Bp, float); return rope([A + (Bp - A) * t - np.array((0, 0, sag * 4 * t * (1 - t))) + wig * np.array((math.sin(t * 9 + T_ * 6), math.cos(t * 7 + T_ * 5), 0)) * math.sin(PI * t) for t in np.linspace(0, 1, n + 1)], r, col)
def bal(kind, h, T_, seed=0, L=1.7, k=1., yaw=0., drift=(0, 0), r=.014, pitch=0.):
    """a balloon on its string from the hand point h; drift = how far it is blown away sideways"""
    h = np.array(h, float); s = math.sin(T_ * 1.7 + seed * 2.1); c = math.cos(T_ * 1.3 + seed); p = h + (.14 * s + drift[0], .10 * c + drift[1], L); M = T(*p) @ RZ(yaw + .25 * s) @ RX(pitch) @ RY(.10 * c); e = (M @ np.array((0, 0, KZ.get(kind, 0.) * k - .04, 1.)))[:3]; q1 = h + (.10 * c, .08 * s, L * .45); return [(kind, M @ S(k))] + rope([h * (1 - t) ** 2 + q1 * 2 * t * (1 - t) + e * t * t for t in np.linspace(0, 1, 7)], r)
# --- things
B('melon', lambda b: b.sph((.30, .26, .26), I, '#4DA83C', em=.05), *[lambda b, a=a: b.sph((.304, .055, .262), RX(a), '#2A6E2A') for a in (0, .8, 1.6, 2.4)])
B('mhalf', lambda b: b.rev([(.001, -.27), (.16, -.22), (.25, -.10), (.28, 0)], I, '#3E9A36', n=20), lambda b: b.cyl(.265, .02, T(0, 0, 0), '#F2414A', em=.1), *[lambda b, i=i: b.sph((.02, .012, .012), T(.15 * math.cos(i), .15 * math.sin(i), .015), '#15161C') for i in range(6)])
def bus(b):
    Y = '#FFC22E'; b.rbox((2.3, 5.8, 1.9), T(0, 0, 1.55), Y, .22); b.rbox((2.1, 1.1, 1.0), T(0, -3.2, 1.05), Y, .16); b.box((2.34, 5.4, .14), T(0, 0, 1.12), '#23283C'); b.box((1.9, .08, .95), T(0, -2.90, 2.05), '#BFE9FA', em=.2); b.rbox((2.36, 5.86, .16), T(0, 0, 2.52), '#FFFDF4', .06)
    for s in (-1, 1): [b.box((.06, .82, .72), T(s * 1.14, -1.95 + 1.02 * i, 1.92), '#BFE9FA', em=.2) for i in range(5)]; [(b.cyl(.44, .26, T(s * 1.0, y, .46) @ RY(PI / 2), '#23283C'), b.cyl(.20, .30, T(s * 1.0, y, .46) @ RY(PI / 2), '#C9D4DE')) for y in (-2.1, 1.8)]; b.sph(.15, T(s * .75, -3.74, 1.05), '#FFF6C8', em=.9)
    b.box((1.5, .06, .3), T(0, -3.77, 1.45), '#23283C'); b.box((2.2, .16, .22), T(0, -3.72, .66), '#C9D4DE'); [b.cyl(.05, .4, T(s * .9, y, 2.75), '#23283C') for s in (-1, 1) for y in (-2.3, 2.3)]
B('bus', bus)
B('busbal', lambda b: b.sph((1.9, 3.3, 1.7), T(0, 0, 1.9), '#E8392E', em=.12, pt=(1, 0, 0, 0)), lambda b: b.sph((1.93, 2.4, 1.05), T(0, 0, 1.9), '#FFF7E8', em=.12), lambda b: b.rbox((.2, 1.1, 1.3), T(0, 3.2, 1.9), '#E8392E', .08), lambda b: b.rbox((1.6, 1.1, .2), T(0, 3.2, 1.9), '#E8392E', .08))
B('busstop', lambda b: b.cyl(.06, 2.7, T(0, 0, 1.35), '#C9D4DE'), lambda b: b.rbox((.86, .08, .60), T(0, -.02, 2.55), '#2F8FE0', .05), lambda b: b.rbox((.46, .05, .22), T(0, -.07, 2.58), '#FFFFFF', .03), *[lambda b, s=s: b.sph(.05, T(s * .14, -.08, 2.44), '#FFFFFF') for s in (-1, 1)], lambda b: b.cyl(.26, .06, T(0, 0, .03), '#A79C90'))
def ctower(b):
    b.box((6, 6, 22), T(0, 0, 9), '#F6E6C4', low=.15); b.box((6.4, 6.4, 1.2), T(0, 0, .6), '#A79C90', pt=(4, 1.2, 3., 0), c2='#7F766E'); [b.box((.5, .5, 22), T(x, y, 9), '#D9A46A') for x in (-3, 3) for y in (-3, 3)]; b.box((7.2, 7.2, .5), T(0, 0, 20.2), '#D9A46A'); b.box((5.6, 5.6, 3.2), T(0, 0, 21.8), '#F6E6C4'); b.box((6.8, 6.8, .4), T(0, 0, 23.4), '#D9A46A'); b.cone(4.6, 6.2, T(0, 0, 23.5) @ RZ(PI / 4), '#3E6E8C'); b.cyl(.08, 3., T(0, 0, 30.5), '#F2C24E'); b.sph(.3, T(0, 0, 29.8), '#F2C24E')
    for a in (0, PI / 2, PI, -PI / 2): M = RZ(a); b.cyl(2.35, .3, M @ T(0, -3.05, 16.5) @ RX(PI / 2), '#8A5A34'); b.cyl(2.05, .4, M @ T(0, -3.05, 16.5) @ RX(PI / 2), '#FFFDF4', em=.25); [b.box((.14, .1, .4), M @ T(0, -3.28, 16.5) @ RY(i * PI / 6) @ T(0, 0, 1.7), '#23283C') for i in range(12)]; [b.box((.8, .1, 1.8), M @ T(x, -3.0, z), '#6FA6C8', pt=(10, x + z, .6, 0), c2='#FFC868') for x in (-1.2, 1.2) for z in (4, 8.5, 12)]
    [b.box((.22, .1, l), M @ T(0, -3.34, 16.5) @ RY(q) @ T(0, 0, l / 2), '#23283C') for M in (RZ(0), RZ(PI / 2)) for q, l in ((.9, 1.1), (-.6, 1.6))]
B('ctower', ctower)
B('pot', lambda b: b.rev([(.01, .15), (.62, .18), (.92, .55), (.95, .95), (.85, 1.15), (.92, 1.20), (.80, 1.22), (.72, 1.1), (.01, 1.05)], I, '#3A4254', n=28), lambda b: b.cyl(.80, .04, T(0, 0, 1.08), '#F2862E', em=.15), *[lambda b, i=i: b.sph(.09, T(.5 * math.cos(i * 1.3), .5 * math.sin(i * 1.3), 1.10), ['#4DB848', '#E8392E', '#FFC928'][i % 3]) for i in range(5)], *[lambda b, a=a: b.cyl(.06, .3, T(.6 * math.cos(a), .6 * math.sin(a), .12), '#23283C') for a in (.5, 2.6, 4.7)])
JL = 46.
def jetty(b):
    b.box((5, JL, 9), T(0, -JL / 2, -4.55), '#D3C6B2', pt=(4, .8, 1.5, 0), c2='#A2947F'); b.cyl(5.2, 9, T(0, -JL - 1.5, -4.53), '#D3C6B2', pt=(2, .8, 1.2, 0), c2='#A2947F'); [b.box((.34, JL - 3, .28), T(s * 2.4, -JL / 2 + 1.5, .10), '#F0E6D4') for s in (-1, 1)]
    for i in range(8):
        for s in (-1, 1): M = T(s * 2.35, -3 - 5.4 * i, 0); (b.cyl(.05, 2.6, M @ T(0, 0, 1.3), '#2C3444'), b.box((.26, .26, .34), M @ T(0, 0, 2.7), '#FFE9B0', pt=(11, 0, 0, 0), c2='#FFD890', em=.35), b.cone(.24, .22, M @ T(0, 0, 2.88), '#2C3444')) if i % 2 == 0 else (b.cyl(.16, .5, M @ T(0, 0, .3), '#3A4254'), b.sph(.2, M @ T(0, 0, .6), '#3A4254'))
    [b.rbox((.5, .4, .34), T(s * (2.7 + .4 * (i % 2)), -2 - 2.3 * i, -4.4) @ RZ(i), '#8F8A84', .1) for i in range(20) for s in (-1, 1)]
B('jetty', jetty)
def moon(b):
    import geo as g; lo = g.SPH; g.SPH = g._sph(56, 36); b.sph(1., I, '#FFF1C9', em=.42); g.SPH = lo; rg = np.random.default_rng(6)
    for i in range(46):
        d = nrm(rg.normal(0, 1, 3)); r = rg.uniform(.05, .20) if i > 7 else rg.uniform(.18, .27)
        if abs(d[0]) < r * .5 + .06 or abs(d[2]) < r * .4 + .05: d[0] += .35 * np.sign(d[0] + 1e-3); d[2] += .3 * np.sign(d[2] + 1e-3); d = nrm(d)
        X = nrm(np.cross(d, (.3, .2, 1))); M = basis(X, np.cross(d, X), d, d * (1 - r * r * .42)); n = 18; b.rev([(r * 1.12, -.02), (r * 1.06, .022), (r * .92, .020), (r * .80, -.0), (.001, -.004)], M, '#FFF6DA', n=n, em=.25); b.rev([(r * .90, .014), (.001, .010)], M @ T(0, 0, .0), '#E2CB95', n=n, em=.22)
    a = np.linspace(0, 2 * PI, 61); R0 = 1.018
    b.strip([(R0 * math.cos(q), -.035, R0 * math.sin(q)) for q in a], [(R0 * math.cos(q), .035, R0 * math.sin(q)) for q in a], '#F2261C', em=.35); b.strip([(-.035, R0 * math.cos(q), R0 * math.sin(q)) for q in a], [(.035, R0 * math.cos(q), R0 * math.sin(q)) for q in a], '#F2261C', em=.35)
    b.sph(.07, T(0, 0, -1.05), '#F2261C', em=.35); [b.sph((.15, .05, .09), T(s * .15, 0, -1.07) @ RY(s * .4), '#F2261C', em=.35) for s in (-1, 1)]
B('moon', moon)
def moonat(p, r, string=None, rs=.03, yaw=.4, tilt=0.):
    """the moon at p (its middle), radius r; string = the hand point it hangs on"""
    p = np.array(p, float); o = []
    if string is not None: h = np.array(string, float); z = nrm(p - h); x = nrm(np.cross((0, 1, 0), z)); M = basis(x, np.cross(z, x), z, p) @ RZ(yaw) @ S(r); o = [line(h, p - z * r * 1.05, rs, 'segr')]
    else: M = T(*p) @ RY(tilt) @ RZ(yaw) @ S(r)
    return [('moon', M, None, 0)] + o
B('seabed', lambda b: b.box((900, 620, .4), T(0, -310, 0), '#E2C48A', pt=(6, 0, 0, 0), c2='#CDA86A')); B('puddle', lambda b: b.cyl(1., .012, I, '#57BFE6', em=.2))
B('dome', lambda b: b.rev([(1., 0), (.92, .30), (.70, .62), (.38, .86), (.001, .95)], I, '#8FDDF2', em=.25))
B('bed_', lambda b: b.sph(.5, I, '#FFFFFF'))
# --- the sea that is alive
PRO = np.array([(1.55, 0.), (1.15, .30), (.80, .60), (.50, .84), (.20, .98), (-.08, 1.0), (-.32, .94), (-.47, .82), (-.50, .70), (-.40, .72), (-.26, .70), (-.14, .58), (-.08, .42), (-.09, .26), (-.17, .10), (-.32, 0.), (-.40, -.10)]); PC = [lin(c) for c in ('#1C6FC0', '#1C6FC0', '#1F7CCC', '#2A90DA', '#7FD6F2', '#FFFFFF', '#FFFFFF', '#FFFFFF', '#E8F8FF', '#8FE0F6', '#5CCBEE', '#46BCE8', '#3AAEE0', '#349FD8', '#2F92D0', '#7FD6F2', '#FFFFFF')]
def wavebuf(T_, mood='angry', look=(0., 0.), w=1.25, blink=0., tongue=0., curl=1., wob=1., n=31):
    """front = -y, height 1, half width w; mood angry | wow | sad | happy (a puppy); look = where the eyes go (-1..1); curl 0 = stands up straight like a listening dog"""
    b = Buf(); m = len(PRO); X = np.linspace(-1, 1, n); G = np.zeros((n, m, 3)); C = np.zeros((n, m, 3)); em = .20
    for i, x in enumerate(X):
        h = (1 - abs(x) ** 3.2) ** .75 * (1 + .05 * wob * math.sin(x * 7 + T_ * 5)); h = max(h, .02)
        for j, (y, z) in enumerate(PRO):
            y2 = y if j < 4 or j > 13 else y * (.25 + .75 * curl) + .22 * (1 - curl); y2 = y2 + .18 * abs(x) ** 2 * (1 if j < 14 else .6); G[i, j] = (x * w, y2 * (.5 + .5 * h) + .015 * wob * math.sin(T_ * 7 + j + x * 5), z * h + .012 * wob * math.sin(T_ * 6 + j * 1.3 + x * 8)); C[i, j] = PC[j]
    b.cloth(G, C.reshape(-1, 3), em=em)
    for i in range(24):
        x = -1 + 2 * (i + .5) / 24; k = int(round((x + 1) / 2 * (n - 1))); p = G[k, 7]; r = (.055 + .025 * math.sin(i * 2.4)) * (1 - abs(x) ** 4) + .02; b.sph(r, T(p[0], p[1] - .01, p[2] - .01 + .015 * math.sin(T_ * 8 + i)), '#FFFFFF', em=.25)
    for i in range(18): x = -1 + 2 * (i + .5) / 18; k = int(round((x + 1) / 2 * (n - 1))); p = G[k, 15]; b.sph((.09, .08, .05 + .02 * math.sin(T_ * 9 + i * 2)), T(p[0], p[1] - .03, .02), '#FFFFFF', em=.25)
    fy = -.17 if curl > .5 else -.08; ez = .52; er = dict(angry=.115, wow=.15, sad=.14, happy=.14)[mood]; pr = dict(angry=.05, wow=.06, sad=.095, happy=.095)[mood]
    for s in (-1, 1):
        ex = s * .27; b.sph((er, .06, er * (1.12 if mood != 'angry' else .95) * (1 - .9 * blink)), T(ex, fy, ez), '#FFFFFF', em=.45); px, pz = look[0] * er * .5, look[1] * er * .5; b.sph((pr, .035, pr * (1 - .9 * blink)), T(ex + px, fy - .045, ez + pz), '#10121C'); b.sph(pr * .33, T(ex + px - pr * .3, fy - .078, ez + pz + pr * .4), '#FFFFFF', em=.8)
        if mood == 'angry': b.rbox((.27, .08, .07), T(ex, fy - .05, ez + .115) @ RY(-s * .42), '#1C5FA8', .03)
        elif mood == 'sad': b.rbox((.17, .05, .035), T(ex, fy - .03, ez + .20) @ RY(s * .45), '#1C5FA8', .015)
        if mood in ('happy', 'sad', 'wow'): b.sph((.10, .06, .20), T(s * .56, fy + .10, .92 + (.05 if mood == 'happy' else -.02)) @ RY(s * (.9 + .15 * math.sin(T_ * 14))), '#5CCBEE', em=em); b.sph((.06, .04, .13), T(s * .575, fy + .05, .92) @ RY(s * (.9 + .15 * math.sin(T_ * 14))), '#FFFFFF', em=.3)
    if mood == 'angry': b.sph((.26, .05, .10), T(0, fy + .02, .30), '#0C2A4E'); [b.cone(.035, .08, T(-.18 + .09 * i, fy - .035, .37) @ RX(PI), '#FFFFFF', em=.4) for i in range(5)]
    elif mood == 'wow': b.sph((.06, .05, .08), T(0, fy + .0, .33), '#0C2A4E')
    elif mood == 'sad': b.tube([(-.08, fy - .04, .31), (0, fy - .05, .34), (.08, fy - .04, .31)], .015, '#10121C', 6)
    else: b.sph((.16, .05, .09), T(0, fy + .01, .34), '#0C2A4E'); b.rbox((.13, .05, .19), T(.02, fy - .055, .25 + .02 * math.sin(T_ * 16)), '#F27B96', .02, em=.15)
    return b
def tailbuf(T_, k=1.):
    """the wagging tail of the happy sea (at its back, +y)"""
    b = Buf(); a = .8 * k * math.sin(T_ * 17); P = [(math.sin(a * t) * .42 * t, 1.0 + .22 * t, .35 + .62 * t) for t in np.linspace(0, 1, 16)]; b.tube(P, .095, '#2A90DA', 14, em=.16); b.sph(.095, T(*P[-1]), '#2A90DA', em=.16); b.sph((.12, .11, .17), T(*P[-1]) @ T(0, 0, .08), '#FFFFFF', em=.3); return b
def geos(): return G_
# --- a big silly seagull: gull2(frame, T_, flap 0..1, look)
B('gb', lambda b: b.sph((.24, .46, .24), I, '#FFFFFF', em=.12, low=.15), lambda b: b.rbox((.26, .34, .06), T(0, .52, .02) @ RX(.1), '#C9D4DE', .02), *[lambda b, s=s: b.box((.04, .05, .22), T(s * .09, .05, -.30), '#F2A23E') for s in (-1, 1)], *[lambda b, s=s: b.box((.12, .16, .03), T(s * .09, 0, -.41), '#F2A23E') for s in (-1, 1)])
B('gh', lambda b: b.sph((.17, .18, .19), T(0, -.02, .10), '#FFFFFF', em=.12), lambda b: b.cone(.065, .30, T(0, -.16, .07) @ RX(PI / 2), '#F2A23E', em=.1), *[lambda b, s=s: (b.sph((.062, .05, .07), T(s * .095, -.13, .16), '#FFFFFF', em=.4), b.sph(.03, T(s * .10, -.175, .165), '#15161C')) for s in (-1, 1)])
B('gw', lambda b: b.raw([(0, -.18, 0), (.62, -.22, .03), (1.25, -.02, 0), (.70, .20, 0), (0, .22, 0)], [(0, 0, 1)] * 5, [(0, 0)] * 5, [(0, 1, 4), (1, 3, 4), (1, 2, 3)], I, '#FFFFFF', em=.12), lambda b: b.raw([(.95, -.13, .02), (1.27, -.02, .02), (.95, .12, .02)], [(0, 0, 1)] * 3, [(0, 0)] * 3, [(0, 1, 2)], I, '#5A6474'))
def gull2(M, T_, flap=1., look=0., nod=0., k=1.): a = flap * .75 * math.sin(T_ * 15); M = M @ S(k); return [('gb', M), ('gh', M @ T(0, -.40, .16) @ RZ(look) @ RX(-nod)), ('gw', M @ T(.16, 0, .08) @ RY(-a - .1)), ('gw', M @ T(-.16, 0, .08) @ S(-1, 1, 1) @ RY(-a - .1))]
