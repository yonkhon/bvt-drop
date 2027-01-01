"""things and helpers for the film: numbers over heads, phones, sofa, dog, plug, memories, sparks, camera paths, walking"""
from base import *
import mats as MT, cast as C, people as PP, moves as MV, cams as CM, bville as TW, light as LI
from people import ease, ramp, clamp, mix, EZ
USED = set(); ALL = {}
def put(o, M, on=True):
    """show a thing for this frame"""
    for q in (o if isinstance(o, (list, tuple)) else (o,)): q.matrix_world = Matrix(np.asarray(M).tolist()); q.hide_render and setattr(q, 'hide_render', False); USED.add(q.name); ALL[q.name] = q
def begin(): USED.clear()
def end(cast):
    for n, q in ALL.items():
        if n not in USED and not q.hide_render: q.hide_render = True
    for a in cast: a.vis and a.who not in USED and a.show(False)
def new(name, me, m=None): o = obj(name, me, m, 'props'); o.hide_render = True; ALL[name] = o; return o
def P(*p): return np.array(p, float)
# ---- numbers
TIER = {'zero': '#8B9099', 'white': '#FFFFFF', 'blue': '#4FC3F7', 'violet': '#B388FF', 'gold': '#FFC93C', 'red': '#FF5A4E'}
def tier(n): return 'zero' if n < 1 else 'white' if n < 1000 else 'blue' if n < 40000 else 'violet' if n < 900000 else 'gold'
class Sign:
    N = 0
    def __init__(s):
        Sign.N += 1; f = bpy.data.fonts.load(HERE + '/InterDisplay-Black.otf', check_existing=True); s.c = []; s.o = []; s.txt = None
        for k in range(2): cu = bpy.data.curves.new(f'sg{Sign.N}_{k}', 'FONT'); cu.font = f; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.resolution_u = 7; cu.extrude = .05 if k == 0 else .035; cu.bevel_depth = .014 if k == 0 else .0; cu.bevel_resolution = 1; cu.offset = 0. if k == 0 else .055; cu.materials.append(None); o = new(cu.name, cu); s.c.append(cu); s.o.append(o)
        s.c[1].materials[0] = MT.plain('#12141C', .35)
    def draw(s, txt, p, cam, h=.42, t='white', pop=0.):
        if txt != s.txt: s.txt = txt; [setattr(c, 'body', txt) for c in s.c]
        m = MT.plain(TIER[t], .18, 0., .75 if t != 'zero' else .15, .0); s.c[0].materials[0] != m and s.c[0].materials.__setitem__(0, m); e = cam - p; y = math.atan2(e[0], -e[1]); M = T(*p) @ RZ(y) @ RX(PI / 2 - .12 * 0) @ S(h * (1 + .35 * pop)); put(s.o[0], M); put(s.o[1], M @ T(0, 0, -.04))
def fmt(n): return f'{int(n):,}'
# ---- walking along a line
def along(T_, t0, pts, v, ease_out=0.):
    """(x, y, yaw, steps) of somebody who starts at t0 and walks the line pts with v m/s; stops at its end"""
    pts = np.array(pts, float); L = np.linalg.norm(np.diff(pts, axis=0), axis=1); c = np.r_[0, np.cumsum(L)]; d = np.clip((T_ - t0) * v, 0, c[-1]); i = min(int(np.searchsorted(c, d, 'right') - 1), len(L) - 1); k = (d - c[i]) / L[i]; p = pts[i] + (pts[i + 1] - pts[i]) * k; w = lambda D: pts[min(int(np.searchsorted(c, D, 'right') - 1), len(L) - 1)] + 0; q = np.clip(np.array([d + .35, d - .35]), 0, c[-1]); f = lambda D: (lambda j: pts[j] + (pts[j + 1] - pts[j]) * (D - c[j]) / L[j])(min(int(np.searchsorted(c, D, 'right') - 1), len(L) - 1)); v_ = f(q[0]) - f(q[1]); return p[0], p[1], math.atan2(v_[0], -v_[1]), d, d >= c[-1] or T_ < t0
