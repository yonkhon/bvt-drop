"""Gecko Boy kit (19 Dec 2026): Skyroost, a dragon-rider town on sandstone cliffs under snowy mountains. At nineteen you ring the
Roost Bell and a dragon flies down to choose you; a RANK pill (wing icon + number) floats over every head. Jake got a gecko (Pip):
rank 0, 'Lizard Boy'. Rival Draven Kross (99) and his black dragon Ashfang. Old Bram cleans the dragon stables ("Big dragons are
loud, Jake. The oldest ones are small."). Grimmaw, the wild dragon from the mountains, attacks; Pip grows into a giant golden dragon.
Props: rank pills (dtag_ / dtags_for / rank_of), a generic blocky DRAGON (any size/colour; wings flap, neck, jaw, fire, eyes on the
FRONT of the face), Pip the gecko (tiny, eyes that blaze gold), the Roost Bell (bronze bell in a stone arch on the dais), the
sandstone town with teal roofs and dragon perches, the snowy mountains (north, with the sting's huge eyes), the dragon stable
(interior with a plaster wall for Pip's giant shadow), haystacks, fire breath, gold shockwave, Draven, Bram, Granny Pell."""
import math, numpy as np
from props_gh import *
import props_gh as G
import props_rz as PR
import adult as A
from PIL import Image, ImageDraw, ImageFont

GOLDP = '#FFC83A'                    # Jake/Pip's power colour (gold); the world is sandstone + teal roofs + sky blue
GOLDW = '#FFF2B0'
FIRE, FIRE2 = '#FF7A1E', '#FFD040'
A.LOOKS.update({
 'draven': dict(skin='#E8BC98', hair='#D8DCE4', hs='messy', top='#1A1A22', top2='#000000', tpat=None, pants='#1A1A22', ppat=None, sleeves='long'),
 'bram': dict(skin='#C98E66', hair='#E6E2DA', hs='short', top='#6E5A3E', top2='#000000', tpat=None, pants='#4A3E2E', ppat=None, sleeves='long'),
 'pell': dict(skin='#F0C8A8', hair='#F2F2F4', hs='bun', top='#3E8E9E', top2='#000000', tpat=None, pants='#2E4E5E', ppat=None, sleeves='long'),
})

# ------------------------------------------------------------------ rank pills (wing icon + number), camera-facing decal over a head
FBL = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
TEAL, GOLDH, ZEROH, MAXH = (90, 225, 235), (255, 214, 70), (255, 64, 56), (255, 214, 60)
def _d_img(txt, col):
    f = ImageFont.truetype(FBL, 150); s = txt if txt == 'MAX' else f'RANK {txt}'; bb = f.getbbox(s, stroke_width=12); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    iw = 170; w, h = int(40 + iw + 30 + tw + 60), int(max(th, 150) + 70)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cy = h // 2; x0 = 40
    d.rounded_rectangle([4, 4, w - 4, h - 4], h // 2 - 4, fill=(14, 22, 34, 225), outline=col + (255,), width=10)
    wing = [(x0 + 10, cy + 40), (x0 + 60, cy - 66), (x0 + 160, cy - 40), (x0 + 130, cy - 4), (x0 + 150, cy + 20), (x0 + 110, cy + 30), (x0 + 120, cy + 56), (x0 + 60, cy + 40)]
    if txt == '0':     # a grey broken wing
        d.polygon(wing, fill=(120, 120, 126, 255)); d.line([(x0 + 70, cy - 50), (x0 + 90, cy - 6), (x0 + 66, cy + 14), (x0 + 86, cy + 52)], fill=(14, 22, 34, 255), width=14)
    else:
        d.polygon(wing, fill=col + (255,))
        for k in range(3): d.line([(x0 + 60, cy - 60), (x0 + 110 + k * 16, cy + 20 + k * 10)], fill=(14, 22, 34, 255), width=6)
        if txt == 'MAX':
            for k in range(5): a = -1.2 + k * .6; d.line([(x0 + 85, cy), (x0 + 85 + 90 * math.cos(a), cy - 90 * math.sin(a) - 0)], fill=(255, 250, 220, 200), width=5)
    d.text((40 + iw + 30 - bb[0], cy - th / 2 - bb[1]), s, font=f, fill=col + (255,), stroke_width=12, stroke_fill=(8, 10, 16, 255))
    a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return np.clip(a, 0, 255).astype(np.uint8)
_DC = {}
def d_img(txt, col):
    k = (txt, col)
    if k not in _DC:
        if len(_DC) > 300: _DC.clear()
        _DC[k] = _d_img(txt, col)
    return _DC[k]
def dtag_(cam, p, txt, col=TEAL, h=.42, k=1.):
    """rank pill decal at 3D point p facing the camera (same signature as props_rz.tag)"""
    if k <= .01: return None
    img = d_img(txt, col); e = np.array(cam['eye'], np.float32); f = np.array(p, np.float32) - e; f /= np.linalg.norm(f)
    r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f); hh = h * k / 2; ww = hh * img.shape[1] / img.shape[0]
    c = np.array(p, np.float32)
    return (img, [tuple(c - r * ww + u * hh), tuple(c + r * ww + u * hh), tuple(c + r * ww - u * hh), tuple(c - r * ww - u * hh)])
