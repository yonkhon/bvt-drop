"""HILLTOWN: one connected town for the fast mode.  street(s) = frame on the main street s metres from the top (0 .. LEN); the harbour channel, the school quay and the sea follow in -y."""
from geo import *
CP = np.array([(0, 30, 50), (0, 8, 47.5), (3, -30, 42), (-9, -72, 34.5), (-5, -112, 26.5), (9, -150, 18.5), (7, -186, 11), (0, -216, 6.2), (0, -240, 5.2), (0, -262, 5.0)], float)
def _cr(n=40):
    out = []
    for i in range(1, len(CP) - 2):
        p0, p1, p2, p3 = CP[i - 1:i + 3]
        for t in np.linspace(0, 1, n, endpoint=False): out.append(.5 * ((2 * p1) + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t ** 2 + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3))
    return np.array(out + [CP[-2]])
_P = _cr(); _L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(_P, axis=0), axis=1))]); LEN = float(_L[-1]); HW = 4.3          # half width of the street
def pt(s): return np.array([np.interp(s, _L, _P[:, k]) for k in range(3)])
def street(s, x=0., flat=False):
    """4x4 frame: local -y = downhill, local x = picture left when you look downhill from behind .. (x right-handed), z = up from the road"""
    p, d = pt(s), pt(min(s + .8, LEN)) - pt(max(s - .8, 0)); d = nrm(d); f = d.copy()
    if flat: f[2] = 0; f = nrm(f)
    y = -f; X = nrm(np.cross(y, (0, 0, 1))); Z = np.cross(X, y); return basis(X, y, Z, p + X * x)
def near(x, y): i = int(np.argmin((_P[:, 0] - x) ** 2 + (_P[:, 1] - y) ** 2)); return i, math.hypot(_P[i, 0] - x, _P[i, 1] - y)
COAST = -243.
PLAZA = T(0, 24, 47.55); LOOK = T(-70, -150, 9.4); PIER = T(-34, COAST - 1.5, 4.95)
def ground(x, y):
    if y < COAST: return -4.
    dp = math.hypot(x, y - 24)
    if dp < 26: g = _ground(x, y); k = min(1., max(0., (dp - 17) / 9)); return 47.45 * (1 - k) + g * k
    dl = math.hypot(x + 70, y + 150)
    if dl < 22: g = _ground(x, y); k = min(1., max(0., (dl - 9) / 13)); return 9.35 * (1 - k) + g * k
    return _ground(x, y)
def _ground(x, y):
    i, d = near(x, y); return _P[i, 2] - .10 - .085 * max(0., d - 13) - .0009 * max(0., d - 13) ** 2 + .5 * math.sin(x * .11) * math.sin(y * .09) * min(1., max(0., d - 12) / 20)
WALL = ['#F2B84B', '#E8694A', '#5DB6C9', '#F4E3C2', '#EE8FA4', '#8CC56A', '#F6F1E4', '#D9743C', '#7FA6E0', '#F0D060']; ROOF_ = ['#B8452F', '#8E3A3A', '#3E5C86', '#C2652E', '#4B6B5A']; DOOR = ['#2F6B66', '#7A2F3A', '#2E4A7A', '#D08A2E', '#5B3A24']; LEAF = ['#5FA83C', '#7CC24A', '#3F8A3A', '#93CF52']
def tree(b, rg, x, y, z, k=1.):
    b.cyl(.22 * k, 2.4 * k, T(x, y, z + 1.1 * k), '#7A5236', low=.3); c = LEAF[int(rg.integers(4))]
    for i in range(5): a = i * 1.257 + rg.uniform(0, 1); q = .75 * k; b.sph(tuple(np.array((1.15, 1.15, .95)) * k * rg.uniform(.75, 1.05)), T(x + q * math.cos(a), y + q * math.sin(a), z + (2.5 + .45 * (i % 2)) * k), c, low=.45)
    b.sph(1.15 * k, T(x, y, z + 3.5 * k), c, low=.35)
