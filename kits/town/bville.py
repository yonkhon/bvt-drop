"""BLOCKVILLE, a whole town that stands in one place (metres, z up).  town() builds it once; places: SQUARE (0,0) with the big tree, HALL at the north, bakery + cafe west, shops east, HOUSES along the south street (x -7..7, y -20..-90), hill with the tower north-east"""
from base import *
import mats as MT
R_ = np.random.default_rng
def rot(r): return RZ(r[2]) @ RY(r[1]) @ RX(r[0])
_c = np.array([(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], float)
def _cham():
    V, ix = [], {}
    for c in _c.astype(int):
        for ax in range(3): ix[(*c, ax)] = len(V); V.append((*c, ax))
    Q, T_ = [], []
    for ax in range(3):
        a, b = (ax + 1) % 3, (ax + 2) % 3
        for s in (-1, 1):
            f = []
            for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1)): c = [0, 0, 0]; c[ax] = s; c[a] = u; c[b] = v; f.append(ix[(*c, ax)])
            Q.append(f if s > 0 else f[::-1])
        for u in (-1, 1):
            for v in (-1, 1):                                                              # the edge along ax between faces a and b
                c0, c1 = [0, 0, 0], [0, 0, 0]; c0[ax] = -1; c1[ax] = 1
                for c in (c0, c1): c[a] = u; c[b] = v
                f = [ix[(*c0, a)], ix[(*c0, b)], ix[(*c1, b)], ix[(*c1, a)]]; Q.append(f if u * v > 0 else f[::-1])
    for c in _c.astype(int): f = [ix[(*c, 0)], ix[(*c, 1)], ix[(*c, 2)]]; T_.append(f if c.prod() > 0 else f[::-1])
    return np.array(V), np.array(Q), np.array(T_)
CV, CQ, CT = _cham()
class Bag:
    def __init__(s): s.d = {}
    def raw(s, m, V, Q=None, T_=None, M=None, sm=False):
        V = np.asarray(V, float); V = V if M is None else (np.c_[V, np.ones(len(V))] @ np.asarray(M).T)[:, :3]; e = s.d.setdefault((id(m), sm), dict(m=m, V=[], Q=[], T=[], n=0, sm=sm)); e['V'].append(V)
        if Q is not None and len(Q): e['Q'].append(np.asarray(Q, int) + e['n'])
        if T_ is not None and len(T_): e['T'].append(np.asarray(T_, int) + e['n'])
        e['n'] += len(V); return s
    def boxes(s, m, C, S_, b=.012, R=None, M=None):
        """many boxes at once: C centres (n,3), S_ sizes (n,3) or (3,), R (n,3) small turns"""
        C = np.atleast_2d(np.asarray(C, float)); n = len(C); S_ = np.broadcast_to(np.asarray(S_, float), (n, 3)); h = S_ / 2; b = np.minimum(b, h.min(1) * .9)[:, None, None] if np.ndim(b) == 0 else np.asarray(b)[:, None, None]; P = CV[None, :, :3] * (h[:, None] - b * (1 - np.eye(3)[CV[:, 3]])[None])
        if R is not None:
            R = np.broadcast_to(np.asarray(R, float), (n, 3)); cx, cy, cz = np.cos(R).T; sx, sy, sz = np.sin(R).T; Mx = np.stack([np.stack([cz * cy, cz * sy * sx - sz * cx, cz * sy * cx + sz * sx], -1), np.stack([sz * cy, sz * sy * sx + cz * cx, sz * sy * cx - cz * sx], -1), np.stack([-sy, cy * sx, cy * cx], -1)], 1); P = np.einsum('nij,nkj->nki', Mx, P)
        P = P + C[:, None]; o = np.arange(n)[:, None, None] * 24; return s.raw(m, P.reshape(-1, 3), (CQ[None] + o).reshape(-1, 4), (CT[None] + o).reshape(-1, 3), M)
    def box(s, m, c, z, b=.012, r=(0, 0, 0), M=None): return s.boxes(m, [c], [z], b, [r], M)
    def tube(s, m, P, r, n=10, M=None, cap=True, sm=True):
        P = np.asarray(P, float); k = len(P); r = np.broadcast_to(r, k); D = np.gradient(P, axis=0); D /= np.linalg.norm(D, axis=1, keepdims=True) + 1e-9; up = np.array([0, 0, 1.]) if abs(D[0, 2]) < .9 else np.array([1., 0, 0]); V = []; u = np.cross(D[0], up); u /= np.linalg.norm(u)
        for i in range(k): u = u - D[i] * (u @ D[i]); u /= np.linalg.norm(u); w = np.cross(D[i], u); a = np.arange(n) / n * 2 * PI; V.append(P[i] + r[i] * (np.cos(a)[:, None] * u + np.sin(a)[:, None] * w))
        Q = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)]; V = np.concatenate(V); T_ = None
        if cap: V = np.r_[V, P[:1], P[-1:]]; a, b = k * n, k * n + 1; T_ = [(a, (i + 1) % n, i) for i in range(n)] + [(b, (k - 1) * n + i, (k - 1) * n + (i + 1) % n) for i in range(n)]
        return s.raw(m, V, Q, T_, M, sm)
    def rev(s, m, pr, n=20, M=None, sm=True):
        """turned on a lathe: profile (r, z) from the bottom to the top"""
        a = np.arange(n) / n * 2 * PI; V = np.concatenate([np.c_[r * np.cos(a), r * np.sin(a), np.full(n, z)] for r, z in pr]); Q = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(pr) - 1) for i in range(n)]; return s.raw(m, V, Q, None, M, sm)
    def add(s, o, M=None):
        for e in o.d.values(): s.raw(e['m'], np.concatenate(e['V']), np.concatenate(e['Q']) if e['Q'] else None, np.concatenate(e['T']) if e['T'] else None, M, e['sm'])
        return s
    def mesh(s, name):
        V, L, N, MI, SM, ms, n = [], [], [], [], [], [], 0
        for e in s.d.values():
            if e['m'] not in ms: ms.append(e['m'])
            k = ms.index(e['m']); V.append(np.concatenate(e['V']))
            for q, c in ((e['Q'], 4), (e['T'], 3)):
                if q: q = np.concatenate(q) + n; L.append(q.ravel()); N.append(np.full(len(q), c)); MI.append(np.full(len(q), k)); SM.append(np.full(len(q), e['sm']))
            n += e['n']
        V, L, N = np.concatenate(V).astype(np.float32), np.concatenate(L).astype(np.int32), np.concatenate(N); me = bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(len(L)); me.loops.foreach_set('vertex_index', L); me.polygons.add(len(N)); me.polygons.foreach_set('loop_start', np.concatenate([[0], np.cumsum(N)[:-1]]).astype(np.int32))
        try: me.polygons.foreach_set('loop_total', N.astype(np.int32))
        except Exception: pass
        [me.materials.append(m) for m in ms]; me.polygons.foreach_set('material_index', np.concatenate(MI).astype(np.int32)); me.polygons.foreach_set('use_smooth', np.concatenate(SM)); me.update(calc_edges=True); return me
    def put(s, name, M=None, c='town'): return obj(name, s.mesh(name), None, c, M)
def inst(me, name, M, c='town'): o = obj(name, me, None, c, M); return o
_FONT = None
def words(txt, size, m, depth=.03, bev=.006, M=None, c='town', al='CENTER', name=None):
    """real 3D letters, standing up (reads from the front, -y)"""
    global _FONT; cu = bpy.data.curves.new(name or 'w_' + txt, 'FONT'); cu.body = txt; cu.size = size; cu.extrude = depth; cu.bevel_depth = bev; cu.bevel_resolution = 1; cu.align_x = al; cu.align_y = 'CENTER'; f = HERE + '/fk/InterDisplay-Black.otf'; cu.font = bpy.data.fonts.load(f, check_existing=True); cu.materials.append(m); o = bpy.data.objects.new(cu.name, cu); coll(c).objects.link(o); o.matrix_world = Matrix(((np.eye(4) if M is None else M) @ RX(PI / 2)).tolist()); return o
# ---------------------------------------------------------------- building parts, all in the frame of a wall: x along it, z up, outside = -y
def wall(B, m, w, h, holes=(), M=np.eye(4), t=.24, top=None):
    """wall 0..w x 0..h with real holes (x, z, w, h)"""
    X = sorted({0, w, *[v for x, z, a, b in holes for v in (x, x + a)]}); Z = sorted({0, h, *[v for x, z, a, b in holes for v in (z, z + b)]}); V, Q = [], []
    for i in range(len(X) - 1):
        for j in range(len(Z) - 1):
            cx, cz = (X[i] + X[i + 1]) / 2, (Z[j] + Z[j + 1]) / 2
            if any(x < cx < x + a and z < cz < z + b for x, z, a, b in holes): continue
            k = len(V); V += [(X[i], 0, Z[j]), (X[i + 1], 0, Z[j]), (X[i + 1], 0, Z[j + 1]), (X[i], 0, Z[j + 1])]; Q.append((k, k + 1, k + 2, k + 3))
    for x, z, a, b in holes:
        for p, q in (((x, z), (x, z + b)), ((x + a, z + b), (x + a, z)), ((x + a, z), (x, z)), ((x, z + b), (x + a, z + b))): k = len(V); V += [(p[0], 0, p[1]), (q[0], 0, q[1]), (q[0], t, q[1]), (p[0], t, p[1])]; Q.append((k, k + 1, k + 2, k + 3))
    B.raw(m, V, Q, None, M)
    if top: B.raw(m, [(0, 0, h), (w, 0, h), (w / 2, 0, h + top)], None, [(0, 1, 2)], M)
