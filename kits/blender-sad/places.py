"""PLACES AND PROPS added by later films (`from places import *` after `from stage import *`).  Every run that builds a new place adds it here, short, with one line on how to use it.
Pattern: pick a free x (x=0 street, 60 room, 100 bath, 140 home, 300 park, 340 freezer, 380 rooftop, next free: 420, 460 ..), build everything inside ONE @group so it hides itself when it is not used,
then one function that switches it on: put(...), the light (mood + inside), the lamps.  Meshes: box(name, (w,d,h), mat, parent, (x,y,z), bevel, matrix), cyl(name, r, h, ..), sph(name, r, ..), lathe(name, [(r,z)..], ..).  mat(name, '#colour', roughness, metal, bump=, bscale=, emis=, ecol=)."""
from stage import *

# ---- rooftop above the city, x = 380: roof(sky, city, lights); people: stt(av, RX_ + x, y, yaw), y from -2.5 (near) to 1.6 (at the wall)
RX_ = 380.
@group('rooftop')
def _(r):
    fl = mat('rffl', '#7C7484', .85, bump=.6, bscale=12.); wl = mat('rfwl', '#A35F4C', .85, bump=.9, bscale=14.); tr = mat('rftr', '#D9D2C6', .7); ir = MATS['iron']; box('f', (12, 9, .2), fl, r, (0, -1.5, -.1), 0)
    box('w', (12, .30, .80), wl, r, (0, 2.2, .40), .03); box('wt', (12.2, .46, .12), tr, r, (0, 2.2, .85), .03); [box('w2', (.30, 9, .80), wl, r, (x, -1.5, .40), .03) for x in (-4.6, 4.6)]
    box('ac', (1.1, .8, .8), mat('acb', '#C9CED6', .5), r, (-2.4, 1.3, .40), .06); cyl('acf', .28, .06, ir, r, (-2.4, .88, .42), .01, RX(PI / 2)); [cyl('tl', .05, 1.5, ir, r, (2.9 + sx * .55, 1.0 + sy * .5, .75), .01) for sx in (-1, 1) for sy in (-1, 1)]; cyl('tk', .85, 1.5, mat('tank', '#8A5A3A', .8, bump=.6, bscale=20.), r, (2.9, 1.0, 2.25), .03, None, 24); lathe('tr', [(.001, .75), (.98, .0), (.98, -.06), (.001, -.06)], tr, r, (2.9, 1.0, 3.05), 24)
    [cyl('po', .045, 2.9, ir, r, (x, 2.1, 1.45), .01) for x in (-1.9, 1.9)]; [sph('bu', .06, MATS['pbulb'], r, (-1.9 + .38 * i, 2.1 - .1, 2.75 - .42 * 4 * (i / 10) * (1 - i / 10))) for i in range(1, 10)]; rg = np.random.default_rng(4)
    for row, (y, h0, h1, k) in enumerate(((16, 3, 9, 12), (26, 7, 15, 13), (38, 11, 23, 13))): [box('bd', (w, w * .8, h), CM[row], r, ((i - k / 2 + .5) * 3.6 * (1 + .1 * row), y + rg.uniform(-1.5, 1.5), -7 + h / 2), 0) for i in range(k) for w, h in ((rg.uniform(2.6, 4.2), rg.uniform(h0, h1)),)]
def roof(sky='snight', city=1.4, lights=1.):
    mood(sky); inside(bg.inputs['Strength'].default_value); SUN.data.energy = MOODS[sky][2] * .8; [setattr(o, 'hide_render', not MOODS[sky][6]) for o in STARS]; [setem_(m, city) for m in CM]; put('rooftop', TR(RX_, 0, 0)); lamp_at((RX_ - .6, 1.6, 2.4), 90 * lights, '#FFB858', .3); lamp_at((RX_ + 1., -.6, 2.8), 45 * lights, '#FFB858', .3)

# ---- the upper and lower town: town2(x0, lit) puts it behind any place.  Lower town = crooked coloured houses stepping down a hill; upper town = white houses on tall poles above a sea of cloud
def _prism(nm, w, d, h, m, r, loc, R=None):                                                                      # a pitched roof
    x, y = w / 2, d / 2; me = bpy.data.meshes.new(nm); me.from_pydata([(-x, -y, 0), (x, -y, 0), (x, y, 0), (-x, y, 0), (0, -y, h), (0, y, h)], [], [(0, 1, 4), (2, 3, 5), (1, 2, 5, 4), (3, 0, 4, 5), (0, 3, 2, 1)]); return obj(nm, me, m, r, TR(*loc) @ (R or Matrix()))
CLOUDM = mat('cloud2', '#FFFFFF', 1., spec=0., emis=.10, ecol='#FFE6DC'); WIN2 = [mat(f'dw{i}', c, .4, emis=2.4, ecol=e) for i, (c, e) in enumerate((('#FFC870', '#FFAA48'), ('#FFE0A0', '#FFCB78')))]; WIN0 = mat('dw9', '#2A2E48', .2)
def _house(r, rg, x, y, z, w, h, wall, roof, white=False):
    d = w * .85; box('hb', (w, d, h), wall, r, (x, y, z + h / 2), .04, None, 2); q = w * rg.uniform(.42, .72); _prism('hr', w * 1.22, d * 1.16, q, roof, r, (x, y, z + h - .02)); s = w / 3
    for i in (-1, 0, 1):
        for j in range(max(1, int(h / 1.25))):
            if rg.uniform() < .22: continue
            on = rg.uniform() < .62; c = (x + i * s, y - d / 2 - .02, z + h - .62 - 1.2 * j); box('hw', (s * .46, .07, .62), WIN2[int(rg.uniform() < .4)] if on else WIN0, r, c, 0); box('hs', (s * .60, .16, .07), roof if white else MATS['trim2'], r, (c[0], c[1] - .03, c[2] - .36), 0)
    box('hc', (.34, .34, 1.1), MATS['brick2'], r, (x + w * .27, y + .1, z + h + q * .55), .03, None, 2)
def _cloud(r, rg, x, y, z, s, n=7):
    for i in range(n): a = rg.uniform(0, 6.28); k = rg.uniform(.45, 1.); sph('cl', s * k, CLOUDM, r, (x + s * 1.5 * math.cos(a) * rg.uniform(.2, 1.1), y + s * .7 * math.sin(a), z + s * .3 * rg.uniform(-.4, .9)), (1.25, 1., .62))
