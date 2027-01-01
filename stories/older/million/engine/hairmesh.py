"""Sculpted hair (Dec 2026): each hairstyle is ONE smooth mesh (signed-distance sculpt -> marching cubes), like a Roblox
catalog hair accessory, in head-local coordinates (the head matrix hd from char*). HAIR[style] -> mesh id; hair(b, hd, style, col)."""
import os, numpy as np
import eng2
from eng2 import *
H_ = .0092; LO = np.array([-.36, -.14, -.48]); HI = np.array([.36, .72, .42])
def _grid(h=None):
    h = h or H_; xs = [np.arange(LO[i], HI[i] + h, h, dtype=np.float32) for i in range(3)]
    return np.meshgrid(*xs, indexing='ij')
def ell(P, c, r): q = [(P[i] - c[i]) / r[i] for i in range(3)]; return (np.sqrt(q[0] ** 2 + q[1] ** 2 + q[2] ** 2) - 1) * min(r)
def box(P, c, h): q = [np.abs(P[i] - c[i]) - h[i] for i in range(3)]; o = np.sqrt(sum(np.maximum(x, 0) ** 2 for x in q)); return o + np.minimum(np.maximum(np.maximum(q[0], q[1]), q[2]), 0)
def cone(P, a, b, ra, rb):
    a = np.asarray(a, np.float32); b = np.asarray(b, np.float32); ba = b - a; L2 = float(ba @ ba)
    pa = [P[i] - a[i] for i in range(3)]; t = np.clip((pa[0] * ba[0] + pa[1] * ba[1] + pa[2] * ba[2]) / L2, 0, 1)
    d = np.sqrt(sum((pa[i] - ba[i] * t) ** 2 for i in range(3))); return d - (ra + (rb - ra) * t)
def chain(P, pts):
    d = None
    for p0, p1 in zip(pts[:-1], pts[1:]):
        e = cone(P, p0[:3], p1[:3], p0[3], p1[3]); d = e if d is None else np.minimum(d, e)
    return d
def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)
def face_cut(P, d, y=.395, half=.207, side_y=.25):
    """keep the face clear: remove hair in front of the face below the fringe line (sideburns may come lower)"""
    cut = box(P, (0, (y - .3) / 2, .3), (half, (y + .3) / 2, .3))
    side = box(P, (0, (side_y - .3) / 2, .3), (.4, (side_y + .3) / 2, .3))
    return np.maximum(d, -np.minimum(cut, side))
def messy(P):
    d = ell(P, (0, .37, -.03), (.278, .205, .292))
    d = smin(d, ell(P, (0, .25, -.11), (.262, .25, .205)), .04)
    for s in (-1, 1): d = smin(d, ell(P, (s * .222, .27, .03), (.058, .13, .13)), .03)
    locks = [[(-.16, .47, .02, .085), (-.19, .47, .14, .07), (-.2, .43, .24, .04), (-.19, .41, .275, .012)],
             [(-.04, .49, .02, .09), (-.05, .49, .16, .075), (-.03, .45, .25, .045), (0., .42, .285, .012)],
             [(.09, .49, .02, .085), (.12, .48, .15, .07), (.15, .44, .235, .04), (.18, .42, .26, .012)],
             [(.2, .45, 0., .07), (.25, .43, .1, .05), (.265, .395, .16, .015)],
             [(-.06, .52, -.1, .085), (-.1, .575, -.16, .05), (-.14, .59, -.17, .012)],
             [(.07, .52, -.12, .085), (.09, .565, -.19, .05), (.1, .58, -.225, .012)],
             [(0, .47, -.2, .085), (.01, .5, -.29, .05), (.02, .5, -.335, .012)],
             [(-.2, .42, -.15, .075), (-.255, .43, -.22, .045), (-.28, .42, -.25, .012)],
             [(.2, .42, -.15, .075), (.255, .43, -.21, .045), (.28, .42, -.24, .012)]]
    for L in locks: d = smin(d, chain(P, L), .022)
    return face_cut(P, d)
