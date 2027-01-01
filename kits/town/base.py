"""shared helpers: matrices (4x4 numpy, z up, metres), noise, Blender meshes"""
import bpy, numpy as np, math, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.append(HERE + '/fk') if HERE + '/fk' not in sys.path else None
from geo import T, S, RX, RY, RZ, nrm, PI
from mathutils import Matrix
def hexc(h): h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]; return tuple(((v + .055) / 1.055) ** 2.4 if v > .04045 else v / 12.92 for v in c) + (1.,)
def sst(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
# gradient noise, vectorised
_P = np.random.default_rng(7).permutation(256); _P = np.concatenate([_P, _P, _P]); _G = np.random.default_rng(8).normal(size=(256, 3)); _G /= np.linalg.norm(_G, axis=1, keepdims=True)
def noise(p, seed=0):
    p = np.asarray(p, float) + seed * 17.31; i = np.floor(p).astype(int); f = p - i; i &= 255; u = f * f * f * (f * (f * 6 - 15) + 10); r = np.zeros(len(p))
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                g = _G[_P[_P[_P[(i[:, 0] + dx) & 255] + ((i[:, 1] + dy) & 255)] + ((i[:, 2] + dz) & 255)]]; w = (u[:, 0] if dx else 1 - u[:, 0]) * (u[:, 1] if dy else 1 - u[:, 1]) * (u[:, 2] if dz else 1 - u[:, 2]); r += w * (g * (f - np.array([dx, dy, dz]))).sum(1)
    return r * 1.6
def fbm(p, o=4, seed=0): return sum(noise(np.asarray(p) * 2 ** k, seed + k) * .5 ** k for k in range(o))
COL = None
def coll(name):
    c = bpy.data.collections.get(name) or bpy.data.collections.new(name); c.name in bpy.context.scene.collection.children or bpy.context.scene.collection.children.link(c); return c
def mesh(name, V, F, smooth=True, uv=None):
    """V (n,3), F list of tuples or (m,k) array"""
    me = bpy.data.meshes.new(name); V = np.asarray(V, np.float32)
    if isinstance(F, np.ndarray): L = F.ravel(); n = np.full(len(F), F.shape[1])
    else: L = np.array([i for f in F for i in f]); n = np.array([len(f) for f in F])
    me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(len(L)); me.loops.foreach_set('vertex_index', L.astype(np.int32)); me.polygons.add(len(n)); me.polygons.foreach_set('loop_start', np.concatenate([[0], np.cumsum(n)[:-1]]).astype(np.int32)); 
    try: me.polygons.foreach_set('loop_total', n.astype(np.int32))
    except Exception: pass
    if uv is not None: u = me.uv_layers.new(name='UVMap'); u.data.foreach_set('uv', np.asarray(uv, np.float32)[L].ravel())
    me.polygons.foreach_set('use_smooth', np.full(len(n), smooth)); me.update(calc_edges=True); me.validate(); return me
def obj(name, me, m=None, c='world', M=None):
    o = bpy.data.objects.new(name, me); coll(c).objects.link(o)
    if m is not None: [me.materials.append(q) for q in (m if isinstance(m, (list, tuple)) else (m,))]
    if M is not None: o.matrix_world = Matrix(M.tolist())
    return o
def verts(me): a = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', a); return a.reshape(-1, 3)
def norms(me): a = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('normal', a); return a.reshape(-1, 3)
def faces(me): n = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get('loop_total', n); L = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', L); return [tuple(x) for x in np.split(L, np.cumsum(n)[:-1])]
def ev(o):
    """a new mesh with all modifiers applied"""
    d = bpy.context.evaluated_depsgraph_get(); return bpy.data.meshes.new_from_object(o.evaluated_get(d), depsgraph=d)
def link(o, c): coll(c).objects.link(o)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def setv(sock, v):
    """change a value only when it is new: every change of a material makes the renderer prepare all of them again"""
    try: o = tuple(sock.default_value); n = tuple(v); same = max(abs(p - q) for p, q in zip(o, n)) < 1e-4
    except TypeError: same = abs(sock.default_value - v) < 1e-4
    if not same: sock.default_value = v
