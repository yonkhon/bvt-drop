"""Blockville Tales cast (young-adult versions) built from code in Blender 5.3.
Rigid-parented R15-style rig: each body part and outfit piece follows a bone, so poses and
animation are just bone rotations. Faces are swappable PNG decals projected on the head.

    import cast; cast.reset(); j = cast.build('jake', loc=(0,0,0)); cast.pose(j, {...}); cast.set_face(j, 'smile')
"""
import bpy, bmesh, math, os
from mathutils import Vector, Euler, Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
FACES = os.path.join(HERE, 'faces')

# ---------------------------------------------------------------- proportions (metres)
LEG = .95; TH = .82; TW = .74; TD = .38; AW = .3; HEAD_W = .5; HEAD_H = .48
HIP_Y = LEG; NECK_Y = LEG + TH; HEAD_C = NECK_Y + .04 + HEAD_H / 2

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)

# ---------------------------------------------------------------- materials
_MATS = {}
def mat(name, col, rough=.6, metal=0., sheen=0., coat=0., noise=0., noise_scale=40., emis=0.):
    key = (name, col, rough, noise)
    if key in _MATS: return _MATS[key]
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    c = tuple(int(col[i:i+2], 16) / 255 for i in (1, 3, 5))
    lin = tuple(x ** 2.2 for x in c) + (1,)
    b.inputs['Base Color'].default_value = lin
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if coat: b.inputs['Coat Weight'].default_value = coat
    if sheen: b.inputs['Sheen Weight'].default_value = sheen
    if emis:
        b.inputs['Emission Color'].default_value = lin; b.inputs['Emission Strength'].default_value = emis
    if noise:   # subtle fabric / knit / denim variation
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = noise_scale; n.inputs['Detail'].default_value = 6
        r = nt.nodes.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = 1 - noise; r.inputs['To Max'].default_value = 1 + noise * .6
        mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.blend_type = 'MULTIPLY'; mix.inputs['Factor'].default_value = 1.
        nt.links.new(n.outputs['Fac'], r.inputs['Value'])
        mix.inputs['A'].default_value = lin
        comb = nt.nodes.new('ShaderNodeCombineColor')
        for k in ('Red', 'Green', 'Blue'): nt.links.new(r.outputs['Result'], comb.inputs[k])
        nt.links.new(comb.outputs['Color'], mix.inputs['B'])
        nt.links.new(mix.outputs['Result'], b.inputs['Base Color'])
        bump = nt.nodes.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = .15
        nt.links.new(n.outputs['Fac'], bump.inputs['Height']); nt.links.new(bump.outputs['Normal'], b.inputs['Normal'])
    _MATS[key] = m
    return m

# ---------------------------------------------------------------- primitives
def _obj(me, name, m=None):
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    if m: o.data.materials.append(m)
    return o

def rbox(name, size, loc, m, bevel=.05, seg=4, rot=(0, 0, 0), smooth=True):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.)
    bmesh.ops.scale(bm, vec=Vector(size), verts=bm.verts)
    bm.to_mesh(me); bm.free()
    o = _obj(me, name, m); o.location = loc; o.rotation_euler = rot
    if bevel:
        md = o.modifiers.new('bev', 'BEVEL'); md.width = min(bevel, min(size) * .49); md.segments = seg; md.limit_method = 'NONE'
    if smooth:
        for p in o.data.polygons: p.use_smooth = True
        o.modifiers.new('wn', 'WEIGHTED_NORMAL')
    return o

def sphere(name, r, loc, m, scale=(1, 1, 1), seg=24):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r)
    bm.to_mesh(me); bm.free()
    o = _obj(me, name, m); o.location = loc; o.scale = scale
    for p in o.data.polygons: p.use_smooth = True
    return o