def pony(P):
    d = ell(P, (0, .385, -.02), (.272, .175, .29))
    d = smin(d, ell(P, (0, .25, -.07), (.258, .26, .24)), .035)
    for s in (-1, 1): d = smin(d, chain(P, [(s * .2, .4, .1, .05), (s * .238, .3, .12, .045), (s * .245, .17, .1, .034), (s * .235, .06, .08, .014)]), .02)
    d = smin(d, chain(P, [(-.2, .46, .1, .06), (-.08, .465, .22, .055), (.06, .44, .27, .04), (.15, .41, .26, .015)]), .03)   # side-swept bangs
    d = smin(d, chain(P, [(.12, .46, .12, .05), (.19, .44, .2, .035), (.22, .41, .22, .012)]), .02)
    d = smin(d, chain(P, [(0, .5, -.28, .1), (.03, .48, -.39, .115), (.09, .35, -.44, .105), (.15, .19, -.42, .09), (.19, .05, -.37, .07), (.21, -.07, -.31, .04), (.2, -.13, -.27, .012)]), .03)
    return face_cut(P, d, y=.40)
def cylcap(P, c, r, h):
    """vertical capped cylinder centred at c, radius r, half-height h"""
    d0 = np.sqrt((P[0] - c[0]) ** 2 + (P[2] - c[2]) ** 2) - r; d1 = np.abs(P[1] - c[1]) - h
    return np.minimum(np.maximum(d0, d1), 0) + np.sqrt(np.maximum(d0, 0) ** 2 + np.maximum(d1, 0) ** 2)
def rbox(P, c, h, r=.03): return box(P, c, [x - r for x in h]) - r
def U(*ds, k=.03):
    d = ds[0]
    for e in ds[1:]: d = smin(d, e, k)
    return d
def classic(P):
    """Jake's ORIGINAL hair (The Six era) as one piece: rounded crown, fuller back, two swept fringe pieces, side pieces"""
    d = U(ell(P, (0, .405, -.03), (.285, .165, .285)), ell(P, (0, .285, -.16), (.275, .185, .155)),
          ell(P, (-.06, .415, .165), (.175, .05, .115)), ell(P, (.13, .405, .155), (.115, .045, .105)),
          ell(P, (-.24, .30, .02), (.052, .115, .152)), ell(P, (.24, .30, .02), (.052, .115, .152)), k=.035)
    return face_cut(P, d, y=.39)
def short(P):
    d = U(ell(P, (0, .42, -.01), (.26, .1, .26)), ell(P, (0, .32, -.12), (.258, .16, .16)), ell(P, (0, .36, .02), (.25, .1, .2)), k=.04)
    return face_cut(P, d, y=.40)
def bun(P):
    d = U(ell(P, (0, .42, -.02), (.265, .115, .265)), ell(P, (0, .6, -.08), (.125, .115, .125)), ell(P, (0, .3, -.14), (.265, .175, .155)),
          ell(P, (-.2, .32, .12), (.08, .13, .08)), ell(P, (.2, .32, .12), (.08, .13, .08)), k=.035)
    return face_cut(P, d, y=.40)
def long_(P):
    d = U(ell(P, (0, .42, -.02), (.275, .125, .275)), cylcap(P, (0, .3, -.06), .255, .16), rbox(P, (0, .06, -.2), (.28, .33, .11), .06),
          rbox(P, (-.24, .12, 0), (.055, .25, .18), .04), rbox(P, (.24, .12, 0), (.055, .25, .18), .04), k=.04)
    return face_cut(P, d, y=.40, side_y=-.3)
def long2(P):
    d = U(ell(P, (0, .425, -.02), (.27, .12, .27)), cylcap(P, (0, .27, -.055), .255, .19), rbox(P, (0, .1, -.15), (.25, .31, .11), .07),
          rbox(P, (-.215, .1, -.02), (.05, .28, .13), .04), rbox(P, (.215, .1, -.02), (.05, .28, .13), .04),
          ell(P, (-.06, .41, .19), (.17, .05, .06)), ell(P, (.11, .405, .19), (.11, .045, .05)), k=.035)
    return face_cut(P, d, y=.40, side_y=-.3)
def pig(P):
    d = U(ell(P, (0, .425, -.02), (.27, .12, .27)), cylcap(P, (0, .27, -.055), .255, .19), ell(P, (0, .09, -.09), (.24, .05, .18)),
          ell(P, (-.06, .41, .19), (.17, .05, .06)), ell(P, (.11, .405, .19), (.11, .045, .05)), k=.035)
    for s_ in (-1, 1): d = smin(d, chain(P, [(s_ * .29, .32, -.1, .075), (s_ * .33, .22, -.1, .08), (s_ * .34, .1, -.09, .07), (s_ * .33, -.02, -.08, .05), (s_ * .31, -.1, -.07, .02)]), .03)
    return face_cut(P, d, y=.40)
