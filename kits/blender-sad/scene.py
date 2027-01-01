"""Blender fight test (25 Dec 2026): Jake against the Lamp Warden. Everything is built and posed from code; one still per frame."""
import bpy, math, sys, os, numpy as np
from mathutils import Matrix, Vector
PI = math.pi; D = os.path.dirname(os.path.abspath(__file__))
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def hexc(h): h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]; return tuple(((v + .055) / 1.055) ** 2.4 if v > .04045 else v / 12.92 for v in c) + (1.,)
bpy.ops.wm.read_factory_settings(use_empty=True); SC = bpy.context.scene; COL = SC.collection
def RX(a): return Matrix.Rotation(a, 4, 'X')
def RY(a): return Matrix.Rotation(a, 4, 'Y')
def RZ(a): return Matrix.Rotation(a, 4, 'Z')
def TR(*p): return Matrix.Translation(Vector(p if len(p) == 3 else p[0]))
# ---------------------------------------------------------------- materials
MATS = {}
def mat(name, col='#808080', rough=.55, metal=0., emis=0., ecol=None, stripes=None, bump=0., bscale=60., spec=.4):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = [n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'][0]; I = b.inputs
    I['Base Color'].default_value = hexc(col); I['Roughness'].default_value = rough; I['Metallic'].default_value = metal; I['Specular IOR Level'].default_value = spec
    if emis: I['Emission Color'].default_value = hexc(ecol or col); I['Emission Strength'].default_value = emis
    if stripes:
        tc = nt.nodes.new('ShaderNodeTexCoord'); sx = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sx.inputs[0]); mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY_ADD'; mu.inputs[1].default_value = stripes[1]; mu.inputs[2].default_value = stripes[2]; nt.links.new(sx.outputs['Z'], mu.inputs[0]); fr = nt.nodes.new('ShaderNodeMath'); fr.operation = 'FRACT'; nt.links.new(mu.outputs[0], fr.inputs[0]); gt = nt.nodes.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = stripes[3]; nt.links.new(fr.outputs[0], gt.inputs[0])
        mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = hexc(col); mx.inputs[7].default_value = hexc(stripes[0]); nt.links.new(gt.outputs[0], mx.inputs[0]); nt.links.new(mx.outputs[2], I['Base Color'])
    if bump:
        nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = bscale; nz.inputs['Detail'].default_value = 3; bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .02; nt.links.new(nz.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], I['Normal'])
    MATS[name] = m; m['_b'] = b.name; return m
def soft(m, a=.62, p=1.6):
    """smoke and dust: see-through at the edges"""
    if m.get('_soft'): return m
    nt = m.node_tree; b = nt.nodes[m['_b']]; lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .5; r = nt.nodes.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; r.inputs['From Min'].default_value = 1.; r.inputs['From Max'].default_value = .15; r.inputs['To Min'].default_value = 0.; r.inputs['To Max'].default_value = a; nt.links.new(lw.outputs['Facing'], r.inputs['Value']); nt.links.new(r.outputs[0], b.inputs['Alpha']); m['_soft'] = 1; return m
def setem(m, s, col=None):
    b = m.node_tree.nodes[m['_b']]; b.inputs['Emission Strength'].default_value = s
    if col: b.inputs['Emission Color'].default_value = hexc(col)
# ---------------------------------------------------------------- meshes
def obj(name, me, m, parent=None, M=None):
    o = bpy.data.objects.new(name, me); COL.objects.link(o)
    if m: o.data.materials.append(m)
    if parent: o.parent = parent
    if M is not None: o.matrix_local = M
    return o
def smooth(me): me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
def box(name, s, m, parent=None, loc=(0, 0, 0), bev=.04, R=None, seg=4):
    x, y, z = (v / 2 for v in s); V = [(a * x, b * y, c * z) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]; F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); smooth(me); o = obj(name, me, m, parent, TR(loc) @ (R or Matrix()))
    if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = min(bev, min(s) * .48); b.segments = seg; b.harden_normals = True
    return o
def lathe(name, prof, m, parent=None, loc=(0, 0, 0), n=40, R=None, sm=True):
    """profile [(radius, z), ...] turned round Z"""
    V, F = [], []
    for r, z in prof: V += [(r * math.cos(i / n * 2 * PI), r * math.sin(i / n * 2 * PI), z) for i in range(n)]
    for k in range(len(prof) - 1): F += [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for i in range(n)]
    F.append(tuple(range(n - 1, -1, -1))); F.append(tuple((len(prof) - 1) * n + i for i in range(n))); me = bpy.data.meshes.new(name); me.from_pydata(V, [], F)
    if sm: smooth(me)
    o = obj(name, me, m, parent, TR(loc) @ (R or Matrix()))
    if sm: e = o.modifiers.new('e', 'EDGE_SPLIT'); e.split_angle = .7
    return o
