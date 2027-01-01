"""makes the clothes once: python3 cloth.py -> cloth.npz.  Body in A pose (arms .75 rad out, legs .10 out); every garment is one mesh, too much cloth is pushed together so that real folds appear"""
from base import *
A_ARM, A_LEG = .75, .10
SH = lambda sg: np.array([-sg * .555, 0, .74 + .62]); HP = lambda sg: np.array([-sg * .19, 0, .74])
def armM(sg): return T(*SH(sg)) @ RY(sg * A_ARM)
def legM(sg): return T(*HP(sg)) @ RY(sg * A_LEG)
def tube(M, prof, n=48, e=3.2):
    """rounded-square tube along -z of M: prof = [(z, half x, half y)]"""
    V, F = [], []; a = np.linspace(0, 2 * PI, n, endpoint=False); c, s = np.cos(a), np.sin(a); q = (np.abs(c) ** e + np.abs(s) ** e) ** (-1 / e)
    for z, x, y in prof: V.append(np.stack([q * c * x, q * s * y, np.full(n, z), np.ones(n)], 1))
    k = len(prof); V = np.concatenate(V) @ M.T
    for j in range(k - 1): F += [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for i in range(n)]
    F += [tuple(range(n)), tuple((k - 1) * n + i for i in range(n))[::-1]]; return V[:, :3], F
def union(parts, vox, name):
    V, F = [], []; b = 0
    for v, f in parts: V.append(v); F += [tuple(i + b for i in q) for q in f]; b += len(v)
    o = obj(name, mesh(name, np.concatenate(V), F)); m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = vox; m = o.modifiers.new('s', 'SMOOTH'); m.factor = .5; m.iterations = 6; me = ev(o); bpy.data.objects.remove(o); return me
def simulate(me, stretch, pin, body, frames=46, name='g', bend=.35, grav=.6, shrink=0.):
    """stretch(V) -> the garment with too much cloth; pin(V) 0..1 = held at its place.  Returns the settled mesh"""
    V = verts(me); V0 = stretch(V.copy()); o = obj(name, me); o.shape_key_add(name='Basis'); me.shape_keys.key_blocks[0].data.foreach_set('co', V0.astype(np.float32).ravel()); k = o.shape_key_add(name='to'); k.data.foreach_set('co', V.astype(np.float32).ravel()); k.value = 0; k.keyframe_insert('value', frame=1); k.value = 1; k.keyframe_insert('value', frame=int(frames * .7))
    me.vertices.foreach_set('co', V0.astype(np.float32).ravel()); g = o.vertex_groups.new(name='pin'); w = pin(V); [g.add([int(i)], float(w[i]), 'REPLACE') for i in np.nonzero(w > .01)[0]]
    c = o.modifiers.new('c', 'CLOTH'); s = c.settings; s.quality = 7; s.mass = .25; s.vertex_group_mass = 'pin'; s.pin_stiffness = 6.; s.tension_stiffness = 12; s.compression_stiffness = 12; s.shear_stiffness = 4; s.bending_model = 'ANGULAR'; s.bending_stiffness = bend; s.air_damping = 3; s.effector_weights.gravity = grav; s.shrink_min = shrink
    c.collision_settings.use_collision = True; c.collision_settings.distance_min = .006; c.collision_settings.use_self_collision = True; c.collision_settings.self_distance_min = .006; c.point_cache.frame_end = frames
    b = obj(name + 'b', body); b.modifiers.new('x', 'COLLISION'); b.collision.thickness_outer = .008; sc = bpy.context.scene; sc.frame_end = frames
    for f in range(1, frames + 1): sc.frame_set(f)
    r = ev(o); bpy.data.objects.remove(o); bpy.data.objects.remove(b); return r
def weights_top(V):
    """tor, ua_r, la_r, ua_l, la_l"""
    W = np.zeros((len(V), 5))
    for i, sg in ((1, 1), (3, -1)):
        q = (np.c_[V, np.ones(len(V))] @ np.linalg.inv(armM(sg)).T)[:, :3]; s = -q[:, 2]; rd = np.hypot(q[:, 0], q[:, 1]); k = sst(s, -.16, .13) * (V[:, 0] * -sg > .12) * (1 - sst(rd - .10 * sst(s, .25, .5), .27, .38)); e = sst(s, .24, .44); W[:, i] = k * (1 - e); W[:, i + 1] = k * e
    W[:, 0] = 1 - W.sum(1); return W
def weights_pants(V):
    """hips, ul_r, ll_r, ul_l, ll_l"""
    W = np.zeros((len(V), 5)); side = sst(-V[:, 0], -.05, .05)
    for i, sg in ((1, 1), (3, -1)):
        q = (np.c_[V, np.ones(len(V))] @ np.linalg.inv(legM(sg)).T)[:, :3]; s = -q[:, 2]; k = sst(s, -.05, .16) * (side if sg > 0 else 1 - side); e = sst(s, .27, .45); W[:, i] = k * (1 - e); W[:, i + 1] = k * e
    W[:, 0] = 1 - W.sum(1); return W
