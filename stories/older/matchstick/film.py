"""'Matchstick' (26 Dec 2026), the first whole Short in the Blender look.  python film.py still t,t,.. [width spp]  |  shots  |  render WIDTH SPP [part parts]
Works in the cloud (bpy, processor) and on the PC (blender -b -P film.py -- render ..., OptiX)."""
import sys, os, json, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from scene import *
import words as WD
from words import at, ate
FPS = 24; TOTAL = WD.TOTAL
EZ = dict(io=ease, lin=lambda x: x, out=lambda x: 1 - (1 - clamp(x)) ** 3, inn=lambda x: x ** 3, inq=lambda x: x * x, back=lambda x: 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2, hold=lambda x: 0.)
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
def shake(u, u0, amp=.12, dec=5.5):
    v = u - u0; return (0, 0, 0) if v < 0 else tuple(amp * math.exp(-v * dec) * math.sin(v * w + p) for w, p in ((71, .3), (83, 1.9), (97, .8)))
def add3(*a): return tuple(sum(c) for c in zip(*a))
def cam(eye, tgt, fov, sh=(0, 0, 0), **kw): camera(tuple(a + b for a, b in zip(eye, sh)), tuple(a + b * .5 for a, b in zip(tgt, sh)), fov, **kw)
def pulse(u, t0, d): x = (u - t0) / d; return math.sin(clamp(x) * PI)
# ---------------------------------------------------------------- the cast
SKM = lambda c: mat('skin' + c, c, .5, spec=.35)
TAN = SKM('#D79A66')
J = Av('jake', shirt, JEAN, 'classic', '#5A3622', sword=True)
R = Av('rico', band('#B8232C', '#F4E9D8', 1.25, -.02, .80), pant('#262835'), 'short', '#17141A', skin=TAN, size=1.32, sleeve=lambda nm, off: TAN)
EM = Av('emma', band('#2E9470', '#EAF5EE', 1.25, -.02, .82), pant('#2B3350'), 'pony', '#B4472A')
GR = Av('gran', plain('#8E6BB8'), pant('#5A4A78'), 'bun', '#DCDCE6', skin=SKM('#EDBE98'), size=.94)
C1 = Av('c1', band('#E0A030', '#FFFFFF', 1.25, -.02, .82), pant('#3B4A2E'), 'beanie', '#2D7E9E', skin=SKM('#A86F48'))
C2 = Av('c2', plain('#E58FB0'), pant('#46506E'), 'long2', '#3B2418')
C3 = Av('c3', band('#3D6FB8', '#F2E6C8', 1.25, -.02, .82), pant('#6B4A32'), 'messy', '#C89A4A')
CAST = [J, R, EM, GR, C1, C2, C3]; W = Warden(); REST = [(o, o.matrix_basis.copy()) for o in W.parts]; LI0 = W.li.matrix_basis.copy()
STAND = dict(ra=(.10, .10, .22, 0), la=(.10, .10, .22, 0), rl=(-.06, .08, .06), ll=(.08, .08, .06), cr=.01, ln=.02, tw=0., sd=0., hy=0., hp=0., hr=0., roll=0., flip=0., x=0., y=0., z=0., yaw=0., face='calm', blade=0., glow=0., tr=0., tl=0., tth=1., cup=1., size=1.)
HOLD = dict(ra=(.50, .12, 1.22, 0), tr=.95, td=(-.12, -.10, 1.))                                    # a torch held up in the right hand
MATCH = dict(tr=.62, tth=.42, cup=0., td=(.06, -.12, 1.))                                          # Jake's torch is a matchstick
GUARD = dict(ra=(.95, -.25, .75, .35), la=(1.0, -.35, .7, 0), rl=(-.5, .18, .55), ll=(.6, .15, .7), cr=.12, ln=.22, tw=-.25)
W0 = dict(ra=(.55, .12, 1.0), la=(.95, .02, .55), rl=(-.22, .08, .12), ll=(.24, .08, .2), ln=.10, cr=.04, tw=0., sd=0., hy=0., hp=0., hr=0., fire=1., blue=0., mo=0., ey=0., hs=1., size=1., x=0., y=0., z=0., yaw=0.)
WY = 2.6
def walk(w, a=.6, arms=True):
    s, c = math.sin(w), math.cos(w); d = dict(rl=(a * s, .05, .12 + .9 * a * max(0, c)), ll=(-a * s, .05, .12 + .9 * a * max(0, -c)), z=.05 * a * abs(c), tw=.12 * a * s)
    if arms: d.update(ra=(-a * s * 1.1, .10, .35, 0), la=(a * s * 1.1, .10, .35, 0))
    return d
def wwalk(w, a=.45): s, c = math.sin(w), math.cos(w); return dict(rl=(a * s, .08, .15 + .9 * a * max(0, c)), ll=(-a * s, .08, .15 + .9 * a * max(0, -c)), cr=.05 + .05 * abs(s), sd=.05 * s)
# ---------------------------------------------------------------- fire
def fmat(name, edge, mid, core, k=1.):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputMaterial'); em = nt.nodes.new('ShaderNodeEmission'); lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .42; cr = nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(lw.outputs['Facing'], cr.inputs[0]); nt.links.new(cr.outputs[0], em.inputs['Color'])
    e = cr.color_ramp.elements; e[0].position = .12; e[1].position = .78; e[0].color = tuple(v * core[1] for v in hexc(core[0])[:3]) + (1,); e[1].color = tuple(v * edge[1] for v in hexc(edge[0])[:3]) + (1,); q = e.new(.42); q.color = tuple(v * mid[1] for v in hexc(mid[0])[:3]) + (1,); em.inputs['Strength'].default_value = k; nt.links.new(em.outputs[0], o.inputs[0]); return m
FM = dict(o=fmat('fo', ('#FF2A00', .9), ('#FF6A06', 1.0), ('#FFC02A', 1.25)), b=fmat('fb', ('#0422FF', .85), ('#0A5CFF', .95), ('#4CC4FF', 1.2)))
FCOL = dict(o='#FF8A2E', b='#3E9BFF'); POOL = [light(f'fl{i}', 'POINT', (0, 0, 0), 0, '#FFFFFF', .12) for i in range(9)]; NL = [0]
def drop(p, s, t, m, seed=0., up=(0, 0, 1), lean=(0., 0.), tall=1., nz=10, ns=12):
    """one teardrop of fire standing on p"""
    V, F = [], []; q = Vector(up).normalized().to_track_quat('Z', 'Y').to_matrix(); p = Vector(p)
    for j in range(nz + 1):
        v = j / nz; r = s * .62 * (v ** .55) * (1 - v) ** .85 * 1.6 + 1e-4; z = v * 1.75 * s * tall; ox = s * (.20 * math.sin(v * 4.2 - t * 11 + seed) * v + lean[0] * v ** 1.4); oy = s * (.16 * math.sin(v * 3.6 - t * 9 + seed * 1.7) * v + lean[1] * v ** 1.4)
        for i in range(ns): a = i / ns * 2 * PI; V.append(tuple(p + q @ Vector((ox + r * math.cos(a), oy + r * math.sin(a), z - .12 * s))))
    for j in range(nz): F += [(j * ns + i, j * ns + (i + 1) % ns, (j + 1) * ns + (i + 1) % ns, (j + 1) * ns + i) for i in range(ns)]
    F.append(tuple(range(ns - 1, -1, -1))); me = bpy.data.meshes.new('fd'); me.from_pydata(V, [], F); smooth(me); o = fx(obj('fd', me, m)); o.visible_shadow = False; return o
def lamp_at(p, e, col, size=.12):
    if NL[0] >= len(POOL) or e <= 0: return
    l = POOL[NL[0]]; NL[0] += 1; l.hide_render = False; l.matrix_basis = TR(*p); l.data.energy = e; l.data.color = hexc(col)[:3]; l.data.shadow_soft_size = size
def flame(p, s, t, kind='o', seed=0., lean=(0., 0.), e=None, embers=True):
    """a torch flame: one tall lick and four short ones that jump; e = watts of its light"""
    if s < .004: return
    m = FM[kind]; p = Vector(p); drop(p, s * (1 + .08 * math.sin(t * 17 + seed)), t, m, seed, lean=lean, tall=1.12 + .16 * math.sin(t * 13 + seed * 2))
    if s > .11:
        for i in range(4): a = i * PI / 2 + .6 + seed; h = .5 + .28 * math.sin(t * (14 + 2 * i) + i * 2.1 + seed); drop(p + Vector((math.cos(a) * s * .34, math.sin(a) * s * .34, 0)), s * .62, t + i, m, seed + i, lean=(lean[0] + .25 * math.cos(a), lean[1] + .25 * math.sin(a)), tall=.7 + h, nz=7, ns=9)
    if embers and s > .16:
        for i in range(5): v = (t * 1.3 + i * .21 + seed) % 1; fx(sph('em', .022 * (1 - v) * (1 + s), m, None, p + Vector((s * (.5 * math.sin(i * 2.4 + v * 5) + lean[0] * v * 2), s * .5 * math.cos(i * 3.1 + v * 4), s * (1.2 + 2.4 * v)))))
    lamp_at(p + Vector((0, -.05, s * .9)), (e if e is not None else 900 * s * s + 60 * s) * (1 + .10 * math.sin(t * 23 + seed)), FCOL[kind], .08 + s * .3)
def smoke(p, u, n=5, s=.12, life=1.1, seed=0, col='#8A92AE'):
    if not (0 <= u < life): return
    m = soft(mat('smk' + col, col, 1.), .7); rg = np.random.default_rng(seed)
    for i in range(n): v = clamp((u - i * .07) / life); z = s * (.35 + 1.2 * v) * (1 - v) ** .6; (z > .004 and u > i * .07) and fx(sph('sm', z, m, None, (p[0] + .10 * math.sin(i * 2 + v * 6) + rg.uniform(-.04, .04), p[1] + rg.uniform(-.04, .04), p[2] + .9 * v + .05 * i)))
def stream(p0, p1, u, t, kind='o', s=.3, n=12, swirl=.35):
    """fire torn off a torch and sucked along a corkscrew"""
    a, b = Vector(p0), Vector(p1); d = b - a; L = d.length; f = d.normalized(); r = f.cross(Vector((0, 0, 1))).normalized(); w = r.cross(f)
    pt = lambda v: a + d * v + (r * math.cos(v * 9 + t * 8) + w * math.sin(v * 9 + t * 8)) * swirl * math.sin(clamp(v) * PI) * .8 + Vector((0, 0, .5 * math.sin(clamp(v) * PI)))
    for i in range(n):
        v = i / n + (t * 1.9) % (1 / n); 
        if v > u * 1.7 or v > 1: continue
        q = pt(v); g = pt(min(1.02, v + .05)) - q; drop(q, s * (1 - .55 * v) * (.75 + .35 * math.sin(i * 2.3)), t + i, FM[kind], i, up=g, tall=1.5, nz=7, ns=9)
    lamp_at(pt(.35), 160 * s, FCOL[kind]); lamp_at(pt(.75), 160 * s, FCOL[kind])
