"""materials, all procedural (nothing to download): stone, wood, plaster, brick, tiles, cloth, denim, skin ..  m = MAT('wood', col=..)"""
from base import *
_M = {}
class G:
    """tiny node writer: g('ShaderNodeTexNoise', Scale=5, Vector=other) -> node; sockets by name or index"""
    def __init__(s, name): s.m = bpy.data.materials.new(name); s.m.use_nodes = True; s.t = s.m.node_tree; s.t.nodes.clear(); s.out = s.t.nodes.new('ShaderNodeOutputMaterial')
    def __call__(s, kind, _in=None, **k):
        n = s.t.nodes.new(kind)
        for a, v in k.items():
            if hasattr(n, a) and a[0].islower(): setattr(n, a, v)
            else: s.put(n, a.replace('_', ' '), v)
        for a, v in (_in or {}).items(): s.put(n, a, v)
        return n
    def put(s, n, a, v):
        i = n.inputs[a]
        if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, i)
        elif isinstance(v, bpy.types.Node): s.t.links.new(v.outputs[0], i)
        else:
            if isinstance(v, str) and v[0] == '#': v = hexc(v)
            i.default_value = v
    def math(s, op, a, b=None, c=None, clamp=False): n = s('ShaderNodeMath', operation=op, use_clamp=clamp); [s.put(n, i, v) for i, v in enumerate((a, b, c)) if v is not None]; return n.outputs[0]
    def mix(s, f, a, b, mode='MIX'):
        n = s('ShaderNodeMix', data_type='RGBA', blend_type=mode); s.put(n, 0, f); s.put(n, 6, a); s.put(n, 7, b); return n.outputs[2]
    def ramp(s, f, *st):
        n = s('ShaderNodeValToRGB', Fac=f); e = n.color_ramp.elements
        while len(e) < len(st): e.new(.5)
        for q, (p, c) in zip(e, st): q.position = p; q.color = hexc(c) if isinstance(c, str) else (c, c, c, 1)
        return n.outputs[0]
    def map(s, v, a, b, c=0., d=1.): n = s('ShaderNodeMapRange'); [s.put(n, i, q) for i, q in enumerate((v, a, b, c, d))]; return n.outputs[0]
    def noise(s, vec, sc, det=3, rough=.55, out='Fac', dist=0.): n = s('ShaderNodeTexNoise', Vector=vec, Scale=sc, Detail=det, Roughness=rough, Distortion=dist); return n.outputs[out] if out in n.outputs else n.outputs[0]
    def bump(s, h, st=.3, dist=.02, n=None): b = s('ShaderNodeBump', Height=h, Strength=st, Distance=dist); n is not None and s.put(b, 'Normal', n); return b.outputs[0]
    def pbr(s, col, rough=.6, normal=None, **k):
        p = s('ShaderNodeBsdfPrincipled', _in={'Base Color': col, 'Roughness': rough, **k}); normal is not None and s.put(p, 'Normal', normal); s.t.links.new(p.outputs[0], s.out.inputs[0]); return p
    def pos(s, obj=False): return s('ShaderNodeTexCoord').outputs['Object'] if obj else s('ShaderNodeNewGeometry').outputs['Position']
    def isle(s): return s('ShaderNodeNewGeometry').outputs['Random Per Island']
    def attr(s, n, o='Vector'): return s('ShaderNodeAttribute', attribute_name=n).outputs[o]
    def scale(s, v, x, y, z, r=(0, 0, 0)): n = s('ShaderNodeMapping', Vector=v, Scale=(x, y, z), Rotation=r); return n.outputs[0]
def mat(f):
    def w(*a, **k):
        key = f.__name__ + repr(a) + repr(sorted(k.items()))
        if key not in _M or _M[key].name not in bpy.data.materials: g = G(f.__name__); f(g, *a, **k); _M[key] = g.m
        return _M[key]
    w.__name__ = f.__name__; return w