def curtain(B, m, x0, x1, z0, z1, y, M, n=26, a=.035): X = np.linspace(x0, x1, n); f = y + a * np.sin(np.linspace(0, 1, n) * (x1 - x0) * 38); V = np.r_[np.c_[X, f, np.full(n, z0)], np.c_[X, f * .7 + y * .3, np.full(n, z1)]]; B.raw(m, V, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], None, M, True)
def window(B, x, z, w, h, M, fr, r, cur=None, shut=None, box=None, nx=2, nz=2, sill=True):
    f = .075; g = lambda *c: B.boxes(fr, *c, .008, None, M); g([(x + w / 2, .10, z + f / 2), (x + w / 2, .10, z + h - f / 2)], (w, .09, f)); g([(x + f / 2, .10, z + h / 2), (x + w - f / 2, .10, z + h / 2)], (f, .09, h - 2 * f))
    if nx > 1: g([(x + w * i / nx, .105, z + h / 2) for i in range(1, nx)], (.045, .055, h - 2 * f))
    if nz > 1: g([(x + w / 2, .107, z + h * i / nz) for i in range(1, nz)], (w - 2 * f, .045, .04))
    B.raw(MT.glass(), [(x, .11, z), (x + w, .11, z), (x + w, .11, z + h), (x, .11, z + h)], [(0, 1, 2, 3)], None, M); c = ('#E8C48C', '#D9A87A', '#C9B79A', '#8FA3A0')[int(r.integers(4))]; B.box(MT.room(c), (x + w / 2, 1.0, z + h / 2), (w + .5, .04, h + .6), M=M)
    if cur: curtain(B, cur, x + .02, x + w * .27, z, z + h, .21, M); curtain(B, cur, x + w * .73, x + w - .02, z, z + h, .21, M)
    if sill: B.box(MT.stone('#C9C0AE'), (x + w / 2, -.04, z - .045), (w + .22, .26, .09), .015, M=M)
    if shut:
        for sx in (x - .06 - w * .22, x + w + .06 + w * .22):
            q = w * .44; B.boxes(shut, [(sx - q / 2 + .035, -.035, z + h / 2), (sx + q / 2 - .035, -.035, z + h / 2)], (.07, .05, h), .008, None, M); B.boxes(shut, [(sx, -.035, z + .04), (sx, -.035, z + h - .04), (sx, -.035, z + h / 2)], (q, .05, .08), .008, None, M); k = int(h / .085); B.boxes(shut, np.c_[np.full(k, sx), np.full(k, -.03), z + .06 + (np.arange(k) + .5) * (h - .12) / k], (q - .1, .012, .085), .003, (-.6, 0, 0), M)
    if box: flowers(B, x + w / 2, z - .02, w, r, M)
FL = ['#E2483D', '#F2B632', '#F58FB0', '#F6F2E6', '#9B62C4']
def leaves(B, m, P, r, s=.13, up=.4, out=None, sq=1.):
    """folded leaves at the points P (n,3)"""
    n = len(P); N = r.normal(size=(n, 3)) + (0, 0, up); N += 0 if out is None else out * 1.1; N /= np.linalg.norm(N, axis=1, keepdims=True); A = np.cross(N, r.normal(size=(n, 3))); A /= np.linalg.norm(A, axis=1, keepdims=True); C = np.cross(N, A); k = s * r.uniform(.65, 1.3, (n, 1)); w = .42 * sq; V = np.stack([P, P + k * (.5 * A + w * C + .18 * N), P + k * 1.05 * A - .08 * k * N, P + k * (.5 * A - w * C + .18 * N)], 1).reshape(-1, 3); o = np.arange(n)[:, None] * 4; B.raw(m, V, None, np.r_[o + [0, 2, 1], o + [0, 3, 2]].reshape(-1, 3))
def flowers(B, x, z, w, r, M):
    B.box(MT.wood('#6B4A2E', ax=0), (x, -.17, z), (w + .1, .22, .20), .012, M=M); b = Bag(); n = int(w * 90); P = np.c_[r.uniform(-w / 2, w / 2, n), r.uniform(-.09, .09, n), r.gamma(3, .035, n)]; leaves(b, MT.leaf('#4F7A33'), P, r, .10); f = FL[int(r.integers(5))]; q = P[::4] + (0, -.02, .06)
    for k in range(5): a = k / 5 * 2 * PI; leaves(b, MT.leaf(f, tr=.3), q + (.02 * math.cos(a), .02 * math.sin(a), .03), r, .065, 1.4)
    B.add(b, M @ T(x, -.17, z + .08))
def door(B, x, z, w, h, M, c, r, glassy=False):
    fr = MT.wood('#8A6A48', '#EFE8D8'); B.boxes(fr, [(x - .05, .03, z + h / 2), (x + w + .05, .03, z + h / 2)], (.12, .16, h + .02), .01, None, M); B.box(fr, (x + w / 2, .02, z + h + .07), (w + .36, .2, .15), .015, M=M); m = MT.wood('#7A5230', c); y = .13; B.box(m, (x + w / 2, y, z + h / 2), (w, .06, h), .008, M=M)
    for (a, b, u, v) in ([(.14, .10, .32, .30), (.54, .10, .32, .30)] + ([] if glassy else [(.14, .47, .32, .42), (.54, .47, .32, .42)])): cx, cz, ww, hh = x + (a + u / 2) * w, z + (b + v / 2) * h, u * w, v * h; B.boxes(m, [(cx - ww / 2, y - .035, cz), (cx + ww / 2, y - .035, cz)], (.035, .03, hh), .01, None, M); B.boxes(m, [(cx, y - .035, cz - hh / 2), (cx, y - .035, cz + hh / 2)], (ww, .03, .035), .01, None, M); B.box(m, (cx, y - .035, cz), (ww * .72, .02, hh * .82), .009, M=M)
    if glassy: B.box(MT.glass(), (x + w / 2, y - .035, z + h * .68), (w * .72, .01, h * .42), M=M); B.box(MT.room('#E8C48C'), (x + w / 2, y - .032, z + h * .68), (w * .72, .004, h * .42), M=M)
    B.rev(MT.metal('#C9A04A', .25), [(.001, 0), (.03, .01), (.035, .03), (.02, .05), (.015, .07)], 12, M @ T(x + w - .10, y - .10, z + h * .46) @ RX(-PI / 2)); B.box(MT.stone('#B8AE9C'), (x + w / 2, -.32, z - .08), (w + .5, .66, .16), .03, M=M)
def tiles(B, m, w, L, M, r, a=.30, b=.27, over=.0):
    """tile rows on a slope: x 0..w along the eaves, y 0..L up the slope, z = out"""
    rows = int(L / b) + 1; n = int(w / a) + 1; C, S_, R = [], [], []
    for j in range(rows):
        k = n + (j % 2); x = (np.arange(k) + .5 - (.5 if j % 2 else 0)) * (w / n); C.append(np.c_[np.clip(x + r.uniform(-.008, .008, k), .02, w - .02), np.full(k, min((j + .5) * b, L) + r.uniform(-.012, .012, k)), .055 + r.uniform(0, .014, k)]); S_.append(np.c_[np.full(k, w / n - .014), np.full(k, b * 1.42), np.full(k, .032)]); R.append(np.c_[-.085 + r.uniform(-.02, .02, k), r.uniform(-.03, .03, k), r.uniform(-.02, .02, k)])
    B.boxes(m, np.concatenate(C), np.concatenate(S_), .008, np.concatenate(R), M); B.raw(MT.wood('#4A3526'), [(0, 0, 0), (w, 0, 0), (w, L, 0), (0, L, 0)], [(0, 1, 2, 3)], None, M)
def beams(B, m, w, z0, z1, holes, M, r, gap=1.15, diag=True):
    b = .17; y = -.03; C, S_, R = [(w / 2, y, z0 + b / 2), (w / 2, y, z1 - b / 2)], [(w + .02, .12, b), (w + .02, .12, b)], [(0, 0, 0)] * 2; n = max(2, round(w / gap)); X = [b / 2 + (w - b) * i / n for i in range(n + 1)]
    for i, x in enumerate(X):
        cut = [(z, z + h) for a, z, q, h in holes if a - b / 2 < x < a + q + b / 2]; s = [(z0, z1)]
        for lo, hi in cut: s = [t for p, q in s for t in ((p, min(q, lo - .05)), (max(p, hi + .05), q)) if t[1] - t[0] > .15]
        for p, q in s: C.append((x, y, (p + q) / 2)); S_.append((b, .11, q - p)); R.append((0, r.uniform(-.008, .008), 0))
    for x, z, q, h in holes:
        if z > z0 - .1 and z + h < z1 + .1: C += [(x - b / 2, y, z + h / 2), (x + q + b / 2, y, z + h / 2), (x + q / 2, y, z - b / 2 - .05), (x + q / 2, y, z + h + b / 2)]; S_ += [(b, .115, h + 2 * b), (b, .115, h + 2 * b), (q + b, .115, b), (q + b, .115, b)]; R += [(0, 0, 0)] * 4
    if diag:
        for i in (0, n - 1):
            x0, x1 = X[i], X[i + 1]
            if any(a < x1 and a + q > x0 for a, z, q, h in holes): continue
            L = math.hypot(x1 - x0, z1 - z0) - .2; a = math.atan2(x1 - x0, z1 - z0) * (1 if i == 0 else -1); C.append(((x0 + x1) / 2, y + .012, (z0 + z1) / 2)); S_.append((b * .9, .10, L)); R.append((0, a, 0))
    C, S_, R = np.array(C, float), np.array(S_, float), np.array(R, float); hz = S_[:, 0] > S_[:, 2]; mz, mx = m; B.boxes(mz, C[~hz], S_[~hz], .018, R[~hz], M); B.boxes(mx, C[hz], S_[hz], .018, R[hz], M)
def base(B, w, h, M, r, c='#A89C88', skip=()):
    z = 0; C, S_ = [], []
    while z < h - .05:
        q = min(r.uniform(.20, .30), h - z); x = 0
        while x < w - .02: a = min(r.uniform(.28, .62), w - x); a = w - x if w - x - a < .15 else a; mid = x + a / 2; (not any(p < mid < p + d for p, d in skip)) and (C.append((mid, -.02, z + q / 2)), S_.append((a - .018, .12 + r.uniform(0, .035), q - .018))); x += a
        z += q
    if C: B.boxes(MT.stone(c), C, S_, .022, r.normal(0, .006, (len(C), 3)), M)
    B.raw(MT.stone('#7E7566'), [(0, -.02, 0), (w, -.02, 0), (w, -.02, h), (0, -.02, h)], [(0, 1, 2, 3)], None, M) if not skip else None