def cyl(name, r, h, m, parent=None, loc=(0, 0, 0), bev=.03, R=None, n=40): b = min(bev, h * .45, r * .9); return lathe(name, [(r - b, -h / 2)] + [(r - b + b * math.sin(a), -h / 2 + b - b * math.cos(a)) for a in (PI / 6, PI / 3, PI / 2)] + [(r - b + b * math.cos(a), h / 2 - b + b * math.sin(a)) for a in (0, PI / 6, PI / 3)] + [(r - b, h / 2)], m, parent, loc, n, R)
def sph(name, r, m, parent=None, loc=(0, 0, 0), s=(1, 1, 1)): return lathe(name, [(max(1e-3, r * math.sin(a)) , -r * math.cos(a)) for a in np.linspace(.02, PI - .02, 14)], m, parent, loc, 24, Matrix.Diagonal((*s, 1)))
def joint(name, parent=None, loc=(0, 0, 0)): e = bpy.data.objects.new(name, None); COL.objects.link(e); e.parent = parent; e.matrix_local = TR(loc); return e
def light(name, kind, loc, power, col, size=.3, parent=None, rot=None, cut=0):
    l = bpy.data.lights.new(name, kind); l.energy = power; l.color = hexc(col)[:3]
    if kind == 'AREA': l.size = size
    elif kind == 'SUN': l.angle = size
    else: l.shadow_soft_size = size
    o = bpy.data.objects.new(name, l); COL.objects.link(o); o.parent = parent; o.matrix_local = TR(loc) @ (rot or Matrix()); return o
# ---------------------------------------------------------------- the street
SIDE = {-1: [], 1: []}; LAMPS = []; POSTS = []; BULBS = []; WIRE = []
def street():
    g = mat('wet', '#2C3040', .3, bump=0.); nt = g.node_tree; b = nt.nodes[g['_b']]
    tc = nt.nodes.new('ShaderNodeTexCoord'); br = nt.nodes.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value = 1.; br.inputs['Brick Width'].default_value = .62; br.inputs['Row Height'].default_value = .36; br.inputs['Mortar Size'].default_value = .025; br.inputs['Mortar Smooth'].default_value = .6; br.inputs['Color1'].default_value = hexc('#3E455C'); br.inputs['Color2'].default_value = hexc('#525A74'); br.inputs['Mortar'].default_value = hexc('#171A28'); nt.links.new(tc.outputs['Object'], br.inputs['Vector']); nt.links.new(br.outputs['Color'], b.inputs['Base Color'])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .55; bp.inputs['Distance'].default_value = .04; bp.invert = True; nt.links.new(br.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs[0], b.inputs['Normal'])
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .55; nz.inputs['Detail'].default_value = 2; nt.links.new(tc.outputs['Object'], nz.inputs['Vector']); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = .42; mr.inputs['From Max'].default_value = .6; mr.inputs['To Min'].default_value = .09; mr.inputs['To Max'].default_value = .5; nt.links.new(nz.outputs[0], mr.inputs['Value']); nt.links.new(mr.outputs[0], b.inputs['Roughness'])
    me = bpy.data.meshes.new('gnd'); me.from_pydata([(-40, -40, 0), (40, -40, 0), (40, 70, 0), (-40, 70, 0)], [], [(0, 1, 2, 3)]); obj('gnd', me, g)
    rg = np.random.default_rng(4); walls = ['#8E5C74', '#4F7C8C', '#A67A4C', '#5E5C94', '#6E8A5C']; beam = mat('beam', '#33231E', .7, bump=.3); lit = [mat('win0', '#FFB45A', .4, emis=3.4, ecol='#FF9E3D'), mat('win1', '#FFB45A', .4, emis=1.6, ecol='#FF8A35')]; dark = mat('wind', '#1A2140', .12)
    for s in (-1, 1):
        y = -16.; k = 0
        while y < 34:
            w = float(rg.uniform(4.4, 5.6)); h = float(rg.uniform(5.6, 7.6)); x = s * 6.9; L = SIDE[s]; W = mat(f'wall{k % 5}', walls[k % 5], .8, bump=.25, bscale=25); L.append(box('h', (4., w - .12, h), W, None, (x, y + w / 2, h / 2), .05)); fx = x - s * 2.04
            rf = mat(f'roof{k % 3}', ['#5A2C3A', '#2C3A5A', '#3A3048'][k % 3], .6, bump=.4, bscale=14); [L.append(box('r', (3.3, w + .3, .22), rf, None, (x + q * 1.3, y + w / 2, h + .78), .05, RY(q * .62))) for q in (-1, 1)]
            for z in (.12, h * .47, h - .1): L.append(box('b', (.16, w, .22), beam, None, (fx, y + w / 2, z), .03))
            for q in (.06, .5, .94): L.append(box('b', (.16, .2, h), beam, None, (fx, y + w * q, h / 2), .03))
            for q in (.28, .72):
                for z, hh in ((h * .24, 1.5), (h * .73, 1.4)):
                    on = rg.random() < .62; L.append(box('w', (.08, 1.05, hh), (lit[int(rg.random() < .4)] if on else dark), None, (fx - s * .02, y + w * q, z), .02)); L.append(box('w', (.1, .07, hh), beam, None, (fx - s * .05, y + w * q, z), .01)); L.append(box('w', (.1, 1.05, .07), beam, None, (fx - s * .05, y + w * q, z), .01)); L.append(box('w', (.26, 1.3, .1), beam, None, (fx - s * .08, y + w * q, z - hh / 2 - .04), .03))
            y += w; k += 1
        SIDE[s].append(box('kerb', (1.9, 60, .16), mat('kerb', '#6E7488', .45, bump=.2, bscale=8), None, (s * 3.95, 10, .08), .04))
    iron = mat('iron', '#1D2030', .35, .7)
    for li_, (x, y) in enumerate(((-3.3, -2.6), (3.3, 1.6), (-3.2, 6.4), (3.2, 10.5), (-3.1, 15.), (3.1, 19.5), (-3., 24.))):
        L = SIDE[-1 if x < 0 else 1]; n9 = len(L); L += [cyl('lp', .07, 3.6, iron, None, (x, y, 1.8), .01), cyl('lp', .2, .3, iron, None, (x, y, .15), .05), lathe('lp', [(.12, 3.6), (.2, 4.1), (.24, 4.12), (.02, 4.4)], iron, None, (x, y, 0), 6, None, False), lathe('lg', [(.1, 3.62), (.17, 4.08)], mat(f'lampg{li_}', '#FFD08A', .3, emis=16., ecol='#FFB357'), None, (x, y, 0), 6, None, False)]
        POSTS.append(L[n9:])
        if li_ < 4: LAMPS.append(light('L', 'POINT', (x * .90, y, 3.85), 190, '#FFA552', .16))
    # string of little bulbs across the street
    for y0, z0 in ((3.8, 5.4), (9.5, 5.8)):
        for i in range(17): t = i / 16 * 2 - 1; BULBS.append(sph('bulb', .07, mat(f'bulb{i % 3}', ['#FFD08A', '#FF9E8A', '#FFE9B0'][i % 3], .3, emis=9.), None, (t * 4.7, y0 + .3 * t, z0 - .9 * (1 - t * t))))
        for i in range(24): t0, t1 = i / 24 * 2 - 1, (i + 1) / 24 * 2 - 1; a = Vector((t0 * 4.7, y0 + .3 * t0, z0 + .08 - .9 * (1 - t0 * t0))); c = Vector((t1 * 4.7, y0 + .3 * t1, z0 + .08 - .9 * (1 - t1 * t1))); box('wire', (.02, .02, (c - a).length), iron, None, (a + c) / 2, 0, (c - a).to_track_quat('Z', 'Y').to_matrix().to_4x4())
    st = mat('star', '#FFFFFF', emis=5.); rg = np.random.default_rng(1)
    for i in range(90): a, e = rg.uniform(-1.0, 1.0), rg.uniform(.16, 1.3); sph('s', rg.uniform(.12, .32), st, None, (120 * math.sin(a) * math.cos(e), 120 * math.cos(a) * math.cos(e), 120 * math.sin(e)))
