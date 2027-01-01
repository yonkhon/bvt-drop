"""The Rank Zero kit (9 Dec 2026): Lumen City plaza (ring square + Crown Tower + sky towers), Dim Quarter under the city,
the abyss (dragon under the city), rank tags (billboard decals over heads), looks jake2 (glasses, black jacket) / kade."""
import math, numpy as np
from props_ring import *
import adult as A
from PIL import Image, ImageDraw, ImageFont

TW = qp(0, DAIS_H, -1.5)     # Crown Tower base (on the dais, behind the ring centre)
DQ = (800., 0., 0.)          # Dim Quarter street centre (world)
STAT = (DQ[0] - 2.2, 0., DQ[2] - 10.5)   # old statue
LANT = (DQ[0] + 1.6, 0., DQ[2] - 2.)   # dead lantern post

# ------------------------------------------------------------------ looks
A.LOOKS['jake2'] = dict(skin='#F2C9A0', hair='#141416', hs='messy', top='#E9E6E0', top2='#000000', tpat=None, pants='#1C1E26', ppat=None, sleeves='long')
A.LOOKS['kade'] = dict(skin='#F2C9A0', hair='#F4F2EA', hs='short', top='#1C1C22', top2='#000000', tpat=None, pants='#1C1C22', ppat=None, sleeves='long')
def glasses(b, hd):
    for sx in (-1, 1):
        c = (sx * .095, .25, .262)
        for (dx, dy, w, h) in ((0, .055, .14, .018), (0, -.055, .14, .018), (-.07, 0, .018, .125), (.07, 0, .018, .125)):
            b.addM(hd @ T((c[0] + dx, c[1] + dy, c[2])) @ Sc((w, h, .02)), '#18181C')
        b.addM(hd @ T((sx * .225, .27, .14)) @ Sc((.02, .02, .25)), '#18181C')
    b.addM(hd @ T((0, .27, .262)) @ Sc((.04, .02, .02)), '#18181C')
def jake(b, p, yaw, **kw):
    """Jake (19): black messy hair, thin glasses, black jacket over a white tee"""
    o = A.person(b, p, yaw, 'jake2', **kw); A._coat(b, o['root'], '#16171C', collar='#16171C'); glasses(b, o['head']); return o
def emma(b, p, yaw, **kw): return A.person(b, p, yaw, 'emma', **kw)
def kade(b, p, yaw, **kw):
    """Kade (rank 99): white swept-back hair, long gold coat"""
    o = A.person(b, p, yaw, 'kade', **kw); A._coat(b, o['root'], '#D9A93A', long=True, collar='#F3D36B')
    hd = o['head']; b.addM(hd @ T((0, .5, -.12)) @ Rm(rotX(-.35)) @ Sc((.5, .14, .42)), '#F4F2EA', mesh=RBOX)   # swept-back hair
    t = o['root'] @ T((0, A.LEG, 0))
    for sy in (.25, .5): b.addM(t @ T((0, sy, .215)) @ Sc((.12, .04, .02)), '#FFF3B0', emis=.4)
    return o
def head_top(o, up=.55): return pt(o['head'], (0, up, 0))
HEADY = A.LEG + A.TH + .02 + .2 * A.HS     # adult head centre above the feet

# ------------------------------------------------------------------ rank tags (camera-facing number over a head)
FB = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
def _tag_img(txt, col):
    f = ImageFont.truetype(FB, 150); bb = f.getbbox(txt, stroke_width=12); w, h = bb[2] - bb[0] + 60, bb[3] - bb[1] + 60
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((30 - bb[0], 30 - bb[1]), txt, font=f, fill=col + (255,), stroke_width=12, stroke_fill=(20, 12, 4, 255))
    a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return np.clip(a, 0, 255).astype(np.uint8)
_TC = {}
GOLD, RED, ZERO, WHITE = (255, 214, 64), (255, 70, 60), (255, 40, 40), (235, 245, 255)
def tag_img(txt, col):
    k = (txt, col)
    if k not in _TC: _TC[k] = _tag_img(txt, col)
    return _TC[k]
def tag(cam, p, txt, col=GOLD, h=.42, k=1.):
    """decal: number floating at 3D point p (above a head), facing the camera; h = height in metres, k = pop scale"""
    if k <= .01: return None
    img = tag_img(txt, col); e = np.array(cam['eye'], np.float32); f = np.array(p, np.float32) - e; f /= np.linalg.norm(f)
    r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f); hh = h * k / 2; ww = hh * img.shape[1] / img.shape[0]
    c = np.array(p, np.float32)
    return (img, [tuple(c - r * ww + u * hh), tuple(c + r * ww + u * hh), tuple(c + r * ww - u * hh), tuple(c - r * ww - u * hh)])