def cyl(name, r1, r2, h, loc, m, rot=(0, 0, 0), seg=32, bevel=0., caps=True):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=caps, segments=seg, radius1=r1, radius2=r2, depth=h)
    bm.to_mesh(me); bm.free()
    o = _obj(me, name, m); o.location = loc; o.rotation_euler = rot
    for p in o.data.polygons: p.use_smooth = True
    if bevel:
        md = o.modifiers.new('bev', 'BEVEL'); md.width = bevel; md.segments = 4; md.limit_method = 'ANGLE'
    return o

def torus(name, R, r, loc, m, rot=(0, 0, 0), scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=rot, major_segments=40, minor_segments=12)
    o = bpy.context.active_object; o.name = name; o.scale = scale
    o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = True
    return o

def tube(name, pts, m, r0, r1, res=16):
    """tapered lock of hair / strap along a smooth curve through pts"""
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1.; cu.bevel_resolution = 4; cu.resolution_u = res
    sp = cu.splines.new('NURBS'); sp.points.add(len(pts) - 1); sp.use_endpoint_u = True; sp.order_u = min(4, len(pts))
    for i, p in enumerate(pts):
        sp.points[i].co = (*p, 1.); sp.points[i].radius = r0 + (r1 - r0) * i / (len(pts) - 1)
    o = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(o); o.data.materials.append(m)
    cu.use_fill_caps = True
    return o

# ---------------------------------------------------------------- rig
BONES = {  # name: (head, tail, parent)
 'hips':    ((0, 0, HIP_Y - .2), (0, 0, HIP_Y), None),
 'spine':   ((0, 0, HIP_Y), (0, 0, NECK_Y), 'hips'),
 'head':    ((0, 0, NECK_Y), (0, 0, NECK_Y + HEAD_H + .1), 'spine'),
 'arm.L':   ((TW / 2 + AW / 2 + .01, 0, NECK_Y - .1), (TW / 2 + AW / 2 + .01, 0, NECK_Y - .5), 'spine'),
 'fore.L':  ((TW / 2 + AW / 2 + .01, 0, NECK_Y - .5), (TW / 2 + AW / 2 + .01, 0, NECK_Y - .92), 'arm.L'),
 'arm.R':   ((-(TW / 2 + AW / 2 + .01), 0, NECK_Y - .1), (-(TW / 2 + AW / 2 + .01), 0, NECK_Y - .5), 'spine'),
 'fore.R':  ((-(TW / 2 + AW / 2 + .01), 0, NECK_Y - .5), (-(TW / 2 + AW / 2 + .01), 0, NECK_Y - .92), 'arm.R'),
 'thigh.L': ((.18, 0, HIP_Y), (.18, 0, HIP_Y / 2), 'hips'),
 'shin.L':  ((.18, 0, HIP_Y / 2), (.18, 0, .02), 'thigh.L'),
 'thigh.R': ((-.18, 0, HIP_Y), (-.18, 0, HIP_Y / 2), 'hips'),
 'shin.R':  ((-.18, 0, HIP_Y / 2), (-.18, 0, .02), 'thigh.R'),
}

def make_rig(name):
    arm = bpy.data.armatures.new(name + '_rig'); rig = bpy.data.objects.new(name, arm)
    bpy.context.scene.collection.objects.link(rig)
    bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='EDIT')
    for bn, (h, t, par) in BONES.items():
        b = arm.edit_bones.new(bn); b.head = h; b.tail = t
        if par: b.parent = arm.edit_bones[par]; b.use_connect = False
    bpy.ops.object.mode_set(mode='OBJECT')
    rig.show_in_front = False; rig.hide_render = True
    return rig

def attach(o, rig, bone):
    """rigid-parent an object (built in rest-pose world space) to a bone, keeping its place"""
    mw = Matrix.LocRotScale(o.location, o.rotation_euler, o.scale) if o.parent is None else o.matrix_world.copy()
    o.parent = rig; o.parent_type = 'BONE'; o.parent_bone = bone
    bpy.context.view_layer.update()
    o.matrix_world = mw

