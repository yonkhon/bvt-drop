"""Bubble Boy kit (15 Dec 2026): Coralhaven, a city inside a glass dome at the bottom of the ocean. At 19 everyone touches the Tide
Pearl and gets a sea power; a POWER LEVEL pill (wave icon + 'LV 40') floats over every head. Jake got bubbles: LV 0.
Props: level pills (ltag / ltags_for), the Tide Pearl (giant clam + glowing pearl on the dais), sea dressing (coral towers, kelp,
dome ribs, light shafts), fish schools, rising sea motes, camera-facing BUBBLE decals (see-through, gold rim), water jets / waves,
the dome crack, Brax Riptide (rival, LV 99: slick blue hair, long teal coat with white fins), old Pearl (dome-glass scrubber, yellow
overalls + squeegee), crate, needle, the trench leviathan (eyes on the FRONT, gold like Jake's power, blows a bubble back)."""
import math, numpy as np
from props_gh import *
import props_gh as G
import props_rz as PR
import adult as A
from PIL import Image, ImageDraw, ImageFont

GOLDP = '#FFC93A'                     # Jake's power colour (gold bubbles; the world is blue-teal)
SEA = ['#2EC4B6', '#3A86FF', '#FF6B6B', '#FFB4A2', '#7BDFF2', '#B388EB']
A.LOOKS.update({
 'brax': dict(skin='#E8B890', hair='#1E6FD9', hs='short', top='#0B3C5D', top2='#000000', tpat=None, pants='#0B2A40', ppat=None, sleeves='long'),
 'pearl': dict(skin='#D9A47E', hair='#E4E4EA', hs='bun', top='#F2C230', top2='#000000', tpat=None, pants='#E0A81E', ppat=None, sleeves='long'),
})

# ------------------------------------------------------------------ power-level pills (camera-facing decal over a head)
FBK3 = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
AQUA, GOLDL, ZEROC, WHITEL, BLUEL = (90, 230, 255), (255, 206, 60), (255, 80, 70), (240, 248, 255), (70, 150, 255)
def _lv_img(txt, col):
    f = ImageFont.truetype(FBK3, 150); s = f'LV {txt}'; bb = f.getbbox(s, stroke_width=12); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    iw = 170; w, h = int(40 + iw + 30 + tw + 60), int(max(th, 150) + 70)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cy = h // 2
    d.rounded_rectangle([4, 4, w - 4, h - 4], h // 2 - 4, fill=(6, 22, 48, 220), outline=col + (255,), width=10)
    if txt == '0':      # a popped bubble: broken ring
        d.arc([40, cy - 70, 40 + iw - 30, cy + 70], 40, 320, fill=col + (255,), width=14)
        for a in (0, 1, 2): d.line([150 + a * 6, cy - 40 + a * 40, 176 + a * 8, cy - 52 + a * 46], fill=col + (255,), width=9)
    else:               # a wave icon
        pts = [(40 + k * 6, cy + 18 - 34 * math.sin(k * .21)) for k in range(26)]
        d.line(pts, fill=col + (255,), width=18, joint='curve'); d.ellipse([40 + 8, cy + 26, 40 + iw - 30, cy + 50], fill=col + (200,))
    d.text((40 + iw + 30 - bb[0], cy - th / 2 - bb[1]), s, font=f, fill=col + (255,), stroke_width=12, stroke_fill=(4, 14, 30, 255))
    a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return np.clip(a, 0, 255).astype(np.uint8)
_LC = {}
def lv_img(txt, col):
    k = (txt, col)
    if k not in _LC:
        if len(_LC) > 300: _LC.clear()
        _LC[k] = _lv_img(txt, col)
    return _LC[k]
def ltag(cam, p, txt, col=AQUA, h=.42, k=1.):
    """level pill decal at 3D point p, facing the camera (same signature as props_rz.tag / props_nv.etag)"""
    if k <= .01: return None
    img = lv_img(txt, col); e = np.array(cam['eye'], np.float32); f = np.array(p, np.float32) - e; f /= np.linalg.norm(f)
    r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f); hh = h * k / 2; ww = hh * img.shape[1] / img.shape[0]
    c = np.array(p, np.float32)
    return (img, [tuple(c - r * ww + u * hh), tuple(c + r * ww + u * hh), tuple(c + r * ww - u * hh), tuple(c - r * ww - u * hh)])
