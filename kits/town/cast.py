"""the people: skeleton and moves from fk/people.py (Person.pose, .grab, .hand ..), everything you see is new: knitted and denim clothes with real folds, sneakers, hands, hair"""
from base import *
import mats as MT, people as PP
from cloth import armM, legM
Z = {k: np.load(HERE + f'/cloth{k}.npz') for k in ('', '_lo')}; Z = {k: {n: z[n] for n in z.files} for k, z in Z.items()}; REST = PP.Person('_rest', '#ffffff', '#ffffff', None, '#000000', '#ffffff', '#ffffff', 1.); PP.PEOPLE.clear(); REST.pose(None, **{**PP.STAND, 'ra': (0, .75, 0, 0), 'la': (0, .75, 0, 0), 'rl': (0, .10, 0), 'll': (0, .10, 0), 'ln': 0, 'cr': 0}); INV = {k: np.linalg.inv(m) for k, m in REST.M.items()}
BT = ('tor', 'ua_r', 'la_r', 'ua_l', 'la_l'); BP = ('hips', 'ul_r', 'll_r', 'ul_l', 'll_l')
def attr(me, n, a):
    t = 'FLOAT' if a.ndim == 1 else 'FLOAT_VECTOR'; q = me.attributes.new(n, t, 'POINT'); q.data.foreach_set('value' if a.ndim == 1 else 'vector', a.astype(np.float32).ravel())
def rbox(sx, sy, sz, r, n=4, taper=None):
    """rounded box centred at 0 as (V, F quads)"""
    m = n + 1; V, F, ix = [], [], {}
    def add(p):
        k = tuple(np.round(p, 6))
        if k not in ix: ix[k] = len(V); V.append(p)
        return ix[k]
    g = lambda s: np.concatenate([np.linspace(-s, -s + r, m), np.linspace(-s + r, s - r, 4)[1:-1], np.linspace(s - r, s, m)]); H = np.array([sx, sy, sz]) / 2
    for ax in range(3):
        a, b = (ax + 1) % 3, (ax + 2) % 3; ga, gb = g(H[a]), g(H[b])
        for sg in (-1, 1):
            I = np.empty((len(ga), len(gb)), int)
            for i, u in enumerate(ga):
                for j, v in enumerate(gb):
                    p = np.zeros(3); p[ax] = sg * H[ax]; p[a] = u; p[b] = v; c = np.clip(p, -(H - r), H - r); d = p - c; L = np.linalg.norm(d); q = c + d / L * r if L > 1e-9 else p; I[i, j] = add(q)
            for i in range(len(ga) - 1):
                for j in range(len(gb) - 1): f = (I[i, j], I[i + 1, j], I[i + 1, j + 1], I[i, j + 1]); F.append(f if sg > 0 else f[::-1])
    V = np.array(V)
    if taper is not None: V = taper(V)
    return V, F
def merge(*P):
    V, F, b = [], [], 0
    for v, f in P: V.append(np.asarray(v, float)); F += [tuple(int(i) + b for i in q) for q in f]; b += len(v)
    return np.concatenate(V), F
def mv(p, M): v, f = p; return (np.c_[v, np.ones(len(v))] @ np.asarray(M).T)[:, :3], f
def shoe():
    """(upper, sole, laces) in the frame of the lower leg; toes along -y"""
    def fit(V): V = V.copy(); k = np.clip((-V[:, 1] - .02) / .22, 0, 1); V[:, 2] -= .045 * k ** 1.5 * (V[:, 2] > 0); V[:, 0] *= 1 - .16 * k ** 2; return V
    up = mv(rbox(.31, .46, .155, .07, 5, fit), T(0, -.055, -.275)); so = mv(rbox(.335, .49, .055, .025, 3, lambda V: V * np.array([1, 1, 1]) * np.c_[1 - .16 * np.clip((-V[:, 1] - .02) / .22, 0, 1) ** 2, np.ones(len(V)), np.ones(len(V))]), T(0, -.055, -.345)); cap = mv(rbox(.27, .15, .07, .032, 4, lambda V: V * np.c_[1 - .2 * np.clip(-V[:, 1] / .07, 0, 1) ** 2, np.ones(len(V)), np.ones(len(V))]), T(0, -.225, -.312)); la = merge(*[mv(rbox(.15 - .008 * i, .022, .014, .006, 2), T(0, -.07 - .038 * i, -.196 - .0125 * i) @ RX(-.28)) for i in range(4)]); return up, merge(so, cap), la