# ---------------------------------------------------------------- the street lamps, windows and bulbs together
WARM = dict(lampg='#FFB357', win0='#FF9E3D', win1='#FF8A35', bulb0='#FFD08A', bulb1='#FF9E8A', bulb2='#FFE9B0', L='#FFA552'); BLUE = dict(lampg='#3E94FF', win0='#3E86FF', win1='#2F6CFF', bulb0='#6FC0FF', bulb1='#5A8CFF', bulb2='#A8E4FF', L='#4A9BFF')
def lampset(l, q, c): l.data.energy = 190 * q; l.data.color = hexc(c)[:3]; l.hide_render = q < .02
def town(k=1., blue=False, win=None):
    """k: one number, or one per street lamp (front to back); win: windows + bulbs"""
    ks = list(k) if isinstance(k, (list, tuple)) else [k] * 4; ks = ks + [ks[3]] * (7 - len(ks)); c = BLUE if blue else WARM; w = sum(ks) / 7 if win is None else win
    for i, q in enumerate(ks): setem(MATS[f'lampg{i}'], 16. * q + .02, c['lampg']); i < 4 and lampset(LAMPS[i], q, c['L'])
    for nm, e in (('win0', 3.4), ('win1', 1.6), ('bulb0', 9.), ('bulb1', 9.), ('bulb2', 9.)):
        if nm in MATS: setem(MATS[nm], e * w + .01, c[nm]); MATS[nm].node_tree.nodes[MATS[nm]['_b']].inputs['Base Color'].default_value = hexc(c[nm] if w > .05 else '#2A2E48')
# ---------------------------------------------------------------- props: a loaded cart for Rico, a lost torch
def mk_cart():
    n0 = set(bpy.data.objects); r = joint('cart'); wd = mat('cw', '#8A5A34', .75, bump=.4, bscale=20); dk = mat('cd', '#5A3822', .75, bump=.4, bscale=20); ir = MATS['iron']; box('bed', (2.3, 1.25, .16), wd, r, (0, 0, 0), .03)
    for y in (-.6, .6): [box('pl', (2.3, .07, .2), dk, r, (0, y, .2 + .26 * q), .02) for q in (0, 1)]
    for x in (-1.12, 1.12): box('pe', (.07, 1.25, .46), dk, r, (x, 0, .3), .02)
    for x in (-.62, .62):
        for y in (-.74, .74): cyl('wh', .42, .12, dk, r, (x, y, -.22), .03, RX(PI / 2)); cyl('hu', .12, .2, ir, r, (x, y, -.22), .03, RX(PI / 2)); 
    for i, (x, y, c) in enumerate(((-.65, 0, '#D9772B'), (0, .1, '#E0A83A'), (.65, -.05, '#C4512E'), (.3, .35, '#D9772B'), (-.3, -.3, '#E0A83A'))): sph('pk', .33, mat('pk' + c, c, .5), r, (x, y, .42 + .05 * (i % 2)), (1, 1, .8))
    return r, [o for o in bpy.data.objects if o not in n0 and o.type == 'MESH']
CART, CARTP = mk_cart()
def mk_stick():
    n0 = set(bpy.data.objects); r = joint('lost'); cyl('ls', .05, .95, MATS['twood'], r, (0, 0, 0), .012, RX(PI / 2)); lathe('lc', [(.07, -.09), (.13, .06), (.13, .09), (.09, .09)], MATS['tiron'], r, (0, -.5, 0), 20, RX(PI / 2)); return r, [o for o in bpy.data.objects if o not in n0 and o.type == 'MESH']
LOST, LOSTP = mk_stick()
def prop(root, parts, M):
    for o in parts: o.hide_render = False
    root.matrix_basis = M
def trail(f, u, n=9, dt=.011, a=.55, b=1.66, m=CYT):
    A, B = [], []
    for i in range(n, -1, -1): J.pose(f(u - i * dt)); p, q = J.tip(a, b); w = 1 - (i / n) ** 1.4; A.append(q + (p - q) * w); B.append(q)
    ribbon(A, B, m)
def whead(o=(0, -.35, .6)): bpy.context.view_layer.update(); return W.head.matrix_world @ Vector(o)
# ================================================================ the shots
SH = []
def shot(name, t0, two=False):
    def d(f): SH.append(dict(name=name, t0=round(t0 * FPS) / FPS, f=f, two=two)); return f
    return d
def jk(u, K, **kw): J.pose(dict(keys(u, [(K[0][0], dict(STAND, **MATCH, **kw), 'io')] + K if False else [(K[0][0], dict(dict(STAND, **MATCH), **dict(kw, **K[0][1])))] + K[1:])))
SPARK = .098
def tableau(tq, fire=1., spark=1., lean=None, face='up', k=0.):
    """the picture the film opens and closes on: Jake guards his spark, the giant's lantern is over him.  tq = seconds from the loop point"""
    wob = .02 * math.sin(tq * 5); J.pose(dict(STAND, **MATCH) | dict(x=-.12, y=-1.35, yaw=.10, ra=(.70, -.50, 1.05, 0), la=(.80, -.60, 1.25, 0), td=(-.14, -.22, 1.), ln=.10 + wob, cr=.05, rl=(-.12, .1, .2), ll=(.14, .1, .2), hp=.06 + .02 * math.sin(tq * 7), hy=.06, face=face))
    ln = lean if lean is not None else (-.55 - .25 * math.sin(tq * 9), .1); p = J.ttip(); flame(p, SPARK * spark, tq, 'b', 1., ln, e=26 * spark)
    if fire > .01: W.pose(dict(W0, x=.42, y=1.15 - .25 * k, ln=.36 + .10 * k, hp=-.10 + .03 * math.sin(tq * 2.2), hr=.10 * math.sin(tq * 1.6), fire=fire * (1 + .05 * math.sin(tq * 31)), ra=(.5, .28, .9), la=(.8, .2, .6), mo=.0, cr=.10))
CAM0 = dict(eye=(.12, -5.55, 1.55), tgt=(.12, 0, 2.18), fov=48)
def camt(k=0., sh=(0, 0, 0)): cam(L3(CAM0['eye'], (.10, -5.0, 1.55), k), L3(CAM0['tgt'], (.10, 0, 2.2), k), CAM0['fov'], sh, key=.42, rim=.9)
@shot('s01', 0.)
def s01(T, u, d):                                   # frame 0 is still the picture the film ends on, then the giant lunges at once (27 Dec: the still opening of the bell Short was swiped by 40%)
    town(0.); g = at('goes'); o = clamp((T - g) / .32); hit = .12; rr = math.exp(-max(0, u - .55) * 7) if u > .08 else 0.
    w = keys(u, [(0, dict(W0, x=.42, y=1.15, ln=.36, hp=-.10, hr=0., fire=1., ra=(.5, .28, .9), la=(.8, .2, .6), cr=.10)), (.24, dict(x=.46, y=.42, ln=.84, hp=.40, cr=.26, mo=.92, fire=1.7, ra=(.9, .5, .8), la=(1.1, .35, .5)), 'out'), (.72, dict(x=.44, y=.36, ln=.88, hp=.44)), (1.05, dict(mo=.25, fire=1.15, ln=.78, hp=.36, y=.5)), (g + .02, dict(x=.40, ln=.80, hp=.40)), (g + .20, dict(mo=.95, ln=.90, hp=.48, y=.34, fire=1.3), 'back'), (g + .40, dict(mo=.0, fire=2.0)), (d, dict(ln=.70, hp=.30, fire=1.7))])
    W.pose(dict(w, hr=w['hr'] + .13 * rr * math.sin(u * 58), hy=-.16 * clamp(u / .2)))
    fl = EZ['out'](clamp((u - .04) / .18)); J.pose(dict(STAND, **MATCH) | dict(x=-.12 + .02 * fl, y=-1.35 - .05 * fl, yaw=.10 - .10 * fl, ra=(.70, -.50, 1.05, 0), la=(.80, -.60, 1.25, 0), td=(-.14 - .10 * fl, -.22, 1.), ln=.10 + .16 * fl * (.5 + .5 * rr), cr=.05 + .06 * fl, rl=(-.12, .1, .2 + .15 * fl), ll=(.14, .1, .2 + .15 * fl), hp=.06 - .05 * fl, hy=.06 + .03 * rr * math.sin(u * 60), face='up' if u < .05 else 'scream' if u < .80 or o >= 1 else 'wide'))
    p = J.ttip(); flame(p, SPARK * (1 - .25 * rr * fl) * (1 - ease(o)), T, 'b', 1., (-.55 - .25 * math.sin(T * 9) - 1.0 * rr * fl if T < g - .25 else -.6 + 1.6 * o, .1), e=26 * (1 - o)); smoke(p, T - g - .30, 6, .07, .9)
    if u > .10: sparks(tuple(whead((0, -.45, .45))), u - .10, 30, 11, 6.5, FM['o'], .6); puffs((.5, -.1, 0), u - .14, 10, 6, 1.7, .7)
    q = EZ['out'](clamp(u / .3)); cam(L3(CAM0['eye'], (-.02, -5.25, 1.55), q), L3(CAM0['tgt'], (-.10, 0, 2.14), q), CAM0['fov'], add3(shake(u, hit, .13, 5.), shake(T, g + .35, .05)), key=.42, rim=.9); return dict(glow=1., title=1, lines=.55 * (1 - clamp((u - .30) / .2)) if u > .03 else 0.)
@shot('s02', at('it', 0) - .12)
def s02(T, u, d):
    town(0.); c = at('comes') - (T - u); w = keys(u, [(0, dict(W0, y=3.4, x=.2, fire=1.3, ln=.30, mo=.7)), (c + .28, dict(y=.55, ln=.62, hp=.30, ra=(1.9, .35, .3), la=(.5, .3, .8), mo=1.1, fire=1.9), 'inn'), (c + .5, dict(y=.40, ln=.74, hp=.42, ra=(1.55, .22, .15))), (d, dict(y=.28, ln=.80, hp=.46, ra=(1.5, .16, .1), hr=.1))]); W.pose(dict(w, **{k: v for k, v in wwalk(u * 11, .5 if u < c + .28 else .15).items()}))
    st = c + .28; debris((.2, .2, .1), u - st, 14, 3, 4.6, s=.7); puffs((.3, .2, 0), u - st, 12, 2, 1.8); cam((.05, -3.35, .8), (.15, .6, 2.85), 62, shake(u, st, .22, 5.), key=.25, rim=.8); return dict(glow=1.1, lines=.5 if u < st else 0.)