def yaw_to(a, b): return math.atan2(b[0] - a[0], -(b[1] - a[1]))
def path(T_, K, hand=.012):
    """one long camera move: K = [(time, eye, target, fov)], smooth all the way"""
    t = np.array([k[0] for k in K], float); X = np.array([[*k[1], *k[2], k[3]] for k in K], float); n = len(K); D = np.zeros_like(X)
    for i in range(n):
        if 0 < i < n - 1: s0 = (X[i] - X[i - 1]) / (t[i] - t[i - 1]); s1 = (X[i + 1] - X[i]) / (t[i + 1] - t[i]); w = (t[i] - t[i - 1]) / (t[i + 1] - t[i - 1]); d = s0 * (1 - w) + s1 * w; m = np.where(s0 * s1 > 0, 2.2 * np.minimum(abs(s0), abs(s1)), .0); D[i] = np.clip(d, -m, m) + .25 * (d - np.clip(d, -m, m)) * (s0 * s1 <= 0) * 0   # never swings past a point
        else: a, b = max(0, i - 1), min(n - 1, i + 1); D[i] = (X[b] - X[a]) / (t[b] - t[a]) * .55
    q = float(np.clip(T_, t[0], t[-1])); i = min(int(np.searchsorted(t, q, 'right') - 1), n - 2); h = t[i + 1] - t[i]; u = (q - t[i]) / h; c = (2 * u ** 3 - 3 * u ** 2 + 1) * X[i] + (u ** 3 - 2 * u ** 2 + u) * h * D[i] + (-2 * u ** 3 + 3 * u ** 2) * X[i + 1] + (u ** 3 - u ** 2) * h * D[i + 1]; return CM.mv(c[:3], c[3:6], c[6], hand=hand, t=T_ * .8)
# ---- things
SCR = {}
def feedmat():
    if 'm' not in SCR: g = MT.G('feed'); t = g('ShaderNodeTexImage'); t.image = bpy.data.images.load(HERE + '/feed.png', check_existing=True); t.extension = 'REPEAT'; g.pbr('#050608', .12, None, **{'Emission Color': t.outputs[0], 'Emission Strength': 1.5}); SCR['m'] = g.m
    return SCR['m']
def feed(reel, p):
    """reel = which one, p = 0..1 how far the next one is pushed up (all phones share one screen)"""
    v = round(1 - (reel + 1 + EZ['out'](p)) / 8, 4)
    if SCR.get('v') != v and 'me' in SCR: SCR['v'] = v; SCR['me'].uv_layers[0].data.foreach_set('uv', np.array([0, v, 1, v, 1, v + .125, 0, v + .125], np.float32)); SCR['me'].update()
def phone(n):
    b = TW.Bag(); V, F = C.rbox(.20, .022, .40, .010, 3); b.raw(MT.plain('#17181C', .25), V, F, sm=True); b.box(MT.metal('#8A9098', .3), (.06, .013, .15), (.05, .006, .05), .004); o = new(f'ph{n}', b.mesh(f'ph{n}')); 
    if 'me' not in SCR: SCR['me'] = mesh('screen', [(-.092, -.0118, -.19), (.092, -.0118, -.19), (.092, -.0118, .19), (-.092, -.0118, .19)], [(0, 1, 2, 3)], False, [(0, 0), (1, 0), (1, 1), (0, 1)]); SCR['me'].materials.append(feedmat())
    return [o, new(f'ps{n}', SCR['me'])]