def bob(P):
    d = U(ell(P, (0, .43, -.02), (.27, .125, .27)), cylcap(P, (0, .24, -.07), .27, .23), rbox(P, (-.235, .17, .05), (.055, .2, .15), .04),
          rbox(P, (.235, .17, .05), (.055, .2, .15), .04), rbox(P, (0, .02, -.1), (.28, .07, .2), .05), rbox(P, (0, .405, .2), (.23, .06, .05), .03), k=.03)
    return face_cut(P, d, y=.38, side_y=-.3)
def bald(P): return U(ell(P, (0, .2, -.19), (.25, .1, .1)), ell(P, (-.2, .24, -.08), (.07, .09, .12)), ell(P, (.2, .24, -.08), (.07, .09, .12)), k=.03)
def cap_hat(P):
    return U(ell(P, (0, .45, 0), (.27, .13, .27)), cylcap(P, (0, .42, 0), .262, .06), rbox(P, (0, .43, .28), (.2, .018, .12), .015), k=.015)
def beanie(P):
    """knit beanie with a folded cuff (one piece)"""
    d = U(ell(P, (0, .41, -.01), (.268, .2, .27)), cylcap(P, (0, .34, -.01), .262, .05), k=.02)
    return np.maximum(d, -box(P, (0, -.1, 0), (.5, .4, .5)))
STYLES = dict(beanie=beanie, messy=messy, pony=pony, classic=classic, short=short, bun=bun, long=long_, long2=long2, pig=pig, bob=bob, bald=bald, cap_hat=cap_hat)
def build(fn, h=None):
    from skimage import measure
    h = h or H_; X, Y, Z = _grid(h); P = (X, Y, Z); v = fn(P).astype(np.float32)
    verts, faces, normals, _ = measure.marching_cubes(v, 0., spacing=(h, h, h), gradient_direction='descent')
    verts = verts + LO.astype(np.float32)
    # light Laplacian smoothing (keeps the sculpt soft, like a catalog mesh)
    n = len(verts); acc = np.zeros_like(verts); cnt = np.zeros(n, np.float32)
    for i in range(3):
        a, b_ = faces[:, i], faces[:, (i + 1) % 3]
        np.add.at(acc, a, verts[b_]); np.add.at(acc, b_, verts[a]); np.add.at(cnt, a, 1); np.add.at(cnt, b_, 1)
    verts = verts * .5 + (acc / np.maximum(cnt, 1)[:, None]) * .5
    p0, p1, p2 = verts[faces[:, 0]], verts[faces[:, 1]], verts[faces[:, 2]]; g = np.cross(p1 - p0, p2 - p0)
    flip = (g * (normals[faces[:, 0]] + normals[faces[:, 1]] + normals[faces[:, 2]])).sum(1) < 0; faces[flip] = faces[flip][:, [0, 2, 1]]
    normals /= np.linalg.norm(normals, axis=1, keepdims=True) + 1e-9
    # orient outward: normals must point away from the inside (sdf < 0)
    c = verts.mean(0); out = ((verts - c) * normals).sum(1).mean()
    if out < 0: normals = -normals
    p0, p1, p2 = verts[faces[:, 0]], verts[faces[:, 1]], verts[faces[:, 2]]; g = np.cross(p1 - p0, p2 - p0)
    flip = (g * (normals[faces[:, 0]] + normals[faces[:, 1]] + normals[faces[:, 2]])).sum(1) < 0; faces[flip] = faces[flip][:, [0, 2, 1]]
    return np.concatenate([verts, normals], 1).astype(np.float32), faces.astype(np.uint32)
_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hair_cache'); os.makedirs(_DIR, exist_ok=True)
HAIR, HAIR_LO = {}, {}
for nm, fn in STYLES.items():
    for tag, h, D in (('', H_, HAIR), ('_lo', .017, HAIR_LO)):
        f = os.path.join(_DIR, nm + tag + '.npz')
        if os.path.exists(f): z = np.load(f); V, I = z['V'], z['I']
        else: V, I = build(fn, h); np.savez_compressed(f, V=V, I=I)
        D[nm] = eng2.add_mesh(V, I)
def hair(b, hd, style, col, tie='#F2C94C', cap=None, lod='hi'):
    if style == 'cap': style = 'short'; cap = cap or '#2A4C8C'
    if style not in HAIR: style = 'short'
    H = HAIR if lod == 'hi' else HAIR_LO
    b.addM(hd, col, mesh=H[style])
    if style == 'pony': b.addM(hd @ T((0, .465, -.25)) @ Rm(rotX(1.0)) @ Sc((.17, .08, .17)), tie, mesh=CYL)
    if cap: b.addM(hd, cap, mesh=H['cap_hat'])
