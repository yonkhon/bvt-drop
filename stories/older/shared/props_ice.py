"""Icicle Boy kit (20 Dec 2026): Frosthold, an ice-fortress town on a glacier. At nineteen you pull your ice sword out of the Glacier
Heart; a BLADE pill (sword icon + 'BLADE 40') floats over every head. Jake pulled out an icicle: BLADE 0, 'Drip Boy'.
Props: blade pills (btag_ / btags_for), ice swords for everyone (A.person is wrapped while ON[0]; SWING[0] makes the crowd swing with
frost sparkles), Jake's icicle (tiny, dripping; glow 0..1 = aurora-green power; snap = the tip breaks off), the giant aurora blade
(big_blade), the Glacier Heart (blue crystal cluster on the dais with sword hilts), the glacier backdrop (stepped ice cliffs, blue
crevasses, the hidden eyes for the sting), the town street (pale ice-blue houses with deep blue roofs and snow caps, packed-snow road,
glowing ice gutters), the frozen lake (LAKE) with a frozen waterfall + pines + a campfire, the giant blade shape under the lake ice,
the Frost Titan (PB.mech recoloured to ice + crystal spikes, eyes on the FRONT), snow bursts / ice shards, Viktor Kael (rival, violet
greatsword), old Sven the ice carver, Granny Frida (bread)."""
import math, numpy as np
from props_gh import *
import props_gh as G
import props_rz as PR
import props_bot as PB
import adult as A
from PIL import Image, ImageDraw, ImageFont

AUR = '#6CFFB0'                      # Jake's power colour (aurora green); the world is white + ice blue + deep blue roofs
AUR2 = '#D8FFE8'
ICE, ICE2, ICED = '#BFE8FF', '#E8F8FF', '#6FB6E8'
VIO, VIO2 = '#9A6BFF', '#D9C8FF'     # Viktor's greatsword
A.LOOKS.update({
 'viktor': dict(skin='#F2D2B8', hair='#F4EEDA', hs='short', top='#2A2250', top2='#000000', tpat=None, pants='#1E1A36', ppat=None, sleeves='long'),
 'sven': dict(skin='#E6B898', hair='#F2F2F4', hs='short', top='#2E6E9E', top2='#000000', tpat=None, pants='#3A3A48', ppat=None, sleeves='long'),
 'frida': dict(skin='#F0C8A8', hair='#F2F2F4', hs='bun', top='#C23A5A', top2='#000000', tpat=None, pants='#4A3A5A', ppat=None, sleeves='long'),
})

# ------------------------------------------------------------------ blade pills
FBL = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
ICEH, TOPH, ZEROH, MAXH = (150, 215, 255), (205, 170, 255), (255, 64, 56), (120, 255, 176)
def _b_img(txt, col):
    f = ImageFont.truetype(FBL, 150); s = txt if txt == 'MAX' else f'BLADE {txt}'; bb = f.getbbox(s, stroke_width=12); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    iw = 150; w, h = int(40 + iw + 30 + tw + 60), int(max(th, 150) + 70)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cy = h // 2; x0 = 40
    d.rounded_rectangle([4, 4, w - 4, h - 4], h // 2 - 4, fill=(12, 20, 34, 225), outline=col + (255,), width=10)
    if txt == '0':     # a tiny broken icicle
        d.polygon([(x0 + 40, cy - 60), (x0 + 100, cy - 60), (x0 + 70, cy + 10)], fill=(170, 190, 205, 255))
        d.line([(x0 + 52, cy - 30), (x0 + 88, cy - 22)], fill=(12, 20, 34, 255), width=10)
        d.ellipse([x0 + 60, cy + 30, x0 + 80, cy + 56], fill=(120, 190, 255, 255))
    elif txt == 'MAX':  # a big glowing blade
        d.polygon([(x0 + 70, cy - 72), (x0 + 96, cy + 30), (x0 + 44, cy + 30)], fill=col + (255,))
        d.rectangle([x0 + 26, cy + 30, x0 + 114, cy + 42], fill=(255, 255, 255, 255)); d.rectangle([x0 + 62, cy + 42, x0 + 78, cy + 66], fill=col + (255,))
    else:              # a sword
        d.polygon([(x0 + 70, cy - 70), (x0 + 88, cy - 50), (x0 + 84, cy + 26), (x0 + 56, cy + 26), (x0 + 52, cy - 50)], fill=col + (255,))
        d.rectangle([x0 + 30, cy + 26, x0 + 110, cy + 38], fill=(255, 255, 255, 255)); d.rectangle([x0 + 63, cy + 38, x0 + 77, cy + 64], fill=(90, 70, 60, 255))
    d.text((40 + iw + 30 - bb[0], cy - th / 2 - bb[1]), s, font=f, fill=col + (255,), stroke_width=12, stroke_fill=(6, 10, 20, 255))
    a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return np.clip(a, 0, 255).astype(np.uint8)
_BC = {}
def b_img(txt, col):
    k = (txt, col)
    if k not in _BC:
        if len(_BC) > 300: _BC.clear()
        _BC[k] = _b_img(txt, col)
    return _BC[k]
def btag_(cam, p, txt, col=ICEH, h=.42, k=1.):
    """blade pill decal at 3D point p facing the camera (same signature as props_rz.tag)"""
    if k <= .01: return None
    img = b_img(txt, col); e = np.array(cam['eye'], np.float32); f = np.array(p, np.float32) - e; f /= np.linalg.norm(f)
    r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f); hh = h * k / 2; ww = hh * img.shape[1] / img.shape[0]
    c = np.array(p, np.float32)
    return (img, [tuple(c - r * ww + u * hh), tuple(c + r * ww + u * hh), tuple(c + r * ww - u * hh), tuple(c - r * ww - u * hh)])
