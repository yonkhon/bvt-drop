"""Scrap Boy kit (16 Dec 2026): Boltmore, a city of giant robots. At nineteen the Great Forge builds everyone a giant robot from
their spark; a MARK pill (gear icon + 'MK 40') floats over every head. Jake got one tiny bolt: MK 0, 'Scrap Boy'.
Props: mark pills (mtag / mtags_for), the Great Forge (furnace symbol on the dais), giant robots mech() (any colour, scale, arm pose,
walk, eyes on the FRONT of the head; returns head/eye/fist/shoulder points), bot_eyes() (eyes only, for static robots), Old Rust
(rusty one-eyed giant), Goliath (Knox's gold-and-red giant), parked robots around the plaza, a clock tower, the scrapyard at DQ
(open-air, scrap piles, crane, broken robots facing the middle), Knox Steele (rival, MK 99), old Gus (scrapyard keeper)."""
import math, numpy as np
from props_gh import *
import props_gh as G
import props_rz as PR
import adult as A
from PIL import Image, ImageDraw, ImageFont

TEAL = '#3DFFC8'                     # Jake's power colour (Old Rust's eyes when they wake)
A.LOOKS.update({
 'knox': dict(skin='#F0C8A0', hair='#D8DCE4', hs='short', top='#1C1C22', top2='#000000', tpat=None, pants='#1C1C22', ppat=None, sleeves='long'),
 'gus': dict(skin='#C98E66', hair='#E8E8EC', hs='short', top='#3E6E9E', top2='#000000', tpat=None, pants='#2E4E72', ppat=None, sleeves='long'),
})

# ------------------------------------------------------------------ mark pills (camera-facing decal over a head)
FBK4 = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
CYAN, GOLDM, ZEROM, TEALM = (90, 220, 255), (255, 200, 50), (255, 70, 60), (60, 255, 200)
def _mk_img(txt, col):
    f = ImageFont.truetype(FBK4, 150); s = f'MK {txt}'; bb = f.getbbox(s, stroke_width=12); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    iw = 160; w, h = int(40 + iw + 30 + tw + 60), int(max(th, 150) + 70)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cy = h // 2; cx = 40 + iw // 2 - 10
    d.rounded_rectangle([4, 4, w - 4, h - 4], h // 2 - 4, fill=(14, 16, 28, 225), outline=col + (255,), width=10)
    R0, R1 = 62, 44                                                     # a gear (broken for 0)
    for k in range(8):
        a = k / 8 * 2 * math.pi
        if txt == '0' and k in (1, 2): continue
        pts = [(cx + math.cos(a + da) * rr, cy + math.sin(a + da) * rr) for da, rr in ((-.2, R1), (-.14, R0 + 8), (.14, R0 + 8), (.2, R1))]
        d.polygon(pts, fill=col + (255,))
    if txt == '0':
        d.arc([cx - R1 - 6, cy - R1 - 6, cx + R1 + 6, cy + R1 + 6], 100, 20, fill=col + (255,), width=26)
        d.line([cx + 10, cy - 60, cx - 6, cy - 8, cx + 14, cy + 20, cx - 2, cy + 64], fill=(14, 16, 28, 255), width=12)
    else:
        d.ellipse([cx - R1 - 6, cy - R1 - 6, cx + R1 + 6, cy + R1 + 6], outline=col + (255,), width=26)
    d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=col + (255,))
    d.text((40 + iw + 30 - bb[0], cy - th / 2 - bb[1]), s, font=f, fill=col + (255,), stroke_width=12, stroke_fill=(8, 8, 16, 255))
    a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return np.clip(a, 0, 255).astype(np.uint8)
_MC = {}
def mk_img(txt, col):
    k = (txt, col)
    if k not in _MC:
        if len(_MC) > 300: _MC.clear()
        _MC[k] = _mk_img(txt, col)
    return _MC[k]