def crowd_walk(T, y=0., sp=1., a=.42, faces=('grin', 'smile', 'smile', 'grin', 'proud'), who=None, kind='o', s=.2):
    for i, (c, x, dy, sz) in enumerate(((C1, -1.15, .0, 1.), (EM, .15, -.75, 1.1), (C3, 1.25, .25, 1.), (C2, -.55, 1.55, .9), (GR, .85, 1.7, 1.))):
        w = T * 7.5 * sp + i * 1.4; p = dict(STAND, **HOLD) | walk(w, a, False) | dict(x=x, y=y + dy, yaw=-x * .06, la=(math.sin(w) * a, .12, .4, 0), face=faces[i], hr=.05 * math.sin(w)); c.pose(p); flame(c.ttip(), s * sz, T, kind, i * 1.3, (0, .35))
@shot('s03', at('so', 0) - .10)
def s03(T, u, d):
    town(1.); crowd_walk(T, 1.2 - 1.5 * u); k = ease(u / d); cam(L3((.45, -5.0, 1.15), (.25, -6.0, 1.35), k), (.05, 1., 1.85), 52, key=.8); return dict(glow=.8)
@shot('s04', at('and', 0) - .06)
def s04(T, u, d):                                   # three fires, each bigger than the last
    town(1.); tt = [.0, at('bigger') - (T - u) - .02, at('fire', 1) - (T - u) - .05]
    for i, (c, x, y, s, f) in enumerate(((C2, -1.35, .55, .13, 'smile'), (C1, -.10, .15, .27, 'grin'), (C3, 1.45, -.35, .46, 'proud'))):
        g = clamp((u - tt[i]) / .18); q = EZ['back'](g) if g > 0 else 0.; c.pose(dict(STAND, **HOLD) | dict(x=x, y=y, yaw=-.10 * x, ra=(.5 + .75 * q, .14, 1.22 - .30 * q, -.35 * q), face=f if g > 0 else 'calm', z=.10 * pulse(u, tt[i], .25))); flame(c.ttip(), s * (.4 + .6 * q), T, 'o', i, e=(900 * s * s + 50 * s) * (.3 + .7 * q))
    k = ease(clamp(u / d)); cam(L3((-1.2, -4.0, 1.5), (.95, -4.3, 1.05), k), L3((-1.0, .3, 1.75), (.85, 0, 2.0), k), 47, key=.8); return dict(glow=.9)
@shot('s05', at('stronger') - .16)
def s05(T, u, d):                                   # Rico carries a cart of pumpkins on one hand
    town(1.); h = at('stronger') - (T - u); w = u * 9; z = .06 * math.sin(u * 22) * math.exp(-u * 3); R.pose(dict(STAND) | dict(x=.1, y=.2, yaw=.12, tr=.85, td=(-.25, -.1, 1.), ra=(.62, .30, 1.1, 0), la=(2.95, .10, .12, 0), rl=(-.16, .22, .2), ll=(.18, .22, .25), cr=.07 + z, face='proud' if u < h + .55 else 'grin', hy=-.1)); flame(R.ttip('r'), .50 + .08 * math.sin(u * 9), T, 'o', 2., e=260)
    hp = R.hand('l') @ Vector((0, 0, -.18)); prop(CART, CARTP, TR(hp.x - .12, hp.y, hp.z + .30 + z) @ RZ(.25) @ RY(.05 * math.sin(u * 8)) @ Matrix.Scale(.92, 4)); C2.pose(dict(STAND) | dict(x=-1.5, y=1.6, yaw=-.7, face='wide', ra=(2.6, -.1, .8, 0), la=(2.6, -.1, .8, 0))); C1.pose(dict(STAND) | dict(x=1.75, y=1.9, yaw=.6, face='scream', ra=(.6, .3, .8, 0), la=(.6, .3, .8, 0)))
    cam(L3((.9, -5.9, .55), (.55, -5.5, .5), ease(u / d)), (.12, .2, 2.32), 54, key=.9); return dict(glow=1.)
@shot('s06', at("rico's") - .10)
def s06(T, u, d):                                   # his torch goes off like the sun
    b = at('sun') - (T - u) - .02; q = EZ['back'](clamp((u - b) / .22)) if u > b else 0.; town(1. - .5 * q); R.pose(dict(STAND) | dict(x=0., y=.5, yaw=.05, tr=1.0, td=(-.05, 0, 1.), ra=mix((.7, .2, 1.1, 0), (2.75, .06, .16, -1.25), ease(clamp((u - b + .30) / .25))), la=(.35, .55, 1.6, 0), face='smirk' if u < b else 'grin', hp=.08, rl=(-.1, .2, .1), ll=(.1, .2, .1)))
    flame(R.ttip('r'), .42 + .62 * q + .05 * math.sin(T * 21), T, 'o', 3., e=160 + 900 * q)
    for c, x, y in ((C3, -1.05, -1.15), (EM, 1.0, -1.35)): fl = u > b + .05; c.pose(dict(STAND) | dict(x=x, y=y, yaw=PI + x * .35, face='wide', ra=mix((.2, .1, .3, 0), (2.3, -.35, 1.2, 0), ease(clamp((u - b) / .2))), la=mix((.2, .1, .3, 0), (2.2, .25, .9, 0), ease(clamp((u - b) / .2))), ln=-.18 * q, cr=.14 * q))
    k = ease(u / d); cam(L3((.15, -6.0, 1.0), (.10, -5.5, .85), k), (0, 0, 2.35), 55, shake(u, b, .10), key=.8 * (1 - .5 * q)); return dict(glow=1.2 + .5 * q, flash=.5 * (1 - clamp((u - b) / .16)) if 0 <= u - b < .16 else 0, fcol='o', lines=.35 * q)
@shot('s07', at('grandma') - .10)
def s07(T, u, d):                                   # Grandma has two: they lift her off the road
    town(1.); b = at('two') - (T - u); k = clamp((u - b + .05) / .5); up = EZ['inq'](k) * 1.9 + max(0, u - b - .45) * 2.6; q = ease(clamp((u - b + .25) / .2)); GR.pose(dict(STAND) | dict(x=.0 + .05 * math.sin(u * 20) * q, y=.0, z=up, yaw=.15 + .35 * math.sin(u * 5) * q, tr=.8, tl=.8, tdr=mix((-.1, -.1, 1.), (-.25, -.05, -1.), q) if q in (0., 1.) else (-.9, -.2, .9 - 1.8 * q), tdl=mix((.1, -.1, 1.), (.25, -.05, -1.), q) if q in (0., 1.) else (.9, -.2, .9 - 1.8 * q), ra=mix((.5, .3, 1.2, 0), (-.05, .55, .1, -1.35), q), la=mix((.5, .3, 1.2, 0), (-.05, .55, .1, -1.35), q), rl=mix((0, .06, .05), (.5, .1, 1.1), q), ll=mix((0, .06, .05), (.1, .1, .7), q), face='proud' if u < b else 'grin', hp=.1 * q))
    for i, s in enumerate('rl'):
        p = GR.ttip(s); 
        if q < .5: flame(p, .30, T, 'o', i * 2., e=100)
        else:
            for j in range(3): drop(p + Vector((0, 0, .05)), .42 - .07 * j, T + j, FM['o'], j + i, up=(.1 * math.sin(T * 30 + j), 0, -1), tall=1.6 + .3 * j)
            lamp_at(p - Vector((0, 0, .4)), 230, FCOL['o'])
    puffs((0, 0, 0), u - b, 14, 5, 2.2, .9, 1.1); C1.pose(dict(STAND) | dict(x=1.35, y=1.0, yaw=.5, face='wide', hp=.35 * k, ra=(.5, .4, .8, 0), la=(.5, .4, .8, 0)))
    cam((.25, -5.2, .75), (0.05, 0, 1.35 + .55 * min(up, 2.6)), 54, shake(u, b, .08, 3.), key=.9); return dict(glow=1.1)
@shot('s08', at('and me') - .10, True)
def s08(T, u, d):                                   # and me?
    town(1.); h = at('me', 0) - (T - u); jk(u, [(0, dict(x=0., y=-.4, yaw=.04, ra=(.35, .05, .5, 0), face='side', hy=-.2)), (h + .05, dict(face='calm', hy=0.)), (h + .42, dict(ra=(.85, -.40, 1.1, 0), face='calm'), 'back')]); flame(J.ttip(), SPARK * .9, T, 'b', 1., e=16, embers=False)
    cam((-.05, -4.1, 1.65), (-.06, 0, 1.66), 42, key=1.0); return dict(glow=.8)
@shot('s09', at('one', 0) - .14, True)
def s09(T, u, d):                                   # ONE. TINY. BLUE. SPARK.: four steps closer
    town(1.); n = sum(T >= at(w, 0) - .04 for w in ('one', 'tiny', 'blue', 'spark')); ex = ('calm', 'down', 'down', 'sad', 'sad')[n]; jk(u, [(0, dict(x=0., y=-.4, yaw=.0, ra=(.72, -.52, 1.12, 0), td=(.0, -.05, 1.), tr=.50, ln=.04, hp=-.06, face=ex))]); J.tex.image = J.img[ex]; p = J.ttip(); wob = .06 * math.sin(T * 9); flame(p, SPARK * (.8 + .1 * math.sin(T * 27)), T, 'b', 1., (wob, 0), e=20, embers=False)
    c = [(2.9, 34), (2.35, 30), (1.8, 27), (1.35, 24), (1.02, 21)][n]; t0 = [0., at('one', 0), at('tiny', 0), at('blue', 0), at('spark', 0)][n] - .04; z = 1 + .05 * math.exp(-(T - t0) * 14) if n else 1.; tg = L3((p.x * .3, p.y + .3, p.z + .02), (p.x + .035, p.y, p.z + .05), n / 4); cam((p.x * (.6 + .4 * n / 4), p.y - c[0] * z, p.z + .04), tg, c[1], key=.9); return dict(glow=.9)