WOODZ = lambda c='#4E3522': (MT.wood(c, ax=2), MT.wood(c, ax=0))
def house(name, M, w=7., d=7., fl=2, kind='timber', c='#E9DCC0', rc='#9C4A32', seed=1, gable=True, shop=None, trim='#EFE8D8', dc='#2F6B5E', shut=None, slope=.95):
    """one house; front = -y of M, standing on x -w/2..w/2, y 0..d.  shop = dict(name, colour of the awning, sign colour)"""
    r = R_(seed); B = Bag(); H0 = 3.1; H1 = 2.75; H = H0 + (fl - 1) * H1; m0 = MT.brick(c) if kind == 'brick' else MT.plaster(c); g0 = MT.brick(shop.get('wall', '#8E4B38')) if shop else (m0 if kind != 'timber' else MT.plaster(c)); fr = MT.wood('#9A7A58', trim); cu = MT.canvas(['#E9E2D2', '#C95B4A', '#5C86A8', '#D9B45A', '#7FA07A'][int(r.integers(5))], n=.01); F0 = T(-w / 2, 0, 0); tb = WOODZ(['#4E3522', '#5C4530', '#3E2C20'][int(r.integers(3))]); ov = .28 if kind == 'timber' and fl > 1 else 0.
    sides = [(F0, w, 'f'), (T(w / 2, 0, 0) @ RZ(PI / 2), d, 'r'), (T(w / 2, d, 0) @ RZ(PI), w, 'b'), (T(-w / 2, d, 0) @ RZ(-PI / 2), d, 'l')]
    for W, L, s in sides:                                                                  # ground floor
        if s == 'b': wall(B, g0, L, H0, (), W); continue
        if s == 'f' and shop: hs = [(.55, .62, w - 2.65, 1.95), (w - 1.65, .16, 1.05, 2.25)]
        elif s == 'f': dx = 1.0 if seed % 2 else w - 2.05; hs = [(dx, .16, 1.0, 2.15)] + [(x, 1.0, 1.15, 1.35) for x in ([w - 2.4, w - 4.3] if seed % 2 else [1.2, 3.1]) if .5 < x < w - 1.5 and abs(x - dx) > 1.35]
        else: hs = [(L * .5 - .55, 1.05, 1.1, 1.3)] if L < 6 else [(L * .22, 1.05, 1.1, 1.3), (L * .62, 1.05, 1.1, 1.3)]
        wall(B, g0, L, H0, hs, W); sk = [(q[0], q[2]) for q in hs if q[1] < .5]; base(B, L, .55, W, r, skip=sk or [(-9, .1)])
        for q in hs:
            if q[1] < .5: door(B, *q, W, dc, r, bool(shop))
            elif shop and s == 'f': shopwin(B, *q, W, fr, r, shop)
            else: window(B, *q, W, fr, r, cu, MT.wood('#8A6A48', shut) if shut and s == 'f' else None, s == 'f' and r.uniform() < .7)
        if kind == 'timber' and not shop: beams(B, tb, L, .55, H0, [q for q in hs], W, r)
    for f in range(1, fl):
        z = H0 + (f - 1) * H1; o = ov * f; E = [(T(-w / 2 - o / 2, -o, z), w + o, 'f'), (T(w / 2 + o / 2, -o, z) @ RZ(PI / 2), d + o, 'r'), (T(w / 2 + o / 2, d, z) @ RZ(PI), w + o, 'b'), (T(-w / 2 - o / 2, d, z) @ RZ(-PI / 2), d + o, 'l')]
        for W, L, s in E:
            n = max(1, round(L / 2.6)); hs = [(L * (i + .5) / n - .52, .80, 1.04, 1.35) for i in range(n)] if s != 'b' else []; wall(B, m0, L, H1, hs, W); [window(B, *q, W, fr, r, cu, MT.wood('#8A6A48', shut) if shut and s == 'f' else None, s == 'f' and r.uniform() < .55) for q in hs]
            if kind == 'timber': beams(B, tb, L, 0, H1, hs, W, r, diag=s != 'b')
            elif s != 'b': B.box(MT.stone('#C9BFAA'), (L / 2, -.05, .02), (L + .12, .14, .16), .02, M=W)
        if o: B.boxes(tb[0], [(-w / 2 + .2 + (w - .4) * i / 7, -o / 2, z - .10) for i in range(8)], (.16, o + .15, .18), .02)
    o = ov * (fl - 1); W_, D_ = w + o, d + o; y0 = -o; e = .42
    if gable: half, long_, Mr = W_ / 2, D_, T(0, y0, H)
    else: half, long_, Mr = D_ / 2, W_, T(-W_ / 2, y0 + D_ / 2, H) @ RZ(-PI / 2)
    rise = half * slope; th = math.atan2(rise, half); L = (half + e) / math.cos(th); mt = MT.tile(rc)
    for sg in (1, -1):                                                                     # both slopes: x along the ridge
        Ms = Mr @ (T(half + e, -e, -e * slope) @ RZ(PI / 2) if sg > 0 else T(-half - e, long_ + e, -e * slope) @ RZ(-PI / 2)) @ RX(th); tiles(B, mt, long_ + 2 * e, L, Ms, r); B.tube(MT.metal('#7C6A58', .5), [(0, -.06, .0), (long_ + 2 * e, -.06, .0)], .075, 8, Ms)
    for q in (0, 1):                                                                       # the two triangles
        G = Mr @ (T(-half, 0, 0) if q == 0 else T(half, long_, 0) @ RZ(PI)); vis = q == 0 or not gable; B.raw(m0, [(0, 0, 0), (2 * half, 0, 0), (half, 0, rise)], None, [(0, 1, 2)], G); hw = half > 2.2
        if kind == 'timber' or r.uniform() < .5:
            for sg in (1, -1): B.box(tb[0], (half + sg * half / 2, -.03, rise / 2 - .06), (.18, .12, math.hypot(half, rise)), .018, (0, -sg * (PI / 2 - th), 0), G)
            B.boxes(tb[0], [(half, -.03, rise / 2 - .1)] + [(half + k * half * .42, -.03, rise * .27) for k in (-1, 1)], [(.17, .11, rise - .2), (.16, .11, rise * .52), (.16, .11, rise * .52)], .018, None, G)
        elif hw: B.rev(MT.stone('#C9BFAA'), [(.30, 0), (.42, 0), (.42, .10), (.30, .10)], 24, G @ T(half, .02, rise * .42) @ RX(PI / 2)); B.rev(MT.room('#D9A87A'), [(.001, .03), (.31, .03)], 24, G @ T(half, .02, rise * .42) @ RX(PI / 2))
        for sg in (1, -1): B.box(MT.wood('#6B4C32', trim, ax=2), (half + sg * (half + e) / 2, -e + .02, rise / 2 - e * slope / 2 - .10), (.22, .06, L), .012, (0, -sg * (PI / 2 - th), 0), G)
    n = int((long_ + 2 * e) / .36); B.boxes(mt, np.c_[r.uniform(-.01, .01, n), -e + (np.arange(n) + .5) * (long_ + 2 * e) / n, np.full(n, rise + .06)], (.30, .38, .13), .05, np.c_[r.uniform(-.05, .05, n), np.zeros(n), np.zeros(n)], Mr)
    cx = (half * .45, long_ * .68); zc = rise * .55; B.box(MT.brick('#8E4B38'), (cx[0], cx[1], zc + .55), (.75, .75, 2.4), .01, M=Mr); B.box(MT.stone('#B8AE9C'), (cx[0], cx[1], zc + 1.78), (.95, .95, .14), .03, M=Mr); [B.rev(MT.tile('#B5603C'), [(.13, 0), (.13, .34), (.16, .36), (.16, .42), (.11, .42), (.10, .1)], 14, Mr @ T(cx[0] + k, cx[1], zc + 1.84)) for k in (-.18, .18)]
    B.tube(MT.metal('#7C6A58', .5), [(w / 2 - .12, -.12 - o, H - .35), (w / 2 - .12, -.10 - o, H - .5), (w / 2 - .12, -.10, H0 - .5), (w / 2 - .12, -.10, .1)], .05, 8) if gable else None
    if shop:
        a = shop['awn']; ah = 2.95; aw = w - .5; n = 40; X = np.linspace(-aw / 2, aw / 2, n); V = []
        for j in range(7): k = j / 6; V.append(np.c_[X, np.full(n, -.08 - 1.45 * k), ah - .75 * k - .10 * math.sin(PI * k) + .012 * np.sin(X * 9 + j)])
        V.append(np.c_[X, np.full(n, -1.54), ah - .75 - .20 - .05 * np.abs(np.sin(X * 3.2 * PI))]); Q = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(7) for i in range(n - 1)]; B.raw(MT.canvas(a), np.concatenate(V), Q, None, None, True); [B.tube(MT.metal('#3A3A3C', .4), [(x, -.05, ah - .85), (x, -1.5, ah - .78)], .018, 6) for x in (-aw / 2 + .06, aw / 2 - .06)]
        sg = MT.wood('#5A3E28', shop['sign'], ax=0); zz = H0 + .42; yy = -ov - .10; B.box(sg, (-.1, yy, zz), (w * .74, .10, .66), .02); [B.box(MT.wood('#7A5A38', '#E9D9A8', ax=0), (-.1, yy - .03, zz + q), (w * .74 + .08, .13, .06), .012) for q in (-.33, .33)]; words(shop['name'], .50 if len(shop['name']) < 8 else .40, MT.plain('#FBF3DC', .4), .03, .008, M @ T(-.1, yy - .08, zz)); ex = -w / 2 + .25; B.tube(MT.metal('#2E2E30', .45), [(ex, 0, 3.0 + H1 * .55), (ex, -1.1, 3.0 + H1 * .55)], .022, 6); B.box(sg, (ex, -.68, 2.45 + H1 * .55), (.06, .72, .72), .02)
    o_ = B.put(name, M); return o_