def blade_of(i, seed=0):
    rg = np.random.default_rng(i * 43 + seed * 11); v = int(rg.integers(18, 88)); return str(v), (TOPH if v >= 75 else ICEH)
def btags_for(cam, spots, k=1., seed=0, limit=40, dist=26., h=.5):
    out = []
    for i, p in enumerate(spots):
        d = math.dist(p, cam['eye'])
        if d > dist or d < 2.2: continue
        n, c = blade_of(i, seed); t = btag_(cam, (p[0], p[1] + 2.75, p[2]), n, c, h, k)
        if t: out.append(t)
        if len(out) >= limit: break
    return out

# ------------------------------------------------------------------ swords + icicle
TIME = [0.]
ON = [False]                         # everyone holds an ice sword while ON[0] (film_ice sets it)
SWING = [0.]                         # >0: the crowd swings their swords (phase per person)
def clamp(x, a=0., b_=1.): return max(a, min(b_, x))
def sword(b, hand, s=1., glow=.6, col=ICE, edge=ICE2, broken=0.):
    """ice sword held in `hand` (matrix): short hilt at the hand, the crystal blade continues the arm (local -y); broken>0 = a stump"""
    b.addM(hand @ T((0, -.02 * s, 0)) @ Sc((.07 * s, .2 * s, .07 * s)), '#4A3A50', mesh=CYL)
    b.addM(hand @ T((0, -.14 * s, 0)) @ Sc((.34 * s, .05 * s, .09 * s)), '#E8ECF4', mesh=RBOX)
    L = .95 * s * (1 - .8 * broken)
    B_ = hand @ T((0, -.16 * s - L / 2, 0))
    b.addM(B_ @ Sc((.13 * s, L, .035 * s)), col, mesh=RBOX, emis=.35 * glow, fog=.1)
    b.addM(B_ @ Sc((.05 * s, L * 1.002, .045 * s)), edge, mesh=RBOX, emis=.6 * glow, fog=.1)
    if broken < .5: b.addM(hand @ T((0, -.16 * s - L - .08 * s, 0)) @ Rm(rotX(math.pi)) @ Sc((.13 * s, .18 * s, .035 * s)), edge, mesh=WEDGE, emis=.5 * glow)
    return pt(hand, (0, -.16 * s - L, 0))
import props_wing as _PW            # props_wing wraps A.person with wings when imported: take the original, then wrap ours
_person0 = _PW._person0
def frost(b, p, t, t0, col=ICE2, n=12, r=1.0):
    """frost sparkles bursting from p at t0"""
    u = t - t0
    if u < 0 or u > .7: return
    rg = np.random.default_rng(int(t0 * 37) % 9999)
    for i in range(n):
        a = rg.uniform(0, 2 * math.pi); v = rg.uniform(.4, 1.) * r * u / .7; up = rg.uniform(.3, 1.3) * u - 1.5 * u * u
        s = .07 * (1 - u / .7) + .02
        b.add((p[0] + math.cos(a) * v, p[1] + up, p[2] + math.sin(a) * v), (s, s, s), col if i % 3 else '#FFFFFF', mesh=SPH, emis=1., fog=.1)
