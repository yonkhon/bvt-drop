"""Pop-style helpers shared by every story (from kits/the-six/props_six.py, 6 Dec 2026 pop style).
pop(t,t0) 0->1.15->1 ease-out-back;  popout(t,t0,t1) pop in then shrink away;  squash(t,t0) squash-and-stretch (sx, sy);
xadd(b, tmp, pivot, s) adds batch tmp scaled about pivot (use with pop/squash);  beam(b,p,q,w,col) glowing rod;  burst(b,c,t,t0,col) radial sparkles;
hearts(b,c,t,t0) heart burst;  heart(b,p,s,col) one blocky heart;  tears(b, head_matrix, t) crying face;  orb() glowing ball."""
import math, numpy as np
from eng2 import B, T, Sc, Rm, rotX, rotY, rotZ, CUBE, CYL, SPH, RBOX
from story import clamp, ease, eo, eob
def _xadd(b, tmp, G):
    while len(b.rows) < len(tmp.rows): b.rows.append([])
    for k, rows in enumerate(tmp.rows):
        for r in rows:
            M = r[:16].reshape(4, 4).T; r2 = r.copy(); r2[:16] = (G @ M).T.reshape(-1); b.rows[k].append(r2)
def pop(t, t0, d=.22):
    if t < t0: return 0.
    return eob((t - t0) / d)
def popout(t, t0, t1, d=.22, d2=.15):
    if t < t0 or t > t1: return 0.
    return pop(t, t0, d) * clamp((t1 - t) / d2)
def squash(t, t0, amt=.22, k=9.):
    if t < t0: return 1., 1.
    u = t - t0; w = amt * math.exp(-u * k) * math.cos(u * 26)
    return 1 + w * .55, 1 - w
def xadd(b, tmp, pivot, s=(1, 1, 1)):
    if isinstance(s, (int, float)): s = (s, s, s)
    G = T(pivot) @ Sc(s) @ T(tuple(-v for v in pivot)); _xadd(b, tmp, G)
def beam(b, p, q, w, col, emis=1., fog=.2):
    p, q = np.array(p, np.float32), np.array(q, np.float32); d = q - p; L = float(np.linalg.norm(d))
    if L < 1e-3: return
    y = d / L; x = np.cross(y, [0, 0, 1.])
    if np.linalg.norm(x) < 1e-4: x = np.cross(y, [1., 0, 0])
    x = x / np.linalg.norm(x); z = np.cross(x, y)
    R = np.stack([x, y, z], 1).astype(np.float32); b.add(tuple((p + q) / 2), (w, L, w), col, R=R, emis=emis, fog=fog)
def burst(b, c, t, t0, col, n=10, r=1.6, size=.22, dur=.45, emis=1.):
    u = t - t0
    if not (0 <= u < dur): return
    k = eo(u / dur); s_ = size * (1 - k) * pop(t, t0, .08)
    for i in range(n):
        a = i / n * 2 * math.pi + .3; e = .6 * math.sin(i * 2.1)
        b.add((c[0] + math.cos(a) * r * k, c[1] + math.sin(a) * r * k * .8 + e * k, c[2] + math.sin(a + 1) * .3 * k), (s_, s_, s_), col, mesh=SPH, emis=emis, fog=.2)
def orb(b, c, r, col='#FFF4C4', halo='#FFD45A', emis=1.2):
    if r <= 0: return
    b.add(c, (r, r, r), col, mesh=SPH, emis=emis * 1.3, fog=.2); b.add(c, (r * 1.55, r * 1.55, r * 1.55), halo, mesh=SPH, emis=.75, fog=.2)
def heart(b, p, s=.3, col='#FF4F7A', emis=.9, yaw=0.):
    """blocky heart facing +z (two spheres + a rotated box)"""
    G = T(p) @ Rm(rotY(yaw)) @ Sc((s, s, s))
    for sx in (-1, 1): b.addM(G @ T((sx * .27, .18, 0)) @ Sc((.62, .62, .4)), col, mesh=SPH, emis=emis, fog=.2)
    b.addM(G @ T((0, -.12, 0)) @ Rm(rotZ(math.pi / 4)) @ Sc((.6, .6, .38)), col, mesh=RBOX, emis=emis, fog=.2)
def hearts(b, c, t, t0, n=7, r=1.3, size=.28, dur=1.1, col='#FF4F7A', yaw=0.):
    """hearts popping out radially, floating up and shrinking"""
    u = t - t0
    if not (0 <= u < dur): return
    for i in range(n):
        a = i / n * 2 * math.pi + .5; k = eo(u / dur); s = size * pop(t, t0 + i * .03, .18) * (1 - clamp((u - dur * .6) / (dur * .4)))
        if s <= 0: continue
        heart(b, (c[0] + math.cos(a) * r * k * math.cos(yaw), c[1] + math.sin(a) * r * k * .7 + .6 * k, c[2] - math.cos(a) * r * k * math.sin(yaw)), s, col, yaw=yaw)
def tears(b, hd, t, amt=1., hs=1.):
    """crying face: drops sliding down the cheeks + a wet streak (hd = head matrix from char()/person())"""
    for sx, ph in ((-1, 0.), (1, .5)):
        u = ((t * .8 + ph) % 1.)
        b.addM(hd @ T((sx * .12, .2 - u * .22, .245)) @ Sc((.045, .07, .03)), '#9FD8FF', mesh=SPH, emis=.8 * amt, fog=.1)
        b.addM(hd @ T((sx * .12, .19, .24)) @ Sc((.03, .12, .015)), '#BFE6FF', emis=.5 * amt, fog=.1)
def one_tear(b, hd, t, t0, sx=1):
    """a single tear sliding down one cheek from t0"""
    u = t - t0
    if u < 0: return
    f = clamp(u / 1.6)
    b.addM(hd @ T((sx * .12, .2 - f * .24, .245)) @ Sc((.05, .075, .03)), '#9FD8FF', mesh=SPH, emis=.9, fog=.1)
    b.addM(hd @ T((sx * .12, .2 - f * .12, .243)) @ Sc((.028, .02 + f * .22, .012)), '#BFE6FF', emis=.6, fog=.1)