def mtag(cam, p, txt, col=CYAN, h=.42, k=1.):
    """mark pill decal at 3D point p facing the camera (same signature as props_rz.tag)"""
    if k <= .01: return None
    img = mk_img(txt, col); e = np.array(cam['eye'], np.float32); f = np.array(p, np.float32) - e; f /= np.linalg.norm(f)
    r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f); hh = h * k / 2; ww = hh * img.shape[1] / img.shape[0]
    c = np.array(p, np.float32) + u * hh * .9          # lifted so the pill sits above the head, not on the face
    return (img, [tuple(c - r * ww + u * hh), tuple(c + r * ww + u * hh), tuple(c + r * ww - u * hh), tuple(c - r * ww - u * hh)])
def mark_of(i, seed=0):
    rg = np.random.default_rng(i * 37 + seed * 11); v = int(rg.integers(14, 95)); return str(v), (GOLDM if v >= 80 else CYAN)
def mtags_for(cam, spots, k=1., seed=0, limit=40, dist=26., h=.5):
    out = []
    for i, p in enumerate(spots):
        d = math.dist(p, cam['eye'])
        if d > dist or d < 2.2: continue
        n, c = mark_of(i, seed); t = mtag(cam, (p[0], p[1] + 2.75, p[2]), n, c, h, k)
        if t: out.append(t)
        if len(out) >= limit: break
    return out

# ------------------------------------------------------------------ giant robots
BOTCOLS = [('#3A86FF', '#F4F1EA'), ('#FF6B35', '#2B2D42'), ('#2EC4B6', '#F4F1EA'), ('#9B5DE5', '#FEE440'), ('#F15BB5', '#F4F1EA'),
           ('#43AA8B', '#F9C74F'), ('#577590', '#F94144'), ('#F9C74F', '#2B2D42')]