def person_i(b, pos, yaw, who, sword_=None, **kw):
    """A.person + an ice sword in the right hand (everyone in Frosthold has one); with SWING[0] the arm slashes up and down"""
    if sword_ is None: sword_ = ON[0]
    h = int(abs(pos[0] * 7.31 + pos[2] * 3.17 + (hash(who) % 97))) % 997
    if sword_ and SWING[0] > 0 and kw.get('arms') is None:
        ph = (TIME[0] * 1.5 + (h % 10) * .1) % 1.
        ax = -2.9 + 2.0 * ease(clamp((ph - .55) / .14)) if ph > .55 else -.9 - 2.0 * ease(clamp(ph / .5))
        kw['arms'] = {'r': (ax, .2 + .25 * math.sin(h))}
    o = _person0(b, pos, yaw, who, **kw)
    if sword_:
        tip = o['sword'] = sword(b, o['r'], .95, .5 + .3 * math.sin(TIME[0] * 3 + h))
        if SWING[0] > 0:
            ph = (TIME[0] * 1.5 + (h % 10) * .1) % 1.
            if .62 < ph < .9: frost(b, tip, ph, .62, n=8, r=.7)
    return o
A.person = person_i
def icicle(b, hand, glow=0., s=1., snap=0., drip=0.):
    """Jake's icicle held in `hand` (matrix): a stubby hilt-less shard pointing along the arm (local -y). snap>0: the tip is gone;
    drip 0..1 = phase of a falling water drop; glow 0..1 = aurora green"""
    col = AUR if glow > .4 else '#8ED6FF'; L = .42 * s * (1 - .45 * (snap > 0))
    b.addM(hand @ T((0, -.04 * s, 0)) @ Sc((.11 * s, .14 * s, .11 * s)), ICE2 if glow < .4 else AUR2, mesh=RBOX, emis=.3 + .7 * glow, fog=.1)
    b.addM(hand @ T((0, -.1 * s - L / 2, 0)) @ Rm(rotX(math.pi)) @ Sc((.12 * s, L, .12 * s)), col, mesh=WEDGE, emis=.35 + .65 * glow, fog=.1)
    tip = pt(hand, (0, -.1 * s - L, 0))
    if drip > 0 and glow < .3:
        dp = (tip[0], tip[1] - .5 * drip * drip, tip[2]); b.add(dp, (.045 * s, .06 * s, .045 * s), '#8FD0FF', mesh=SPH, emis=.4)
    if glow > .05:
        g = .16 * s * glow * (1 + .15 * math.sin(TIME[0] * 16)); b.add(tip, (g, g, g), AUR2, mesh=SPH, emis=1., fog=.2)
    return tip
def big_blade(b, base, yaw, pitch, L=60., w=4., k=1., t=0.):
    """the giant aurora blade: from `base` (Jake's fist) along yaw/pitch (pitch 0 = straight up), length L*k; translucent green crystal"""
    if k <= .01: return None
    LL = L * k; M = T(base) @ Rm(rotY(yaw)) @ Rm(rotX(pitch))
    b.addM(M @ T((0, LL / 2, 0)) @ Sc((w, LL, w * .28)), AUR, mesh=RBOX, emis=.55, fog=.15)
    b.addM(M @ T((0, LL / 2, 0)) @ Sc((w * .32, LL * 1.001, w * .34)), '#FFFFFF', mesh=RBOX, emis=.9, fog=.1)
    b.addM(M @ T((0, LL + w * .6, 0)) @ Sc((w, w * 1.2, w * .28)), AUR, mesh=WEDGE, emis=.6, fog=.15)
    for i in range(18):                                                      # motes streaming up the blade
        u = (t * .5 + i / 18) % 1.; b.add(pt(M, ((-1) ** i * w * .62, LL * u, 0)), (.5, .5, .5), AUR2, mesh=SPH, emis=1., fog=.2)
    return pt(M, (0, LL, 0))