def shopwin(B, x, z, w, h, M, fr, r, shop):
    f = .09; g = lambda *c: B.boxes(fr, *c, .01, None, M); g([(x + w / 2, .05, z + f / 2), (x + w / 2, .05, z + h - f / 2), (x + w / 2, .06, z + h * .76)], (w, .12, f)); n = max(2, round(w / 1.2)); g([(x + f / 2 + (w - f) * i / n, .05, z + h / 2) for i in range(n + 1)], (f * .8, .12, h)); B.raw(MT.glass(), [(x, .08, z), (x + w, .08, z), (x + w, .08, z + h), (x, .08, z + h)], [(0, 1, 2, 3)], None, M); B.box(MT.wood('#7A5A38', '#EFE3C8'), (x + w / 2, -.06, z - .10), (w + .2, .30, .10), .015, M=M); B.boxes(MT.wood('#7A5A38', shop['sign']), [(x + (i + .5) * w / n, -.03, z / 2 + .12) for i in range(n)], (w / n - .1, .08, z - .30), .02, None, M)
    B.box(MT.room('#E9BE80', 1.3), (x + w / 2, 1.7, z + h / 2), (w + 1.2, .05, h + .8), M=M); B.box(MT.wood('#9A7246', ax=0), (x + w / 2, .5, z + .02), (w, .75, .06), .01, M=M); B.boxes(MT.wood('#8A6238', ax=0), [(x + w / 2, 1.45, z + .65), (x + w / 2, 1.45, z + 1.2)], (w, .4, .05), .008, None, M); lamp = MT.bulb(ng=9.); [B.rev(lamp, [(.001, -.09), (.07, -.06), (.09, 0), (.05, .07), (.001, .09)], 12, M @ T(x + w * k, .75, z + h - .25)) for k in (.25, .75)]
    k = shop.get('goods', 'bread'); n = int(w * 4)
    if k == 'bread': [loaf(B, M @ T(x + (i + .5) * w / n, .35 + .28 * (i % 2), z + .10) @ RZ(r.uniform(-.5, .5) + (PI / 2 if i % 3 else 0)), r) for i in range(n)]; [loaf(B, M @ T(x + (i + .5) * w / n, 1.42, z + zz) @ RZ(PI / 2), r) for i in range(n) for zz in (.73, 1.28)]
    else:
        P = [(x + (i + .5) * w / n, .35 + .28 * (i % 2)) for i in range(n)]
        for i, (px, py) in enumerate(P): c = FL[i % 5]; q = r.uniform(.16, .34); B.box(MT.plain(c, .4), (px, py, z + .05 + q / 2), (.17, .13, q), .02, (0, 0, r.uniform(-.4, .4)), M)
def loaf(B, M, r, s=1.):
    n, m = 12, 9; V = []
    for i in range(n + 1):
        u = i / n * 2 - 1; q = max(.02, (1 - u ** 4) ** .5); V += [(u * .20 * s, .085 * s * q * math.cos(a) * (1 + .06 * math.sin(u * 14)), max(-.02, .085 * s * q * math.sin(a) * (1.05 + .10 * abs(math.sin(u * 8)))) ) for a in np.linspace(0, 2 * PI, m, endpoint=False)]
    B.raw(MT.food('#D08A3E'), V, [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n) for j in range(m)], None, M, True)