def lighter(c, k): c = hexc(c) if isinstance(c, str) else c; return tuple(min(1, v * k) for v in c[:3]) + (1.,)
@mat
def knit(g, c1, c2=None, n=4.6, off=.0, duty=.5):
    """wool: attribute 'rest' (position in the resting body) and 'st' (metres along the stripes)"""
    r = g.attr('rest'); st = g.attr('st', 'Fac'); v = g.scale(r, 1, 1, 1); w = g.math('SINE', g.math('MULTIPLY', st, 2 * PI * 46)); u = g.math('SINE', g.math('ADD', g.math('MULTIPLY', g('ShaderNodeSeparateXYZ', Vector=v).outputs[0], 2 * PI * 40), g.math('MULTIPLY', g('ShaderNodeSeparateXYZ', Vector=v).outputs[1], 2 * PI * 40))); h = g.math('MULTIPLY', g.math('ABSOLUTE', w), g.math('ADD', g.math('MULTIPLY', g.math('ABSOLUTE', u), .6), .4)); fz = g.noise(v, 160, 2)
    col = c1
    if c2:
        k = g.math('FRACT', g.math('ADD', g.math('MULTIPLY', st, n), g.math('ADD', off, g.math('MULTIPLY', g.math('SUBTRACT', g.noise(v, 60, 2), .5), .05)))); f = g.math('GREATER_THAN', k, duty); col = g.mix(f, c1, c2)
    pt = g.map(g('ShaderNodeNewGeometry').outputs['Pointiness'], .46, .54, .72, 1.16); col = g.mix(1., col, g('ShaderNodeCombineColor', Red=pt, Green=pt, Blue=pt), 'MULTIPLY'); fc = g.map(fz, .2, .8, .82, 1.15); col = g.mix(1., col, g('ShaderNodeCombineColor', Red=fc, Green=fc, Blue=fc), 'MULTIPLY')
    p = g.pbr(col, .92, g.bump(g.math('ADD', h, g.math('MULTIPLY', fz, .5)), .55, .006)); p.inputs['Sheen Weight'].default_value = .35; p.inputs['Sheen Roughness'].default_value = .5; p.inputs['Specular IOR Level'].default_value = .2
@mat
def denim(g, c='#22365F', c2='#6F8DB5'):
    r = g.attr('rest'); tw = g.math('SINE', g.math('MULTIPLY', g('ShaderNodeSeparateXYZ', Vector=g.scale(r, 1, 1, 1, (0, .7, .6))).outputs[2], 2 * PI * 120)); sl = g.noise(g.scale(r, 140, 140, 9), 1, 3); w = g.noise(r, 5, 4); pt = g.map(g('ShaderNodeNewGeometry').outputs['Pointiness'], .47, .56, 0, 1)
    col = g.mix(g.math('MULTIPLY', g.map(w, .35, .75), .35), c, c2); col = g.mix(g.math('MULTIPLY', pt, .55), g.mix(g.math('MULTIPLY', sl, .30), col, lighter(c, .45)), c2); g.pbr(col, .85, g.bump(g.math('ADD', g.math('MULTIPLY', tw, .25), sl), .4, .003), **{'Specular IOR Level': .25})
@mat
def cotton(g, c, k=1.):
    r = g.attr('rest'); w = g.math('ADD', g.math('SINE', g.math('MULTIPLY', g('ShaderNodeSeparateXYZ', Vector=r).outputs[2], 2 * PI * 150)), g.math('SINE', g.math('MULTIPLY', g('ShaderNodeSeparateXYZ', Vector=r).outputs[0], 2 * PI * 150))); f = g.noise(r, 120, 2); pt = g.map(g('ShaderNodeNewGeometry').outputs['Pointiness'], .46, .55, .70, 1.15); col = g.mix(1., g.mix(g.math('MULTIPLY', f, .18), c, lighter(c, 1.35)), g('ShaderNodeCombineColor', Red=pt, Green=pt, Blue=pt), 'MULTIPLY'); p = g.pbr(col, .88, g.bump(g.math('ADD', w, f), .35 * k, .004)); p.inputs['Sheen Weight'].default_value = .25; p.inputs['Specular IOR Level'].default_value = .25
