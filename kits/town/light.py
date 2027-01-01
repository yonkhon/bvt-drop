"""sun, sky with clouds, night with stars; camera; render settings (the same file here and on the PC)"""
from base import *
import mats as MT
N = {}
def quality(w=1080, sp=64, gpu=False):
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; c = sc.cycles; c.samples = sp; c.use_adaptive_sampling = True; c.adaptive_threshold = .02 if sp > 40 else .06; c.use_denoising = True; c.max_bounces = 7; c.diffuse_bounces = 3; c.glossy_bounces = 3; c.transparent_max_bounces = 10; c.transmission_bounces = 4; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 6.; sc.render.use_persistent_data = True; sc.render.resolution_x, sc.render.resolution_y = w, round(w * 16 / 9); sc.render.fps = 30; sc.view_settings.view_transform = 'AgX'; sc.view_settings.exposure = .45
    for l in ('AgX - Medium High Contrast', 'AgX - High Contrast'):
        try: sc.view_settings.look = l; break
        except Exception: pass
    if gpu:
        P = bpy.context.preferences.addons['cycles'].preferences
        for k in ('OPTIX', 'CUDA', 'HIP', 'ONEAPI', 'METAL'):
            try: P.compute_device_type = k; P.get_devices()
            except Exception: continue
            D = [d for d in P.devices if d.type == k]
            if D: [setattr(d, 'use', d.type == k) for d in P.devices]; c.device = 'GPU'; c.denoiser = 'OPTIX' if k == 'OPTIX' else 'OPENIMAGEDENOISE'; print('GPU', k, [d.name for d in D]); break
def setup(*_):
    sc = bpy.context.scene; su = bpy.data.lights.new('sun', 'SUN'); su.angle = .012; N['sun'] = obj_(su); ca = bpy.data.cameras.new('cam'); N['cam'] = obj_(ca); ca.sensor_fit = 'VERTICAL'; ca.clip_end = 900; ca.clip_start = .03; sc.camera = N['cam']; w_ = bpy.data.worlds.new('sky'); sc.world = w_
    try: w_.use_nodes = True
    except Exception: pass
    t = w_.node_tree; t.nodes.clear(); g = MT.G.__new__(MT.G); g.t = t; g.m = None; out = t.nodes.new('ShaderNodeOutputWorld'); d = g('ShaderNodeTexCoord').outputs['Generated']; s = g('ShaderNodeSeparateXYZ', Vector=d); z = s.outputs[2]; N['top'] = g('ShaderNodeRGB'); N['hor'] = g('ShaderNodeRGB'); N['cl'] = g('ShaderNodeRGB'); N['sh'] = g('ShaderNodeRGB'); col = g.mix(g.math('POWER', g.map(z, 0., .75), .55), N['hor'].outputs[0], N['top'].outputs[0])
    zz = g.math('ADD', g.math('MAXIMUM', z, 0.), .12); N['off'] = g('ShaderNodeCombineXYZ'); uv = g('ShaderNodeVectorMath', operation='ADD', _in={0: g('ShaderNodeCombineXYZ', X=g.math('DIVIDE', s.outputs[0], zz), Y=g.math('DIVIDE', s.outputs[1], zz)), 1: N['off']}).outputs[0]; n = g.noise(uv, .62, 8, .56); n2 = g.noise(g('ShaderNodeVectorMath', operation='ADD', _in={0: uv, 1: (.12, -.10, 0)}).outputs[0], .62, 5, .56); k = g.math('MULTIPLY', g.map(n, .52, .66), g.map(z, .02, .14)); lit = g.map(g.math('SUBTRACT', n, n2), -.06, .06); cc = g.mix(lit, N['sh'].outputs[0], N['cl'].outputs[0]); col = g.mix(k, col, cc)
    st = g('ShaderNodeTexVoronoi', Vector=d, Scale=110.); star = g.math('MULTIPLY', g.map(st.outputs[0], .075, .02), g.math('SUBTRACT', 1., k)); N['star'] = g('ShaderNodeValue'); col = g.mix(1., col, g('ShaderNodeCombineColor', Red=g.math('MULTIPLY', star, N['star']), Green=g.math('MULTIPLY', star, N['star']), Blue=g.math('MULTIPLY', star, N['star'])), 'ADD'); b = g('ShaderNodeBackground', Color=col); N['bg'] = b; t.links.new(b.outputs[0], out.inputs[0])
def obj_(d): o = bpy.data.objects.new(d.name, d); coll('light').objects.link(o); return o
def hx(c): return np.array(hexc(c)[:3])
KEY = {'noon': ('#2F7FD6', '#BFE0F5', '#FFFFFF', '#A9BDD2', '#FFEBCB', 4.4, 1.35, 0., 0.), 'gold': ('#4C86C4', '#F6C48C', '#FFE6C4', '#B08A94', '#FFC07A', 4.2, 1.05, 0., .25), 'dusk': ('#2A3A78', '#F08A5C', '#F2A07A', '#5A4A78', '#FF9A62', 2.6, 1.0, .2, .8), 'night': ('#0C1A4C', '#2F4A92', '#3A4C8C', '#1A2658', '#A9C0F6', 1.7, 1.45, 1., 1.)}
def time(k, sun=(.55, -.70, .80), off=0.):
    """k = name of KEY, or (name, name, mix); sun = direction towards the sun"""
    a, b, m = (k, k, 0) if isinstance(k, str) else ('noon', 'noon', 0) if not isinstance(k, tuple) else k; A, B_ = KEY[a], KEY[b]; mx = lambda i: hx(A[i]) * (1 - m) + hx(B_[i]) * m; mf = lambda i: A[i] * (1 - m) + B_[i] * m
    for n, i in (('top', 0), ('hor', 1), ('cl', 2), ('sh', 3)): setv(N[n].outputs[0], (*mx(i), 1))
    lamp(N['sun'], mf(5), mx(4)); setv(N['bg'].inputs[1], mf(6)); setv(N['star'].outputs[0], mf(7) * 3); MT.night(mf(8)); d = -np.array(sun, float); N['sun'].matrix_world = Matrix(look(np.zeros(3), d)); setv(N['off'].inputs[0], off)
def look(e, g, roll=0.):
    z = e - g; z = z / np.linalg.norm(z); x = np.cross((0, 0, 1.), z); x = x / (np.linalg.norm(x) + 1e-9); y = np.cross(z, x); M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x, y, z, e; return (M @ RZ(roll)).tolist()
def cam(c): N['cam'].matrix_world = Matrix(look(np.array(c['eye'], float), np.array(c['tgt'], float), c.get('roll', 0.))); N['cam'].data.angle = math.radians(c['fov'])

def lamp(o, e, c=None):
    if abs(o.data.energy - e) > 1e-3: o.data.energy = e
    if c is not None and max(abs(p - q) for p, q in zip(o.data.color, c)) > 1e-3: o.data.color = c