def mech(b, p, yaw, s=1., body='#3A86FF', trim='#F4F1EA', eye='#7FF6FF', eye_k=1., arms=None, walk=0., lean=0., head=(0., 0.),
         rust=False, one_eye=False, eyes=True, crouch=0., chest=None, sit=0.):
    """blocky giant robot (~4.6 m * s tall) at p facing yaw. arms {'l'|'r': (ax, az)}: ax<0 raises forward (-1.57 = straight
    out, -2.9 = up), az spreads sideways. walk = gait phase (radians), crouch 0..1, sit 0..1 (slumped on the ground).
    Returns dict(root, head, eye (world point between the eyes), fist_l, fist_r, shoulder_l, shoulder_r)."""
    M = T(p) @ Rm(rotY(yaw)) @ Sc((s, s, s)) @ T((0, -1.2 * sit - .5 * crouch, 0)) @ Rm(rotX(lean - .25 * sit))
    dark = '#2B2D36' if not rust else '#4A3426'; jt = '#5C5F6E' if not rust else '#6E4A30'
    tx = .25 if rust else 0.; ch = chest or eye
    for sx in (-1, 1):                                                       # legs
        sw = .45 * math.sin(walk + (0 if sx > 0 else math.pi)) if walk else 0.
        if sit: sw = -1.35
        L = M @ T((sx * .55, 1.75, 0)) @ Rm(rotX(sw + .3 * crouch))
        b.addM(L @ T((0, -.45, 0)) @ Sc((.62, .95, .66)), body, mesh=RBOX, tex=tx)
        b.addM(L @ T((0, -.95, 0)) @ Sc((.5, .5, .5)), jt, mesh=SPH)
        K = L @ T((0, -.95, 0)) @ Rm(rotX(-.5 * crouch + (.8 if sit else 0.)))
        b.addM(K @ T((0, -.5, 0)) @ Sc((.56, .95, .6)), trim if not rust else '#7A5236', mesh=RBOX, tex=tx)
        b.addM(K @ T((0, -1.0, .18)) @ Sc((.78, .36, 1.1)), dark, mesh=RBOX)
    b.addM(M @ T((0, 1.85, 0)) @ Sc((1.55, .5, .95)), dark, mesh=RBOX)            # pelvis
    Tm = M @ T((0, 1.95, 0))
    b.addM(Tm @ T((0, .95, 0)) @ Sc((2.3, 1.75, 1.45)), body, mesh=RBOX, tex=tx)  # torso
    b.addM(Tm @ T((0, 1.1, .73)) @ Rm(rotX(math.pi / 2)) @ Sc((.62, .05, .62)), ch, mesh=CYL, emis=.9 * eye_k if eyes else .1, fog=.2)
    b.addM(Tm @ T((0, 1.1, .71)) @ Rm(rotX(math.pi / 2)) @ Sc((.86, .04, .86)), trim, mesh=CYL)
    for k in range(3): b.addM(Tm @ T((0, .35 + k * .16, .73)) @ Sc((1.2, .07, .04)), dark)
    if rust:
        for (dx, dy, w_, h_) in ((-.7, 1.4, .5, .4), (.6, .5, .6, .35), (-.4, .4, .3, .3)): b.addM(Tm @ T((dx, dy, .74)) @ Sc((w_, h_, .03)), '#9A6A44')
    out = dict(root=M)
    for sx, nm in ((-1, 'l'), (1, 'r')):                                   # arms
        ax, az = (arms or {}).get(nm, (.08 * math.sin(walk) * sx if walk else 0., .12))
        if sit and nm not in (arms or {}): ax, az = (-.4, .35)
        S_ = Tm @ T((sx * 1.4, 1.55, 0))
        b.addM(S_ @ Sc((.85, .85, .85)), trim if not rust else '#7A5236', mesh=SPH, tex=tx)
        A_ = S_ @ Rm(rotX(ax)) @ Rm(rotZ(sx * az))
        b.addM(A_ @ T((0, -.65, 0)) @ Sc((.5, 1.1, .5)), body, mesh=RBOX, tex=tx)
        b.addM(A_ @ T((0, -1.25, 0)) @ Sc((.42, .42, .42)), jt, mesh=SPH)
        b.addM(A_ @ T((0, -1.75, 0)) @ Sc((.62, .9, .62)), dark, mesh=RBOX)
        b.addM(A_ @ T((0, -2.35, 0)) @ Sc((.78, .62, .78)), trim if not rust else '#7A5236', mesh=RBOX, tex=tx)
        out['fist_' + nm] = pt(A_, (0, -2.35, 0)); out['shoulder_' + nm] = pt(S_, (0, .45, 0))
    Hd = Tm @ T((0, 2.25, 0)) @ Rm(rotY(head[0])) @ Rm(rotX(head[1]))
    b.addM(Hd @ T((0, .38, 0)) @ Sc((1.05, .8, .95)), body, mesh=RBOX, tex=tx)
    b.addM(Hd @ T((0, .38, .45)) @ Sc((.9, .34, .06)), '#101218')               # visor band
    b.addM(Hd @ T((0, .9, 0)) @ Sc((.06, .4, .06)), jt, mesh=CYL); b.addM(Hd @ T((0, 1.12, 0)) @ Sc((.14, .14, .14)), ch, mesh=SPH, emis=.8 * eye_k if eyes else 0.)
    for sx in (-1, 1): b.addM(Hd @ T((sx * .58, .38, 0)) @ Rm(rotZ(math.pi / 2)) @ Sc((.36, .14, .36)), trim, mesh=CYL)
    if eyes: bot_eyes_m(b, Hd, eye, eye_k, one_eye)
    out['head'] = Hd; out['eye'] = pt(Hd, (0, .4, .5)); out['top'] = pt(Hd, (0, 1.2, 0))
    return out