def hand(): return merge(mv(rbox(.215, .23, .20, .062, 5), T(0, 0, -.085)), mv(rbox(.068, .09, .13, .030, 4), T(0, -.118, -.06) @ RX(.35)))
def headm():
    pr = [(.001, .01), (.15, .01), (.20, .022), (.228, .045), (.243, .08), (.248, .12), (.248, .36), (.243, .40), (.228, .435), (.20, .458), (.15, .47), (.001, .47)]; n = 48; V, F = [], []
    for r, z in pr: a = np.linspace(0, 2 * PI, n, endpoint=False); V.append(np.c_[r * np.cos(a), r * np.sin(a), np.full(n, z)])
    F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(pr) - 1) for i in range(n)]; return np.concatenate(V), F
def tris(F): return [tuple(q) if q[3] != q[2] else tuple(q[:3]) for q in F]
def pleats(L, w0, w1, n=22, k=.05, rows=10):
    """a skirt with real pleats, hanging from the waist at z=.10 (frame of the hips)"""
    m = n * 8; a = np.arange(m) / m * 2 * PI; V = []
    for j in range(rows + 1): t = j / rows; r = w0 + (w1 - w0) * t ** .8 + k * t ** .7 * np.sin(a * n) + .02 * t * np.sin(a * 5 + 1); q = (np.abs(np.cos(a)) ** 3 + np.abs(np.sin(a)) ** 3) ** (-1 / 3); V.append(np.c_[np.cos(a) * r * q ** .8, np.sin(a) * r * .80 * q ** .8, np.full(m, .10 - L * t) + .012 * t * np.sin(a * 3)])
    V = np.concatenate(V); return V, [(j * m + (i + 1) % m, j * m + i, (j + 1) * m + i, (j + 1) * m + (i + 1) % m) for j in range(rows) for i in range(m)]