# ---------------------------------------------------------------- body and face
def face_material(name, skin):
    m = bpy.data.materials.new(name + '_skin'); m.use_nodes = True; nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    c = tuple((int(skin[i:i+2], 16) / 255) ** 2.2 for i in (1, 3, 5)) + (1,)
    b.inputs['Roughness'].default_value = .45; b.inputs['Coat Weight'].default_value = .15
    b.inputs['Subsurface Weight'].default_value = .05
    tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(tc.outputs['Object'], sep.inputs['Vector'])
    u = nt.nodes.new('ShaderNodeMath'); u.operation = 'MULTIPLY_ADD'; u.inputs[1].default_value = -1 / HEAD_W; u.inputs[2].default_value = .5
    v = nt.nodes.new('ShaderNodeMath'); v.operation = 'MULTIPLY_ADD'; v.inputs[1].default_value = 1 / HEAD_H; v.inputs[2].default_value = .5
    nt.links.new(sep.outputs['X'], u.inputs[0]); nt.links.new(sep.outputs['Z'], v.inputs[0])
    uv = nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(u.outputs[0], uv.inputs['X']); nt.links.new(v.outputs[0], uv.inputs['Y'])
    img = nt.nodes.new('ShaderNodeTexImage'); img.name = 'FACE'; img.extension = 'CLIP'; img.interpolation = 'Cubic'
    img.image = bpy.data.images.load(os.path.join(FACES, 'neutral.png'), check_existing=True)
    nt.links.new(uv.outputs['Vector'], img.inputs['Vector'])
    front = nt.nodes.new('ShaderNodeMath'); front.operation = 'LESS_THAN'; front.inputs[1].default_value = 0.
    nt.links.new(sep.outputs['Y'], front.inputs[0])
    a = nt.nodes.new('ShaderNodeMath'); a.operation = 'MULTIPLY'
    nt.links.new(img.outputs['Alpha'], a.inputs[0]); nt.links.new(front.outputs[0], a.inputs[1])
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.inputs['A'].default_value = c
    nt.links.new(a.outputs[0], mix.inputs['Factor']); nt.links.new(img.outputs['Color'], mix.inputs['B'])
    nt.links.new(mix.outputs['Result'], b.inputs['Base Color'])
    return m

def set_face(rig, expr):
    m = rig['face_mat']; img = bpy.data.materials[m].node_tree.nodes['FACE']
    img.image = bpy.data.images.load(os.path.join(FACES, expr + '.png'), check_existing=True)

def body(rig, name, skin):
    sk = mat(name + 'skinb', skin, .45)
    fm = face_material(name, skin); rig['face_mat'] = fm.name
    # head: rounded cylinder like a Roblox head (local origin at its centre so the face projects)
    h = cyl(name + '_head', HEAD_W / 2, HEAD_W / 2, HEAD_H, (0, 0, HEAD_C), fm, bevel=.09, seg=48)
    attach(h, rig, 'head')
    neck = cyl(name + '_neck', .1, .1, .12, (0, 0, NECK_Y + .02), sk); attach(neck, rig, 'head')
    # hands (skin) on the forearms
    for s, sd in (('L', 1), ('R', -1)):
        x = sd * (TW / 2 + AW / 2 + .01)
        hand = rbox(f'{name}_hand.{s}', (AW * .92, AW * .92, .2), (x, 0, NECK_Y - .86), sk, bevel=.06)
        attach(hand, rig, 'fore.' + s)
    return sk