def level_of(i, seed=0):
    rg = np.random.default_rng(i * 41 + seed * 13); v = int(rg.integers(12, 96)); return str(v), (GOLDL if v >= 80 else AQUA)
def ltags_for(cam, spots, k=1., seed=0, limit=40, dist=26., h=.5):
    out = []
    for i, p in enumerate(spots):
        d = math.dist(p, cam['eye'])
        if d > dist or d < 2.2: continue
        n, c = level_of(i, seed); t = ltag(cam, (p[0], p[1] + 2.75, p[2]), n, c, h, k)
        if t: out.append(t)
        if len(out) >= limit: break
    return out
def lv_roll(T_, t0, v0, v1, dur=1.):
    u = max(0., min(1., (T_ - t0) / dur)); return str(int(round(v0 + (v1 - v0) * (1 - (1 - u) ** 3))))

# ------------------------------------------------------------------ bubbles (2D see-through decals placed in 3D)
def _bub_img(col=(255, 206, 60), sz=360):
    S2 = 2; n = sz * S2; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = n / 2; r = n / 2 - 6 * S2
    d.ellipse([c - r, c - r, c + r, c + r], fill=(220, 245, 255, 34))
    for k, (cc, w_) in enumerate(((col, 16), ((140, 240, 255), 9), ((255, 140, 220), 6))):
        rr = r - k * 10 * S2; d.ellipse([c - rr, c - rr, c + rr, c + rr], outline=cc + (235 - k * 50,), width=w_ * S2)
    d.ellipse([c - r * .66, c - r * .5, c - r * .44, c - r * .3], fill=(255, 255, 255, 170))
    d.ellipse([c + r * .3, c + r * .42, c + r * .48, c + r * .58], fill=(255, 255, 255, 150))
    im = im.resize((sz, sz), Image.LANCZOS); a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return np.clip(a, 0, 255).astype(np.uint8)
_BC = {}
def bub_img(col=(255, 206, 60), big=False):
    k = (col, big)
    if k not in _BC: _BC[k] = _bub_img(col, 900 if big else 360)
    return _BC[k]
def bubble(cam, c, r, k=1., col=(255, 206, 60), big=False, wob=0., t=0.):
    """camera-facing see-through bubble of radius r at c (k = pop scale; wob = wobble)"""
    if k <= .01 or r * k <= .005: return None
    img = bub_img(col, big); e = np.array(cam['eye'], np.float32); f = np.array(c, np.float32) - e; dn = np.linalg.norm(f)
    if dn < .3: return None
    f /= dn; rr = np.cross(f, [0, 1, 0]); rr /= np.linalg.norm(rr); u = np.cross(rr, f)
    sx = r * k * (1 + wob * .06 * math.sin(t * 9)); sy = r * k * (1 - wob * .06 * math.sin(t * 9)); cc = np.array(c, np.float32)
    return (img, [tuple(cc - rr * sx + u * sy), tuple(cc + rr * sx + u * sy), tuple(cc + rr * sx - u * sy), tuple(cc - rr * sx - u * sy)])
def bubble_pop(b, c, t, t0, r=.4, col='#BFF2FF'):
    """little droplets flying out where a bubble popped"""
    u = t - t0
    if not (0 <= u < .5): return
    for i in range(10):
        a = i / 10 * 2 * math.pi; q = (c[0] + math.cos(a) * r * (1 + 3 * u), c[1] + math.sin(a) * r * (1 + 3 * u) - u * u, c[2]); s = .05 * (1 - u * 1.6)
        if s > 0: b.add(q, (s, s, s), col, mesh=SPH, emis=.7, fog=.1)