street()
MOON = sph('moon', 11., mat('moonm', '#F4F0DC', .9, emis=2.1, ecol='#FFF3CF', bump=.0), None, (18, 95, 62)); CR = [sph('cr', r, mat('moonc', '#D9D2B4', .9, emis=1.5, ecol='#E8DDB0'), MOON, (x, -10.2, z), (1, .25, 1)) for x, z, r in ((-3.4, 3., 2.2), (3.6, -2., 1.7), (.6, 5.2, 1.1), (-1.2, -4.6, 1.5))]
STARS = [o for o in bpy.data.objects if o.name == 's' or o.name.startswith('s.')]
w_ = bpy.data.worlds.new('w'); SC.world = w_; w_.use_nodes = True; bg = [n for n in w_.node_tree.nodes if n.type == 'BACKGROUND'][0]; nt = w_.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); sx = nt.nodes.new('ShaderNodeSeparateXYZ'); cr = nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'], sx.inputs[0]); nt.links.new(sx.outputs['Z'], cr.inputs[0]); nt.links.new(cr.outputs[0], bg.inputs['Color'])
cr.color_ramp.elements[0].position = 0.; cr.color_ramp.elements[0].color = hexc('#4A3E7C'); cr.color_ramp.elements[1].position = .55; cr.color_ramp.elements[1].color = hexc('#0C1030'); e_ = cr.color_ramp.elements.new(.18); e_.color = hexc('#29306E'); bg.inputs['Strength'].default_value = .8
SUN = light('moonl', 'SUN', (0, 0, 20), 1.5, '#8FB0FF', .03, None, Vector((-.35, -.55, -.7)).to_track_quat('-Z', 'Y').to_matrix().to_4x4())
KEY = light('key', 'AREA', (0, 0, 0), 160, '#BFD0FF', 2.2)         # soft light that follows the camera
RIM = light('rim', 'AREA', (0, 0, 0), 420, '#6FA0FF', 1.6)
# ---------------------------------------------------------------- Jake: R15-style avatar, bends at elbows, knees and waist
SKIN = mat('skin', '#F2C9A0', .5, spec=.35); JEAN = mat('jean', '#27407C', .75, bump=.35, bscale=90); SOLE = mat('sole', '#F2F0EA', .5); SHOE = mat('shoe', '#2E3448', .45)
def shirt(nm, off): return mat('sh' + nm, '#EDE6D6', .8, stripes=('#23283C', 4.6, off, .56), bump=.3, bscale=110)
def plain(col, tag=''): return lambda nm, off: mat('pl' + col + tag, col, .8, bump=.3, bscale=110)
def band(col, c2, f=1.25, o=.06, th=.74): return lambda nm, off: mat('bd' + col + c2, col, .8, stripes=(c2, f, o + .5, th), bump=.3, bscale=110)
def pant(col): return mat('pt' + col, col, .75, bump=.35, bscale=90)
EXPR = ('calm', 'angry', 'shout', 'grit', 'smirk', 'wide', 'scream', 'smile', 'grin', 'sad', 'proud', 'down', 'side', 'sideL', 'up', 'blink', 'soft', 'sadsmile', 'talk', 'plead', 'blank', 'lost', 'sleep', 'tear', 'cry', 'heart', 'shy', 'upsad', 'upsmile', 'sidesad', 'sideLs', 'crytalk', 'tearsmile')
ALLAV = []                                                                                        # every character that exists
class Av:
    """R15-style avatar: bends at elbows, knees and waist; clothes are printed on (materials), hair is one mesh. Poses are dicts, see pose()."""
    def __init__(s, who, shirt, pants, hair, hcol, skin=None, shoe=None, size=1., sword=False, sleeve=None, skirt=None):
        n0 = set(bpy.data.objects); ALLAV.append(s); s.who = who; s.size = size; SK = skin or SKIN; SH = shoe or SHOE; sl = sleeve or shirt
        s.root = joint('J'); s.hips = joint('hips', s.root, (0, 0, .74)); s.tor = joint('tor', s.hips); box('t', (.74, .38, .74), shirt('t', .0), s.tor, (0, 0, .37), .07); s.head = joint('head', s.tor, (0, 0, .74)); cyl('h', .245, .46, SK, s.head, (0, 0, .24), .07)
        cyl('nk', .11, .1, SK, s.head, (0, 0, .0), .02); z = np.load(f'{D}/hair_{hair}.npz'); v = z['v']; V = np.stack([v[:, 0], -v[:, 2], v[:, 1]], 1); me = bpy.data.meshes.new('hair'); me.from_pydata(V.tolist(), [], z['f'].tolist()); smooth(me); s.hair = obj('hair', me, mat('hair' + hcol, hcol, .5, spec=.5), s.head)
        n = 24; a0 = .86; R_ = .2475; V, F, U = [], [], []
        for j in range(2):
            for i in range(n + 1): a = (i / n * 2 - 1) * a0; V.append((R_ * math.sin(a), -R_ * math.cos(a), .03 + .42 * j)); U.append((i / n, j))
        F = [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)]; me = bpy.data.meshes.new('face'); me.from_pydata(V, [], F); uv = me.uv_layers.new(name='u'); [setattr(uv.data[l.index], 'uv', U[l.vertex_index]) for l in me.loops]; smooth(me)
        m = bpy.data.materials.new('facem'); m.use_nodes = True; nt = m.node_tree; b = [q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'][0]; s.tex = nt.nodes.new('ShaderNodeTexImage'); s.tex.extension = 'CLIP'; nt.links.new(s.tex.outputs[0], b.inputs['Base Color']); nt.links.new(s.tex.outputs[1], b.inputs['Alpha']); b.inputs['Roughness'].default_value = .4; s.img = {q: bpy.data.images.load(f'{D}/f_{who}_{q}.png') for q in EXPR}; s.tex.image = s.img['calm']; obj('face', me, m, s.head)
        if skirt: col, L_, r1 = skirt; lathe('sk', [(.01, .10), (.37, .10), (.40, .02), (r1 - .03, -L_), (r1, -L_ - .02), (r1 - .03, -L_ - .03), (.30, -L_ * .5)], mat('sk' + col, col, .75, bump=.25, bscale=80), s.hips, (0, 0, .06), 24)
        s.arm, s.leg = {}, {}
        for k, sx in (('r', -1), ('l', 1)):
            u = joint('ua' + k, s.tor, (sx * .555, 0, .62)); box('ua', (.34, .34, .44), sl('u' + k, .2), u, (0, 0, -.13), .08); sph('el', .155, sl('e' + k, .1), u, (0, 0, -.34)); e = joint('la' + k, u, (0, 0, -.34)); box('la', (.32, .32, .34), sl('l' + k, .35), e, (0, 0, -.13), .08); w = joint('ha' + k, e, (0, 0, -.32)); box('ha', (.31, .31, .2), SK, w, (0, 0, -.06), .08); s.arm[k] = (u, e, w)
            h = joint('ul' + k, s.hips, (sx * .19, 0, 0)); box('ul', (.355, .36, .42), pants, h, (0, 0, -.17), .07); sph('kn', .165, pants, h, (0, 0, -.36)); c = joint('ll' + k, h, (0, 0, -.36)); box('ll', (.345, .35, .32), pants, c, (0, 0, -.13), .07); box('sh', (.36, .44, .15), SH, c, (0, -.04, -.285), .05); box('so', (.38, .47, .06), SOLE, c, (0, -.04, -.352), .02); s.leg[k] = (h, c)
        s.sword = sword; s.steel = []; s.wood = {}
        for k in ('r', 'l'):                                          # a torch in each hand: r length, l length are set per pose (0 = none)
            tj = joint('torch' + k, s.arm[k][2], (0, 0, -.06)); s.wood[k] = (tj, [cyl('ts', .05, 1., mat('twood', '#6B4426', .8, bump=.4, bscale=30), tj, (0, 0, 0), .012, RX(PI / 2)), lathe('tc', [(.07, -.09), (.13, .06), (.13, .09), (.09, .09)], mat('tiron', '#2A2E3E', .35, .8), tj, (0, 0, 0), 20, RX(PI / 2))])
        if sword:
            s.sw = joint('sword', s.arm['r'][2], (0, 0, -.06)); s.steel = [cyl('grip', .045, .34, mat('grip', '#1D2030', .6), s.sw, (0, .0, 0), .01, RX(PI / 2)), box('guard', (.3, .06, .1), mat('gold', '#E0A83A', .3, .9), s.sw, (0, -.19, 0), .02)]; s.blade = box('blade', (.055, 1.42, .15), mat('steel', '#BFD4E8', .18, .9), s.sw, (0, -.92, 0), .02); s.steel.append(s.blade)
            s.glow = box('edge', (.085, 1.5, .19), mat('cy', '#0560C8', .4, emis=0., ecol='#0088FF'), s.sw, (0, -.95, 0), .04); s.steel.append(s.glow); s.li = light('swl', 'POINT', (0, -.95, 0), 0, '#3A84FF', .25, s.sw)
        s.parts = [o for o in bpy.data.objects if o not in n0 and o.type in ('MESH', 'LIGHT')]; s.show(False)
    def show(s, on=True):
        for o in s.parts: o.hide_render = not on
        s.on = on
    def pose(s, p):
        """x y z yaw flip roll | cr crouch hl | ln lean tw twist sd side | hy hp hr head | ra la = (forward, out, elbow, wrist) | rl ll = (forward, out, knee) | face | glow (sword) | tr tl torch length (0 none), blade 0..1"""
        g = p.get; S_ = s.size * g('size', 1.); s.show(True); s.root.matrix_local = TR(g('x', 0), g('y', 0), g('z', 0)) @ RZ(g('yaw', 0)) @ Matrix.Scale(S_, 4) @ TR(0, 0, .9) @ RX(g('flip', 0)) @ RY(g('roll', 0)) @ TR(0, 0, -.9)
        s.hips.matrix_local = TR(0, 0, .74 - g('cr', 0)) @ RX(g('hl', 0)); s.tor.matrix_local = RZ(g('tw', 0)) @ RX(g('ln', 0)) @ RY(g('sd', 0)); s.head.matrix_local = TR(0, 0, .74) @ RZ(g('hy', 0)) @ RX(-g('hp', 0)) @ RY(g('hr', 0))
        for k, sg in (('r', 1), ('l', -1)): f, a, e, w = (tuple(g(k + 'a', (0, .08, .1, 0))) + (0,))[:4]; u, el, ha = s.arm[k]; sx = -1 if k == 'r' else 1; u.matrix_local = TR(sx * .555, 0, .62) @ RX(-f) @ RY(sg * a); el.matrix_local = TR(0, 0, -.34) @ RX(-e); ha.matrix_local = TR(0, 0, -.32) @ RX(-w); f, a, c = g(k + 'l', (0, .03, 0)); h, kn = s.leg[k]; h.matrix_local = TR(sx * .19, 0, 0) @ RX(-f) @ RY(sg * a); kn.matrix_local = TR(0, 0, -.36) @ RX(c)
        s.tex.image = s.img[g('face', 'calm')]; s.tl = {}
        for k in ('r', 'l'):
            L = g('t' + k, 0.); tj, (st, cp) = s.wood[k]; vis = L > .02
            for o in (st, cp): o.hide_render = not vis
            tj.matrix_local = TR(0, 0, -.06); td = g('td' + k, g('td', None))
            if vis and td: R_h = s.hand(k).to_3x3().normalized().inverted() @ Vector(td).normalized(); tj.matrix_local = TR(0, 0, -.06) @ Vector((0, -1, 0)).rotation_difference(R_h).to_matrix().to_4x4()
            if vis: thin = g('tth', 1.); st.matrix_local = TR(0, -L / 2 + .12, 0) @ Matrix.Diagonal((thin, L, thin, 1)) @ RX(PI / 2); cp.matrix_local = TR(0, -L + .1, 0) @ Matrix.Scale(g('cup', 1.) if g('cup', 1.) > .02 else 1e-3, 4) @ RX(PI / 2); cp.hide_render = g('cup', 1.) < .02; s.tl[k] = L
        if s.sword:
            bl = g('blade', 0.); q = g('glow', 0.) * (bl > .02); setem(MATS['cy'], .95 * q); s.li.data.energy = 260 * q; s.li.hide_render = q < .02
            for o in s.steel: o.hide_render = bl < .02
            s.glow.hide_render = q < .02 or bl < .02; k_ = max(bl, .01); s.blade.matrix_local = TR(0, -.21 - .71 * k_, 0) @ Matrix.Diagonal((1, k_, 1, 1)); s.glow.matrix_local = TR(0, -.2 - .75 * k_, 0) @ Matrix.Diagonal((1, k_, 1, 1))
    def tip(s, a=.35, b=1.68): bpy.context.view_layer.update(); M = s.sw.matrix_world; return M @ Vector((0, -a, 0)), M @ Vector((0, -b, 0))
    def hand(s, k='r'):
        M = s.root.matrix_basis @ s.hips.matrix_basis @ s.tor.matrix_basis
        for j in s.arm[k]: M = M @ j.matrix_basis
        return M
    def ttip(s, k='r'): return s.hand(k) @ s.wood[k][0].matrix_basis @ Vector((0, -s.tl.get(k, .8) + (.140 if s.wood[k][1][1].hide_render else .0), 0))
    def at(s, j='head', o=(0, 0, .25)): bpy.context.view_layer.update(); return getattr(s, j).matrix_world @ Vector(o)
# ---------------------------------------------------------------- the Lamp Warden: 3.6 m of dark iron, its head is a street lantern
class Warden:
    def show(s, on=True):
        for o in s.parts + [s.li]: o.hide_render = not on
        s.on = on
    def __init__(s):
        A = mat('arm', '#2E3650', .32, .85); A2 = mat('arm2', '#48527A', .36, .8); C = mat('coat', '#6A3468', .85, bump=.4, bscale=40); G = mat('brass', '#B98A3A', .3, .95); s.parts = []; P = s.parts.append; s.root = joint('W'); s.hips = joint('wh', s.root, (0, 0, 1.36)); s.tor = joint('wt', s.hips)
        P(box('wt', (1.45, .85, 1.25), A, s.tor, (0, 0, .72), .16)); P(box('wb', (1.05, .7, .4), C, s.tor, (0, 0, .06), .1)); P(box('wp', (.95, .16, .72), A2, s.tor, (0, -.44, .82), .08)); P(cyl('wc', .17, .1, G, s.tor, (0, -.54, .84), .03, RX(PI / 2))); P(box('belt', (1.12, .78, .16), G, s.tor, (0, 0, .2), .03))
        for sx in (-1, 1): P(box('ct', (.5, .74, .62), C, s.hips, (sx * .28, .0, -.2), .06, RY(-sx * .10)))
        s.head = joint('whd', s.tor, (0, 0, 1.42)); P(cyl('neck', .2, .22, A, s.head, (0, 0, 0), .04)); P(lathe('base', [(.3, .08), (.42, .12), (.42, .2), (.34, .24)], G, s.head, (0, 0, 0), 6, RZ(PI / 6), False)); s.glass = lathe('glass', [(.31, .24), (.44, .98)], mat('fire', '#FFB347', .25, emis=7., ecol='#FF8A24'), s.head, (0, 0, 0), 6, RZ(PI / 6), False); P(s.glass)
        P(lathe('cap', [(.56, .98), (.56, 1.05), (.16, 1.34), (.12, 1.46), (.02, 1.5)], A, s.head, (0, 0, 0), 6, RZ(PI / 6), False)); [P(box('bar', (.045, .045, .78), A, s.head, (.392 * math.sin(a), -.392 * math.cos(a), .61), .01, RZ(a) @ RX(-.0) @ RX(.172))) for a in [i * PI / 3 + PI / 6 for i in range(6)]]
        K = mat('eye', '#000000', 1., spec=0.); K.node_tree.nodes[K['_b']].inputs['Base Color'].default_value = (0, 0, 0, 1); s.eyes = [box('eye', (.2, .05, .085), K, s.head, (sx * .125, -.37, .66), .02, RY(-sx * .42)) for sx in (-1, 1)] + [box('mth', (.055, .05, .10 + .05 * (i % 2)), K, s.head, (-.15 + i * .075, -.335, .44), .012) for i in range(5)]; s.parts += s.eyes; s.eye0 = [o.matrix_basis.copy() for o in s.eyes]; s.hole = sph('hole', 1., K, s.head, (0, -.33, .42), (.2, .05, .15)); s.parts.append(s.hole); s.li = light('hl', 'POINT', (0, -.75, .6), 300, '#FF8A2E', .3, s.head)
        s.arm, s.leg = {}, {}
        for k, sx in (('r', -1), ('l', 1)):
            u = joint('wu' + k, s.tor, (sx * .98, 0, 1.16)); P(sph('pad', .48, A2, u, (sx * .04, 0, .06), (1, 1, .82))); P(cyl('rim', .47, .07, G, u, (sx * .04, 0, -.06), .02)); P(box('ua', (.42, .44, .72), C, u, (0, 0, -.4), .1)); e = joint('wl' + k, u, (0, 0, -.76)); P(sph('elb', .24, A, e, (0, 0, 0))); P(box('la', (.5, .5, .7), A, e, (0, 0, -.4), .12)); P(box('cuf', (.56, .56, .12), G, e, (0, 0, -.62), .03)); h = joint('wf' + k, e, (0, 0, -.88)); P(box('fist', (.48, .5, .42), A2, h, (0, 0, 0), .12)); s.arm[k] = (u, e, h)
            t = joint('wg' + k, s.hips, (sx * .4, 0, 0)); P(box('ul', (.5, .54, .66), A, t, (0, 0, -.28), .1)); c = joint('wk' + k, t, (0, 0, -.64)); P(sph('kn', .27, A2, c, (0, -.08, 0))); P(box('ll', (.52, .56, .62), A, c, (0, 0, -.32), .1)); P(box('bt', (.62, .92, .26), A2, c, (0, -.14, -.6), .08)); s.leg[k] = (t, c)
        n1 = len(s.parts); s.pole = joint('pole', s.root); P(cyl('po', .085, 3.7, A, s.pole, (0, 0, 0), .02)); P(lathe('club', [(.12, 1.3), (.34, 1.42), (.42, 1.55), (.42, 1.95), (.3, 2.1), (.12, 2.16)], A2, s.pole, (0, 0, 0), 8, None, False)); P(cyl('cb', .44, .12, G, s.pole, (0, 0, 1.75), .03)); P(cyl('kn2', .15, .16, G, s.pole, (0, 0, -1.85), .05)); s.rest = {}; s.polep = s.parts[n1:]
    def pose(s, p):
        g = p.get; s.root.matrix_local = TR(g('x', 0), g('y', 0), g('z', 0)) @ RZ(g('yaw', 0)) @ Matrix.Scale(g('size', 1.), 4); s.hips.matrix_local = TR(0, 0, 1.36 - g('cr', 0)); s.tor.matrix_local = RZ(g('tw', 0)) @ RX(g('ln', 0)) @ RY(g('sd', 0)); s.head.matrix_local = TR(0, 0, 1.42) @ RZ(g('hy', 0)) @ RX(-g('hp', 0)) @ RY(g('hr', 0)) @ Matrix.Scale(g('hs', 1.), 4)
        mo, ey = g('mo', 0.), g('ey', 0.); s.hole.matrix_local = TR(0, -.335, .42 - .03 * mo) @ Matrix.Diagonal((.10 + .13 * min(mo, 1.), .05, .02 + .17 * mo, 1)); s.hole.hide_render = mo < .05
        for i, (o, M) in enumerate(zip(s.eyes, s.eye0)): o.matrix_local = (TR(M.translation + Vector((0, 0, .07 * ey))) @ RY((1 if i == 0 else -1) * .42 * (1 - min(1., abs(ey))) * (1 if True else 0)) @ Matrix.Diagonal((1 - .25 * ey, 1, 1 + 1.6 * ey, 1)) if ey > 0 else M) if i < 2 else M @ Matrix.Scale(1. if mo < .05 else 1e-3, 4)
        for k, sg in (('r', 1), ('l', -1)): f, a, e = g(k + 'a', (0, .15, .3)); u, el, h = s.arm[k]; sx = -1 if k == 'r' else 1; u.matrix_local = TR(sx * .98, 0, 1.16) @ RX(-f) @ RY(sg * a); el.matrix_local = TR(0, 0, -.76) @ RX(-e); f, a, c = g(k + 'l', (0, .06, 0)); t, kn = s.leg[k]; t.matrix_local = TR(sx * .4, 0, 0) @ RX(-f) @ RY(sg * a); kn.matrix_local = TR(0, 0, -.64) @ RX(c)
        q = g('fire', 1.); bl = g('blue', 0.); fc = tuple(a + (b - a) * bl for a, b in zip((1., .50, .10), (.05, .30, 1.))); setem(MATS['fire'], 3.1 * q * (1 - .25 * bl), '#%02X%02X%02X' % tuple(int(v * 255) for v in fc)); MATS['fire'].node_tree.nodes[MATS['fire']['_b']].inputs['Base Color'].default_value = hexc('#%02X%02X%02X' % tuple(int(v * 255) for v in fc)); s.li.data.energy = 320 * q; s.li.data.color = fc
        s.pd = None
        if g('nopole', 0):
            for o in s.polep: o.hide_render = True
        if 'pd' in p:                                                 # swung like an axe: pd = its angle over the ground in front, in the fighting plane
            bpy.context.view_layer.update(); R = s.root.matrix_world.inverted(); mid = sum((R @ s.arm[k][2].matrix_world.translation for k in 'lr'), Vector()) / 2; d = Vector((g('px', 0.), -math.cos(p['pd']), math.sin(p['pd']))).normalized(); c = mid + d * 1.35; s.pole.matrix_local = TR(c) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); s.pd = (s.root.matrix_world @ mid, (s.root.matrix_world.to_3x3() @ d).normalized())
        else:                                                         # the pole runs through both fists
            bpy.context.view_layer.update(); R = s.root.matrix_world.inverted(); a, b = (R @ s.arm[k][2].matrix_world.translation for k in ('l', 'r')); d = (b - a) if (b - a).length > .3 else Vector((0, -1, 0)); s.pole.matrix_local = TR(a + d.normalized() * 1.15) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