@shot('s10', at('they call') - .12, True)
def s10(T, u, d):                                   # Rico blows at it
    town(1.); b = at('matchstick') - (T - u) - .1; blow = clamp((u - b) / .12) * clamp((d - .12 - u) / .1); jk(u, [(0, dict(x=-.62, y=-.2, yaw=.45, ra=(.8, -.22, 1.05, 0), td=(-.1, -.12, 1.), face='sad')), (b, dict(face='sad', la=(.2, .1, .3, 0))), (b + .16, dict(face='up', la=(1.15, -.45, .95, 0), ln=-.14, tw=.25, cr=.08), 'out')])
    R.pose(keys(u, [(0, dict(STAND, x=.98, y=.05, yaw=-1.0, ln=.18, face='grin', ra=(.2, .2, .4, 0), la=(-.6, .35, 1.3, 0), hr=.05)), (b - .06, dict(ln=.10, hp=.1)), (b + .10, dict(ln=.50, hp=-.02, face='shout', x=.86), 'out')])); flame(J.ttip(), SPARK * (1 - .45 * blow), T, 'b', 1., (-1.7 * blow, .2 * blow), e=16, embers=False)
    if blow > .2:
        m = mat('air', '#D8E6FF', 1., emis=.35); hp = R.at('head', (0, -.32, .12)); tp = J.ttip()
        for i in range(7): v = (u * 3.4 + i / 7) % 1; q = hp + (tp - hp) * v * 1.15 + Vector((0, 0, .09 * math.sin(i * 2.6))); fx(box('ar', (.016, .016, .16), m, None, q, 0, (tp - hp).to_track_quat('Z', 'Y').to_matrix().to_4x4()))
    for c, x, f in ((C3, -1.55, 'grin'), (C2, .05, 'grin'), (C1, 1.7, 'blink')): lf = .05 * abs(math.sin(u * 15 + x * 3)); c.pose(dict(STAND, **HOLD) | dict(x=x, y=2.1, yaw=-x * .15, face=f, z=lf, ln=-.10 + lf, la=(1.6, -.1, .1, 0))); flame(c.ttip(), .2, T, 'o', x)
    cam(L3((.05, -5.0, 1.5), (.05, -4.6, 1.5), ease(u / d)), (.10, 0, 1.75), 48, key=.95); return dict(glow=.8)
@shot('s11', at('then', 0) - .14)
def s11(T, u, d):                                   # every streetlight dies, from the back to the front
    a = at('every', 0) - (T - u); ks = [1 - clamp((u - a - .22 * (3 - i)) / .08) for i in range(4)]; ks = [k if k in (0., 1.) else k * (math.sin(u * 90) > 0) for k in ks]; town(ks, win=max(0., 1 - clamp((u - a) / .7)))
    for i, (c, x, y, yw) in enumerate(((EM, -.95, -.4, 2.7), (J, -.05, -1.0, 2.95), (GR, 1.05, .1, 3.4))):
        q = clamp((u - a) / .3); p = dict(STAND, **(MATCH if c is J else HOLD)) | dict(x=x, y=y, yaw=yw, ra=(.55, .05, 1.2, 0), hp=.12 * q, ln=-.03 * q); c.pose(p); flame(c.ttip(), SPARK if c is J else .2, T, 'b' if c is J else 'o', i, e=14 if c is J else None)
    cam(L3((.25, -5.9, 2.3), (.15, -5.2, 2.0), ease(u / d)), (0, 4., 2.25), 56, key=.5 * (.35 + .65 * sum(ks) / 4), rim=.6); return dict(glow=.9)
@shot('s12', at('died') + .12, True)
def s12(T, u, d):                                   # dark: only the torches on their faces, and a step that shakes them
    town(0.); st = [.52, .98]; j = sum(.05 * math.exp(-(u - s) * 9) * math.sin((u - s) * 50) for s in st if u > s); EM.pose(dict(STAND, **HOLD) | dict(x=-.44, y=-.2, yaw=.12, ra=(.6, -.40, 1.25, 0), tr=.8, face='wide' if u < st[0] else 'up', z=abs(j), hy=.12)); flame(EM.ttip(), .17, T, 'o', 1., (.2, 0)); jk(u, [(0, dict(x=.52, y=0., z=abs(j), yaw=-.12, ra=(.85, -.45, 1.05, 0), face='sideL')), (st[0] + .05, dict(face='wide')), (d, dict())]); flame(J.ttip(), SPARK, T, 'b', 2., e=18)
    cam((0., -4.5, 1.72), (.02, 0, 1.75), 42, (0, 0, j), key=.18, rim=.7); return dict(glow=.9)
@shot('s13', at('and the lamp') - .10)
def s13(T, u, d):                                   # a lamp that is not a lamp walks in
    town(0.); li = .30; w = keys(u, [(0, dict(W0, y=8.6, fire=.02, ln=.18, hp=-.3)), (li, dict(fire=.03)), (li + .07, dict(fire=2.4), 'out'), (li + .25, dict(fire=1.1, hp=.02)), (d, dict(fire=1.15))]); s0 = .62; sp = clamp((u - s0) / (d - s0)); y = 8.6 - 4.6 * sp; W.pose(w | dict(y=y) | (wwalk((u - s0) * 7.2, .55) if u > s0 else {}))
    for i, ts in enumerate((s0 + .32, s0 + .32 + PI / 7.2)): c = (.5 * (-1) ** i, 8.6 - 4.6 * clamp((ts - s0) / (d - s0)) - .5); puffs(c + (0,), u - ts, 9, i, 1.5, .7); cracks(c, clamp((u - ts) / .08), i, .9); 
    for c, x, yy in ((C1, -1.35, -1.2), (C2, 1.4, -1.5)): c.pose(dict(STAND, **HOLD) | dict(x=x, y=yy, yaw=PI - x * .15, ln=-.12, cr=.06, ra=(.5, .1, 1.25, 0))); flame(c.ttip(), .16, T, 'o', x)
    cam(L3((.0, -5.4, .85), (.0, -4.9, .75), ease(u / d)), (0, 4., 2.05), 50, add3(shake(u, s0 + .32, .09), shake(u, s0 + .32 + PI / 7.2, .11)), key=.25, rim=.7); return dict(glow=1.2)
@shot('s14', at('it eats') - .12)
def s14(T, u, d):                                   # it eats fire
    town(0.); b = at('eats') - (T - u) - .02; q = clamp((u - b) / .75); end = b + .95; W.pose(keys(u, [(0, dict(W0, x=1.35, y=1.0, yaw=-.75, ln=.42, hp=-.05, fire=1.1, mo=.2)), (b, dict(mo=1.1, ln=.55, hp=.05), 'back'), (end - .1, dict(fire=1.9)), (end + .05, dict(mo=.0, ln=.45, fire=2.3)), (d, dict(fire=1.6))]))
    C1.pose(keys(u, [(0, dict(STAND, **HOLD) | dict(x=-1.0, y=-.5, yaw=1.05, ra=(1.0, .1, .9, 0), td=(.3, 0, 1.), face='wide', ln=-.1)), (b + .1, dict(ln=.16, ra=(1.45, .05, .4, .1), face='scream')), (end, dict(ln=-.16, ra=(.8, .1, .8, 0), face='scream'))])); p = C1.ttip(); flame(p, .24 * (1 - q), T, 'o', 1., (1.2 * q, 1.2 * q))
    if b < u < end: stream(p, whead((0, -.42, .42)), clamp((u - b) / .5), T, 'o', .30)
    smoke(p, u - end + .1, 5, .08); cam(L3((-.75, -6.1, 1.3), (-.55, -5.7, 1.35), ease(u / d)), (.16, .1, 2.0), 52, shake(u, end, .05), key=.5, rim=.8); return dict(glow=1.1)
@shot('s15', at('rico swung') - .12)
def s15(T, u, d):                                   # Rico swings the sun at it
    town(0.); h = at('first') - (T - u) + .06; rf = lambda v: keys(v, [(0, dict(STAND, x=-.95, y=-2.3, yaw=PI - .30, tr=1.15, ra=(-1.0, .6, .5, -.4), la=(1.1, .3, .7, 0), face='shout', ln=.2)), (h - .30, dict(y=-1.6, z=.55, ra=(-1.7, .55, .4, -.7), rl=(1.1, .1, 1.3), ll=(-.6, .1, .9)), 'out'), (h, dict(y=-.55, z=.85, x=-.45, yaw=PI - .1, ra=(1.75, -.15, .15, -.2), ln=.35), 'inn'), (h + .18, dict(y=-.4, z=.2, ra=(.6, -.35, .15, -.2), ln=.6)), (d, dict(z=0., ln=.62, cr=.18, rl=(.7, .2, 1.1), ll=(-.4, .2, .9)))])
    q = clamp((u - h) / .10); W.pose(keys(u, [(0, dict(W0, y=1.9, fire=1.2, x=.25, yaw=.1)), (h - .02, dict()), (h + .10, dict(ln=-.10, tw=.25, hy=.2), 'out'), (d, dict(ln=.02, tw=.12, fire=1.5))])); R.pose(rf(u)); p = R.ttip('r'); flame(p, .62 * (1 - .25 * q), T, 'o', 3., (0, -.8 if u < h else .5), e=420)
    if u > h - .02:                                 # the fire wraps the giant
        v = u - h; hc = whead((0, -.3, .1)); rg = np.random.default_rng(3); [drop(hc + Vector((x_, y_, z_)), s_ * clamp(v / .1 - .04 * i) * (1 - clamp((v - .35) / .35) * .6), T + i * .7, FM['o'], i * 1.9, lean=(.45 * math.sin(i * 2.2 + T * 9), .2), tall=1.0 + .4 * math.sin(T * 15 + i)) for i, (x_, y_, z_, s_) in enumerate(zip(rg.uniform(-1.15, 1.15, 20), rg.uniform(-.75, .35, 20), rg.uniform(-1.3, .25, 20), rg.uniform(.22, .62, 20)))]; lamp_at(hc + Vector((0, -1.2, 0)), 900 * math.exp(-v * 3) + 200, FCOL['o'], .4); sparks(tuple(hc), v, 36, 4, 9., FM['o'], .55)
    cam(L3((3.6, -5.6, 1.2), (3.2, -5.2, 1.1), ease(u / d)), (.05, .45, 2.2), 54, shake(u, h, .28, 6.), key=.6, rim=.8); return dict(glow=1.3, flash=.7 * (1 - (u - h) / .12) if 0 <= u - h < .12 else 0, fcol='o', lines=.6 if u < h else 0)