def rank_of(i, seed=0):
    rg = np.random.default_rng(i * 31 + seed * 7); v = int(rg.integers(3, 95))
    return str(v), (GOLD if v >= 50 else RED)
def tags_for(cam, spots, k=1., seed=0, limit=40, dist=26., adult=False):
    out = []
    for i, p in enumerate(spots):
        d = math.dist(p, cam['eye'])
        if d > dist or d < 2.2: continue
        q = (p[0], p[1] + (2.75 if adult else 2.4), p[2]); n, c = rank_of(i, seed); t = tag(cam, q, n, c, .5, k)
        if t: out.append(t)
        if len(out) >= limit: break
    return out

# ------------------------------------------------------------------ Crown Tower
def crown_tower(b, t, lit=1., dark=0., crack=0., shards=0., col='#9FE6FF'):
    """crystal spire on the dais. lit 0..1 glow, dark -> black glass, crack -> glowing cracks, shards>0 -> exploded (pieces fly out)"""
    x, y, z = TW
    gl = max(0., lit * (1 - dark)); c1 = '#1A1E2A' if dark > .5 else col
    if shards > 0:
        rg = np.random.default_rng(3)
        for k in range(70):
            a = rg.uniform(0, 2 * math.pi); hh = rg.uniform(0, 30); v = rg.uniform(4, 16) * shards; up = rg.uniform(-2, 8) * shards
            p = (x + math.sin(a) * v, y + hh + up - 4 * shards * shards, z + math.cos(a) * v); s = rg.uniform(.4, 1.6) * (1 - .5 * shards)
            b.addM(T(p) @ Rm(rotY(a + shards * 3)) @ Rm(rotX(shards * 4 + k)) @ Sc((s, s * 1.8, s * .5)), ['#BFF2FF', '#FFFFFF', '#FFE08A'][k % 3], mesh=WEDGE, emis=1., fog=.2)
        return
    segs = [(3.0, 5.), (2.6, 5.), (2.2, 5.), (1.8, 5.), (1.4, 5.), (1.0, 4.), (.6, 3.)]
    yy = y
    for i, (r, hgt) in enumerate(segs):
        b.add((x, yy + hgt / 2, z), (r * 2, hgt, r * 2), c1, mesh=CYL, emis=.12 + .3 * gl, fog=.5)
        b.add((x, yy + hgt / 2, z), (r * 1.2, hgt * 1.001, r * 1.2), '#FFFFFF' if gl > .2 else '#2A3040', mesh=CYL, emis=.9 * gl, fog=.3)
        b.add((x, yy + hgt, z), (r * 2 + .5, .35, r * 2 + .5), '#D9A93A', mesh=CYL, emis=.15 + .2 * gl)
        yy += hgt
    b.addM(T((x, yy + 2.2, z)) @ Sc((.8, 4.4, .8)), c1, mesh=SPH, emis=.4 + .6 * gl, fog=.3)
    for k in range(6):   # crown points
        a = k / 6 * 2 * math.pi; b.addM(T((x + math.sin(a) * 1.2, yy + .6, z + math.cos(a) * 1.2)) @ Rm(rotZ(-math.sin(a) * .4)) @ Rm(rotX(math.cos(a) * .4)) @ Sc((.35, 1.4, .35)), '#E8B83A', mesh=WEDGE, emis=.2 + .4 * gl)
    if gl > .05:
        for k in range(14):   # rising motes
            a = k * 2.4 + t * .5; u = (t * .25 + k * .071) % 1.
            b.add((x + math.sin(a) * (3.4 - u), y + u * 30, z + math.cos(a) * (3.4 - u)), (.2, .2, .2), '#E8FBFF', mesh=SPH, emis=1., fog=.2)
    if crack > 0:
        rg = np.random.default_rng(9)
        for k in range(int(26 * crack)):
            a = rg.uniform(0, 2 * math.pi); h0 = rg.uniform(0, 30); r = 3.0 - h0 / 30 * 2.4 + .05
            b.addM(T((x + math.sin(a) * r, y + h0, z + math.cos(a) * r)) @ Rm(rotY(a)) @ Rm(rotZ(rg.uniform(-1, 1))) @ Sc((.08, rg.uniform(1.5, 4), .08)), '#FFFFFF', emis=1., fog=.1)