@mat
def skin(g, c): v = g.pos(True); n = g.noise(v, 45, 3); p = g.pbr(g.mix(g.math('MULTIPLY', n, .10), c, lighter(c, .86)), .48, g.bump(n, .06, .004)); p.inputs['Subsurface Weight'].default_value = .10; p.inputs['Subsurface Radius'].default_value = (.06, .025, .015); p.inputs['Coat Weight'].default_value = .06
@mat
def hair(g, c):
    v = g.attr('fl'); s = g.noise(g.scale(v, 60, 3., 1), 1, 4, .6); col = g.mix(g.map(s, .3, .75), lighter(c, .45), lighter(c, 1.55)); p = g.pbr(col, .42, g.bump(s, .75, .010)); p.inputs['Anisotropic'].default_value = .5; p.inputs['Sheen Weight'].default_value = .1
@mat
def rubber(g, c, r=.5): v = g.pos(True); n = g.noise(v, 90, 2); g.pbr(g.mix(g.math('MULTIPLY', n, .15), c, lighter(c, .75)), r, g.bump(n, .12, .003))
@mat
def plain(g, c, r=.5, met=0., em=0., b=.08): v = g.pos(True); n = g.noise(v, 40, 3); g.pbr(g.mix(g.math('MULTIPLY', n, .14), c, lighter(c, .8)), g.math('ADD', r, g.math('MULTIPLY', g.math('SUBTRACT', n, .5), .2)), g.bump(n, b, .004), Metallic=met, **{'Emission Color': c, 'Emission Strength': em})
@mat
def glow(g, c, e=4.): p = g('ShaderNodeEmission', Color=c, Strength=e); g.t.links.new(p.outputs[0], g.out.inputs[0])
@mat
def decal(g, img):
    t = g('ShaderNodeTexImage'); t.image = bpy.data.images.load(img, check_existing=True); t.extension = 'CLIP'; p = g('ShaderNodeBsdfPrincipled', _in={'Base Color': t.outputs[0], 'Roughness': .45}); tr = g('ShaderNodeBsdfTransparent'); mx = g('ShaderNodeMixShader', _in={0: t.outputs[1], 1: tr, 2: p}); g.t.links.new(mx.outputs[0], g.out.inputs[0])
# ---------------------------------------------------------------- the town
def _rnd(g, a=.8, b=1.2, src=None): v = g.map(src if src is not None else g.isle(), 0, 1, a, b); return g('ShaderNodeCombineColor', Red=v, Green=v, Blue=v)
@mat
def stone(g, c, sc=1., wet=0.):
    v = g.pos(True); n = g.noise(v, 7 * sc, 6, .62); f = g.noise(v, 55 * sc, 3); m = g.noise(v, 1.6, 3); col = g.mix(1., g.mix(g.map(n, .3, .7), lighter(c, .62), lighter(c, 1.28)), _rnd(g, .68, 1.28), 'MULTIPLY'); col = g.mix(g.math('MULTIPLY', g.map(m, .52, .70), .35), col, '#6E7350'); g.pbr(col, g.map(n, .3, .7, .62 - wet, .92 - wet), g.bump(g.math('ADD', n, g.math('MULTIPLY', f, .35)), .55, .03))
@mat
def plaster(g, c):
    v = g.pos(True); n = g.noise(v, 2.2, 6, .6); f = g.noise(v, 38, 4); z = g('ShaderNodeSeparateXYZ', Vector=v).outputs[2]; dirt = g.math('MULTIPLY', g.map(z, 1.9, .3), g.map(n, .35, .65)); streak = g.map(g.noise(g.scale(v, 5, 5, .35), 1.6, 4), .56, .74); cr = g('ShaderNodeTexVoronoi', feature='DISTANCE_TO_EDGE', Vector=g.mix(.12, v, g('ShaderNodeTexNoise', Vector=v, Scale=3.).outputs[1]), Scale=.9).outputs[0]; crk = g.math('MULTIPLY', g.map(cr, .012, .0), g.map(g.noise(v, .7, 2), .55, .62))
    col = g.mix(g.map(n, .3, .7), lighter(c, .84), lighter(c, 1.08)); col = g.mix(g.math('MULTIPLY', dirt, .55), col, '#7B6A52'); col = g.mix(g.math('MULTIPLY', streak, .30), col, lighter(c, .5)); col = g.mix(g.math('MULTIPLY', crk, .8), col, '#5A4C3C'); g.pbr(col, .93, g.bump(g.math('SUBTRACT', g.math('ADD', g.math('MULTIPLY', n, .8), g.math('MULTIPLY', f, .35)), crk), .5, .03))
