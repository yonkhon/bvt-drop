"""FAST MODE geometry: everything is baked into a few big coloured meshes.  z up, metres, travel direction = -y."""
import numpy as np, math
PI = math.pi
def lin(h):
    if not isinstance(h, str): return np.asarray(h, np.float32)
    h = h.lstrip('#'); c = np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]); return np.where(c > .04045, ((c + .055) / 1.055) ** 2.4, c / 12.92).astype(np.float32)
def T(*p): M = np.eye(4); M[:3, 3] = p if len(p) == 3 else p[0]; return M
def S(*s): return np.diag([*(s if len(s) == 3 else (s[0],) * 3), 1.])
def RX(a): c, s = math.cos(a), math.sin(a); M = np.eye(4); M[1:3, 1:3] = [[c, -s], [s, c]]; return M
def RY(a): c, s = math.cos(a), math.sin(a); M = np.eye(4); M[0, 0] = M[2, 2] = c; M[0, 2] = s; M[2, 0] = -s; return M
def RZ(a): c, s = math.cos(a), math.sin(a); M = np.eye(4); M[:2, :2] = [[c, -s], [s, c]]; return M
def nrm(v): v = np.asarray(v, float); return v / (np.linalg.norm(v) + 1e-9)
def basis(x, y, z, p): M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x, y, z, p; return M
# unit shapes: V N U F
def _cube():
    V, N, U, F = [], [], [], []
    for n in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
        n = np.array(n, float); u = np.array([0, 1., 0]) if abs(n[0]) else np.array([1., 0, 0]); w = np.array([0, 0, 1.]) if not abs(n[2]) else np.array([0, 1., 0]); b = len(V)
        for a, c in ((-1, -1), (1, -1), (1, 1), (-1, 1)): V.append(.5 * n + .5 * a * u + .5 * c * w); N.append(n); U.append((a * .5, c * .5))
        F += [(b, b + 1, b + 2), (b, b + 2, b + 3)]
    return [np.array(q, np.float32) for q in (V, N, U)] + [np.array(F, np.uint32)]
def _rev(prof, n=20):                                                                 # profile [(r, z)] round z
    V, N, U, F = [], [], [], []; P = np.array(prof, float)
    for k in range(len(P) - 1):
        (r0, z0), (r1, z1) = P[k], P[k + 1]; m = nrm((z1 - z0, 0, -(r1 - r0))); b = len(V)
        for i in range(n + 1): a = i / n * 2 * PI; c, s = math.cos(a), math.sin(a); V += [(r0 * c, r0 * s, z0), (r1 * c, r1 * s, z1)]; N += [(m[0] * c, m[0] * s, m[2])] * 2; U += [(a, z0), (a, z1)]
        for i in range(n): q = b + 2 * i; F += [(q, q + 2, q + 3), (q, q + 3, q + 1)]
    return [np.array(q, np.float32) for q in (V, N, U)] + [np.array(F, np.uint32)]
def _sph(n=16, m=10):
    V, U, F = [], [], []
    for j in range(m + 1):
        for i in range(n + 1): t, a = j / m * PI, i / n * 2 * PI; V.append((math.sin(t) * math.cos(a), math.sin(t) * math.sin(a), math.cos(t))); U.append((i / n, j / m))
    for j in range(m):
        for i in range(n): q = j * (n + 1) + i; F += [(q, q + n + 1, q + n + 2), (q, q + n + 2, q + 1)]
    V = np.array(V, np.float32); return V, V.copy(), np.array(U, np.float32), np.array(F, np.uint32)
def _prism():                                                                         # roof: base 1x1 at z 0, ridge along y at z 1
    V, N, U, F = [], [], [], []
    def q(P, uv): 
        P = np.array(P, float); n = nrm(np.cross(P[1] - P[0], P[2] - P[0])); b = len(V); V.extend(P); N.extend([n] * len(P)); U.extend(uv); F.extend([(b, b + 1, b + 2)] + ([(b, b + 2, b + 3)] if len(P) == 4 else []))
    q([(.5, -.5, 0), (.5, .5, 0), (0, .5, 1), (0, -.5, 1)], [(-.5, 0), (.5, 0), (.5, 1), (-.5, 1)]); q([(-.5, .5, 0), (-.5, -.5, 0), (0, -.5, 1), (0, .5, 1)], [(-.5, 0), (.5, 0), (.5, 1), (-.5, 1)]); q([(-.5, -.5, 0), (.5, -.5, 0), (0, -.5, 1)], [(-.5, 0), (.5, 0), (0, 1)]); q([(.5, .5, 0), (-.5, .5, 0), (0, .5, 1)], [(-.5, 0), (.5, 0), (0, 1)])
    return [np.array(q_, np.float32) for q_ in (V, N, U)] + [np.array(F, np.uint32)]