def snow_burst(b, p, t, t0, k=1., n=20, r=2.0, rise=1.4, col=('#E8F2FA', '#C8DCEC', '#B4CCE0')):
    """a white snow cloud bursting from p at t0"""
    u = t - t0
    if u < 0 or u > 1.8: return
    rg = np.random.default_rng(int(t0 * 10) % 999)
    for i in range(n):
        a = rg.uniform(0, 2 * math.pi); e = rg.uniform(-.3, 1.); v = r * (.4 + .6 * rg.random()) * (1 - math.exp(-u * 4))
        s = (.1 + .22 * rg.random()) * k * (1 + .8 * u) * max(0., 1 - u / 1.8)
        b.add((p[0] + math.cos(a) * v, p[1] + e * .3 + u * rise * rg.random(), p[2] + math.sin(a) * v), (s, s, s), col[i % 3], mesh=SPH, fog=.5)
def shards(b, p, t, t0, n=14, r=1.6, col=ICE):
    """ice shards flying out from p at t0 (a sword shattering)"""
    u = t - t0
    if u < 0 or u > 1.2: return
    rg = np.random.default_rng(int(t0 * 53) % 9999)
    for i in range(n):
        a = rg.uniform(0, 2 * math.pi); v = rg.uniform(.5, 1.) * r * min(1., u * 2.5); up = rg.uniform(.5, 2.) * u - 4.5 * u * u
        s = rg.uniform(.06, .16)
        b.addM(T((p[0] + math.cos(a) * v, max(.05, p[1] + up), p[2] + math.sin(a) * v)) @ Rm(rotY(a + u * 9)) @ Rm(rotX(u * 7 + i)) @ Sc((s, s * 2.2, s * .4)), col if i % 2 else ICE2, mesh=WEDGE, emis=.5, fog=.1)

# ------------------------------------------------------------------ the Glacier Heart (plaza symbol)
def glacier_heart(b, t, lit=1., dark=0., crack=0., shards=0., glow=0., gift=0., **kw):
    """a cluster of tall blue ice crystals on the dais, sword hilts frozen into its base; glow -> power burst, dark -> dull grey-blue"""
    x, y, z = PR.TW; gl = max(0., lit * (1 - .85 * dark)) + .6 * glow
    c1 = '#8CC8EE' if gl > .2 else '#7C8EA0'
    for (dx, dz, h, w, tilt) in ((0, 0, 9., 2.2, 0.), (-1.6, .6, 6., 1.5, .25), (1.7, .3, 6.8, 1.6, -.22), (-.8, -1.2, 5., 1.3, .15), (1.0, -1.0, 5.5, 1.2, -.12)):
        M = T((x + dx, y, z + dz)) @ Rm(rotZ(tilt))
        b.addM(M @ T((0, h * .42, 0)) @ Sc((w, h * .84, w)), c1, mesh=CYL, emis=.06 + .14 * gl, fog=.2)
        b.addM(M @ T((0, h * .84 + w * .45, 0)) @ Sc((w, w * .9, w)), c1, mesh=WEDGE, emis=.08 + .16 * gl, fog=.2)
        b.addM(M @ T((0, h * .42, 0)) @ Sc((w * .45, h * .84 * 1.002, w * .45)), '#DDF3FF' if gl > .2 else '#9AA8B8', mesh=CYL, emis=.3 * gl, fog=.1)
    b.add((x, y + .5, z), (6.2, 1.0, 4.6), '#C8DCEC', mesh=RBOX)                 # snow mound with hilts
    for k in range(7):
        a = -1.2 + k * .4; p = (x + math.sin(a) * 2.6, y + 1.1, z + math.cos(a) * 1.9 + .4)
        b.addM(T(p) @ Rm(rotZ(.15 * math.sin(k * 3))) @ Sc((.1, .45, .1)), '#4A3A50', mesh=CYL); b.addM(T((p[0], p[1] - .2, p[2])) @ Sc((.45, .07, .1)), '#E8ECF4')
    if gl > .05:
        for k in range(14):
            u = (t * .35 + k * .071) % 1.; a = k * 2.4 + t * .6
            b.add((x + math.sin(a) * (2.6 - u), y + u * 11, z + math.cos(a) * (2.2 - u)), (.16, .16, .16), ICE2, mesh=SPH, emis=1., fog=.2)
    if gift > 0: b.add((x, y + 4, z + 1.4), (.7 * gift, 8, .7 * gift), '#BFEFFF', mesh=CYL, emis=.35 * gift, fog=.3)