class Body(PP.Person):
    """like people.Person; build() makes the Blender objects, place() puts them where pose() wants them"""
    def look(s, top, pants, hair, hcol, skin, shoes, sleeve='long', skirt=None, lo=False, hood=None, rib=None): s.lk = dict(top=top, pants=pants, hair=hair, hcol=hcol, skin=skin, shoes=shoes, sleeve=sleeve, skirt=skirt, lo=lo, hood=hood); return s
    def build(s):
        L = s.lk; w = s.who; s.O = {}; s.R = {}; s.vis = None; sk = MT.skin(L['skin']); z = Z['_lo' if L['lo'] else '']
        def rig(k, bone, p, m): o = obj(f'{w}.{k}', mesh(f'{w}.{k}', *p), m, 'cast'); s.R[k] = (o, bone); return o
        for g, B, m in (('sw', BT, L['top']), ('pa', BP, L['pants'])):
            V, F, W, R = z[g + '_v'].copy(), z[g + '_f'], z[g + '_w'], z[g + '_r']
            if g == 'pa':
                V = V * np.c_[(lambda k: np.c_[1 - .10 * k, 1 - .16 * k])(sst(R[:, 2], .62, .74)), np.ones(len(V))]
                if L['skirt']: continue
            H1 = np.c_[R, np.ones(len(R))]; t = np.max([-(H1 @ np.linalg.inv(armM(sg)).T)[:, 2] * (R[:, 0] * -sg > .45) for sg in (1, -1)], 0) if g == 'sw' else None
            if g == 'sw' and L['sleeve'] == 'short': F = F[(t < .30)[F].all(1)]
            me = mesh(f'{w}.{g}', V, tris(F) if L['lo'] else F); st = R[:, 2].copy()
            if g == 'sw':
                for sg, i in ((1, 1), (-1, 3)): q = (H1 @ np.linalg.inv(armM(sg)).T)[:, :3]; k = W[:, i] + W[:, i + 1]; st = st * (1 - k) + (1.36 + q[:, 2]) * k
            attr(me, 'rest', R); attr(me, 'st', st); mm = m() if callable(m) else m
            if g == 'sw' and isinstance(mm, (list, tuple)): on = (t > .565) | ((R[:, 2] < .74 - .035) & (np.abs(R[:, 0]) < .46)) | ((R[:, 2] > 1.475) & (np.abs(R[:, 0]) < .2)); fi = on[F].all(1).astype(np.int32)
            else: fi = None; mm = [mm] if not isinstance(mm, (list, tuple)) else mm
            o = obj(me.name, me, mm, 'cast'); fi is not None and me.polygons.foreach_set('material_index', fi)
            lag = np.clip(sst(R[:, 2], 1.0, .70) * (t < .1) * .8 + sst(t, .35, .62) * .7, 0, 1) if g == 'sw' else sst(R[:, 2], .45, .08) * .55
            s.O[g] = dict(o=o, V=np.c_[V, np.ones(len(V))], W=W, B=B, lag=lag[:, None], A=None)
        n_, f_ = headm(); rig('head', 'head', (n_, f_), sk); rig('neck', 'head', mv(rbox(.20, .20, .16, .07), T(0, 0, -.02)), sk); u, so, la = shoe(); ha = hand()
        for c, sg in (('r', 1), ('l', -1)):
            rig('ha' + c, 'ha_' + c, ha, sk); rig('up' + c, 'll_' + c, u, L['shoes'][0]); rig('so' + c, 'll_' + c, so, L['shoes'][1]); rig('la' + c, 'll_' + c, la, L['shoes'][1])
            if L['sleeve'] == 'short': rig('fa' + c, 'la_' + c, mv(rbox(.23, .23, .46, .08), T(0, 0, -.12)), sk); rig('ue' + c, 'ua_' + c, mv(rbox(.23, .23, .30, .08), T(0, 0, -.24)), sk)
            else: rig('wr' + c, 'la_' + c, mv(rbox(.20, .20, .30, .07), T(0, 0, -.22)), sk)
            if L['skirt']: rig('t1' + c, 'ul_' + c, mv(rbox(.27, .27, .44, .08), T(0, 0, -.18)), MT.cotton(L['skirt'][3])); rig('t2' + c, 'll_' + c, mv(rbox(.25, .25, .34, .08), T(0, 0, -.12)), MT.cotton(L['skirt'][3]))
        if L['skirt']: V, F = pleats(L['skirt'][1], .36, L['skirt'][2]); o = rig('skirt', 'hips', (V, F), L['skirt'][0]); attr(o.data, 'rest', V)
        if L['hood']:
            a = np.linspace(-.25 * PI, 1.25 * PI, 26); P = [np.array((.215 * math.cos(q), .02 + .215 * math.sin(q) * .95, .705 + .05 * max(0, math.sin(q)))) for q in a]; V, F = [], []
            for i, p in enumerate(P): q = a[i]; k = .055 + .065 * max(0, math.sin(q)) ** 1.5; d = np.array((math.cos(q), math.sin(q), 0)); V += [p + d * k * math.cos(b) * (1.25 if math.cos(b) > 0 else .7) + np.array((0, 0, k * (1 + .35 * max(0, math.sin(q))) * math.sin(b))) + .006 * math.sin(i * 2.1 + 3 * b) * d for b in np.arange(12) / 12 * 2 * PI]
            for i in range(25): F += [(i * 12 + j, i * 12 + (j + 1) % 12, i * 12 + 12 + (j + 1) % 12, i * 12 + 12 + j) for j in range(12)]
            V = np.array(V); o = rig('hood', 'tor', (V, F), L['hood']); attr(o.data, 'rest', V); p = mv(rbox(.40, .06, .20, .03, 4, lambda V: V * np.c_[1 - .22 * np.clip(V[:, 2] / .1, -1, 1), np.ones((len(V), 2))]), T(0, -.235, .17)); o = rig('pouch', 'tor', p, L['hood']); attr(o.data, 'rest', p[0]); [rig('str%d' % sg, 'tor', mv(rbox(.016, .016, .19, .007, 2), T(sg * .075, -.235, .565) @ RY(sg * .1)), MT.plain('#EFEBE0', .8)) for sg in (-1, 1)]
        if L['hair']:
            V, F = PP._hair(L['hair']); me = mesh(w + '.hair', V, F.astype(np.int64)); c = V - np.array([0, .03, .30]); a = np.arctan2(c[:, 0], c[:, 1] + .02); h = np.hypot(c[:, 0], c[:, 1]); attr(me, 'fl', np.c_[a, np.arctan2(h, c[:, 2] + .25), h]); s.R['hair'] = (obj(me.name, me, L['hcol'] if not isinstance(L['hcol'], str) else MT.hair(L['hcol']), 'cast'), 'hair')
        n = 24; V, U = [], []
        for j in range(2):
            for i in range(n + 1): a = (i / n * 2 - 1) * .86; V.append((.2505 * math.sin(a), -.2505 * math.cos(a), .03 + .42 * j)); U.append((i / n, j))
        s.fo = obj(w + '.face', mesh(w + '.face', V, [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], True, U), None, 'cast'); s.fo.data.materials.append(None); s.R['face'] = (s.fo, 'head'); s.show(False); return s
    def add(s, k, bone, me, m=None): o = obj(f'{s.who}.{k}', me, m, 'cast'); s.R[k] = (o, bone); o.hide_render = True; return s
    def objs(s): return [q['o'] for q in s.O.values()] + [q[0] for q in s.R.values()]
    def show(s, on, but=()):
        if s.vis != on:
            for o in s.objs(): o.hide_render = not on
            s.vis = on
            if not on: 
                for q in s.O.values(): q['A'] = None
    def place(s):
        s.show(True); h = s.at('head'); jump = getattr(s, 'last', None) is None or np.linalg.norm(h - s.last) > .8; s.last = h
        for q in s.O.values():
            P = sum(q['W'][:, i:i + 1] * (q['V'] @ (s.M[b] @ INV[b]).T)[:, :3] for i, b in enumerate(q['B'])); A = q['A']; A = P.copy() if A is None or jump else A + (P - A) * .42; q['A'] = A; d = (A - P) * q['lag']; L_ = np.linalg.norm(d, axis=1, keepdims=True); d *= np.minimum(1, .11 / (L_ + 1e-6)); P = P + d; o = q['o']; o.data.vertices.foreach_set('co', P.astype(np.float32).ravel()); o.data.update()
        for o, b in s.R.values(): o.matrix_world = Matrix(s.M[b].tolist())
        m = MT.decal(f'{HERE}/faces/f_{s.fc}_{s.f}.png'); s.fo.data.materials[0] != m and s.fo.data.materials.__setitem__(0, m); return s