@shot('s16', at('gulp') - .22, True)
def s16(T, u, d):                                   # gulp
    town(0.); g = at('gulp') - (T - u) + .02; q = clamp(u / g); v = u - g; hs = 1. + .10 * q + (.30 * math.exp(-v * 5) * math.cos(v * 24) if v > 0 else 0.); W.pose(dict(W0, y=1.7, x=.28, ln=.30, hp=.10 + .16 * pulse(u, g, .3), fire=1.4 + 1.4 * clamp(v / .2), mo=1.2 * (1 - clamp(v / .06)), hs=max(.8, hs), hy=-.08))
    R.pose(dict(STAND) | dict(x=-1.15, y=-.6, yaw=PI - .5, tr=.9, td=(.35, .35, 1.), ra=(.95, -.1, .7, 0), face='wide', hp=.25)); p = R.ttip('r')
    if v < 0: flame(p, .5 * (1 - q), T, 'o', 1.); stream(p, whead((0, -.42, .42)), .4 + q, T * 1.3, 'o', .42, 13, .5)
    else: smoke(p, v, 6, .10); smoke(whead((0, 0, 1.45)), v - .1, 5, .12, seed=3)
    cam((.75, -4.0, 1.9), (.02, .8, 2.85), 50, shake(u, g, .10), key=.45, rim=.8); return dict(glow=1.2)
@shot('s17', at('now', 0) - .12)
def s17(T, u, d):                                   # bigger
    town(0.); b = at('bigger', 1) - (T - u); st = [b - .42, b - .20, b + .04]; sz = 1.; 
    for i, s in enumerate(st): sz += .20 * (EZ['back'](clamp((u - s) / .16)) if u > s else 0)
    W.pose(keys(u, [(0, dict(W0, y=2.2, x=.25, fire=1.8, nopole=1, ra=(.6, .3, 1.2), la=(.6, .3, 1.2), ln=.25)), (b, dict(ra=(.5, .7, 1.2), la=(.5, .7, 1.2), ln=-.04, hp=-.05)), (b + .25, dict(ra=(.30, 1.0, 1.3), la=(.30, 1.0, 1.3), ln=-.06, hp=-.05, mo=1.2, fire=2.4, ey=.2), 'back'), (d, dict(hp=-.10))]) | dict(size=sz)); [cracks((.0, 2.1), clamp((u - s) / .06) * (.7 + .3 * i), i + 3, 1. + .5 * i) for i, s in enumerate(st)]; debris((0, 1.8, .1), u - st[2], 20, 9, 5.5); puffs((0, 2., 0), u - st[2], 14, 5, 2.8, .9, 1.1)
    R.pose(keys(u, [(0, dict(STAND, x=-1.05, y=-.9, yaw=PI - .25, tr=.9, ra=(.3, .2, .3, 0), ln=-.05)), (b, dict(ln=-.2, hp=.35, cr=.1, y=-1.1))]))
    k = clamp(u / d); cam(L3((.5, -4.4, .8), (.6, -5.3, .45), k), L3((.1, 1., 2.3), (.1, 1.2, 3.0), k), 58, add3(*[shake(u, s, .10 + .04 * i) for i, s in enumerate(st)]), key=.4, rim=.8); return dict(glow=1.3)
@shot('s18', at('everybody', 1) - .12)
def s18(T, u, d):                                   # everybody runs at the camera
    town(0.); W.pose(dict(W0, y=7.2 - 1.8 * u, size=1.55, fire=1.8, ln=.3, hp=.1, mo=1., ey=.1) | wwalk(u * 8, .5))
    for i, (c, x, y0, f, sp) in enumerate(((R, -.80, 2.0, 'scream', 2.3), (C1, .85, 1.2, 'scream', 2.4), (GR, .05, 3.4, 'scream', 3.3), (C2, 1.5, 3.4, 'scream', 2.7), (C3, -1.75, 4.0, 'wide', 2.8))):
        w = u * 17 + i; c.pose(dict(STAND) | walk(w, .95, False) | dict(x=x + .05 * math.sin(w), y=y0 - sp * u, yaw=.05 * math.sin(w), ln=.22, face=f, ra=(2.8 + .3 * math.sin(w), .15, .3, 0), la=(2.8 - .3 * math.sin(w), .15, .3, 0)))
    lamp_at((0, -2., 2.6), 90, '#FF9A4A', .5); cam((.10, -5.2, .95), (0, 2., 2.2), 56, tuple(.02 * math.sin(u * w) for w in (41, 53, 47)), key=.8, rim=1.); return dict(glow=1., lines=.35)
@shot('s19', at('emma') - .10)
def s19(T, u, d):                                   # Emma trips, her torch rolls away and dies
    town(0.); h = at('tripped') - (T - u) + .02; EM.pose(keys(u, [(0, dict(STAND, x=.55, y=.35, yaw=.25, face='scream', ln=.35, ra=(1.6, .3, .4, 0), la=(1.2, .4, .5, 0), rl=(.8, .05, .9), ll=(-.7, .05, 1.2))), (h, dict(x=.10, y=-.35, z=-.55, flip=1.05, ln=.3, ra=(2.6, .3, .2, .6), la=(2.6, .3, .2, .6), rl=(-.1, .1, .3), ll=(-.2, .1, .6), hp=.35), 'inn'), (h + .12, dict(z=-.46), 'out'), (h + .22, dict(z=-.56), 'inn'), (d, dict(hp=1.0, face='scream'))])); v = max(0, u - h + .1); k = 1 - math.exp(-v * 3); prop(LOST, LOSTP, TR(-.55 - .75 * k, -1.35 - .5 * k, .10 + .4 * pulse(u, h - .1, .25)) @ RZ(-.9 + 2.2 * k) @ RY(v * 6)); bpy.context.view_layer.update(); p = LOST.matrix_world @ Vector((0, -.6, 0)); fd = 1 - clamp((u - h - .30) / .2); flame(p, .16 * fd, T, 'o', 2., (-.5, 0)); smoke(p, u - h - .45, 4, .07)
    W.pose(dict(W0, y=4.4 - 1.5 * u, x=.3, size=1.55, fire=1.7, ln=.42, hp=-.05, mo=.6) | wwalk(u * 7 + 1, .45)); puffs((.2, -.8, 0), u - h, 9, 3, 1.2, .6); lamp_at((.6, -1.8, 1.6), 40, '#FFA25A', .4)
    cam(L3((-.35, -5.0, .7), (-.25, -4.6, .62), ease(u / d)), (.08, .3, 1.75), 56, shake(u, h, .10), key=.7, rim=1.); return dict(glow=1.1)
@shot('s20', at('so i') - .12)
def s20(T, u, d):                                   # I stood in front of her (from the side: tiny against huge)
    town(0.); h = at('stood') - (T - u) + .12
    for o in SIDE[1]: o.hide_render = True
    EM.pose(dict(STAND) | dict(x=0., y=-2.85, z=-.42, yaw=PI, cr=.0, hl=-.2, rl=(1.35, .15, .4), ll=(1.2, .15, .9), ra=(-.9, .35, .2, 0), la=(-.9, .35, .2, 0), ln=-.25, face='wide', hp=.2)); jk(u, [(0, dict(x=0., y=-4.4, yaw=PI, face='angry', ln=.35, rl=(.9, .05, .6), ll=(-.8, .05, .9), ra=(.6, .1, 1., 0), la=(-.6, .1, .8, 0))), (h, dict(y=-1.75, ln=-.10, rl=(.55, .15, .3), ll=(-.55, .15, .35), cr=.14, ra=(1.45, -.05, .25, -.1), la=(-.4, .5, .3, 0)), 'out'), (h + .25, dict(ln=.05, cr=.08, ra=(1.50, -.05, .20, -.1))), (d, dict())]); flame(J.ttip(), SPARK * 1.05, T, 'b', 1., (0, -.4), e=30)
    W.pose(dict(W0, y=1.95, size=1.5, fire=1.6, ln=.34, hp=-.05 + .05 * math.sin(u * 3), ra=(.75, -.30, 1.0), la=(.75, -.30, 1.0), pd=1.62 + .05 * math.sin(u * 4), cr=.12)); puffs((0, -1.0, 0), u - h + .06, 8, 2, 1., .5)
    cam(L3((11.0, -1.2, 1.4), (10.2, -1.1, 1.35), ease(u / d)), (0, -.80, 2.3), 51, shake(u, h, .05), key=1.1, rim=.6); return dict(glow=1.1)
@shot('s21', at('with one') - .10, True)
def s21(T, u, d):                                   # one. tiny. spark.
    town(0.); n = sum(T >= at(w, 1) - .04 for w in ('tiny', 'spark')) + 1; tr = .012 * math.sin(T * 55); jk(u, [(0, dict(x=0., y=-.6, yaw=0., ra=(1.12, -.48, .72, 0), la=(1.12, -.48, .72, 0), td=(.03, -.1, 1.), face='angry', ln=.08, cr=.06, hp=.04))]); J.tex.image = J.img['wide' if n == 1 else 'grit' if n == 2 else 'angry']; p = J.ttip(); flame(p + Vector((tr, 0, 0)), SPARK, T, 'b', 1., (.2, .2), e=30, embers=False); EM.pose(dict(STAND) | dict(x=.75, y=.9, z=-.35, yaw=.2, rl=(1.35, .15, .4), ll=(1.2, .15, .9), hl=-.2, ra=(-.9, .35, .2, 0), la=(-.9, .35, .2, 0), face='wide'))
    c = [(3.1, 44), (2.6, 40), (2.1, 37)][n - 1]; cam((p.x * .6, p.y - c[0], p.z + .15), L3((0, -.6, 1.75), (p.x + .10, p.y, p.z + .12), (n - 1) / 3), c[1], key=.45, rim=.9); lamp_at((0, -2.8, 3.2), 60, '#FF9440', .5); return dict(glow=1.)
@shot('s22', at('it laughed') - .16, True)
def s22(T, u, d):                                   # it laughs
    town(0.); b = at('laughed') - (T - u); l = abs(math.sin((u - b) * 15)) if u > b else 0.; W.pose(dict(W0, y=1.4, size=1.55, fire=1.5 + .5 * l, ln=.05 - .16 * l * .7, hp=.12 + .10 * l, mo=.35 + .85 * l, hr=.08 * math.sin(u * 7), la=(.35, .55, 1.25), ra=(.35, .55, 1.25), z=.05 * l)); cam((.4, -3.9, 2.4), (.05, 1., 4.35), 44, (0, 0, .03 * l), key=.4, rim=.7); return dict(glow=1.25)