def rank_of(i, seed=0):
    rg = np.random.default_rng(i * 43 + seed * 17); v = int(rg.integers(15, 90)); return str(v), (GOLDH if v >= 75 else TEAL)
def dtags_for(cam, spots, k=1., seed=0, limit=40, dist=26., h=.5):
    out = []
    for i, p in enumerate(spots):
        d = math.dist(p, cam['eye'])
        if d > dist or d < 2.2: continue
        n, c = rank_of(i, seed); t = dtag_(cam, (p[0], p[1] + 2.75, p[2]), n, c, h, k)
        if t: out.append(t)
        if len(out) >= limit: break
    return out

def clamp(x, a=0., b_=1.): return max(a, min(b_, x))
# ------------------------------------------------------------------ THE DRAGON (generic; local +z forward, y up; 1 unit ~ pony size)
DCOLS = [('#3E9E6E', '#2E7A54', '#E8D9A0'), ('#C2452E', '#8E2A22', '#F2C9A0'), ('#3A7BD5', '#2A5AA0', '#CFE6FF'), ('#8E5AC8', '#6A3E9A', '#E6D6FF'),
         ('#E09A2E', '#B0701E', '#FFF0C0'), ('#2EA8A0', '#1E7A74', '#D8FFF6')]
def dragon(b, M, t, col='#3E9E6E', col2='#2E7A54', belly='#E8D9A0', flap=None, wing=1., jaw=0., neck=0., head_yaw=0., eye_open=1., eye='#FFFFFF',
           pupil='#14100C', glow=0., glowcol=GOLDP, tail=None, sit=0., fly=0., emis=0., ph=0.):
    """blocky dragon on matrix M (feet at the origin). flap = wing phase (None -> idle), wing 0 folded .. 1 spread, jaw 0..1, neck lifts the
    head, eye_open 0..1 (eyes on the FRONT of the face), glow > 0 = golden light (Pip), fly 1 = legs tucked. Returns points dict."""
    em = emis + .22 * glow; c1 = glowcol if glow > .5 else col
    if flap is None: flap = .25 * math.sin(t * 1.6 + ph)
    sw = .35 * math.sin(t * 2.1 + ph) if tail is None else tail
    By = 1.25 - .25 * sit
    Bd = M @ T((0, By, 0))
    b.addM(Bd @ Sc((1.15, 1.05, 2.0)), c1, mesh=RBOX, emis=em)
    b.addM(Bd @ T((0, -.32, .1)) @ Sc((.95, .5, 1.7)), belly, mesh=RBOX, emis=em * .5)
    for k in range(4): b.addM(Bd @ T((0, .58, .7 - k * .5)) @ Rm(rotX(-.5)) @ Sc((.14, .34, .22)), col2, mesh=WEDGE, emis=em)   # back spikes
    for sx in (-1, 1):                                                                       # legs
        for sz in (-1, 1):
            a = (.9 if fly else 0.) * (1 if sz > 0 else -1)
            L = M @ T((sx * .45, By - .3, sz * .62)) @ Rm(rotX(a))
            b.addM(L @ T((0, -.38 + .22 * sit, 0)) @ Sc((.3, .8 - .3 * sit, .32)), col2, mesh=RBOX, emis=em * .6)
            b.addM(L @ T((0, -.78 + .3 * sit, .1)) @ Sc((.34, .14, .44)), col2, mesh=RBOX, emis=em * .6)
    N = Bd @ T((0, .4, .85))                                                                 # neck (3 segments, leaning forward)
    a0 = .85 - .5 * neck; a1 = .12; tot = a0 + 2 * a1
    for k in range(3):
        N = N @ Rm(rotX(a0 if k == 0 else a1)) @ T((0, .26, 0))
        b.addM(N @ Sc((.54 - .05 * k, .5, .54 - .05 * k)), c1, mesh=RBOX, emis=em)
        N = N @ T((0, .16, 0))
    Hd = N @ Rm(rotX(-tot)) @ Rm(rotY(head_yaw)) @ T((0, .15, .3))
    b.addM(Hd @ Sc((.72, .6, .9)), c1, mesh=RBOX, emis=em)
    b.addM(Hd @ T((0, -.05, .6)) @ Sc((.56, .38, .62)), c1, mesh=RBOX, emis=em)                 # snout
    J = Hd @ T((0, -.26, .25)) @ Rm(rotX(.6 * jaw)) @ T((0, 0, .3))
    b.addM(J @ Sc((.5, .16, .66)), col2, mesh=RBOX, emis=em)
    if jaw > .1: b.addM(Hd @ T((0, -.22, .62)) @ Sc((.4, .12 + .2 * jaw, .4)), '#5A1A14', mesh=RBOX)
    for sx in (-1, 1):
        b.addM(Hd @ T((sx * .16, .08, .92)) @ Sc((.06, .05, .03)), '#1A1410')                     # nostrils
        b.addM(Hd @ T((sx * .22, .42, -.28)) @ Rm(rotX(-.9)) @ Rm(rotZ(-sx * .25)) @ Sc((.12, .46, .12)), belly, mesh=WEDGE, emis=em * .5)   # horns
        hgt = .2 * max(eye_open, .05)                                                          # eyes on the FRONT of the face
        b.addM(Hd @ T((sx * .19, .16, .46)) @ Sc((.2, hgt, .06)), eye, mesh=SPH, emis=.4 + (.6 if eye != '#FFFFFF' else 0.), fog=.1)
        if eye_open > .3: b.addM(Hd @ T((sx * .19, .16, .49)) @ Sc((.07, hgt * .85, .03)), pupil, mesh=SPH)
        b.addM(Hd @ T((sx * .19, .16 + hgt / 2 + .03, .46)) @ Sc((.26, .06, .1)), col2, mesh=RBOX)   # brow
    for sx in (-1, 1):                                                                       # wings
        fa = (.25 + .9 * flap) * wing - (1 - wing) * 1.1
        W = Bd @ T((sx * .5, .45, .35)) @ Rm(rotZ(sx * fa)) @ Rm(rotY(sx * (.25 + .9 * (1 - wing))))
        b.addM(W @ T((sx * 1.0 * wing + sx * .15, 0, 0)) @ Sc((2.0 * wing + .3, .1, .16)), col2, mesh=RBOX, emis=em)
        b.addM(W @ T((sx * (.9 * wing + .15), -.02, -.6)) @ Sc((1.9 * wing + .25, .05, 1.2)), c1 if glow > .5 else belly, mesh=RBOX, emis=em * .8)
        b.addM(W @ T((sx * (2.1 * wing + .2), 0, -.25)) @ Rm(rotY(sx * .6)) @ Sc((.1, .1, .9 * wing + .1)), col2, mesh=RBOX, emis=em)
    Tl = Bd @ T((0, -.05, -.95))                                                             # tail (5 segments)
    for k in range(5):
        Tl = Tl @ Rm(rotY(sw * .45)) @ Rm(rotX(.08)) @ T((0, 0, -.42))
        s = .55 - k * .09; b.addM(Tl @ Sc((s, s * .9, .55)), c1, mesh=RBOX, emis=em)
    b.addM(Tl @ T((0, 0, -.35)) @ Rm(rotX(-math.pi / 2)) @ Sc((.36, .4, .1)), col2, mesh=WEDGE, emis=em)
    if glow > .05:
        for i in range(14):
            a = t * 2.2 + i * .45; y = .2 + (i * .23 + t * .9) % 2.6
            b.addM(M @ T((math.sin(a) * 1.6, y, math.cos(a) * 1.9)) @ Sc((.1, .1, .1)), GOLDW, mesh=SPH, emis=1., fog=.1)
    return dict(head=Hd, mouth=pt(Hd, (0, -.15, 1.0)), eyes=pt(Hd, (0, .16, .5)), back=pt(Bd, (0, .6, .2)), tail=pt(Tl))