def bot_eyes_m(b, Hd, col, k=1., one_eye=False):
    for sx in (-1, 1):
        kk = k if not (one_eye and sx > 0) else 0.
        b.addM(Hd @ T((sx * .22, .4, .49)) @ Sc((.26, .16 * max(kk, .15), .04)), col if kk > .05 else '#2A2C34', mesh=RBOX, emis=kk, fog=0.)
        if kk > .3: b.addM(Hd @ T((sx * .22, .4, .52)) @ Sc((.42 * kk, .05, .01)), '#FFFFFF', emis=kk, fog=0.)
def bot_head_m(p, yaw, s=1., head=(0., 0.), lean=0., sit=0.):
    """the head matrix mech() would build (for eyes on static robots)"""
    M = T(p) @ Rm(rotY(yaw)) @ Sc((s, s, s)) @ T((0, -1.2 * sit, 0)) @ Rm(rotX(lean - .25 * sit))
    return M @ T((0, 1.95, 0)) @ T((0, 2.25, 0)) @ Rm(rotY(head[0])) @ Rm(rotX(head[1]))
def steam(b, p, t, k=1., col='#E8ECF2', n=10):
    if k <= .02: return
    for i in range(n):
        u = (t * .9 + i / n) % 1.
        b.add((p[0] + .4 * math.sin(i * 2.3 + t), p[1] + u * 2.6, p[2] + .4 * math.cos(i * 1.7)), ((.25 + .5 * u) * k,) * 3, col, mesh=SPH, emis=.2, fog=.4)

# ------------------------------------------------------------------ the Great Forge (plaza symbol)
def great_forge(b, t, lit=1., dark=0., crack=0., shards=0., glow=0., roar=0., look=None, **kw):
    """big iron furnace on the dais: glowing mouth, two chimneys, gold bands; roar 0..1 = flames out of the mouth and the chimneys"""
    x, y, z = PR.TW; gl = max(0., lit * (1 - .8 * dark)) + .5 * glow
    b.add((x, y + 2.6, z), (5.2, 5.2, 5.2), '#3A3D48', mesh=CYL, tex=.25)
    for hh in (.6, 2.6, 4.6): b.add((x, y + hh, z), (5.5, .35, 5.5), '#D9A93A', mesh=CYL, emis=.1)
    b.addM(T((x, y + 5.9, z)) @ Sc((4.2, 2.4, 4.2)), '#2E3038', mesh=SPH)
    b.add((x, y + 1.9, z + 2.55), (2.4, 2.2, .3), '#1C1C22')
    b.add((x, y + 1.9, z + 2.62), (1.9, 1.8, .1), '#FF8A2A' if gl > .2 else '#3A2A22', emis=.9 * gl, fog=.1)
    b.add((x, y + 3.25, z + 2.66), (2.6, .3, .2), '#D9A93A')
    for sx in (-1, 1):
        b.add((x + sx * 1.5, y + 8.2, z - .6), (.9, 5.0, .9), '#4A4D58', mesh=CYL); b.add((x + sx * 1.5, y + 10.8, z - .6), (1.2, .4, 1.2), '#D9A93A', mesh=CYL)
        G.spin_gear(b, (x + sx * 2.75, y + 3.2, z), 1.1, t * .6 * sx * (1 + 3 * roar), 'x', '#C99A3E')
    if gl > .05:
        for k in range(12):                                                    # sparks rising from the chimneys
            u = (t * .5 + k * .083) % 1.; sx = 1 if k % 2 else -1
            b.add((x + sx * 1.5 + .3 * math.sin(k * 3 + t), y + 11 + u * 6, z - .6), (.16, .16, .16), '#FFC24A', mesh=SPH, emis=1., fog=.2)
    if roar > .02:
        for k in range(18):
            u = (t * 2.2 + k / 18) % 1.; a = k * 2.4
            b.add((x + math.sin(a) * .7 * u, y + 1.9 + math.cos(a) * .5 * u + u * .6, z + 2.7 + u * 3.2 * roar), ((.5 - .3 * u) * roar,) * 3,
                  '#FFD24A' if k % 3 else '#FF5A1A', mesh=SPH, emis=1., fog=.1)
            for sx in (-1, 1): b.add((x + sx * 1.5, y + 11 + u * 4 * roar, z - .6), ((.6 - .3 * u) * roar,) * 3, '#FF7A2A', mesh=SPH, emis=1., fog=.1)
