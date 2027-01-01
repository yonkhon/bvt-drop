"""'FRIEND' v2 (29 Dec 2026, Nora introduced and the memories shown to their end): in this town you can see what you are to someone.  python film.py shots | still s01:.5,.. W SPP | render W SPP PART PARTS"""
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
FAIR = SKM('#F6D3B4'); WHITE = plain('#F4EEE6'); YEL = '#F2BE14'
short = lambda top, sk: (lambda nm, off: top(nm, off) if nm[0] in 'ue' else sk)
J = Av('jake', shirt, JEAN, 'classic', '#5A3622')
JC = Av('jake', plain('#58764A'), JEAN, 'classic', '#5A3622', skirt=('#58764A', .24, .47))
MI = Av('mira', WHITE, FAIR, 'long2', '#17131C', skin=FAIR, shoe=mat('flat', '#EE8FA6', .4), sleeve=short(WHITE, FAIR), skirt=('#F4EEE6', .46, .60))
MC = Av('mira', plain('#58764A'), FAIR, 'long2', '#17131C', skin=FAIR, shoe=mat('flat', '#EE8FA6', .4), skirt=('#58764A', .40, .56))
NO = Av('nora', plain(YEL), pant('#3A4A6E'), 'bob', '#8A5530', skin=FAIR, shoe=mat('boot', YEL, .3), skirt=(YEL, .34, .56))
GU = Av('guy', plain('#A8262E'), pant('#23262F'), 'messy', '#E2B455', skin=SKM('#EDBE98'), shoe=mat('wsh', '#F2F2F2', .4), size=1.13, sleeve=plain('#EDE8DC'))
MU = Av('mum', plain('#E58AA4'), pant('#4A5270'), 'bob', '#5A3622', skirt=('#F4EEE6', .30, .50))
C1 = Av('c1', band('#E0A030', '#FFFFFF', 1.25, -.02, .82), pant('#3B4A2E'), 'beanie', '#2D7E9E', skin=SKM('#A86F48'))
C2 = Av('c2', plain('#4FA08C'), pant('#46506E'), 'pony', '#B4472A')
C3 = Av('c1', plain('#ECECF2'), pant('#262835'), 'short', '#17141A', skin=SKM('#D79A66'))
C4 = Av('c2', plain('#8E6BB8'), pant('#3A3A52'), 'bun', '#DCB45A')
CAST = [J, JC, MI, MC, NO, GU, MU, C1, C2, C3, C4]
def hood():
    V, F = [], []; na, ne = 28, 14
    for j in range(ne + 1):
        el = math.radians(-46 + 136 * j / ne); lim = math.radians(112 + 26 * max(0, math.sin(el)) + 10 * (j == 0))
        for i in range(na + 1): a = (i / na * 2 - 1) * lim; r = .40; V.append((r * .98 * math.sin(a) * math.cos(el), .05 + r * math.cos(a) * math.cos(el), .28 + r * 1.02 * math.sin(el)))
    for j in range(ne):
        for i in range(na): k = j * (na + 1) + i; F.append((k, k + 1, k + na + 2, k + na + 1))
    me = bpy.data.meshes.new('hood'); me.from_pydata(V, [], F); smooth(me); o = obj('hood', me, plain(YEL)('h', 0), NO.head); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .035; NO.parts.append(o)
hood()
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
def umbrella(name, col, dark):
    @group(name)
    def f(r):
        m, m2 = mat('um' + col, col, .45, bump=.12, bscale=60), mat('um' + dark, dark, .45, bump=.12, bscale=60); ir = MATS['iron']; n = 8
        for i in range(n):
            a0, a1 = i / n * 2 * PI, (i + 1) / n * 2 * PI; V, F = [], []; pr = [(1.06, 0.), (1.0, .16), (.80, .33), (.48, .47), (.02, .55)]
            for rr, z in pr:
                for q in range(5): a = a0 + (a1 - a0) * q / 4; sag = 1 - .035 * math.sin(PI * q / 4) * (rr / 1.06); V.append((rr * sag * math.cos(a), rr * sag * math.sin(a), z - .03 * math.sin(PI * q / 4) * rr))
            F = [(j * 5 + q, j * 5 + q + 1, j * 5 + q + 6, j * 5 + q + 5) for j in range(len(pr) - 1) for q in range(4)]; me = bpy.data.meshes.new('um'); me.from_pydata(V, [], F); smooth(me); obj('um', me, m if i % 2 else m2, r)
            c, s = math.cos(a0), math.sin(a0); p, q = Vector((1.04 * c, 1.04 * s, .0)), Vector((0, 0, .50)); box('rib', (.018, .018, (q - p).length), ir, r, (p + q) / 2 - Vector((0, 0, .02)), 0, (q - p).to_track_quat('Z', 'Y').to_matrix().to_4x4())
        cyl('ush', .024, 1.95, ir, r, (0, 0, -.36), .004); cyl('uh', .045, .26, mat('uhandle', '#5A3822', .5), r, (0, 0, -1.26), .02); cyl('ut', .03, .14, ir, r, (0, 0, .60), .01)
umbrella('umy', '#F2BE14', '#D9A40C'); umbrella('umr', '#D8232F', '#B3161F'); umbrella('umb', '#2A2E3E', '#1C2030')
def umb(name, p, up=(0, 0, 1), ln=1.22, sc=1., spin=0.): put(name, TR(p) @ Vector(up).normalized().to_track_quat('Z', 'Y').to_matrix().to_4x4() @ RZ(spin) @ TR(0, 0, ln) @ Matrix.Diagonal((sc, sc, 1, 1)))
@group('dog')
def _(r):
    f, w, k = mat('fur', '#C98A48', .85, bump=.4, bscale=60), mat('furw', '#F2E4CC', .85, bump=.4, bscale=60), mat('dk', '#17131C', .3)
    box('b', (.36, .74, .36), f, r, (0, .05, .50), .10); box('ch', (.30, .16, .26), w, r, (0, -.30, .46), .07)
    for x in (-.11, .11):
        for y in (-.22, .32): box('lg', (.12, .13, .36), w if y < 0 else f, r, (x, y, .18), .04)
    h = joint('dh', r, (0, -.36, .78)); box('hd', (.40, .36, .36), f, h, (0, 0, .06), .10); box('sn', (.22, .20, .17), w, h, (0, -.24, -.01), .06); box('ns', (.10, .07, .07), k, h, (0, -.35, .05), .03); box('tg', (.10, .05, .12), mat('tong', '#E86A78', .4), h, (.02, -.32, -.12), .02)
    for x in (-1, 1): sph('ey', .042, k, h, (x * .105, -.185, .11)); sph('eg', .014, mat('spk', '#FFFFFF', emis=1.), h, (x * .105 - .012, -.224, .125)); box('er', (.12, .10, .26), mat('fur2', '#8E5A2C', .85), h, (x * .23, .02, .06), .04, RY(-x * .25))
    t = joint('dt', r, (0, .42, .62)); box('tl', (.09, .09, .36), f, t, (0, .04, .15), .04)
DOG = {o.name.split('.')[0]: o for o in bpy.data.objects if o.name.split('.')[0] in ('dh', 'dt')}
def dog(p, yaw, T, hop=0., nod=0.): put('dog', TR(p[0], p[1], p[2] + hop) @ RZ(yaw) @ RX(-.35 * hop)); DOG['dh'].matrix_basis = TR(0, -.36, .78) @ RX(-.45 + nod) @ RY(.12 * math.sin(T * 5)); DOG['dt'].matrix_basis = TR(0, .42, .62) @ RY(.75 * math.sin(T * 24)) @ RX(-.5)
@group('bowl')
def _(r): lathe('bw', [(.16, 0), (.25, .15), (.22, .15), (.15, .03)], mat('bowl', '#D8232F', .3), r); [sph('kb', .05, mat('kib', '#8A5A30', .8), r, (.09 * math.cos(i * 1.3), .09 * math.sin(i * 1.3), .14 + .03 * (i % 2))) for i in range(7)]
@group('soup')
def _(r): lathe('sb', [(.10, 0), (.20, .13), (.18, .13), (.09, .02)], mat('sbowl', '#F6F2EA', .3), r); cyl('ss', .172, .02, mat('soupc', '#E8842A', .25), r, (0, 0, .115), .004); [sph('sc', .03, mat('soupv', c, .6), r, (.10 * math.cos(i * 1.6), .10 * math.sin(i * 1.6), .128), (1, 1, .5)) for i, c in enumerate(('#F2B04A', '#F2B04A', '#F2B04A', '#F2B04A'))]
@group('flow')
def _(r):
    lathe('pp', [(.03, -.30), (.17, .14), (.15, .14), (.02, -.28)], mat('paper', '#F2E6D0', .8, bump=.3), r, n=14); rg = np.random.default_rng(3)
    for i in range(11): a = i * 2.4; q = .15 * math.sqrt(i / 11); p = (q * math.cos(a) * 1.2, q * math.sin(a) * 1.2, .20 + .12 * (1 - q * 5) + .04 * rg.uniform()); sph('fl', .075, mat('fl%d' % (i % 3), ['#F06A8A', '#FFFFFF', '#E0364E'][i % 3], .6), r, p, (1, 1, .75)); sph('fc', .03, mat('fcen', '#FFD040', .6), r, (p[0], p[1], p[2] + .045))