# ---------------------------------------------------------------- effects
FX = []
def clear_fx():
    for o in FX: me = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(me) if me and me.users == 0 else None
    FX.clear()
def fx(o): FX.append(o); return o
CYT = mat('trail', '#0B7FE0', .5, emis=.95, ecol='#0088FF'); CYW = mat('trailw', '#BFF1FF', .5, emis=3.2, ecol='#49C8FF')
def ribbon(A, B, m):
    """strip between two moving points"""
    if len(A) < 2: return
    V = [tuple(v) for p in zip(A, B) for v in p]; F = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(A) - 1)]; me = bpy.data.meshes.new('rb'); me.from_pydata(V, [], F); fx(obj('rb', me, m))
def debris(c, u, n=22, seed=0, v=6., m=None, s=1., life=1.6):
    if not (0 <= u < life): return
    rg = np.random.default_rng(seed); m = m or mat('rock', '#5A6280', .6, bump=.3, bscale=9)
    for i in range(n):
        a = rg.uniform(0, 2 * PI); h = rg.uniform(.25, 1.) * v * .6; up = rg.uniform(.4, 1.1) * v; z = c[2] + up * u - 8. * u * u; r = rg.uniform(.07, .3) * s
        if z < -.1: continue
        fx(box('d', (r, r * .8, r * .7), m, None, (c[0] + math.cos(a) * h * u, c[1] + math.sin(a) * h * u, max(z, r * .3)), .02, RX(u * rg.uniform(3, 12)) @ RZ(i), 2))