def heart_top(): return (PR.TW[0], PR.TW[1] + 10, PR.TW[2])

# ------------------------------------------------------------------ glacier backdrop + town + frozen lake
GLAC = qp(0, 0, -105)                # glacier centre (behind the square, north)
GTOP = (GLAC[0], 48., GLAC[2])
def glacier_glow(b, k=1.):
    """the glacier's veins pulsing in Jake's aurora green (the hidden sign)"""
    if k <= .02: return
    x, _, z = GLAC; rg = np.random.default_rng(41)
    for i in range(26):
        yy = rg.uniform(3, 34); xx = x + rg.uniform(-55, 55); L = rg.uniform(5, 12)
        b.addM(T((xx, yy, glacier_face_z(yy, z) + .6)) @ Rm(rotZ(rg.uniform(-.6, .6))) @ Sc((.9, L, .3)), AUR, emis=.9 * k, fog=.2)
def glacier(b):
    x, _, z = GLAC; rg = np.random.default_rng(31)
    for k, (r, h) in enumerate(((80, 12), (66, 22), (52, 33), (38, 43), (26, 52))):
        b.add((x, h / 2 - 6, z), (r * 2, h, r * 1.4), ['#9CC4E4', '#8CB8DC', '#A8CCE8', '#7EAED6', '#C4DDF0'][k], mesh=RBOX, tex=.25, texres=4., fog=.25)
    for k in range(18):                                                      # blue crevasses on the face
        a = rg.uniform(-60, 60); hh = rg.uniform(4, 40); L = rg.uniform(4, 10)
        b.addM(T((x + a, hh, z + 58 - hh * .5)) @ Rm(rotZ(rg.uniform(-.4, .4))) @ Sc((.6, L, .3)), '#2E78C0', emis=.15, fog=.25)
    for k in range(7):                                                       # ice spires on top
        b.addM(T((x - 24 + k * 8, 52 + 4 * (k % 3), z + rg.uniform(-8, 8))) @ Sc((5, 10 + 4 * (k % 2), 5)), '#E4F2FC', mesh=WEDGE, fog=.3)
    for i in range(10):
        xx = rg.uniform(-170, 170); b.add((xx, 10, rg.uniform(-280, -220)), (rg.uniform(16, 32), rg.uniform(24, 52), 20), '#E6F2FC', mesh=WEDGE, fog=1.)
TIERS = ((80, 6), (66, 16), (52, 27), (38, 37), (26, 46))
def glacier_face_z(y, z):
    r = [rr for rr, top in TIERS if top >= y]
    return z + (max(r) if r else 26) * .7
def glacier_eyes(b, t, k=1., n=26, c=None, sx_=18., y0=8., y1=30.):
    """the sting: pairs of glowing eyes opening across the glacier face (eyes on the FRONT of hidden heads), staggered by order"""
    x, _, z = c or GLAC; rg = np.random.default_rng(77); out = None
    for i in range(n):
        ex = x + rg.uniform(-sx_, sx_); ey = rg.uniform(y0, y1); ez = glacier_face_z(ey, z) + .4
        kk = clamp((k * 1.6) - i / n * .6)
        if kk <= .02: continue
        s = rg.uniform(1.3, 2.0)
        for sx in (-1, 1):
            b.add((ex + sx * s * .9, ey, ez), (s * .9, s * .45 * kk, .3), '#7FE0FF', mesh=SPH, emis=1., fog=.1)
            if kk > .4: b.add((ex + sx * s * .9, ey, ez + .2), (s * .14, s * .4 * kk, .1), '#0A1830', mesh=SPH)
        if out is None: out = (ex, ey, ez)
    return out or (x, 24, z + 50)