def tower_top(): return (TW[0], TW[1] + 36, TW[2])
def thread(b, a, c, t, col='#BFF2FF', w=.05, ph=0.):
    """thin light thread a->c with a mote travelling along it"""
    a = np.array(a, np.float32); c = np.array(c, np.float32); d = c - a; L = float(np.linalg.norm(d))
    if L < .1: return
    yaw = math.atan2(d[0], d[2]); pitch = -math.asin(float(d[1]) / L); m = (a + c) / 2
    b.addM(T(tuple(m)) @ Rm(rotY(yaw)) @ Rm(rotX(pitch)) @ Sc((w, w, L)), col, emis=.9, fog=.3)
    u = (t * .6 + ph) % 1.; q = a + d * u; b.add(tuple(q), (w * 4, w * 4, w * 4), '#FFFFFF', mesh=SPH, emis=1., fog=.2)

# ------------------------------------------------------------------ sky towers around the plaza (static)
def sky_towers(b):
    rg = np.random.default_rng(12)
    for k in range(26):
        a = -1.25 + k / 25 * 2.5; R = rg.uniform(48, 80); x, z = math.sin(a) * R, -math.cos(a) * R
        p = qp(x, 0, z - 6); w = rg.uniform(5, 9); hgt = rg.uniform(28, 62)
        b.add((p[0], hgt / 2, p[2]), (w, hgt, w), '#F3EFE6', mesh=RBOX)
        for j in range(int(hgt / 6)):
            b.add((p[0], 3 + j * 6, p[2]), (w + .3, .35, w + .3), '#D9A93A')
            for sx in (-1, 1): b.add((p[0] + sx * w * .25, 4.6 + j * 6, p[2] + w / 2 + .02), (w * .3, 1.6, .05), '#FFE6A8', emis=.25)
        if k % 3 == 0: b.add((p[0], hgt * .7, p[2] + w / 2 + 2), (w * 1.6, .5, 4), '#E8E2D4'); b.add((p[0], hgt * .7 + .6, p[2] + w / 2 + 3.8), (w * 1.6, .7, .15), '#D9A93A')
        b.addM(T((p[0], hgt + 1.4, p[2])) @ Sc((w * .5, 2.8, w * .5)), '#E8B83A', mesh=WEDGE)
    for k in range(5):   # floating platforms
        a = -.8 + k * .4; p = qp(math.sin(a) * 34, 16 + k % 3 * 5, -math.cos(a) * 34 - 6)
        b.add(p, (6, .8, 6), '#EDE7DA', mesh=CYL); b.add((p[0], p[1] - 1, p[2]), (3, 1.2, 3), '#D9A93A', mesh=CYL)

# ------------------------------------------------------------------ Dim Quarter (static, under the city)
def dim_quarter(b):
    x, y, z = DQ
    b.add((x, -.05, z - 6), (14, .1, 34), '#2A2A30', pat='tiles', col2='#1C1C22')
    b.add((x, 8.2, z - 6), (16, .4, 36), '#16171C')                       # the city's underside (ceiling)
    for k in range(6):                                                    # beams under the ceiling
        b.add((x, 7.7, z + 8 - k * 5.5), (16, .5, .5), '#22232A')
    for k, zz in enumerate((4, -6, -15)):                                 # grates + thin light shafts from the city above
        b.add((x + (1.5 if k % 2 else -1.5), 7.95, z + zz), (2.2, .1, 2.2), '#5A5C66')
        b.add((x + (1.5 if k % 2 else -1.5), 7.88, z + zz), (1.8, .04, 1.8), '#FFE8B0', emis=.8, fog=.15)
    rg = np.random.default_rng(5)
    for s in (-1, 1):                                                     # shacks on both sides
        for k in range(6):
            zz = z + 6 - k * 4.4; hh = rg.uniform(2.8, 4.2); xx = x + s * 5.2
            b.add((xx, hh / 2, zz), (3.4, hh, 3.8), ['#4A4A52', '#5A4A3E', '#3E4A52', '#55504A'][k % 4], tex=.3, texres=3.)
            b.add((xx - s * 1.72, 1.1, zz + .6), (.06, 2.0, .9), '#2A1E16')                             # door
            b.add((xx - s * 1.73, 2.4, zz - .9), (.05, .7, .8), '#FFB65A', emis=.35)                    # dim window
            b.add((xx, hh + .1, zz), (3.8, .2, 4.2), '#2E2E34')
        b.add((x + s * 3.3, 6.6, z - 6), (.35, .35, 34), '#4A4038', mesh=CYL, R=rotX(math.pi / 2))     # pipes
        b.add((x + s * 3.6, 6.1, z - 6), (.22, .22, 34), '#5A4A3A', mesh=CYL, R=rotX(math.pi / 2))
    sx, _, sz = STAT                                                      # statue pedestal (the statue body is dynamic)
    b.add((sx, .6, sz), (1.6, 1.2, 1.6), '#5E5E66', tex=.3)
    lx, _, lz = LANT
    b.add((lx, 1.2, lz), (.12, 2.4, .12), '#2A2A30', mesh=CYL); b.add((lx, 2.5, lz), (.5, .12, .5), '#2A2A30')
