"""'FOUR SEASONS' (29 Dec 2026): in this city every love lasts four seasons.  python film.py shots | dry | still p01:.5,.. W SPP | render W SPP PART PARTS"""
import sys, os, json, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from scene import *
import words as WD
from words import at, ate
FPS = 24; TOTAL = WD.TOTAL; MK = WD.MK
EZ = dict(io=ease, lin=lambda x: x, out=lambda x: 1 - (1 - clamp(x)) ** 3, inn=lambda x: x ** 3, back=lambda x: 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2, hold=lambda x: 0.)
def mix(a, b, k): return tuple(p + (q - p) * k for p, q in zip(a, b)) if isinstance(a, tuple) else (a if k < .5 else b) if isinstance(a, str) else a + (b - a) * k
def keys(u, K):
    """K = [(time, pose dict, ease into it)]; a pose keeps what it does not mention"""
    cur = {}; full = []
    for t, d, *e in K: cur = dict(cur, **d); full.append((t, cur, e[0] if e else 'io'))
    if u <= full[0][0]: return dict(full[0][1])
    for (t0, a, _), (t1, b, e) in zip(full[:-1], full[1:]):
        if u < t1: k = EZ[e]((u - t0) / (t1 - t0)); return {q: mix(a.get(q, b[q]), b[q], k) for q in b}
    return dict(full[-1][1])
def L3(a, b, k): return tuple(p + (q - p) * k for p, q in zip(a, b))
def shake(u, u0, amp=.12, dec=5.5): v = u - u0; return (0, 0, 0) if v < 0 else tuple(amp * math.exp(-v * dec) * math.sin(v * w + p) for w, p in ((71, .3), (83, 1.9), (97, .8)))
def cam(eye, tgt, fov, sh=(0, 0, 0), **kw): camera(tuple(a + b for a, b in zip(eye, sh)), tuple(a + b * .5 for a, b in zip(tgt, sh)), fov, **kw)
def yawto(p, q): return math.atan2(q[0] - p[0], -(q[1] - p[1]))
def ramp(x, a, b): return clamp((x - a) / (b - a))
# ---------------------------------------------------------------- the cast
SKM = lambda c: mat('skin' + c, c, .5, spec=.35)
MATS['skin'].node_tree.nodes[MATS['skin']['_b']].inputs['Base Color'].default_value = hexc('#EDB98A'); FAIR = SKM('#EFBE96'); WHITE = plain('#F4EEE6'); YEL = '#F2BE14'
short = lambda top, sk: (lambda nm, off: top(nm, off) if nm[0] in 'ue' else sk)
WHITE2 = plain('#F6F2EC'); SKY = '#8CC6F2'
J = Av('jake', shirt, JEAN, 'classic', '#5A3622')
HA = Av('hana', plain(SKY), FAIR, 'long', '#4A2A1C', skin=FAIR, shoe=mat('hsh', '#FFFFFF', .4), sleeve=short(plain(SKY), FAIR), skirt=(SKY, .44, .58))
_hb = box('hback', (.58, .17, .76), MATS['hair#4A2A1C'], HA.head, (0, .275, .09), .08); HA.parts.append(_hb)
GP = Av('gramps', plain('#8A5A3C'), pant('#4A4E5C'), 'short', '#D6D6DC', skin=SKM('#F0C8A6'), shoe=mat('gsh', '#4A3226', .5))
GL = Av('granny', plain('#9A7AB8'), FAIR, 'bun', '#E2E0E8', skin=SKM('#F2CFB2'), shoe=mat('glsh', '#5A3E6E', .5), sleeve=plain('#9A7AB8'), skirt=('#8A6AA8', .50, .56))
C1 = Av('c1', plain('#E0A030'), pant('#3B4A2E'), 'beanie', '#2D7E9E', skin=SKM('#A86F48'))
C2 = Av('c2', plain('#4FA08C'), pant('#46506E'), 'pony', '#B4472A')
CAST = [J, HA, GP, GL, C1, C2]
STAND = dict(ra=(.08, .10, .20, 0), la=(.08, .10, .20, 0), rl=(-.04, .06, .05), ll=(.06, .06, .05), cr=.0, ln=.02, tw=0., sd=0., hy=0., hp=0., hr=0., roll=0., flip=0., x=0., y=0., z=0., yaw=0., face='calm', size=1.)
SIT = dict(z=-.06, rl=(1.48, .06, 1.45), ll=(1.48, .06, 1.45), ln=.12)
COLD = dict(ra=(.72, -.66, 1.50, 0), la=(.62, -.66, 1.50, 0))                                      # arms wrapped round the chest
UMB = dict(ra=(.62, .02, 1.35, 0))                                                                  # an umbrella held up in the right hand
def walk(w, a=.55, arms=True):
    s, c = math.sin(w), math.cos(w); d = dict(rl=(a * s, .05, .12 + .9 * a * max(0, c)), ll=(-a * s, .05, .12 + .9 * a * max(0, -c)), z=.05 * a * abs(c), tw=.10 * a * s)
    if arms: d.update(ra=(-a * s * 1.0, .10, .30, 0), la=(a * s * 1.0, .10, .30, 0))
    return d
def br(T, k=1.): return .008 * k * math.sin(T * 2.6)                                               # breathing
def hold(av, k='r', fwd=(0, 0, 0)): return (av.root.matrix_basis @ Vector((0, 0, 0)), av.hand(k) @ Vector((0, 0, -.06)))[1] + Vector(fwd)
# ---------------------------------------------------------------- props
G = {}
def group(name):
    def d(f): n0 = set(bpy.data.objects); r = joint(name); f(r); G[name] = (r, [o for o in bpy.data.objects if o not in n0 and o.type in ('MESH', 'LIGHT')]); return f
    return d
def put(name, M):
    r, P = G[name]; r.matrix_basis = M if isinstance(M, Matrix) else TR(*M)
    for o in P: o.hide_render = False
@group('flow')
def _(r):
    lathe('pp', [(.03, -.30), (.17, .14), (.15, .14), (.02, -.28)], mat('paper', '#F2E6D0', .8, bump=.3), r, n=14); rg = np.random.default_rng(3)
    for i in range(11): a = i * 2.4; q = .15 * math.sqrt(i / 11); p = (q * math.cos(a) * 1.2, q * math.sin(a) * 1.2, .20 + .12 * (1 - q * 5) + .04 * rg.uniform()); sph('fl', .075, mat('fl%d' % (i % 3), ['#F06A8A', '#FFFFFF', '#E0364E'][i % 3], .6), r, p, (1, 1, .75)); sph('fc', .03, mat('fcen', '#FFD040', .6), r, (p[0], p[1], p[2] + .045))
@group('bench')
def _(r):
    w = mat('bw', '#8A5A34', .7, bump=.4, bscale=20); [box('sl', (2.0, .13, .06), w, r, (0, -.18 + .17 * i, .47), .02) for i in range(3)]; [box('bk', (2.0, .05, .13), w, r, (0, .30, .74 + .20 * i), .02) for i in range(2)]
    for x in (-.85, .85): box('lg', (.08, .5, .46), MATS['iron'], r, (x, .02, .23), .02); box('ps', (.08, .06, .60), MATS['iron'], r, (x, .34, .72), .02)


# ================================================================ the park on the hill: one tree, one bench, four seasons.  everything stands at x = PX
PX = 300.
def pz(x, y): r = math.hypot(x, y - 1); return -.016 * max(0., r - 6.5) ** 1.55 + .012 * math.sin(x * 1.3) * math.cos(y * .9) * min(1., r / 3)
def ramp_mat(name, cols, rough=.7, bump=0.):
    # one colour per little leaf or blade
    m = mat(name, cols[0], rough, bump=bump, bscale=30, spec=.25); nt = m.node_tree; b = nt.nodes[m['_b']]; g = nt.nodes.new('ShaderNodeNewGeometry'); r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements.new(.5); [setattr(e, 'color', hexc(c)) for e, c in zip(r.color_ramp.elements, cols)]; [setattr(e, 'position', p) for e, p in zip(r.color_ramp.elements, (0., .5, 1.))]; nt.links.new(g.outputs['Random Per Island'], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs['Base Color']); m['_r'] = r.name; return m
def recol(m, cols): [setattr(e, 'color', hexc(c)) for e, c in zip(m.node_tree.nodes[m['_r']].color_ramp.elements, cols)]
LEAFM = ramp_mat('leafm', ('#F7B6CF', '#FBD9E6', '#E98BB0'), .6); PUFFM = mat('puffm', '#E08CB0', .95, bump=.9, bscale=5., spec=.05); GRASSM = ramp_mat('grassm', ('#6FA84A', '#8CC45A', '#4F8A38'), .7); LITM = ramp_mat('litm', ('#F7B6CF', '#FBD9E6', '#E98BB0'), .7); SNOWM = mat('snowm', '#F2F6FF', .55, bump=.5, bscale=14.); BARK = mat('bark', '#5E4032', .85, bump=1., bscale=9.)
_ln = LEAFM.node_tree; _lb = _ln.nodes[LEAFM['_b']]; _lg = _ln.nodes.new('ShaderNodeNewGeometry'); _l1 = _ln.nodes.new('ShaderNodeMath'); _l1.operation = 'MULTIPLY'; _l1.inputs[1].default_value = 17.3; _l2 = _ln.nodes.new('ShaderNodeMath'); _l2.operation = 'FRACT'; _l3 = _ln.nodes.new('ShaderNodeMath'); _l3.operation = 'LESS_THAN'; _l3.inputs[1].default_value = 2.; _ln.links.new(_lg.outputs['Random Per Island'], _l1.inputs[0]); _ln.links.new(_l1.outputs[0], _l2.inputs[0]); _ln.links.new(_l2.outputs[0], _l3.inputs[0])
def bloomed(b):
    # leaves come out one by one
    if b is None: [_ln.links.remove(l) for l in list(_ln.links) if l.to_node == _lb and l.to_socket.name == 'Alpha']; _lb.inputs['Alpha'].default_value = 1.; SC.cycles.transparent_max_bounces = 8
    else: _ln.links.new(_l3.outputs[0], _lb.inputs['Alpha']); _l3.inputs[1].default_value = b; SC.cycles.transparent_max_bounces = 40
GM = mat('groundm', '#6FA04A', .8, bump=.5, bscale=16.); _nt = GM.node_tree; _b = _nt.nodes[GM['_b']]; _tc = _nt.nodes.new('ShaderNodeTexCoord'); _n1 = _nt.nodes.new('ShaderNodeTexNoise'); _n1.inputs['Scale'].default_value = .9; _n1.inputs['Detail'].default_value = 4; _nt.links.new(_tc.outputs['Object'], _n1.inputs['Vector']); _m1 = _nt.nodes.new('ShaderNodeMix'); _m1.data_type = 'RGBA'; _r1 = _nt.nodes.new('ShaderNodeMapRange'); _r1.inputs['From Min'].default_value = .35; _r1.inputs['From Max'].default_value = .65; _nt.links.new(_n1.outputs[0], _r1.inputs['Value']); _nt.links.new(_r1.outputs[0], _m1.inputs[0])
_n2 = _nt.nodes.new('ShaderNodeTexNoise'); _n2.inputs['Scale'].default_value = .75; _n2.inputs['Detail'].default_value = 3; _nt.links.new(_tc.outputs['Object'], _n2.inputs['Vector']); _r2 = _nt.nodes.new('ShaderNodeMapRange'); _r2.inputs['From Min'].default_value = .9; _r2.inputs['From Max'].default_value = .96; _nt.links.new(_n2.outputs[0], _r2.inputs['Value']); _m2 = _nt.nodes.new('ShaderNodeMix'); _m2.data_type = 'RGBA'; _m2.inputs[7].default_value = hexc('#F0F5FF'); _nt.links.new(_r2.outputs[0], _m2.inputs[0]); _nt.links.new(_m1.outputs[2], _m2.inputs[6]); _nt.links.new(_m2.outputs[2], _b.inputs['Base Color'])
def ground(a, b, snow): _m1.inputs[6].default_value = hexc(a); _m1.inputs[7].default_value = hexc(b); t = 1.02 - 1.0 * snow; _r2.inputs['From Min'].default_value = t - .05; _r2.inputs['From Max'].default_value = t
PARK = {k: [] for k in ('base', 'puff', 'grass', 'litter', 'snow', 'lights', 'hearts')}
def keep(k, *o): PARK[k] += o; return o[0]
def tube(name, pts, rad, m, n=12):
    V, F = [], []; pts = [Vector(p) for p in pts]
    for i, p in enumerate(pts):
        d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized(); q = d.to_track_quat('Z', 'Y').to_matrix(); V += [tuple(p + q @ Vector((rad[i] * math.cos(a / n * 2 * PI), rad[i] * math.sin(a / n * 2 * PI), 0))) for a in range(n)]
    F = [(k * n + a, k * n + (a + 1) % n, (k + 1) * n + (a + 1) % n, (k + 1) * n + a) for k in range(len(pts) - 1) for a in range(n)] + [tuple(range((len(pts) - 1) * n, len(pts) * n))]; me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); smooth(me); return obj(name, me, m)