def ice_town(seed=6, z0=-90, z1=50):
    """the town street: pale ice-blue houses with deep blue roofs, packed-snow road with glowing ice gutters, snowbanks"""
    import kit2
    st = B(); r = np.random.default_rng(seed)
    st.add((0, -.5, -20), (500, 1, 500), '#C9DAE8'); st.add((0, .01, (z0 + z1) / 2), (9, .04, z1 - z0), '#AFC4D6', tex=.2, texres=3.)
    for s in (-1, 1):
        st.add((s * 6., .08, (z0 + z1) / 2), (3., .16, z1 - z0), '#D2E0EC'); st.add((s * 4.6, .1, (z0 + z1) / 2), (.2, .2, z1 - z0), '#8FD8FF', emis=.6)
    WALL = ['#CFE6F6', '#E4F0FA', '#B8D6EE', '#D8E2F6', '#C6E4F0', '#EEF4FA']; ROOF = ['#2A4E8E', '#3A64A8', '#24407A', '#4A3E8E']
    for s in (-1, 1):
        z = z0
        while z < z1:
            w = float(r.uniform(8, 10)); hh = float(r.uniform(4.6, 5.6)); xc = s * (7.5 + 3.4 + 3.5)
            kit2.house(st, xc, z + w / 2, face=-s, w=w - 1.2, d=7., h=hh, col=WALL[int(r.integers(6))], roof=ROOF[int(r.integers(4))],
                       door=['#3A4A6A', '#5A3A4A', '#2A3A4A'][int(r.integers(3))], seed=int(r.integers(1e6)))
            for k in range(5):                                                   # icicles along the eave
                st.addM(T((xc - s * 3.55, hh - .2, z + 1.2 + k * (w - 2.4) / 4)) @ Rm(rotX(math.pi)) @ Sc((.14, .6 + .3 * (k % 2), .14)), '#DFF4FF', mesh=WEDGE, emis=.2)
            st.add((s * (7.5 + .5), .3, z + w / 2), (1.0, .6, w * .8), '#E2EEF8', mesh=RBOX)        # snowbank
            z += w
    return st
LAKE = (-600., 0., 0.)               # the frozen lake (training at night)
FALLS = (LAKE[0] - 16., 0., LAKE[2] - 8.)
FIRE = (LAKE[0] + 3.2, 0., LAKE[2] + 3.)
def frozen_lake(b):
    x, _, z = LAKE
    b.add((x, -.04, z - 6), (60, .1, 60), '#5C86A8', tex=.15, texres=3.)
    b.add((x, -.02, z - 6), (36, .1, 36), '#7AA6C8')
    rg = np.random.default_rng(8)
    for k in range(30):                                                      # cracks on the ice
        b.addM(T((x + rg.uniform(-14, 14), .04, z - 6 + rg.uniform(-14, 14))) @ Rm(rotY(rg.uniform(0, 3))) @ Sc((.05, .02, rg.uniform(1, 3))), '#E8F6FF')
    for k in range(26):                                                      # pines on the shore
        a = k / 26 * 2 * math.pi; R_ = 22 + rg.uniform(0, 6); p = (x + math.sin(a) * R_, 0, z - 6 + math.cos(a) * R_)
        if math.cos(a) > .7: continue
        b.add((p[0], 1.0, p[2]), (.5, 2., .5), '#4A3A2A', mesh=CYL)
        for j in range(3): b.addM(T((p[0], 2.2 + j * 1.3, p[2])) @ Sc((2.6 - j * .7, 2.0, 2.6 - j * .7)), '#2E5A4A' if j < 2 else '#F2F8FF', mesh=WEDGE)
    fx, _, fz = FALLS                                                        # the cliff + frozen waterfall
    b.add((fx, 5, fz - 2.2), (16, 10, 4), '#3E4858', mesh=RBOX)
    b.add((fx + 7, 0.8, fz + 6), (1.2, 1.6, 1.2), '#7A8898', mesh=RBOX)
    for k in range(6): b.add((x - 14 + k * 5, 6 + 3 * (k % 2), z - 34), (8, 14 + 4 * (k % 3), 6), '#A8C4DC', mesh=WEDGE, fog=.6)
def waterfall(b, cut=0., t=0., slide=0.):
    """the frozen waterfall: a thick ice column from the cliff top to the lake; cut 0/1 = sliced in half (top half slides a bit)"""
    fx, _, fz = FALLS
    if cut <= 0:
        b.add((fx, 4.5, fz), (2.4, 9., 1.4), '#7FD4FF', mesh=RBOX, emis=.3, fog=.1); b.add((fx, 4.5, fz + .3), (1.0, 9., 1.0), '#CFF0FF', mesh=RBOX, emis=.35)
    else:
        b.add((fx, 2.0, fz), (2.4, 4., 1.4), '#7FD4FF', mesh=RBOX, emis=.3, fog=.1)
        b.addM(T((fx + .6 * slide, 6.6 - .3 * slide, fz + .5 * slide)) @ Rm(rotZ(-.12 * slide)) @ Sc((2.4, 4.8, 1.4)), '#7FD4FF', mesh=RBOX, emis=.3, fog=.1)
        b.add((fx, 4.2, fz + .75), (2.6, .05, .05), AUR, emis=1. * max(0., 1 - slide))