# ---------------------------------------------------------------- nature
def tree(seed, h=6.5, cr=2.6, c='#5E8C34', n=11000, ls=.145, trunk=.26):
    r = R_(seed); B = Bag(); bk = MT.bark(); ends = []
    def grow(p, d, L, rad, lvl):
        k = 6; P = [p]; q = d / np.linalg.norm(d)
        for i in range(k): q = q + r.normal(0, .11, 3) + (0, 0, .05); q /= np.linalg.norm(q); P.append(P[-1] + q * L / k)
        t = np.linspace(1, .55 if lvl < 3 else .25, k + 1); rr = rad * t
        if lvl == 0: rr = rad * (t + .9 * np.exp(-np.arange(k + 1) * 1.6))
        B.tube(bk, P, rr, 10 if lvl < 2 else 6, cap=False)
        if lvl >= 2: ends.append(P[-1]); ends.append(P[-3])
        if lvl < 3:
            m = 4 if lvl == 0 else 3; a0 = r.uniform(0, 6)
            for i in range(m): a = a0 + i / m * 2 * PI + r.uniform(-.3, .3); v = np.array([math.cos(a), math.sin(a), .75 if lvl else .9]) * .8 + q * .5; grow(P[-1 - (i % 2)], v, L * r.uniform(.55, .75), rr[-1] * .72, lvl + 1)
    grow(np.array([0, 0, -.1]), np.array([.05, .02, 1.]), h * .40, trunk, 0); E = np.array(ends); C = E.mean(0); E = np.r_[E, C + r.normal(0, .45 * cr, (len(E) // 3, 3)) * (1, 1, .7)]; i = r.integers(0, len(E), n); g = r.normal(size=(n, 3)); g /= np.linalg.norm(g, axis=1, keepdims=True); P = E[i] + g * (r.uniform(.25, 1, (n, 1)) ** .4) * cr * .30; out = P - C; out /= np.linalg.norm(out, axis=1, keepdims=True); leaves(B, MT.leaf(c), P, r, ls, .5, out); return B.mesh(f'tree{seed}')
def pine(seed, h=9., c='#33572F'):
    r = R_(seed); B = Bag(); B.tube(MT.bark('#4E3A28'), [(0, 0, -.2), (.05, 0, h * .5), (0, 0, h)], [.20, .13, .03], 8); P, O = [], []
    for z in np.linspace(.12, .98, 26): R = (1 - z) * h * .27 + .15; n = int(70 * (1 - z) + 14); a = r.uniform(0, 2 * PI, n); q = r.uniform(.15, 1, n) ** .6; P.append(np.c_[np.cos(a) * R * q, np.sin(a) * R * q, z * h - q * R * .38 + r.normal(0, .05, n)]); O.append(np.c_[np.cos(a), np.sin(a), np.full(n, -.1)])
    leaves(B, MT.leaf(c, tr=.15), np.concatenate(P), r, .62, 1.2, np.concatenate(O) * 1.6, .45); return B.mesh(f'pine{seed}')
def bush(seed, sz=(1.1, .8, .8), c='#4C7A32', n=1500, fl=None):
    r = R_(seed); g = r.normal(size=(n, 3)); g /= np.linalg.norm(g, axis=1, keepdims=True); P = np.sign(g) * np.abs(g) ** .7 * np.array(sz) / 2 * r.uniform(.72, 1.05, (n, 1)) + (0, 0, sz[2] * .48); B = Bag(); leaves(B, MT.leaf(c), P, r, .13, .4, g); 
    if fl: q = P[:n // 14] + g[:n // 14] * .05; [leaves(B, MT.leaf(fl, tr=.3), q, r, .10, 1., g[:n // 14] * 2) for _ in range(4)]
    return B.mesh(f'bush{seed}')
def tuft(seed, sz=1.6, n=900, h=.15):
    r = R_(seed); x, y = r.uniform(-sz / 2, sz / 2, (2, n)); a = r.uniform(0, 2 * PI, n); q = h * r.uniform(.5, 1.5, n); b = r.uniform(.2, .8, n) * q; w = .011 + .008 * r.uniform(size=n); d = np.c_[np.cos(a), np.sin(a), a * 0]; s = np.c_[-np.sin(a), np.cos(a), a * 0]; p = np.c_[x, y, x * 0]; V = np.stack([p - s * w[:, None], p + s * w[:, None], p + d * b[:, None] * .35 + s * w[:, None] * .7 + np.c_[x * 0, x * 0, q * .6], p + d * b[:, None] * .35 - s * w[:, None] * .7 + np.c_[x * 0, x * 0, q * .6], p + d * b[:, None] + np.c_[x * 0, x * 0, q]], 1).reshape(-1, 3); o = np.arange(n)[:, None] * 5; B = Bag(); B.raw(MT.grass(), V, o + [0, 1, 2, 3], o + [3, 2, 4]); me = B.mesh(f'tuft{seed}'); at = me.attributes.new('h', 'FLOAT', 'POINT'); at.data.foreach_set('value', np.clip(V[:, 2] / h, 0, 1).astype(np.float32)); return me
# ---------------------------------------------------------------- street things
def cobbles(seed, sz=4., a=.27, c='#8F877B'):
    """a patch that repeats without a seam"""
    r = R_(seed); n = round(sz / a); C, S_, R = [], [], []
    for j in range(n):
        x = 0; k = []
        while x < sz - .12: w = r.uniform(.22, .38); w = sz - x if sz - x - w < .16 else w; k.append((x, w)); x += w
        o = r.uniform(0, .3)
        for x, w in k: C.append((((x + w / 2 + o) % sz) - sz / 2, (j + .5) * sz / n - sz / 2 + r.uniform(-.008, .008), -.045 + r.uniform(-.012, .012))); S_.append((w - .028, sz / n - .026, .12)); R.append(tuple(r.normal(0, .025, 3)))
    B = Bag(); B.boxes(MT.stone(c), C, S_, .034, R); B.raw(MT.soil('#5E5344'), [(-sz / 2, -sz / 2, -.03), (sz / 2, -sz / 2, -.03), (sz / 2, sz / 2, -.03), (-sz / 2, sz / 2, -.03)], [(0, 1, 2, 3)]); return B.mesh(f'cob{seed}')
def slabs(seed, w=2.4, l=4.8, a=.6): r = R_(seed); B = Bag(); nx, ny = round(w / a), round(l / a); C = [((i + .5) * a - w / 2, (j + .5) * a - l / 2, -.04 + r.uniform(-.006, .006)) for i in range(nx) for j in range(ny)]; B.boxes(MT.stone('#A9A296'), C, (a - .014, a - .014, .10), .012, r.normal(0, .006, (len(C), 3))); B.raw(MT.soil('#5E5344'), [(-w / 2, -l / 2, -.03), (w / 2, -l / 2, -.03), (w / 2, l / 2, -.03), (-w / 2, l / 2, -.03)], [(0, 1, 2, 3)]); return B.mesh(f'slab{seed}')
def lamppost():
    B = Bag(); m = MT.metal('#23282B', .42); B.rev(m, [(.001, 0), (.20, 0), (.20, .08), (.14, .14), (.12, .40), (.075, .46), (.055, .6), (.05, 2.9), (.075, 2.95), (.075, 3.02), (.04, 3.08), (.03, 3.2)], 16); B.rev(MT.glass('#FFE9C0', .3), [(.10, 3.20), (.19, 3.62)], 6, sm=False); B.rev(MT.bulb(), [(.001, 3.26), (.06, 3.30), (.08, 3.40), (.05, 3.52), (.001, 3.56)], 12); B.rev(m, [(.12, 3.17), (.12, 3.21), (.001, 3.21)], 6, sm=False); B.rev(m, [(.23, 3.60), (.23, 3.64), (.10, 3.80), (.03, 3.84), (.03, 3.92), (.001, 3.95)], 6, sm=False); [B.tube(m, [(.10 * math.cos(a), .10 * math.sin(a), 3.2), (.19 * math.cos(a), .19 * math.sin(a), 3.62)], .010, 5) for a in np.arange(6) / 6 * 2 * PI]; return B.mesh('lamp')
def bench(w=1.7): B = Bag(); wd = MT.wood('#9A6A3A', ax=0); B.boxes(wd, [(0, y, .47) for y in (-.18, -.06, .06, .18)], (w, .10, .035), .008); B.boxes(wd, [(0, .27 + .05 * i, .62 + .13 * i) for i in range(3)], (w, .03, .10), .008, (-.25, 0, 0)); m = MT.metal('#23282B', .45); [B.tube(m, [(x, -.24, 0), (x, -.22, .44), (x, .20, .44), (x, .36, .95)], .022, 6).tube(m, [(x, .24, 0), (x, .20, .44)], .022, 6) for x in (-w / 2 + .15, w / 2 - .15)]; return B.mesh('bench')
def crate(seed=0, goods=None, s=(.62, .42, .32)):
    r = R_(seed); B = Bag(); wd = MT.wood('#B08850', ax=0); x, y, z = s; [B.boxes(wd, [(0, sg * y / 2, (i + .5) * z / 3) for i in range(3) for sg in (-1, 1)], (x, .018, z / 3 - .018), .004) for _ in (0,)]; B.boxes(MT.wood('#B08850', ax=1), [(sg * x / 2, 0, (i + .5) * z / 3) for i in range(3) for sg in (-1, 1)], (.018, y, z / 3 - .018), .004); B.boxes(MT.wood('#A07840'), [(a * (x / 2 - .025), b * (y / 2 - .025), z / 2) for a in (-1, 1) for b in (-1, 1)], (.035, .035, z), .004); B.box(wd, (0, 0, .02), (x, y, .02))
    if goods == 'bread': [loaf(B, T(r.uniform(-.14, .14), r.uniform(-.10, .10), z * .75 + i * .02) @ RZ(r.uniform(0, 3)), r) for i in range(6)]
    elif goods:
        P = np.c_[r.uniform(-x / 2 + .07, x / 2 - .07, 34), r.uniform(-y / 2 + .07, y / 2 - .07, 34), z * .82 + r.uniform(-.03, .06, 34)]
        for p in P: q = r.uniform(.045, .06); B.rev(MT.food(goods, lighter_(goods)), [(.001, -q), (q * .7, -q * .7), (q, 0), (q * .75, q * .7), (.012, q * .85), (.001, q * .7)], 10, T(*p) @ RX(r.uniform(-1, 1)) @ RY(r.uniform(-1, 1)))
    return B.mesh(f'crate{seed}{goods}')
def lighter_(c): v = [int(c[i:i + 2], 16) for i in (1, 3, 5)]; return '#%02X%02X%02X' % tuple(int(q * .7) for q in v)
def barrel(): B = Bag(); n = 16; a = np.arange(n) / n * 2 * PI; [B.raw(MT.wood('#8A5E34'), np.array([(rr * math.cos(b), rr * math.sin(b), z) for z, rr in ((0, .27), (.22, .325), (.45, .345), (.68, .325), (.9, .27)) for b in (q - .19, q + .19)]), [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(4)]) for q in a]; [B.rev(MT.metal('#4A4A4C', .5), [(k, z), (k + .012, z), (k + .012, z + .05), (k, z + .05)], 24) for z, k in ((.10, .295), (.75, .30), (.42, .34))]; B.rev(MT.wood('#7A5230'), [(.001, .86), (.27, .86)], 24); return B.mesh('barrel')
def fence(L=3., h=.95, c='#F3EFE4'): B = Bag(); m = MT.wood('#A08058', c); n = int(L / .17); r = R_(3); B.boxes(m, [(0, 0, .28), (0, 0, .70)], (L, .035, .075), .006); X = -L / 2 + (np.arange(n) + .5) * L / n; B.boxes(m, np.c_[X, np.full(n, -.03), np.full(n, h / 2 - .04)], (.095, .022, h - .08), .005, np.c_[np.zeros(n), r.normal(0, .012, n), np.zeros(n)]); [B.raw(m, [(x - .047, -.041, h - .08), (x + .047, -.041, h - .08), (x, -.041, h + .02), (x - .047, -.019, h - .08), (x + .047, -.019, h - .08), (x, -.019, h + .02)], [(0, 2, 5, 3), (2, 1, 4, 5)], [(0, 1, 2), (4, 3, 5)]) for x in X]; B.boxes(m, [(-L / 2, .03, h / 2), (L / 2, .03, h / 2)], (.09, .09, h + .12), .01); return B.mesh('fence')
def stall(seed, awn, goods): 
    B = Bag(); wd = MT.wood('#9A7040'); wx = MT.wood('#9A7040', ax=0); B.boxes(wd, [(x, y, 1.15 + .12 * (y > 0)) for x in (-1.2, 1.2) for y in (-.6, .6)], (.09, .09, 2.3), .012); B.box(wx, (0, -.35, .88), (2.6, .95, .06), .01); B.boxes(wx, [(0, -.80, .15 + .17 * i) for i in range(5)], (2.5, .03, .155), .006); n = 34; X = np.linspace(-1.45, 1.45, n); V = np.concatenate([np.c_[X, np.full(n, y), z + .015 * np.sin(X * 8)] for y, z in ((.85, 2.62), (.4, 2.55), (0, 2.45), (-.5, 2.30), (-1.0, 2.12))] + [np.c_[X, np.full(n, -1.03), 1.92 - .05 * np.abs(np.sin(X * 3.2 * PI))]]); B.raw(MT.canvas(awn), V, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(5) for i in range(n - 1)], None, None, True); me = B.mesh(f'stall{seed}'); return me, [crate(seed * 10 + i, g) for i, g in enumerate(goods)]
def car(c):
    B = Bag(); p = MT.paintcar(c); L, W, n = 3.7, 1.62, 40; xs = np.linspace(-1, 1, n)
    def prof(z0, z1, k, wf, yy=0., m=p, pw=5):                                             # soft boxes by a superellipse
        V = []; M = 28; H = 14
        for j in range(H + 1):
            v = j / H * 2 - 1; q = (1 - abs(v) ** pw) ** (1 / pw) if abs(v) < 1 else .0
            for i in range(M): a = i / M * 2 * PI; ca, sa = math.cos(a), math.sin(a); e = (abs(ca) ** pw + abs(sa) ** pw) ** (-1 / pw); V.append((e * ca * W / 2 * wf * (.80 + .20 * q), yy + e * sa * k * (.86 + .14 * q) if m is p else yy + e * sa * k * (1 - .20 * (v + 1) / 2), z0 + (z1 - z0) * (v + 1) / 2))
        Q = [(j * M + i, j * M + (i + 1) % M, (j + 1) * M + (i + 1) % M, (j + 1) * M + i) for j in range(H) for i in range(M)] + []; B.raw(m, V, Q, None, None, True); B.raw(m, V[-M:], None, [(0, i, i + 1) for i in range(1, M - 1)], None, True)
    prof(.28, .88, L / 2, 1.); prof(.80, 1.42, L * .27, .84, .12, MT.glass('#3A4A50', 1.)); B.raw(MT.plain('#1A1A1C'), [(-.6, -.85, .85), (.6, -.85, .85), (.6, 1.1, .85), (-.6, 1.1, .85)], [(0, 1, 2, 3)]); prof(1.36, 1.46, L * .22, .72, .16)
    for sx in (-1, 1):
        for y in (-1.05, .85): B.tube(p, [(sx * .56, y - .93 + .0, .86), (sx * .52, y - .62 if y < 0 else y + .02, 1.38)] if False else [(sx * .60, -.82, .88), (sx * .52, -.50, 1.38)], .035, 6); B.tube(p, [(sx * .60, 1.05, .88), (sx * .52, .72, 1.38)], .045, 6); B.tube(p, [(sx * .62, .12, .88), (sx * .55, .14, 1.38)], .03, 6)
        for y in (-1.12, 1.12): W2 = T(sx * .72, y, .31) @ RY(PI / 2); B.rev(MT.rubber('#1C1C1E', .8), [(.17, -.11), (.27, -.11), (.31, -.07), (.31, .07), (.27, .11), (.17, .11)], 28, W2); B.rev(MT.metal('#C8CCD0', .25), [(.001, sx * .09), (.05, sx * .10), (.06, sx * .07), (.17, sx * .085), (.185, sx * .11), (.17, sx * .05)], 20, W2); B.rev(MT.plain('#111113'), [(.33, -.10), (.36, -.10), (.36, .115), (.33, .115)], 28, W2)
        B.rev(MT.glass('#FFFFFF', .8), [(.001, .05), (.11, .03), (.13, 0)], 18, T(sx * .50, -1.83, .62) @ RX(PI / 2)); B.rev(MT.bulb('#FFF6DD', 1.2, 10.), [(.001, .03), (.10, .02)], 18, T(sx * .50, -1.80, .62) @ RX(PI / 2)); B.box(MT.bulb('#E8281E', .5, 6.), (sx * .52, 1.81, .64), (.22, .05, .12), .02); B.box(p, (sx * .84, -.62, .96), (.14, .08, .11), .03)
    m = MT.metal('#B9BDC2', .25); B.box(m, (0, -1.84, .40), (1.35, .10, .13), .04); B.box(m, (0, 1.84, .40), (1.35, .10, .13), .04); B.boxes(MT.plain('#151517'), [(0, -1.835, .56 + .035 * i) for i in range(5)], (.62, .03, .018), .004); return B.mesh('car' + c)
def bunting(p, q, sag=.9, n=22, seed=0):
    B = Bag(); p, q = np.array(p, float), np.array(q, float); t = np.linspace(0, 1, 40)[:, None]; P = p + (q - p) * t - np.c_[t * 0, t * 0, 4 * sag * t * (1 - t)]; B.tube(MT.plain('#EDE6D2', .8), P, .010, 5); d = (q - p) / np.linalg.norm(q - p); r = R_(seed)
    for i in range(n): u = (i + .5) / n; c = p + (q - p) * u - (0, 0, 4 * sag * u * (1 - u)); w = r.uniform(-.09, .09); a = c - d * .15; b = c + d * .15; o = np.cross(d, (0, 0, 1)) * w; B.raw(MT.canvas(['#D94A3A', '#F0C23C', '#3E8AC8', '#6FAE4E', '#F4EEDF'][i % 5], n=.01), [a, b, c + o - (0, 0, .36), (a + b) / 2 + o * .4 - (0, 0, .15)], None, [(0, 3, 2), (3, 1, 2), (0, 1, 3)])
    return B.put('bunting', None)
# ---------------------------------------------------------------- the land
HILL = np.array([26., 74.]); PATH = np.array([(12, 21), (15, 34), (20, 44), (15, 54), (20, 63), (25, 70), (26, 73)], float)
def _pd(x, y):
    d = np.full(np.shape(x), 1e9)
    for a, b in zip(PATH[:-1], PATH[1:]): v = b - a; t = np.clip(((x - a[0]) * v[0] + (y - a[1]) * v[1]) / (v @ v), 0, 1); d = np.minimum(d, np.hypot(x - a[0] - t * v[0], y - a[1] - t * v[1]))
    return d
def height(x, y):
    """the ground: 0 in the town, hills around"""
    x, y = np.asarray(x, float), np.asarray(y, float); hb = 17. * np.exp(-(((x - HILL[0]) / 19) ** 2 + ((y - HILL[1]) / 22) ** 2)); hb = np.minimum(hb, 15.) ; dx = np.maximum(0, np.abs(x) - 44); dy = np.maximum(np.maximum(0, y - 40), np.maximum(0, -96 - y)); d = np.hypot(dx, dy); roll = sst(d, 0, 60) * (9 + 7 * np.sin(x * .035 + 1) * np.cos(y * .031)); flat = sst(y, 27, 42); return hb * np.where(y > 42, 1, flat) + roll * np.where(np.hypot(x - HILL[0], y - HILL[1]) < 30, .3, 1.) - .10
def land():
    def grid(x0, x1, y0, y1, st): X, Y = np.meshgrid(np.arange(x0, x1 + st, st), np.arange(y0, y1 + st, st)); n, m = X.shape; Z = height(X, Y); p = np.exp(-(np.maximum(0, _pd(X, Y) - .9) / .7) ** 2); V = np.c_[X.ravel(), Y.ravel(), Z.ravel()]; i = np.arange(n * m).reshape(n, m); return V, np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4), p.ravel()
    V, F, p = grid(-170, 170, -230, 230, 1.6); me = mesh('land', V, F); a = me.attributes.new('path', 'FLOAT', 'POINT'); a.data.foreach_set('value', p.astype(np.float32)); obj('land', me, MT.ground(), 'town'); n = 220; k = 26; a = np.linspace(0, 2 * PI, n, endpoint=False); V = []
    for j in range(k): R = 260 + j * 11; P = np.c_[np.cos(a) * R, np.sin(a) * R, np.full(n, j * .9)] * .011; h = np.abs(1 - np.abs(fbm(P * 1.3, 6)) * 2.2) * 95 * math.sin(PI * min(1, j / k * 1.05)) ** .8 * (.55 + .5 * noise(np.c_[np.cos(a), np.sin(a), a * 0] * 2.1, 5)); V.append(np.c_[np.cos(a) * R, np.sin(a) * R, h - 6])
    obj('mount', mesh('mount', np.concatenate(V), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)]), MT.rock(), 'town')