@shot('s23', at('then it') - .14)
def s23(T, u, d):                                   # and takes a big bite
    town(0.); b = at('bite') - (T - u); c = b + .30; W.pose(keys(u, [(0, dict(W0, y=1.7, size=1.55, fire=1.6, ln=.30, hp=-.05, mo=.3)), (b - .1, dict(ln=.80, hp=.42, cr=.35, mo=1.35, y=1.35)), (c - .05, dict(ln=.84, hp=.45, mo=1.35)), (c + .03, dict(mo=.0, ln=.78, fire=1.2), 'out'), (d, dict(ln=.74, fire=.55))])); eaten = u >= c
    jk(u, [(0, dict(x=-.70, y=-2.05, yaw=PI - .12, ra=(1.25, .12, .55, 0), la=(.2, .2, .4, 0), face='angry', cr=.05)), (c, dict(ln=.02)), (c + .08, dict(ln=-.12, ra=(1.05, .1, .7, 0)), 'out')]); p = J.ttip(); mth = whead((0, -.40, .40))
    if u < b: flame(p, SPARK * 1.1, T, 'b', 1., (.3, .9), e=30, embers=False)
    elif not eaten: q = EZ['inq'](clamp((u - b) / .28)); flame(p + (mth - p) * q, SPARK * 1.4, T, 'b', 1., (0, -1.), e=60)
    else: smoke(p, u - c, 4, .06)
    k = ease(u / d); cam(L3((-1.7, -5.0, 1.75), (-1.35, -4.6, 1.8), k), (.0, -.4, 2.62), 52, shake(u, c, .07), key=.45, rim=.7); return dict(glow=1.1)
@shot('s24', at('and screamed') - .52)
def s24(T, u, d):                                   # ... and screams: it burns blue from the inside
    town(0.); b = at('screamed') - (T - u) - .02; q = clamp((u - .12) / max(.1, b - .12)); v = u - b; sz = 1.55 - .55 * ease(clamp((v - .15) / 1.0)); sh_ = .10 * math.sin(u * 60) * (q if v < 0 else 1.)
    W.pose(keys(u, [(0, dict(W0, nopole=0, y=1.6, fire=.4, ln=.35, hp=.1, blue=0.)), (b - .05, dict(fire=.9, blue=1., ln=.45, ey=.4, hp=-.1)), (b + .10, dict(nopole=1, fire=2.6, blue=1., ln=-.30, hp=.30, mo=1.05, ey=.7, ra=(2.1, .75, 1.35), la=(2.1, .75, 1.35)), 'back'), (b + .75, dict(ln=-.18, tw=.25)), (d, dict(ln=.15, tw=-.1, fire=1.5, hp=.0))]) | dict(size=sz, hr=sh_, x=.04 * math.sin(u * 47)))
    if v > 0:
        hc = whead((0, 0, .7)); g_ = clamp(v / .12) * (1 - .55 * clamp((v - .8) / .7)); flame(whead((0, .1, 1.0)), .80 * sz * g_, T, 'b', 1., (.25 * math.sin(T * 9), 0), e=0); [flame(whead((x_, .25, z_)), s_ * sz * g_, T + i, 'b', i * 2., (.5 * x_, 0), e=0) for i, (x_, z_, s_) in enumerate(((-.5, .55, .42), (.5, .55, .42), (-.85, -.1, .30), (.85, -.1, .30)))]; lamp_at(hc + Vector((0, -1.4, 0)), 700 * math.exp(-v * 1.2) + 150, FCOL['b'], .4); sparks(tuple(hc), v, 40, 8, 10., FM['b'], .7); [smoke(hc + Vector((.5 * (-1) ** i, 0, .3)), v - .15 * i, 5, .22, 1.2, i, '#B8C4DE') for i in range(4)]
        [drop(hc + Vector((math.cos(a) * 5.5 * w, -.4, .8 + math.sin(a) * 2.6 * w + 2.2 * w - 3. * w * w)), .30 * (1 - w), T, FM['o'], i, up=(math.cos(a), 0, .6)) for i, a in enumerate(np.linspace(.2, 6., 9)) for w in [clamp(v / .75)] if w < 1]
    cam(L3((.5, -4.9, 1.2), (.35, -5.5, 1.0), clamp(u / d)), L3((0, 1., 3.3), (0, 1., 2.8), clamp(v / 1.1)), 56, add3(shake(u, b, .22, 3.)), key=.4, rim=.7); return dict(glow=1.4, flash=.8 * (1 - v / .14) if 0 <= v < .14 else 0, fcol='b', lines=.4 if 0 < v < .6 else 0)
@shot('s25', at('because') - .14, True)
def s25(T, u, d):                                   # the match is not out
    town(0.); r = at('told') - (T - u); g = ease(clamp((u - r) / .35)); jk(u, [(0, dict(x=0., y=-.6, yaw=.12, ra=(1.0, -.55, .95, 0), td=(-.05, -.05, 1.), face='down', hp=-.12)), (r + .1, dict(face='down')), (r + .32, dict(face='smirk', hp=.02))]); p = J.ttip(); smoke(p, u, 3, .04, .7); flame(p, SPARK * (.12 + 1.0 * g), T, 'b', 1., e=8 + 45 * g, embers=False)
    cam(L3((.0, -3.5, 1.75), (-.04, -3.2, 1.72), ease(u / d)), (-.08, -.6, 1.76), 40, key=.35, rim=1.1); return dict(glow=1.)
@shot('s26', at('blue fire') - .12)
def s26(T, u, d):                                   # blue fire burns the hottest
    b = at('blue', 1) - (T - u); h = at('hottest') - (T - u); town(0.); s = SPARK + .22 * EZ['back'](clamp((u - b) / .2)) + .30 * ease(clamp((u - b - .3) / .5)) if u > b else SPARK; bl = EZ['out'](clamp((u - h) / .22)); jk(u, [(0, dict(x=0., y=-.4, yaw=.1, ra=(1.0, -.1, .9, -.1), face='smirk')), (b + .2, dict(ra=(1.9, .02, .30, 0), face='angry')), (h - .1, dict(ra=(2.6, .15, .15, 0), rl=(-.15, .18, .1), ll=(.15, .18, .1))), (h + .1, dict(ra=(2.85, .12, .1, -1.25), face='shout', la=(-.2, .5, .5, 0)), 'back'), (d, dict(face='angry'))]); p = J.ttip() if bl < .02 else None
    if bl > .02:
        q = dict(J_last) if False else None; jk(u, [(0, dict(x=0., y=-.4, yaw=.1, ra=(2.85, .12, .1, -1.25), la=(-.2, .5, .5, 0), rl=(-.15, .18, .1), ll=(.15, .18, .1), face='shout' if u < h + .5 else 'angry', tr=0., blade=bl, glow=1.6))]); a_, b_ = J.tip(.3, 1.6)
        for i in range(8): e = clamp((u - h) / .5); drop(a_ + (b_ - a_) * (i / 7), .26 * (1 - .6 * e), T + i, FM['b'], i, up=(.5 * math.sin(i * 2.4), -.2, 1.), tall=1.3)
        lamp_at(b_, 420, FCOL['b'], .3); sparks(tuple(b_), u - h, 34, 5, 7., FM['b'], .6)
    else: flame(p, s, T, 'b', 1., e=40 + 500 * s)
    a = -.55 + 1.0 * ease(u / d); r = 4.6 + .5 * clamp((u - h) / .3); cam((r * math.sin(a), -.4 - r * math.cos(a), 1.0), (0, -.4, 1.85 + .30 * ease(clamp((u - h + .3) / .4))), 50, shake(u, h, .12), key=.6, rim=1.); puffs((0, -.4, 0), u - h, 12, 4, 2.4, .7); return dict(glow=1.4, flash=.75 * (1 - (u - h) / .14) if 0 <= u - h < .14 else 0, fcol='b', lines=.3 if u > h else 0)
@shot('s27', ate('hottest') + .30)
def s27(T, u, d):                                   # my turn
    town(0.); m = at('my turn') - (T - u); J.pose(keys(u, [(0, dict(STAND, x=-1., y=-2.3, yaw=PI, face='calm', glow=1.2, blade=1., ra=(.5, -.1, .7, .4), hp=-.12, ln=.10)), (.22, dict(ra=(.98, -.52, .62, .14), hp=.0, face='angry'), 'back'), (m + .3, dict(ra=(1.0, -.52, .62, .12), hp=-.05)), (m + .45, dict(face='smirk'))]))
    k = ease(u / d); cam(L3((-.58, .35, 1.62), (-.70, .05, 1.62), k), (-1.02, -2.3, 1.63), 34, key=.7, rim=1.3, keyside=-1.4); return dict(glow=1.2)
FT = ate('my turn') + .20                           # the fight: slam, run up the pole, moon, slash, burst
@shot('fC', FT)
def fC(T, u, d):
    town(.0, win=.35)
    for o in SIDE[1]: o.hide_render = True
    w = keys(u, [(0, dict(W0, y=WY, ra=(1.0, -.32, .7), la=(1.0, -.32, .7), pd=.9, ey=.1)), (.62, dict(ra=(2.75, -.30, .75), la=(2.75, -.30, .75), pd=2.75, ln=-.30, cr=.0, hp=.1, rl=(-.35, .1, .25), ll=(.5, .1, .4)), 'io'), (.88, dict(pd=2.95, ln=-.38, fire=1.35)), (1.05, dict(ra=(.95, -.36, .15), la=(.95, -.36, .15), pd=-.36, ln=.52, cr=.22, hp=-.1, rl=(-.55, .1, .5), ll=(.7, .1, .9), fire=1.6), 'inn'), (1.16, dict(ln=.58, cr=.26)), (2., dict(ln=.52, cr=.22, fire=1.1))]); W.pose(w)
    J.pose(keys(u, [(0, dict(STAND, **GUARD) | dict(x=0., y=-1.35, z=0., yaw=PI, face='angry', glow=1., blade=1.)), (.78, dict(cr=.16)), (.92, dict(cr=.34, ln=.45, rl=(-.2, .2, 1.1), ll=(.9, .2, 1.3), la=(-.7, .5, .3, 0)), 'io'), (1.02, dict(z=1.0, y=-1.25, cr=.0, ln=.0, rl=(-.2, .1, .3), ll=(.1, .1, .2), la=(1.6, .7, .4, 0), ra=(.4, .9, .5, .5)), 'out'), (1.34, dict(z=2.55, y=-.95, rl=(1.6, .2, 1.7), ll=(1.2, .2, 1.9), ln=.35, flip=0.), 'out'), (1.72, dict(z=.62, y=-.42, rl=(.9, .2, 1.2), ll=(-.1, .2, 1.1), cr=.28, ln=.45, la=(-.9, .6, .3, 0), face='grit'), 'inq'), (1.84, dict(z=.60, cr=.38)), (2., dict(z=.64, cr=.24, y=-.35))]))
    c = (0., -1.75, .15); puffs(c, u - 1.05, 16, 5, 2.4, .9, 1.35); debris(c, u - 1.05, 30, 6, 7.2, s=1.15); cracks((c[0], c[1]), clamp((u - 1.05) / .06), 7, 2.0); sparks(c, u - 1.05, 20, 8, 9., mat('emb', '#FFB347', emis=7., ecol='#FF8A24')); cam(L3((10.8, -1.7, 1.35), (10.2, -1.5, 1.25), ease(u / 2.)), (0, .92, 2.3), 53, shake(u, 1.05, .42, 5.)); return dict(glow=.9)