# ------------------------------------------------------------------ the Tide Pearl (plaza symbol: giant clam on the dais)
def tide_pearl(b, t, lit=1., dark=0., crack=0., shards=0., glow=0., **kw):
    x, y, z = PR.TW; gl = max(0., lit * (1 - .7 * dark)) + .6 * glow
    for s in (-1, 1):                                                        # shell halves: lower bowl, upper lid tilted open
        for k in range(7):
            a = (k - 3) * .36
            b.addM(T((x, y + .6, z)) @ Rm(rotY(a)) @ T((0, 0, 1.6)) @ Rm(rotX(-.15)) @ Sc((1.0, .55, 3.4)), '#F7D9C4' if k % 2 else '#F2C1A8', mesh=RBOX)
            if s > 0: b.addM(T((x, y + 1.0, z - 1.4)) @ Rm(rotX(-1.05)) @ Rm(rotY(a)) @ T((0, 0, 1.7)) @ Sc((1.0, .45, 3.4)), '#F7D9C4' if k % 2 else '#EFB59A', mesh=RBOX)
    c = (x, y + 2.4, z + .6)
    b.add(c, (2.4, 2.4, 2.4), '#EAE2F0' if gl > .2 else '#7A8A96', mesh=SPH, emis=.12 + .28 * gl, fog=.3)
    b.add((c[0] - .45, c[1] + .5, c[2] + .95), (.5, .4, .3), '#FFFFFF', mesh=SPH, emis=.6 * gl, fog=.2)
    if gl > .05:
        for k in range(14):                                                   # glowing motes rising from the pearl
            a = k * 2.4 + t * .6; u = (t * .22 + k * .071) % 1.
            b.add((x + math.sin(a) * (2.4 - u), y + 2 + u * 20, z + math.cos(a) * (2.4 - u)), (.18, .18, .18), '#DFFBFF', mesh=SPH, emis=1., fog=.2)
def pearl_top(): return (PR.TW[0], PR.TW[1] + 14, PR.TW[2])
def pearl_c(): return (PR.TW[0], PR.TW[1] + 2.4, PR.TW[2] + .6)

# ------------------------------------------------------------------ static sea dressing
CRACK = qp(5., 27., -34.)          # the dome crack (seen above the hall), and where the jet lands
JET_END = qp(4.0, 0., -9.)
def coral_towers(b):
    rg = np.random.default_rng(21)
    for k in range(26):
        a = -1.25 + k / 25 * 2.5; R = rg.uniform(46, 76); x, z = math.sin(a) * R, -math.cos(a) * R
        p = qp(x, 0, z - 6); w = rg.uniform(5, 9); hgt = rg.uniform(22, 48); col = SEA[k % 6]
        b.add((p[0], hgt / 2, p[2]), (w, hgt, w), col, mesh=CYL, tex=.25, texres=2.)
        for j in range(int(hgt / 7)):
            b.add((p[0], 3 + j * 7, p[2]), (w + .4, .5, w + .4), '#F4EBD0', mesh=CYL)
            b.add((p[0], 4.8 + j * 7, p[2] + w / 2 + .02), (w * .5, 1.5, .05), '#FFF1B8', emis=.35)
        b.addM(T((p[0], hgt + 2., p[2])) @ Sc((w * .9, 4., w * .9)), col, mesh=SPH)
        for s in (-1, 1): b.addM(T((p[0] + s * w * .45, hgt * .6, p[2])) @ Rm(rotZ(-s * .6)) @ Sc((1.2, hgt * .3, 1.2)), col, mesh=CYL)
def kelp(b, p, h=7., col='#3FA34D'):
    for k in range(int(h / .7)):
        b.addM(T((p[0] + .25 * math.sin(k * .9), p[1] + .35 + k * .7, p[2])) @ Rm(rotZ(.2 * math.sin(k * 1.3))) @ Sc((.35, .75, .12)), col if k % 2 else '#56C26A', mesh=RBOX)
def dome_ribs(b):
    """giant glass-dome ribs arching over the whole city (the glass itself is the deep-blue sky)"""
    for a0 in (-1.1, -.55, 0., .55, 1.1):
        for k in range(26):
            th = k / 25 * math.pi; R = 120.
            x = math.cos(th) * R * math.sin(a0 + 1e-3) * 0 + math.cos(th) * R; y = math.sin(th) * 70.; z = -30 + math.sin(a0) * 60 - 0 * k
            p = qp(x * math.cos(a0), y, z - x * math.sin(a0) * .3)
            b.add(p, (2.2, 2.2, 2.2), '#D8F3FF', mesh=SPH, emis=.25, fog=.6)