def campfire(b, t, k=1.):
    x, _, z = FIRE
    for i in range(5): a = i * 1.25; b.addM(T((x + math.sin(a) * .35, .1, z + math.cos(a) * .35)) @ Rm(rotY(a)) @ Rm(rotX(math.pi / 2)) @ Sc((.12, .8, .12)), '#5A3A22', mesh=CYL)
    for i in range(8):
        u = (t * 1.6 + i / 8) % 1.; s = (.45 - .35 * u) * k
        b.add((x + .15 * math.sin(i * 2 + t * 5), .25 + u * 1.1, z + .15 * math.cos(i * 3 + t * 4)), (s, s * 1.3, s), '#FF8A2A' if i % 2 else '#FFD24A', mesh=SPH, emis=1., fog=.1)
def under_blade(b, k=1., t=0.):
    """the giant blade shape glowing under the lake ice (the icicle is only its tip)"""
    if k <= .02: return
    x, _, z = LAKE
    b.addM(T((x - .4, .02, z - 22)) @ Sc((3.4 * k, .02, 44)), AUR, emis=.5 * k, fog=.2)
    b.addM(T((x - .4, .03, z - 22)) @ Sc((1.0 * k, .02, 44)), '#FFFFFF', emis=.8 * k, fog=.2)
    b.addM(T((x - .4, .02, z - 46)) @ Rm(rotX(-math.pi / 2)) @ Sc((3.4 * k, 4., .02)), AUR, mesh=WEDGE, emis=.5 * k)
def aurora(b, t, k=1., c=None):
    """green ribbons in the night sky"""
    if k <= .02: return
    x, y, z = c or (0, 60, -200)
    for j in range(3):
        for i in range(24):
            xx = x - 120 + i * 10; yy = y + j * 8 + 6 * math.sin(i * .5 + t * .4 + j)
            b.add((xx, yy, z - j * 20), (11, 14, 1.), ['#5AFFA8', '#7AF0FF', '#A88CFF'][j], emis=.35 * k, fog=.9)
def sets_ice():
    st = ice_town(); square(st); vip_box(st); glacier(st); frozen_lake(st); cave(st, '#2A3A5A'); return st

# ------------------------------------------------------------------ the Frost Titan
def titan(b, p, yaw, s=3.0, eye_k=1., arms=None, walk=0., lean=0., crumble=0., t=0., head=(0., 0.)):
    """the Frost Titan: a giant ice golem (PB.mech in ice colours + crystal spikes on its shoulders and back), eyes on the FRONT.
    crumble 0..1: it breaks apart into falling chunks and snow"""
    if crumble >= 1: return None
    if crumble > 0:
        rg = np.random.default_rng(5); top = 16 * s / 3
        for i in range(60):
            q = (p[0] + rg.uniform(-3, 3) * s / 3, max(.4, top * rg.random() - 14 * crumble * crumble * (1 + rg.random())), p[2] + rg.uniform(-2, 2) * s / 3)
            c = rg.uniform(.6, 1.5) * s / 3 * (1 - .6 * crumble)
            b.addM(T(q) @ Rm(rotY(i)) @ Rm(rotX(i * .7 + crumble * 3)) @ Sc((c, c, c)), ['#CFE8FA', '#A8D0EE', '#FFFFFF'][i % 3], mesh=RBOX, fog=.3)
        return None
    o = PB.mech(b, p, yaw, s, body='#B8DCF4', trim='#EAF6FF', eye='#4AB8FF', eye_k=eye_k, arms=arms, walk=walk, lean=lean, head=head, chest='#7FD0FF')
    for nm in ('shoulder_l', 'shoulder_r'):
        q = o[nm]
        for k in range(3): b.addM(T((q[0] + (k - 1) * .5 * s, q[1] + .6 * s, q[2] - .2 * s)) @ Rm(rotZ((k - 1) * .4)) @ Sc((.35 * s, 1.1 * s, .35 * s)), '#E4F6FF', mesh=WEDGE, emis=.15)
    return o