@shot('fD', FT + 2.)
def fD(T, u, d):
    town(.0, win=.35); w = dict(W0, y=WY, ra=(.95, -.36, .15), la=(.95, -.36, .15), pd=-.36, ln=.50, cr=.22, rl=(-.55, .1, .5), ll=(.7, .1, .9)); w = keys(u, [(0, dict(w, hp=-.1, fire=1.)), (.35, dict(hp=.18, fire=1.5, ey=.4)), (.75, dict(hp=.42, ln=.42, ey=.9, mo=.7)), (1.12, dict(hp=.62, ln=.30))]); W.pose(w); mid, dd = W.pd
    r = clamp(u / .62); run = 11.5 * u; sw = math.sin(run * 1.55); P = mid + dd * (2.35 - 2.35 * r); up = clamp((u - .62) / .5)
    base = dict(STAND) | dict(x=P.x, y=P.y, z=P.z + .10, yaw=PI, face='shout', blade=1., glow=1., ln=.55, cr=.06, ra=(-.9, .55, .3, .2), la=(1.0 * sw, .2, 1.1, 0), rl=(1.1 * sw + .25, .05, .9 - .7 * sw), ll=(-1.1 * sw + .25, .05, .9 + .7 * sw), tw=.2 * sw)
    if u > .62: q = EZ['out'](up); base = dict(base, y=P.y - .55 * q, z=P.z + .1 + 3.4 * q, ln=.55 - .75 * ease(up * 1.6), rl=mix((1.3, .1, 1.9), (-.35, .1, .5), ease(up * 1.4)), ll=mix((-.8, .1, .2), (.3, .1, .8), ease(up * 1.4)), ra=mix((-.9, .55, .3, .2), (2.7, .2, .5, .2), ease(up * 1.5)), la=mix((.6, .2, 1., 0), (2.6, .2, .5, 0), ease(up * 1.5)), tw=0.)
    J.pose(base); hz = base['z']; eye = L3((2.75, -4.1, 1.0), (2.35, -3.6, .75), ease(u / 1.1)); cam(eye, (.0, .1 + .5 * r, max(1.55, hz * .62 + .75)), 54, shake(u, .62, .08), keyside=.6); [puffs(tuple(mid + dd * (2.35 - 2.35 * clamp(s_ / .62)) + Vector((0, 0, .1))), u - s_, 5, int(s_ * 90), .5, .3, .4) for s_ in (.02, .22, .42, .62)]; cracks((0, -1.75), 1., 7, 2.0); return dict(glow=1., lines=.8 if u < .62 else .4)
@shot('fE', FT + 3.12)
def fE(T, u, d):
    town(.0, win=.35); MOON.scale = (1.75,) * 3; k = u / 1.13; z = 5.35 + .55 * math.sin(k * PI * .72); p = keys(u, [(0, dict(STAND, x=0., y=.6, yaw=-.55, face='angry', glow=.8, blade=1., ra=(2.3, .5, .25, -.85), la=(1.0, .7, .6, 0), rl=(1.25, .12, 1.7), ll=(.25, .1, 1.2), ln=-.12, roll=.10)), (.62, dict(yaw=-.18, glow=1., rl=(1.45, .15, 1.95), ll=(.35, .1, 1.5), ln=-.32, ra=(2.75, .42, .2, -1.3), la=(1.25, .55, .8, 0), roll=-.04), 'out'), (.9, dict(yaw=-.10, glow=2.2, face='shout', ln=-.40), 'inq'), (1.13, dict(ln=-.2, glow=2.0, ra=(2.9, .25, .3, -1.5)))]); J.pose(dict(p, z=z))
    d_ = Vector((18, 94.4, 56.6)).normalized(); q = Vector((0, .6, z + .95)) - d_ * (5.7 - .6 * ease(k)); cam(tuple(q), (-.16, .6, z + 1.25), 46, key=1.1, rim=1.4); return dict(glow=1.2)
@shot('fF', FT + 4.25)
def fF(T, u, d):
    town(.0, win=.35); [setattr(o, 'hide_render', True) for o in POSTS[0]]; T0 = .125; HO = 4 / 24; v = u if u < T0 else T0 + max(0, u - T0 - HO); hit = T0 <= u < T0 + HO + 1e-6
    fj = lambda s_: keys(s_, [(0, dict(STAND, x=.1, y=.45, z=3.6, yaw=PI, face='shout', glow=1.6, blade=1., ra=(3.0, -.28, .3, .1), la=(2.9, -.36, .3, 0), rl=(.9, .15, 1.5), ll=(.2, .1, 1.2), ln=-.25)), (T0, dict(z=2.05, ln=.35, ra=(1.7, -.30, .12, -.12), la=(1.7, -.36, .2, 0)), 'lin'), (T0 + .13, dict(z=.0, y=.15, ln=.95, cr=.26, ra=(.35, -.2, .1, -.25), la=(.35, -.3, .2, 0), rl=(1.0, .25, 1.5), ll=(-.3, .25, 1.0), glow=1.2), 'lin'), (.5, dict(cr=.30, ln=.98))])
    W.pose(keys(v, [(0, dict(W0, y=WY - .3, ra=(1.2, .5, .6), la=(1.3, .5, .5), pd=.15, ln=.0, hp=.5, fire=1.5, ey=1., mo=1.)), (T0, dict(hp=.2, ln=-.02)), (T0 + .1, dict(ln=-.28, hp=.45, fire=2.4, cr=.1), 'out'), (.5, dict(ln=-.2, fire=.8))])); trail(fj, v, 11, .012); J.pose(fj(v)); c = (.1, WY - 1.05, 2.4)
    if u >= T0: sparks(c, v - T0 + .02, 44, 12, 11., life=.55)
    puffs((.1, .1, 0), v - T0 - .13, 13, 9, 1.8, .7); cam((-3.9, -4.6, 1.25), (-.05, 1.35, 2.4), 54, shake(v, T0, .34, 6.) if not hit else (0, 0, 0), keyside=.5); return dict(glow=1.3, impact=int(round((u - T0) * 24)) if hit else -1)
@shot('fG', FT + 5.)
def fG(T, u, d):
    town(.0, win=.35); TB = ate('lights out') + .10 - (T - u); jy = -1.5 - 1.25 * EZ['out'](u / .55); tb = TB
    J.pose(keys(u, [(0, dict(STAND, x=.12, y=0., yaw=.22, face='calm', glow=1.1, blade=1., cr=.29, ln=.62, ra=(-.5, 1.15, .15, .2), la=(.9, .25, .5, 0), rl=(1.35, .28, 1.75), ll=(-.35, .3, 1.15), hp=-.35)), (.55, dict(cr=.31, ln=.66)), (tb, dict(cr=.29, glow=1.)), (tb + .10, dict(ln=.60, face='calm')), (tb + .7, dict(cr=.02, ln=.03, ra=(.25, .42, .3, .1), la=(.05, .14, .2, 0), rl=(-.12, .1, .1), ll=(.16, .1, .12), hp=.0, yaw=.16)), (tb + .88, dict(face='smirk', hr=.08)), (tb + 1.6, dict(hp=.03))]) | dict(y=jy))
    W.pose(dict(W0, y=WY - .2, ra=(.5, .45, .4), la=(.6, .45, .3), pd=-.1, ln=-.10, hp=.18, fire=.8 + .5 * (math.sin(u * 67) > .2), ey=1., mo=.6)); c = (0, WY - .2, 1.9)
    if u < TB: k = ease(u / .5); [fx(box('slit', (.05 + .03 * math.sin(u * 40), .05, h * k), CYW, None, (-.02, y, z), 0)) for h, y, z in ((1.25, WY - .72, 2.15), (.8, WY - .68, 3.2), (.8, WY - .62, 1.05))]
    else:
        v = u - TB; bpy.context.view_layer.update(); rg = np.random.default_rng(21); MW = [(o, o.matrix_world.copy()) for o in W.parts]; HC = W.head.matrix_world.copy()
        for o, M in MW:
            p = M.translation; hd = o.parent is W.head; r1, r2, r3 = rg.uniform(-1, 1, 3); sx = 1 if p.x > 0 else -1
            if hd: continue
            q = p + Vector((sx * (1.2 + abs(r1)) * 1.5 * v, (1.0 + r2) * .9 * v, (2.6 + 1.5 * r3) * v - 6.8 * v * v)); q.z = max(q.z, .18); o.matrix_world = TR(q) @ Matrix.Rotation(min(v, .8) * (2.5 + 2 * r1), 4, Vector((r2 + .01, r3, .4)).normalized()) @ M.to_3x3().to_4x4()
        h0 = HC.translation; T1 = .62; y0, z0 = h0.y, h0.z
        if v < T1: hp_ = Vector((.55 * v / T1, y0 - 1.9 * v / T1, z0 + 1.6 * v - (z0 + 1.6 * T1 - .45) * (v / T1) ** 2)); a = v * 5
        else: s_ = v - T1; q = 1 - math.exp(-s_ * 2.6); hp_ = Vector((.55 + .85 * q, y0 - 1.9 - 1.55 * q, .45 + max(0, .55 * math.sin(clamp(s_ / .34) * PI)))); a = T1 * 5 + 3.4 * q
        Q = TR(hp_) @ RX(a) @ RZ(.4 * min(v, 1.2)) @ TR(0, 0, -.6); I = HC.inverted()
        for o, M in MW:
            if o.parent is W.head: o.matrix_world = Q @ (I @ M)
        f_ = clamp(1.15 - v * .9) * (.55 + .45 * (math.sin(v * 61) > -.1)) if v < 1.15 else 0.; setem(MATS['fire'], 6.5 * f_ + .02); W.li.matrix_world = TR(hp_ + Vector((0, -.7, .3))); W.li.data.energy = 240 * f_; sparks(c, v, 60, 31, 10., life=.7); puffs((0, WY - .2, 0), v - .45, 15, 12, 2.6, .9, 1.4); debris(c, v, 20, 33, 6.5, m=MATS['arm2'], s=.8)
        [drop(Vector(c) + Vector((math.cos(a) * 7 * w, -.6 - 2. * w, 2.2 * math.sin(a) * w + 1.5 * w)), .5 * (1 - w), T, FM['b' if i % 3 else 'o'], i, up=(math.cos(a), -.2, .8)) for i, a in enumerate(np.linspace(0, 5.9, 12)) for w in [clamp(v / .8)] if w < 1]
    cracks((0, 1.45), 1., 7, 1.6); puffs((.12, -2.2, 0), u - .02, 10, 4, 1.3, .55, .8); kk = ease((u - TB) / 1.5)
    cam(L3((.75, -7.4, .85), (.45, -7.0, 1.2), kk), L3((.10, -.6, 1.85), (.22, -1.4, 1.62), kk), 50, add3(shake(u, 0., .10), shake(u, TB, .26, 5.)), key=1.0); return dict(glow=1.1, flash=(1 - (u - TB) / .16) if 0 <= u - TB < .16 else 0)