def light_shafts(b):
    rg = np.random.default_rng(5)
    for k in range(9):
        x = rg.uniform(10, 32) * (1 if k % 2 else -1); p = qp(x, 42, rg.uniform(-55, -10))
        b.addM(T(p) @ Rm(rotZ(.25)) @ Rm(rotX(.1)) @ Sc((1.4, 44, .2)), '#CFF6FF', emis=.25, fog=.85)
def sea_floor_dress(b):
    rg = np.random.default_rng(8)
    for k in range(40):                                                     # kelp around the plaza edge and along the street
        a = rg.uniform(0, 2 * math.pi); r = rg.uniform(15.5, 22)
        p = qp(math.sin(a) * r, 0, math.cos(a) * r * .9 + 2)
        if abs(p[0] - Q[0]) < 8 and p[2] - Q[2] > 9: continue
        kelp(b, p, rg.uniform(4, 9))
    for k in range(24):
        z = -80 + k * 3.4; s = 1 if k % 2 else -1
        if k % 3 == 0: kelp(b, (s * 9.6, 0, z), rg.uniform(3, 6))
        else: b.addM(T((s * 9.4, .6, z)) @ Sc((.9, 1.2, .9)), SEA[k % 6], mesh=SPH)
def sets_bub():
    st = town(); square(st); vip_box(st); coral_towers(st); dome_ribs(st); light_shafts(st); sea_floor_dress(st); dim_quarter(st)
    G.cave_gh(st); return st

# ------------------------------------------------------------------ dynamic sea life
def fish_school(b, t, c, n=14, R=8., col='#FFB703', s=.5, ph=0.):
    for i in range(n):
        a = t * .35 + i * (2 * math.pi / n) + ph; y = c[1] + 1.2 * math.sin(i * 1.7 + t)
        p = (c[0] + math.cos(a) * R * (1 + .1 * math.sin(i)), y, c[2] + math.sin(a) * R * .6); yw = -a
        M = T(p) @ Rm(rotY(yw)) @ Sc((s, s, s))
        b.addM(M @ Sc((.35, .5, 1.1)), col, mesh=SPH); b.addM(M @ T((0, 0, -.65)) @ Rm(rotY(.4 * math.sin(t * 9 + i))) @ Sc((.08, .5, .4)), col, mesh=WEDGE)
def sea_motes(b, t, c, n=24, R=10., h=12.):
    for i in range(n):
        u = (t * .12 + i * .137) % 1.; a = i * 2.39
        b.add((c[0] + math.sin(a) * R * ((i * .37) % 1), c[1] + u * h, c[2] + math.cos(a) * R * ((i * .61) % 1)), (.09, .09, .09), '#E9FBFF', mesh=SPH, emis=.6, fog=.2)
def water_jet(b, a, c, t, k=1., w=1.6, col='#5BC8FF'):
    """thick falling water column a->c (spheres streaming), splash ring at c"""
    if k <= .02: return
    a = np.array(a, np.float32); c = np.array(c, np.float32)
    for i in range(34):
        u = (t * 1.6 + i / 34) % 1.; q = a + (c - a) * u
        s = w * k * (.7 + .3 * math.sin(i * 2.1)); b.add(tuple(q + np.array([math.sin(i * 3.1) * .4, 0, math.cos(i * 2.7) * .4], np.float32) * k), (s, s * 1.3, s), col if i % 3 else '#DFF6FF', mesh=SPH, emis=.35, fog=.25)
    for i in range(16):
        aa = i / 16 * 2 * math.pi + t * 2; r = (1.2 + 2.4 * ((t * 1.5 + i * .3) % 1)) * k
        b.add((c[0] + math.cos(aa) * r, c[1] + .3 + .6 * abs(math.sin(t * 6 + i)), c[2] + math.sin(aa) * r), (.5 * k, .5 * k, .5 * k), '#BFEFFF', mesh=SPH, emis=.4, fog=.2)