def drag_at(b, p, yaw, t, s=1., **kw):
    """dragon standing at world point p, facing yaw, scale s"""
    return dragon(b, T(p) @ Rm(rotY(yaw)) @ Sc((s, s, s)), t, **kw)
def fire_breath(b, a, dirv, t, t0, L=5., k=1., col=FIRE, col2=FIRE2, n=26, w=.5):
    """a cone of fire balls from a along unit vector dirv (from t0)"""
    if t < t0 or k <= .01: return
    d = np.array(dirv, np.float32); d /= np.linalg.norm(d) + 1e-6; a = np.array(a, np.float32)
    for i in range(n):
        u = ((t - t0) * 2.2 + i / n) % 1.; q = a + d * (u * L * k) + np.array([math.sin(i * 2.3) * u * w, math.cos(i * 1.9) * u * w * .6, math.sin(i * 1.3) * u * w], np.float32)
        s = (.18 + .5 * u) * k; b.add(tuple(q), (s, s, s), col2 if i % 3 else col, mesh=SPH, emis=1., fog=.1)
def smoke_puff(b, p, t, t0, k=1., n=12, r=.5, rise=.8):
    """a small grey smoke ring/puff (Pip's failed fire)"""
    u = t - t0
    if u < 0 or u > 1.4: return
    rg = np.random.default_rng(int(t0 * 10) % 999)
    for i in range(n):
        a = rg.uniform(0, 2 * math.pi); v = r * (.4 + .6 * rg.random()) * (1 - math.exp(-u * 4)); s = (.05 + .1 * rg.random()) * k * (1 + .8 * u) * max(0., 1 - u / 1.4)
        b.add((p[0] + math.cos(a) * v, p[1] + u * rise * rg.random() + math.sin(a) * v * .5, p[2] + math.sin(a * 1.3) * v * .4), (s, s, s), ['#5A5652', '#7A7672', '#46423E'][i % 3], mesh=SPH, fog=.5)