def limb_set(rig, name, m_top, m_sleeve, m_fore, m_pants, m_shoe, sleeve_len='long', torso=True):
    if torso:
        t = rbox(name + '_torso', (TW, TD, TH), (0, 0, HIP_Y + TH / 2), m_top, bevel=.07); attach(t, rig, 'spine')
    for s, sd in (('L', 1), ('R', -1)):
        x = sd * (TW / 2 + AW / 2 + .01)
        ua = rbox(f'{name}_uarm.{s}', (AW, AW, .44), (x, 0, NECK_Y - .3), m_sleeve, bevel=.07); attach(ua, rig, 'arm.' + s)
        fa = rbox(f'{name}_farm.{s}', (AW * .96, AW * .96, .38), (x, 0, NECK_Y - .66), m_fore, bevel=.07); attach(fa, rig, 'fore.' + s)
        th = rbox(f'{name}_thigh.{s}', (.35, .36, LEG / 2 + .04), (sd * .18, 0, HIP_Y * .74), m_pants, bevel=.07); attach(th, rig, 'thigh.' + s)
        sh = rbox(f'{name}_shin.{s}', (.34, .35, LEG / 2 - .14), (sd * .18, 0, LEG * .3), m_pants, bevel=.07); attach(sh, rig, 'shin.' + s)
        if m_shoe:
            sho = rbox(f'{name}_shoe.{s}', (.37, .46, .2), (sd * .18, -.04, .1), m_shoe, bevel=.08); attach(sho, rig, 'shin.' + s)
    hip = rbox(name + '_pelvis', (TW, TD, .24), (0, 0, HIP_Y - .08), m_pants, bevel=.07); attach(hip, rig, 'hips')

def glasses(rig, name, round_=False):
    gm = mat('frame', '#151518', .3, metal=.6); lens = mat('lens', '#DDE6F0', .05)
    lens.blend_method = 'BLEND' if hasattr(lens, 'blend_method') else None
    b = lens.node_tree.nodes['Principled BSDF']; b.inputs['Alpha'].default_value = .18
    y = -HEAD_W / 2 - .025; z = HEAD_C + .03
    parts = []
    for sx in (-1, 1):
        if round_:
            parts.append(torus(f'{name}_rim{sx}', .072, .011, (sx * .1, y, z), gm, rot=(math.pi / 2, 0, 0)))
        else:
            parts.append(torus(f'{name}_rim{sx}', .075, .009, (sx * .1, y, z), gm, rot=(math.pi / 2, 0, 0), scale=(1.25, .7, 1)))
        parts.append(cyl(f'{name}_lens{sx}', .068, .068, .004, (sx * .1, y, z), lens, rot=(math.pi / 2, 0, 0)))
        parts.append(rbox(f'{name}_temple{sx}', (.012, .26, .012), (sx * .245, y + .13, z + .01), gm, bevel=0))
    parts.append(cyl(name + '_bridge', .008, .008, .06, (0, y, z + .01), gm, rot=(0, math.pi / 2, 0)))
    for p in parts: attach(p, rig, 'head')

# ---------------------------------------------------------------- hair
def hair_cap(name, m, front=.0, back_drop=.1):
    """shell over the top/back of the head, leaving the face clear"""
    o = sphere(name + '_cap', 1., (0, .02, HEAD_C + .05), m, scale=(HEAD_W / 2 + .035, HEAD_W / 2 + .035, HEAD_H / 2 + .07), seg=40)
    # trim the front lower part so the face shows: boolean with a box
    cut = rbox(name + '_cut', (1, .5, .5), (0, -.3 - front, HEAD_C - .2), None, bevel=0, smooth=False)
    md = o.modifiers.new('cut', 'BOOLEAN'); md.object = cut; md.operation = 'DIFFERENCE'; md.solver = 'EXACT'
    cut.hide_render = True; cut.hide_viewport = True
    return o, cut

def hair_jake(rig, name):
    m = mat('hair_black', '#141417', .42, coat=.1)
    cap, cut = hair_cap(name, m, front=.03); attach(cap, rig, 'head'); attach(cut, rig, 'head')
    top = HEAD_C + HEAD_H / 2 + .05
    locks = [  # messy anime fringe + spikes: (start, mid, end, r)
        ((-.12, -.18, top - .02), (-.16, -.27, top - .12), (-.12, -.29, top - .23), .055),
        ((0, -.2, top), (.01, -.29, top - .12), (-.02, -.3, top - .25), .06),
        ((.12, -.18, top - .02), (.15, -.27, top - .12), (.1, -.29, top - .22), .055),
        ((.2, -.1, top - .04), (.27, -.16, top - .16), (.27, -.12, top - .3), .05),
        ((-.2, -.1, top - .04), (-.27, -.16, top - .16), (-.27, -.12, top - .3), .05),
        ((-.06, .05, top + .03), (-.12, .1, top + .1), (-.2, .14, top + .1), .055),
        ((.08, .04, top + .03), (.14, .1, top + .11), (.24, .12, top + .08), .055),
        ((0, .18, top - .02), (0, .3, top - .06), (.02, .36, top - .18), .06),
        ((-.18, .16, top - .1), (-.25, .25, top - .2), (-.26, .26, top - .32), .05),
        ((.18, .16, top - .1), (.25, .25, top - .2), (.26, .26, top - .32), .05),
    ]
    for i, (a, b, c, r) in enumerate(locks):
        t = tube(f'{name}_lock{i}', [a, b, c], m, r, .006); attach(t, rig, 'head')