CUBE, SPH, PRI = _cube(), _sph(), _prism(); CYL = _rev([(0, -.5), (1, -.5), (1, .5), (0, .5)]); CONE = _rev([(0, 0), (1, 0), (0, 1)], 14)
class Buf:
    def __init__(s): s.V, s.N, s.U, s.C, s.P, s.K, s.F, s.n = [], [], [], [], [], [], [], 0
    def raw(s, V, N, U, F, M, col, pt=None, c2=None, em=0., low=0.):
        V = np.asarray(V, np.float32); k = len(V); A = np.asarray(M[:3, :3], float); W = V @ A.T + M[:3, 3]; Q = np.linalg.inv(A).T; NN = np.asarray(N) @ Q.T; NN /= np.linalg.norm(NN, axis=1, keepdims=True) + 1e-9
        c = np.asarray(col, np.float32) if not isinstance(col, str) else lin(col); c = np.tile(c, (k, 1)) if c.ndim == 1 else c
        if low: z = W[:, 2]; h = (z - z.min()) / (np.ptp(z) + 1e-6); c = c * (1 - low * (1 - h) ** 1.5)[:, None]
        s.V.append(W); s.N.append(NN); s.U.append(np.asarray(U, np.float32)); s.C.append(c); s.P.append(np.tile(np.array(pt or (0, 0, 0, 0), np.float32), (k, 1))); s.K.append(np.tile(np.array([*lin(c2 or '#000000'), em], np.float32), (k, 1))); s.F.append(np.asarray(F, np.uint32) + s.n); s.n += k; return s
    def box(s, size, M, col, pt=None, c2=None, em=0., low=0.):
        V, N, U, F = CUBE; x, y, z = size; u = U.copy(); a = np.abs(N); u[:, 0] *= np.where(a[:, 0] > .5, y, x); u[:, 1] *= np.where(a[:, 2] > .5, y, z); return s.raw(V, N, u, F, M @ S(x, y, z), col, pt, c2, em, low)
    def rbox(s, size, M, col, r=.05, seg=3, **k):                                              # a box with really round edges (r in metres)
        h = np.array(size, float) / 2; r = min(r, h.min() * .98); q = np.tan(np.linspace(PI / 4, 0, seg + 1)); V, N, F = [], [], []; g = [(-1, -t) for t in q] + [(1, t) for t in q[::-1]]; m = len(g)
        for ax in range(3):
            for sg in (-1, 1):
                u, v = (ax + 1) % 3, (ax + 2) % 3; b = len(V)
                for (sv, dv) in g:
                    for (su, du) in g: d = np.zeros(3); d[ax], d[u], d[v] = sg, du, dv; d /= np.linalg.norm(d); p = np.zeros(3); p[ax], p[u], p[v] = sg * (h[ax] - r), su * (h[u] - r), sv * (h[v] - r); V.append(p + r * d); N.append(d)
                for j in range(m - 1):
                    for i in range(m - 1): c = b + j * m + i; F += [(c, c + 1, c + m + 1), (c, c + m + 1, c + m)] if sg > 0 else [(c, c + m + 1, c + 1), (c, c + m, c + m + 1)]
        V, N = np.array(V, np.float32), np.array(N, np.float32); A = np.abs(N); U = np.where((A[:, 0] > A[:, 1]) & (A[:, 0] > A[:, 2]), V[:, 1], V[:, 0]), np.where((A[:, 2] > A[:, 0]) & (A[:, 2] > A[:, 1]), V[:, 1], V[:, 2]); return s.raw(V, N, np.stack(U, 1), np.array(F, np.uint32), M, col, **k)
    def cyl(s, r, h, M, col, **k): V, N, U, F = CYL; return s.raw(V, N, U * (r, h), F, M @ S(r, r, h), col, **k)
    def cone(s, r, h, M, col, **k): V, N, U, F = CONE; return s.raw(V, N, U * (r, h), F, M @ S(r, r, h), col, **k)
    def sph(s, r, M, col, **k): V, N, U, F = SPH; return s.raw(V, N, U, F, M @ (S(r) if np.isscalar(r) else S(*r)), col, **k)
    def roof(s, w, d, h, M, col, **k): V, N, U, F = PRI; sl = math.hypot(w / 2, h); u = U * (d, sl); g = np.abs(N[:, 1]) > .5; u[g] = U[g] * (w, h); return s.raw(V, N, u, F, M @ S(w, d, h), col, **k)
    def rev(s, prof, M, col, n=20, **k): V, N, U, F = _rev(prof, n); return s.raw(V, N, U, F, M, col, **k)
    def strip(s, A, B, col, uv=None, up=(0, 0, 1), **k):                                 # ribbon between two lines of points
        A, B = np.array(A, float), np.array(B, float); n = len(A); V = np.concatenate([A, B]); d = np.gradient(A, axis=0); N = np.cross(B - A, d); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; N *= np.sign((N @ np.array(up, float)))[:, None] + 1e-9; N = np.concatenate([N, N]); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(A, axis=0), axis=1))]); w = np.linalg.norm(B - A, axis=1); U = np.concatenate([np.stack([w * 0, L], 1), np.stack([w, L], 1)]); F = [(i, i + 1, n + i + 1) for i in range(n - 1)] + [(i, n + i + 1, n + i) for i in range(n - 1)]; return s.raw(V, N, U, F, np.eye(4), col, **k)
    def tube(s, P, r, col, n=8, **k):
        P = np.array(P, float); m = len(P); d = np.gradient(P, axis=0); V, N, F = [], [], []
        for i in range(m): t = nrm(d[i]); a = nrm(np.cross(t, (0, 0, 1)) if abs(t[2]) < .9 else np.cross(t, (1, 0, 0))); b = np.cross(t, a); [(V.append(P[i] + r * (math.cos(q) * a + math.sin(q) * b)), N.append(math.cos(q) * a + math.sin(q) * b)) for q in np.linspace(0, 2 * PI, n, endpoint=False)]
        for i in range(m - 1):
            for j in range(n): F += [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n), (i * n + j, (i + 1) * n + (j + 1) % n, (i + 1) * n + j)]
        return s.raw(V, N, np.zeros((len(V), 2)), F, np.eye(4), col, **k)
    def cloth(s, G, col, **k):                                                              # grid of points (a, b, 3)
        G = np.asarray(G, float); a, b = G.shape[:2]; du, dv = np.gradient(G, axis=0), np.gradient(G, axis=1); N = np.cross(du, dv).reshape(-1, 3); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; q = np.arange(a * b).reshape(a, b); F = np.concatenate([np.stack([q[:-1, :-1], q[1:, :-1], q[1:, 1:]], -1).reshape(-1, 3), np.stack([q[:-1, :-1], q[1:, 1:], q[:-1, 1:]], -1).reshape(-1, 3)]); iu, iv = np.meshgrid(np.linspace(0, 1, b), np.linspace(0, 1, a)); w = np.linalg.norm(G[0, -1] - G[0, 0]) + 1e-6; h = np.linalg.norm(G[-1, 0] - G[0, 0]) + 1e-6; return s.raw(G.reshape(-1, 3), N, np.stack([iu.ravel() * w, iv.ravel() * h], 1), F, np.eye(4), col, **k)
    def mesh(s, V, F, M, col, **k):                                                                # any triangles, smooth
        V = np.asarray(V, np.float32); F = np.asarray(F, np.int64); n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); N = np.zeros_like(V); [np.add.at(N, F[:, i], n) for i in range(3)]; N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-12; return s.raw(V, N, V[:, :2], F.astype(np.uint32), M, col, **k)
    def big(s, path):
        """the same as a file, for large ones (much faster)"""
        L = []; f = open(path, 'wb')
        for k, a, t in (('p', s.V, np.float32), ('n', s.N, np.float32), ('u', s.U, np.float32), ('c', s.C, np.float32), ('t', s.P, np.float32), ('k', s.K, np.float32), ('i', s.F, np.uint32)): x = np.ascontiguousarray(np.concatenate(a), t); f.write(x.tobytes()); L.append([k, int(x.size)])
        f.close(); return L
    def out(s):
        if not s.V: s.box((.001, .001, .001), T(0, 0, -99), '#000000')
        import base64; b = lambda a, t: base64.b64encode(np.ascontiguousarray(np.concatenate(a), t).tobytes()).decode(); return dict(p=b(s.V, np.float32), n=b(s.N, np.float32), u=b(s.U, np.float32), c=b(s.C, np.float32), t=b(s.P, np.float32), k=b(s.K, np.float32), i=b(s.F, np.uint32))