def gold_ring(b, c, t, t0, R=9., k=1., col=GOLDP):
    """expanding golden shockwave ring on the ground at c"""
    u = t - t0
    if u < 0 or u > 1.2: return
    r = R * eo(u / .8) + .5; e = 1 - u / 1.2
    for i in range(36):
        a = i / 36 * 2 * math.pi; b.add((c[0] + math.sin(a) * r, c[1] + .4, c[2] + math.cos(a) * r), (.6 * e, .5 * e, .6 * e), col if i % 2 else GOLDW, mesh=SPH, emis=1., fog=.1)
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3

# ------------------------------------------------------------------ Pip the gecko
def gecko(b, M, t, glow=0., eyes=1., gold_eye=0., look=0.):
    """tiny green gecko on matrix M (its belly at the origin, facing +z). glow 0..1 gold power, gold_eye 0..1 eyes blaze gold"""
    col = '#7ACB3E' if glow < .5 else GOLDP; em = .7 * glow
    b.addM(M @ T((0, .05, 0)) @ Sc((.13, .08, .26)), col, mesh=RBOX, emis=em)
    Hd = M @ T((0, .08, .17)) @ Rm(rotY(look))
    b.addM(Hd @ Sc((.13, .09, .12)), col, mesh=RBOX, emis=em)
    for sx in (-1, 1):
        ec = GOLDP if gold_eye > .3 else '#FFFFFF'
        b.addM(Hd @ T((sx * .05, .05, .05)) @ Sc((.06, .06 * max(eyes, .1), .03)), ec, mesh=SPH, emis=.3 + .7 * gold_eye, fog=.1)
        b.addM(Hd @ T((sx * .05, .05, .067)) @ Sc((.025, .045 * max(eyes, .1), .01)), '#101010', mesh=SPH)
        for sz in (-1, 1): b.addM(M @ T((sx * .1, .02, sz * .08)) @ Rm(rotY(sx * sz * .5)) @ Sc((.1, .025, .03)), col, mesh=RBOX, emis=em)
    Tl = M @ T((0, .04, -.13))
    for k in range(4):
        Tl = Tl @ Rm(rotY(.35 * math.sin(t * 3 + k))) @ T((0, 0, -.06)); b.addM(Tl @ Sc((.06 - k * .01, .04, .08)), col, mesh=RBOX, emis=em)
    for k in range(3): b.addM(M @ T((0, .1, .08 - k * .08)) @ Sc((.05, .02, .03)), '#4E9A2A' if glow < .5 else GOLDW, emis=em)
    if gold_eye > .3:
        for sx in (-1, 1): b.addM(Hd @ T((sx * .05, .05, .09)) @ Sc((.2 * gold_eye, .03, .01)), GOLDW, mesh=SPH, emis=1., fog=0.)
    return pt(Hd, (0, .05, .08))
