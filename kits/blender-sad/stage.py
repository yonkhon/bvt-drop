"""THE STAGE: everything the high quality (Blender) stories share.  A film is a small file: `from stage import *`, its cast, its @shot functions, `main(globals())`.
Places: the lamp street (x=0), room (BX=60), bath (MX=100), home (HX=140), the park on the hill (PX=300, four seasons), inside the freezer (FX=340).  See GUIDE.md."""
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
J = Av('jake', shirt, JEAN, 'classic', '#5A3622')                                                    # Jake is always here; the film adds the others with person()
def person(who, top, pants=None, hair='short', hcol='#5A3622', skin='#EFBE96', shoe='#F2F2F2', dress=None, short_sleeves=False, size=1., tone=None):
    """a new character in one line.  who = its name in cfg.WHO (face).  top = colour or (colour, stripe colour, stripes).  dress = (skirt colour, length .34-.60, width .48-.60) (bare legs unless pants is given)
    hair: classic short messy bob long long2 bun pony pig beanie cap_hat (one sculpted piece, hcol = colour)"""
    sk = SKM(skin); t = band(*top) if isinstance(top, tuple) else plain(top); pt = pant(pants) if pants else sk if dress else pant('#3A4A6E')
    a = Av(who, t, pt, hair, hcol, skin=sk, shoe=mat('sho' + shoe, shoe, .4), size=size, sleeve=short(t, sk) if short_sleeves else t, skirt=dress)
    if hair == 'long': a.parts.append(box('hback', (.58, .17, .76), MATS['hair' + hcol], a.head, (0, .275, .09), .08))
    return a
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
for r, P_ in G.values():
    if r.name in ('room', 'bath', 'home'): r.matrix_basis = TR({'room': BX, 'bath': MX, 'home': HX}[r.name], 0, 0)
G['room'] = (G['room'][0], [o for o in G['room'][1]])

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
LB = []; LCOL = dict(fnum='#FFFFFF', q='#FFC53A', friend='#9FC4FF', love='#FF4C7E', every='#FFC53A', baby='#FF9CC4', food='#FFB04A', plain='#E8F0FF', none='#8FA0C0')
def word(t, av, kind='friend', k=1., a=1., h=.40, up=.62, o=(0, -.12, 0), light=14, rot=0., mirror=None):
    """the word t over av's head; k = pop scale (1 = rest), a = how visible"""
    if a <= .01 or k <= .02: return
    p = av.root.matrix_basis @ av.hips.matrix_basis @ av.tor.matrix_basis @ av.head.matrix_basis @ Vector((0, 0, .30)); S_ = av.root.matrix_basis.to_scale()[0]; p = p + Vector((o[0], o[1], o[2] + up * S_))
    if mirror is not None: p.y = 2 * mirror - p.y
    LB.append(dict(t=t, p=p, kind=kind, k=k, a=a, h=h, rot=rot)); light and lamp_at(p + Vector((0, -.25 if mirror is None else .3, .05)), light * a * min(k, 1.3), LCOL[kind], .25)
def slam(u, u0, d=.22): x = (u - u0) / d; return 0. if x < 0 else 1 + 1.6 * (1 - EZ['out'](x)) if x < 1 else 1 + .05 * math.sin((u - u0) * 3)
def pop(u, u0, d=.2): x = (u - u0) / d; return 0. if x < 0 else max(.03, EZ['back'](x)) if x < 1 else 1.
# ================================================================ the shots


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

def bath(T, gl=1.): inside(); put('bath', TR(MX, 0, 0)); VANL.hide_render = BACKL.hide_render = False; f = gl * (1 - .12 * (math.sin(T * 31) > .93)); VANL.data.energy = 290 * f; BACKL.data.energy = 60; setem(MATS['vlg'], 5. * f)
def refl(T, f, **kw): J.pose(dict(STAND, x=MX - .02, y=-.42, yaw=PI, face=f, cr=.02 + br(T), ln=.16, hp=-.02, ra=(.62, .20, .35, 0), la=(.62, .20, .35, 0)) | kw)

def bed(av, **kw): av.pose(dict(STAND, x=BX + .75, y=1.10, z=.10, yaw=0., ln=-.42, rl=(1.42, .05, .05), ll=(1.42, .05, .05), hp=-.18) | kw)
def chair(av, **kw): av.pose(dict(STAND, **SIT) | dict(x=BX - .98, y=.55, yaw=.95, hy=.25) | kw)
# ================================================================ for the shots
J_DEFAULT = J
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
def mixp(a, b, k): return {q: mix(a.get(q, STAND.get(q, b[q])), b[q], k) if q != 'face' else b[q] for q in b}
def cart(x=.35, y=1.35):
    put('cart', TR(x, y, 0))
    for o in CARTTX: o.hide_render = False