def flood(b, k, col='#3FA9F5'):
    """water rising over the plaza floor"""
    if k > .01: b.add(qp(0, .05 + .5 * k, 4), (40, 1.0 * k, 40), col, emis=.2, fog=.3)
def crack_lines(b, k, t=0., col='#FFFFFF'):
    """glowing zig-zag crack on the dome above the hall"""
    if k <= .01: return
    rg = np.random.default_rng(31); x, y, z = CRACK
    for i in range(int(4 + 16 * k)):
        a = rg.uniform(0, 2 * math.pi); L = rg.uniform(2, 7) * k
        b.addM(T((x + math.cos(a) * L / 2, y + math.sin(a) * L / 2, z)) @ Rm(rotZ(a)) @ Sc((L, .35, .3)), col, emis=1., fog=.1)
def water_swirl(b, o, t, k=1., col='#5BC8FF', r=.9, n=14):
    """water power around a person (examples, Brax)"""
    if k <= .02: return
    rt = o['root']; c = pt(rt, (0, 1.1, 0))
    for i in range(n):
        a = t * 4 + i * (2 * math.pi / n); y = .2 + 1.8 * ((i * .31 + t * .7) % 1)
        b.add((c[0] + math.sin(a) * r, rt[1, 3] + y, c[2] + math.cos(a) * r), (.16 * k + .03,) * 3, col if i % 2 else '#DFF6FF', mesh=SPH, emis=.5, fog=.2)
def wave_under(b, p, t, w=3.2, h=.7, col='#4CB8FF'):
    for i in range(18):
        a = i / 18 * 2 * math.pi; r = w * (.5 + .5 * abs(math.sin(a * 2 + t * 3)))
        b.add((p[0] + math.cos(a) * r * .6, p[1] + h * (.4 + .6 * abs(math.sin(t * 5 + i))), p[2] + math.sin(a) * r), (.7, .5, .7), col if i % 2 else '#E0F7FF', mesh=SPH, emis=.3)

# ------------------------------------------------------------------ cast
def jake(b, p, yaw, **kw):
    kw.pop('wrench', None); return PR.jake(b, p, yaw, **kw)
def emma(b, p, yaw, **kw): return PR.emma(b, p, yaw, **kw)
def brax(b, p, yaw, **kw):
    """Brax Riptide (LV 99): slick blue hair swept up, long teal coat with white fin trim"""
    o = A.person(b, p, yaw, 'brax', **kw); A._coat(b, o['root'], '#118A9E', long=True, collar='#E8FBFF'); hd = o['head']
    b.addM(hd @ T((0, .52, -.06)) @ Rm(rotX(-.5)) @ Sc((.5, .2, .46)), '#1E6FD9', mesh=RBOX)
    b.addM(hd @ T((0, .66, -.18)) @ Rm(rotX(-.9)) @ Sc((.14, .34, .1)), '#2E8BFF', mesh=WEDGE)
    t = o['root'] @ T((0, A.LEG, 0))
    for s in (-1, 1): b.addM(t @ T((s * .46, A.TH * .9, -.05)) @ Rm(rotZ(-s * .5)) @ Sc((.06, .42, .28)), '#E8FBFF', mesh=WEDGE)   # shoulder fins
    return o
def pearl(b, p, yaw, squeegee=True, **kw):
    """old Pearl, who scrubs the dome glass: yellow overalls, grey bun, a long squeegee"""
    o = A.person(b, p, yaw, 'pearl', **kw); t = o['root'] @ T((0, A.LEG, 0))
    b.addM(t @ T((0, A.TH * .45, .2)) @ Sc((.5, A.TH * .7, .03)), '#E0A81E', mesh=RBOX)
    if squeegee:
        hp = pt(o['r']); b.addM(T((hp[0], hp[1] + .9, hp[2] + .05)) @ Sc((.05, 2.0, .05)), '#C9CCD4', mesh=CYL)
        b.add((hp[0], hp[1] + 1.95, hp[2] + .05), (.7, .12, .1), '#1C1C22')
    return o