def pip_on_hand(b, o, t, side='r', **kw):
    """Pip sitting on the palm of the given hand"""
    h = o[side]; p = pt(h, (0, -.12, .06)); yaw = math.atan2(h[0, 2], h[2, 2])
    return gecko(b, T(p) @ Rm(rotY(yaw)) @ Sc((1.3, 1.3, 1.3)), t, **kw)
def pip_on_shoulder(b, o, t, **kw):
    """Pip curled on Jake's left shoulder, facing forward"""
    return gecko(b, o['root'] @ T((-.3, 1.46, .02)) @ Sc((1.2, 1.2, 1.2)), t, **kw)

# ------------------------------------------------------------------ the Roost Bell (plaza symbol)
def roost_bell(b, t, lit=1., dark=0., crack=0., shards=0., glow=0., gift=0., swing=0., **kw):
    """stone arch on the dais with a huge bronze bell; swing = bell swing angle; dark -> dull; gift -> a beam of light down"""
    x, y, z = PR.TW; gl = max(0., lit * (1 - .85 * dark)) + .6 * glow
    for sx in (-1, 1):
        b.add((x + sx * 3.4, y + 4.5, z), (1.4, 9, 1.4), '#D9B98A', mesh=RBOX, tex=.3, texres=2.)
        b.add((x + sx * 3.4, y + .4, z), (2., .8, 2.), '#C9A676', mesh=RBOX)
        b.addM(T((x + sx * 3.4, y + 9.4, z)) @ Sc((1.2, 1.4, 1.2)), '#2EA8A0', mesh=WEDGE)
    b.add((x, y + 9.2, z), (8.4, 1.1, 1.6), '#D9B98A', mesh=RBOX, tex=.3)
    b.add((x, y + 10.0, z), (3.4, .6, 1.2), '#2EA8A0', mesh=RBOX)
    for k in range(5):                                                       # a carved dragon wing on the beam
        b.addM(T((x - 1.6 + k * .8, y + 10.6 + .25 * math.sin(k * .9), z)) @ Rm(rotZ(-.3 + k * .15)) @ Sc((.6, .9, .3)), '#C9A676', mesh=WEDGE)
    M = T((x, y + 8.6, z)) @ Rm(rotX(swing))
    bc = '#C98A2E' if gl > .2 else '#6A5A3E'
    b.addM(M @ T((0, -.4, 0)) @ Sc((.3, .8, .3)), '#5A4A30', mesh=CYL)
    b.addM(M @ T((0, -1.6, 0)) @ Sc((2.0, 1.8, 2.0)), bc, mesh=CYL, emis=.15 * gl)
    b.addM(M @ T((0, -2.9, 0)) @ Sc((3.0, .9, 3.0)), bc, mesh=CYL, emis=.15 * gl)
    b.addM(M @ T((0, -3.45, 0)) @ Sc((3.3, .25, 3.3)), '#E0A84A' if gl > .2 else '#7A6A4E', mesh=CYL, emis=.3 * gl)
    b.addM(M @ T((0, -3.6, 0)) @ Sc((.5, .5, .5)), '#4A3A22', mesh=SPH)
    b.add((x + .1, y + 2.6, z + .3), (.06, 3.6, .06), '#C9A676', mesh=CYL)        # rope
    if gl > .05:
        for k in range(12):
            u = (t * .4 + k * .083) % 1.; a = k * 2.4 + t
            b.add((x + math.sin(a) * (2.4 - u), y + 4 + u * 9, z + math.cos(a) * (1.6 - u)), (.14, .14, .14), GOLDW, mesh=SPH, emis=1., fog=.2)
    if gift > 0: b.add((x, y + 7.8, z + 3.9), (.45 * gift, 10, .45 * gift), '#FFE8B0', mesh=CYL, emis=.7 * gift, fog=.3)