mat('trim2', '#EFE3CC', .7); mat('brick2', '#8C4A3C', .85, bump=.6, bscale=12.)
@group('town2')
def _(r):
    rg = np.random.default_rng(21); W2 = [mat(f'tw{i}', c, .85, bump=.25, bscale=10.) for i, c in enumerate(('#D2704E', '#E2A654', '#8E5E88', '#478E96', '#C65A74', '#7C9058', '#E2C09A'))]; R2 = [mat(f'tr{i}', c, .8, bump=.5, bscale=9.) for i, c in enumerate(('#6A3038', '#3C3A60', '#7A4630', '#2F4C5C'))]; WH = mat('wh2', '#F4EFE8', .7, bump=.1); RB = mat('rb2', '#7FB2CC', .6); PO = mat('po2', '#C9B79C', .8)
    for row, (y, z, k, w0) in enumerate(((8.5, -5.6, 8, 2.8), (13., -4.0, 10, 3.0), (18.5, -2.3, 12, 3.3), (24., -.9, 13, 3.6))):
        for i in range(k): x = (i - (k - 1) / 2) * w0 * 1.12 + rg.uniform(-.4, .4); w = w0 * rg.uniform(.78, 1.02); _house(r, rg, x, y + rg.uniform(-1., 1.), z, w, rg.uniform(3.4, 6.2), W2[int(rg.integers(7))], R2[int(rg.integers(4))])
    for i in range(16): x = rg.uniform(-14, 14); y = rg.uniform(7.5, 20); z = -4.6 + (y - 8) * .16; z += 3.0; cyl('lp', .05, 4.4, MATS['iron'], r, (x, y, z - 1.6), 0, None, 6); sph('lb', .15, WIN2[0], r, (x, y, z + .7))
    for i, (x, y, z, w) in enumerate(((-7.2, 24, 9.2, 3.2), (-3.0, 30, 12.4, 3.4), (1.8, 26, 10.0, 2.8), (6.2, 31, 13.6, 3.6), (10.5, 27, 9.6, 3.0), (-11.5, 31, 12.0, 3.2))):
        _house(r, rg, x, y, z, w, 2.9, WH, RB, True); box('pf', (w * 1.5, w * 1.3, .22), PO, r, (x, y, z - .10), .05); [cyl('st', .12, 18, PO, r, (x + a * w * .5, y + b * w * .4, z - 9.1), 0, None, 8) for a in (-1, 1) for b in (-1, 1)]
    P2 = [(-7.2, 24, 9.2), (-3.0, 30, 12.4), (1.8, 26, 10.0), (6.2, 31, 13.6), (10.5, 27, 9.6)]
    for a, b in zip(P2, P2[1:]):                                                                                 # rope bridges
        for t in np.linspace(.18, .82, 15): c = [p + (q - p) * t for p, q in zip(a, b)]; box('rb', (.62, .16, .06), PO, r, (c[0], c[1] - 1.7, c[2] - .1 - 1.5 * 4 * t * (1 - t) * .5), 0, RZ(math.atan2(b[1] - a[1], b[0] - a[0]) + PI / 2))
    for x, y, z, s in ((-9, 30, 5.6, 2.6), (-4, 32, 6.8, 3.0), (1.5, 30, 5.4, 2.7), (6.5, 33, 7.2, 3.1), (11.5, 30, 5.6, 2.6), (-14, 31, 6.6, 2.9), (15.5, 33, 7.4, 3.2), (-1., 40, 11., 4.), (-12, 42, 15, 3.6), (12, 44, 18, 4.)): _cloud(r, rg, x, y, z, s)
    [box('hl', (60, 6, h), mat(f'hl{i}', c, 1.), r, (0, y, -10 + h / 2), 0) for i, (y, h, c) in enumerate(((34, 7, '#5A5478'), (48, 11, '#756E98')))]
def town2(x0, lit=1., cloud=.10, ccol='#FFE6DC', p=(0, 0, 0)): put('town2', TR(x0 + p[0], p[1], p[2])); [setem(m, 2.4 * lit + .02) for m in WIN2]; setem(CLOUDM, cloud, ccol)
DSKY = dict(day=(1., .05, .35, '#FFFFFF'), sunset=(1., .75, .16, '#FFB9A0'), snight=(.75, 1.25, .05, '#8FA0E0'), dawn=(.9, .55, .14, '#FFC8B8'))   # sun, windows, cloud glow, its colour
MOODS.update(gold=(('#FFD890', '#B4D4F0', '#5FA6EE'), 1.10, 4.0, '#FFD08A', (.62, .50, -.52), 0., 0, 0)); DSKY.update(gold=(1., .35, .22, '#FFE0C0'))                 # low gold sun, bright
def _light2(sky): mood(sky); s = MOODS[sky][2] * DSKY[sky][0]; b = MOODS[sky][1]; inside(b); SUN.data.energy = s; [setattr(o, 'hide_render', not MOODS[sky][6]) for o in STARS]; return DSKY[sky]