def hair_emma(rig, name):
    m = mat('hair_red', '#9E2E16', .45, coat=.1)
    cap, cut = hair_cap(name, m, front=.05); attach(cap, rig, 'head'); attach(cut, rig, 'head')
    top = HEAD_C + HEAD_H / 2 + .05
    bangs = [((-.2, -.17, top - .02), (-.05, -.29, top - .1), (.12, -.29, top - .14), .07),
             ((.18, -.15, top - .05), (.25, -.24, top - .18), (.24, -.22, top - .32), .05),
             ((-.22, -.14, top - .06), (-.27, -.2, top - .2), (-.25, -.16, top - .36), .045)]
    for i, (a, b, c, r) in enumerate(bangs):
        attach(tube(f'{name}_bang{i}', [a, b, c], m, r, .012), rig, 'head')
    tie = torus(name + '_tie', .07, .025, (0, .25, top - .06), mat('tie', '#1A1A1E', .5), rot=(math.radians(60), 0, 0))
    attach(tie, rig, 'head')
    pony = tube(name + '_pony', [(0, .27, top - .05), (.05, .4, top - .06), (.16, .46, top - .28), (.22, .4, top - .52), (.2, .32, top - .7)], m, .11, .03)
    attach(pony, rig, 'head')

def hair_mira(rig, name):
    m = mat('hair_ink', '#121216', .42, coat=.1)
    cap, cut = hair_cap(name, m, front=.06); attach(cap, rig, 'head'); attach(cut, rig, 'head')
    top = HEAD_C + HEAD_H / 2 + .05
    for i in range(7):   # blunt fringe made of soft locks
        x = -.21 + i * .07
        attach(tube(f'{name}_fringe{i}', [(x * .8, -.12, top), (x, -.27, top - .07), (x, -.285, top - .17)], m, .045, .03), rig, 'head')
    back = rbox(name + '_back', (HEAD_W + .1, .14, .95), (0, .2, top - .5), m, bevel=.06); attach(back, rig, 'head')
    for sx in (-1, 1):
        side = rbox(f'{name}_side{sx}', (.1, .2, .78), (sx * (HEAD_W / 2 + .04), -.05, top - .44), m, bevel=.045); attach(side, rig, 'head')