@mat
def brick(g, c, mortar='#B9AE9C'):
    v = g.pos(True); s = g('ShaderNodeSeparateXYZ', Vector=v); u = g('ShaderNodeCombineXYZ', X=g.math('ADD', s.outputs[0], s.outputs[1]), Y=s.outputs[2]); w = g.mix(.012, u, g('ShaderNodeTexNoise', Vector=v, Scale=9.).outputs[1]); b = g('ShaderNodeTexBrick', _in={'Vector': w, 'Color1': (0, 0, 0, 1), 'Color2': (1, 1, 1, 1), 'Mortar': (.5, .5, .5, 1), 'Scale': 1., 'Mortar Size': .011, 'Mortar Smooth': .25, 'Bias': 0., 'Brick Width': .27, 'Row Height': .092}); n = g.noise(v, 26, 5); big = g.noise(v, .8, 3); col = g.mix(b.outputs[0], lighter(c, .62), lighter(c, 1.3)); col = g.mix(g.math('MULTIPLY', n, .45), col, lighter(c, .55)); col = g.mix(g.math('MULTIPLY', g.map(big, .45, .7), .35), col, '#3E3630'); col = g.mix(b.outputs[1], col, mortar); g.pbr(col, .9, g.bump(g.math('ADD', g.math('MULTIPLY', g.math('SUBTRACT', 1., b.outputs[1]), 1.), g.math('MULTIPLY', n, .35)), .8, .02))
@mat
def wood(g, c, paint=None, ax=2, wear=.3):
    """grain runs along axis ax of the object"""
    v = g.pos(True); k = [16, 16, 16]; k[ax] = 1.3; q = g('ShaderNodeVectorMath', operation='ADD', _in={0: g.scale(v, *k), 1: g('ShaderNodeCombineXYZ', X=g.math('MULTIPLY', g.isle(), 37.), Y=g.math('MULTIPLY', g.isle(), 91.))}).outputs[0]; r = g.noise(q, 1., 5, .65, dist=.6); f = g.noise(g.scale(q, 4, 4, 4), 1., 3); col = g.mix(1., g.mix(g.map(r, .28, .72), lighter(c, .45), lighter(c, 1.4)), _rnd(g, .75, 1.2), 'MULTIPLY'); ro = .78
    if paint: e = g.map(g('ShaderNodeNewGeometry').outputs['Pointiness'], .50, .56); wm = g.math('MULTIPLY', g.map(g.noise(v, 6, 6, .7), .60, .66), wear * 3, clamp=True); col = g.mix(g.math('MAXIMUM', wm, g.math('MULTIPLY', e, wear)), g.mix(1., g.mix(g.map(r, .3, .7), lighter(paint, .82), lighter(paint, 1.06)), _rnd(g, .9, 1.08), 'MULTIPLY'), col); ro = .5
    g.pbr(col, ro, g.bump(g.math('ADD', r, g.math('MULTIPLY', f, .4)), .45 if not paint else .22, .02))
@mat
def tile(g, c): v = g.pos(True); n = g.noise(v, 14, 5, .6); m = g.noise(v, 1.1, 4); col = g.mix(1., g.mix(g.map(n, .3, .7), lighter(c, .6), lighter(c, 1.25)), _rnd(g, .55, 1.35), 'MULTIPLY'); col = g.mix(g.math('MULTIPLY', g.map(m, .55, .72), .6), col, '#5C6638'); g.pbr(col, .82, g.bump(n, .6, .02))
@mat
def metal(g, c, r=.35, met=1.): v = g.pos(True); n = g.noise(v, 9, 5); g.pbr(g.mix(g.map(n, .4, .7), c, lighter(c, .6)), g.map(n, .3, .7, r * .7, r * 1.5), g.bump(n, .08, .01), Metallic=met)
@mat
def paintcar(g, c): v = g.pos(True); n = g.noise(v, 5, 4); p = g.pbr(g.mix(g.math('MULTIPLY', g.map(n, .5, .8), .25), c, '#8A7A64'), .32, None, Metallic=.15); p.inputs['Coat Weight'].default_value = 1.; p.inputs['Coat Roughness'].default_value = .06
@mat
def glass(g, t='#A8C4CC', a=.55): v = g.pos(True); gl = g('ShaderNodeBsdfGlossy', Color='#DDE8EE', Roughness=.04, Normal=g.bump(g.noise(v, 1.8, 2), .10, .05)); tr = g('ShaderNodeBsdfTransparent', Color=t); fr = g('ShaderNodeFresnel', IOR=1.5).outputs[0]; m = g('ShaderNodeMixShader', _in={0: g.math('ADD', g.math('MULTIPLY', fr, 1. - a * .3), a * .22, clamp=True), 1: tr, 2: gl}); g.t.links.new(m.outputs[0], g.out.inputs[0])
LIT = {}                                                                                 # things that shine at night: name -> list of emission inputs with their full strength
def night(k):
    for n, L in LIT.items(): 
        for i, day, ng in L: setv(i, day + (ng - day) * k)