def sparks(c, u, n=26, seed=0, v=9., m=None, life=.6):
    if not (0 <= u < life): return
    rg = np.random.default_rng(seed); m = m or CYW
    for i in range(n):
        d = Vector(rg.normal(0, 1, 3)); d.z = abs(d.z) * .8; d.normalize(); q = rg.uniform(.4, 1.) * v; p = Vector(c) + d * q * u * (1 - .4 * u / life) - Vector((0, 0, 4 * u * u)); L = .5 * (1 - u / life) * rg.uniform(.5, 1.2) + .02; w = .035 * (1 - u / life) + .006; fx(box('sp', (w, w, L), m, None, p, 0, d.to_track_quat('Z', 'Y').to_matrix().to_4x4()))
def puffs(c, u, n=12, seed=0, r=1.7, life=.75, s=1.):
    if not (0 <= u < life): return
    rg = np.random.default_rng(seed); m = soft(mat('dust', '#7C88AE', 1.), .55)
    for i in range(n * 2): a = i / n * PI + rg.uniform(-.2, .2); k = 1 - (1 - u / life) ** 3; q = r * k * rg.uniform(.55, 1.25); z = .22 * math.sin(clamp(u / life) * PI) * rg.uniform(.4, 1.2) * s * (1 - .4 * k) + .01; fx(sph('pf', z, m, None, (c[0] + math.cos(a) * q, c[1] + math.sin(a) * q, c[2] + .12 + .5 * k * rg.uniform(.1, .8))))