# ---------------------------------------------------------------- outfits
def outfit_jake(rig, name):
    knit = mat('turtleneck', '#18181C', .9, noise=.25, noise_scale=90)
    leather = mat('leather', '#0E0E11', .32, coat=.5, noise=.12, noise_scale=20)
    jeans = mat('black_jeans', '#1E2128', .85, noise=.3, noise_scale=120)
    boot = mat('boot', '#2A1E18', .45, coat=.3)
    limb_set(rig, name, knit, leather, leather, jeans, boot)
    # turtleneck roll
    attach(torus(name + '_roll', .13, .055, (0, 0, NECK_Y + .03), knit), rig, 'spine')
    # open leather jacket: back + two front panels with a gap + lapels + hem
    attach(rbox(name + '_jback', (TW + .06, .05, TH + .06), (0, TD / 2 + .01, HIP_Y + TH / 2 - .02), leather, bevel=.03), rig, 'spine')
    for sx in (-1, 1):
        attach(rbox(f'{name}_jfront{sx}', (TW / 2 - .06, .05, TH + .06), (sx * (TW / 4 + .03), -TD / 2 - .01, HIP_Y + TH / 2 - .02), leather, bevel=.03), rig, 'spine')
        attach(rbox(f'{name}_jside{sx}', (.05, TD + .06, TH + .06), (sx * (TW / 2 + .02), 0, HIP_Y + TH / 2 - .02), leather, bevel=.03), rig, 'spine')
        lap = rbox(f'{name}_lapel{sx}', (.13, .035, .3), (sx * .14, -TD / 2 - .045, NECK_Y - .16), leather, bevel=.015, rot=(0, sx * .35, 0))
        attach(lap, rig, 'spine')
        attach(rbox(f'{name}_shoulder{sx}', (TW / 2 + .02, TD + .06, .06), (sx * TW / 4, 0, NECK_Y + .01), leather, bevel=.025), rig, 'spine')
    # zip line and pocket details
    for sx in (-1, 1):
        attach(rbox(f'{name}_pocket{sx}', (.16, .01, .035), (sx * .2, -TD / 2 - .04, HIP_Y + .22), mat('zip', '#7A7A80', .3, metal=.9), bevel=.004), rig, 'spine')
    hair_jake(rig, name); glasses(rig, name, round_=False)

def outfit_emma(rig, name):
    hood = mat('hoodie', '#16171C', .85, noise=.2, noise_scale=70)
    tee = mat('tee', '#ECE8E2', .8, noise=.1)
    jeans = mat('dark_jeans', '#1C2433', .85, noise=.3, noise_scale=120)
    boot = mat('tan_boot', '#7A5634', .55, noise=.15)
    limb_set(rig, name, tee, hood, hood, jeans, boot)
    attach(rbox(name + '_hback', (TW + .06, .05, TH + .04), (0, TD / 2 + .01, HIP_Y + TH / 2 - .02), hood, bevel=.03), rig, 'spine')
    for sx in (-1, 1):
        attach(rbox(f'{name}_hfront{sx}', (TW / 2 - .1, .05, TH + .04), (sx * (TW / 4 + .05), -TD / 2 - .01, HIP_Y + TH / 2 - .02), hood, bevel=.03), rig, 'spine')
        attach(rbox(f'{name}_hside{sx}', (.05, TD + .06, TH + .04), (sx * (TW / 2 + .02), 0, HIP_Y + TH / 2 - .02), hood, bevel=.03), rig, 'spine')
        attach(rbox(f'{name}_hshoulder{sx}', (TW / 2 + .02, TD + .06, .06), (sx * TW / 4, 0, NECK_Y + .01), hood, bevel=.025), rig, 'spine')
        attach(tube(f'{name}_string{sx}', [(sx * .1, -TD / 2 - .05, NECK_Y - .02), (sx * .11, -TD / 2 - .06, NECK_Y - .2), (sx * .1, -TD / 2 - .06, NECK_Y - .34)], mat('string', '#F2F0EC', .6), .012, .01), rig, 'spine')
    attach(torus(name + '_hood', .2, .07, (0, .1, NECK_Y + .02), hood, scale=(1, 1.1, .8)), rig, 'spine')
    attach(rbox(name + '_belt', (TW + .02, TD + .02, .06), (0, 0, HIP_Y + .02), mat('belt', '#141414', .4), bevel=.01), rig, 'hips')
    hair_emma(rig, name)