@mat
def room(g, c, k=1.): v = g.pos(True); z = g('ShaderNodeSeparateXYZ', Vector=v).outputs[2]; n = g.noise(v, 1.3, 2); r = _rnd(g, .5, 1.3); col = g.mix(1., g.mix(n, lighter(c, .5), c), r, 'MULTIPLY'); p = g.pbr(col, .9, None, **{'Emission Color': col}); i = p.inputs['Emission Strength']; i.default_value = .12; LIT.setdefault('room', []).append((i, .12, 2.6 * k))
@mat
def bulb(g, c='#FFD9A0', day=.6, ng=14.): p = g.pbr(c, .3, None, **{'Emission Color': c}); i = p.inputs['Emission Strength']; i.default_value = day; LIT.setdefault('bulb', []).append((i, day, ng))
@mat
def asphalt(g):
    v = g.pos(); f = g.noise(v, 130, 2); vo = g('ShaderNodeTexVoronoi', Vector=v, Scale=70.); n = g.noise(v, 1.1, 5); cr = g('ShaderNodeTexVoronoi', feature='DISTANCE_TO_EDGE', Vector=g.mix(.25, v, g('ShaderNodeTexNoise', Vector=v, Scale=1.4, Detail=4.).outputs[1]), Scale=.33).outputs[0]; crk = g.math('MULTIPLY', g.map(cr, .010, .002), g.map(g.noise(v, .25, 2), .46, .54)); col = g.mix(g.map(n, .3, .7), '#3E3D3C', '#5B5956'); col = g.mix(g.math('MULTIPLY', g.map(vo.outputs[1], .4, .9) if False else g.map(f, .55, .75), .4), col, '#8B8780'); col = g.mix(crk, col, '#1C1B1A'); g.pbr(col, g.map(n, .3, .7, .72, .95), g.bump(g.math('SUBTRACT', g.math('ADD', g.math('MULTIPLY', g.math('SUBTRACT', 1., vo.outputs[0]), .6), f), g.math('MULTIPLY', crk, 3.)), .5, .012))
@mat
def roadline(g, c='#E9E4D4'): v = g.pos(); n = g.noise(v, 9, 6, .75); k = g.map(n, .36, .44); d = g('ShaderNodeBsdfDiffuse', Color=g.mix(g.noise(v, 60, 2), lighter(c, .8), c)); t = g('ShaderNodeBsdfTransparent'); m = g('ShaderNodeMixShader', _in={0: k, 1: t, 2: d}); g.t.links.new(m.outputs[0], g.out.inputs[0])
@mat
def soil(g, c='#6B5238'): v = g.pos(); n = g.noise(v, 6, 7, .65); vo = g('ShaderNodeTexVoronoi', Vector=v, Scale=16.); g.pbr(g.mix(g.map(n, .3, .7), lighter(c, .6), lighter(c, 1.35)), .95, g.bump(g.math('ADD', n, g.math('MULTIPLY', g.math('SUBTRACT', 1., vo.outputs[0]), .5)), .8, .05))
@mat
def ground(g):
    """grass seen from afar + the dirt path (attribute 'path')"""
    v = g.pos(); n = g.noise(v, .35, 6, .62); f = g.noise(v, 14, 5, .7); p = g.map(g.math('ADD', g.attr('path', 'Fac'), g.math('MULTIPLY', g.math('SUBTRACT', f, .5), .5)), .42, .58); col = g.mix(g.map(n, .3, .7), '#4C6B26', '#7F9A3C'); col = g.mix(g.math('MULTIPLY', f, .6), col, '#3A5420'); col = g.mix(p, col, g.mix(f, '#6E5538', '#A98C62')); g.pbr(col, .95, g.bump(f, .9, .08))