def forge_top(): return (PR.TW[0], PR.TW[1] + 10, PR.TW[2])
def forge_mouth(): return (PR.TW[0], PR.TW[1] + 1.9, PR.TW[2] + 2.7)
def bolt(b, p, s=1., rot=0., glow=0.):
    """the tiny bolt the Forge spat out (hex head + threaded shaft)"""
    M = T(p) @ Rm(rotY(rot)) @ Rm(rotZ(.3)) @ Sc((s, s, s))
    b.addM(M @ T((0, .06, 0)) @ Sc((.14, .06, .14)), '#B8BCC8', mesh=CYL, emis=glow)
    b.addM(M @ T((0, -.06, 0)) @ Sc((.06, .2, .06)), '#9EA2AE', mesh=CYL, emis=glow)

# ------------------------------------------------------------------ static dressing
PARKED = [(qp(-12, 0, -12.5), 0., 1.35, 0), (qp(-5.5, 0, -13.2), 0., 1.25, 1), (qp(5.5, 0, -13.2), 0., 1.25, 2), (qp(12, 0, -12.5), 0., 1.35, 3),
          (qp(-20, 0, -2), math.pi / 2, 1.4, 4), (qp(-20, 0, 8), math.pi / 2, 1.3, 5), (qp(20, 0, -2), -math.pi / 2, 1.4, 6), (qp(20, 0, 8), -math.pi / 2, 1.3, 7),
          (qp(-12, 0, 25.5), math.pi, 1.3, 2), (qp(0, 0, 26.5), math.pi, 1.45, 0), (qp(12, 0, 25.5), math.pi, 1.3, 5)]
CLOCK = qp(-17, 0, -24)
YARD_BOTS = [((DQ[0] + x, 0., DQ[2] + z), yw, s, sit) for x, z, yw, s, sit in
             ((-6.5, -9, .55, 1.1, 1.), (6.5, -9.5, -.55, 1.15, 1.), (-8.5, -2, 1.2, 1.0, 1.), (8.5, -2.5, -1.2, 1.05, 1.), (-3.5, -14, .2, 1.2, 1.),
              (3.8, -14.5, -.25, 1.15, 1.), (-9, 4.5, 1.9, .95, 1.), (9.2, 4, -1.9, 1.0, 1.), (0, -18.5, 0., 1.3, 1.), (-11.5, -9.5, .9, 1.1, 1.),
              (11.5, -10, -.9, 1.1, 1.))]
RUST = (DQ[0] + .4, 0., DQ[2] - 6.4)
YARD_LAMPS = [(DQ[0] + x, 0., DQ[2] + z) for x, z in ((-15, 6), (15, 6), (-15, -16), (15, -16), (0, -22))]                                            # Old Rust slumped in the back of the yard
def clock_tower(b):
    x, _, z = CLOCK
    b.add((x, 9, z), (4.2, 18, 4.2), '#E8DCC6', pat='brick', col2='#CDBFA6')
    b.add((x, 18.6, z), (4.8, 1.2, 4.8), '#C9A44A'); b.addM(T((x, 21.2, z)) @ Sc((4.4, 4.0, 4.4)), '#3A5BA8', mesh=WEDGE)
    b.add((x, 15, z + 2.12), (2.6, .1, 2.6), '#FFF6E0', mesh=CYL, R=rotX(math.pi / 2), emis=.2); b.add((x, 15, z + 2.2), (.12, 1.1, .05), '#1C1C22'); b.add((x + .3, 15.1, z + 2.2), (.7, .1, .05), '#1C1C22')
def parked_bots(b):
    for p, yw, s, ci in PARKED:
        c = BOTCOLS[ci]; mech(b, p, yw, s, c[0], c[1], eye='#9FF4FF', eye_k=.7, arms={'l': (.05, .15), 'r': (.05, .15)})