def scatter(me, P, seed, c='town', s=(.8, 1.2), name='s', up=None):
    """copies of me on the points P; up(x, y) = which way the ground points there"""
    from mathutils import Vector, Quaternion; r = R_(seed); me = me if isinstance(me, list) else [me]
    for i, p in enumerate(P):
        o = bpy.data.objects.new(name, me[int(r.integers(len(me)))]); coll(c).objects.link(o); o.location = p; a = float(r.uniform(0, 6.28)); o.rotation_euler = (0, 0, a) if up is None else (Vector(up(p[0], p[1])).to_track_quat('Z', 'Y') @ Quaternion((0, 0, 1), a)).to_euler(); q = float(r.uniform(*s)); o.scale = (q, q, q * float(r.uniform(.9, 1.12)))
def ranks(rows, title='TOP SCROLLERS', out='rank.png', size=(1000, 760)):
    try: from PIL import Image, ImageDraw, ImageFont
    except ImportError: return f'{HERE}/{out}'                                             # Blender's own Python: the picture is already in the folder
    im = Image.new('RGB', size, (10, 14, 34)); d = ImageDraw.Draw(im); F = lambda s: ImageFont.truetype(HERE + '/fk/InterDisplay-Black.otf', s); [d.rectangle((0, y, size[0], y + 1), fill=(14, 20, 46)) for y in range(0, size[1], 4)]; d.rounded_rectangle((30, 26, size[0] - 30, 146), 26, fill=(255, 196, 46)); d.text((size[0] / 2, 86), title, font=F(74), fill=(24, 18, 8), anchor='mm')
    for i, (a, b, c) in enumerate(rows): y = 168 + i * 116; d.rounded_rectangle((30, y, size[0] - 30, y + 102), 22, fill=(28, 38, 84) if i else (54, 66, 138)); d.ellipse((50, y + 13, 126, y + 89), fill=c); d.text((88, y + 51), str(i + 1), font=F(48), fill=(12, 14, 30), anchor='mm'); d.text((152, y + 51), a, font=F(54), fill=(255, 255, 255), anchor='lm'); d.text((size[0] - 60, y + 51), b, font=F(56), fill=(255, 214, 90), anchor='rm')
    im.save(f'{HERE}/{out}'); return f'{HERE}/{out}'