@mat
def leaf(g, c, c2=None, tr=.45):
    r = g.isle(); col = g.mix(r, lighter(c, .62), lighter(c, 1.35)); col = g.mix(g.map(r, .82, .95), col, c2 or lighter(c, 1.6)); d = g('ShaderNodeBsdfPrincipled', _in={'Base Color': col, 'Roughness': .5}); t = g('ShaderNodeBsdfTranslucent', Color=g.mix(.35, col, '#D8E060')); m = g('ShaderNodeMixShader', _in={0: tr, 1: d, 2: t}); g.t.links.new(m.outputs[0], g.out.inputs[0])
@mat
def grass(g, c='#5F8430'): r = g.isle(); z = g.attr('h', 'Fac'); col = g.mix(z, '#2E4417', g.mix(r, c, '#A3B254')); d = g('ShaderNodeBsdfPrincipled', _in={'Base Color': col, 'Roughness': .55}); t = g('ShaderNodeBsdfTranslucent', Color=col); m = g('ShaderNodeMixShader', _in={0: .35, 1: d, 2: t}); g.t.links.new(m.outputs[0], g.out.inputs[0])
@mat
def bark(g, c='#5E4732'): v = g.pos(True); r = g.noise(g.scale(v, 9, 9, 1.6), 1., 6, .7, dist=1.2); g.pbr(g.mix(g.map(r, .3, .7), lighter(c, .4), lighter(c, 1.45)), .95, g.bump(r, 1., .08))
@mat
def canvas(g, a, b='#F4EEDF', n=3.2, ax=0): v = g.pos(True); x = g('ShaderNodeSeparateXYZ', Vector=v).outputs[ax]; k = g.math('GREATER_THAN', g.math('FRACT', g.math('MULTIPLY', x, n)), .5); f = g.noise(v, 6, 5); w = g.math('ADD', g.math('SINE', g.math('MULTIPLY', x, 900.)), g.noise(v, 200, 1)); col = g.mix(g.math('MULTIPLY', g.map(f, .45, .8), .35), g.mix(k, a, b), '#8A7A60'); d = g('ShaderNodeBsdfPrincipled', _in={'Base Color': col, 'Roughness': .9, 'Normal': g.bump(w, .15, .004)}); t = g('ShaderNodeBsdfTranslucent', Color=col); m = g('ShaderNodeMixShader', _in={0: .3, 1: d, 2: t}); g.t.links.new(m.outputs[0], g.out.inputs[0])
@mat
def screen(g, img, e=2.2):
    t = g('ShaderNodeTexImage'); t.image = bpy.data.images.load(img, check_existing=True); t.interpolation = 'Linear'; p = g('ShaderNodeBsdfPrincipled', _in={'Base Color': '#050608', 'Roughness': .12, 'Emission Color': t.outputs[0], 'Emission Strength': e}); g.t.links.new(p.outputs[0], g.out.inputs[0])
@mat
def food(g, c, d='#7A4316'): v = g.pos(True); n = g.noise(v, 9, 5); z = g.isle(); g.pbr(g.mix(g.map(n, .35, .65), g.mix(z, c, lighter(c, .75)), d), .55, g.bump(n, .5, .02))
@mat
def rock(g): v = g.pos(True); n = g.noise(v, .02, 8, .62); f = g.noise(v, .12, 7, .65); z = g('ShaderNodeSeparateXYZ', Vector=v).outputs[2]; s = g.map(g.math('ADD', z, g.math('MULTIPLY', f, 60.)), 92, 108); col = g.mix(s, g.mix(f, '#5F7A8C', '#8FA3AE'), '#F1F4F8'); g.pbr(g.mix(.40, col, '#A9C6E4'), .95, g.bump(f, .9, 6.))