def factory_skyline(b):
    rg = np.random.default_rng(31)
    for k in range(18):
        a = -1.2 + k / 17 * 2.4; R = rg.uniform(52, 78); p = qp(math.sin(a) * R, 0, -math.cos(a) * R - 6); w = rg.uniform(6, 10); h = rg.uniform(14, 30)
        b.add((p[0], h / 2, p[2]), (w, h, w), ['#C9CED8', '#B8A890', '#D8C8B0', '#A8B4C4'][k % 4], tex=.2)
        b.add((p[0] + w * .3, h + 4, p[2]), (1.2, 8, 1.2), '#6A5A4E', mesh=CYL); b.add((p[0] + w * .3, h + 8.1, p[2]), (1.5, .4, 1.5), '#D9A93A', mesh=CYL)
        b.add((p[0], h * .6, p[2] + w / 2 + .03), (w * .7, 1.4, .05), '#FFE6A8', emis=.3)
def scrapyard(b):
    x, y, z = DQ
    b.add((x, -.05, z - 4), (40, .1, 46), '#6E6458', tex=.35, texres=3.)
    rg = np.random.default_rng(14); cols = ['#7A5236', '#5E6470', '#8A6A44', '#4E5A66', '#9A7A54', '#6A4A36']
    for k in range(46):                                                     # scrap piles all round the edge
        a = rg.uniform(0, 2 * math.pi); r = rg.uniform(12.5, 18)
        p = (x + math.sin(a) * r, 0, z - 4 + math.cos(a) * r * 1.1)
        if p[2] > z + 8 and abs(p[0] - x) < 6: continue
        for j in range(3):
            s_ = rg.uniform(.8, 2.4); b.addM(T((p[0] + rg.uniform(-1, 1), s_ * .4 + j * .8, p[2] + rg.uniform(-1, 1))) @ Rm(rotY(rg.uniform(0, 3))) @ Rm(rotZ(rg.uniform(-.5, .5))) @ Sc((s_, s_ * .7, s_)), cols[(k + j) % 6], tex=.3)
    for s_ in (-1, 1):                                                       # fence + lamp-lit gate
        b.add((x + s_ * 19, 1.6, z - 4), (.2, 3.2, 44), '#5A5A64', pat='planks', col2='#44444C')
    b.add((x - 14, 7, z - 20), (.8, 14, .8), '#D9A93A'); b.addM(T((x - 9, 13.8, z - 20)) @ Sc((11, .7, .7)), '#D9A93A')   # crane
    b.add((x - 4.4, 11, z - 20), (.06, 5.5, .06), '#2A2A30'); b.add((x - 4.4, 8.1, z - 20), (1.0, .4, 1.0), '#5A5C66')
    for p_, yw, s, sit in YARD_BOTS:                                         # broken robots slumped facing the middle (eyes drawn per shot)
        ci = int(abs(p_[0] * 7 + p_[2] * 3)) % 8
        mech(b, p_, yw, s, ['#6A4A36', '#5E6470', '#7A5A3A', '#4E5A66'][ci % 4], '#8A7A6A', rust=True, eyes=False, sit=sit)
    b.add((x, -.04, z + 14), (8, .08, 12), '#5A5248')                     # path in from the gate
    for lp in YARD_LAMPS:                                                    # tall yard floodlights at the edges
        b.add((lp[0], 4.5, lp[2]), (.25, 9, .25), '#3A3A44', mesh=CYL); b.add((lp[0], 9.1, lp[2]), (1.2, .5, .8), '#FFE6A8', emis=1., fog=.2)
def sets_bot():
    st = town(); square(st); vip_box(st); factory_skyline(st); clock_tower(st); parked_bots(st); scrapyard(st); G.cave_gh(st); return st