# ---- the devil's flat roof, x = 460: droof(sky, matts, fairy, sheets, T); people: stt(av, DX + x, y, yaw), y -2.5 (near) .. 1.6 (at the wall).  With matts=True people stand on them: z=.62
DX = 460.
@group('droof')
def _(r):
    t = mat('dtile', '#B4664A', .85, bump=.5, bscale=7.); nt = t.node_tree; b = nt.nodes[t['_b']]; tc = nt.nodes.new('ShaderNodeTexCoord'); br_ = nt.nodes.new('ShaderNodeTexBrick'); br_.inputs['Scale'].default_value = 1.; br_.inputs['Brick Width'].default_value = .50; br_.inputs['Row Height'].default_value = .50; br_.offset = 0.; br_.inputs['Mortar Size'].default_value = .018; br_.inputs['Color1'].default_value = hexc('#B4664A'); br_.inputs['Color2'].default_value = hexc('#9C5340'); br_.inputs['Mortar'].default_value = hexc('#5C3430'); nt.links.new(tc.outputs['Object'], br_.inputs['Vector']); nt.links.new(br_.outputs['Color'], b.inputs['Base Color'])
    wl = mat('dwall', '#E2D2B4', .85, bump=.5, bscale=9.); cp = mat('dcop', '#5D8C8C', .6); ir = MATS['iron']; wd = mat('dwood', '#7A5236', .75, bump=.5, bscale=16.)
    box('f', (10.4, 9.4, .3), t, r, (0, -1.9, -.15), 0); box('w', (10.4, .34, .82), wl, r, (0, 2.4, .41), .04); box('wt', (10.6, .52, .12), cp, r, (0, 2.4, .86), .04); [(box('ws', (.34, 9.4, .82), wl, r, (x, -1.9, .41), .04), box('wt', (.52, 9.4, .12), cp, r, (x, -1.9, .86), .04)) for x in (-5.0, 5.0)]
    for x, y, h, k in ((-3.7, 1.5, 2.3, 2), (3.9, 1.0, 1.8, 3)):                                                # chimneys with clay pots
        box('ch', (.55 * k * .72, .72, h), MATS['brick2'], r, (x, y, h / 2), .04); box('cc', (.55 * k * .72 + .18, .90, .14), wl, r, (x, y, h + .05), .03); [lathe('cp', [(.16, 0), (.13, .34), (.17, .40), (.12, .40)], mat('clay', '#C2724A', .8), r, (x + (i - (k - 1) / 2) * .40, y, h + .10), 18) for i in range(k)]
    for x in (-2.6, 2.6): cyl('wp', .05, 2.7, wd, r, (x, .9, 1.35), .01); box('wx', (.08, .95, .08), wd, r, (x, .9, 2.55), .02)
    for y in (.52, 1.28): V = [(-2.6 + 5.2 * t_, y, 2.60 - .30 * 4 * t_ * (1 - t_)) for t_ in np.linspace(0, 1, 15)]; o = tube('ln', V, [.010] * 15, mat('rope', '#E8DCC0', .9), 5); o.parent = r
    box('sk', (1.5, 1.2, .16), wd, r, (-1.9, -.7, .06), .03); [box('sp', (.24, 1.3, .035), mat('dplk', '#93663F', .8, bump=.5, bscale=20.), r, (-2.5 + .29 * i, -.7 + .06 * math.sin(i * 9), .16), .01, RZ(.05 * math.sin(i * 7))) for i in range(5)]     # the boards over the hole she made
    cyl('ba', .42, .95, wd, r, (4.2, -.5, .48), .05); [cyl('bh', .435, .06, ir, r, (4.2, -.5, z), .01) for z in (.22, .74)]; rg = np.random.default_rng(3)
    for x, y, s in ((-4.4, .2, .30), (-4.45, -.65, .24), (3.1, 1.95, .24), (1.5, 2.38, .16), (.6, 2.38, .13)):     # pots with plants
        z0 = .92 if y > 2.2 else 0; lathe('pt', [(s * .7, 0), (s, s * 1.4), (s * 1.08, s * 1.5), (s * .85, s * 1.5)], mat('clay', '#C2724A'), r, (x, y, z0), 20); N_ = rg.normal(0, 1, (90, 3)); N_ /= np.linalg.norm(N_, axis=1)[:, None]; quads('pl', [(x + n_[0] * s * 1.15, y + n_[1] * s * 1.15, z0 + s * 2.3 + n_[2] * s * .95) for n_ in N_ * rg.uniform(.5, 1.05, (90, 1))], N_, s * .34, GRASSM, rg, r)
SHEETS = []
@group('dsheets')
def _(r):
    for i, (x, y, w, h, c) in enumerate(((-1.75, .52, 1.25, 1.35, '#F3EBDD'), (-.35, .52, 1.05, 1.0, '#E89A5A'), (1.10, .52, 1.35, 1.45, '#8FC0C8'), (-1.1, 1.28, 1.3, 1.3, '#D8788A'), (.45, 1.28, 1.2, 1.5, '#F3EBDD'), (1.75, 1.28, .85, .9, '#E8C45A'))):
        n = 13; V = [(x + w * (a / n - .5), y, -h * b_ / 8) for b_ in range(9) for a in range(n + 1)]; F = [(b_ * (n + 1) + a, b_ * (n + 1) + a + 1, (b_ + 1) * (n + 1) + a + 1, (b_ + 1) * (n + 1) + a) for b_ in range(8) for a in range(n)]; me = bpy.data.meshes.new('sh'); me.from_pydata(V, [], F); smooth(me); o = obj('sh', me, mat('sh%d' % i, c, .9, bump=.3, bscale=30.), r); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .02; SHEETS.append((o, x, y, w, h, n)); [box('pg', (.04, .06, .12), mat('dwood', '#7A5236'), r, (x + q * w * .42, y, 2.60 - .30 * (1 - ((x + q * w * .42) / 2.6) ** 2) + .0), .01) for q in (-1, 1)]
def sheets(T, wind=1.):
    for i, (o, x, y, w, h, n) in enumerate(SHEETS):
        for b_ in range(9):
            for a in range(n + 1): xx = x + w * (a / n - .5); k = b_ / 8; o.data.vertices[b_ * (n + 1) + a].co = (xx, y + wind * k * (.16 * math.sin(T * 2.3 + i * 1.7 + a * .55 + k * 2) + .07 * math.sin(T * 5.1 + a * 1.1 + i) - .06), 2.60 - .30 * (1 - (xx / 2.6) ** 2) - h * k * (1 - .03 * wind))
        o.data.update()
@group('dmatts')
def _(r):
    rg = np.random.default_rng(12); C = ('#E86A5A', '#5AA0C8', '#F2C24E', '#8A6AB0', '#6CB08A', '#F0E6D8', '#E88AA8', '#4E6A9C')
    for lay, z in enumerate((.15, .45)):
        for i in range(4):
            for j in range(4):
                if lay and (i in (0, 3) and j == 0): continue
                x = (i - 1.5) * 1.62 + rg.uniform(-.1, .1); y = -2.9 + j * 1.12 + rg.uniform(-.06, .06); c = C[int(rg.integers(8))]; R = RZ(rg.uniform(-.10, .10)) @ RY(rg.uniform(-.02, .02)); m = mat('mt' + c, c, .9, bump=.5, bscale=18.); box('mt', (1.60, 1.12, .29), m, r, (x, y, z), .12, R); box('ms', (1.61, 1.13, .035), mat('mseam', '#FFF6E6', .9), r, (x, y, z), .015, R)
    for x, y, a in ((-2.5, .9, .3), (2.6, .7, -.4), (-3.2, -2.2, 1.2), (3.3, -2.0, 1.9)): c = C[int(rg.integers(8))]; box('pi', (.80, .52, .26), mat('mt' + c, c), r, (x, y, .74 if abs(x) < 3 else .2), .12, RZ(a) @ RX(.15))