def house(b, rg, M, w, d, h, wall, roof, detail=True, deep=7.):
    """front = local -y at y 0, body behind it (+y)"""
    q = lambda x, y, z: M @ T(x, y, z); tm = '#FFF7E8' if wall != '#F6F1E4' else '#6B4630'; st = '#A79C90'
    b.box((w, d, h + deep), q(0, d / 2, (h - deep) / 2), wall, low=.22); b.box((w + .16, d + .16, .9 + deep), q(0, d / 2, .45 - deep / 2 + .0), st, pt=(4, 1.5, 3., 0), c2='#7F766E', low=.2)
    along = rg.uniform() < .5; rh = (d if along else w) * rg.uniform(.42, .60); R = M @ T(0, d / 2, h) @ (RZ(PI / 2) if along else np.eye(4)); rw, rd = (d, w) if along else (w, d)
    b.roof(rw + 1.1, rd + .9, rh, R @ T(0, 0, -.18), roof, pt=(5, 2.2, 2.6, 0), c2='#3A1E1E'); b.roof(rw - .02, rd + .02, rh * (rw / (rw + 1.1)) , R @ T(0, 0, .0), wall)
    b.box((.62, .62, 1.9), q(w * .28, d * .55, h + rh * .72), '#A5553F', pt=(4, 3., 6., 0), c2='#D8C2AA'); b.box((.78, .78, .14), q(w * .28, d * .55, h + rh * .72 + 1.0), st)
    if not detail:
        for i in range(max(1, int(w // 1.9))):
            for j in range(max(1, int(h // 2.6))): x = (i - (max(1, int(w // 1.9)) - 1) / 2) * 1.8; [b.box((.86, .08, 1.1), q(x, y_, 1.7 + 2.5 * j), '#5C86A8', pt=(10, float(rg.uniform(0, 99)), .6, 0), c2='#FFC868') for y_ in (-.02, d + .02)]
        return
    fl = max(1, int((h - .3) // 2.7)); nw = max(2, int(w // 1.9)); dx = int(rg.integers(nw)); shc = DOOR[int(rg.integers(5))]
    if rg.uniform() < .4: [b.box((w + .06, .10, .20), q(0, -.02, 2.95 + 2.7 * j), tm if rg.uniform() < .5 else '#7A5236') for j in range(fl)]; [b.box((.20, .10, h), q(sx * (w / 2 - .08), -.02, h / 2), '#7A5236') for sx in (-1, 1)]
    for j in range(fl):
        for i in range(nw):
            x = (i - (nw - 1) / 2) * (w / nw); z = 1.75 + 2.7 * j
            if j == 0 and i == dx:
                b.box((1.24, .14, 2.36), q(x, -.03, 1.18), tm); b.box((1.0, .12, 2.2), q(x, -.10, 1.12), shc, pt=(3, 4.5, 0, 0), c2='#20242C'); b.sph(.055, q(x + .36, -.20, 1.08), '#F2C24E'); b.box((1.5, .7, .18), q(x, -.35, .05), st)
                if rg.uniform() < .7: a = q(x, -.5, 2.62) @ RX(.42); b.box((1.8, 1.15, .07), a, ['#F6F1E4', '#F2C24E'][int(rg.integers(2))], pt=(3, 3.3, 0, 0), c2='#C8453A'); 
                continue
            b.box((1.12, .12, 1.36), q(x, -.02, z), tm); b.box((.90, .10, 1.14), q(x, -.05, z), '#6FA6C8', pt=(10, float(rg.uniform(0, 99)), .72, 0), c2='#FFC868'); b.box((.06, .06, 1.14), q(x, -.11, z), tm); b.box((.90, .06, .06), q(x, -.11, z + .1), tm); b.box((1.3, .28, .09), q(x, -.12, z - .72), tm)
            if rg.uniform() < .75: [b.box((.42, .07, 1.30), q(x + sx * .80, -.05, z), shc, pt=(3, 9., 0, 0), c2='#20242C') for sx in (-1, 1)]
            if rg.uniform() < .6:
                b.box((1.1, .26, .22), q(x, -.26, z - .60), '#A5553F'); [b.sph(.13, q(x - .44 + .176 * k, -.28 + .05 * (k % 2), z - .42 + .04 * (k % 3)), ['#E83E5A', '#FFFFFF', '#F6C23E', '#5FA83C'][(k * 7 + i) % 4]) for k in range(6)]
def lamp(b, M): b.cyl(.07, 3.4, M @ T(0, 0, 1.7), '#2C3444'); b.cyl(.16, .4, M @ T(0, 0, .2), '#2C3444'); b.cone(.30, .30, M @ T(0, 0, 3.86), '#2C3444'); b.box((.30, .30, .42), M @ T(0, 0, 3.62), '#FFE9B0', pt=(11, 0, 0, 0), c2='#FFD890', em=.3)
def stall(b, M, c, top='#F6F1E4', fish=True, rg=np.random.default_rng(1)):
    b.box((2.6, 1.2, .85), M @ T(0, 0, .43), '#A8703E', pt=(3, 4., 0, 0), c2='#5E3A22', low=.3); b.box((2.7, 1.3, .08), M @ T(0, 0, .90), '#DDE8EE'); [b.cyl(.05, 2.5, M @ T(x, y, 1.25), '#F6F1E4') for x in (-1.25, 1.25) for y in (-.55, .55)]
    b.box((3.0, 1.0, .07), M @ T(0, -.44, 2.55) @ RX(.40), c, pt=(3, 2.6, 0, 0), c2=top); b.box((3.0, 1.0, .07), M @ T(0, .44, 2.55) @ RX(-.40), c, pt=(3, 2.6, 0, 0), c2=top)
    for i in range(9):
        x = -1.1 + .275 * i
        if fish: fishm(b, M @ T(x, .1 * math.sin(i * 5), 1.0) @ RZ(1.4 + .2 * math.sin(i * 3)), ['#7FB2CC', '#E88A6A', '#C9D4DE'][i % 3], .8)
        else: b.sph(.14, M @ T(x, .25 * math.sin(i * 3), 1.05), ['#E84A3E', '#F2B23E', '#8CC24A'][i % 3])
def fishm(b, M, c, k=1.): b.sph((.30 * k, .085 * k, .13 * k), M, c, low=.35); b.raw(np.array([(-.26, 0, 0), (-.46, 0, .15), (-.46, 0, -.15)], np.float32) * k, [(0, 1, 0)] * 3, np.zeros((3, 2)), [(0, 1, 2)], M, c); [b.sph(.028 * k, M @ T(.19 * k, y * .07 * k, .035 * k), '#14161C') for y in (-1, 1)]
def cloud(b, rg, x, y, z, k):
    for i in range(8): a = i / 8 * 2 * PI; b.sph(tuple(k * np.array((1.3, 1., .62)) * rg.uniform(.55, 1.)), T(x + k * 1.7 * math.cos(a) * rg.uniform(.4, 1), y + k * .7 * math.sin(a), z + k * .3 * rg.uniform(-.3, .8)), '#FFFFFF', em=.18, low=.10)
def boat(b, M, hull, sail='#FFF7E8', k=1.):
    b.rev([(.01, -.5), (.55, -.35), (.80, .2), (.86, .35), (.74, .35), (.6, .05), (.01, -.1)], M @ S(k * 1.1, k * 2.4, k * 1.2), hull, n=18, low=.3); b.cyl(.06 * k, 4.4 * k, M @ T(0, 0, 2.2 * k), '#7A5236')
    if sail: b.raw(np.array([(0, .1, .9), (0, 2.0, 1.0), (0, .1, 4.2)], np.float32) * k, [(1, 0, 0)] * 3, [(0, 0), (1, 0), (0, 1)], [(0, 1, 2)], M, sail); b.raw(np.array([(0, -.1, 1.0), (0, -1.5, 1.0), (0, -.1, 3.7)], np.float32) * k, [(1, 0, 0)] * 3, [(0, 0), (1, 0), (0, 1)], [(0, 1, 2)], M, '#E8694A')
SCH = np.array([0., -292., 3.2]); QUAY = T(*SCH)                                                                        # the school quay
def build():
    rg = np.random.default_rng(17); b = Buf(); ss = np.arange(0, LEN + .1, 1.5); Fr = [street(s) for s in ss]
    b.strip([f[:3, 3] - f[:3, 0] * HW for f in Fr], [f[:3, 3] + f[:3, 0] * HW for f in Fr], '#C9BBA4', pt=(2, 1.6, 2.4, 0), c2='#8F8270')
    for sx in (-1, 1):
        a = [f[:3, 3] + sx * f[:3, 0] * HW + f[:3, 2] * .17 for f in Fr]; c = [f[:3, 3] + sx * f[:3, 0] * (HW + 1.7) + f[:3, 2] * .17 for f in Fr]; b.strip(a, c, '#E2D6C2', pt=(2, 1.1, 1.1, 0), c2='#B5A890'); b.strip([p - f[:3, 2] * .2 for p, f in zip(a, Fr)], a, '#A99C88', up=tuple(-sx * Fr[60][:3, 0]))
    # ground: a hill round the street
    gx = np.concatenate([np.linspace(-260, -60, 14), np.linspace(-52, 52, 40), np.linspace(60, 260, 14)]); gy = np.linspace(130, COAST, 96); G = np.array([[(x, y, ground(x, y) - (.4 if near(x, y)[1] < 7 else 0)) for y in gy] for x in gx]); b.cloth(G, '#8CC24E', pt=(6, 0, 0, 0), c2='#6FA83C')
    # first row of houses, both sides, all the way down
    for sx in (-1, 1):
        s = 3.
        while s < LEN - 13:
            w = rg.uniform(5.2, 7.4); m = street(s + w / 2, flat=True); d = rg.uniform(5.5, 7.5); h = rg.choice([5.6, 6.2, 8.3, 8.9]); M = m @ T(sx * (HW + 1.75), 0, .1) @ RZ(-PI / 2 if sx > 0 else PI / 2)
            if not (sx > 0 and 122 < s < 140): house(b, rg, M, w - .15, d, h, WALL[int(rg.integers(10))], ROOF_[int(rg.integers(5))])
            s += w
    # rows behind: simple, stepping away
    for sx in (-1, 1):
        for row, off in enumerate((17, 29, 42)):
            s = rg.uniform(0, 5)
            while s < LEN - 8:
                w = rg.uniform(5.5, 8.5); f = street(s, flat=True); p = f[:3, 3] + sx * f[:3, 0] * (off + rg.uniform(-1.5, 1.5)); z = ground(p[0], p[1])
                if rg.uniform() < (.86, .66, .45)[row] and p[1] > COAST + 6: house(b, rg, T(p[0], p[1], z) @ RZ(math.atan2(-f[0, 1], f[1, 1]) + (-PI / 2 if sx > 0 else PI / 2)), w - .8, rg.uniform(5, 7), rg.choice([4.6, 6.0, 7.6]), WALL[int(rg.integers(10))], ROOF_[int(rg.integers(5))], False)
                elif p[1] > COAST + 6: tree(b, rg, p[0], p[1], z, rg.uniform(1., 1.6))
                s += w + rg.uniform(.5, 3)
    for i in range(170):
        x = rg.choice([-1, 1]) * rg.uniform(48, 190); y = rg.uniform(COAST + 8, 120); k = rg.uniform(1.2, 2.4)
        if not (-86 < x < -54 and y < -132): tree(b, rg, x, y, ground(x, y), k)
    for i in range(int(LEN // 13)): sx = 1 if i % 2 else -1; lamp(b, street(8 + 13 * i, sx * (HW + .45), True) @ T(0, 0, .15))
    for i in range(int(LEN // 9)):                                                                     # small things on the pavement
        sx = rg.choice([-1, 1]); M = street(5 + 9 * i, sx * (HW + 1.1), True) @ T(0, 0, .17); k = i % 4
        if k == 0: b.rev([(.01, 0), (.30, 0), (.38, .42), (.30, .85), (.01, .85)], M, '#A8703E', low=.3); [b.cyl(.375, .06, M @ T(0, 0, z), '#3A4254') for z in (.2, .65)]
        if k == 1: b.rev([(.01, 0), (.26, 0), (.36, .5), (.30, .5), (.01, .42)], M, '#C2653E', low=.2); [b.sph(.26, M @ T(.16 * math.cos(q), .16 * math.sin(q), .75 + .1 * (q % 2)), LEAF[int(q) % 4], low=.3) for q in range(5)]
        if k == 2: [b.box((.62, .52, .46), M @ T(0, .0, .23 + .47 * q) @ RZ(.25 * q), '#C69A62', pt=(3, 6., 0, 0), c2='#7A5236') for q in range(2)]
        if k == 3: b.box((.5, 1.5, .07), M @ T(0, 0, .48), '#7A5236'); [b.box((.44, .08, .46), M @ T(0, y, .23), '#2C3444') for y in (-.6, .6)]
    for i, s in enumerate((14, 34, 58, 82, 112, 150, 196, 214)):                                        # flags over the street
        f = street(s, flat=True); A, B_ = (f @ T(-HW - 1.7, 0, 5.6))[:3, 3], (f @ T(HW + 1.7, 3, 5.9))[:3, 3]; L = [A + (B_ - A) * t - np.array((0, 0, 1.3 * 4 * t * (1 - t))) for t in np.linspace(0, 1, 19)]; b.tube(L, .018, '#F6F1E4', 5)
        for j, p in enumerate(L[1:-1]): e = nrm(L[j + 2] - L[j]); b.raw([p - e * .24, p + e * .24, p - np.array((0, 0, .52))], [f[:3, 1]] * 3, np.zeros((3, 2)), [(0, 1, 2)], np.eye(4), ['#E84A3E', '#F6C23E', '#3E8AC8', '#6FBF4A', '#F6F1E4'][(i + j) % 5])
    # market place at s 122-142: stalls left and right
    for s, x, r, c in ((122, 3.5, .1, '#3E8AC8'), (127, 3.6, -.1, '#E84A3E'), (133, 3.5, .05, '#6FBF4A'), (139, 3.6, 0, '#F2B23E'), (121, -3.6, 0, '#F2B23E'), (128, -3.5, .1, '#E84A3E'), (138, -3.6, -.1, '#3E8AC8')): stall(b, street(s, x, True) @ T(0, 0, .02) @ RZ(PI / 2 + r), c, fish=s % 2 == 0 or s == 133, rg=rg)
    # the quay on this side, channel, school quay, sea
    for y, z0, dd, w in ((COAST + 5, 5.05, 14, 320), (SCH[1] - 14, SCH[2], 62, 74)): b.box((w, dd, 14), T(0, y, z0 - 7), '#D3C6B2', pt=(4, .8, 1.5, 0), c2='#A2947F'); b.box((w + .6, .8, .4), T(0, y + dd / 2 * (1 if y < -260 else -1), z0 + .05), '#F0E6D4')
    for x in range(-24, 25, 6):
        if abs(x) > 4: b.cyl(.22, .7, T(x, COAST - 1.4, 5.5), '#3A4254'); b.sph(.27, T(x, COAST - 1.4, 5.9), '#3A4254')
    b.box((2400, 1500, 1), T(0, COAST - 746, -.5), '#2AA3CF', pt=(7, .0, 0, 0), c2='#7FD6EA'); b.box((2400, 700, 1), T(0, 330, -3), '#8CC24E', pt=(6, 0, 0, 0), c2='#6FA83C')
    for x, y, r, h, k in ((-46, -258, .4, '#C8453A', 1.), (28, -256, 1.2, '#3E8AC8', .9), (12, -262, .2, '#F2B23E', .7), (-16, -266, 2.0, '#6FBF4A', .8), (70, -300, .9, '#C8453A', 1.5), (-90, -330, .3, '#F6F1E4', 1.7), (120, -380, 1.9, '#3E8AC8', 1.8), (-60, -420, .7, '#F2B23E', 1.6), (40, -470, 1.3, '#E8694A', 1.8)): boat(b, T(x, y, .2) @ RZ(r), h, k=k)
    b.cyl(9, 5, T(96, -360, .5), '#A79C90', low=.4); b.rev([(.01, 0), (3.2, 0), (2.2, 15), (.01, 15)], T(96, -360, 3), '#F6F1E4', n=22); [b.rev([(3.24 - .067 * z, z), (3.24 - .067 * (z + 2.4), z + 2.4)], T(96, -360, 3), '#D8483E', n=22) for z in (2.4, 7.2, 12.)]; b.cyl(1.7, 2.2, T(96, -360, 19.2), '#FFE9B0', pt=(11, 0, 0, 0), c2='#FFE9B0', em=.3); b.cone(2.4, 2., T(96, -360, 20.3), '#D8483E')
    for x, y, r, h, c in ((-330, 210, 170, 95, '#7FB48A'), (-150, 330, 200, 130, '#8FBFA6'), (120, 340, 190, 110, '#7FB48A'), (330, 190, 180, 100, '#8FBFA6'), (-420, -60, 160, 70, '#9CC7B4'), (430, -80, 170, 80, '#9CC7B4'), (-340, -520, 120, 46, '#8FBFB4'), (300, -640, 150, 60, '#8FBFB4')): b.cone(r, h, T(x, y, -6), c); b.cone(r * .28, h * .285, T(x, y, -6 + h * .722), '#F4FAFF')
    for i in range(26): a = rg.uniform(0, 2 * PI); r = rg.uniform(190, 520); cloud(b, rg, r * math.cos(a), -140 + r * math.sin(a), rg.uniform(78, 150), rg.uniform(9, 20))
    # the school
    w, d, h = 22., 12., 8.; M = T(*SCH) @ RZ(PI); b.box((w, d, h), M @ T(0, d / 2, h / 2), '#E8694A', pt=(4, 1.6, 4., 0), c2='#F0CDB4', low=.15); b.box((w + .4, d + .4, .8), M @ T(0, d / 2, .4), '#EFE3CC'); b.roof(d + 1.4, w + 1.2, 4.6, M @ T(0, d / 2, h - .1) @ RZ(PI / 2), '#3E5C86', pt=(5, 1.8, 2.2, 0), c2='#22344E')
    for i in range(6):
        x = -8.8 + 3.52 * i
        for z in (2.3, 5.8):
            if abs(x) < 2.5 and z < 3: continue
            b.box((1.9, .16, 2.3), M @ T(x, -.02, z), '#FFF7E8'); b.box((1.6, .14, 2.0), M @ T(x, -.06, z), '#6FA6C8', pt=(10, x * 3 + z, .5, 0), c2='#FFC868'); b.box((.08, .1, 2.0), M @ T(x, -.12, z), '#FFF7E8'); b.box((1.6, .1, .08), M @ T(x, -.12, z), '#FFF7E8')
    b.box((4.4, .3, 4.2), M @ T(0, -.05, 2.1), '#FFF7E8'); [b.box((1.85, .2, 3.6), M @ T(x, -.2, 1.8), '#2F6B66', pt=(3, 3., 0, 0), c2='#17302E') for x in (-.95, .95)]; b.box((3.0, 3.0, 5.4), M @ T(0, 1.2, h + 2.2), '#FFF7E8'); b.cone(2.6, 3.6, M @ T(0, 1.2, h + 4.8), '#3E5C86'); b.cyl(1.05, .2, M @ T(0, -.38, h + 3.1) @ RX(PI / 2), '#FFFFFF'); b.box((.1, .1, .8), M @ T(0, -.52, h + 3.4), '#22262E'); b.box((.6, .1, .1), M @ T(.25, -.52, h + 3.1), '#22262E')
    for x in (-14, -11, 12, 15): tree(b, rg, x, SCH[1] + 6, SCH[2], 1.3)
    extras(b, rg)
    # the plank ramp at the end of the street
    f = street(LEN - 16, flat=True); R = f @ T(0, -4, 0) @ RX(-RAMP); b.box((3.4, 9.2, .16), f @ T(0, -3.9, 1.35) @ RX(-RAMP), '#C69A62', pt=(3, 2.4, 0, 0), c2='#7A5236')
    for y, z in ((-7.6, 1.2), (-5.2, .8)): [b.rev([(.01, 0), (.36, 0), (.45, z), (.36, 2 * z), (.01, 2 * z)], f @ T(x, y, 0), '#A8703E', low=.3) for x in (-1.1, 1.1)]
    return b
def extras(b, rg):
    # PLAZA: round square with a fountain at the top of the street (local origin = the fountain, street leaves at -y)
    P = PLAZA; b.cyl(17, .6, P @ T(0, 0, -.32), '#D8CBB4', pt=(2, 1.2, 1.6, 0), c2='#A2947F'); b.rev([(.01, 0), (3.2, 0), (3.3, .55), (2.95, .60), (2.9, .30), (.01, .30)], P, '#E2D6C2', n=32); b.cyl(2.9, .04, P @ T(0, 0, .46), '#4FBEE0', pt=(7, 0, 0, 0), c2='#CFF2FA'); b.rev([(.5, .2), (.28, .9), (.24, 1.6), (1.25, 1.9), (1.32, 2.05), (1.1, 2.05), (.2, 1.95), (.16, 2.7), (.42, 2.9), (.01, 3.0)], P, '#EFE3CC', n=24)
    for i in (0, 1, 2, 5, 6, 7): a = i * PI / 4 + .39; M = P @ RZ(a) @ T(0, 9.5, 0); (b.box((2.0, .55, .10), M @ T(0, 0, .50), '#A8703E'), b.box((2.0, .08, .50), M @ T(0, .28, .85), '#A8703E'), [b.box((.10, .5, .5), M @ T(x, 0, .25), '#2C3444') for x in (-.8, .8)]) if i % 2 else (b.rev([(.01, 0), (1.0, 0), (1.1, .5), (.9, .5), (.01, .4)], M, '#C2653E', n=16), tree(b, rg, *(M @ np.array((0, 0, .2, 1)))[:3], 1.15))
    for i in range(10):
        a = -PI / 2 + PI * (i + .5) / 10 + (PI / 2); M = P @ RZ(a - PI / 2 + PI / 2) @ T(0, 0, 0); a2 = PI * (i + .5) / 10; M = P @ T(17.4 * math.cos(a2), 17.4 * math.sin(a2), 0) @ RZ(a2 - PI / 2); house(b, rg, M, 5.2, 6.2, float(rg.choice([6.2, 8.3, 8.9])), WALL[int(rg.integers(10))], ROOF_[int(rg.integers(5))])
    for a in (.5, 1.57, 2.64, 3.9, 5.5): lamp(b, P @ RZ(a - PI / 2) @ T(0, 13.2, 0))
    # LOOK: a bench under one big tree, a fence, the sea far below (sit looking at -y)
    M = LOOK; tree(b, rg, *(M @ np.array((3.2, 2.2, 0, 1)))[:3], 2.3); b.box((2.0, .55, .10), M @ T(0, 0, .50), '#A8703E'); b.box((2.0, .08, .50), M @ T(0, .28, .85), '#A8703E'); [b.box((.10, .5, .5), M @ T(x, 0, .25), '#2C3444') for x in (-.8, .8)]; [b.box((.14, .14, 1.1), M @ T(x, -4.2, .5), '#8A5E3C') for x in range(-9, 10, 2)]; [b.box((18.4, .08, .14), M @ T(0, -4.2, z), '#A8703E') for z in (.45, .90)]; lamp(b, M @ T(-2.4, .4, 0))
    for i in range(140): x, y = rg.uniform(-11, 11), rg.uniform(-9, 9); p = (M @ np.array((x, y, 0, 1)))[:3]; z = ground(p[0], p[1]); b.sph(.09, T(p[0], p[1], z + .22), ['#F6C23E', '#FFFFFF', '#EE6F8E', '#8FA8F0'][i % 4]); b.cyl(.015, .22, T(p[0], p[1], z + .11), '#4F8A38')
    # PIER: planks out over the water, 34 m along -y
    M = PIER; b.box((3.2, 34, .16), M @ T(0, -17, 0) @ RZ(0), '#B07A48', pt=(12, 7., .35, 0), c2='#7A5236'); [b.cyl(.16, 6, M @ T(x, -2 - 6 * i, -2.4), '#6B4630') for x in (-1.5, 1.5) for i in range(6)]; [b.cyl(.10, 1.1, M @ T(x, -2 - 6 * i, .5), '#6B4630') for x in (-1.5, 1.5) for i in range(6)]; [b.box((.06, 30, .06), M @ T(x, -17, .95), '#D8C8A8') for x in (-1.5, 1.5)]; lamp(b, M @ T(1.1, -32.6, .05))
    # ROOF: a flat roof high over the houses (origin = middle of the floor, wall round it, 9 x 9 m)
    z = ground(24, -118); M = T(24, -118, z + 13.); b.box((9.4, 9.4, 20), M @ T(0, 0, -10.05), '#EE8FA4', low=.2); b.box((9.4, 9.4, .1), M @ T(0, 0, .0), '#C8755A', pt=(8, 1., 0, 0), c2='#B8654C'); [(b.box((9.6, .3, .9), M @ T(0, y, .45), '#F6F1E4'), b.box((.3, 9.6, .9), M @ T(y, 0, .45), '#F6F1E4')) for y in (-4.65, 4.65)]; b.box((2.2, 2.2, 2.5), M @ T(-3.2, 3.2, 1.25), '#F6F1E4', low=.2); b.box((1.0, .1, 2.0), M @ T(-3.2, 2.06, 1.0), '#2F6B66'); b.roof(2.8, 2.8, .8, M @ T(-3.2, 3.2, 2.5), '#B8452F', pt=(5, 2.2, 2.6, 0), c2='#3A1E1E'); b.cyl(.9, 1.5, M @ T(3.2, 3.0, 1.9), '#8A5A3A', pt=(3, 3.2, 0, 0), c2='#5A3A24'); b.cone(1.1, .7, M @ T(3.2, 3.0, 2.65), '#B8452F'); [b.cyl(.06, 1.3, M @ T(3.2 + x, 3.0 + y, .65), '#3A4254') for x in (-.6, .6) for y in (-.6, .6)]
    for j in range(2):
        for i in range(3): b.box((.9, .12, 1.2), M @ T(-2.6 + 2.6 * i, -4.72, -2.2 - 3 * j), '#6FA6C8', pt=(10, i * 7 + j * 3, .7, 0), c2='#FFC868')
def roof_frame(): return T(24, -118, ground(24, -118) + 13.05)
def hill(): return [('town', np.eye(4))]
RAMP = .30