def hall(M):
    B = Bag(); r = R_(5); w, d, H = 17., 9., 7.2; m = MT.brick('#A45A42'); st = MT.stone('#D8CDB6'); fr = MT.wood('#9A7A58', '#F3EEE0'); hs = [(x, 1.7, 1.5, 2.3) for x in (1.0, 3.5, 12.0, 14.5)] + [(7.3, .9, 2.4, 3.0)] + [(x, 4.9, 1.4, 1.7) for x in (1.05, 3.55, 6.0, 9.6, 12.05, 14.55)]; F0 = T(-w / 2, 0, 0); wall(B, m, w, H, hs, F0); wall(B, m, d, H, [(1.5, 1.7, 1.3, 2.2), (5.6, 1.7, 1.3, 2.2)], T(w / 2, 0, 0) @ RZ(PI / 2)); wall(B, m, w, H, [], T(w / 2, d, 0) @ RZ(PI)); wall(B, m, d, H, [(1.5, 1.7, 1.3, 2.2), (5.6, 1.7, 1.3, 2.2)], T(-w / 2, d, 0) @ RZ(-PI / 2)); base(B, w, .9, F0, r, '#B8AD98', [(-9, .1)])
    for q in hs: (window(B, *q, F0, fr, r, MT.canvas('#B8473A', n=.01), None, None, 2, 3) if q[0] != 7.3 else door(B, 7.3, .9, 2.4, 2.9, F0, '#3A5A48', r))
    for q in hs: q[0] != 7.3 and B.boxes(st, [(q[0] - w / 2 + q[2] / 2, -.05, q[1] + q[3] + .14)], (q[2] + .5, .20, .26), .03)
    B.boxes(st, [(0, -.06, 4.35), (0, -.16, H + .1)], [(w + .2, .24, .24), (w + .6, .55, .34)], .03); B.boxes(st, [(sg * (w / 2 - .02), -.05, .5 + i * .62) for i in range(11) for sg in (-1, 1)], [(.62 if i % 2 else .42, .22, .56) for i in range(11) for sg in (-1, 1)], .025); [B.box(MT.stone('#C2B8A4'), (0, -1.6 - .36 * i, .82 - .18 * i), (6.2 + .5 * i, 3.4 if i == 0 else .72, .18), .025) for i in range(5)]; B.box(MT.stone('#C2B8A4'), (0, -1.6, .36), (6.1, 3.3, .72), .02)
    for x in (-2.7, 2.7): B.rev(st, [(.36, .91), (.36, 1.02), (.30, 1.08), (.25, 1.14), (.23, 3.7), (.29, 3.78), (.34, 3.86), (.36, 3.95)], 22, T(x, -2.6, 0))
    B.boxes(st, [(0, -1.45, 4.10), (0, -1.45, 4.32)], [(6.6, 3.1, .30), (6.9, 3.4, .14)], .03); mt = MT.tile('#54636B')
    for sg in (1, -1): half = d / 2; sl = .62; th = math.atan(sl); e = .4; L = (half + e) / math.cos(th); Mr = T(-w / 2, d / 2, H + .25) @ RZ(-PI / 2); tiles(B, mt, w + 2 * e, L, Mr @ (T(half + e, -e, -e * sl) @ RZ(PI / 2) if sg > 0 else T(-half - e, w + e, -e * sl) @ RZ(-PI / 2)) @ RX(th), r)
    [B.raw(m, [(0, 0, 0), (d, 0, 0), (d / 2, 0, d / 2 * .62)], None, [(0, 1, 2)], q) for q in (T(w / 2, 0, H) @ RZ(PI / 2), T(-w / 2, d, H) @ RZ(-PI / 2))]; tz = H + .2; [wall(B, m, 3.6, 5.2, [(1.2, 3.3, 1.2, 1.3)] if 0 else [], T(0, 1.9, tz) @ RZ(a) @ T(-1.8, -1.8, 0)) for a in (0, PI / 2, PI, -PI / 2)]; B.boxes(st, [(0, 1.9, tz + 5.2), (0, 1.9, tz + 2.2)], [(4.2, 4.2, .3), (3.9, 3.9, .2)], .04)
    for a in (0, PI / 2, PI, -PI / 2):
        Mc = T(0, 1.9, tz + 3.7) @ RZ(a) @ T(0, -1.82, 0) @ RX(PI / 2); B.rev(st, [(1.02, 0), (1.16, .0), (1.16, .12), (1.02, .12)], 36, Mc); B.rev(MT.bulb('#F6EBCB', .25, 1.6), [(.001, .05), (1.03, .05)], 36, Mc); B.boxes(MT.plain('#1E1A18'), [(.84 * math.sin(q * PI / 6), .84 * math.cos(q * PI / 6), .07) for q in range(12)], (.07, .17, .03), .004, [(0, 0, -q * PI / 6) for q in range(12)], Mc); B.box(MT.plain('#1E1A18'), (.20, .20, .10), (.09, .62, .03), .004, (0, 0, -.8), Mc); B.box(MT.plain('#1E1A18'), (-.12, .36, .13), (.06, .84, .03), .004, (0, 0, .32), Mc)
    top = tz + 5.35; ap = 3.4; sl = math.atan2(ap, 2.1); L = math.hypot(ap, 2.1)
    for a in (0, PI / 2, PI, -PI / 2):                                                     # the pointed roof of the tower
        n = 12
        for j in range(n): k0 = j / n; ww = 4.2 * (1 - k0); c = max(1, int(ww / .32)); X = (np.arange(c) + .5) * ww / c - ww / 2; B.boxes(mt, np.c_[X, np.full(c, (j + .5) * L / n), np.full(c, .05)], (ww / c - .012, L / n * 1.35, .035), .008, (-.09, 0, 0), T(0, 1.9, top) @ RZ(a) @ T(0, -2.1, 0) @ RX(sl))
        B.raw(MT.wood('#4A3526'), [(-2.1, -2.1, 0), (2.1, -2.1, 0), (0, 0, ap)], None, [(0, 1, 2)], T(0, 1.9, top - .02) @ RZ(a))
    B.rev(MT.metal('#D9A83A', .25), [(.05, ap - .2), (.04, ap + .5), (.13, ap + .6), (.13, ap + .72), (.03, ap + .85), (.001, ap + 1.5)], 14, T(0, 1.9, top)); o = B.put('hall', M); words('TOWN HALL', .62, MT.metal('#D9B45A', .3), .05, .01, M @ T(0, -3.22, 4.15)); return o
def bigscreen(M, w=5.6, h=4.26):
    """the ranking on two posts at the side of the steps"""
    B = Bag(); m = MT.metal('#2A2E34', .45); B.box(m, (0, .12, 1.6 + h / 2), (w + .3, .22, h + .3), .05); [B.tube(m, [(x, .22, 0), (x, .22, 1.8 + h)], .10, 12) for x in (-w * .36, w * .36)]; [B.box(MT.stone('#9A9284'), (x, .22, .10), (.7, .7, .2), .03) for x in (-w * .36, w * .36)]; B.put('scr_frame', M); me = mesh('scr', [(-w / 2, 0, 1.6), (w / 2, 0, 1.6), (w / 2, 0, 1.6 + h), (-w / 2, 0, 1.6 + h)], [(0, 1, 2, 3)], False, [(0, 0), (1, 0), (1, 1), (0, 1)]); return obj('scr', me, None, 'town', M)
def tower(M, h=17.):
    B = Bag(); m = MT.metal('#C2453A', .45, .3); w2 = MT.metal('#E9E6DE', .45, .3); n = 9; q = lambda k: 1.6 * (1 - k) + .28 * k
    for i in range(n):
        z0, z1 = h * i / n, h * (i + 1) / n; a, b = q(i / n), q((i + 1) / n); mm = m if i % 2 else w2; P = lambda r_, z, k: np.array([r_ * (1, -1, -1, 1)[k % 4], r_ * (1, 1, -1, -1)[k % 4], z])
        for k in range(4): B.tube(mm, [P(a, z0, k), P(b, z1, k)], .07, 8); B.tube(mm, [P(b, z1, k), P(b, z1, k + 1)], .035, 6); B.tube(mm, [P(a, z0, k), P(b, z1, k + 1)], .028, 6); B.tube(mm, [P(a, z0, k + 1), P(b, z1, k)], .028, 6)
    B.tube(w2, [(0, 0, h), (0, 0, h + 3)], [.09, .02], 8); [B.rev(MT.plain('#EDEBE4', .4), [(.001, .0), (.45, .06), (.75, .22), (.80, .30), (.74, .28), (.42, .12), (.001, .07)], 26, T(1.0 * math.cos(a), 1.0 * math.sin(a), h * z) @ RZ(a) @ RY(PI / 2)) for a, z in ((-2.0, .62), (-.6, .74), (1.6, .68), (-2.9, .82))]; B.rev(MT.bulb('#FF3B2E', 3., 20.), [(.001, 0), (.13, .05), (.16, .16), (.10, .28), (.001, .32)], 14, T(0, 0, h + 3)); B.boxes(MT.stone('#9A9284'), [(x, y, .1) for x in (-1.6, 1.6) for y in (-1.6, 1.6)], (.7, .7, .5), .04); return B.put('tower', M)