def cracks(c, k, seed=0, s=1., m=None):
    if k <= .02: return
    rg = np.random.default_rng(seed); m = m or mat('crk', '#0B0C14', .9)
    for i in range(9):
        a = i / 9 * 2 * PI + rg.uniform(-.2, .2); x, y = c[0], c[1]
        for j in range(4): L = rg.uniform(.3, .6) * s * k; a2 = a + rg.uniform(-.55, .55); x2, y2 = x + math.cos(a2) * L, y + math.sin(a2) * L; fx(box('ck', (L * 1.1, (.13 - .028 * j) * s, .02), m, None, ((x + x2) / 2, (y + y2) / 2, .012), 0, RZ(a2))); x, y = x2, y2
CAM = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); COL.objects.link(CAM); SC.camera = CAM; CAM.data.sensor_fit = 'VERTICAL'; CAM.data.clip_end = 400
def camera(eye, tgt, fov=50, roll=0., key=1., rim=1., keyside=1.2):
    e, t = Vector(eye), Vector(tgt); d = (t - e).normalized(); M = d.to_track_quat('-Z', 'Y').to_matrix().to_4x4(); CAM.matrix_world = TR(e) @ M @ RZ(roll); CAM.data.angle = math.radians(fov); r = d.cross(Vector((0, 0, 1))).normalized()
    k = e + r * keyside + Vector((0, 0, 1.6)); KEY.matrix_world = TR(k) @ (t - k).to_track_quat('-Z', 'Y').to_matrix().to_4x4(); KEY.data.energy = 14 * (t - k).length_squared * key; q = t - d * -5. + r * -2.6 + Vector((0, 0, 3.4)); RIM.matrix_world = TR(q) @ (t - q).to_track_quat('-Z', 'Y').to_matrix().to_4x4(); RIM.data.energy = 520 * rim