def body(who, size=1., fc=None, **look): b = Body(who, '#ffffff', '#ffffff', None, '#000000', '#ffffff', '#ffffff', size); b.fc = fc or who; return b.look(**look)
def jake(): return body('jake', top=lambda: [MT.knit('#EDE6D6', '#23283C', 4.6, .0, .5), MT.knit('#23283C')], pants=lambda: MT.denim(), hair='classic', hcol='#5A3622', skin='#EDB98A', shoes=(MT.cotton('#2E3448'), MT.rubber('#F2F0EA')))
SH = lambda c='#F2F0EA', d='#F2F0EA': (MT.cotton(c), MT.rubber(d))
def mum(): return body('mum', top=lambda: [MT.knit('#C98A3A'), MT.knit('#A86E28')], pants=None, hair='bun', hcol='#6B3F26', skin='#F0C09A', shoes=SH('#5A3A2C', '#3A2A22'), skirt=(MT.cotton('#3F5F6E'), .52, .50, '#4A3A34'))
def _bag(b, n): return b.mesh(n)
def mayor():
    import bville as TW
    p = body('mayor', top=lambda: [MT.cotton('#8E1F2C'), MT.cotton('#F1ECE0')], pants=lambda: MT.cotton('#23222A'), hair='short', hcol='#B9B2A6', skin='#EDB596', shoes=SH('#1E1C20', '#141416'), hood=MT.cotton('#F1ECE0')).build(); B = TW.Bag(); k = MT.plain('#17161A', .7); B.rev(k, [(.001, .42), (.40, .42), (.41, .435), (.40, .45), (.262, .455), (.255, .50), (.265, .86), (.255, .88), (.001, .885)], 34); B.rev(MT.canvas('#B8922E', '#C9A640', n=.01), [(.266, .458), (.268, .53)], 34); p.add('hat', 'head', B.mesh('hat')); B = TW.Bag(); g = MT.metal('#E0B040', .22); n = 24
    for i in range(n): a = PI * (.08 + .84 * i / (n - 1)); B.rev(g, [(.012, -.016), (.034, -.016), (.034, .016), (.012, .016), (.012, -.016)], 10, T(.30 * math.cos(a), -.262 - .02 * math.sin(a), .66 - .36 * math.sin(a)) @ RX(PI / 2) @ RZ(a))
    B.rev(g, [(.001, .03), (.07, .03), (.09, .015), (.09, -.01), (.001, -.01)], 22, T(0, -.285, .24) @ RX(PI / 2)); p.add('chain', 'tor', B.mesh('chain')); return p