def dq_lamps(b, k=1.):
    """street lanterns of the Dim Quarter (k = brightness, for flicker); returns lights"""
    x, y, z = DQ; L = []
    for i, zz in enumerate((5, -1, -7, -13)):
        for s in (-1, 1):
            if (i + (s > 0)) % 2: continue
            p = (x + s * 3.0, 0, z + zz); b.add((p[0], 1.5, p[2]), (.1, 3., .1), '#2A2A30', mesh=CYL)
            b.add((p[0], 3.1, p[2]), (.34, .4, .34), '#FFB65A' if k > .2 else '#3A3026', emis=k, fog=.3)
            if k > .05: L.append(((p[0], 3.0, p[2]), 7., (1.6 * k, 1.05 * k, .5 * k)))
    return L
def statue(b, t, turn=0., eyes=0.):
    sx, _, sz = STAT; M = T((sx, 1.2, sz)) @ Rm(rotY(.5))
    st = '#7A7A84'
    for s in (-1, 1): b.addM(M @ T((s * .22, .55, 0)) @ Sc((.36, 1.1, .4)), st, mesh=RBOX, tex=.4)
    b.addM(M @ T((0, 1.55, 0)) @ Sc((.95, 1.0, .5)), st, mesh=RBOX, tex=.4)
    for s in (-1, 1): b.addM(M @ T((s * .62, 1.45, 0)) @ Sc((.3, 1.0, .32)), st, mesh=RBOX, tex=.4)
    Hd = M @ T((0, 2.4, 0)) @ Rm(rotY(turn))
    b.addM(Hd @ Sc((.78, .72, .72)), st, mesh=RBOX, tex=.4)
    b.addM(Hd @ T((0, .44, 0)) @ Sc((.85, .16, .8)), '#6A6A74', mesh=RBOX)
    for s in (-1, 1):
        b.addM(Hd @ T((s * .17, .05, .37)) @ Sc((.14, .08, .03)), '#7FE8FF' if eyes > .05 else '#3E3E46', emis=eyes, fog=.1)
    return pt(Hd, (0, .05, .4))
def lantern(b, k=0.):
    lx, _, lz = LANT; c = (lx, 2.95, lz)
    b.add((c[0], c[1] + .33, c[2]), (.5, .1, .5), '#2A2A30'); b.add((c[0], c[1] - .3, c[2]), (.44, .08, .44), '#2A2A30')
    for sx in (-1, 1):
        for sz in (-1, 1): b.add((c[0] + sx * .19, c[1], c[2] + sz * .19), (.05, .6, .05), '#2A2A30')
    b.add(c, (.34, .5, .34), '#BFF2FF' if k > .05 else '#4A4A52', emis=k, fog=.2)
    return c