@group('bench')
def _(r):
    w = mat('bw', '#8A5A34', .7, bump=.4, bscale=20); [box('sl', (2.0, .13, .06), w, r, (0, -.18 + .17 * i, .47), .02) for i in range(3)]; [box('bk', (2.0, .05, .13), w, r, (0, .30, .74 + .20 * i), .02) for i in range(2)]
    for x in (-.85, .85): box('lg', (.08, .5, .46), MATS['iron'], r, (x, .02, .23), .02); box('ps', (.08, .06, .60), MATS['iron'], r, (x, .34, .72), .02)
@group('coatfly')
def _(r): box('cf', (.86, .10, 1.0), plain('#58764A')('t', 0), r, (0, 0, 0), .05); [box('cs', (.26, .10, .8), plain('#58764A')('t', 0), r, (x * .52, 0, .08), .05, RY(x * .35)) for x in (-1, 1)]
# ---- Mira's bedroom at x = 60
BX = 60.
@group('room')
def _(r):
    w = mat('rwall', '#8FA0C8', .9, bump=.15); fl = mat('rfloor', '#8A6244', .6, bump=.3, bscale=14); wd = mat('rwood', '#6B4630', .6, bump=.3, bscale=18); wh = mat('sheet', '#F2EEE8', .85, bump=.3, bscale=22); bl = mat('blank', '#E88FA8', .85, bump=.45, bscale=16)
    box('fl', (6, 7, .1), fl, r, (0, -1.2, -.05), 0); box('rug', (2.2, 1.6, .03), mat('rug', '#E8C8D0', .95, bump=.5, bscale=60), r, (-.3, -.6, .015), .01)
    for s, c in (((.75, .1, 3.6), (-2.62, 2.2, 1.8)), ((3.7, .1, 3.6), (1.15, 2.2, 1.8)), ((1.55, .1, 1.05), (-1.47, 2.2, .52)), ((1.55, .1, 1.2), (-1.47, 2.2, 3.0))): box('wl', s, w, r, c, 0)
    for x in (-3, 3): box('ws', (.1, 7, 3.6), w, r, (x, -1.2, 1.8), 0)
    box('cl', (6, 7, .1), w, r, (0, -1.2, 3.65), 0)
    for x in (-2.25, -1.47, -.69): box('wf', (.07, .14, 1.36), wh, r, (x, 2.17, 1.72), .02)
    for z in (1.05, 1.72, 2.40): box('wf', (1.62, .14, .07), wh, r, (-1.47, 2.17, z), .02)
    box('hb', (1.75, .12, 1.45), wd, r, (.75, 2.06, .72), .05); box('mt', (1.6, 2.5, .34), wh, r, (.75, .78, .42), .08); box('pl', (1.2, .28, .62), wh, r, (.75, 1.80, .92), .14, RX(-.25)); box('bk', (1.72, 1.75, .30), bl, r, (.75, .36, .60), .12); box('bl2', (1.0, 1.35, .30), bl, r, (.75, .50, .74), .14)
    box('nt', (.55, .5, .60), wd, r, (-.36, 1.85, .30), .03); lathe('ls', [(.10, .60), (.05, .66), (.03, .86)], wd, r, (-.36, 1.85, 0), 16); lathe('lh', [(.20, .84), (.13, 1.08), (.12, 1.08), (.19, .84)], mat('shade', '#FFE0A8', .8, emis=2.2, ecol='#FFB860'), r, (-.36, 1.85, 0), 20)
    box('sb', (.46, .46, .06), wd, r, (-.98, .55, .47), .02); [box('sl', (.06, .06, .46), wd, r, (-.98 + a * .19, .55 + b * .19, .23), .01) for a in (-1, 1) for b in (-1, 1)]; box('cb', (.05, .46, .60), wd, r, (-1.20, .55, .82), .02)
    box('cal', (.80, .03, .96), mat('calp', '#FBF6EA', .9), r, (1.28, 2.13, 2.28), .01); box('calh', (.80, .035, .20), mat('calr', '#D8232F', .7), r, (1.28, 2.125, 2.66), .01)
    for i in range(9): box('cg', (.20, .02, .17), mat('calg', '#E4DCCB', .9), r, (1.05 + .23 * (i % 3), 2.112, 2.42 - .21 * (i // 3)), .005)
G_X = []
for i in range(9):
    r = joint('cx', G['room'][0], (1.05 + .23 * (i % 3), 2.095, 2.42 - .21 * (i // 3))); G_X.append([box('xx', (.17, .02, .032), mat('calx', '#D8232F', .7), r, (0, 0, 0), .004, RY(s * .72)) for s in (-1, 1)])
SKYP = box('skyp', (14, .05, 9), mat('skyp', '#30406A', 1., emis=1.), None, (BX - 1.4, 9., 2.5), 0); WINL = light('winl', 'AREA', (BX - 1.47, 2.6, 1.9), 0, '#FFFFFF', 1.4, None, Vector((.25, -1, -.35)).to_track_quat('-Z', 'Y').to_matrix().to_4x4()); BEDL = light('bedl', 'POINT', (BX - .36, 1.62, 1.25), 0, '#FFB45A', .15); CEIL = light('ceil', 'AREA', (BX + .1, -1.0, 3.4), 0, '#CFDCFF', 2.6, None, Vector((0, .25, -1)).to_track_quat('-Z', 'Y').to_matrix().to_4x4())
# ---- the bathroom at x = 100
MX = 100.; MY = 1.0
@group('bath')
def _(r):
    t = mat('tile', '#5E7E94', .25); nt = t.node_tree; b = nt.nodes[t['_b']]; tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (PI / 2, 0, 0); bk = nt.nodes.new('ShaderNodeTexBrick'); bk.offset = 0.; bk.inputs['Scale'].default_value = 1.; bk.inputs['Brick Width'].default_value = .30; bk.inputs['Row Height'].default_value = .30; bk.inputs['Mortar Size'].default_value = .012; bk.inputs['Color1'].default_value = hexc('#54758C'); bk.inputs['Color2'].default_value = hexc('#5E8298'); bk.inputs['Mortar'].default_value = hexc('#2C4050'); nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], bk.inputs['Vector']); nt.links.new(bk.outputs['Color'], b.inputs['Base Color'])
    w = mat('bwall', '#46586C', .8, bump=.2); box('bw', (6, .1, 4), t, r, (0, MY + .08, 2), 0); box('bw2', (6, .1, 4), w, r, (0, -5., 2), 0); [box('bs', (.1, 6.2, 4), w, r, (x, -2, 2), 0) for x in (-1.9, 1.9)]; box('bf', (6, 6.2, .1), mat('bfl', '#38485A', .35), r, (0, -2, -.05), 0); box('bc', (6, 6.2, .1), w, r, (0, -2, 4.05), 0)
    box('door', (.95, .06, 2.3), mat('bdoor', '#7A5238', .6, bump=.3, bscale=18), r, (-.75, -4.92, 1.15), .02)
    mr = mat('mirr', '#F2F6FA', .0, 1.); me = bpy.data.meshes.new('mir'); me.from_pydata([(-.80, MY - .005, 1.02), (.80, MY - .005, 1.02), (.80, MY - .005, 3.05), (-.80, MY - .005, 3.05)], [], [(0, 1, 2, 3)]); obj('mir', me, mr, r); fr = mat('mfr', '#D8DEE6', .3, .6)
    for s, c in (((1.72, .06, .07), (0, MY, .99)), ((1.72, .06, .07), (0, MY, 3.08)), ((.07, .06, 2.16), (-.835, MY, 2.03)), ((.07, .06, 2.16), (.835, MY, 2.03))): box('mf', s, fr, r, c, .02)
    box('ct', (1.9, .62, .10), mat('ctop', '#EDEFF2', .25), r, (0, MY - .30, .86), .03); box('cb', (1.8, .54, .80), mat('cab', '#2E4458', .5), r, (0, MY - .27, .41), .02); lathe('sk', [(.05, .895), (.24, .93), (.27, .945), (.23, .94)], mat('ctop2', '#FFFFFF', .2), r, (0, MY - .34, 0), 24); cyl('tp', .022, .22, fr, r, (0, MY - .10, 1.0), .005); box('tp2', (.04, .18, .035), fr, r, (0, MY - .18, 1.10), .01)
    box('vl', (1.1, .10, .12), mat('vlg', '#EAF6FF', .3, emis=5., ecol='#CFE8FF'), r, (0, MY - .04, 3.24), .03)
VANL = light('vanl', 'AREA', (MX, MY - .12, 3.0), 0, '#CFE6FF', 1.1, None, Vector((0, -1., -.62)).to_track_quat('-Z', 'Y').to_matrix().to_4x4()); BACKL = light('bkl', 'POINT', (MX + .9, -3.2, 2.6), 0, '#6E90C8', .4); BACKL.visible_glossy = VANL.visible_glossy = False; VANL.visible_camera = False
# ---- mum's front door at x = 140
HX = 140.
@group('home')
def _(r):
    w = mat('hwall', '#D9A86A', .85, bump=.25, bscale=25); fr = mat('hfr', '#F4EEE2', .6); box('g', (8, 6, .1), mat('hpath', '#A9A29A', .7, bump=.4, bscale=9), r, (0, -1, -.05), 0)
    for s, c in (((3.0, .2, 5), (-2.15, 1.2, 2.5)), ((3.0, .2, 5), (2.15, 1.2, 2.5)), ((1.3, .2, 2.3), (0, 1.2, 3.85))): box('w', s, w, r, c, 0)
    for s, c in (((.14, .3, 2.72), (-.70, 1.12, 1.36)), ((.14, .3, 2.72), (.70, 1.12, 1.36)), ((1.6, .3, .16), (0, 1.12, 2.72))): box('df', s, fr, r, c, .02)
    box('in', (1.4, .1, 2.8), mat('hin', '#FFC67A', .9, emis=1.0, ecol='#FFB050'), r, (0, 2.0, 1.4), 0); box('dr', (.08, 1.15, 2.55), mat('hdoor', '#2F7F86', .5, bump=.2), r, (.66, .62, 1.28), .02); sph('kn', .05, MATS['iron'], r, (.60, .15, 1.25)); box('st', (1.8, .8, .14), mat('hstep', '#C9C2B8', .8, bump=.3, bscale=10), r, (0, .72, .07), .03); box('mt', (1.0, .5, .04), mat('hmat', '#8A5A34', .95, bump=.6, bscale=50), r, (0, .55, .16), .01)
    for x in (-1.35, 1.42):
        lathe('pt', [(.18, 0), (.26, .40), (.23, .40), (.16, .05)], mat('pot', '#C0593A', .7), r, (x, .62, 0), 20); [sph('lf', .17, mat('leaf', '#4F8E4A', .8, bump=.4, bscale=30), r, (x + .14 * math.cos(i * 1.9), .62 + .14 * math.sin(i * 1.9), .52 + .12 * (i % 3))) for i in range(6)]; [sph('fw', .055, mat('fl%d' % (i % 3), '#F06A8A', .6), r, (x + .20 * math.cos(i * 1.4), .56 + .2 * math.sin(i * 1.4), .66 + .13 * (i % 3))) for i in range(6)]
    box('wn', (1.0, .1, 1.2), mat('hwin', '#9FD0E8', .1), r, (-1.75, 1.08, 1.95), .02); box('wa', (1.15, .16, .10), fr, r, (-1.75, 1.05, 1.32), .02); box('wa', (1.15, .16, .10), fr, r, (-1.75, 1.05, 2.58), .02); box('wa', (.06, .16, 1.2), fr, r, (-1.75, 1.05, 1.95), .01)
for r, P in G.values():
    if r.name in ('room', 'bath', 'home'): r.matrix_basis = TR({'room': BX, 'bath': MX, 'home': HX}[r.name], 0, 0)
G['room'] = (G['room'][0], [o for o in G['room'][1]])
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
def inside():                                                                                        # no street, no sky light
    for q in SIDE.values():
        for o in q: o.hide_render = True
    for o in BULBS + STARS + [MOON] + CR: o.hide_render = True
    SUN.data.energy = 0; bg.inputs['Strength'].default_value = .02
    for l in LAMPS: l.hide_render = True
def room(day=0., sky='#2A3A66', lamp=1.):
    inside(); put('room', TR(BX, 0, 0)); c = L3(hexc('#2A3862')[:3], hexc('#BFE0FF')[:3], day); m = MATS['skyp'].node_tree.nodes[MATS['skyp']['_b']]; m.inputs['Emission Color'].default_value = (*c, 1); m.inputs['Base Color'].default_value = (0, 0, 0, 1); setem(MATS['skyp'], .55 + 1.1 * day); m.inputs['Emission Color'].default_value = (*c, 1); SKYP.hide_render = False
    WINL.hide_render = False; WINL.data.energy = 26 + 230 * day; WINL.data.color = L3((.42, .55, 1.), (1., .93, .82), day); BEDL.hide_render = lamp < .02; BEDL.data.energy = 60 * lamp; setem(MATS['shade'], 2.2 * lamp + .02); CEIL.hide_render = False; CEIL.data.energy = 26 + 70 * day
def crosses(n):
    for i, q in enumerate(G_X):
        for o in q: o.hide_render = i >= n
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
# ================================================================ the shots
SH = []
def shot(name, t0, two=True):
    def d(f): SH.append(dict(name=name, t0=round(t0 * FPS) / FPS, f=f, two=two)); return f
    return d
def P(av, u, K, **kw): av.pose(dict(keys(u, [(K[0][0], dict(dict(STAND, **kw), **K[0][1]))] + K[1:])))
JP, MP = (-.60, -1.20), (.56, -1.20)
def tableau(tq, jf='soft', mf='smile', up=.30, jd=None, md=None, hy=0.):
    """frame 0 and the last frame: he stands in the rain, the red umbrella is over her.  tq = seconds from the loop point"""
    J.pose(dict(STAND, x=JP[0], y=JP[1], yaw=.86, la=(1.02, -.05, .78, 0), ra=(.05, .12, .25, 0), hy=.10 + hy, hp=.02, cr=.01 + br(tq), ln=.05, face=jf) | (jd or {})); MI.pose(dict(STAND, x=MP[0], y=MP[1], yaw=-.80, hy=-.08, hp=.10, ra=(.75, -.35, 1.5, 0), la=(.75, -.35, 1.5, 0), cr=.02 + br(tq + 1), face=mf) | (md or {}))
    umb('umr', hold(J, 'l'), (up, .02, 1.), 1.24); NO.pose(dict(STAND, x=.02, y=8.6, yaw=0., cr=br(tq), face='sad')); ripples(tq + 40, (0, -1.)); drips(J.root.matrix_basis @ Vector((0, 0, 2.05)), tq + 30)
def camt(k=0., sh=(0, 0, 0)): cam(L3((.02, -5.6, 1.62), (-.04, -5.15, 1.66), k), L3((0, 0, 1.70), (-.04, 0, 1.76), k), 50, sh, key=.55, rim=.9)
RAIN = dict(rain=1., glow=.95)
@shot('s01', 0., two=False)
def s01(T, u, d):                                   # the most romantic picture of the film, and then the word lands on it
    mood('rain'); b = .56; fall = EZ['out'](ramp(u, b, b + .16)); q = math.exp(-max(0, u - b) * 6) * (u > b); sw = .30 + .17 * math.exp(-u * 3.2) * math.cos(u * 9)
    tableau(u, 'shy' if .16 < u < b else 'soft' if u < b else 'wide' if u < b + .34 else 'upsad', 'smile', sw, jd=dict(cr=.01 + .10 * fall * (.35 + .65 * q), ln=.05 - .05 * fall, hp=.02 + .20 * ramp(u, b + .34, b + .5), hy=.10 + .10 * ramp(u, .1, .4) - .3 * ramp(u, b + .3, b + .5)), md=dict(hr=.10 * math.sin(u * 3), hp=.10 + .06 * ramp(u, .1, .5)))
    word('FRIEND', J, 'friend', slam(u, b, .16), h=.44, o=(.06, -.3, .06)); camt(ease(u / .5) if u < b else 1. + .10 * (u - b), shake(u, b, .10, 6.)); return dict(RAIN, title=1, hit=q if u > b else 0.)
@shot('s02', at('what', 0) - .06)
def s02(T, u, d):                                   # close: he keeps smiling for her
    mood('rain'); J.pose(dict(STAND, x=0, y=0, yaw=.28, face='upsad' if u < .5 else 'sadsmile', hp=mix(.22, -.02, ease(ramp(u, .4, .75))), hy=.10, cr=br(T), la=(1.0, .05, .8, 0))); umb('umr', (.62, .15, 1.2), (.35, .05, 1.), 1.24); NO.pose(dict(STAND, x=-1.9, y=10., yaw=.1, face='sad')); drips((0, 0, 2.05), T, 16); ripples(T, (0, 2)); word('FRIEND', J, 'friend', 1 + .04 * math.sin(T * 3), h=.36, up=.56); cam((-.10, -3.25 + .25 * u / d, 1.92), (.02, 0, 1.96), 40, key=.6, rim=1.); return dict(RAIN)
@shot('s03', at('it floats') - .10)
def s03(T, u, d):                                   # everybody carries one
    mood('day'); L = [(C3, 'BOSS', -.62, -1.7, .0, 'plain'), (C2, 'EX', .66, -.5, .20, 'love'), (C1, 'BEST FRIEND', -.60, 1.9, .40, 'baby'), (C4, 'OWES ME $5', .62, 4.4, .60, 'food')]
    for i, (av, t, x, y, t0, k) in enumerate(L): av.pose(dict(STAND, x=x, y=y - .55 * u, yaw=.10 * (-1) ** i, face=['calm', 'side', 'grin', 'smile'][i], hp=.12) | walk(u * 7 + i * 1.7, .42)); word(t, av, k, pop(u, .06 + t0), h=[.26, .30, .30, .36][i], up=.46, light=0)
    NO.pose(dict(STAND, x=0.0, y=11., face='soft')); cam((0, -5.9, 4.3), (0, .6, 1.62), 47, key=.35, rim=.3); return dict(day=1)
@shot('s04', at('to my mum') - .10)
def s04(T, u, d):                                   # MY BABY
    mood('day'); [setattr(o, 'hide_render', True) for q in SIDE.values() for o in q]; put('home', TR(HX, 0, 0)); sq = at("i'm my") - (T - u); e = ease(ramp(u, sq - .1, sq + .15)); w = math.sin(u * 13) * .07 * e
    J.pose(dict(STAND, x=HX - .30 + .05 * e, y=-.35, yaw=.12, sd=.10 * e + w, face='calm' if u < sq else 'shy' if u < sq + .75 else 'grit', hr=.16 * e, ra=(.1, .15, .3, 0), la=(.1, .1, .3, 0))); MU.pose(dict(STAND, x=HX + .62 - .12 * e, y=-.28 + .05 * e, yaw=-.55 - .30 * e, sd=-.05 + w, face='smile' if u < sq else 'blink', hr=-.18 * e, ra=mix((.3, .1, .6, 0), (1.35, -.30, .55, 0), e), la=mix((.3, .1, .6, 0), (1.25, -.55, .75, 0), e)))
    word('MY BABY', J, 'baby', pop(u, at('my baby') - (T - u) - .02), h=.42, up=.60, o=(.12, -.2, 0), light=10); cam((HX + .12, -5.2 + .3 * u / d, 1.75), (HX + .12, 0, 1.80), 44, key=.55, rim=.3); return dict(day=1)
@shot('s05', at('to my dog') - .10)
def s05(T, u, d):                                   # FOOD GUY
    mood('day'); f = at('food') - (T - u); h = abs(math.sin(max(0, u - .2) * 8)) * .16 * (u > .2); J.pose(dict(STAND, x=.46, y=.10, yaw=-.50, la=(.78, -.30, .75, 0), ra=(.78, -.30, .75, 0), hp=-.22, face='smile' if u < f + .25 else 'calm' if u < f + .7 else 'sideLs', ln=.08)); a, b = hold(J, 'l'), hold(J, 'r'); put('bowl', TR((a + b) / 2 + Vector((0, -.10, .0)))); dog((-.62, -.85, 0), .95, T, h, -.15)
    NO.pose(dict(STAND, x=-.4, y=9.5, yaw=.1, face='soft')); word('FOOD GUY', J, 'food', pop(u, f - .02), h=.40, up=.58, light=10); cam((-.05, -5.0, 1.35), (.0, 0, 1.45), 47, key=.4, rim=.3); return dict(day=1)
@shot('s05n', at('to nora', 0) - .10)
def s05n(T, u, d):                                  # Nora. he walks straight past her, looking at somebody else
    mood('day'); k = at('i never') - (T - u); wv = math.sin(u * 15) * .16; w = u * 8.2; y = mix(.55, -1.55, u / d); up = ease(ramp(u, .05, .25)) * (1 - ease(ramp(u, k + .1, k + .45))); NO.pose(dict(STAND, x=-.58, y=-.75, yaw=mix(.10, .95, ease(ramp(u, .3, d))), face='smile' if u < k + .15 else 'soft' if u < k + .45 else 'sad', hp=-.12 * ramp(u, k + .3, k + .6), la=mix((.1, .1, .3, 0), (2.55, .10, .55, wv), up), ra=(.1, .1, .3, 0), cr=br(T), z=.03 * abs(math.sin(u * 9)) * up))
    J.pose(dict(STAND, x=.56, y=y, yaw=.16, hy=.18 + .62 * ease(ramp(u, k - .15, k + .15)), face='calm' if u < k else 'soft') | walk(w, .46)); word('???', J, 'q', pop(u, .30), h=.40, up=.60, o=(-.05, -.1, 0), light=16); cam((0, -5.5, 1.62), (0, 0, 1.66), 47, key=.45, rim=.3); return dict(day=1)
@shot('s06', at('and to mira') - .10)
def s06(T, u, d):                                   # Mira
    mood('sunset'); k = ease(u / .75); MI.pose(dict(STAND, x=0, y=0, yaw=mix(-1.25, -.12, k), hy=mix(-.5, .02, ease(ramp(u, .1, .8))), hr=.10 * k, hp=.04, face='calm' if u < .3 else 'smile', cr=br(T), ra=(.5, -.30, 1.6, 0), la=(.1, .1, .3, 0))); petals((0, .6, 3.2), u + .9, 12, 5); lamp_at((-1.1, 1.3, 2.4), 90, '#FFB070', .4); cam((.02, -2.75, 1.95), (0, 0, 1.90), 40, key=.55, rim=1.2); return dict(day=1, warm=1, glow=1.)
@shot('s07', at("i'm friend") - .12)
def s07(T, u, d):                                   # FRIEND
    mood('sunset'); b = at("i'm friend") + .42 - (T - u); f = EZ['out'](ramp(u, b, b + .14)); J.pose(dict(STAND, x=0, y=0, yaw=.16, hp=mix(.10, -.18, f), hr=-.08 * (1 - f), cr=.10 * f * math.exp(-max(0, u - b) * 5) + .02, face='shy' if u < b else 'wide' if u < b + .25 else 'sad', la=(.55, -.35, 1.5, 0), ra=(.55, -.35, 1.5, 0))); word('FRIEND', J, 'friend', slam(u, b, .16), h=.40, up=.60); cam((0, -3.7, 1.86), (0, 0, 1.92), 42, shake(u, b, .10, 7.), key=.6, rim=1.); return dict(day=1, warm=1, hit=math.exp(-max(0, u - b) * 6) * (u > b))
@shot('s10', at('so i tried') - .10)
def s10(T, u, d):                                   # fine. harder.
    mood('sunset'); k = at('harder') - (T - u); P(J, u, [(0, dict(face='up', hp=.24)), (k - .15, dict()), (k + .05, dict(face='proud', hp=-.05, ra=(.95, -.10, 1.75, 0), ln=.12), 'back'), (d, dict(ln=.16))], x=.02, y=0, yaw=.12, la=(.1, .1, .3, 0)); word('FRIEND', J, 'friend', 1., h=.36, up=.58); cam((.05, -3.35 + .4 * ease(ramp(u, k - .1, k + .3)), 1.85), (0, 0, 1.92), 42, key=.6, rim=1.); return dict(day=1, warm=1)
NW = [at('i walked her') - .08, at('every single') - .04, at('night', 0) - .10]
def nights(i, T, u):
    mood(['night', 'snow', 'rain'][i]); w = T * 7.2; y = -.7 - .55 * u; J.pose(dict(STAND, x=-.62, y=y, yaw=.22, hy=.35, face=['smile', 'smile', 'sadsmile'][i]) | walk(w, .42) | (dict(la=(.70, .05, 1.35, 0)) if i == 2 else {})); MI.pose(dict(STAND, x=.62, y=y, yaw=-.15, hy=-.30, face=['talk' if int(T * 7) % 2 else 'smile', 'grin', 'smile'][i]) | walk(w + .4, .42) | (COLD if i == 1 else {}))
    if i == 2: umb('umr', hold(J, 'l'), (.22, 0, 1.), 1.42); drips((-.62, y, 2.05), T, 10); ripples(T, (0, -1))
def night(i, T, u, d):
    nights(i, T, u); NO.pose(dict(STAND, x=[.18, -.10, .10][i], y=[7.6, 8.6, 7.0][i], face='soft' if i < 2 else 'sad')); word('FRIEND', J, 'friend', 1., h=.38, up=.60, o=(.05, -.2, 0)); cam((.0, -5.6, 1.60), (0, 0, 1.70), 49, key=.55, rim=.8); return dict(snow=1. * (i == 1), rain=1. * (i == 2), glow=.9)
for i_ in range(3): shot(f's11{"abc"[i_]}', NW[i_])(lambda T, u, d, i=i_: night(i, T, u, d))
@shot('s12', at('i gave her') - .10, two=False)
def s12(T, u, d):                                   # his coat
    mood('rain'); c = at('coat') - (T - u) - .02; ripples(T, (0, -1)); sh = .03 * math.sin(T * 47)
    if u < c: k = ease(ramp(u, c - .28, c)); JC.pose(dict(STAND, x=-.62, y=-1., yaw=.75, face='smile', la=mix((.3, -.3, 1.2, 0), (1.5, .1, .3, 0), k), ra=mix((.3, -.3, 1.2, 0), (1.5, -.1, .3, 0), k), ln=.18 * k)); MI.pose(dict(STAND, x=.62 + sh * .4, y=-1., yaw=-.45, face='sad', cr=.05, hp=-.1) | COLD); av = JC
    else:
        v = u - c; cold = ramp(v, .35, .55); J.pose(dict(STAND, x=-.62 + sh * cold, y=-1., yaw=mix(.75, .35, cold), face='smile' if v < .4 else 'wide' if v < .62 else 'sadsmile', cr=.05 * cold, ln=.10) | dict(ra=mix((1.4, -.1, .3, 0), COLD['ra'], cold), la=mix((1.4, .1, .3, 0), COLD['la'], cold))); MC.pose(dict(STAND, x=.60, y=-1., yaw=-.45, face='soft' if v < .3 else 'grin', hr=.10, ra=(.7, -.45, 1.7, 0), la=(.7, -.45, 1.7, 0))); av = J; v < .12 and put('coatfly', TR(mix(-.1, .5, v / .12), -1.45, 1.35) @ RY(.8 - v * 8) @ RZ(.4))
    drips((-.62, -1., 2.05), T, 14); drips((.62, -1, 2.05), T, 8, seed=9); NO.pose(dict(STAND, x=.0, y=7.4, face='sad')); word('FRIEND', av, 'friend', 1., h=.38, up=.60, o=(.05, -.2, 0)); cam((0, -5.4 + .3 * u / d, 1.62), (0, 0, 1.72), 49, key=.55, rim=.9); return dict(RAIN)
def bed(T, mf='sleep', md=None): MI.pose(dict(STAND, x=BX + .75, y=1.10, z=.10, yaw=0., ln=-.42, rl=(1.42, .05, .05), ll=(1.42, .05, .05), hp=-.18, ra=(.45, -.10, .75, 0), la=(.45, -.10, .75, 0), face=mf, cr=br(T)) | (md or {}))
def chair(f='soft', **kw): J.pose(dict(STAND, **SIT) | dict(x=BX - .98, y=.55, yaw=.95, hy=.25, face=f) | kw)
def nsick(T, u, d, wind=0): t0 = at('i stayed') - (T - u) - .1; return int(clamp((u - t0) / (at('days') + .25 - (T - u) - t0) * 9, 0, 9)) if u > t0 else 0
@shot('s13', at('and when she') - .10)
def s13(T, u, d):                                   # nine days on that chair
    n = nsick(T, u, d); room(0. if n % 2 else (1. if n else .0), lamp=1. if n % 2 or not n else .15); crosses(n); bed(T, 'sleep' if n < 8 else 'soft', dict(hr=.18 * (-1) ** (n // 2)))
    PJ = [dict(face='sad', ln=.25, ra=(1.0, -.2, .8, 0), la=(1.0, .1, .8, 0)), dict(face='soft', ln=.30, ra=(1.25, -.1, .5, 0)), dict(face='sleep', ln=.45, hp=-.45, hr=.2), dict(face='soft', ln=.1, la=(1.0, -.3, 1.4, 0), ra=(1.0, -.3, 1.4, 0)), dict(face='sadsmile', ln=.35, la=(1.3, 0., .3, 0)), dict(face='sleep', ln=-.05, hp=-.40, hr=-.3), dict(face='smile', ln=.28, ra=(1.3, -.1, .4, 0)), dict(face='sleep', ln=.6, hp=-.4), dict(face='soft', ln=.2), dict(face='smile', ln=.2)][n]
    chair(**PJ); NO.pose(dict(STAND, x=BX - 1.98, y=3.2, yaw=.35, face='sad' if n % 2 else 'soft')); lamp_at((BX - 1.7, 2.75, 2.5), 34, '#FFD27A', .2); word('FRIEND', J, 'friend', 1., a=.45 if n % 2 else .8, h=.34, up=.56, light=6); cam((BX + .20, -4.6 + .3 * u / d, 2.15), (BX - .06, 1., 1.52), 54, key=.35, rim=.2); return dict(glow=.8, rainwin=1)
@shot('s14', MK['mira'][0] - .14)
def s14(T, u, d):                                   # she wakes up
    room(1., lamp=0.); crosses(9); o = T - MK['mira'][0]; talk = 0 < o < 2.75; bed(T, ('talk' if int(T * 8) % 2 else 'smile') if talk else 'smile', dict(ln=-.18, hp=.0, hy=-.35 + .05 * math.sin(T * 4), hr=.10 * math.sin(T * 2.4), ra=(.9, -.2, .9, 0) if o > .9 else (.45, -.1, .75, 0))); chair('soft' if o < 1.5 else 'wide' if o < 2.0 else 'upsmile', ln=.20, hp=.0 if o < 1.9 else .15, ra=(1.0, -.2, .7, 0)); f = o > 1.95; word('FRIEND', J, 'friend', 1., a=1. if not f else (.25 if int(T * 16) % 2 else 1.), h=.36, up=.56, light=8); cam((BX + .10 + .1 * u / d, -4.1 + .35 * u / d, 1.98), (BX - .10, 1., 1.62), 49, key=.4, rim=.2); return dict(day=1, glow=.8)
@shot('s15', at('and it changed') - .12)
def s15(T, u, d):                                   # GOOD FRIEND. and he is happy about it
    room(1., lamp=0.); g = at('good friend', 1) - (T - u) - .03; J.pose(dict(STAND, **SIT) | dict(x=BX - .98, y=.55, yaw=.30, ln=.05, hp=.24, face='wide' if u < g - .3 else 'upsmile' if u < g + .35 else 'grin', la=mix((.5, .1, .8, 0), (1.5, -.1, 1.6, 0), ease(ramp(u, g, g + .2))), ra=mix((.5, .1, .8, 0), (1.5, -.1, 1.6, 0), ease(ramp(u, g, g + .2))), hr=.06 * math.sin(T * 9) * (u > g)))
    word('FRIEND' if u < g else 'GOOD FRIEND', J, 'friend', 1 + .10 * math.sin(T * 60) if u < g else pop(u, g, .22), a=(.25 if int(T * 18) % 3 == 0 else 1.) if u < g else 1., h=.36 if u < g else .37, up=.60, light=18); u > g and sparks((BX - .98, .45, 2.35), u - g, 22, 4, 3.2, mat('gsp', '#CFE4FF', emis=3., ecol='#9FC4FF'), .5); cam((BX - .90, -2.95 + .3 * ease(ramp(u, g, d)), 1.68), (BX - .95, .5, 1.86), 44, shake(u, g, .03, 8), key=.6, rim=.3); return dict(day=1, glow=.9)
@shot('s16', at('i was so happy') - .10, two=False)
def s16(T, u, d):                                   # all the way home
    mood('sunset'); j0 = at('all the way') - (T - u); w = u * 15.5; y = 4.2 - 2.35 * u; k = clamp((u - j0) / .62); air = math.sin(k * PI) * (0 < k < 1); J.pose(dict(STAND, x=.12 * math.sin(u * 2), y=y, face='grin', ln=.18) | walk(w, .95) | (dict(ra=(2.9, .35, .2, 0), la=(2.9, .35, .2, 0), rl=(.9, .2, 1.5), ll=(-.6, .2, 1.4), z=.95 * air) if 0 < k < 1 else dict(ra=(2.7 + .2 * math.sin(w), .4, .3, 0), la=(2.7 - .2 * math.sin(w), .4, .3, 0)) if k >= 1 else {})); word('GOOD FRIEND', J, 'friend', 1 + .08 * math.sin(w), h=.40, up=.62, rot=.09 * math.sin(w * .5), light=12); NO.pose(dict(STAND, x=-1.35, y=5.8, yaw=.2, hy=.2, face='soft')); puffs((.12 * math.sin(j0 * 2), 4.2 - 2.35 * j0, 0), u - j0, 8, 3, .8, .5); cam((.0, -5.4, 1.15), (0, 0, 1.75), 48, key=.4, rim=.8); return dict(day=1, warm=1)
@shot('s17', at('then one day') - .14)
def s17(T, u, d):                                   # flowers behind his back
    mood('sunset'); g0 = at('a new guy') - (T - u) - .15; J.pose(dict(STAND, x=-.52, y=-2.45, yaw=PI - .32, ra=(-.62, -.35, .75, 0), la=(-.1, .1, .3, 0), hy=-.10, cr=br(T), face='smile')); put('flow', TR(hold(J, 'r') + Vector((.02, -.16, .10))) @ RX(.25)); word('GOOD FRIEND', J, 'friend', 1., h=.30, up=.52, light=8); MI.pose(dict(STAND, x=.12, y=1.2, yaw=mix(.10, .75, ease(ramp(u, g0 + .7, g0 + 1.0))), face='calm' if u < g0 + .8 else 'wide', ra=(.7, -.4, 1.5, 0), la=(.7, -.4, 1.5, 0))); k = ramp(u, g0, g0 + 1.55); GU.pose(dict(STAND, x=mix(2.5, 1.02, EZ['out'](k)), y=1.15, yaw=mix(-1.45, -.95, k), face='smirk') | (walk(u * 8, .5 * (1 - k)) if k < 1 else {})); NO.pose(dict(STAND, x=-.75, y=9., face='soft')); cam((.12, -5.6, 1.85), (.16, 0, 1.55), 42, key=.35, rim=.6); return dict(day=1, warm=1)
@shot('s18', MK['hi'][0] - .20)
def s18(T, u, d):                                   # hi.
    mood('sunset'); o = T - MK['hi'][0]; GU.pose(dict(STAND, x=0, y=0, yaw=-.18, face='smirk' if o < 0 else 'talk' if o < .32 else 'smirk', ra=mix((.2, .1, .4, 0), (1.05, .05, 2.05, .25 * math.sin(T * 26)), EZ['out'](ramp(u, .02, .2))), hr=-.10, hp=.05)); cam((-.14, -3.6 + .25 * u, 2.05), (-.14, 0, 2.06), 42, key=.6, rim=1.2); return dict(day=1, warm=1)
LV = MK['hi'][1] + .06
@shot('s19', LV, two=False)
def s19(T, u, d):                                   # LOVE. one word was enough
    mood('sunset'); q = math.exp(-u * 3.2); MI.pose(dict(STAND, x=-.60, y=-.4, yaw=.72, face='heart', hp=.14, z=.07 * abs(math.sin(u * 8)), ra=(1.0, -.45, 1.9, 0), la=(1.0, -.45, 1.9, 0), hr=.08 * math.sin(u * 6))); GU.pose(dict(STAND, x=.62, y=-.4, yaw=-.66, face='smirk' if u < 1.1 else 'grin', ra=(.3, .1, .5, 0), la=(.3, .1, .5, 0), hp=.02)); word('LOVE', GU, 'love', slam(u, 0, .20) * (1 + .07 * abs(math.sin(u * 7.75))), h=.74, up=.78, o=(-.44, -.2, 0), light=150); m = mat('hrt', '#FF3C70', .4, emis=1.6, ecol='#FF2E66')
    for i in range(16): rg = np.random.default_rng(i); t = (u * .9 + i / 16) % 1.; a = rg.uniform(0, 6.28); r = .5 + 1.3 * t; fx(sph('ht', .055 * (1 - t) + .008, m, None, (.2 + math.cos(a) * r, -.2 + .4 * rg.uniform(-1, 1), 2.55 + math.sin(a) * r * .8 + .3 * t)))
    sparks((.3, -.5, 2.9), u, 36, 7, 7., m, .7); cam((0, -5.3 + .55 * EZ['out'](u / .5), 1.85), (0, 0, 2.06), 46, shake(u, 0, .16, 4.), key=.5, rim=.7); return dict(day=1, warm=1, hit=q, flash=max(0, 1 - u / .16), fcol='p', glow=1.2, lines=.5 * max(0, 1 - u / .5))
@shot('s20', at("that's it") - .14)
def s20(T, u, d):                                   # that's all he said
    k = ease(ramp(u, .8, 2.3)); mood('sunset', 'grey', k); g = at("that's all") - (T - u) + .1; J.pose(dict(STAND, x=0, y=0, yaw=.10, face='wide' if u < .75 else 'sad' if u < 1.9 else 'tear', hp=-.10 * k, cr=.04 * k + br(T), la=(.50, -.40, 1.10, 0), ra=(.50, -.40, 1.10, 0))); a, b = hold(J, 'l'), hold(J, 'r'); put('flow', TR((a + b) / 2 + Vector((0, -.16, -.02 - .05 * k))) @ RX(.30 + .3 * k)); word('GOOD FRIEND' if u < g else 'FRIEND', J, 'friend', 1. if u < g else 1 + .3 * math.exp(-(u - g) * 9), h=.36, up=.60, light=9); NO.pose(dict(STAND, x=1.0, y=5.2, yaw=-.1, face='sad')); drips((0, 0, 2.05), T, int(12 * k)); cam((0, -4.05 + .85 * u / d, 1.80), (0, 0, 1.82), 43, key=.55, rim=.5); return dict(day=1, warm=1 - k, rain=k * .9)
@shot('s21', at('i did everything') - .10)
def s21(T, u, d): return dict(reuse=1)              # built in post from pictures that already exist
@shot('s22', at('and he said') - .10)
def s22(T, u, d):                                   # and he said hi
    mood('rain'); w = T * 5; MI.pose(dict(STAND, x=-.42, y=-.6, yaw=.45, hy=.25, face='heart', hr=.16, ra=(.9, -.5, 1.9, 0), la=(.9, -.3, 1.2, 0), z=.02 * abs(math.sin(w)))); GU.pose(dict(STAND, x=.62, y=-.6, yaw=-.35, hy=-.20, face='grin') | dict(la=(.62, .02, 1.35, 0))); umb('umb', hold(GU, 'l'), (-.42, 0, 1.), 1.50); ripples(T, (0, -1)); word('LOVE', GU, 'love', 1 + .05 * math.sin(T * 7), h=.44, up=.44, o=(-.30, -.9, .22), light=60); cam((0, -4.6 + .35 * u / d, 1.75), (.02, 0, 1.92), 45, key=.6, rim=.9); return dict(RAIN)
@shot('s23', ate('and he said hi') + .16)
def s23(T, u, d):                                   # they leave
    mood('rain'); w = T * 6.; y = 1.6 + 1.05 * u; MI.pose(dict(STAND, x=.02, y=y, yaw=PI + .12, hy=.35, hr=-.15, face='smile') | walk(w, .42)); GU.pose(dict(STAND, x=.98, y=y, yaw=PI - .05, face='smile') | walk(w + .3, .42) | dict(la=(.62, .02, 1.35, 0))); umb('umb', hold(GU, 'l'), (.0, 0, 1.), 1.42); J.pose(dict(STAND, x=-.62, y=-2.2, yaw=PI - .22, cr=.05 + br(T), ln=.12, hp=-.12, la=(.02, .08, .1, 0), ra=(.02, .08, .1, 0))); put('flow', TR(hold(J, 'l') + Vector((0, 0, -.18))) @ RX(PI * .93)); petals((-.4, -2.4, .7), u + .3, 9, 2, 0.); drips((-.62, -2.2, 2.05), T, 16); ripples(T, (0, -.5), 22, 2.6, 4.); word('LOVE', GU, 'love', 1 + .05 * math.sin(T * 7), h=.52, up=.62, o=(-.40, -1.1, .28), light=70); cam((.06, -5.6, 2.0), (.14, 0, 1.62), 44, key=.35, rim=.9); return dict(RAIN)
@shot('s24', ate('and he said hi') + 2.45)
def s24(T, u, d):                                   # and he does not
    mood('rain'); J.pose(dict(STAND, x=0, y=0, yaw=.14, face='tear' if u < .7 else 'cry', hp=-.10 - .10 * u / d, hr=.05, cr=.03 + .012 * math.sin(T * 11), ln=.10)); drips((0, 0, 2.05), T, 20); ripples(T, (0, 2)); petals((.2, -.5, 2.6), u + .5, 6, 11, 0.); cam((-.02, -3.0 + .55 * u / d, 1.80), (0, 0, 1.70), 38, key=.55, rim=1.); return dict(RAIN)
def bath(T, gl=1.): inside(); put('bath', TR(MX, 0, 0)); VANL.hide_render = BACKL.hide_render = False; f = gl * (1 - .12 * (math.sin(T * 31) > .93)); VANL.data.energy = 290 * f; BACKL.data.energy = 60; setem(MATS['vlg'], 5. * f)
def refl(T, f, **kw): J.pose(dict(STAND, x=MX - .02, y=-.42, yaw=PI, face=f, cr=.02 + br(T), ln=.16, hp=-.02, ra=(.62, .20, .35, 0), la=(.62, .20, .35, 0)) | kw)
@shot('s25', at('that night') - .16)
def s25(T, u, d):                                   # what am I to me?
    bath(T); refl(T, 'sad' if u < 1.3 else 'upsad', hp=-.12 if u < 1.3 else .02); cam((MX + .86, -3.0 + .35 * u / d, 1.98), (MX - .02, MY, 1.86), 47, key=0., rim=0.); return dict(glow=.8, cold=1)
@shot('s26', ate('what i am to me') + .12)
def s26(T, u, d):                                   # NOT ENOUGH
    bath(T); n = int(clamp((u - .45) / .13, 0, 10)); t = 'NOT ENOUGH'; refl(T, 'upsad' if u < .5 else 'sad' if u < 1.9 else 'tear', hp=.05 if u < 1.8 else -.10); n and word(t[:n], J, 'none', 1., h=.27, up=.52, mirror=MY, light=16); cam((MX, -1.75 + .35 * u / d, 2.02), (MX - .02, MY + .9, 1.98), 46, key=0., rim=0.)
    for o in J.parts: o.visible_camera = False                        # through his own eyes: only the one in the mirror
    return dict(glow=.8, cold=1, full=t)
BENCH = (-.05, -.3)
def sad_bench(T, nf='sad', jd=None, nd=None): mood('rain'); put('bench', TR(BENCH[0], BENCH[1], 0)); J.pose(dict(STAND, **SIT) | dict(x=BENCH[0], y=BENCH[1] - .16, yaw=0., ln=.50, hp=-.42, face='sad', ra=(.75, -.10, .95, 0), la=(.75, -.10, .95, 0), cr=br(T)) | (jd or {})); NO.pose(dict(STAND, x=.42, y=1.45, yaw=-.10, face=nf, cr=br(T + 1)) | (nd or {})); drips(J.at('head', (0, 0, .45)), T, 16); ripples(T, (0, -1.6), 20)
@shot('s26r', at('but someone was') - .12)
def s26r(T, u, d): return dict(reuse=2)             # everything rewinds: built in post from pictures that already exist
def stood_up(T, u, d, talk0, talk1, go): return 'sad' if u < 0 else ('plead' if int((T - talk0) * 7) % 2 == 0 else 'soft') if talk0 < T < talk1 else 'soft' if T < go else 'sad'
@shot('fa', at('there for me') - .06)
def fa(T, u, d):                                    # after every walk: "walk home with me?"
    mood('night'); t0, t1 = MK['n1']; go = t1 - .30; g = ease(ramp(T, go, go + .75)); wv = ease(ramp(u, .0, .2)) * (1 - ease(ramp(T, t0 - .1, t0 + .3))); st = ease(ramp(u, .15, max(.5, t0 - (T - u) + .15)))
    J.pose(dict(STAND, x=mix(.38, 2.5, g), y=-.7, yaw=mix(.55, 1.45, ease(ramp(T, go - .1, go + .25))), hy=.25 * (1 - g), face='smile' if T < t1 - .2 else 'soft', cr=br(T)) | (walk(T * 9, .5) if g > .02 else dict(la=mix((.1, .1, .3, 0), (2.5, .30, .75, .16 * math.sin(u * 15)), wv)))); MI.pose(dict(STAND, x=1.02 + .5 * u, y=-2.6 - .9 * u, yaw=.55, hy=.1) | walk(T * 7.2, .42)) if u < 1.3 else None
    nx = mix(-1.55, -.62, st); NO.pose(dict(STAND, x=nx, y=-.55, yaw=.80, face=stood_up(T, u, d, t0, t1, go), hp=.04 - .22 * ramp(T, go + .2, go + .7), ra=mix((.1, .1, .3, 0), (1.25, -.05, .35, 0), ease(ramp(T, t0 + .2, t0 + .5)) * (1 - ease(ramp(T, go + .25, go + .7)))), cr=br(T)) | (walk(T * 8, .4) if st < .98 else {})); word('???', J, 'q', pop(u, t0 - (T - u) - .1), a=1 - ramp(T, go + .35, go + .7), h=.38, up=.58, o=(-.05, -.1, 0), light=22); cam((0, -5.4, 1.62), (0, 0, 1.66), 46, key=.55, rim=.9); return dict(glow=.95)
@shot('fb', MK['n2'][0] - .42)
def fb(T, u, d):                                    # after the coat: "take mine, you're freezing"
    mood('rain'); t0, t1 = MK['n2']; go = t1 - .22; g = ease(ramp(T, go, go + .75)); sh = .03 * math.sin(T * 47) * (1 - g); st = ease(ramp(u, -.1, .4)); J.pose(dict(STAND, x=mix(.40, 2.5, g) + sh, y=-.8, yaw=mix(.60, 1.45, ease(ramp(T, go - .1, go + .25))), hy=.22 * (1 - g), hp=-.04, face='sadsmile', cr=.05, ln=.08) | COLD | ({k_: v_ for k_, v_ in walk(T * 9, .5, False).items()} if g > .02 else {}))
    NO.pose(dict(STAND, x=mix(-1.3, -.62, st), y=-.6, yaw=.85, face=stood_up(T, u, d, t0, t1, go), hp=.05 - .22 * ramp(T, go + .2, go + .7), la=mix((.75, .0, 1.2, 0), (1.12, -.05, .62, 0), ease(ramp(u, .1, .5))), ra=(.1, .1, .3, 0), cr=br(T))); umb('umy', hold(NO, 'l'), (mix(.05, .34, ease(ramp(u, .1, .5))), .02, 1.), 1.34); ripples(T, (0, -1)); drips((J.root.matrix_basis @ Vector((0, 0, 2.05))), T, 14) if g < .5 else None; word('???', J, 'q', 1., a=1 - ramp(T, go + .35, go + .7), h=.38, up=.62, o=(.02, -.35, .02), light=22); cam((0, -5.5, 1.64), (0, 0, 1.72), 48, key=.55, rim=.9); return dict(RAIN)
@shot('fc', MK['n3'][0] - .42)
def fc(T, u, d):                                    # nine nights: "i brought you soup"
    room(0., lamp=1.); crosses(6); t0, t1 = MK['n3']; bed(T, 'sleep'); chair('soft', ln=.30, ra=(1.2, -.1, .5, 0), hy=.35); SKYP.hide_render = False; st = ease(ramp(u, -.1, .4)); NO.pose(dict(STAND, x=BX + mix(-2.55, -1.92, st), y=.75, yaw=mix(1.2, .62, st), face=stood_up(T, u, d, t0, t1, t1 + .12), hp=.02 - .25 * ramp(T, t1 + .25, t1 + .6), ra=(.95, -.28, .80, 0), la=(.95, -.28, .80, 0), cr=br(T)) | (walk(T * 8, .3, False) if st < .98 else {})); a, b = hold(NO, 'l'), hold(NO, 'r'); q = (a + b) / 2 + Vector((.03, -.10, .02)); put('soup', TR(q))
    m = mat('steam', '#FFFFFF', 1., emis=.25, ecol='#FFF2E0')
    for i in range(5): v = (T * .7 + i / 5) % 1.; fx(sph('st', .026 * (1 - v) + .004, m, None, (q.x + .05 * math.sin(v * 7 + i * 2), q.y, q.z + .17 + .34 * v)))
    lamp_at((BX - 1.6, -1.0, 2.7), 60, '#FFC890', .5); word('???', J, 'q', 1., a=1 - ramp(T, t1 + .25, t1 + .6), h=.32, up=.52, light=16); cam((BX - .70, -4.25, 2.0), (BX - .90, 1., 1.50), 54, key=.4, rim=.2); return dict(glow=.85)
@shot('ra', at('to nora', 1) - .16)
def ra(T, u, d):                                    # she looks at him, and the ??? turns into the word
    b = at('was everything') - (T - u) + .16; q = math.exp(-max(0, u - b) * 4.) * (u > b); lk = ease(ramp(u, .05, .5)); sad_bench(T, 'sad' if u < .25 else 'soft' if u < b + .5 else 'sadsmile', nd=dict(x=.62, y=1.02, yaw=-.30, hp=mix(-.25, -.02, lk), hy=mix(.35, -.15, lk), ra=(.62, -.45, 1.7, 0), la=(.62, -.45, 1.7, 0)))
    word('???' if u < b else 'EVERYTHING', J, 'q' if u < b else 'every', 1 + .05 * math.sin(T * 5) if u < b else slam(u, b, .20), a=lk if u < b else 1., h=.40 if u < b else .40, up=.86, o=(.06, .25, .30), light=40 if u < b else 95); lamp_at((.55, .45, 2.4), 16 + 24 * (u > b), '#FFC45A', .3)
    if u > b: sparks((.02, -.2, 2.75), u - b, 34, 11, 4.4, mat('esp', '#FFE08A', emis=4., ecol='#FFC030'), .9)
    cam((.10, -3.95 + .40 * ease(u / d), 1.74), (.10, 0, 1.78), 43, shake(u, b, .07, 6.), key=.5, rim=.9); return dict(RAIN, hit=q * .7, flash=max(0, 1 - (u - b) / .12) * .5 if u >= b else 0)
@shot('s30', at('and i never even') - .14)
def s30(T, u, d):                                   # he looks up, the wrong way
    k = ease(ramp(u, .75, 1.35)); b = ease(ramp(u, .55, 1.0)); sad_bench(T, 'sad', jd=dict(face='sad' if u < .8 else 'wide', hp=mix(-.42, .04, k), ln=mix(.50, .14, k)), nd=dict(x=mix(.64, .84, b), y=mix(1.02, 1.5, b), yaw=-.25, ra=mix((1.25, -.10, .30, 0), (.1, .1, .3, 0), b), hp=-.15 * b)); word('EVERYTHING', J, 'every', 1., a=1 - .35 * ramp(u, 1.3, d), h=.38, up=.80, o=(0, .2, .12), light=50); cam((0, -4.7 + .25 * u / d, 1.62), (0, 0, 1.62), 45, key=.5, rim=.9); return dict(RAIN)
@shot('s31', at("because it's") - .14)
def s31(T, u, d):                                   # she is out there without an umbrella
    mood('rain'); MI.pose(dict(STAND, x=.05, y=1.2, yaw=.20, face='sad', cr=.04 + .008 * math.sin(T * 30), hp=-.12, hy=.25 * math.sin(u * 2.2)) | COLD); drips((.05, 1.2, 2.05), T, 18); ripples(T, (0, -.5), 22, 2.4, 3.4); cam((-.1, -4.3 + .3 * u / d, 1.60), (.05, 0, 1.45), 44, key=.5, rim=.9); return dict(RAIN)
@shot('s32', at('and i gave') - .10, two=False)
def s32(T, u, d):                                   # so he goes. back to the first picture
    mood('rain'); tq = T - TOTAL; k = ease(ramp(u, .1, d - .75)); w = EZ['out'](ramp(tq, -.62, 0.)); x = mix(-2.6, JP[0], k); st = walk(u * 8.5, .5 * (1 - ramp(tq, -.95, -.7)), False) if k < 1 else {}; up = mix(-.10, .30 + .17, w); la = mix((.62, .05, 1.35, 0), (1.02, -.05, .78, 0), w)
    tableau(tq, 'sad' if tq < -1.1 else 'sadsmile' if tq < -.3 else 'soft', 'sad' if tq < -.55 else 'wide' if tq < -.3 else 'smile', up, jd=dict(st, x=x, la=la, yaw=mix(1.35, .86, ramp(tq, -.9, -.4))), md=mix_md(ramp(tq, -.6, -.2))); word('EVERYTHING', J, 'every', 1., a=.8 * (1 - ramp(u, .35, .9)), h=.34, up=.66, o=(.3, 0, .2), light=20); camt(0.); return dict(RAIN, sub=1)
def mix_md(k): return dict(ra=mix(COLD['ra'], (.75, -.35, 1.5, 0), k), la=mix(COLD['la'], (.75, -.35, 1.5, 0), k), hp=mix(-.10, .10, k), cr=.05 * (1 - k) + .02)
SH.sort(key=lambda s: s['t0'])
for i, s in enumerate(SH): s['t1'] = SH[i + 1]['t0'] if i + 1 < len(SH) else TOTAL
BYN = {s['name']: s for s in SH}
def reuse():
    """'I did everything': frame -> (frame it is cut from, zoom)"""
    s = BYN['s21']; f0, f1 = round(s['t0'] * FPS), round(s['t1'] * FPS); L = [('s11a', .30), ('s11b', .25), ('s12', 1.0), ('s13', 1.2), ('s11c', .30), ('s16', .9)]; n = f1 - f0; m = {}
    for f in range(f0, f1): i = min(len(L) - 1, (f - f0) * len(L) // n); q = (f - f0) - -(-i * n // len(L)); m[f] = (round(BYN[L[i][0]]['t0'] * FPS) + round(L[i][1] * FPS) + q, i, q)
    return m
ALLG = [o for r, P_ in G.values() for o in P_] + [o for q in G_X for o in q] + [SKYP, WINL, BEDL, CEIL, VANL, BACKL]
def state(T):
    s = [x for x in SH if x['t0'] <= T + 1e-6][-1]; u = T - s['t0']; clear_fx(); NL[0] = 0; LB.clear()
    for l in POOL: l.hide_render = True; l.data.energy = 0
    for c in CAST: c.show(False)
    for o in J.parts: o.visible_camera = True
    for o in ALLG: o.hide_render = True
    for q in SIDE.values():
        for o in q: o.hide_render = False
    for o in BULBS: o.hide_render = False
    p = s['f'](T, u, s['t1'] - s['t0']); return s, dict(p, shot=s['name'], u=round(u, 4), T=round(T, 4))
def shoot(T, path):
    s, p = state(T); bpy.context.view_layer.update(); tn = 2 * math.tan(CAM.data.angle / 2); p['labels'] = []
    for l in LB: x, y, z = scr(l['p']); z > .1 and p['labels'].append(dict(t=l['t'], kind=l['kind'], k=round(l['k'], 3), a=round(l['a'], 3), rot=round(l['rot'], 3), x=x, y=y, h=round(l['h'] / (z * tn), 4)))
    SC.render.filepath = path; bpy.ops.render.render(write_still=True); return p
OLD = {a: (round(float(b) * FPS), round((float(b) + float(c)) * FPS)) for a, b, c in __import__('re').findall(r'^(s\w+) ([\d.]+) ([\d.]+)', open(HERE + '/../friend/shots.txt').read(), __import__('re').M)}
NEW = ('s05n', 'fa', 'fb', 'fc', 'ra')
def mapping():
    """film frame -> frame of the first version it is taken from (../friend/fr)"""
    m = {}
    for s in SH:
        if s['name'] in NEW or s['name'] in ('s21', 's26r'): continue
        f0, f1 = round(s['t0'] * FPS), round(s['t1'] * FPS); a, b = OLD[s['name']]
        for f in range(f0, f1): m[f] = max(a, b - (f1 - f)) if s['name'] == 's32' else min(b - 1, a + f - f0)
        if abs((f1 - f0) - (b - a)) > 1: print('length', s['name'], (b - a), '->', f1 - f0)
    return m
def rewind():
    """'but someone was always': the film runs backwards, faster and faster"""
    s = BYN['s26r']; f0, f1 = round(s['t0'] * FPS), round(s['t1'] * FPS); L = [('s24', 1.6), ('s22', .8), ('s20', .5), ('s16', 1.6), ('s15', 1.8), ('s13', 2.2), ('s12', 1.2), ('s11c', .6), ('s11b', .3), ('s11a', .4)]; n = f1 - f0; m = {}
    for f in range(f0, f1): x = (f - f0) / n * len(L); i = min(len(L) - 1, int(x)); q = f - f0; m[f] = (max(round(BYN[L[i][0]]['t0'] * FPS), round((BYN[L[i][0]]['t0'] + L[i][1]) * FPS) - 3 * int((x - i) * n / len(L))), -1, q)
    return m
def frames():
    out = []
    for f in range(int(round(TOTAL * FPS))):
        s = [x for x in SH if x['t0'] <= f / FPS + 1e-6][-1]
        if s['name'] not in NEW or s['two'] and (f - round(s['t0'] * FPS)) % 2: continue
        out.append((f, s['name']))
    return out
if __name__ == '__main__':
    A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    if A[0] == 'shots': [print(s['name'], round(s['t0'], 2), round(s['t1'] - s['t0'], 2), '' if s['two'] else 'ones') for s in SH]; print('total', TOTAL, 'drawn', len(frames())); json.dump({str(k): v for k, v in (reuse() | rewind()).items()}, open(HERE + '/reuse.json', 'w')); json.dump({str(k): v for k, v in mapping().items()}, open(HERE + '/map.json', 'w'))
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