def baker():
    import bville as TW
    p = body('baker', top=lambda: MT.cotton('#F0EBDD'), pants=lambda: MT.denim('#4A4440', '#8A8278'), hair='short', hcol='#A8692E', skin='#E8AE84', shoes=SH('#3A3430', '#EDE8DC'), sleeve='short').build(); B = TW.Bag(); c = MT.cotton('#A83E32'); n = 20; X = np.linspace(-.35, .35, n); V = [(x * (1 - .28 * (z > .35)), -.262 - .012 * math.sin(x * 22) * (z < .3) - .02 * (z < .05), z) for z in np.linspace(-.34, .56, 14) for x in X]; me = mesh('apron', V, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(13) for i in range(n - 1)]); attr(me, 'rest', np.array(V)); p.add('apron', 'tor', me, c); m = 40; a = np.arange(m) / m * 2 * PI; V, F = [], []
    for z, r_, k in ((.40, .262, 0), (.50, .264, 0), (.52, .30, .012), (.60, .345, .022), (.68, .33, .022), (.73, .22, .02), (.745, .02, 0)): V.append(np.c_[(r_ + k * np.sin(a * 10)) * np.cos(a), (r_ + k * np.sin(a * 10)) * np.sin(a), np.full(m, z)])
    V = np.concatenate(V); F = [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for j in range(6) for i in range(m)]; me = mesh('toque', V, F); attr(me, 'rest', V); p.add('toque', 'head', me, MT.cotton('#F6F2E8')); return p
def bell(): return body('bell', top=lambda: [MT.cotton('#3F6B4A'), MT.cotton('#335A3E')], pants=lambda: MT.denim('#5A4A38', '#A08E74'), hair='cap_hat', hcol=MT.cotton('#D9A83A'), skin='#C98E62', shoes=SH('#EDE8DC'), hood=MT.cotton('#3F6B4A'))
_T = [('#D9583F', 0), ('#E9C24A', 1), ('#5F9FC0', 0), ('#7FB069', 1), ('#E58FA8', 0), ('#F2EDE0', 1), ('#8E6BB0', 0), ('#D98032', 1), ('#3E78B0', 0), ('#4F9A8E', 1), ('#B8463C', 1), ('#2E3A5A', 0)]
def crowd(n, seed=4):
    r = np.random.default_rng(seed); out = []; H = ['messy', 'long', 'short', 'pony', 'beanie', 'bob', 'classic', 'long2', 'messy', 'pig', 'cap_hat', 'bun', 'short', 'bob']; K = ['#F2C8A4', '#96603E', '#E8B08A', '#7A4A34', '#C98E62', '#EFC09A']; HC = ['#2A1E1A', '#5A3622', '#D9A24A', '#8A4A2A', '#3A2A22', '#C9702E']
    for i in range(n):
        c, h = _T[i % 12]; c2 = _T[(i * 5 + 3) % 12][0]; kn = i % 4 == 0; sh = i % 5 == 2; hr = H[i % 14]; gl = hr in ('long', 'pony', 'bob', 'long2', 'pig', 'bun'); sk = gl and i % 2 == 1; top = (lambda c=c, c2=c2: [MT.knit(c, '#F2EDE0', 3.2), MT.knit(c)]) if kn else (lambda c=c: [MT.cotton(c), MT.cotton(c)]); p = body(f'c{i}', top=top, pants=None if sk else (lambda i=i: [MT.denim(), MT.denim('#1F2430', '#5A6478'), MT.cotton('#8A7650'), MT.denim('#5A7FA8', '#B5CCE0')][i % 4]), hair=hr, hcol=MT.cotton(c2) if hr in ('beanie', 'cap_hat') else HC[(i * 5 + 1) % 6], skin=K[(i * 5) % 6], shoes=SH(['#F2F0EA', '#2B2B33', '#C8473A', '#EDE2C8'][i % 4]), sleeve='short' if sh else 'long', skirt=(MT.cotton(c2), .44, .47, ['#2B2B33', '#F2EDE0'][i % 2]) if sk else None, lo=True, hood=MT.cotton(c) if h and not kn and not sh else None, size=float(r.uniform(.94, 1.05))); p.fc = 'crowd%d' % (i % 4 + 1); out.append(p.build())
    return out
