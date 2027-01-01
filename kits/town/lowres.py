"""cloth.npz -> cloth_lo.npz: the same clothes with about a quarter of the points, for people further away"""
from base import *
import cloth as C
from mathutils.bvhtree import BVHTree
Z = np.load(HERE + '/cloth.npz'); out = {}; reset()
for g in ('sw', 'pa'):
    V, F, R = Z[g + '_v'], Z[g + '_f'], Z[g + '_r']; o = obj('d', mesh('d', V, F)); m = o.modifiers.new('d', 'DECIMATE'); m.ratio = .24; me = ev(o); v = verts(me); f = [q if len(q) == 4 else (*q, q[-1]) for q in faces(me)]; T_ = BVHTree.FromPolygons(V.tolist(), F.tolist()); r = []; from mathutils import Vector
    for p in v: q, n, i, d = T_.find_nearest(Vector(p)); k = F[i]; w = 1 / (np.linalg.norm(V[k] - p, axis=1) + 1e-4); r.append((R[k] * w[:, None]).sum(0) / w.sum())
    r = np.array(r); out[g + '_v'] = v; out[g + '_f'] = np.array(f); out[g + '_r'] = r.astype(np.float32); out[g + '_w'] = (C.weights_top if g == 'sw' else C.weights_pants)(r).astype(np.float32); print(g, v.shape, len(f))
np.savez_compressed(HERE + '/cloth_lo.npz', **out)