def bell_top(): return (PR.TW[0], PR.TW[1] + 11, PR.TW[2])

# ------------------------------------------------------------------ mountains (north) + town
MTN = qp(0, 0, -105)                 # mountain range centre (behind the square)
MTOP = (MTN[0], 58., MTN[2] - 20)
def mountains(b):
    """blocky stepped snowy peaks far north + sandstone mesas closer in"""
    x, _, z = MTN; rg = np.random.default_rng(14)
    for k in range(9):
        xx = x - 120 + k * 30 + rg.uniform(-8, 8); h = rg.uniform(56, 86) if k in (3, 4, 5) else rg.uniform(34, 60); w = rg.uniform(46, 66); zz = z - 40 - rg.uniform(0, 40)
        n = 6
        for j in range(n):
            f = 1 - j / n; snow = j >= n - 2
            b.add((xx + rg.uniform(-2, 2), h * j / n + h / n / 2, zz), (w * f, h / n + .2, w * .8 * f), '#F4F8FF' if snow else ['#7A8CA6', '#6E7F98', '#8496AE'][k % 3], fog=.7)
    for k in range(7):
        xx = x - 90 + k * 30 + rg.uniform(-6, 6); h = rg.uniform(14, 24)
        b.add((xx, h / 2, z + 20 + rg.uniform(-6, 6)), (rg.uniform(16, 26), h, 14), ['#D9A46A', '#C98E5A', '#E0B07A'][k % 3], mesh=RBOX, tex=.3, fog=.7)
def sky_town(seed=7, z0=-90, z1=50):
    """the town street: sandstone houses with teal/blue roofs, a sand-paved road, wooden dragon perches"""
    import kit2
    st = B(); r = np.random.default_rng(seed)
    st.add((0, -.5, -20), (500, 1, 500), '#C9A87A'); st.add((0, .01, (z0 + z1) / 2), (9, .04, z1 - z0), '#E0C89A', tex=.3, texres=3.)
    for s in (-1, 1): st.add((s * 6., .08, (z0 + z1) / 2), (3., .16, z1 - z0), '#D2B080')
    WALL = ['#E8C99A', '#F0D8B0', '#D9B080', '#F4E2C0', '#E2BC8A', '#CFA676']; ROOF = ['#2EA8A0', '#3A86C8', '#1E7A8C', '#4AB0C8']
    for s in (-1, 1):
        z = z0
        while z < z1:
            w = float(r.uniform(8, 10)); kit2.house(st, s * (7.5 + 3.4 + 3.5), z + w / 2, face=-s, w=w - 1.2, d=7., h=float(r.uniform(4.6, 5.8)), col=WALL[int(r.integers(6))],
                                                   roof=ROOF[int(r.integers(4))], door=['#6A3E22', '#2E5A6A', '#8E4A2A'][int(r.integers(3))], seed=int(r.integers(1e6)))
            if r.random() < .45:                                                  # a wooden dragon perch
                xx = s * (7.5 + .9); zz = z + w / 2 + w * .3
                st.add((xx, 2.6, zz), (.3, 5.2, .3), '#7A5230'); st.add((xx, 5.2, zz), (.3, .3, 2.6), '#8A6038'); st.add((xx, 5.4, zz), (.5, .1, 2.8), '#6A4428')
            z += w
    return st