def main():
    reset(); out = {}; I = np.eye(4); TO = T(0, 0, .74)
    # the body inside
    limb = lambda M, L, r: tube(M, [(.02, r * .8, r * .8), (0, r, r), (-L, r, r), (-L - .02, r * .8, r * .8)], 24, 4)
    bt = [tube(TO, [(.75, .20, .12), (.70, .36, .18), (.02, .36, .18), (0, .33, .16)], 32, 5)] + [limb(armM(s), .62, .145) for s in (1, -1)]; bl = [tube(TO, [(.12, .33, .16), (-.02, .33, .165), (-.04, .30, .15)], 32, 5)] + [limb(legM(s), .64, .145) for s in (1, -1)]
    # knitted sweater: torso, two wide sleeves
    sw = [tube(TO, [(.775, .13, .11), (.765, .22, .15), (.72, .37, .195), (.60, .405, .225), (.30, .41, .24), (.0, .415, .245), (-.07, .40, .235), (-.10, .385, .225)], 56, 3.4)] + [tube(armM(s), [(.10, .12, .12), (.05, .17, .165), (-.05, .195, .19), (-.30, .205, .20), (-.52, .205, .20), (-.60, .175, .175), (-.645, .165, .165)], 44, 3.2) for s in (1, -1)]
    me = union(sw, .017, 'sw'); V = verts(me)
    def qa(V, s): return (np.c_[V, np.ones(len(V))] @ np.linalg.inv(armM(s)).T)[:, :3]
    def longer(V):
        n = noise(V * np.array([7, 7, 9]), 3)[:, None]; V = V + .012 * n * norms(me)
        for s in (1, -1):
            q = qa(V, s); t = -q[:, 2]; on = (t > .06) & (V[:, 0] * -s > .30); q[on, 2] = -(.06 + (t[on] - .06) * 1.42); V[on] = (np.c_[q[on], np.ones(on.sum())] @ armM(s).T)[:, :3]
        z = V[:, 2] - .74; on = (z < .45) & (np.abs(V[:, 0]) < .46) & (sum((-qa(V, s)[:, 2] > .02) & (V[:, 0] * -s > .30) for s in (1, -1)) == 0); V[on, 2] = .74 + .45 - (.45 - z[on]) * 1.20; return V
    def pin(V):
        w = sst(V[:, 2], 1.40, 1.48) * (np.abs(V[:, 0]) < .34); w = np.maximum(w, sst(-V[:, 2], -.70, -.66) * (np.abs(V[:, 0]) < .46))
        for s in (1, -1): t = -qa(V, s)[:, 2]; w = np.maximum(w, sst(t, .575, .61) * (V[:, 0] * -s > .5))
        return w
    r = simulate(me, longer, pin, mesh('bt', *join(bt)), name='sw'); out['sw_v'] = verts(r); out['sw_f'] = np.array([f if len(f) == 4 else (*f, f[-1]) for f in faces(r)]); out['sw_w'] = weights_top(V); out['sw_r'] = V
    # baggy jeans
    pa = [tube(TO, [(.10, .37, .20), (.05, .385, .215), (-.06, .40, .235), (-.13, .34, .22), (-.16, .24, .17)], 56, 3.4)] + [tube(legM(s), [(.02, .15, .15), (-.02, .19, .20), (-.20, .215, .225), (-.45, .225, .23), (-.60, .225, .23), (-.655, .215, .22)], 48, 3.4) for s in (1, -1)]
    me = union(pa, .017, 'pa'); V = verts(me)
    def qa2(V, s): return (np.c_[V, np.ones(len(V))] @ np.linalg.inv(legM(s)).T)[:, :3]
    def longer2(V):
        V = V + .014 * noise(V * np.array([6, 6, 8]), 5)[:, None] * norms(me)
        for s in (1, -1): q = qa2(V, s); t = -q[:, 2]; on = (t > .12) & (V[:, 0] * -s > 0); q[on, 2] = -(.12 + (t[on] - .12) * 1.38); V[on] = (np.c_[q[on], np.ones(on.sum())] @ legM(s).T)[:, :3]
        return V
    def pin2(V):
        w = sst(V[:, 2], .72, .78)
        for s in (1, -1): t = -qa2(V, s)[:, 2]; w = np.maximum(w, sst(t, .60, .63) * (V[:, 0] * -s > 0))
        return w
    r = simulate(me, longer2, pin2, mesh('bl', *join(bl)), name='pa'); out['pa_v'] = verts(r); out['pa_f'] = np.array([f if len(f) == 4 else (*f, f[-1]) for f in faces(r)]); out['pa_w'] = weights_pants(V); out['pa_r'] = V
    np.savez_compressed(HERE + '/cloth.npz', **{k: v.astype(np.float32 if v.dtype.kind == 'f' else np.int32) for k, v in out.items()}); print({k: v.shape for k, v in out.items()})
def join(parts):
    V, F = [], []; b = 0
    for v, f in parts: V.append(v); F += [tuple(i + b for i in q) for q in f]; b += len(v)
    return np.concatenate(V), F
def reweigh():
    z = dict(np.load(HERE + '/cloth.npz')); z['sw_w'] = weights_top(z['sw_r']).astype(np.float32); z['pa_w'] = weights_pants(z['pa_r']).astype(np.float32); np.savez_compressed(HERE + '/cloth.npz', **z)
if __name__ == '__main__': reweigh() if 'w' in sys.argv else main()