def quads(name, P_, N_, size, m, rg, parent=None, flat=.0):
    V, F = [], []
    for p, n_ in zip(P_, N_):
        n_ = (Vector(n_) + Vector(rg.normal(0, .55, 3)) * (1 - flat)).normalized(); t = n_.orthogonal().normalized(); t = (Matrix.Rotation(rg.uniform(0, 6.28), 3, n_) @ t); b_ = n_.cross(t); s_ = size * rg.uniform(.7, 1.25); p = Vector(p); k = len(V); V += [tuple(p - t * s_), tuple(p + b_ * s_ * .55 + n_ * s_ * .12), tuple(p + t * s_), tuple(p - b_ * s_ * .55 + n_ * s_ * .12)]; F.append((k, k + 1, k + 2, k + 3))
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); return obj(name, me, m, parent)
TX, TY = 1.15, 1.75                                                                                  # the tree
def build_park():
    rg = np.random.default_rng(11); n = 70; V = []; F = []
    xs = np.sign(np.linspace(-1, 1, n)) * np.abs(np.linspace(-1, 1, n)) ** 2.2 * 60
    for y in xs + 4:
        for x in xs: V.append((PX + x, y, pz(x, y)))
    F = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)]; me = bpy.data.meshes.new('hill'); me.from_pydata(V, [], F); smooth(me); keep('base', obj('hill', me, GM))
    V, F = [], []                                                                                     # grass blades
    for i in range(15000):
        r = 9.5 * math.sqrt(rg.uniform()); a = rg.uniform(0, 6.28); x, y = r * math.cos(a), r * math.sin(a) + .2; h = rg.uniform(.05, .15) * (1 + .5 * (r > 5)); t = rg.uniform(0, 6.28); w = .012; lx, ly = rg.normal(0, .035, 2); z = pz(x, y); k = len(V); V += [(PX + x - w * math.cos(t), y - w * math.sin(t), z), (PX + x + w * math.cos(t), y + w * math.sin(t), z), (PX + x + lx, y + ly, z + h)]; F.append((k, k + 1, k + 2))
    me = bpy.data.meshes.new('grass'); me.from_pydata(V, [], F); keep('grass', obj('grass', me, GRASSM))
    P_ = []; [P_.append((lambda r, a: (PX + r * math.cos(a), 1. + r * math.sin(a) * .9, pz(r * math.cos(a), 1. + r * math.sin(a) * .9) + rg.uniform(.02, .10)))(7. * rg.uniform() ** .7, rg.uniform(0, 6.28))) for _ in range(1500)]; keep('litter', quads('litter', P_, [(0, 0, 1)] * len(P_), .06, LITM, rg, None, .55))
    b0 = (PX + TX, TY, -.25); T_ = [b0, (PX + TX + .02, TY, .6), (PX + TX - .06, TY + .05, 1.7), (PX + TX + .05, TY, 2.7), (PX + TX - .10, TY + .1, 3.5)]; keep('base', tube('trunk', T_, [.50, .34, .29, .25, .20], BARK, 18))
    for i in range(6): a = i * 1.05 + .3; keep('base', tube('root', [(PX + TX + .15 * math.cos(a), TY + .15 * math.sin(a), .45), (PX + TX + .48 * math.cos(a), TY + .48 * math.sin(a), .10), (PX + TX + .95 * math.cos(a), TY + .95 * math.sin(a), -.08)], [.17, .12, .05], BARK, 10))
    caps = []
    def grow(p, d, L, r, lv):
        p = Vector(p); d = Vector(d).normalized(); q = p + d * L; mid = p + d * L * .5 + Vector(rg.normal(0, .07 * L, 3)); keep('base', tube('br', [p, mid, q], [r, r * .82, r * .62], BARK, 8)); caps.append((mid, q, r * .75))
        if lv: [grow(q, d * .9 + Vector((rg.normal(0, .55), rg.normal(0, .55), rg.uniform(-.05, .5))), L * rg.uniform(.62, .82), r * .60, lv - 1) for _ in range(3 if lv > 1 else 2)]
    top = T_[-1]
    for a, up, L in ((3.3, .55, 1.6), (4.7, .45, 1.5), (.2, .6, 1.4), (1.5, .7, 1.4), (2.4, 1.1, 1.3), (5.6, 1.0, 1.3)): grow((top[0], top[1], top[2] - .25 * rg.uniform()), (math.cos(a), math.sin(a) * .8, up), L, .13, 2)
    keep('base', tube('br', [(PX + TX - .05, TY, 2.35), (PX + TX - .75, TY - .35, 2.95), (PX + TX - 1.55, TY - .5, 3.15)], [.12, .09, .05], BARK, 8)); caps.append((Vector((PX + TX - .75, TY - .35, 2.95)), Vector((PX + TX - 1.55, TY - .5, 3.15)), .08))
    C = [(-2.6, -.6, 3.9, .80), (-1.9, -.2, 4.5, .95), (-1.2, -.9, 4.0, .85), (-.3, -.9, 4.2, .95), (.6, -.8, 4.1, .9), (1.5, -.3, 4.2, .95), (2.2, .2, 3.9, .8), (-1.6, .8, 4.2, .9), (-.5, 1.1, 4.4, 1.), (.8, 1.0, 4.4, 1.), (1.7, .9, 4.6, .85), (-2.2, .4, 5.1, .85), (-1.2, -.2, 5.3, 1.05), (0., -.3, 5.3, 1.1), (1.2, .0, 5.3, 1.05), (2.1, .4, 5.0, .8), (-.7, .5, 6.1, .95), (.5, .4, 6.2, 1.), (1.3, .5, 5.9, .8), (-1.6, .3, 5.9, .75), (-.1, .2, 6.8, .75), (-3.0, .2, 4.3, .6), (2.7, .5, 4.5, .6), (-2.1, -1.0, 3.6, .55), (.2, -1.4, 3.7, .6), (1.2, -1.2, 3.6, .55)]
    for i, (x, y, z, r) in enumerate(C):
        e = joint('puffj', None, (PX + TX + x * .95, TY + y, z)); e['t'] = float(rg.uniform()); o = sph('puff', r * .93, PUFFM, e, (0, 0, 0), (1, 1, .82)); d = o.modifiers.new('d', 'SUBSURF'); d.levels = d.render_levels = 1; m_ = int(1150 * r * r); N_ = rg.normal(0, 1, (m_, 3)); N_ /= np.linalg.norm(N_, axis=1)[:, None]; l = quads('lf', [(n_[0] * r * .97, n_[1] * r * .97, n_[2] * r * .97 * .82) for n_ in N_ * rg.uniform(.97, 1.12, (m_, 1))], N_, .098, LEAFM, rg, e); PARK['puff'] += [(e, [o, l])]
    for a, b_, r in caps:                                                                             # snow lying on the branches
        d = (b_ - a); keep('snow', sph('sc', 1., SNOWM, None, (a + b_) / 2 + Vector((0, 0, r * .9)), (.001, .001, .001))); o = PARK['snow'][-1]; q = d.normalized().to_track_quat('X', 'Z').to_matrix().to_4x4(); o.matrix_local = TR((a + b_) / 2 + Vector((0, 0, r * .75))) @ q @ Matrix.Diagonal((d.length * .62, r * 1.15, r * .75, 1))
    for x, y, s_ in ((-2.2, 1.6, .7), (2.6, .6, .55), (1.2, 1.1, .5), (-1.6, 3.4, .9), (2.4, 3.0, 1.1), (-2.7, -.6, .5), (2.1, -1.4, .35)): keep('snow', sph('dr', s_, SNOWM, None, (PX + x, y, pz(x, y) - s_ * .12), (1.5, 1.1, .42)))
    keep('snow', box('bs', (1.96, .46, .09), SNOWM, None, (PX, .0, .545), .045)); keep('snow', box('bs2', (1.98, .09, .07), SNOWM, None, (PX, .30, 1.10), .034))
    ir = MATS['iron']; keep('base', cyl('lp', .055, 3.1, ir, None, (PX - 1.75, 1.35, 1.55), .02), cyl('lpb', .13, .22, ir, None, (PX - 1.75, 1.35, .10), .04), box('lpt', (.40, .40, .07), ir, None, (PX - 1.75, 1.35, 3.52), .02), box('lpu', (.34, .34, .05), ir, None, (PX - 1.75, 1.35, 3.10), .02), box('lpg', (.26, .26, .36), mat('plamp', '#FFE0A0', .4, emis=1., ecol='#FFB45A'), None, (PX - 1.75, 1.35, 3.31), .03))
    B0 = [((-1.75, 1.35, 3.05), (1.05, 1.45, 3.05), .55, 13), ((-1.75, 1.35, 3.0), (2.6, -.6, 3.3), .75, 17)]
    for p, q, sag, k in B0:
        pts = [(PX + p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t, p[2] + (q[2] - p[2]) * t - sag * 4 * t * (1 - t)) for t in np.linspace(0, 1, k)]; keep('lights', tube('wr', pts, [.008] * k, mat('wrm', '#20222C', .6), 5)); [keep('lights', sph('bu', .055, mat('pbulb', '#FFE2A0', .4, emis=9., ecol='#FFB858'), None, (x, y, z - .07))) for x, y, z in pts[1:-1]]
    for i in range(6):                                                                                # six years cut into the bark
        x, z = PX + TX - .14 + .20 * (i % 2), 1.72 - .24 * (i // 2); hv = [(.05 * (16 * math.sin(t) ** 3) / 16, .05 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 15) for t in np.linspace(0, 2 * PI, 25)[:-1]]; me = bpy.data.meshes.new('ht'); y_ = TY - .305 + .02 * abs(i % 2 - .3); me.from_pydata([(x + a * 1.5, y_, z + b_ * 1.5) for a, b_ in hv], [], [tuple(range(24))]); o = obj('ht', me, mat('cut', '#F2D2A0', .7)); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .03; keep('hearts', o)
build_park()
# ---- the city below
CM = []
def citym(i, wall, lit):
    m = mat(f'city{i}', wall, .8); nt = m.node_tree; b = nt.nodes[m['_b']]; tc = nt.nodes.new('ShaderNodeTexCoord'); sp_ = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sp_.inputs[0]); ad = nt.nodes.new('ShaderNodeMath'); nt.links.new(sp_.outputs['X'], ad.inputs[0]); nt.links.new(sp_.outputs['Y'], ad.inputs[1]); cb = nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(ad.outputs[0], cb.inputs[0]); nt.links.new(sp_.outputs['Z'], cb.inputs[1])
    bk = nt.nodes.new('ShaderNodeTexBrick'); bk.offset = 0.; bk.inputs['Scale'].default_value = 1.; bk.inputs['Brick Width'].default_value = .85; bk.inputs['Row Height'].default_value = 1.05; bk.inputs['Mortar Size'].default_value = .24; bk.inputs['Mortar Smooth'].default_value = 0.; bk.inputs['Bias'].default_value = -.1; bk.inputs['Color1'].default_value = hexc(lit); bk.inputs['Color2'].default_value = (0, 0, 0, 1); bk.inputs['Mortar'].default_value = (0, 0, 0, 1); nt.links.new(cb.outputs[0], bk.inputs['Vector']); nt.links.new(bk.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 0.; CM.append(m); return m
for i_, (w_, l_) in enumerate((('#4A5478', '#FFC46A'), ('#5E688C', '#FFD890'), ('#7A84A6', '#FFE6B0'))): citym(i_, w_, l_)
_rg = np.random.default_rng(8)
for row, (y, h0, h1, k) in enumerate(((27, 4, 10, 17), (37, 7, 16, 17), (50, 11, 24, 16))):
    for i in range(k): w = _rg.uniform(2.6, 4.4); h = _rg.uniform(h0, h1) * (1.25 if abs(i - k * .33) < 1.5 else 1.); x = (i - k / 2 + .5) * 3.6 * (1 + .12 * row) + _rg.uniform(-.5, .5); keep('base', box('bd', (w, w * .8, h), CM[row], None, (PX + x, y + _rg.uniform(-2, 2), -7.5 + h / 2), 0)); _rg.uniform() < .35 and keep('base', cyl('an', .05, 2.2, MATS['iron'], None, (PX + x, y, -7.5 + h + 1.), 0, None, 8))
HZ = mat('haze', '#FFFFFF', 1.); _h = HZ.node_tree; _o = [q for q in _h.nodes if q.type == 'OUTPUT_MATERIAL'][0]; _tr = _h.nodes.new('ShaderNodeBsdfTransparent'); _em = _h.nodes.new('ShaderNodeEmission'); _mx = _h.nodes.new('ShaderNodeMixShader'); _hc = _h.nodes.new('ShaderNodeTexCoord'); _hs = _h.nodes.new('ShaderNodeSeparateXYZ'); _hr = _h.nodes.new('ShaderNodeMapRange'); _h.links.new(_hc.outputs['Object'], _hs.inputs[0]); _h.links.new(_hs.outputs['Z'], _hr.inputs['Value']); _hr.inputs['From Min'].default_value = -8.; _hr.inputs['From Max'].default_value = 10.; _hr.inputs['To Min'].default_value = .62; _hr.inputs['To Max'].default_value = 0.; _h.links.new(_hr.outputs[0], _mx.inputs[0]); _h.links.new(_tr.outputs[0], _mx.inputs[1]); _h.links.new(_em.outputs[0], _mx.inputs[2]); _h.links.new(_mx.outputs[0], _o.inputs[0])
_me = bpy.data.meshes.new('hz'); _me.from_pydata([(PX - 60, 22, -9), (PX + 60, 22, -9), (PX + 60, 22, 12), (PX - 60, 22, 12)], [], [(0, 1, 2, 3)]); keep('base', obj('hz', _me, HZ))
PLL = [light(f'pl{i}', 'POINT', p, 0, '#FFB45A', .2) for i, p in enumerate(((PX - 1.75, 1.35, 3.3), (PX - .4, .6, 2.5), (PX + 1.4, -.2, 2.6)))]
# ---- small things
@group('cupa')
def _cup(r): lathe('cu', [(.075, 0), (.10, .26), (.09, .26), (.07, .02)], mat('cupw', '#FBF7F0', .5), r); lathe('cs', [(.083, .06), (.098, .19), (.101, .19), (.086, .06)], mat('cups', '#B0733E', .8, bump=.4), r); cyl('cl', .104, .035, mat('cupl', '#3A2A22', .4), r, (0, 0, .268), .012)
for n_ in ('cupb', 'cupc', 'cupd'): group(n_)(_cup)
@group('fries')
def _(r):
    box('fb', (.24, .12, .26), mat('fbox', '#D8232F', .5), r, (0, 0, .0), .02); rg = np.random.default_rng(2); [box('ff', (.035, .035, .30), mat('fry', '#F6C445', .6), r, (-.09 + .045 * (i % 5), -.03 + .05 * (i // 5), .16 + .05 * rg.uniform()), .008, RY(rg.uniform(-.2, .2))) for i in range(10)]
@group('fry1')
def _(r): box('ff', (.04, .04, .30), MATS['fry'], r, (0, 0, .08), .008)
@group('ball')
def _(r): o = sph('bl', .16, SNOWM, r); [sph('b2', .05, SNOWM, r, (.13 * math.cos(i * 2.4) * math.sin(1 + i), .13 * math.sin(i * 2.4) * math.sin(1 + i), .11 * math.cos(1 + i))) for i in range(9)]
CARTTX = []
def _cup_at(r, x, y, z): lathe('cu', [(.075, 0), (.10, .26), (.09, .26), (.07, .02)], mat('cupw', '#FBF7F0', .5), r, (x, y, z)); cyl('cl', .104, .035, mat('cupl', '#3A2A22', .4), r, (x, y, z + .268), .012)
@group('cart')
def _(r):
    w, d, g_ = mat('cartw', '#2F7F6E', .55, bump=.25, bscale=14), mat('cartd', '#7A4E30', .6, bump=.3, bscale=16), MATS['iron']; box('cb', (1.9, .85, .95), w, r, (0, 0, .62), .05); box('ct', (2.05, 1.0, .08), d, r, (0, 0, 1.13), .02)
    for x in (-.92, .92): cyl('cp', .03, 1.35, g_, r, (x, -.38, 1.82), .005); cyl('cp', .03, 1.35, g_, r, (x, .38, 1.82), .005)
    for i in range(8): box('aw', (.27, 1.35, .05), mat('aw%d' % (i % 2), ['#F6F0E4', '#D8433A'][i % 2], .7), r, (-.94 + .27 * i, -.10, 2.52), .01, RX(-.22)); lathe('av', [(.001, -.02), (.135, 0), (.135, .10), (.001, .12)], MATS['aw%d' % (i % 2)], r, (-.94 + .27 * i, -.755, 2.30), 12, Matrix.Diagonal((1, .25, 1, 1)))
    for s_ in (-1, 1): cyl('wh', .26, .08, mat('whl', '#2A2430', .5), r, (s_ * .62, -.46, .27), .02, RX(PI / 2)); cyl('wh2', .07, .10, d, r, (s_ * .62, -.47, .27), .01, RX(PI / 2))
    box('mc', (.55, .42, .46), mat('esp', '#C8CED8', .25, .8), r, (.45, .12, 1.40), .05); [_cup_at(r, x, .05, 1.17) for x in (-.75, -.50, -.25)]; box('sg', (1.05, .04, .34), d, r, (0, -.445, .72), .02); c = bpy.data.curves.new('tx', 'FONT'); c.body = 'COFFEE'; c.size = .27; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = .008; o = bpy.data.objects.new('txo', c); COL.objects.link(o); c.materials.append(mat('sgt', '#FFF2D8', .6)); o.parent = r; o.matrix_local = TR(0, -.475, .72) @ RX(PI / 2); CARTTX.append(o)
# ---- inside his freezer, looking out (x = 340)
FX = 340.
@group('freezer')
def _(r):
    fr = mat('frost', '#DDEBFA', .45, bump=.6, bscale=18); pl = mat('fplast', '#F4F8FC', .3)
    for s_, c in (((1.5, 1.2, .06), (0, .5, -.03)), ((1.5, 1.2, .06), (0, .5, .93)), ((.06, 1.2, 1.), (-.72, .5, .45)), ((.06, 1.2, 1.), (.72, .5, .45)), ((1.6, .06, 1.1), (0, 1.13, .45))): box('fw', s_, fr, r, c, .02)
    for s_, c in (((1.62, .10, .10), (0, -.12, -.05)), ((1.62, .10, .10), (0, -.12, .97)), ((.10, .10, 1.05), (-.77, -.12, .46)), ((.10, .10, 1.05), (.77, -.12, .46))): box('fs', s_, pl, r, c, .03)
    [lathe('ic', [(.001, -.05 - .035 * ((i * 7) % 5)), (.012, -.02 - .02 * ((i * 7) % 5)), (.030, .02)], fr, r, (-.62 + .062 * i + .02 * ((i * 3) % 2), -.02 + .05 * ((i * 5) % 3), .895), 10) for i in range(21)]; box('pea', (.30, .16, .34), mat('peas', '#3F9A4E', .5, bump=.8, bscale=26), r, (-.50, .22, .17), .07, RZ(.2)); box('pel', (.18, .02, .12), mat('pela', '#F6F2D8', .6), r, (-.49, .13, .19), .01, RZ(.2)); [box('tr', (.30, .20, .06), mat('tray', '#4A9AD8', .4), r, (.48, .25, .04 + .075 * i), .015) for i in range(3)]; lathe('pt', [(.02, .0), (.13, .005), (.20, .035), (.19, .045), (.12, .018)], mat('plate', '#FFFFFF', .25), r, (0, .16, 0), 28)
    w = mat('kwall', '#C89A6A', .9, bump=.15); box('kw', (6, .1, 5), w, r, (0, -4.2, .8), 0); box('kf', (6, 4.2, .1), mat('kfl', '#6A4A38', .6), r, (0, -2.2, -1.6), 0); box('kc', (6, 4.2, .1), w, r, (0, -2.2, 2.6), 0); [box('ks', (.1, 4.2, 5), w, r, (x, -2.2, .8), 0) for x in (-2.4, 2.4)]
    box('kn', (1.25, .06, 1.25), mat('kwin', '#30406A', 1., emis=1.), r, (.62, -4.12, 1.0), 0)
    for s_, c in (((1.4, .10, .08), (.62, -4.08, .36)), ((1.4, .10, .08), (.62, -4.08, 1.64)), ((.08, .10, 1.3), (-.04, -4.08, 1.0)), ((.08, .10, 1.3), (1.28, -4.08, 1.0)), ((.05, .08, 1.3), (.62, -4.08, 1.0)), ((1.3, .08, .05), (.62, -4.08, 1.0))): box('kfr', s_, mat('kfrm', '#F4EEE2', .5), r, c, .01)
    box('kcb', (1.5, .5, .8), mat('kcab', '#3E7A74', .5), r, (-1.5, -3.9, -.2), .03); box('kct', (1.6, .6, .07), mat('kctp', '#EDE6DA', .4), r, (-1.5, -3.9, .23), .02)
@group('fdoor')
def _(r): box('fd', (1.62, .12, 1.12), MATS['fplast'], r, (.81, 0, 0), .05); box('fdi', (1.40, .05, .92), MATS['frost'], r, (.81, .07, 0), .03)
FRL = light('frl', 'AREA', (FX, .22, .82), 0, '#BFE2FF', .7, None, Vector((0, -.95, -.55)).to_track_quat('-Z', 'Y').to_matrix().to_4x4()); KIL = light('kil', 'AREA', (FX, -2.2, 2.4), 0, '#FFD9A0', 1.6); FBL = light('fbl', 'POINT', (FX, -.02, .55), 0, '#8FB8FF', .1); FRL.visible_glossy = False
for r, P_ in G.values():
    if r.name == 'freezer': r.matrix_basis = TR(FX, 0, 0)

# ---------------------------------------------------------------- light and weather
POOL = [light(f'fl{i}', 'POINT', (0, 0, 0), 0, '#FFFFFF', .12) for i in range(6)]; NL = [0]
def lamp_at(p, e, col, size=.12):
    if NL[0] >= len(POOL) or e <= 0: return
    l = POOL[NL[0]]; NL[0] += 1; l.hide_render = False; l.matrix_basis = TR(*p); l.data.energy = e; l.data.color = hexc(col)[:3]; l.data.shadow_soft_size = size
def town(k=1.):
    for i in range(7): setem(MATS[f'lampg{i}'], 16. * k + .02)
    for l in LAMPS: l.data.energy = 190 * k; l.hide_render = k < .02
    for nm, e in (('win0', 3.4), ('win1', 1.6), ('bulb0', 9.), ('bulb1', 9.), ('bulb2', 9.)): setem(MATS[nm], e * k + .01); MATS[nm].node_tree.nodes[MATS[nm]['_b']].inputs['Base Color'].default_value = hexc({'win0': '#FFB45A', 'win1': '#FFB45A', 'bulb0': '#FFD08A', 'bulb1': '#FF9E8A', 'bulb2': '#FFE9B0'}[nm] if k > .05 else '#3E4A66')
CE = cr.color_ramp.elements                                                                         # 0 horizon, 1 (.18) low sky, 2 (.55) high sky
MOODS = dict(night=(('#4A3E7C', '#29306E', '#0C1030'), .8, 1.5, '#8FB0FF', (-.35, -.55, -.7), 1., 1, 1), rain=(('#3C4668', '#222B4C', '#0E1328'), .8, .8, '#8FA8E0', (-.35, -.55, -.7), 1., 0, 0), snow=(('#6E7AA8', '#3E4A80', '#1A2148'), .9, 1.2, '#B8CCFF', (-.35, -.55, -.7), 1., 0, 0),
             day=(('#D6ECFF', '#8CC8F8', '#4A98E8'), 1.0, 3.6, '#FFF0D8', (.45, .65, -.75), 0., 0, 0), sunset=(('#FFB06A', '#F0808A', '#6A62B0'), 1.15, 3.6, '#FFB070', (.75, .35, -.42), .35, 0, 0), grey=(('#8A93AA', '#6E7892', '#4A5470'), .9, .9, '#C8D4F0', (-.35, -.35, -.8), .5, 0, 0))
def mood(a, b=None, k=0.):
    A = MOODS[a]; B = MOODS[b] if b else A; hx = lambda p, q: tuple(x + (y - x) * k for x, y in zip(hexc(p), hexc(q)))
    for i, (p, q) in enumerate(zip(A[0], B[0])): CE[i].color = hx(p, q)
    bg.inputs['Strength'].default_value = mix(A[1], B[1], k); SUN.data.energy = mix(A[2], B[2], k); SUN.data.color = hx(A[3], B[3])[:3]; SUN.matrix_basis = Vector(L3(A[4], B[4], k)).to_track_quat('-Z', 'Y').to_matrix().to_4x4(); town(mix(A[5], B[5], k))
    for o in STARS: o.hide_render = not A[6]
    for o in [MOON] + CR: o.hide_render = not A[7]
def inside(sky=.02):                                                                                        # no street, no sky light
    for q in SIDE.values():
        for o in q: o.hide_render = True
    for o in BULBS + STARS + [MOON] + CR: o.hide_render = True
    SUN.data.energy = 0; bg.inputs['Strength'].default_value = sky
    for l in LAMPS: l.hide_render = True
def ripples(T, c=(0, -1.5), n=16, sx=2.6, sy=3.2):
    m = mat('rip', '#C8D8F4', .3, emis=.10, ecol='#A8C0F0')
    for i in range(n):
        q = T * 1.7 + i / n; k = int(q); v = q - k; rg = np.random.default_rng(i * 911 + k); x, y = c[0] + rg.uniform(-sx, sx), c[1] + rg.uniform(-sy, sy); r = .03 + .20 * v; w = .014 * (1 - v) + .001; ns = 18; V = [(x + (r + s * w) * math.cos(a), y + (r + s * w) * math.sin(a), .012) for s in (-1, 1) for a in [j / ns * 2 * PI for j in range(ns)]]; F = [(j, (j + 1) % ns, ns + (j + 1) % ns, ns + j) for j in range(ns)]; me = bpy.data.meshes.new('rp'); me.from_pydata(V, [], F); fx(obj('rp', me, m))
        if v < .35: [fx(sph('sd', .013 * (1 - v * 2), m, None, (x + math.cos(a) * v * .35, y + math.sin(a) * v * .35, .02 + v * .5 - v * v * 1.6))) for a in (i, i + 2.1, i + 4.2)]
def drips(p, T, n=12, r=.42, seed=0):
    """rain bursting on hair and shoulders"""
    m = mat('drp', '#DCE8FF', .2, emis=.35, ecol='#C0D4FF'); p = Vector(p)
    for i in range(n): q = T * 2.6 + i / n; k = int(q); v = q - k; rg = np.random.default_rng(seed + i * 77 + k); a = rg.uniform(0, 6.28); d = r * math.sqrt(rg.uniform()); z = p.z - .35 * d * d + .30 * v - .55 * v * v; fx(sph('dr', .011 * (1 - .7 * v), m, None, (p.x + math.cos(a) * (d + .16 * v), p.y + math.sin(a) * (d + .16 * v), z)))
def snow3(T): pass
def petals(c, u, n=9, seed=0, up=.2):
    for i in range(n):
        rg = np.random.default_rng(seed + i); t = u - rg.uniform(0, .5)
        if t < 0: continue
        z = c[2] + up * t - (1.5 * t * t if t < .5 else .375 + 1.3 * (t - .5)); x = c[0] + rg.uniform(-.25, .25) + .18 * math.sin(t * 5 + i); fx(box('pt', (.07, .055, .012), mat('fl%d' % (i % 3), '#F06A8A', .6), None, (x, c[1] + rg.uniform(-.25, .1), max(z, .02)), .004, RX(t * 6 + i) @ RY(t * 4) if z > .02 else RZ(i), 1))
from bpy_extras.object_utils import world_to_camera_view as w2c
def scr(v): q = w2c(SC, CAM, Vector(v)); return [round(q.x, 4), round(1 - q.y, 4), round(q.z, 2)]
# ---------------------------------------------------------------- the words over the heads: only collected here, drawn sharp in post.py
LB = []; LCOL = dict(q='#FFC53A', friend='#9FC4FF', love='#FF4C7E', every='#FFC53A', baby='#FF9CC4', food='#FFB04A', plain='#E8F0FF', none='#8FA0C0')
def word(t, av, kind='friend', k=1., a=1., h=.40, up=.62, o=(0, -.12, 0), light=14, rot=0., mirror=None):
    """the word t over av's head; k = pop scale (1 = rest), a = how visible"""
    if a <= .01 or k <= .02: return
    p = av.root.matrix_basis @ av.hips.matrix_basis @ av.tor.matrix_basis @ av.head.matrix_basis @ Vector((0, 0, .30)); S_ = av.root.matrix_basis.to_scale()[0]; p = p + Vector((o[0], o[1], o[2] + up * S_))
    if mirror is not None: p.y = 2 * mirror - p.y
    LB.append(dict(t=t, p=p, kind=kind, k=k, a=a, h=h, rot=rot)); light and lamp_at(p + Vector((0, -.25 if mirror is None else .3, .05)), light * a * min(k, 1.3), LCOL[kind], .25)
def slam(u, u0, d=.22): x = (u - u0) / d; return 0. if x < 0 else 1 + 1.6 * (1 - EZ['out'](x)) if x < 1 else 1 + .05 * math.sin((u - u0) * 3)
def pop(u, u0, d=.2): x = (u - u0) / d; return 0. if x < 0 else max(.03, EZ['back'](x)) if x < 1 else 1.


MOODS.update(spring=(('#FFE2E8', '#C4E0FA', '#84BAF0'), 1.0, 3.3, '#FFEBD4', (.50, .55, -.70), 0., 0, 0), summer=(('#D8F0FF', '#86C6FA', '#3E8EE4'), 1.0, 4.0, '#FFF2D4', (.40, .50, -.95), 0., 0, 0), autumn=(('#FFD49A', '#F2A878', '#8A82C0'), 1.05, 3.6, '#FFBE80', (.75, .40, -.45), 0., 0, 0), winter=(('#E8EEF8', '#C2D0E8', '#94AACE'), .95, 1.8, '#E8F0FF', (.35, .50, -.75), 0., 0, 0),
             thaw=(('#FFF0D8', '#CDE2F6', '#86B4E8'), 1.0, 3.6, '#FFEFC8', (.50, .45, -.70), 0., 0, 0), dawn=(('#F6B89A', '#A892C4', '#3E4A86'), .85, 1.3, '#FFB898', (.80, .55, -.25), 0., 0, 0), snight=(('#5A4E9A', '#2A3078', '#0C1034'), .8, 1.0, '#8FA8FF', (-.35, .45, -.7), 0., 1, 0), dark=(('#28325C', '#141C40', '#070A1C'), .55, .9, '#7E9AE8', (-.35, -.45, -.7), 0., 1, 0))
SEAS = dict(spring=(('#F2A0C2', '#FBC8DC', '#E27AA6'), '#DC86AC', ('#7DB24E', '#98CC62', '#5A963C'), '#6E9A46', '#8AB456', 0.), summer=(('#5AA03E', '#86C850', '#3A7A34'), '#3E7E30', ('#5E9E40', '#7EBE50', '#437E30'), '#4E8238', '#6A9E44', 0.), autumn=(('#EE7E2A', '#F8B640', '#CE4424'), '#C4561F', ('#B89A44', '#D0B050', '#92783A'), '#9A7A3C', '#B8923E', 0.), winter=(None, None, None, '#8A8468', '#9A9070', 1.), thaw=(None, None, ('#7C9A4C', '#94AE58', '#66803E'), '#76804A', '#6E6A44', .40))
def park(season, sky=None, city=0., lamp=0., lights=0., bloom=None, snow=None, litter=True, sky2=None, k=0., hearts=0, haze=1., sun=.70):
    # the whole hill for one picture
    mood(sky or season, sky2, k); inside(bg.inputs['Strength'].default_value * .92); SUN.data.energy = sun * mix(MOODS[sky or season][2], MOODS[sky2 or sky or season][2], k)
    for o in STARS: o.hide_render = not MOODS[sky or season][6]
    lf, pf, gr, ga, gb, sn = SEAS[season]; sn = sn if snow is None else snow
    for o in PARK['base']: o.hide_render = False
    ground(ga, gb, sn); leaf = lf is not None or bloom is not None
    if bloom is not None and lf is None: lf, pf = SEAS['spring'][:2]
    if leaf:
        recol(LEAFM, lf); PUFFM.node_tree.nodes[PUFFM['_b']].inputs['Base Color'].default_value = hexc(pf)
        for e, os_ in PARK['puff']:
            q = 1. if bloom is None else .35 + .65 * EZ['out'](ramp(bloom, .35 + .35 * e['t'], .80 + .20 * e['t'])); os_[0].scale = (q, q, q); os_[0].hide_render = bloom is not None and bloom < .36 + .35 * e['t']; os_[1].hide_render = bloom is not None and bloom < .01
        bloomed(None if bloom is None or bloom > .995 else bloom)
    if gr and sn < .7: recol(GRASSM, gr); PARK['grass'][0].hide_render = False
    if litter and lf is not None and season in ('spring', 'autumn'): recol(LITM, lf); PARK['litter'][0].hide_render = False
    if sn > .8: [setattr(o, 'hide_render', False) for o in PARK['snow']]
    for m in CM: setem_(m, city)
    setem(MATS['plamp'], .02 + 5. * lamp); PLL[0].data.energy = 160 * lamp; PLL[1].data.energy = PLL[2].data.energy = 60 * lights; [setattr(l, 'hide_render', l.data.energy < .1) for l in PLL]
    if lights: [setattr(o, 'hide_render', False) for o in PARK['lights']]
    for o in PARK['hearts'][:hearts]: o.hide_render = False
    c = [mix(x, y, k) for x, y in zip(hexc(MOODS[sky or season][0][0]), hexc(MOODS[sky2 or sky or season][0][0]))]; _em.inputs[0].default_value = (*c[:3], 1); _em.inputs[1].default_value = .75 * haze * mix(MOODS[sky or season][1], MOODS[sky2 or sky or season][1], k); put('bench', TR(PX, 0, 0))
def setem_(m, s): m.node_tree.nodes[m['_b']].inputs['Emission Strength'].default_value = s
IC = []
def icons(p, lit, k=(1, 1, 1, 1), a=1., h=.30): IC.append(dict(p=Vector(p), lit=[round(float(v), 3) for v in lit], k=[round(float(v), 3) for v in k], a=round(float(a), 3), h=h))
def drip3(p, T, n=4, r=.05, fall=1.2, rate=1.3, seed=0):
    # melting: drops that let go one after another
    m = mat('wat', '#6FB4F2', .05, emis=.18, ecol='#8CC8FF'); p = Vector(p)
    for i in range(n): q = T * rate + i / n; v = q - int(q); rg = np.random.default_rng(seed + i * 31 + int(q)); z = p.z - 4.9 * (v / rate) ** 2; z > p.z - fall and fx(sph('dp', .020, m, None, (p.x + rg.uniform(-r, r), p.y + rg.uniform(-r, r), z), (1, 1, 1.35)))

# ================================================================ the shots
SH = []
def shot(name, t0, two=True):
    def d(f): SH.append(dict(name=name, t0=round(t0 * FPS) / FPS, f=f, two=two)); return f
    return d
def st(av, x, y, yaw=0., **k): z = pz(x, y) + k.pop('z', 0.); av.pose(dict(STAND, x=PX + x, y=y, z=z, yaw=yaw) | k)
def sit(av, x, yaw=0., **k): av.pose(dict(STAND) | SIT | dict(x=PX + x, y=-.02, yaw=yaw) | k)
def stt(av, x, y, yaw=0., **k): av.pose(dict(STAND, x=x, y=y, yaw=yaw) | k)
def pcam(eye, tgt, fov, sh=(0, 0, 0), key=.5, **k): k['key'] = key * .42; cam((PX + eye[0], eye[1], eye[2]), (PX + tgt[0], tgt[1], tgt[2]), fov, sh, **k)
def tk(T, a, b, base='soft', op='talk'): return op if a <= T <= b and int((T - a) * 8.5) % 2 == 0 else base
def fwd(av, d): M = av.root.matrix_basis.to_3x3().normalized(); return M @ Vector((0, -d, 0))
def cup(name, av, k, up=-.12, f=.13): p = hold(av, k) + fwd(av, f); put(name, TR(p.x, p.y, p.z + up)); return p
def headp(*A, up=.62): h = [a.root.matrix_basis @ a.hips.matrix_basis @ a.tor.matrix_basis @ a.head.matrix_basis @ Vector((0, 0, .30)) for a in A]; return sum(h, Vector()) / len(h) + Vector((0, 0, up))
def ball(p, s): s > .01 and put('ball', TR(p) @ Matrix.Diagonal((s, s, s * .92, 1)))
def wob(T, a=1., f=2.1, p=0.): return a * math.sin(T * f + p)
W2 = dict(la=(.72, .02, .98, 0), ra=(.60, .08, 1.02, 0))                                             # a coffee in each hand
JP, HP_ = (-.74, -1.25), (.72, -1.15)
def tableau(q):
    """frame 0 and the last shot: he comes up to her with two coffees.  q = seconds from the loop point"""
    a = ramp(q, -2.4, -1.62); w = 1 - ease(ramp(q, -1.80, -1.55)); wk = walk((q + 3) * 7.5, .42 * w, False); jf = tk(q, -1.60, -.42, 'smile') if q < -.3 else 'soft' if q < 1.05 else 'upsad' if q < 1.5 else 'sadsmile'
    st(J, mix(-2.3, JP[0], EZ['out'](a) * .4 + a * .6), JP[1], .92, **(wk if w > .02 else {}), hy=.08, cr=.01 + br(q), ln=.03 + .03 * ease(ramp(q, -1.6, -1.4)), face=jf, hp=.02 + .10 * ease(ramp(q, 1.05, 1.4)), la=(.72 + .10 * ease(ramp(q, -.2, .5)), .02, .98, 0), ra=(.60, .08, 1.02, 0))
    t = ease(ramp(q, -.62, .22)); st(HA, *HP_, mix(2.35, -.80, t), hy=mix(-.35, -.06, t) - .10 * math.sin(PI * t), hr=.13 * ease(ramp(q, .55, .95)), hp=.02, cr=.01 + br(q + 1), ra=mix((.05, .1, .2, 0), (.62, -.42, 1.55, 0), ease(ramp(q, .15, .5))), la=(.06, .10, .22, 0), face=tk(q, .10, 2.0, 'soft') if q > 0 else 'soft')
    cup('cupa', J, 'l'); cup('cupb', J, 'r'); pcam((.02, -6.35 + .30 * q, 1.72), (-.02, 0, 1.88 + .02 * q), 48, key=.55, rim=.5)
SPR = dict(day=1, petal=.7, warm=.15)
@shot('p01', 0., two=False)
def p01(T, u, d): park('spring', city=.0); tableau(u); return dict(SPR, title=1)
@shot('p02', at('in this city') - .08)
def p02(T, u, d):                                   # he knew.  the smile stays on a little too long
    park('spring'); st(J, JP[0], JP[1], .55, **W2, hy=.10 - .25 * ease(ramp(u, .55, .95)), hp=-.02 - .14 * ease(ramp(u, .55, .95)), cr=.01 + br(T), face='sadsmile'); cup('cupa', J, 'l'); cup('cupb', J, 'r'); pcam((-.42, -4.05 + .2 * u, 1.86), (-.70, 0, 1.86), 38, key=.6, rim=.5); return dict(SPR)
@shot('p03', at('no one gets') - .06)
def p03(T, u, d):                                   # the whole city under him, and love after love goes out
    park('spring', 'dawn', city=1.5, lamp=1., haze=.8); st(J, -4.1, 2.4, PI + .12, **W2, cr=br(T)); cup('cupa', J, 'l'); cup('cupb', J, 'r'); s_ = T - u
    for i, (x, z, h, t) in enumerate(((-5.2, 7.0, 1.7, .55), (4.6, 5.6, 1.6, .85), (-1.2, 9.4, 1.8, 1.10), (6.0, 10.4, 1.7, 1.30), (-6.0, 11.6, 1.7, 1.48))): v = 1 - ramp(u, t, t + .10); icons((PX - 4.4 + x, 32, z), [0, 0, 0, v], (0, 0, 0, pop(u, -.3) * (1 + .5 * v * ramp(u, t - .15, t))), 1., h * 1.5)
    pcam((-4.3, -3.6 + .5 * u, 2.75), (-4.1, 10, 3.5), 46, key=.25, rim=.4); return dict(petal=.35, glow=.9)
@shot('p04', at("and i'm no exception") - .08)
def p04(T, u, d):
    park('spring', 'dawn', city=1.2, lamp=1.); st(J, 0, -.9, .22, **W2, hy=.05, hp=mix(-.12, .06, ease(ramp(u, .15, .5))), cr=br(T), face='sadsmile' if u > .32 else 'down'); cup('cupa', J, 'l'); cup('cupb', J, 'r'); icons(headp(J, up=.56), [0] * 4, [pop(u, .05 + .06 * i) for i in range(4)], 1., .27); pcam((.12, -4.45 + .2 * u, 1.75), (0, 0, 2.02), 42, key=.6, rim=.8); return dict(petal=.35, glow=.7)
CPL = (.76, -1.3)
@shot('p05', at('every love') - .08)
def p05(T, u, d):                                   # four seasons in two seconds, one light each
    E = [0., .58, 1.06, 1.52]; i = max(j for j in range(4) if u >= E[j]); se = ('spring', 'summer', 'autumn', 'winter')[i]; v = u - E[i]; park(se); q = .035 * math.exp(-v * 9)
    st(C1, -CPL[0], CPL[1], .28, la=(.10, .20, .12, 0), hy=.30, hr=.06 * wob(T), cr=.01 + q + br(T), face=('grin', 'smile', 'grin', 'soft')[i]); st(C2, CPL[0], CPL[1], -.28, ra=(.10, .20, .12, 0), hy=-.30, hr=-.08, cr=.01 + q + br(T + 1), face=('smile', 'grin', 'smile', 'soft')[i])
    icons((PX, -1.3, 2.98), [1. if j > i else 1. if j == i else 0. for j in range(4)], [pop(u, .02 + .05 * j) * (1 + (.30 * math.exp(-v * 10) if j == i else 0)) for j in range(4)], 1., .40); pcam((0, -7.2, 1.75), (0, 0, 1.98), 46, key=.45, rim=.5); return dict(day=1, petal=.6 * (i == 0), leaf=.8 * (i == 2), snow=.6 * (i == 3))
@shot('p06', at('and when the last') - .08)
def p06(T, u, d):                                   # the last of the snow, going
    k = ramp(u, 0, d); park('thaw', snow=mix(.34, .02, k)); st(C1, -CPL[0], CPL[1], .28, la=(.10, .20, .12, 0), hy=.30, cr=.01 + br(T), face='soft'); st(C2, CPL[0], CPL[1], -.28, ra=(.10, .20, .12, 0), hy=-.30, cr=.01 + br(T + 1), face='soft')
    s_ = mix(1., .10, EZ['io'](k)); p = Vector((PX + .05, -4.4, pz(.05, -4.4))); put('ball', TR(p.x, p.y, p.z + .02) @ Matrix.Diagonal((3.0 * s_, 2.2 * s_, 1.5 * s_, 1))); fl = 1. if u < .8 else (.35 + .65 * (int(u * 11) % 2)); icons((PX, -1.3, 2.98), [0, 0, 0, fl], (1,) * 4, 1., .40); pcam((.0, -7.2, .62), (0, -1, 1.62), 48, key=.45, rim=.5); return dict(day=1)
@shot('p07', at('one of you forgets') - .10)
def p07(T, u, d):                                   # and one of them does not know the other
    park('thaw', snow=0.); k = ramp(u, .10, .22); t = EZ['io'](ramp(u, .45, .85)); g_ = ramp(u, .85, d); w = walk(u * 8, .42 * ramp(u, .8, .95), False)
    st(C2, CPL[0] + .85 * g_, CPL[1], mix(-.28, 1.25, t), **(w if u > .8 else {}), ra=mix((.10, .20, .12, 0), (.05, .08, .2, 0), ramp(u, .3, .45)), hy=mix(-.42, .1, t), face='soft' if u < .16 else 'blink' if u < .28 else 'blank'); st(C1, -CPL[0] + .10 * ramp(u, .7, 1.1), CPL[1], mix(.28, .75, ramp(u, .6, 1.)), la=mix((.10, .20, .12, 0), (1.0, .10, .35, 0), ease(ramp(u, .55, .95))), hy=.30, cr=.01, face='soft' if u < .4 else 'wide' if u < .8 else 'plead')
    icons((PX, -1.3, 2.98), [0, 0, 0, 1 - k], (1, 1, 1, 1 + .5 * math.sin(PI * ramp(u, .06, .26))), 1., .40); pcam((.05, -7.0 + .3 * u, 1.75), (.05, 0, 1.98), 46, key=.45, rim=.5); return dict(day=1, hit=.35 * math.exp(-max(0, u - .1) * 6) * (u > .1), cold=.35 * k)
def cart(x=.35, y=1.35):
    put('cart', TR(x, y, 0))
    for o in CARTTX: o.hide_render = False
def cartp(x, y, z=1.17): return Vector((x, y, z))
@shot('p08', at('that old man') - .08)
def p08(T, u, d):
    mood('day'); cart(.30, 1.5); r = ease(ramp(u, .5, 1.15)); st_ = ease(ramp(u, 0, .3)); stt(GP, -.80, -.50, .98, la=mix((.45, .05, 1.1, 0), (1.12, -.04, .42, 0), r), ln=.10 + .06 * r, cr=.03 + br(T), hp=-.04, face='soft' if u < .9 else 'smile'); stt(GL, .80, -.50, -.92, ra=mix((.1, .1, .3, 0), (.95, -.02, .62, 0), ease(ramp(u, .95, 1.45))), la=(.5, -.35, 1.5, 0), hr=.06, cr=.05 + br(T + 1), face='calm' if u < .7 else 'smile' if u < 1.3 else 'grin')
    cup('cupa', GP, 'l'); icons((0, -.5, 2.92), [0] * 4, [pop(u, .10 + .06 * i) for i in range(4)], 1., .34); cam((0, -6.1 + .2 * u, 1.75), (0, 0, 1.92), 46, key=.45, rim=.4); return dict(day=1)
@shot('p09', at("she thinks he's") - .10)
def p09(T, u, d):                                   # she says thank you the way one does to strangers, and goes
    mood('day'); cart(.30, 1.5); t = EZ['io'](ramp(u, .75, 1.15)); g_ = ramp(u, 1.05, d); stt(GL, .62 + 1.2 * g_, -.35, mix(-.92, 1.45, t), **(walk(u * 7.5, .34, False) if u > 1.05 else {}), la=(.92, -.10, 1.25, 0), ra=(.1, .1, .3, 0), hp=-.16 * math.sin(PI * ramp(u, .1, .55)), cr=.05, face='grin' if u < .75 else 'smile'); cup('cupa', GL, 'l')
    stt(GP, -.62, -.75, .75, la=mix((.80, .05, .45, 0), (.12, .08, .25, 0), ease(ramp(u, .0, .45))), cr=.03 + .02 * ramp(u, 1., 2.), hy=.18 + .2 * g_, hp=-.05, ln=.08, face='smile' if u < .95 else 'sadsmile'); cam((-.30, -4.9 + .1 * u, 1.72), (.10, 0, 1.76), 45, key=.35, rim=.5); return dict(day=1)
def fries(av, k='l', drop=(0, 0, .02)): p = hold(av, k) + fwd(av, .10) + Vector(drop); put('fries', TR(p)); return p
BEN = dict(la=(.50, -.04, 1.30, 0), ra=(.10, .12, .30, 0))
def bench_cam(z=0., x=0.): pcam((x + .05, -5.0 + z, 1.55), (x + .02, 0, 1.52), 44, key=.5, rim=.5)
@shot('p10', at('so i promised') - .10)
def p10(T, u, d):                                   # alone on purpose
    park('spring'); e = .5 + .5 * math.sin(u * 5.4); eat = ease(ramp(u, .1, .5)) * (1 - ease(ramp(u, .75, 1.05))); sit(J, -.50, .06, la=(.50, -.04, 1.30, 0), ra=mix((.55, -.30, 1.30, 0), (1.42, -.40, 1.62, 0), eat), hy=mix(0, -.38, ease(ramp(u, 1.25, 1.55))), hp=.02, hr=.03, face='calm' if u < 1.2 else 'side', cr=br(T)); fries(J); p = hold(J, 'r'); eat > .3 and u < .62 and put('fry1', TR(p.x + .02, p.y - .05, p.z + .10) @ RY(-.3)); bench_cam(.25 * u / d, -.12); return dict(SPR, petal=.4)
@shot('p11', at('then hana sat') - .06, two=False)
def p11(T, u, d):                                   # and there she is
    park('spring'); a = ramp(u, .10, .62); s_ = ease(ramp(u, .55, .80)); b = .045 * math.exp(-max(0, u - .80) * 7) * math.sin((u - .80) * 26) * (u > .80); w = walk(u * 11, .45 * (1 - ramp(u, .45, .6)), True)
    if u < .56: st(HA, mix(2.5, .60, EZ['out'](a)), -.40, mix(-1.25, -.1, ramp(u, .40, .56)), **w, face='grin')
    else: HA.pose(mixp(dict(STAND, x=PX + .60, y=-.40, z=0., yaw=-.10, face='grin'), dict(STAND) | SIT | dict(x=PX + .52, y=-.02, yaw=-.12, z=-.06 + b, ra=(.35, .10, .55, 0), la=(.35, .10, .55, 0), hy=-.38, hr=.10, face='grin'), s_))
    sit(J, -.50, .06, la=(.50, -.04, 1.30, 0), ra=(.20, .10, .60, 0), z=-.06 - b * .8, hy=mix(-.38, .42, ease(ramp(u, .82, 1.0))), hp=.03, face='calm' if u < .80 else 'wide', cr=br(T)); fries(J); icons((PX, -.1, 2.42), [ramp(u, 1.05 + .16 * i, 1.10 + .16 * i) for i in range(4)], [pop(u, 1.02 + .16 * i) for i in range(4)], 1., .34); bench_cam(.25, 0); return dict(SPR)
def mixp(a, b, k): return {q: mix(a.get(q, STAND.get(q, b[q])), b[q], k) if q != 'face' else b[q] for q in b}
@shot('p12', at('in spring') - .10)
def p12(T, u, d):                                   # the fries
    s0 = at('stole') - (T - u); park('spring'); r = ease(ramp(u, s0 - .25, s0 + .05)); b = ease(ramp(u, s0 + .15, s0 + .45)); sit(J, -.50, .10, la=(.62, -.02, 1.20, 0), ra=(.20, .10, .60, 0), hy=mix(-.30, .45, ease(ramp(u, s0 + .1, s0 + .3))), hp=.02, face='smile' if u < s0 + .12 else 'wide', cr=br(T)); fries(J)
    ra = mix(mix((.35, .10, .55, 0), (1.02, -.42, .42, 0), r), (1.30, .02, 1.75, 0), b); sit(HA, .52, -.22, ra=ra, la=(.35, .10, .55, 0), hy=mix(.25, -.35, ease(ramp(u, s0 - .5, s0 - .2))) + .3 * b, hr=.08, tw=-.16 * r * (1 - b), face='side' if u < s0 - .3 else 'smirk' if u < s0 + .3 else 'grin')
    if r > .95: p = hold(HA, 'r'); put('fry1', TR(p.x, p.y - .16, p.z + .05) @ RY(.3))
    icons((PX, -.1, 2.42), [1] * 4, (1,) * 4, 1., .34); pcam((.02, -4.3, 1.55), (0, 0, 1.55), 45, key=.5, rim=.5); return dict(SPR)
@shot('p13', MK['h2'][0] - .10)
def p13(T, u, d):
    park('spring'); sw = math.sin(PI * ramp(u, .55, .95)); sit(HA, .52, -.10, ra=(1.55 + .10 * wob(T, 1, 7), .10, 1.45, 0), la=(.35, .10, .55, 0), hy=-.28 + .12 * sw, hr=.16 * math.sin(u * 6), sd=.10 * sw, face=tk(T, *MK['h2'], 'grin', 'talk') if u < 1.1 else 'grin'); p = hold(HA, 'r'); put('fry1', TR(p.x, p.y - .15, p.z + .10) @ RY(.35)); sit(J, -.62, .55, la=mix((.6, 0, 1.2, 0), (1.55, .02, .10, 0), sw), ra=(.2, .1, .6, 0), hy=.30, face='grit' if u < 1. else 'smile'); pcam((-.02, -3.35, 1.62), (.12, 0, 1.52), 43, key=.55, rim=.6); return dict(SPR)
@shot('p14', at('in summer') - .10, two=False)
def p14(T, u, d):                                   # string lights, fireflies, and he steps on her feet
    park('summer', 'snight', city=1.5, lamp=1., lights=1.); a = .62 * math.sin(u * 2.2 - .5); R = .66; hop = abs(math.sin(u * 4.4)) * .05; c, s_ = math.cos(a), math.sin(a); f = .28 + .30 * math.sin(u * 4.4); lg = dict(rl=(f * .6, .05, .25 * max(0, f)), ll=(-f * .6, .05, .25 * max(0, -f)))
    st(J, -R * c, -1.5 - R * s_, math.atan2(c, -s_) , ra=(1.12, .16, .55, 0), la=(1.12, .16, .55, 0), z=hop, sd=.09 * math.sin(u * 4.4), hr=-.08 * math.sin(u * 4.4), face='wide' if u < .55 else 'smile' if u < 1.5 else 'grin', **lg); st(HA, R * c, -1.5 + R * s_, math.atan2(-c, s_), ra=(1.12, .16, .55, 0), la=(1.12, .16, .55, 0), z=.05 - hop, sd=-.09 * math.sin(u * 4.4), hr=.12 * math.sin(u * 4.4), face='grin', **lg)
    icons((PX, -1.5, 2.98), [0, 1, 1, 1], (1, 1 + .4 * math.exp(-u * 6), 1, 1), 1., .34); pcam((.35 * math.sin(u * .5), -7.0 + .25 * u, 1.65), (0, 0, 1.95), 45, key=.42, rim=1.1); return dict(fly=1., glow=1., warm=.25)
@shot('p15', at('and in autumn') - .10)
def p15(T, u, d):
    park('autumn'); st(J, -.70, -1.3, .95, hy=.05, cr=.01 + br(T), ra=(.1, .1, .3, 0), la=(.1, .1, .3, 0), face='soft'); k = ease(ramp(u, 1.3, 1.7)); st(HA, .68, -1.2, -.92, ra=(.55, -.45, 1.55, 0), la=(.55, -.45, 1.55, 0), hp=mix(-.26, .02, k), hy=mix(.28, 0, k), hr=.06, cr=.01 + br(T + 1), sd=.03 * wob(T, 1, 4), face='shy' if k < .5 else 'soft'); icons((PX, -1.25, 2.94), [0, 0, 1, 1], (1, 1, 1 + .4 * math.exp(-u * 6), 1), 1., .34); pcam((.02, -6.3 + .3 * u / d, 1.72), (0, 0, 1.92), 46, key=.45, rim=.8); return dict(day=1, leaf=1., warm=.2)
@shot('p16', MK['h3'][0] - .10)
def p16(T, u, d):                                   # "I love you, dummy."
    park('autumn'); st(HA, .30, -1.2, -.30, ra=(.55, -.45, 1.55, 0), la=(.55, -.45, 1.55, 0), hy=-.10, hr=.10 * ease(ramp(u, .5, .8)), hp=.02, cr=br(T), face=tk(T, MK['h3'][0], MK['h3'][1] - .1, 'shy') if u < 1.0 else 'shy'); pcam((-.12, -4.0 + .15 * u, 1.80), (.26, 0, 1.78), 38, key=.6, rim=.9); return dict(day=1, leaf=.9, warm=.25)
@shot('p16b', MK['h3'][1] + .06)
def p16b(T, u, d):
    park('autumn'); st(J, -.30, -1.2, .30, hy=.10, hp=.03, cr=br(T) - .02 * math.sin(PI * ramp(u, 0, .25)), face='wide' if u < .42 else 'shy', hr=-.06 * ramp(u, .4, .6)); pcam((.12, -4.0 + .15 * u, 1.86), (-.26, 0, 1.84), 38, key=.6, rim=.9); return dict(day=1, leaf=.9, warm=.25)
@shot('p17', at('then it snowed') - .12)
def p17(T, u, d):                                   # her first snow with him.  he knows what it means
    park('winter', snow=.55); st(J, -.74, -1.25, .35, hy=.10, hp=mix(.22, -.05, ease(ramp(u, .85, 1.2))), cr=br(T), face='upsmile' if u < .55 else 'upsad' if u < .95 else 'sad'); st(HA, .74, -1.15, -.25, ra=(1.25, .12, .75, 0), la=(.15, .12, .3, 0), hy=.10, hp=.28, hr=.06, cr=.01 + br(T + 1), face='upsmile'); icons((PX, -1.25, 3.0), [0, 0, max(0., 1 - ramp(u, .35, .5)), 1], (1,) * 4, 1., .36); pcam((0, -6.6 + .2 * u, 1.75), (0, 0, 1.98), 46, key=.45, rim=.5); return dict(snow=.9, day=1)
@shot('p18', at('but if the last') - .10)
def p18(T, u, d):                                   # snow in his hand, and an idea
    park('winter'); i_ = ramp(u, 1.15, 1.35); st(J, 0, -1.2, .16, ra=(.92, -.30, 1.10, 0), la=(.92, -.30, 1.10, 0), hp=mix(-.34, .02, ease(i_)), hy=0, cr=br(T), face='down' if u < .9 else 'soft' if u < 1.2 else 'wide'); p = (hold(J, 'l') + hold(J, 'r')) / 2 + fwd(J, .06) + Vector((0, 0, .03)); ball(p, .95); pcam((.10, -4.4 + .25 * u, 1.95), (0, 0, 1.48), 40, key=.55, rim=.5); return dict(snow=.8, day=1, hit=.3 * math.exp(-max(0, u - 1.2) * 6) * (u > 1.2))
@shot('p19', at("she'd never forget") - .10)
def p19(T, u, d):                                   # what he would be keeping
    park('winter'); w = math.sin(u * 13) * .30; st(HA, .10, -.9, -.12, ra=(2.65, .30 + w * .6, .55 + w, 0), la=(.2, .15, .4, 0), hr=.10 * math.sin(u * 4), hy=-.08, cr=.015 * abs(math.sin(u * 7)), face='grin' if u < 1. else 'heart'); icons(headp(HA, up=.60) + Vector((.0, 0, .30)), [0, 0, 0, 1], (1,) * 4, 1., .27); pcam((-.12, -4.9 + .25 * u, 1.78), (.0, 0, 1.98), 42, key=.55, rim=.5); return dict(snow=.8, day=1)
def fdoor(a): put('fdoor', TR(FX - .82, -.24, .46) @ RZ(-a))
def freezer(a, on=1., day=0., kit=1.): put('freezer', TR(FX, 0, 0)); fdoor(a); inside(.02); FRL.hide_render = on < .02; FRL.data.energy = 26 * on; KIL.hide_render = False; KIL.data.energy = 60 * kit * ramp(a, .05, .8) + .01; w = MATS['kwin']; w.node_tree.nodes[w['_b']].inputs['Emission Color'].default_value = tuple(x + (y - x) * day for x, y in zip(hexc('#101A40'), hexc('#A8D8FF'))); w.node_tree.nodes[w['_b']].inputs['Emission Strength'].default_value = .5 + 1.3 * day; FBL.hide_render = False; FBL.data.energy = .8 * on + .25
def fcam(sh=(0, 0, 0), z=0.): cam((FX + .02, 1.02, .50), (FX, -1., .44), 62 - z, sh, key=0., rim=0.)
def peek(x=0., y=-.98, z=-1.17, **k): J.pose(dict(STAND, x=FX + x, y=y, z=z, yaw=PI + .0) | k)
@shot('p20', at('so i hid') - .12)
def p20(T, u, d):                                   # from inside the freezer: the door opens, the snowball comes in, a look over the shoulder, shut
    a = 1.9 * ease(ramp(u, 0., .28)) * (1 - EZ['inn'](ramp(u, 1.95, 2.22))); freezer(a, 1., .0); r = ease(ramp(u, .22, .62)) * (1 - ease(ramp(u, .92, 1.2))); lk = math.sin(PI * ramp(u, 1.15, 1.75))
    peek(.04 , mix(-1.25, -.98, ease(ramp(u, .1, .4))), hy=.75 * lk, hp=-.03, ra=mix((.55, -.25, 1.3, 0), (1.32, -.30, .34, 0), r), la=mix((.55, -.25, 1.3, 0), (1.32, -.30, .34, 0), r), face='calm' if u < 1.0 else 'side' if u < 1.75 else 'smirk'); q = ramp(u, .62, .80); p0 = (hold(J, 'l') + hold(J, 'r')) / 2 + Vector((0, .06, .16)); p1 = Vector((FX, .16, .17)); ball(p1 if q >= 1 else p0.lerp(p1, ease(q)), 1.); fcam(shake(u, 2.2, .02, 9)); return dict(cold=.25, glow=.5)
@shot('p21', at('and it worked') - .10)
def p21(T, u, d):
    a = 1.9 * ease(ramp(u, -.10, .22)); freezer(a, 1., 1.); f = ease(ramp(u, .30, .50)); peek(.04, -1.0 + .05 * f, hp=.04, hr=.08 * math.sin(u * 9), cr=-.03 * abs(math.sin(u * 9)) * f, ra=mix((.2, .1, .4, 0), (1.9, .20, 1.9, 0), f), la=mix((.2, .1, .4, 0), (1.9, .20, 1.9, 0), f), face='wide' if u < .30 else 'grin'); ball((FX, .16, .17), 1.); fcam(); return dict(cold=.15, glow=.5)
@shot('p22', at('for eleven days') - .06)
def p22(T, u, d):                                   # no snow left anywhere, and she still knows him
    park('thaw', snow=0.); s_ = math.sin(u * 5); sit(J, -.50, .16, la=(.45, .06, .8, 0), ra=(.20, .10, .60, 0), hy=.34, hr=.10, face='grin', cr=br(T)); sit(HA, .52, -.20, ra=(1.05 + .1 * s_, -.10, .95, 0), la=(.35, .10, .55, 0), hy=-.34, hr=-.12 + .04 * s_, sd=-.05, face='grin'); icons((PX, -.1, 2.46), [0, 0, 0, 1], (1, 1, 1, 1 + .04 * math.sin(u * 6)), 1., .36); n = min(11, 1 + int(u / (d - .55) * 11)); bench_cam(.15 * u / d, 0); return dict(day=1, count=f'DAY {n}')
@shot('p23', at('then the power') - .10)
def p23(T, u, d):                                   # the city goes dark, row after row
    s0 = at('went out') - (T - u); park('thaw', 'snight', city=1.6, lamp=1. * (u < s0 + .02), snow=0.); [setem_(CM[2 - i], 1.7 * (u < s0 + .14 * i) + .0) for i in range(3)]; fl = .55 if s0 - .22 < u < s0 - .12 else 1.; [setem_(m, m.node_tree.nodes[m['_b']].inputs['Emission Strength'].default_value * fl) for m in CM]; pcam((-.4, -5.0, 2.6), (.6, 10, 3.2), 50, key=.12, rim=.0); return dict(glow=1.)
@shot('p24', ate('went out') + .10)
def p24(T, u, d):                                   # the light in the freezer dies
    on = 1. if u < .10 else .5 if .16 < u < .22 else 0.; freezer(1.9 * ease(ramp(u, .0, .10)) + .0, on, 0., .0); KIL.data.energy = 14.; KIL.data.color = hexc('#6A88E0')[:3]; FBL.data.energy = 1.1; peek(.04, -.95, hp=-.04, face='wide', ra=(1.0, .1, 1.0, 0), la=(1.0, .1, 1.0, 0)); ball((FX, .16, .165), .96); drip3((FX, .10, .08), T, 3, .08, .10, 1.6); fcam(shake(u, .0, .015, 3), 4 * u); return dict(cold=.4)
@shot('p25', ate('went out') + .82, two=False)
def p25(T, u, d):                                   # everything he has, down a dark street
    mood('dark'); town(0.); y = 7. - 5.4 * u; w = walk(u * 15.5, .95, False); s_ = mix(.95, .62, u / d); J.pose(dict(STAND, x=.12 * math.sin(u * 3), y=y, yaw=.0) | w | dict(ln=.24, hp=.16, ra=(.80, -.42, 1.20, 0), la=(.80, -.42, 1.20, 0), face='grit' if u < 1.1 else 'plead')); p = (hold(J, 'l') + hold(J, 'r')) / 2 + Vector((0, -.10, .10)); ball(p, s_); drip3(p + Vector((0, .2, -.12)), T, 5, .10, 1.1, 2.4); lamp_at(p + Vector((0, -.3, .1)), 7, '#A8D0FF', .2); cam((.25 + .05 * math.sin(u * 11), y - 4.3, 1.5 + .04 * math.sin(u * 15.5)), (.05, y, 1.42), 47, key=.55, rim=1.1); return dict(cold=.3, glow=.8, lines=0)
KM = Vector((PX, -1.25, 1.12))
@shot('p26', MK['h4'][0] - .14)
def p26(T, u, d):                                   # he makes it, with almost nothing left
    park('thaw', 'dawn', city=0., snow=0.); r = ease(ramp(u, .45, .85)); pan = .02 * math.sin(u * 13); st(J, -.72, -1.3, 1.02, ln=.16 + pan, cr=.05 + pan, hp=.05, hy=.0, ra=(.95, -.28, .72, 0), la=(.95, -.28, .72, 0), face='plead'); st(HA, .70, -1.2, -1.0, ra=mix((.2, .1, .4, 0), (.98, -.10, .52, 0), r), la=mix((.2, .1, .4, 0), (.98, -.10, .52, 0), r), hy=0, hp=-.04, hr=.06, cr=.01, face=tk(T, MK['h4'][0], MK['h4'][1], 'plead')); p = (hold(J, 'l') + hold(J, 'r')) / 2 + Vector((.02, -.05, .20)); ball(p, .60); drip3(p + Vector((0, 0, -.18)), T, 2, .05, .9, 1.2); icons((PX, -1.25, 2.94), [0, 0, 0, .55 + .45 * (int(T * 9) % 3 > 0)], (1,) * 4, 1., .34); pcam((0, -6.1 + .3 * u / d, 1.72), (0, 0, 1.90), 46, key=.45, rim=.8); return dict(warm=.15)
@shot('p27', MK['h4'][1] + .12)
def p27(T, u, d):                                   # the last drop of the last snow
    park('thaw', 'dawn', city=0., snow=0.); fell = 1.25; st(J, -.80, -1.2, 1.50, ln=.12, cr=.05, ra=(1.0, -.10, .50, 0), la=(1.0, -.30, .50, 0), face='down', hp=-.2); st(HA, .78, -1.12, -1.46, ra=(.98, -.22, .50, 0), la=(.98, -.10, .50, 0), hp=-.2, face='plead'); hr_ = hold(J, 'r'); p = hr_ + Vector((.0, .10, .27)); k = mix(.82, .0, EZ['io'](ramp(u, 0, fell + .15))); ball(p, k); wm = mat('wat', '#6FB4F2', .05, emis=.18, ecol='#8CC8FF'); lo = hr_ + Vector((.02, -.05, -.15)); g_ = ramp(u, .45, fell)
    if u < fell and g_ > .02: fx(sph('dp', .030 * g_, wm, None, lo - Vector((0, 0, .03 * g_)), (1, 1, 1.25)))
    elif u >= fell: z = lo.z - .03 - 1.1 * (u - fell) ** 2 * 1.6; z > .02 and fx(sph('dp', .030, wm, None, (lo.x, lo.y, z), (1, 1, 1.4)))
    dn = .55 * ease(ramp(u, fell, fell + .75)); off = ramp(u, fell + .50, fell + .60); icons(Vector((PX, -1.2, 2.02)), [0, 0, 0, (1 - off) * (1 - .3 * ramp(u, .3, fell))], (1, 1, 1, 1 + .5 * math.sin(PI * ramp(u, fell + .44, fell + .66))), 1., .20); pcam((0, -4.7, 1.50 - .10 * dn), (0, -1.2, 1.42 - dn * .15), 37, key=.5, rim=.8); return dict(cold=.15 + .3 * off, warm=.1)
@shot('p28', MK['h5'][0] - .46)
def p28(T, u, d):                                   # and she is gone, standing right there
    park('thaw', 'dawn', snow=0.); b_ = ease(ramp(u, 2.25, 2.75)); h_ = mix((.98, -.02, .52, 0), (.62, -.36, 1.62, 0), b_); st(HA, .32 + .05 * b_, -1.25 + .16 * b_, -.42 - .10 * b_, ra=h_, la=h_, hy=-.08, hp=mix(.0, -.10, math.sin(PI * ramp(u, 1.1, 1.8))), hr=.12 * ease(ramp(u, .9, 1.3)), cr=br(T) + .01 * b_, face='soft' if u < .16 else 'sleep' if u < .36 else tk(T, *MK['h5'], 'lost')); pcam((.12, -4.0 + .12 * u, 1.82), (.36, 0, 1.76), 38, key=.55, rim=.9); return dict(warm=.1, cold=.15)
@shot('p29', at('and just like that') - .10)
def p29(T, u, d):
    park('thaw', 'dawn', snow=0.); s0 = at('i was a stranger') - (T - u); k = ease(ramp(u, .3, 1.1)); st(J, -.30, -1.25, .34, ra=mix((.95, -.05, .60, 0), (.18, .08, .3, 0), k), la=mix((.95, -.05, .60, 0), (.18, .08, .3, 0), k), hy=.08, hp=mix(.04, -.12, ease(ramp(u, s0 - .1, s0 + .5))), cr=.02 * k + br(T), face='wide' if u < .55 else 'sad' if u < s0 + .1 else 'tear'); icons(headp(J, up=.60) + Vector((0, 0, -.08)), [0] * 4, (1,) * 4, .9, .25); pcam((-.12, -4.1 + .14 * u, 1.86), (-.34, 0, 1.94), 40, key=.55, rim=.9); return dict(cold=.25)
@shot('p30', ate('i was a stranger') + .06)
def p30(T, u, d):                                   # she walks off and spring comes anyway
    k = ramp(u, .0, d); park('thaw', 'dawn', sky2='spring', k=ease(ramp(u, .3, 2.6)), snow=0., bloom=EZ['io'](ramp(u, .10, 2.7)), litter=False); g_ = u * .95; st(HA, .70 + .62 * g_, -1.2 + .95 * g_, 2.55, **walk(u * 7.6, .42)); st(J, -.80, -1.55, 2.15 + .12 * k, cr=.02 + br(T), ra=(.06, .08, .2, 0), la=mix((.95, .02, .45, 0), (.10, .08, .22, 0), ease(ramp(u, .3, 1.4))), hp=-.06, face='sad'); pcam((-.1, -7.3 - .55 * u, 1.9 + .10 * u), (.1, 0, 2.25), 47, key=.4, rim=.6); return dict(day=ramp(u, .8, 2.), petal=.9 * ramp(u, 1.1, 2.2))
@shot('p31', at('that was six') - .10)
def p31(T, u, d):                                   # six hearts in the bark
    s0 = .28; i = int(clamp((u - .0) / s0, 0, 5)); se = ('spring', 'autumn', 'winter', 'summer', 'autumn', 'spring')[i]; v = u - i * s0; park(se, hearts=i + 1); k = ease(ramp(u, 5 * s0, 5 * s0 + .5)); st(J, TX - 1.28, TY - .62, 1.62, la=(1.45, .02, .20, 0), ra=(.1, .1, .3, 0), hy=.12, hp=.02, cr=br(T), face='soft', sd=.0); pcam((TX - .45, TY - 4.9 + .2 * k, 1.74), (TX - .55, TY, 1.70), 40, key=.55, rim=.4); return dict(day=1, petal=.5 * (se == 'spring'), leaf=.7 * (se == 'autumn'), snow=.6 * (se == 'winter'), hit=.12 * math.exp(-v * 16) * (i < 6))
def hi(T, u, k):
    w = .28 * math.sin(u * 17); arm = (2.55, .25 + w * .5, .55 + w, 0)
    if k == 0: park('spring'); st(J, -.74, -1.25, .55, la=arm, hy=.12, cr=br(T), face='smile'); st(HA, .72, -1.15, -.75, ra=(.62, -.42, 1.55, 0), hr=.12, face='blank'); pcam((0, -5.9, 1.72), (0, 0, 1.90), 46, key=.5, rim=.5); return dict(SPR)
    if k == 1: mood('day'); cart(.30, 1.5); stt(J, -.74, -.55, .55, la=arm, hy=.12, cr=br(T), face='sadsmile'); stt(HA, .74, -.45, -.75, ra=(.55, .02, 1.15, 0), hr=.12, face='blank'); cup('cupa', HA, 'r'); cam((0, -5.6, 1.72), (0, 0, 1.86), 46, key=.5, rim=.5); return dict(day=1, petal=.4)
    park('spring'); sit(J, -.46, .22, ra=arm, hy=.25, face='smile'); sit(HA, .60, -.10, ra=(.35, .1, .55, 0), la=(.35, .1, .55, 0), hy=-.36, hr=.10, face='blank'); bench_cam(-.35, -.16); return dict(SPR)
@shot('p32a', at('every spring') - .10)
def p32a(T, u, d): return hi(T, u, 0)
@shot('p32b', at('i say hi') - .04)
def p32b(T, u, d): return hi(T, u, 1)
@shot('p32c', at('hi again') + .30)
def p32c(T, u, d): return hi(T, u, 2)
@shot('p33', at('and every year') - .10)
def p33(T, u, d): return hi(T, u, 0)                 # made of pictures from the spring, summer and autumn they had: see reuse()
@shot('p34', at('and every winter') - .10)
def p34(T, u, d):                                   # her hand, out of his
    park('winter', snow=.8); a = EZ['io'](ramp(u, .35, 1.05)); st(J, -.86, -1.2, 1.1, la=(1.02, .0, .30, 0), ra=(.1, .1, .3, 0), face='sad'); st(HA, .80 + .62 * a, -1.15, -1.1 + .3 * a, ra=mix((1.0, .0, .34, 0), (.35, .05, .45, 0), a), face='blank'); p = hold(J, 'l'); icons(Vector((PX, -1.2, 2.05)), [0, 0, 0, 1 - ramp(u, .18, .30)], (1,) * 4, 1., .28); pcam((.02, -6.0, 1.62), (.02, 0, 1.74), 42, key=.5, rim=.6); return dict(snow=.9, day=1, cold=.3)
@shot('p34b', at('i lose her again') - .06)
def p34b(T, u, d):
    park('winter'); g_ = .8 + u * .95; st(HA, .35 + .10 * g_, .6 + 1.0 * g_, 2.95, **walk(u * 7.4, .40)); st(J, -.45, -2.0, PI - .15, cr=.02 + br(T), la=mix((.75, .05, .4, 0), (.08, .08, .2, 0), ease(ramp(u, .2, 1.))), hp=-.10 * ramp(u, .6, 1.4)); pcam((.10, -6.6 - .15 * u, 2.05), (.10, 2, 1.95), 44, key=.35, rim=.6); return dict(snow=1., day=.7, cold=.35)
@shot('p35', at('but for four seasons') - .10)
def p35(T, u, d):                                   # two coffees.  the old man knows
    mood('day'); cart(.45, 1.5); n_ = math.sin(PI * ramp(u, .75, 1.25)); stt(GP, -.86, -.35, .80, hp=-.02 - .20 * n_, hy=.10, cr=.03 + br(T), la=(.55, .0, 1.15, 0), ra=(.1, .1, .3, 0), face='sadsmile' if u < .6 else 'smile'); cup('cupc', GP, 'l'); m_ = math.sin(PI * ramp(u, 1.05, 1.55)); stt(J, .62, -.55, -.62, **W2, hy=-.20, hp=-.02 - .16 * m_, cr=br(T), face='soft' if u < 1. else 'smile'); cup('cupa', J, 'l'); cup('cupb', J, 'r'); cam((0, -5.5 + .15 * u, 1.72), (0, 0, 1.82), 46, key=.5, rim=.5); return dict(day=1, petal=.45)
@shot('p36', at('she knows my name') - .12)
def p36(T, u, d):                                   # her face in all four of them
    n = 4; i = min(3, int(u / d * 4)); se = ('spring', 'summer', 'autumn', 'winter')[i]; v = u - i * d / 4; park(se); st(HA, .10, -1.2, -.12, hy=[-.10, .06, -.06, .04][i], hr=[.10, -.08, .10, -.06][i] + .03 * math.sin(T * 5), hp=[.02, .05, .0, .04][i], cr=br(T) + .02 * math.exp(-v * 10), ra=(.62, -.42, 1.55, 0) if i in (0, 2) else (.1, .1, .3, 0), la=(.62, -.42, 1.55, 0) if i == 2 else (.1, .1, .3, 0), face=('smile', 'grin', 'shy', 'grin')[i]); icons(headp(HA, up=.60) + Vector((0, 0, -.06)), [float(j >= i) for j in range(4)], [1 + (.35 * math.exp(-v * 9) if j == i else 0) for j in range(4)], 1., .24); pcam((-.02, -4.0, 1.82), (.06, 0, 1.92), 39, key=.6, rim=.7); return dict(day=1, petal=.7 * (i == 0), leaf=.9 * (i == 2), snow=.8 * (i == 3))
@shot('p37', TOTAL - 2.42)
def p37(T, u, d): park('spring', city=.0); tableau(T - TOTAL); return dict(SPR)
for a_, b_ in zip(SH, SH[1:] + [dict(t0=TOTAL)]): a_['t1'] = b_['t0']
BYN = {s['name']: s for s in SH}
def reuse():
    """'she falls in love with me again': the year they had, once more, as cuts"""
    s = BYN['p33']; f0, f1 = round(s['t0'] * FPS), round(s['t1'] * FPS); L = [('p13', .25), ('p14', .75), ('p11', 1.05), ('p14', 1.75), ('p16b', .45), ('p16', .25)]; n = f1 - f0; m = {}
    for f in range(f0, f1): x = (f - f0) / n * len(L); i = min(len(L) - 1, int(x)); q = f - f0 - math.ceil(i * n / len(L)); b = round((BYN[L[i][0]]['t0'] + L[i][1]) * FPS); m[f] = (b + max(0, q), i, max(0, q), 1.08)
    return m
ALLG = [o for r, P_ in G.values() for o in P_] + CARTTX + [o for k in ('base', 'grass', 'litter', 'snow', 'lights', 'hearts') for o in PARK[k]] + [o for e, os_ in PARK['puff'] for o in os_] + PLL + [FRL, KIL, FBL]
def state(T):
    s = [x for x in SH if x['t0'] <= T + 1e-6][-1]; u = T - s['t0']; clear_fx(); NL[0] = 0; IC.clear(); LB.clear()
    for l in POOL: l.hide_render = True; l.data.energy = 0
    for c in CAST: c.show(False)
    for o in ALLG: o.hide_render = True
    for q in SIDE.values():
        for o in q: o.hide_render = False
    for o in BULBS: o.hide_render = False
    KIL.data.color = hexc('#FFD9A0')[:3]; p = s['f'](T, u, s['t1'] - s['t0']); return s, dict(p, shot=s['name'], u=round(u, 4), T=round(T, 4))
def shoot(T, path):
    s, p = state(T); bpy.context.view_layer.update(); tn = 2 * math.tan(CAM.data.angle / 2); p['labels'] = []; p['icons'] = []
    for l in IC: x, y, z = scr(l['p']); z > .1 and p['icons'].append(dict(x=x, y=y, h=round(l['h'] / (z * tn), 4), lit=l['lit'], k=l['k'], a=l['a']))
    SC.render.filepath = path; bpy.ops.render.render(write_still=True); return p
def frames():
    out = []
    for f in range(int(round(TOTAL * FPS))):
        s = [x for x in SH if x['t0'] <= f / FPS + 1e-6][-1]
        if s['name'] == 'p33' or s['two'] and (f - round(s['t0'] * FPS)) % 2: continue
        out.append((f, s['name']))
    return out
if __name__ == '__main__':
    A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    if A[0] == 'shots': [print(s['name'], round(s['t0'], 2), round(s['t1'] - s['t0'], 2), '' if s['two'] else 'ones') for s in SH]; print('total', TOTAL, 'drawn', len(frames())); json.dump({str(k): v for k, v in reuse().items()}, open(HERE + '/reuse.json', 'w'))
    if A[0] == 'dry':
        import traceback; bad = 0
        for s in SH:
            for k in (0, .2, .45, .6, .8, .98):
                T = min(max(round((s['t0'] + (s['t1'] - s['t0']) * k) * 24) / 24, s['t0']), s['t1'] - 1 / 24)
                try: state(T); bpy.context.view_layer.update()
                except Exception as e: bad += 1; print(s['name'], k, repr(e)); traceback.print_exc(limit=-2); break
        print('bad', bad)
    if A[0] == 'still':
        w_, s_ = (int(A[2]), int(A[3])) if len(A) > 3 else (270, 6); setup(w_, w_ * 16 // 9, s_); os.makedirs(HERE + '/st', exist_ok=True)
        for q in A[1].split(','):
            n, u = q.split(':'); s = BYN[n]; T = round((s['t0'] + (float(u) if float(u) >= 0 else s['t1'] - s['t0'] + float(u))) * FPS) / FPS; t = time.time(); p = shoot(T, f'{HERE}/st/{n}_{u}.png'); json.dump(p, open(f'{HERE}/st/{n}_{u}.json', 'w')); print(q, round(time.time() - t, 1), flush=True)
    if A[0] == 'render':
        W_, spp = int(A[1]), int(A[2]); part, parts = (int(A[3]), int(A[4])) if len(A) > 4 else (0, 1); setup(W_, W_ * 16 // 9, spp); os.makedirs(HERE + '/fr', exist_ok=True); F_ = frames(); n = 0; t00 = time.time()
        for i, (f, nm) in enumerate(F_):
            fn = f'{HERE}/fr/{f:04d}.png'
            if (i // 8) % parts != part or os.path.exists(fn): continue
            p = shoot(f / FPS, f'{HERE}/fr/_{part}.png'); json.dump(p, open(f'{HERE}/fr/{f:04d}.json', 'w')); os.replace(f'{HERE}/fr/_{part}.png', fn); n += 1; left = sum(1 for g, _ in F_ if not os.path.exists(f'{HERE}/fr/{g:04d}.png')); print(f'{f} {nm} average {(time.time() - t00) / n:.1f}s  left {left}', flush=True)