FORGE = (-5.4, .16, -15.)
def forge(b, lit=0.):
    """a smith's forge on the pavement: stone hearth + chimney; lit -> glowing fire"""
    x, y, z = FORGE
    b.add((x, .8, z), (1.8, 1.3, 1.4), '#6E625A', tex=.3); b.add((x, 1.5, z), (1.6, .15, 1.2), '#3A3230')
    b.add((x, 2.9, z - .3), (.8, 2.6, .8), '#5A5048', mesh=CYL)
    if lit > .05:
        b.add((x, 1.75, z), (1.2 * lit, .5 * lit, .9 * lit), FIRE, mesh=SPH, emis=1., fog=.1); b.add((x, 1.9, z), (.7 * lit, .4 * lit, .5 * lit), FIRE2, mesh=SPH, emis=1., fog=.1)
    else: b.add((x, 1.62, z), (1.1, .12, .8), '#2A2422')
STB = (800., 0., 0.)                 # the dragon stable interior (world); back wall (plaster) at z-4
def stable(b):
    x, y, z = STB
    b.add((x, -.05, z), (12, .1, 10), '#9A7A52', pat='planks', col2='#8A6A44')
    b.add((x, 2.6, z - 4.1), (12, 5.2, .2), '#EAD9B8')                     # plaster back wall (the shadow wall)
    for sx in (-1, 1): b.add((x + sx * 6, 2.6, z), (.2, 5.2, 10), '#8A6440')
    b.add((x, 5.3, z), (12.4, .2, 10.4), '#6A4A2E')
    for k in range(5): b.add((x - 5 + k * 2.5, 5.0, z), (.3, .3, 10), '#5A3E26')
    for sx in (-1, 1):                                                      # stalls along the sides
        for k in range(3):
            zz = z - 2.6 + k * 2.4
            b.add((x + sx * 4.2, .7, zz - 1.1), (3.4, 1.4, .15), '#7A5230'); b.add((x + sx * 4.2, 1.45, zz - 1.1), (3.6, .12, .25), '#6A4428')
            b.add((x + sx * 4.6, .25, zz), (2.4, .5, 1.8), '#E8C860', mesh=RBOX)
    for k in range(3): b.add((x - 1.8 + k * 1.2, .35, z - 3.3), (1.0, .7, .8), '#E8C860', mesh=RBOX, tex=.3)   # hay bales at the back
    b.add((x + 1.6, .45, z - 1.2), (.9, .9, .9), '#9A6A3A')                # crate (Pip's lamp crate)
def stable_lamp(b, k=1.):
    x, y, z = STB; c = (x + 1.6, 1.15, z - 1.2)
    b.add((c[0], c[1] + .2, c[2]), (.3, .06, .3), '#2A2A30'); b.add(c, (.22, .32, .22), '#FFD27A' if k > .1 else '#4A4A4A', emis=k, fog=.2)
    return [(c, 6., (1.6 * k, 1.15 * k, .6 * k))]
HAY = [(4.6, .16, -30.), (-4.8, .16, -36.)]
def haystack(b, p, s=1., squash=0.):
    b.addM(T((p[0], .7 * s * (1 - .3 * squash), p[2])) @ Sc((2.6 * s * (1 + .2 * squash), 1.6 * s * (1 - .3 * squash), 2.4 * s)), '#E8C860', mesh=SPH, tex=.35)
    b.addM(T((p[0], 1.4 * s * (1 - .3 * squash), p[2])) @ Sc((1.6 * s, 1.0 * s, 1.5 * s)), '#F0D470', mesh=SPH, tex=.35)
def sets_drake():
    st = sky_town(); square(st); vip_box(st); mountains(st); stable(st); cave(st, '#2A2E3A')
    for p in HAY: haystack(st, p)
    return st