def oldphone():
    b = TW.Bag(); V, F = C.rbox(.19, .07, .42, .03, 4); b.raw(MT.plain('#5C6B78', .4), V, F, sm=True); b.box(MT.plain('#22282C', .3), (0, -.036, .10), (.15, .01, .13), .01); b.box(MT.plain('#A9C28A', .4, 0., .5), (0, -.040, .10), (.128, .01, .10), .004); [b.box(MT.plain('#E9E4D6', .5), ((i % 3 - 1) * .052, -.040, -.02 - .043 * (i // 3)), (.040, .018, .030), .007) for i in range(12)]; b.box(MT.plain('#3FA05A', .4), (-.052, -.04, .022 - .0), (.038, .016, .018), .005); b.box(MT.plain('#C8473A', .4), (.052, -.04, .022), (.038, .016, .018), .005); b.tube(MT.plain('#22282C', .4), [(.065, 0, .2), (.065, 0, .30)], [.016, .012], 8); return new('oldph', b.mesh('oldph'))
def hold(a, ph, k='r', up=.13, tilt=.0, both=False):
    """a phone in the hand, its screen towards the face (call after pose / grab)"""
    h = a.hand(k); e = a.at('head', 0, -.24, .22); z = e - h; y = -z / np.linalg.norm(z); x = np.cross(y, (0, 0, 1.)); x /= np.linalg.norm(x); u = np.cross(x, y); M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2] = x, y, u; M[:3, 3] = h + u * up * a.size + y * -.12 * a.size; put(ph, M @ S(a.size)); return M
def sofa():
    b = TW.Bag(); v = MT.cotton('#7A2230'); g = MT.metal('#D9A83A', .25); R = lambda c, s, r: b.raw(v, *(lambda q: (q[0] + np.array(c), q[1]))(C.rbox(*s, r, 5)), sm=True); R((0, .02, .30), (2.1, .95, .26), .08); [R((k * .49, -.04, .50), (.94, .84, .20), .085) for k in (-1, 1)]; R((0, .46, .72), (2.0, .26, .84), .11); [R((k * 1.10, 0, .52), (.27, 1.0, .58), .11) for k in (-1, 1)]; b.boxes(g, [(0, -.47, .19), (0, .50, .19)], (2.3, .06, .07), .015); [b.rev(g, [(.03, 0), (.055, .03), (.04, .08), (.07, .16)], 14, T(x, y, .02)) for x in (-1.05, 1.05) for y in (-.4, .45)]; [b.rev(g, [(.001, 1.14 + .0), (.05, 1.16), (.07, 1.22), (.04, 1.29), (.001, 1.32)], 14, T(x, .46, 0)) for x in (-.95, .95)]; [b.tube(MT.wood('#6B4A2E', ax=1), [(x, -1.75, .30), (x, 1.75, .30)], .05, 10) for x in (-1.30, 1.30)]; return new('sofa', b.mesh('sofa'))
class Dog:
    def __init__(s):
        fur = MT.cotton('#D9A25E', 2.); wh = MT.cotton('#F3EADB', 2.); bk = MT.plain('#1C1716', .3); s.o = {}
        def mk(k, *L):
            b = TW.Bag()
            for m, c, z, r in L: V, F = C.rbox(*z, r, 4); b.raw(m, V + np.array(c), F, sm=True)
            s.o[k] = new('dog_' + k, b.mesh('dog_' + k)); a = s.o[k].data; C.attr(a, 'rest', verts(a))
        mk('body', (fur, (0, 0, 0), (.40, .74, .38), .11), (wh, (0, -.22, -.05), (.33, .34, .33), .10), (MT.plain('#C8372C', .5), (0, -.33, .12), (.36, .10, .20), .045)); mk('head', (fur, (0, 0, .14), (.42, .38, .36), .11), (wh, (0, -.22, .06), (.24, .20, .17), .06), (bk, (0, -.325, .10), (.085, .05, .06), .02), (bk, (-.105, -.186, .20), (.055, .03, .075), .013), (bk, (.105, -.186, .20), (.055, .03, .075), .013), (MT.plain('#FFFFFF', .3, 0., .5), (-.096, -.200, .217), (.018, .012, .018), .005), (MT.plain('#FFFFFF', .3, 0., .5), (.114, -.200, .217), (.018, .012, .018), .005), (MT.plain('#E8788A', .4), (0, -.30, -.025), (.10, .06, .10), .025)); mk('ear', (MT.cotton('#A86F38', 2.), (0, 0, -.09), (.07, .17, .24), .032)); [mk(f'leg{i}', (wh if i < 2 else fur, (0, 0, -.13), (.13, .15, .30), .05)) for i in range(4)]; mk('tail', (fur, (0, .13, 0), (.09, .30, .09), .04))
        s.o['ear2'] = new('dog_ear2', s.o['ear'].data)
    def pose(s, x, y, yaw, T_, sit=1., look=0., nod=0., z=.02):
        R = T(x, y, z) @ RZ(yaw); B = R @ T(0, 0, .46 - .02 * sit) @ RX(-.55 * sit); put(s.o['body'], B); H = R @ T(0, -.32 + .10 * sit, .62 + .12 * sit) @ RZ(look) @ RX(nod); put(s.o['head'], H); w = .12 * math.sin(T_ * 6); put(s.o['ear'], H @ T(-.215, .02, .28) @ RY(.25 + w * .4)); put(s.o['ear2'], H @ T(.215, .02, .28) @ RY(-.25 - w * .4)); put(s.o['tail'], B @ T(0, .33, .08) @ RZ(.6 * math.sin(T_ * 11)) @ RX(.9)); [put(s.o[f'leg{i}'], R @ T((-1 if i % 2 else 1) * .13, (-.22 if i < 2 else .24), .30) @ RX(0 if i < 2 else -.9 * sit)) for i in range(4)]; s.top = (H @ P(0, 0, .52, 1))[:3]
def plugs():
    b = TW.Bag(); c = MT.stone('#A39C90'); b.box(c, (0, .55, .10), (2.2, 1.5, .30), .04); b.box(MT.metal('#5C6A74', .45, .6), (0, .62, 1.05), (1.25, .62, 1.70), .05); b.box(MT.plain('#E8E3D6', .4), (0, .30, 1.10), (.92, .06, .92), .04); b.box(MT.plain('#F2B632', .4, 0., .2), (0, .295, 1.72), (.62, .03, .20), .01); [b.box(MT.plain('#17171A', .3), (k * .20, .268, 1.10), (.10, .03, .26), .01) for k in (-1, 1)]; [b.tube(MT.rubber('#1E1E22', .6), [(k * .3, .9, 1.4), (k * .3, 1.5, 1.7), (k * .25, 2.2, 1.0), (k * .2, 2.6, 2.6)], .06, 8) for k in (-1, 1)]; box = new('sockbox', b.mesh('sockbox')); b = TW.Bag(); V, F = C.rbox(.74, .60, .74, .10, 5); b.raw(MT.rubber('#D9541E', .45), V + np.array((0, -.36, 0)), F, sm=True); V, F = C.rbox(.40, .34, .40, .08, 4); b.raw(MT.rubber('#D9541E', .45), V + np.array((0, -.76, 0)), F, sm=True); [b.box(MT.metal('#C9CCD0', .2), (k * .20, .10, 0), (.08, .36, .22), .012) for k in (-1, 1)]; [b.box(MT.rubber('#B8430F', .5), (0, -.36 + k * .12, .375), (.60, .05, .02), .01) for k in (-1, 0, 1)]; return box, new('plug', b.mesh('plug'))
def cable(name, pts, r=.09):
    b = TW.Bag(); b.tube(MT.rubber('#22222A', .6), pts, r, 10); me = b.mesh(name); o = ALL.get(name) or new(name, me); old = o.data; o.data = me; old is not me and old.users == 0 and bpy.data.meshes.remove(old); put(o, np.eye(4))
class Pool:
    """many copies of one mesh"""
    def __init__(s, name, me, n): s.o = [new(f'{name}{i}', me) for i in range(n)]
    def set(s, i, M): i < len(s.o) and put(s.o[i], M)
def memmesh(i):
    V, F = C.rbox(.42, .014, .50, .006, 2); b = TW.Bag(); b.raw(MT.plain('#F6F2E6', .5, 0., .35), V, F, sm=True); me = b.mesh(f'mem{i}'); return me, mesh(f'memp{i}', [(-.21, -.0085, -.25), (.21, -.0085, -.25), (.21, -.0085, .25), (-.21, -.0085, .25)], [(0, 1, 2, 3)], False, [(0, 0), (1, 0), (1, 1), (0, 1)])
class Mems:
    def __init__(s, n=30):
        q = [memmesh(i) for i in range(6)]; s.o = []
        for i in range(n):
            a, b = q[i % 6]; c = b.copy(); s.o.append([new(f'mm{i}', a), new(f'mp{i}', c, MT.screen(HERE + f'/mem{i % 6}.png', .9))])
    def set(s, i, p, cam, k=1., spin=0., roll=0.): e = np.asarray(cam) - p; put(s.o[i], T(*p) @ RZ(math.atan2(e[0], -e[1]) + spin) @ RY(roll) @ S(k))
def ball(r=.05, n=10): b = TW.Bag(); return b, [(max(.001, r * math.sin(a)), -r * math.cos(a)) for a in np.linspace(0, PI, n)]
def ring(): b = TW.Bag(); a = np.linspace(0, 2 * PI, 60); b.tube(MT.glow('#5FD0FF', 5.), np.c_[np.cos(a), np.sin(a), a * 0], .012, 6, cap=False); return b.mesh('ring')
def bezier(a, b, c, k): return a * (1 - k) ** 2 + 2 * b * k * (1 - k) + c * k * k