# ------------------------------------------------------------------ cast
HOLD = [True]                        # Jake holds his icicle while HOLD[0] (off before his Blade Day)
def jake(b, p, yaw, icicle_=None, glow=0., snap=0., drip=0., **kw):
    """the original Jake ('me') + his icicle in the right hand (glow 0..1 = aurora green power)"""
    for k_ in ('chick', 'flap', 'big', 'big_open', 'big_flap', 'glow_back', 'bolt_hand', 'wrench', 'broom_', 'pip'): kw.pop(k_, None)
    o = char(b, p, yaw, 'me', **kw)
    if icicle_ is None: icicle_ = HOLD[0]
    if icicle_: o['icicle'] = icicle(b, o['r'], glow, 1.4, snap, drip)
    return o
def emma(b, p, yaw, sword_=True, **kw):
    for k_ in ('wings', 'wing_open', 'flap'): kw.pop(k_, None)
    o = char(b, p, yaw, 'sis', **kw)
    if sword_ and ON[0]: o['sword'] = sword(b, o['r'], .8, .5)
    return o
def viktor(b, p, yaw, sword_k=1., broken=0., **kw):
    """Viktor Kael (BLADE 99): white-blond swept hair, long deep-violet coat with silver trim, a GIANT violet crystal greatsword"""
    for k_ in ('wing_open', 'wing_flap', 'hammer_k'): kw.pop(k_, None)
    o = _person0(b, p, yaw, 'viktor', **kw); A._coat(b, o['root'], '#2A2250', long=True, collar='#D8DCE8'); hd = o['head']
    b.addM(hd @ T((0, .5, -.1)) @ Rm(rotX(-.35)) @ Sc((.5, .14, .44)), '#F4EEDA', mesh=RBOX)
    t_ = o['root'] @ T((0, A.LEG, 0))
    for sx in (-1, 1): b.addM(t_ @ T((sx * .3, A.TH - .05, 0)) @ Sc((.34, .12, .34)), '#D8DCE8', mesh=RBOX, emis=.1)
    if sword_k > 0: o['sword'] = sword(b, o['r'], 1.7, .9, VIO, VIO2, broken)
    return o
def sven(b, p, yaw, chisel=True, **kw):
    """old Sven the ice carver: white beard, blue parka with a fur hood rim, a chisel"""
    o = _person0(b, p, yaw, 'sven', **kw); hd = o['head']
    b.addM(hd @ T((0, .0, .2)) @ Sc((.44, .34, .14)), '#F2F2F4', mesh=RBOX)
    A._coat(b, o['root'], '#2E6E9E', long=True, collar='#F4EFE6')
    if chisel: b.addM(o['r'] @ T((0, -.2, 0)) @ Sc((.05, .4, .05)), '#C8CCD4', mesh=CYL)
    return o
def frida(b, p, yaw, **kw):
    return person_i(b, p, yaw, 'frida', **kw)
def sculpture(b, p, k=1.):
    """an ice sculpture of a swan on a snow block (Sven's work)"""
    b.add((p[0], .4, p[2]), (1.0, .8, 1.0), '#F2F8FF', mesh=RBOX)
    b.addM(T((p[0], 1.2, p[2])) @ Sc((.7, .5, .9)), ICE, mesh=SPH, emis=.25)
    b.addM(T((p[0], 1.65, p[2] + .3)) @ Rm(rotX(-.3)) @ Sc((.12, .7, .12)), ICE, mesh=CYL, emis=.25)
    b.addM(T((p[0], 2.0, p[2] + .45)) @ Sc((.22, .2, .3)), ICE2, mesh=SPH, emis=.3)
def ice_block(b, p, s=1.5, split=0., rot=0.):
    """a big ice block (an iceberg chunk); split 0..1 slides the halves apart"""
    for sx in ((-1, 1) if split > 0 else (0,)):
        w = s if split <= 0 else s / 2
        b.addM(T((p[0] + sx * (s / 4 + .9 * split), p[1], p[2])) @ Rm(rotZ(sx * .15 * split)) @ Sc((w, s * 1.1, s)), '#BFE4FA', mesh=RBOX, emis=.12, fog=.1)