def outfit_mira(rig, name):
    dress = mat('dress_white', '#F4F2EE', .7, sheen=.6, noise=.06, noise_scale=30)
    tights = mat('tights', '#E9C3A2', .5)
    shoe = mat('flats', '#D86A7A', .4, coat=.4)
    limb_set(rig, name, dress, dress, None, tights, shoe)
    # forearms bare (skin): swap the forearm material
    for s in ('L', 'R'):
        o = bpy.data.objects[f'{name}_farm.{s}']; o.data.materials.clear(); o.data.materials.append(bpy.data.materials[name + 'skinb'])
    # long flared skirt with soft folds
    sk = cyl(name + '_skirt', .62, .4, HIP_Y - .2, (0, 0, (HIP_Y + .18) / 2 + .06), dress, seg=64, caps=False)
    sk.rotation_euler = (0, 0, 0)
    tex = bpy.data.textures.new(name + '_folds', 'WOOD'); tex.wood_type = 'RINGS'; tex.noise_scale = .5
    sub = sk.modifiers.new('sub', 'SUBSURF'); sub.levels = 1; sub.render_levels = 2
    md = sk.modifiers.new('folds', 'DISPLACE'); md.texture = tex; md.strength = .04; md.texture_coords = 'LOCAL'
    sol = sk.modifiers.new('thick', 'SOLIDIFY'); sol.thickness = .015
    attach(sk, rig, 'hips')
    attach(rbox(name + '_sash', (TW + .03, TD + .03, .07), (0, 0, HIP_Y + .06), mat('sash', '#1B1B20', .4), bevel=.02), rig, 'spine')
    for sx in (-1, 1):  # puff sleeves
        attach(sphere(f'{name}_puff{sx}', .2, (sx * (TW / 2 + AW / 2 + .01), 0, NECK_Y - .12), dress, scale=(1, 1, .9)), rig, 'arm.' + ('L' if sx > 0 else 'R'))
    hair_mira(rig, name); glasses(rig, name, round_=True)

LOOKS = {'jake': ('#F2C9A0', outfit_jake), 'emma': ('#F2C9A0', outfit_emma), 'mira': ('#F4D2B4', outfit_mira)}

def build(who, loc=(0, 0, 0), yaw=0., name=None):
    name = name or who
    rig = make_rig(name)
    skin, outfit = LOOKS[who]
    body(rig, name, skin)
    outfit(rig, name)
    rig.location = loc; rig.rotation_euler = (0, 0, yaw)
    return rig

def pose(rig, rots):
    """rots: bone -> (x, y, z) degrees, e.g. {'arm.L': (0, 0, -8), 'head': (5, 0, 10)}"""
    for bn, r in rots.items():
        pb = rig.pose.bones[bn]; pb.rotation_mode = 'XYZ'; pb.rotation_euler = tuple(math.radians(a) for a in r)

RELAXED = {'arm.L': (0, 0, -6), 'arm.R': (0, 0, 6), 'fore.L': (12, 0, 0), 'fore.R': (12, 0, 0)}

# ---------------------------------------------------------------- stage
def stage(res=(1080, 1920), samples=48, engine='CYCLES', gpu=False):
    sc = bpy.context.scene
    sc.render.engine = engine
    sc.render.resolution_x, sc.render.resolution_y = res
    if engine == 'CYCLES':
        sc.cycles.samples = samples; sc.cycles.use_denoising = True
        if gpu:
            prefs = bpy.context.preferences.addons['cycles'].preferences
            prefs.compute_device_type = 'OPTIX'; prefs.get_devices()
            for d in prefs.devices: d.use = True
            sc.cycles.device = 'GPU'
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    bg = w.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (.55, .62, .75, 1); bg.inputs['Strength'].default_value = .6
    return sc

def light(name, kind, loc, energy, col=(1, 1, 1), size=2., rot=None, target=(0, 0, 1.2)):
    ld = bpy.data.lights.new(name, kind); ld.energy = energy; ld.color = col
    if kind == 'AREA': ld.size = size
    o = bpy.data.objects.new(name, ld); bpy.context.scene.collection.objects.link(o); o.location = loc
    d = Vector(target) - Vector(loc); o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    return o

def camera(loc, target, lens=50):
    cd = bpy.data.cameras.new('cam'); cd.lens = lens
    o = bpy.data.objects.new('cam', cd); bpy.context.scene.collection.objects.link(o); o.location = loc
    d = Vector(target) - Vector(loc); o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    bpy.context.scene.camera = o
    return o