def cartp(x, y, z=1.17): return Vector((x, y, z))
def fries(av, k='l', drop=(0, 0, .02)): p = hold(av, k) + fwd(av, .10) + Vector(drop); put('fries', TR(p)); return p
def bench_cam(z=0., x=0.): pcam((x + .05, -5.0 + z, 1.55), (x + .02, 0, 1.52), 44, key=.5, rim=.5)
def fdoor(a): put('fdoor', TR(FX - .82, -.24, .46) @ RZ(-a))
def freezer(a, on=1., day=0., kit=1.): put('freezer', TR(FX, 0, 0)); fdoor(a); inside(.02); FRL.hide_render = on < .02; FRL.data.energy = 26 * on; KIL.hide_render = False; KIL.data.energy = 60 * kit * ramp(a, .05, .8) + .01; w = MATS['kwin']; w.node_tree.nodes[w['_b']].inputs['Emission Color'].default_value = tuple(x + (y - x) * day for x, y in zip(hexc('#101A40'), hexc('#A8D8FF'))); w.node_tree.nodes[w['_b']].inputs['Emission Strength'].default_value = .5 + 1.3 * day; FBL.hide_render = False; FBL.data.energy = .8 * on + .25
def fcam(sh=(0, 0, 0), z=0.): cam((FX + .02, 1.02, .50), (FX, -1., .44), 62 - z, sh, key=0., rim=0.)
def peek(x=0., y=-.98, z=-1.17, av=None, **k): (av or J).pose(dict(STAND, x=FX + x, y=y, z=z, yaw=PI + .0) | k)
ALLG = []
def allg(): return [o for r, P_ in G.values() for o in P_] + [o for q in G_X for o in q] + CARTTX + [SKYP, WINL, BEDL, CEIL, VANL, BACKL] + [o for k in ('base', 'grass', 'litter', 'snow', 'lights', 'hearts') for o in PARK[k]] + [o for e, os_ in PARK['puff'] for o in os_] + PLL + [FRL, KIL, FBL]
def state(T):
    s = [x for x in SH if x['t0'] <= T + 1e-6][-1]; u = T - s['t0']; clear_fx(); NL[0] = 0; IC.clear(); LB.clear()
    for l in POOL: l.hide_render = True; l.data.energy = 0
    for c in ALLAV: c.show(False)
    for o in ALLG or ALLG.extend(allg()) or ALLG: o.hide_render = True
    for q in SIDE.values():
        for o in q: o.hide_render = False
    for o in BULBS: o.hide_render = False

    for o in J.parts: o.visible_camera = True
    KIL.data.color = hexc('#FFD9A0')[:3]; p = s['f'](T, u, s['t1'] - s['t0']); return s, dict(p, shot=s['name'], u=round(u, 4), T=round(T, 4))
def meta(T):
    s, p = state(T); bpy.context.view_layer.update(); tn = 2 * math.tan(CAM.data.angle / 2); p['labels'] = []; p['icons'] = []
    for l in LB: x, y, z = scr(l['p']); z > .1 and p['labels'].append(dict(t=l['t'], kind=l['kind'], k=round(l['k'], 3), a=round(l['a'], 3), rot=round(l['rot'], 3), x=x, y=y, h=round(l['h'] / (z * tn), 4)))
    for l in IC: x, y, z = scr(l['p']); z > .1 and p['icons'].append(dict(x=x, y=y, h=round(l['h'] / (z * tn), 4), lit=l['lit'], k=l['k'], a=l['a']))
    return p
def shoot(T, path): p = meta(T); SC.render.filepath = path; bpy.ops.render.render(write_still=True); return p

REUSED = {}                                                                                          # shot name -> [(other shot, seconds into it), ..]: made of pictures already drawn, as quick cuts
def frames():
    out = []
    for f in range(int(round(TOTAL * FPS))):
        s = [x for x in SH if x['t0'] <= f / FPS + 1e-6][-1]
        if s['name'] in REUSED or s['two'] and (f - round(s['t0'] * FPS)) % 2: continue
        out.append((f, s['name']))
    return out
def reuse():
    m = {}
    for nm, L in REUSED.items():
        s = BYN[nm]; f0, f1 = round(s['t0'] * FPS), round(s['t1'] * FPS); n = f1 - f0
        for f in range(f0, f1): x = (f - f0) / n * len(L); i = min(len(L) - 1, int(x)); q = max(0, f - f0 - math.ceil(i * n / len(L))); m[f] = (round((BYN[L[i][0]]['t0'] + L[i][1]) * FPS) + q, i, q, 1.08)
    return m
BYN = {}
def close():                                                                                          # after the last @shot
    for a_, b_ in zip(SH, SH[1:] + [dict(t0=TOTAL)]): a_['t1'] = b_['t0']; assert a_['t1'] > a_['t0'], (a_['name'], 'starts after the next shot')
    BYN.update({s['name']: s for s in SH})
def main(g=None):
    """shots | dry | still name:seconds,.. W SPP | render W SPP PART PARTS | rejson name name (refresh the icons, words and weather of drawn shots without drawing them again)"""
    close(); A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    if A[0] == 'shots': [print(s['name'], round(s['t0'], 2), round(s['t1'] - s['t0'], 2), '' if s['two'] else 'ones') for s in SH]; print('total', TOTAL, 'drawn', len(frames())); json.dump({str(k): v for k, v in reuse().items()}, open(HERE + '/reuse.json', 'w')); open(HERE + '/shots.txt', 'w').write(''.join('%s %.2f %.2f %s\n' % (s['name'], s['t0'], s['t1'] - s['t0'], '' if s['two'] else 'ones') for s in SH))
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
    if A[0] == 'rejson':
        SC.render.resolution_x, SC.render.resolution_y = 540, 960
        for f, nm in frames():
            if nm in A[1:] and os.path.exists(f'{HERE}/fr/{f:04d}.json'): json.dump(meta(f / FPS), open(f'{HERE}/fr/{f:04d}.json', 'w'))