@group('dfairy')
def _(r):
    P_ = [(-4.9, 1.9, 2.6), (-2.6, .9, 2.75), (0, 1.9, 2.5), (2.6, .9, 2.75), (4.9, 1.6, 2.4)]
    for a, b in zip(P_, P_[1:]):
        V = [tuple(p + (q - p) * t_ - (.42 * 4 * t_ * (1 - t_) if k == 2 else 0) for k, (p, q) in enumerate(zip(a, b))) for t_ in np.linspace(0, 1, 11)]; o = tube('fw', V, [.008] * 11, mat('wrm', '#20222C'), 5); o.parent = r; [sph('fb', .055, mat(f'fb{i % 3}', ('#FFD98A', '#FF9E7A', '#FFF0C8')[i % 3], .4, emis=8., ecol=('#FFB858', '#FF8A5A', '#FFE0A0')[i % 3]), r, (v[0], v[1], v[2] - .07)) for i, v in enumerate(V[1:-1])]
def droof(sky='sunset', matts=False, fairy=0., washing=True, T=0., wind=1.):
    _, lit, cg, cc = _light2(sky); put('droof', TR(DX, 0, 0)); town2(DX, lit, cg, cc)
    if washing: put('dsheets', TR(DX, 0, 0)); sheets(T, wind)
    if matts: put('dmatts', TR(DX, 0, 0))
    if fairy > .02: put('dfairy', TR(DX, 0, 0)); [setem(MATS[f'fb{i}'], 8. * fairy) for i in range(3)]; [lamp_at((DX + x, y, 2.35), 38 * fairy, '#FFB868', .25) for x, y in ((-2.6, .8), (.2, 1.4), (2.7, .8))]
    if sky in ('snight', 'sunset') and not fairy: lamp_at((DX - 3.0, .4, 2.4), 40, '#FFB868', .3)