# ------------------------------------------------------------------ the thing past the mountains (sting): huge eyes opening in a peak
def mountain_eyes(b, t, k_open=0., c=None, s=1.):
    """a colossal dark head rising behind the middle peak; two eyes on the FRONT open (gold-white)"""
    x, y, z = c or (MTN[0], 34., MTN[2] - 46)
    b.addM(T((x, y, z)) @ Sc((34 * s, 22 * s, 20 * s)), '#3A4254', mesh=RBOX, fog=.55)
    for sx in (-1, 1):
        b.addM(T((x + sx * 12 * s, y + 13 * s, z - 2)) @ Rm(rotZ(-sx * .35)) @ Sc((3 * s, 14 * s, 3 * s)), '#2E3444', mesh=WEDGE, fog=.55)
        hg = 3.6 * s * max(k_open, .04)
        b.addM(T((x + sx * 7 * s, y + 3 * s, z + 10.2 * s)) @ Sc((6.5 * s, hg, 1.)), '#FFE07A', mesh=SPH, emis=1., fog=.15)
        if k_open > .3: b.addM(T((x + sx * 7 * s, y + 3 * s, z + 10.8 * s)) @ Sc((1.2 * s, hg * .85, .5)), '#1A1206', mesh=SPH, fog=.15)
        b.addM(T((x + sx * 7 * s, y + 3 * s + hg / 2 + .8 * s, z + 10.4 * s)) @ Sc((8 * s, 1.4 * s, 1.)), '#2A3040', mesh=RBOX, fog=.55)
    return (x, y + 3 * s, z + 10 * s)

# ------------------------------------------------------------------ cast
import props_wing as _PW
_person0 = _PW._person0
HOLD = [True]                        # Jake carries Pip while HOLD[0] (off before his Roost Day)
def jake(b, p, yaw, pip=None, glow=0., gold_eye=0., **kw):
    """the original Jake ('me'); pip = 'hand' | 'shoulder' | None (default: shoulder while HOLD)"""
    for k_ in ('chick', 'flap', 'big', 'big_open', 'big_flap', 'glow_back', 'bolt_hand', 'wrench', 'broom_'): kw.pop(k_, None)
    o = char(b, p, yaw, 'me', **kw)
    if pip is None: pip = 'shoulder' if HOLD[0] else False
    if pip == 'hand': o['pip'] = pip_on_hand(b, o, TIME[0], glow=glow, gold_eye=gold_eye)
    elif pip == 'lhand': o['pip'] = pip_on_hand(b, o, TIME[0], 'l', glow=glow, gold_eye=gold_eye)
    elif pip: o['pip'] = pip_on_shoulder(b, o, TIME[0], glow=glow, gold_eye=gold_eye)
    return o
TIME = [0.]
def emma(b, p, yaw, **kw):
    for k_ in ('wings', 'wing_open', 'flap'): kw.pop(k_, None)
    return char(b, p, yaw, 'sis', **kw)
def draven(b, p, yaw, **kw):
    """Draven Kross (rank 99): spiky silver hair, black armour coat with crimson plates and a red cape"""
    for k_ in ('hammer_k',): kw.pop(k_, None)
    o = _person0(b, p, yaw, 'draven', **kw); A._coat(b, o['root'], '#1A1A22', long=True, collar='#C2262E')
    hd = o['head']
    for k in range(5): b.addM(hd @ T((-.24 + k * .12, .52, -.05)) @ Rm(rotX(-.4)) @ Rm(rotZ(.3 - k * .15)) @ Sc((.1, .3, .1)), '#E8ECF4', mesh=WEDGE)
    t = o['root'] @ T((0, A.LEG, 0))
    for sx in (-1, 1): b.addM(t @ T((sx * .42, A.TH * .92, 0)) @ Sc((.3, .14, .44)), '#C2262E', mesh=RBOX)
    b.addM(t @ T((0, A.TH * .45, -.26)) @ Rm(rotX(.12)) @ Sc((.76, A.TH * 1.1, .05)), '#A01E26')
    return o
def bram(b, p, yaw, fork=True, **kw):
    """old Bram, the stable cleaner: white beard, brown work coat, a pitchfork"""
    o = _person0(b, p, yaw, 'bram', **kw); hd = o['head']
    b.addM(hd @ T((0, .02, .25)) @ Sc((.4, .16, .1)), '#F2EEE6', mesh=RBOX)
    if fork:
        hp = pt(o['r']); b.addM(T((hp[0], hp[1] + .4, hp[2] + .05)) @ Sc((.05, 2.2, .05)), '#8A6A3A', mesh=CYL)
        for k in range(3): b.add((hp[0] - .12 + k * .12, hp[1] + 1.6, hp[2] + .05), (.03, .4, .03), '#B0B4BC')
    return o
def pell(b, p, yaw, **kw):
    o = _person0(b, p, yaw, 'pell', **kw); return o
def person_d(b, p, yaw, who, **kw): return _person0(b, p, yaw, who, **kw)