def gpu():
    """OptiX/CUDA when there is a card (his PC), otherwise the processor"""
    try: pr = bpy.context.preferences.addons['cycles'].preferences
    except Exception: return 'CPU'
    for t in ('OPTIX', 'CUDA'):
        try:
            pr.compute_device_type = t; (getattr(pr, 'refresh_devices', None) or pr.get_devices)(); ds = [d for d in pr.devices if d.type == t]
            if ds:
                for d in pr.devices: d.use = d.type == t
                print('device', t, [d.name for d in ds], flush=True); return t
        except Exception as e: print('gpu', t, e)
    return 'CPU'
def setup(w=540, h=960, spp=20):
    r = SC.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100; c = SC.cycles; dev = gpu(); c.device = 'GPU' if dev != 'CPU' else 'CPU'; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .12; c.use_denoising = True; c.denoising_prefilter = 'FAST'; c.use_light_tree = False; c.denoiser = 'OPTIX' if dev == 'OPTIX' else 'OPENIMAGEDENOISE'; c.max_bounces = 3; c.diffuse_bounces = 1; c.glossy_bounces = 2; c.transmission_bounces = 0; c.transparent_max_bounces = 8; c.sample_clamp_indirect = 2.; c.sample_clamp_direct = 12.; c.caustics_reflective = c.caustics_refractive = False; r.use_persistent_data = True; r.use_motion_blur = False
    SC.view_settings.view_transform = 'AgX'; SC.view_settings.look = 'AgX - Medium High Contrast'; SC.view_settings.exposure = .55; r.image_settings.file_format = 'PNG'; r.image_settings.compression = 15; r.threads_mode = 'FIXED'; r.threads = int(os.environ.get("THR", "2"))