# ---- Jake's attic, x = 420: attic(sky, hole 0 none / 1 open / 2 patched with the tablecloth, lamp, feathers=n on the sill); people: stt(av, AX + x, y), y -2.4 .. 1.2; the window is at x 0, y 2.2, z 1.75; the bed on the right
AX = 420.; _HX, _HY = 1.25, -.35                                                                                  # the hole is in the right slope
def _slope(s, t): return s * 3.1 * t, 3.75 - 2.75 * t                                                             # t 0 ridge .. 1 low side
@group('attic')
def _(r):
    fl = mat('afl', '#8E6446', .65, bump=.4, bscale=12.); wl = mat('awl', '#C99A6A', .85, bump=.35, bscale=8.); bm = mat('abm', '#5E3D2A', .7, bump=.6, bscale=14.); pk = [mat(f'apk{i}', c, .8, bump=.5, bscale=13.) for i, c in enumerate(('#A87850', '#9A6C46', '#B4855A'))]; tm = mat('atm', '#F0E2C6', .7); rg = np.random.default_rng(5)
    for i in range(18): box('fp', (.345, 7.4, .08), [fl, pk[1]][i % 5 == 3], r, (-3.0 + .353 * i, -1.4, -.04), .008)
    box('fs', (6.4, 7.6, .1), bm, r, (0, -1.4, -.13), 0)                                                       # under the boards: no light through the gaps
    n = 48; c = (0, 1.75); R_ = .78; Vi = []; Vo = []; B = [(-3.1, 0), (3.1, 0), (3.1, 1.0), (0, 3.75), (-3.1, 1.0)]     # the end wall with the round window
    for i in range(n):
        a = i / n * 2 * PI; dx, dz = math.cos(a), math.sin(a); Vi.append((c[0] + R_ * dx, 2.2, c[1] + R_ * dz)); best = 9e9
        for (x0, z0), (x1, z1) in zip(B, B[1:] + B[:1]):
            den = dx * (z1 - z0) - dz * (x1 - x0)
            if abs(den) > 1e-9: t = ((x0 - c[0]) * (z1 - z0) - (z0 - c[1]) * (x1 - x0)) / den; u = ((x0 - c[0]) * dz - (z0 - c[1]) * dx) / den; best = t if t > 0 and -1e-6 <= u <= 1 + 1e-6 and t < best else best
        Vo.append((c[0] + best * dx, 2.2, c[1] + best * dz))
    me = bpy.data.meshes.new('ew'); me.from_pydata(Vi + Vo, [], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]); o = obj('ew', me, wl, r); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .22; so.offset = 1.
    [box('cr', (.30, .24, .24), wl, r, (sx * 3.0, 2.2, .1), 0) for sx in (-1, 1)]; o = tube('wr', [(R_ * 1.03 * math.cos(a), 2.12, c[1] + R_ * 1.03 * math.sin(a)) for a in np.linspace(0, 2 * PI, 49)], [.075] * 49, tm, 8); o.parent = r; box('wb', (.06, .06, 1.56), tm, r, (0, 2.24, c[1]), .01); box('wb', (1.56, .06, .06), tm, r, (0, 2.24, c[1]), .01); box('sill', (2.0, .52, .09), mat('asl', '#8A4E3A', .6, bump=.3, bscale=14.), r, (0, 1.98, .92), .03); [box('sb', (.10, .30, .26), bm, r, (x, 2.02, .76), .02) for x in (-.75, .75)]
    for s in (-1, 1):
        R = RY(math.atan2(2.75, 3.1) * s); L = math.hypot(3.1, 2.75)
        for i in range(25):                                                                                       # roof boards; the hole = broken boards
            y = 2.1 - .30 * i; cuts = [(0., 1.)]; q = abs(y - _HY) / .72
            if s > 0 and q < 1: hw = .175 * math.sqrt(1 - q * q) + .02; cuts = [(0., .40 - hw + rg.uniform(-.035, .02)), (.40 + hw + rg.uniform(-.02, .035), 1.)]
            for a, b in cuts: x, z = _slope(s, (a + b) / 2); box('rb', ((b - a) * L, .292, .07), pk[int(rg.integers(3))], r, (x, y, z + .05), .008, R)
        for y in (1.6, -1.9, -3.9): x, z = _slope(s, .5); box('bm', (L, .20, .20), bm, r, (x, y, z - .10), .03, R)
        box('kn', (.10, 7.4, 1.0), wl, r, (s * 3.05, -1.4, .5), 0)
    box('rg', (.24, 7.4, .26), bm, r, (0, -1.4, 3.58), .03); [box('tb', (3.6, .18, .18), bm, r, (0, y, 2.18 + .55), .03) for y in (-1.9, -3.9)]
    bl = mat('abl', '#3E6E8C', .9, bump=.5, bscale=16.); wh = MATS['sheet']; box('bd', (1.35, 2.5, .30), bm, r, (2.15, .70, .20), .05); box('mt', (1.28, 2.4, .26), wh, r, (2.15, .70, .46), .10); box('bk', (1.38, 1.6, .24), bl, r, (2.15, .28, .58), .11); box('pi', (.92, .46, .24), wh, r, (2.15, 1.62, .68), .11, RX(-.2)); [box('pt', (.40, .40, .012), mat(f'pq{i % 3}', ('#E8B04E', '#C85A5A', '#EFE3CC')[i % 3], .9), r, (1.80 + .5 * (i % 2), -.30 + .5 * (i // 2), .705), .004) for i in range(6)]
    box('ct', (.95, .80, .62), pk[2], r, (-2.3, 1.45, .31), .03); [box('cs', (.97, .82, .07), bm, r, (-2.3, 1.45, z), .02) for z in (.08, .54)]; [box('bo', (.10 + .03 * (i % 2), .32, .40 + .07 * (i % 3)), mat(f'bk{i % 4}', ('#B84A4A', '#4A7A8A', '#D8A04A', '#6A5A8A')[i % 4], .8), r, (-2.62 + .135 * i, 1.45, .84), .01, RY(.12 if i == 5 else 0)) for i in range(6)]
    box('ru', (2.5, 1.9, .03), mat('aru', '#B5524A', .95, bump=.6, bscale=50.), r, (-.35, -.65, .02), .01); box('ru2', (2.1, 1.5, .034), mat('aru2', '#E8C48A', .95, bump=.6, bscale=50.), r, (-.35, -.65, .022), .01); box('ru3', (1.9, 1.3, .038), mat('aru', '#B5524A'), r, (-.35, -.65, .024), .01)
    cyl('lc', .010, .85, MATS['iron'], r, (-1.0, -.2, 2.75), 0, None, 6); lathe('lh', [(.05, .26), (.24, 0), (.22, 0), (.04, .24)], mat('ash', '#D9803E', .6), r, (-1.0, -.2, 2.20), 24); sph('lb', .085, mat('abu', '#FFE0A0', .4, emis=7., ecol='#FFB858'), r, (-1.0, -.2, 2.22))
    [cyl('ho', .02, .16, MATS['iron'], r, (-2.95, y, 1.05), 0, RY(PI / 2), 8) for y in (.4, .0)]; cyl('st', .22, .07, bm, r, (-1.95, .10, .52), .02); [cyl('sl', .03, .50, bm, r, (-1.95 + .13 * math.cos(a), .10 + .13 * math.sin(a), .25), .005, None, 8) for a in (0., 2.1, 4.2)]
@group('arubble')
def _(r):
    rg = np.random.default_rng(9)
    for i in range(16): a = rg.uniform(0, 6.28); q = rg.uniform(.15, .95); box('rt', (rg.uniform(.18, .46), .12, .05), MATS[f'apk{i % 3}'] if i % 2 else MATS['tr0'], r, (_HX - .1 + q * math.cos(a), _HY + q * math.sin(a), .05 + .03 * (i % 3)), .008, RZ(rg.uniform(0, 3)) @ RY(rg.uniform(-.25, .25)))
@group('apatch')
def _(r):                                                                                                         # her red and white tablecloth, nailed over the hole
    n = 10; x0, z0 = _slope(1, .40); R = RY(math.atan2(2.75, 3.1))
    for a in range(n):
        for b in range(n): u, v = (a + .5) / n - .5, (b + .5) / n - .5; box('pc', (1.75 / n, 1.65 / n, .012), mat('pcr', '#D2404A', .9) if (a + b) % 2 else mat('pcw', '#F8F0E4', .9), r, tuple(Vector((x0, _HY, z0 - .04)) + R.to_3x3() @ Vector((u * 1.75, v * 1.65, -.10 * (1 - 4 * u * u) * (1 - 4 * v * v)))), 0, R)
@group('aboards')
def _(r):                                                                                                         # before she came: the same boards as everywhere, whole
    R = RY(math.atan2(2.75, 3.1)); rg = np.random.default_rng(31); L = math.hypot(3.1, 2.75)
    for i in range(6): y = 2.1 - .30 * (i + 6); x, z = _slope(1, .40); box('ab', (.50 * L, .292, .07), MATS['apk%d' % int(rg.integers(3))], r, (x, y, z + .047), .008, R)
def attic(sky='day', hole=0, lamp=1., rubble=False):
    _, lit, cg, cc = _light2(sky); bg.inputs['Strength'].default_value = MOODS[sky][1] * .55; put('attic', TR(AX, 0, 0)); town2(AX, lit, cg, cc, (0, 2., -1.0)); setem(MATS['abu'], 7. * lamp + .02); lamp_at((AX - 1.0, -.45, 2.05), 55 * lamp, '#FFB868', .15); k = dict(day=(150, '#FFF2DC'), dawn=(260, '#FFC8A0'), sunset=(120, '#FFA868'), snight=(38, '#8FA8FF')).get(sky, (90, '#FFFFFF')); lamp_at((AX + .0, 1.35, 1.75), k[0] * .10, k[1], .5); hole == 1 and lamp_at((AX + _HX, _HY, 2.9), k[0] * .55, k[1], .35)
    hole == 2 and put('apatch', TR(AX, 0, 0)); hole == 0 and put('aboards', TR(AX, 0, 0)); rubble and put('arubble', TR(AX, 0, 0))

# ---- horns and wings: call horns(J) / wings(av) once after person(); then after pose(): hornset(J, on), wingset(av, how many of her feathers 0..1, flap, spread)
HORN = mat('hornm', '#8E2436', .38, bump=.35, bscale=26., spec=.6); FEA = mat('fea', '#F6EBD6', .75, bump=.25, bscale=40.); FTI = mat('fti', '#8A6242', .8)
HORNS, WINGS = {}, {}
def _horn(r, s, chip=False):
    P_ = [(s * .13, -.09, .40), (s * .20, -.105, .50), (s * .275, -.10, .61), (s * .27, -.07, .75 if not chip else .705)]; o = tube('hn', P_, [.074, .066, .048, .012 if not chip else .032], HORN, 14); o.parent = r; k = [o]
    for t in (.25, .5, .72): p = [a + (b - a) * (t * 3 % 1) for a, b in zip(P_[int(t * 3)], P_[int(t * 3) + 1])]; k.append(cyl('hg', .068 - .020 * t, .018, mat('hornr', '#6E1828', .4), r, tuple(p), .005, RY(s * .30), 16))
    return k
def horns(av): r = joint('hj', av.head); HORNS[av.who] = _horn(r, -1) + _horn(r, 1, True); av.parts += HORNS[av.who]
def hornset(av, on=True): setem(HORN, 0.); [setattr(o, 'hide_render', not on) for o in HORNS[av.who]]
def _feather(nm, L, w, r, tip=True):
    n = 9; V = []; prof = [(t, w * (math.sin(PI * min(1., t * .92 + .10)) ** .6)) for t in np.linspace(0, 1, n)]
    for t, q in prof: V += [(-q, 0, -L * t), (0, -.018, -L * t), (q, 0, -L * t)]
    F = [(k * 3 + a, k * 3 + a + 1, k * 3 + a + 4, k * 3 + a + 3) for k in range(n - 1) for a in (0, 1)]; me = bpy.data.meshes.new(nm); me.from_pydata(V, [], F); smooth(me); o = obj(nm, me, FEA, r); o.data.materials.append(FTI); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .016
    for p in o.data.polygons: p.material_index = int(tip and p.index >= (n - 1) * 2 - 6)
    return o
@group('feather')
def _(r): o = _feather('f1', .34, .055, r); o.matrix_local = TR(0, 0, .17)                                         # one feather: put('feather', TR(p) @ RY(a)); more at once: feathers([(x, y, z, turn), ..])
FPILE = [None]
def feathers(L):
    for x, y, z, a in L: o = _feather('ff', .34, .055, None); o.matrix_basis = TR(x, y, z) @ RZ(a) @ RX(PI / 2 - .06); fx(o)
def wings(av, size=1.):
    W = {}; rg = np.random.default_rng(6); O = []
    for s in (-1, 1):
        j = joint('wj', av.tor, (s * .13, .21, .56)); W[s] = j; bone = tube('wb', [(0, 0, 0), (s * .22, .06, .20), (s * .50, .05, .22), (s * .74, .03, .10)], [.040, .038, .030, .018], FEA, 10); bone.parent = j; av.parts.append(bone)
        for row, (n, L, w, y) in enumerate(((10, .68, .080, .05), (9, .48, .076, .085), (8, .32, .070, .115), (8, .20, .060, .14))):
            for i in range(n):
                t = i / (n - 1); x = s * (.06 + .68 * t); z = .03 + .03 * row + .22 * math.sin(PI * min(1., t * .8 + .15)); o = _feather('wf', L * size * (1 - .22 * abs(t - .6)), w * size, j, row < 2); o.matrix_local = TR(x, y + .012 * (i % 2), z) @ RY(-s * (.10 + .95 * t + rg.uniform(-.07, .07))) @ RX(rg.uniform(-.06, .06)); av.parts.append(o); O.append(o)
    WINGS[av.who] = (W, O, rg.permutation(len(O)))
def wingset(av, k=1., flap=0., spread=.35):
    W, O, q = WINGS[av.who]; m = round(len(O) * k)
    for i, a in enumerate(q): O[a].hide_render = i >= m
    for s, j in W.items(): j.matrix_local = TR(s * .13, .21, .56) @ RZ(s * (.55 - spread)) @ RY(-s * flap)

# ================= added by NINE FEATHERS (30 Dec)
# ---- the front porch in the upper town, x = 500: porch(sky, T, door=0-1 open): white round-doored house on poles above the clouds; people: stt(av, QX + x, y, yaw), y -2.6 (at the rail) .. .6 (at the door); door at x -.9, y 1.0
QX = 500.
@group('porch')
def _(r):
    wh = mat('wh2', '#F4EFE8', .7, bump=.1); pl = [mat(f'qpl{i}', c, .75, bump=.5, bscale=15.) for i, c in enumerate(('#D8C6A6', '#CDB894', '#E2D2B4'))]; bl = mat('qbl', '#5C97BC', .55, bump=.3, bscale=10.); br2 = mat('po2', '#C9B79C', .8); tr = mat('qtr', '#7FB2CC', .6); ir = MATS['iron']
    [box('p', (.36, 5.0, .10), pl[i % 3], r, (-3.24 + .37 * i, -1.0, -.05), .012) for i in range(18)]; box('pu', (6.9, 4.8, .22), br2, r, (0, -1.0, -.22), .03); [cyl('q', .16, 16, br2, r, (x, y, -8.2), 0, None, 10) for x in (-3., 3.) for y in (-3., 1.2)]
    box('hw', (6.4, .3, 3.4), wh, r, (0, 1.3, 1.7), .04); [box('hb', (6.4, .04, .025), mat('qln', '#D9D2C6', .8), r, (0, 1.14, .35 + .32 * i), 0) for i in range(10)]; _prism('hr', 7.4, 3.0, 2.4, bl, r, (0, 2.2, 3.35)); [box('sh', (7.5, .10, .16), tr, r, (0, .72 + .0 * i, 3.36), .02) for i in (0,)]
    cyl('df', .86, .16, tr, r, (-.9, 1.12, 1.12), .03, RX(PI / 2), 40); cyl('dd', .72, .12, mat('qdo', '#E3A33E', .55, bump=.3, bscale=12.), r, (-.9, 1.05, 1.12), .03, RX(PI / 2), 40); [box('dl', (.03, .02, 1.3 - abs(x) * .8), mat('qdl', '#B87C28', .7), r, (-.9 + x, .985, 1.12), 0) for x in (-.36, -.12, .12, .36)]; sph('dk', .055, mat('brass2', '#D8B050', .25, .9), r, (-.42, .96, 1.06)); box('ds', (1.5, .7, .10), br2, r, (-.9, .72, .05), .03)
    cyl('wf', .52, .14, tr, r, (1.55, 1.12, 1.62), .03, RX(PI / 2), 32); cyl('wg', .42, .08, WIN2[1], r, (1.55, 1.05, 1.62), .01, RX(PI / 2), 32); box('wb', (.04, .06, .84), tr, r, (1.55, 1.0, 1.62), 0); box('wb', (.84, .06, .04), tr, r, (1.55, 1.0, 1.62), 0); box('bx', (1.1, .30, .24), mat('clay', '#C2724A'), r, (1.55, .92, .98), .03); rg = np.random.default_rng(8)
    [sph('fl', .07, mat('qf%d' % (i % 3), ('#F2708E', '#FFD24A', '#FFFFFF')[i % 3], .6), r, (1.1 + .10 * i, .82 + .06 * (i % 3), 1.16 + .06 * ((i * 7) % 3))) for i in range(10)]; N_ = rg.normal(0, 1, (60, 3)); N_ /= np.linalg.norm(N_, axis=1)[:, None]; quads('pl', [(1.55 + n_[0] * .5, .88 + n_[1] * .12, 1.10 + n_[2] * .09) for n_ in N_], N_, .10, GRASSM, rg, r)
    for x in (-3.15, 3.15):                                                                                      # rails at the sides, open in front
        [cyl('rp', .055, 1.0, wh, r, (x, y, .5), .01, None, 10) for y in (-3.2, -2.2, -1.2, -.2, .8)]; box('rt', (.10, 4.3, .08), tr, r, (x, -1.2, 1.0), .02); box('rm', (.05, 4.3, .05), wh, r, (x, -1.2, .55), .01)
    cyl('lp', .035, 1.0, ir, r, (.35, .95, 2.65), 0, RX(PI / 2), 8); sph('lb', .13, WIN2[0], r, (.35, .55, 2.40)); lathe('lh', [(.05, .20), (.20, 0), (.18, 0), (.04, .18)], tr, r, (.35, .55, 2.44), 20)
    box('mbp', (.08, .08, 1.0), br2, r, (2.6, -.4, .5), .01); box('mb', (.30, .46, .30), mat('qmb', '#D8484A', .5), r, (2.6, -.45, 1.10), .10); box('mf', (.03, .10, .18), mat('qf1', '#FFD24A'), r, (2.77, -.35, 1.24), .01)
    box('be', (1.3, .42, .08), pl[0], r, (1.5, .55, .48), .02); [box('bl', (.10, .38, .46), pl[1], r, (1.5 + x, .55, .23), .01) for x in (-.5, .5)]
@group('qclouds')
def _(r):
    rg = np.random.default_rng(17)
    for x, y, z, s in ((-5.4, -1.5, -1.5, 1.4), (5.3, -.5, -1.4, 1.5), (-6.5, 4, .2, 1.9), (6.8, 5, .6, 2.1), (-4.4, -4.6, -2.0, 1.2), (4.8, -5.0, -2.1, 1.3), (0, 7, -1.2, 2.2)): _cloud(r, rg, x, y, z, s, 9)
def porch(sky='day', T=0.):
    _, lit, cg, cc = _light2(sky); sky == 'day' and (setattr(SUN.data, 'energy', 2.7), bg.inputs['Strength'].__setattr__('default_value', .72)); put('porch', TR(QX, 0, 0)); town2(QX, lit, cg, cc, (0, 0, -8.5)); put('qclouds', TR(QX + .12 * math.sin(T * .5), 0, .05 * math.sin(T * .8))); sky in ('snight', 'dawn', 'sunset') and lamp_at((QX + .35, .15, 2.2), 45, '#FFC070', .2)

# ---- small things: put('mallow'|'horn1'|'horn2'|'matt'|'coat'|'mural'|'lantern', matrix)
@group('mallow')
def _(r): cyl('mm', .095, .15, mat('mmw', '#FFF8EE', .8, bump=.2), r, (0, 0, .05), .04); cyl('mt', .088, .05, mat('mmt', '#B8743A', .8, bump=.5, bscale=30.), r, (0, 0, .115), .022)
for _nm, _s in (('horn1', -1), ('horn2', 1)):
    @group(_nm)
    def _(r, s=_s):
        q = joint('hq', r); q.matrix_local = TR(-s * .21, .09, -.55); [setattr(o, 'parent', q) for o in _horn(q, s, s > 0)]
@group('matt')                                                                                                    # one mattress, 1.6 x 1.1, lying; its middle is the origin
def _(r): box('mt', (1.60, 1.12, .29), mat('mt#F2C24E', '#F2C24E', .9, bump=.5, bscale=18.), r, (0, 0, 0), .12); box('ms', (1.61, 1.13, .035), mat('mseam', '#FFF6E6', .9), r, (0, 0, 0), .015); [sph('bt', .035, mat('mseam', '#FFF6E6'), r, (x, y, .145)) for x in (-.5, 0, .5) for y in (-.28, .28)]
COATM = mat('coatm', '#7A4E2C', .9, bump=.6, bscale=26.); COATD = mat('coatd', '#5E3A20', .9, bump=.6, bscale=26.)
@group('coat')                                                                                                    # her coat, hanging: the collar is the origin
def _(r):
    box('cb', (.74, .24, 1.05), COATM, r, (0, 0, -.62), .09); [box('cs', (.24, .24, .82), COATM, r, (s * .46, 0, -.52), .08, RY(-s * .16)) for s in (-1, 1)]; [box('cp', (.26, .08, .28), COATD, r, (s * .19, -.13, -.82), .03) for s in (-1, 1)]; [box('cl', (.17, .06, .40), COATD, r, (s * .10, -.13, -.28), .02, RY(s * .35)) for s in (-1, 1)]; [sph('bu', .03, mat('brass2', '#D8B050', .25, .9), r, (.0, -.13, z)) for z in (-.55, -.72, -.90)]; o = tube('lo', [(-.05, 0, -.10), (-.04, 0, .02), (.04, 0, .02), (.05, 0, -.10)], [.014] * 4, COATD, 6); o.parent = r
@group('lantern')
def _(r): sph('lg', .10, mat('lang', '#FFE0A0', .4, emis=9., ecol='#FFB858'), r); cyl('lt', .07, .05, MATS['iron'], r, (0, 0, .11), .01); cyl('lb', .07, .04, MATS['iron'], r, (0, 0, -.10), .01)
def picture(name, png, w, h, r, M):                                                                                 # a drawing on a flat board
    me = bpy.data.meshes.new(name); me.from_pydata([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(name='u'); [setattr(uv.data[i], 'uv', q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; m = mat(name + 'm', '#FFFFFF', .85); t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(png); m.node_tree.links.new(t.outputs[0], m.node_tree.nodes[m['_b']].inputs['Base Color']); return obj(name, me, m, r, M)
def _draw_mural(p):                                                                                               # the old saying, painted by a child long ago: a small devil helps someone up, his horns lie on the grass
    from PIL import Image, ImageDraw, ImageFilter
    S = 3; W_, H_ = 900 * S, 700 * S; im = Image.new('RGB', (W_, H_), '#EAD9B4'); d = ImageDraw.Draw(im); q = lambda *a: [v * S for v in a]; rg = np.random.default_rng(2)
    d.rectangle(q(0, 0, 900, 470), fill='#9CC4CC'); d.ellipse(q(-200, 400, 700, 900), fill='#8DA860'); d.ellipse(q(300, 430, 1200, 950), fill='#7C9A54'); d.ellipse(q(690, 60, 800, 170), fill='#F2C65A')
    for i in range(12): a = i * .5236; d.line(q(745 + 70 * math.cos(a), 115 + 70 * math.sin(a), 745 + 98 * math.cos(a), 115 + 98 * math.sin(a)), fill='#F2C65A', width=9 * S)
    def man(x, y, c, k=1., up=0, hair='#4A3022'):
        d.rounded_rectangle(q(x - 46 * k, y - 210 * k, x + 46 * k, y - 95 * k), 14 * S, fill=c); [d.rounded_rectangle(q(x + s * 24 * k - 18 * k, y - 100 * k, x + s * 24 * k + 18 * k, y), 8 * S, fill='#3A4468') for s in (-1, 1)]; d.rounded_rectangle(q(x - 38 * k, y - 285 * k, x + 38 * k, y - 212 * k), 16 * S, fill='#E8B48C'); d.pieslice(q(x - 42 * k, y - 304 * k, x + 42 * k, y - 226 * k), 180, 360, fill=hair)
        [d.ellipse(q(x + s * 15 * k - 5, y - 256 * k, x + s * 15 * k + 5, y - 244 * k), fill='#1E1A20') for s in (-1, 1)]; d.arc(q(x - 16 * k, y - 246 * k, x + 16 * k, y - 222 * k), 20, 160, fill='#1E1A20', width=5 * S)
    man(330, 590, '#B8404A'); man(560, 590, '#F4EEE0', .82, hair='#C08A3A')
    d.line(q(376, 480, 470, 455, 524, 470), fill='#E8B48C', width=26 * S, joint='curve'); d.line(q(284, 430, 236, 500), fill='#B8404A', width=30 * S)
    for x, y, a in ((112, 610, -1), (206, 622, 1)):
        c = [(x + a * 34 * math.sin(t * 1.7), y - 118 * t) for t in np.linspace(0, 1, 9)]; w = [25 * (1 - t) ** .8 + 2 for t in np.linspace(0, 1, 9)]; d.polygon([v * S for (cx, cy), k in zip(c, w) for v in (cx - k, cy)] + [v * S for (cx, cy), k in list(zip(c, w))[::-1] for v in (cx + k, cy)], fill='#9E2038'); [d.line(q(c[k][0] - w[k], c[k][1], c[k][0] + w[k], c[k][1] - 4), fill='#5E1424', width=6 * S) for k in (1, 3, 5)]
    d.ellipse(q(302, 276, 316, 290), fill='#D88A6A'); d.ellipse(q(344, 276, 358, 290), fill='#D88A6A')
    for x, y in ((60, 520), (262, 660)): [d.line(q(x + 10 * k, y, x + 18 * k, y - 26), fill='#F6EFD8', width=6 * S) for k in (-1, 0, 1)]
    im = im.resize((900, 700), Image.LANCZOS); a = np.array(im).astype(np.float32); n = np.array(Image.fromarray((rg.uniform(0, 255, (88, 113))).astype(np.uint8)).resize((900, 700), Image.BICUBIC)).astype(np.float32) / 255; a = a * (.93 + .10 * n[..., None]); Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(p)
_draw_mural(HERE + '/mural.png')
@group('mural')                                                                                                   # the picture stands up, its middle is the origin
def _(r): picture('mu', HERE + '/mural.png', 1.80, 1.40, r, TR(0, -.03, 0)); fr_ = mat('mufr', '#6E4628', .7, bump=.6, bscale=18.); box('mb', (1.84, .05, 1.44), fr_, r, (0, .01, 0), .01); [box('mf', (2.0, .10, .12), fr_, r, (0, -.03, z), .03) for z in (-.74, .74)]; [box('mf', (.12, .10, 1.6), fr_, r, (x, -.03, 0), .03) for x in (-.94, .94)]
def feath3(L, w=1.):                                                                                              # loose feathers in the air: [(p, rx, ry, rz, size), ..]
    for p, a, b, c, s in L: o = _feather('ff', .34 * s, .055 * s, None); o.matrix_basis = TR(p) @ RZ(c) @ RY(b) @ RX(a) @ TR(0, 0, .17 * s); fx(o)
def fall(p, t, drop=1.2, seed=0, v=.55):                                                                          # one feather that lets go of p at t=0 and rocks down
    if t < 0: return
    p = Vector(p); s_ = math.sin(t * 3.4 + seed); z = max(p.z - drop, p.z - v * t - .04 * math.cos(t * 6.8 + seed)); q = z > p.z - drop + .01; feath3([(Vector((p.x + .20 * s_ * q, p.y - .06 * t * q, z)), .5 if q else 1.45, 1.1 + .7 * math.cos(t * 3.4 + seed) * q, seed, .85)])
def coatwear(av):                                                                                                 # she wears the coat: once after person(); then coaton(av, True/False) after pose()
    P_ = [box('kf', (.30, .10, .98), COATM, av.tor, (s * .245, -.20, .24), .04) for s in (-1, 1)] + [box('kk', (.24, .06, .24), COATD, av.tor, (s * .25, -.255, .04), .03) for s in (-1, 1)] + [box('kc', (.62, .12, .14), COATD, av.tor, (0, -.13, .72), .05), box('kb', (.80, .10, .98), COATM, av.tor, (0, .19, .24), .04)] + [box('ks', (.10, .42, .98), COATM, av.tor, (s * .385, 0, .24), .04) for s in (-1, 1)]
    A_ = [o for k in 'rl' for j in av.arm[k][:2] for o in j.children if o.type == 'MESH']; av.coat = (P_, A_, [o.data.materials[0] for o in A_]); av.parts += P_
def coaton(av, on=True):
    P_, A_, M_ = av.coat; [setattr(o, 'hide_render', not on) for o in P_]
    for o, m in zip(A_, M_): o.data.materials[0] = COATM if on else m