# ------------------------------------------------------------------ the abyss (dragon under the city)
def abyss_dragon(b, t, k_open=0., jaw=0., lit=0., breath=0.):
    """the thing under the city: a huge dark dragon head in the cavern, eyes red"""
    x, y, z = CAVE
    M = T((x, 3.2 + .15 * math.sin(t * 1.3) * breath, z - 3.0)) @ Sc((1.9, 1.9, 1.9))
    body, sc = '#1E1A22', '#2E2634'
    b.addM(M @ Sc((1.9, 1.4, 2.4)), body, mesh=RBOX, tex=.4)
    b.addM(M @ T((0, -.15, 1.65)) @ Sc((1.4, .8, 1.5)), body, mesh=RBOX, tex=.4)
    for sx in (-.35, .35): b.addM(M @ T((sx, .12, 2.38)) @ Sc((.14, .1, .06)), '#5A1A10', emis=.15 * lit)
    J = M @ T((0, -.6, .3)) @ Rm(rotX(.55 * jaw)) @ T((0, 0, 1.0)); b.addM(J @ Sc((1.25, .35, 2.0)), sc, mesh=RBOX)
    if jaw > .1:
        b.addM(M @ T((0, -.6, 1.2)) @ Sc((1.0, .5 * jaw + .1, 1.6)), '#FF3A10', mesh=RBOX, emis=.6 * jaw)
        for kk in range(5):
            for sx in (-.48, .48): b.addM(M @ T((sx, -.75, .6 + kk * .4)) @ Sc((.1, .25, .1)), '#E8E0D0', mesh=SPH)
    hgt = .4 * max(k_open, .03)
    for sx in (-1, 1):
        b.addM(M @ T((sx * .52, .47, 1.2)) @ Sc((.55, hgt, .2)), '#FF2A10', mesh=SPH, emis=1., fog=.1)
        if k_open > .2: b.addM(M @ T((sx * .52, .47, 1.3)) @ Sc((.08, hgt * .85, .04)), '#100404')
        b.addM(M @ T((sx * .52, .47 + hgt / 2 + .05, 1.22)) @ Sc((.7, .1, .2)), '#141016', mesh=RBOX)
        b.addM(M @ T((sx * .52, .47 - hgt / 2 - .05, 1.22)) @ Sc((.7, .1, .2)), '#141016', mesh=RBOX)
        for kk in range(3): b.addM(M @ T((sx * (.55 + kk * .12), .85 + kk * .35, -.7 - kk * .45)) @ Rm(rotX(-.7)) @ Sc((.22 - kk * .05, .7, .22 - kk * .05)), '#4A4250', mesh=CYL)
    for kk in range(4): b.addM(M @ T((0, .75 - kk * .05, -.2 - kk * .45)) @ Sc((.16, .45, .3)), '#3A2E44', mesh=SPH)
    for kk in range(6):   # chains
        for sx in (-1, 1): b.add((x + sx * (4 + kk * .2), 6 - kk * .2, z - 3 + kk * .5), (.35, .35, .35), '#3A3A44', mesh=CYL)
    return pt(M, (0, .3, 1.2))

def sets_rz():
    st = town(); square(st); vip_box(st); sky_towers(st); dim_quarter(st); cave(st, '#14121C'); return st

def glow_eyes(b, o, k=1., col='#8FF0FF'):
    if k <= 0: return
    hd = o['head']
    for sx in (-1, 1):
        b.addM(hd @ T((sx * .075, .245, .245)) @ Sc((.08, .09, .025)), col, mesh=SPH, emis=k, fog=0.)
        b.addM(hd @ T((sx * .075, .245, .27)) @ Sc((.16 * k, .05 * k, .01)), '#FFFFFF', mesh=SPH, emis=k, fog=0.)
def hand_glow(b, o, side, t, k=1., col='#8FF0FF'):
    if k <= 0: return
    hp = pt(o[side]); s = .22 * k * (1 + .12 * math.sin(t * 18))
    b.add(hp, (s * 1.6, s * 1.6, s * 1.6), col, mesh=SPH, emis=.7, fog=.2); b.add(hp, (s, s, s), '#FFFFFF', mesh=SPH, emis=1., fog=.1)
def aura(b, o, t, k=1., col='#8FF0FF', r=.8):
    """swirling light motes + ground ring around a character"""
    if k <= .02: return
    rt = o['root']; c = pt(rt, (0, 1.2, 0))
    for i in range(16):
        a = t * 2.6 + i * .393; y = .2 + (i * .29 + t * 1.1) % 2.4
        b.add((c[0] + math.sin(a) * r, rt[1, 3] + y, c[2] + math.cos(a) * r), (.08 * k + .02,) * 3, col, mesh=SPH, emis=k, fog=.2)
    b.add((c[0], rt[1, 3] + .03, c[2]), (2.2 * k, .02, 2.2 * k), col, mesh=CYL, emis=.6 * k, fog=.3)
def broom(b, o, side='r', t=0.):
    hp = pt(o[side]); b.addM(T((hp[0], hp[1] - .2, hp[2] + .15)) @ Rm(rotX(.35 + .2 * math.sin(t * 6))) @ Sc((.06, 1.6, .06)), '#8A6A3A', mesh=CYL)
    q = (hp[0], hp[1] - .95, hp[2] + .45 + .1 * math.sin(t * 6)); b.add(q, (.45, .25, .15), '#C9A46A')