# ------------------------------------------------------------------ small props
def crate(b, p, rot=0., s=1.):
    M = T(p) @ Rm(rotY(rot)) @ Rm(rotZ(.3 * rot)) @ Sc((s, s, s))
    b.addM(M @ Sc((1., 1., 1.)), '#B07A3A');
    for dy in (-.4, .4): b.addM(M @ T((0, dy, .51)) @ Sc((1.02, .12, .02)), '#7A5226')
    b.addM(M @ T((0, 0, .52)) @ Rm(rotZ(.78)) @ Sc((1.3, .12, .02)), '#7A5226')
def needle(b, M):
    b.addM(M @ Sc((.03, .45, .03)), '#E0E4EA', mesh=CYL); b.addM(M @ T((0, .26, 0)) @ Sc((.07, .07, .07)), '#E53935', mesh=SPH)

# ------------------------------------------------------------------ the trench leviathan (sting)
def leviathan(b, t, k_open=0., jaw=0., lit=0., breath=0.):
    """huge deep-sea serpent head in the trench (CAVE). Eyes on the FRONT of the face, glowing gold (Jake's colour).
    returns the eye-centre point; LEV_MOUTH() gives where its bubble comes out"""
    x, y, z = CAVE
    M = T((x, 3.2 + .15 * math.sin(t * 1.3) * breath, z - 3.0)) @ Sc((1.9, 1.9, 1.9))
    body, sc, fin = '#173A4A', '#21505F', '#2FB3A8'
    b.addM(M @ Sc((2.0, 1.4, 2.4)), body, mesh=RBOX, tex=.4)
    b.addM(M @ T((0, -.15, 1.65)) @ Sc((1.5, .8, 1.5)), body, mesh=RBOX, tex=.4)
    J = M @ T((0, -.6, .3)) @ Rm(rotX(.45 * jaw)) @ T((0, 0, 1.0)); b.addM(J @ Sc((1.3, .35, 2.0)), sc, mesh=RBOX)
    for kk in range(5):                                                       # glowing spots (deep-sea lights)
        for sx in (-1, 1): b.addM(M @ T((sx * (.6 + kk * .06), .2 - kk * .1, .9 - kk * .45)) @ Sc((.1, .1, .1)), '#7FF6FF', mesh=SPH, emis=.5 + .5 * lit)
    hgt = .4 * max(k_open, .03)
    for sx in (-1, 1):
        b.addM(M @ T((sx * .52, .47, 1.2)) @ Sc((.55, hgt, .2)), GOLDP, mesh=SPH, emis=1., fog=.1)
        if k_open > .2: b.addM(M @ T((sx * .52, .47, 1.3)) @ Sc((.08, hgt * .85, .04)), '#120A02')
        b.addM(M @ T((sx * .52, .47 + hgt / 2 + .05, 1.22)) @ Sc((.7, .1, .2)), '#0E2630', mesh=RBOX)
        b.addM(M @ T((sx * .52, .47 - hgt / 2 - .05, 1.22)) @ Sc((.7, .1, .2)), '#0E2630', mesh=RBOX)
        b.addM(M @ T((sx * 1.05, .3, -.2)) @ Rm(rotZ(sx * .9)) @ Sc((.08, 1.2, .9)), fin, mesh=WEDGE, emis=.15)   # side fins
    for kk in range(5): b.addM(M @ T((0, .78 - kk * .05, -.1 - kk * .45)) @ Sc((.12, .5, .34)), fin, mesh=WEDGE, emis=.15)   # crest
    for kk in range(8):                                                       # body coils behind
        b.addM(T((x - 3 + kk * .9, 2.0 + 1.2 * math.sin(kk * .9 + t * .6), z - 8 - kk * .6)) @ Sc((1.8, 1.8, 1.8)), body, mesh=SPH, tex=.3)
    return pt(M, (0, .47, 1.3))
def lev_mouth():
    x, y, z = CAVE; return (x, 3.2 + .1, z - 3.0 + 1.9 * 2.6)