@shot('s33', at('now the whole') - .14)
def s33(T, u, d):                                   # the whole town burns blue
    b = at('town', 1) - (T - u); ks = [clamp((u - .10 - .16 * i) / .08) for i in range(4)]; town(ks, True, win=clamp((u - .2) / .5)); hop = lambda i: .16 * abs(math.sin(u * 8 + i * 1.3))
    for i, (c, x, y) in enumerate(((C1, -1.35, .4), (EM, -.62, 1.35), (C3, 1.42, .55), (GR, .72, 1.45), (C2, 0.05, 2.3))): c.pose(dict(STAND) | dict(x=x, y=y, z=hop(i), yaw=-x * .08, tr=.95, ra=(2.75, .1, .2, -1.2), la=(2.7, .3, .3, 0), face=('grin', 'smile', 'grin', 'proud', 'grin')[i])); flame(c.ttip(), .24 * clamp((u - .1 * i) / .15), T, 'b', i)
    jk(u, [(0, dict(x=.02, y=-.75, yaw=.06, ra=(.6, .0, 1.1, 0), la=(.1, .15, .3, 0), face='smirk')), (.5, dict()), (.75, dict(ra=(2.7, .10, .2, -1.15), face='grin', z=.08), 'back'), (d, dict(z=0.))]); flame(J.ttip(), SPARK * 1.5, T, 'b', 1., e=40)
    k = ease(u / d); cam(L3((.0, -4.9, 1.2), (.0, -6.1, 1.8), k), (0, 1., 1.95), 54, key=.7); return dict(glow=1.1)
@shot('s34', at('and rico') - .10, True)
def s34(T, u, d):                                   # Rico, very small voice, very big stick
    town(1., True); a = at('he asked') - (T - u); L = at('light', 1) - (T - u); J.pose(keys(u, [(0, dict(STAND, tl=.62, tth=.42, cup=0., tdl=(.05, -.1, 1.), x=-.80, y=-.25, yaw=.22, la=(.75, -.15, 1.15, 0), ra=(.1, .1, .3, 0), face='side')), (a, dict(yaw=.42, hp=.10)), (L - .10, dict(la=(1.45, .10, .55, 0), tdl=(.30, -.1, 1.), face='side')), (L + .04, dict(la=(1.50, .02, .55, 0), tdl=(.25, -.1, 1.), face='smile')), (d, dict())]))
    R.pose(keys(u, [(0, dict(STAND, x=.98, y=.10, yaw=-.40, tr=.62, td=(-.10, -.15, 1.), ra=(.75, .0, 1.05, 0), la=(2.5, .1, 2.0, 0), face='sad', cr=.05, ln=.10, hp=-.1)), (a, dict(face='down')), (L - .1, dict(face='wide', la=(.3, .1, .5, 0), ra=(.95, .05, .85, 0))), (L + .14, dict(face='grin', hp=.05)), (d, dict())])); flame(J.ttip('l'), SPARK * 1.1, T, 'b', 1., e=22, embers=False); q = EZ['back'](clamp((u - L - .02) / .2)) if u > L + .02 else 0.; flame(R.ttip('r'), .13 * q, T, 'b', 3., e=30 * q, embers=False)
    cam(L3((.05, -5.2, 1.55), (.03, -4.7, 1.6), ease(u / d)), (.08, 0, 1.80), 48, key=.95); return dict(glow=.9)
@shot('s36', at('just remember') - .12)
def s36(T, u, d):                                   # back to the first picture: the wind, the dark, the lantern
    tq = T - TOTAL; w0 = at('remember') - (T - u) + .1; dk = [1 - clamp((u - w0 - .11 * (3 - i)) / .07) for i in range(4)]; town(dk, True, win=1 - clamp((u - w0) / .45)); g = d - u; li = clamp((.42 - g) / .10); fire = (2.2 - 1.2 * ease(clamp((.32 - g) / .3))) * li if g < .42 else 0.; k = ease(clamp((u - w0) / .3)); tableau(tq, fire, 1., tuple(mix(p, q, k) for p, q in zip((.05, 0.), (-.55 - .25 * math.sin(tq * 9), .1))), 'smile' if u < w0 + .05 else 'side' if g > .36 else 'up'); camt(0., (0, 0, 0)); return dict(glow=1., sub=1)
SH.sort(key=lambda s: s['t0'])
for i, s in enumerate(SH): s['t1'] = SH[i + 1]['t0'] if i + 1 < len(SH) else TOTAL
from bpy_extras.object_utils import world_to_camera_view as w2c
def scr(v): q = w2c(SC, CAM, Vector(v)); return [round(q.x, 4), round(1 - q.y, 4), round(q.z, 2)]
ALLP = CARTP + LOSTP
def state(T):
    s = [x for x in SH if x['t0'] <= T + 1e-6][-1]; u = T - s['t0']; clear_fx(); NL[0] = 0
    for l in POOL: l.hide_render = True; l.data.energy = 0
    for c in CAST: c.show(False)
    for o, M in REST: o.matrix_basis = M
    W.li.matrix_basis = LI0; W.show(False); wp = W.pose
    def pose(p): W.show(True); wp(p)
    W.pose = pose
    for o in ALLP: o.hide_render = True
    for q in SIDE.values():
        for o in q: o.hide_render = False
    MOON.scale = (1.,) * 3
    try: post = s['f'](T, u, s['t1'] - s['t0'])
    finally: del W.pose
    return s, dict(post, shot=s['name'], u=round(u, 4), T=round(T, 4))
def shoot(T, path):
    s, p = state(T); bpy.context.view_layer.update()
    if J.on and not J.blade.hide_render: M = J.sw.matrix_world; p['blade'] = [scr(M @ Vector((0, -.22, 0))), scr(M @ Vector((0, -1.66, 0))), round(J.li.data.energy / 260, 2)]; p['bw'] = round(abs(scr(M @ Vector((0, -.9, .095)))[0] - scr(M @ Vector((0, -.9, -.095)))[0]) + abs(scr(M @ Vector((0, -.9, .095)))[1] - scr(M @ Vector((0, -.9, -.095)))[1]) * 1.78, 4)
    p['trail'] = [scr(v.co) for o in FX if o.name.startswith('rb') for v in o.data.vertices]; SC.render.filepath = path; bpy.ops.render.render(write_still=True); return p
def frames():
    """[(frame, shot)] that are really drawn: quiet shots move on twos, like cartoons"""
    out = []
    for f in range(int(round(TOTAL * FPS))):
        s = [x for x in SH if x['t0'] <= f / FPS + 1e-6][-1]
        if s['two'] and (f - round(s['t0'] * FPS)) % 2: continue
        out.append((f, s['name']))
    return out
if __name__ == '__main__':
    A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    if A[0] == 'shots': [print(s['name'], round(s['t0'], 2), round(s['t1'] - s['t0'], 2)) for s in SH]; F_ = frames(); print('total', TOTAL, 'drawn', len(F_))
    if A[0] == 'still':
        w_, s_ = (int(A[2]), int(A[3])) if len(A) > 3 else (270, 6); setup(w_, w_ * 16 // 9, s_); os.makedirs(HERE + '/st', exist_ok=True)
        for q in A[1].split(','):
            if ':' in q: n, u = q.split(':'); s = [x for x in SH if x['name'] == n][0]; T = s['t0'] + (float(u) if float(u) >= 0 else s['t1'] - s['t0'] + float(u))
            else: T = float(q)
            t = time.time(); T = round(T * FPS) / FPS; p = shoot(T, f'{HERE}/st/{q.replace(":", "_")}.png'); json.dump(p, open(f'{HERE}/st/{q.replace(":", "_")}.json', 'w')); print(q, p['shot'], round(time.time() - t, 1), flush=True)
    if A[0] == 'auto':                              # on the PC: time real frames, take the best picture that is done inside the hours given
        hours = float(A[1]) if len(A) > 1 else 4.; F_ = frames(); left = sum(not os.path.exists(f'{HERE}/fr/{f:04d}.png') for f, _ in F_); log = []; pick = None
        if os.path.exists(HERE + '/pick.json'): pick = json.load(open(HERE + '/pick.json'))['pick']
        for w_, s_ in ((1080, 64), (1080, 32), (1080, 16), (864, 16), (720, 16), (540, 16), (540, 8)) if not pick else ():
            setup(w_, w_ * 16 // 9, s_); shoot(8.9, HERE + '/bench.png'); t = time.time(); [shoot(q, HERE + '/bench.png') for q in (8.95, 28.6, 38.6)]; q = (time.time() - t) / 3; log.append((w_, s_, round(q, 2), round(q * left / 3600, 2))); print('bench', log[-1], flush=True)
            if q * left / 3600 <= hours: pick = [w_, s_]; break
        pick = pick or [540, 8]; json.dump(dict(pick=pick, log=log, device=SC.cycles.device), open(HERE + '/pick.json', 'w')) if log else None; print('PICK', pick, flush=True); A = ['render', str(pick[0]), str(pick[1])]
    if A[0] == 'render':
        W_, spp = int(A[1]), int(A[2]); part, parts = (int(A[3]), int(A[4])) if len(A) > 4 else (0, 1); setup(W_, W_ * 16 // 9, spp); os.makedirs(HERE + '/fr', exist_ok=True); F_ = frames(); n = 0; t00 = time.time()
        for i, (f, nm) in enumerate(F_):
            fn = f'{HERE}/fr/{f:04d}.png'
            if (i // 8) % parts != part or os.path.exists(fn): continue
            t1 = time.time(); p = shoot(f / FPS, f'{HERE}/fr/_{part}.png'); json.dump(p, open(f'{HERE}/fr/{f:04d}.json', 'w')); os.replace(f'{HERE}/fr/_{part}.png', fn); n += 1; left = sum(1 for g, _ in F_ if not os.path.exists(f'{HERE}/fr/{g:04d}.png')); print(f'{f} {nm} {time.time() - t1:.1f}s  average {(time.time() - t00) / n:.1f}s  left {left}', flush=True)