def town(det=1.):
    """builds everything; det < 1 = fewer blades of grass (tests)"""
    land(); r = R_(1); cob = [cobbles(1), cobbles(2)]; sl = slabs(1); G = [tuft(1), tuft(2)]; TR = [tree(3), tree(8, 7.2, 2.9, '#6B9638'), tree(12, 5.8, 2.4, '#7FA03C')]; PN = [pine(1), pine(2, 11.), pine(3, 7.5)]
    for x in np.arange(-22, 23, 4.):
        for y in np.arange(-18, 19, 4.):
            if abs(x) <= 22: inst(cob[int(r.integers(2))], 'cob', T(x, y, 0) @ RZ(PI * int(r.integers(2))))
    inst(tree(21, 9.2, 4.0, '#5F8F36', 26000, .15, .42), 'bigtree', T(0, 1.5, .1)); B = Bag(); n = 26; a = (np.arange(n) + .5) / n * 2 * PI                      # tree ring: stone wall + round bench
    B.boxes(MT.stone('#B3A996'), np.c_[1.75 * np.cos(a), 1.75 * np.sin(a), np.full(n, .22)], (.34, .41, .46), .03, np.c_[a * 0, a * 0, a]); B.rev(MT.soil(), [(.001, .36), (1.65, .36)], 30); m = 44; a = (np.arange(m) + .5) / m * 2 * PI; [B.boxes(MT.wood('#A8743E', ax=1), np.c_[R * np.cos(a), R * np.sin(a), np.full(m, .50)], (.115, 2 * PI * R / m - .012, .045), .008, np.c_[a * 0, a * 0, a]) for R in (1.98, 2.11, 2.24, 2.37)]; [B.box(MT.metal('#23282B'), (2.17 * math.cos(q), 2.17 * math.sin(q), .24), (.36, .05, .46), .01, (0, 0, q)) for q in np.arange(11) / 11 * 2 * PI]; B.put('ring', T(0, 1.5, 0)); b = Bag(); P = np.c_[r.normal(0, .8, 500), r.normal(0, .8, 500), r.gamma(2, .06, 500)]; P = P[np.hypot(P[:, 0], P[:, 1]) < 1.5]; leaves(b, MT.leaf('#4F7A33'), P, r, .16); b.put('ringleaf', T(0, 1.5, .36))
    hall(T(0, 21, 0)); s = bigscreen(T(-6.6, 17.6, 0) @ RZ(-.12)); s.data.materials.append(MT.screen(ranks([('MAYOR', '9,204,118', (255, 214, 90)), ('OLD PETE', '2,310,554', (210, 216, 226)), ('AUNT JUNE', '988,020', (226, 150, 90)), ('MR. BELL', '40,312', (150, 170, 220)), ('JAKE', '0', (120, 130, 160))])))
    W, E = lambda y: T(-24, y, 0) @ RZ(PI / 2), lambda y: T(24, y, 0) @ RZ(-PI / 2)
    house('bakery', W(9.5), 8., 7., 2, 'timber', '#EBD9B4', '#9C4A32', 11, shop=dict(name='BAKERY', awn='#C8473A', sign='#6E2F28', wall='#B98A5A')); house('cafe', W(.5), 7.4, 7., 3, 'plaster', '#D98F6A', '#7E4636', 12, shop=dict(name='CAFE', awn='#2F7D6B', sign='#23564B', wall='#9A5A44', goods='cups'), shut='#2F6B5E'); house('w3', W(-8.6), 7.6, 7., 2, 'brick', '#A65B45', '#5B6468', 13, False, shut='#2E4A66')
    house('books', E(9.5), 7.6, 7., 3, 'brick', '#9A5140', '#4E5A60', 14, shop=dict(name='BOOKS', awn='#C9A23A', sign='#2E4A66', wall='#8E4B38', goods='books')); house('toys', E(.8), 7.2, 7., 2, 'plaster', '#8FB0B8', '#A8553A', 15, shop=dict(name='TOYS', awn='#3E7FB8', sign='#C8573A', wall='#7E98A0', goods='toys'), shut='#F0E6D0'); house('e3', E(-8.2), 7.6, 7., 2, 'timber', '#E6D6B8', '#8A4632', 16)
    house('nw', T(-16.5, 22, 0), 6.6, 7., 3, 'timber', '#E2C9A0', '#8A4632', 17); house('ne', T(17.5, 23, 0) @ RZ(-.1), 6.4, 7., 2, 'plaster', '#C9D0B0', '#96503A', 18, shut='#5B7A4A')
    pal = ['#E9DCC0', '#D9A07A', '#A9BFC4', '#C9D0B0', '#A65B45', '#EBD9B4', '#D9B8A0', '#9A5140', '#E6D08A']; roofs = ['#9C4A32', '#5B6468', '#7E4636', '#A8553A', '#4E5A60']; kinds = ['timber', 'plaster', 'brick', 'plaster', 'timber']
    for i in range(7):                                                                     # the south street
        y = -27.5 - i * 10.2
        for sg in (-1, 1): j = i * 2 + (sg > 0); k = kinds[(j * 2 + i) % 5]; c = pal[(j * 4 + 1) % 9] if k != 'brick' else ['#A65B45', '#8E4B38', '#B5684E'][j % 3]; house(f's{j}', T(sg * 13.2, y + (.8 if sg > 0 else 0), 0) @ RZ(-sg * PI / 2), 6.4 + (j % 3) * .5, 6.6, 2 + (j % 4 == 1), k, c, roofs[(j * 3) % 5], 30 + j, j % 3 != 1, dc=['#2F6B5E', '#A83E32', '#2E4A66', '#C9902E'][j % 4], shut=[None, '#5B7A4A', '#2E4A66', None, '#8A4632'][j % 5])
    for i, (x, y, a) in enumerate([(-34, 14, .3), (-36, 2, 1.2), (-35, -14, 1.7), (35, 13, -.4), (36, -2, -1.4), (35, -15, -1.6), (-9, 40, .2), (3, 42, -.1), (-22, 38, .3), (-29, -36, 1.5), (-29, -58, 1.6), (29, -34, -1.5), (30, -54, -1.6)]): house(f'b{i}', T(x, y, float(height(x, y))) @ RZ(a), 7., 6.6, 2, kinds[i % 5], pal[(i * 5) % 9] if kinds[i % 5] != 'brick' else '#A65B45', roofs[i % 5], 60 + i, i % 2 == 0)
    rd = Bag(); g = lambda x0, x1, y0, y1, z, m: rd.raw(m, [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [(0, 1, 2, 3)]); g(-4., 4., -96, -20, -.03, MT.asphalt()); [g(-.07, .07, y, y + 1.6, -.022, MT.roadline()) for y in np.arange(-95, -21, 3.4)]; [g(sg * 3.72 - .05, sg * 3.72 + .05, -96, -24.4, -.022, MT.roadline()) for sg in (-1, 1)]; [g(-3.4 + i * .95, -2.85 + i * .95, -23.6, -21.2, -.022, MT.roadline()) for i in range(8)]; [rd.boxes(MT.stone('#BDB5A6'), np.c_[np.full(76, sg * 4.12), -95.5 + np.arange(76), np.full(76, .0)], (.24, .985, .24), .025) for sg in (-1, 1)]; rd.put('road')
    [inst(sl, 'slab', T(sg * 5.46, y, .06)) for sg in (-1, 1) for y in np.arange(-93.6, -20, 4.8)]; [inst(sl, 'slab', T(sg * 7.9 * 0 + sg * 23.0, y, .03)) for sg in (-1, 1) for y in (-14.4, -9.6, -4.8, 0, 4.8, 9.6, 14.4)]
    L = lamppost(); [inst(L, 'lamp', T(sg * 4.7, y, .1)) for i, y in enumerate(np.arange(-90, -22, 11.)) for sg in ((-1,) if i % 2 else (1,))]; [inst(L, 'lamp', T(x, y, .02)) for x, y in ((-9, -9), (9, -9), (-10, 9), (10.5, 9), (-19, -4.2), (19, -4))]
    be = bench(); [inst(be, 'bench', T(x, y, .02) @ RZ(a)) for x, y, a in ((-9, -4, PI / 2 + PI), (9.5, 3.5, -PI / 2 + PI), (5.8, -12, PI), (-6.4, -13, PI))]; B0 = barrel(); [inst(B0, 'barrel', T(x, y, .03) @ RZ(x)) for x, y in ((-21.6, 13.0), (-21.1, 13.6), (21.6, 5.0), (-21.7, -4.2))]
    for i, (x, y, g_) in enumerate(((-21.4, 6.6, 'bread'), (-21.4, 7.35, 'bread'), (-21.4, 12.2, '#C8372C'), (21.5, 12.4, '#E08A2A'), (21.5, 13.2, '#7FA03C'))): inst(crate(i, g_), 'crate', T(x, y, .36) @ RZ(PI / 2) @ RX(.0)); inst(crate(9), 'crate', T(x, y, .03) @ RZ(PI / 2))
    for i, (x, y, a, c, gd) in enumerate(((11.5, 11.5, -.5, '#C8473A', ['#C8372C', '#E08A2A', '#7FA03C', '#E9C23C']), (13.5, -10.5, -2.1, '#2F7D6B', ['bread', '#8A4FA8', '#E08A2A', 'bread']), (-13., -11., 2.2, '#D9A02E', ['#7FA03C', '#C8372C', '#E9C23C', '#8A4FA8']))):
        me, cr = stall(i, c, gd); Q = T(x, y, .02) @ RZ(a); inst(me, 'stall', Q); [inst(q, 'crate', Q @ T(-.95 + .63 * j, -.42, .91) @ RX(.18)) for j, q in enumerate(cr)]
    [bunting(p, q, sag, 24, i) for i, (p, q, sag) in enumerate((((-23.8, 5, 5.6), (-.5, 2, 6.4), 1.2), ((23.8, 5, 5.6), (.5, 2, 6.4), 1.2), ((-23.8, -6, 5.4), (23.8, -5, 5.4), 1.7), ((-8.7, -26, 5.2), (8.7, -25, 5.2), .9), ((-8.7, -44, 5.2), (8.7, -46, 5.2), .9), ((-8.7, -62, 5.2), (8.7, -64, 5.2), .9)))]
    C = [car(c) for c in ('#C23B30', '#3E7FA8', '#E3C04A', '#EFEDE6', '#5F8A5C')]; [inst(C[i % 5], 'car', T(sg * 3.0, y, -.02) @ RZ(PI if sg > 0 else 0)) for i, (sg, y) in enumerate(((1, -33.5), (-1, -39), (1, -48), (-1, -57.5), (1, -66), (-1, -74), (1, -83)))]
    Fe = fence(); hb = [bush(1), bush(2, fl='#E88FB0'), bush(3, (1.3, .9, .9), '#5F8A3A'), bush(4, fl='#F2E6A0')]
    for i in range(7):
        y = -27.5 - i * 10.2
        for sg in (-1, 1): q = y + (.8 if sg > 0 else 0); [inst(Fe, 'fence', T(sg * 6.95, q + k, .0) @ RZ(-sg * PI / 2)) for k in (-3.4, 3.4)]; scatter(hb, [(sg * (8.1 + r.uniform(0, 3.6)), q + k + r.uniform(-.3, .3), 0) for k in (-4.6, -2.8, 2.9, 4.5)], int(100 + i * 2 + sg), s=(.8, 1.25), name='bush')
    scatter(hb, [(-21.9, -3.0, 0), (21.9, 4.9, 0), (-22, -12.6, 0), (22, -12.4, 0), (-9.6, 19.8, 0), (9.8, 19.8, 0), (-12.4, 20.4, 0), (12.2, 20.4, 0)], 5, s=(1., 1.3), name='bush')
    scatter(TR, [(sg * 7.9, y - 5.2, 0) for y in -27.5 - np.arange(7) * 10.2 for sg in (-1, 1)] + [(-13, 14.5, 0), (14, 16.5, 0), (-15.5, -15.8, 0), (16.5, -15.6, 0)], 6, s=(.78, 1.05), name='tree'); q = r.uniform(size=(420, 2)) * (300, 400) - (150, 200); q = q[((np.abs(q[:, 0]) > 43) | (q[:, 1] > 47) | (q[:, 1] < -100)) & (_pd(q[:, 0], q[:, 1]) > 6) & (np.hypot(*(q - HILL).T) > 15)]; scatter(TR + PN * 2, np.c_[q, height(*q.T)], 7, s=(.8, 1.3), name='tree'); q = np.array([(HILL[0] + R * math.cos(a), HILL[1] + R * math.sin(a)) for R, a in ((13, .2), (15, 1.), (12, 2.0), (16, 2.6), (14, -.5), (17, 3.3))]); scatter(PN, np.c_[q, height(*q.T)], 8, s=(.8, 1.2), name='tree')
    gx = [(sg * (7.1 + i * 1.5), y) for sg in (-1, 1) for i in range(4 if det >= 1 else 2) for y in np.arange(-95, -21, 1.5)]; gx = [(x, y) for x, y in gx if not (abs(x) > 9.9 and abs((-(y) - 27.5) % 10.2) < 3.6)]; hx = [(x, y) for x in np.arange(6, 40, 1.5) for y in np.arange(28, 84, 1.5) if _pd(np.array(x), np.array(y)) > 1.5 and (r.uniform() < (.9 * det if np.hypot(x - HILL[0], y - HILL[1]) < 14 else .45 * det))]; P = np.array(gx + hx); P = P + r.uniform(-.3, .3, P.shape); scatter(G, np.c_[P, height(*P.T) + .02], 9, s=(.85, 1.25), name='grass', up=lambda x, y: (float(height(x - .4, y) - height(x + .4, y)) / .8, float(height(x, y - .4) - height(x, y + .4)) / .8, 1.)); q = np.array([(-26 + 0 * i, 0) for i in range(0)]) ; tz = float(height(*HILL)); tower(T(*HILL, tz) @ RZ(.4)); return dict(top=np.array([*HILL, tz]))