def yard_eyes(b, t, k=1., col=TEAL, order=True, t0=0.):
    """eyes of every broken robot in the yard; with order, they light one after another from t0"""
    for i, (p_, yw, s, sit) in enumerate(YARD_BOTS):
        kk = k if not order else k * clamp((t - t0 - i * .09) / .25)
        if kk > .02: bot_eyes_m(b, bot_head_m(p_, yw, s, sit=sit), col, kk)
def clamp(x, a=0., b_=1.): return max(a, min(b_, x))

# ------------------------------------------------------------------ cast
def jake(b, p, yaw, bolt_hand=None, **kw):
    """Jake (props_rz look: glasses, black jacket); bolt_hand='r'|'l' holds the tiny bolt"""
    kw.pop('wrench', None); o = PR.jake(b, p, yaw, **kw)
    if bolt_hand: hp = pt(o[bolt_hand]); bolt(b, (hp[0], hp[1] + .12, hp[2] + .06), .9)
    return o
def emma(b, p, yaw, **kw): return PR.emma(b, p, yaw, **kw)
def knox(b, p, yaw, **kw):
    """Knox Steele (MK 99): spiky silver hair, long red coat with gold trim, pilot goggles on his head"""
    o = A.person(b, p, yaw, 'knox', **kw); A._coat(b, o['root'], '#C62828', long=True, collar='#F3D36B'); hd = o['head']
    for k in range(5): b.addM(hd @ T((-.2 + k * .1, .55, -.05 - .03 * k)) @ Rm(rotX(-.6)) @ Sc((.08, .26, .08)), '#E8ECF2', mesh=WEDGE)
    b.addM(hd @ T((0, .44, .1)) @ Sc((.5, .09, .06)), '#3A2A1E')
    for sx in (-1, 1): b.addM(hd @ T((sx * .12, .46, .17)) @ Rm(rotX(math.pi / 2)) @ Sc((.12, .05, .1)), '#7FE8FF', mesh=CYL, emis=.3)
    return o
def gus(b, p, yaw, **kw):
    """old Gus who runs the scrapyard: blue overalls, white beard, cap, a big wrench"""
    kw.pop('squeegee', None); o = A.person(b, p, yaw, 'gus', **kw); hd = o['head']
    b.addM(hd @ T((0, .02, .2)) @ Sc((.42, .3, .14)), '#F2F2F4', mesh=RBOX)                 # beard
    b.addM(hd @ T((0, .5, .02)) @ Sc((.52, .14, .5)), '#E0A81E', mesh=RBOX); b.addM(hd @ T((0, .44, .28)) @ Sc((.46, .04, .2)), '#E0A81E')   # cap
    hp = pt(o['r']); b.addM(T((hp[0], hp[1] - .15, hp[2] + .05)) @ Sc((.07, .7, .07)), '#9EA2AE'); b.add((hp[0], hp[1] - .55, hp[2] + .05), (.24, .12, .08), '#9EA2AE')
    return o
def goliath(b, p, yaw, rogue=0., **kw):
    """Knox's robot Goliath: gold and red, huge; rogue 0..1 turns the eyes and chest red, steam pours off"""
    col = '#FF2A1A' if rogue > .5 else '#FFE45A'
    ch = kw.pop('chest', None) or col; ek = kw.pop('eye_k', 1.)
    return mech(b, p, yaw, kw.pop('s', 1.75), '#E0A82E', '#C62828', eye=col, eye_k=ek, chest=ch, **kw)
def old_rust(b, p, yaw, wake=0., eye_col=TEAL, **kw):
    """Old Rust: rusty, dented, one cracked eye; wake 0..1 lights its eyes (one first), 2 = both blazing"""
    one = wake < 1.
    ek = kw.pop('eye_k', min(1., wake))
    return mech(b, p, yaw, kw.pop('s', 1.5), '#8A5A3A', '#B07A4A', eye=eye_col, eye_k=ek, rust=True, one_eye=one, chest=eye_col, **kw)
