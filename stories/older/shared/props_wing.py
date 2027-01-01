"""Chicken Boy kit (17 Dec 2026): Featherfall, a town in a forest of giant glowing trees. At nineteen the Great Tree gives everyone
wings; a WINGSPAN pill (feather icon + '4 M') floats over every head. Jake got two tiny yellow chick wings: 0 M, 'Chicken Boy'.
Props: wingspan pills (wtag / wtags_for), feather wings for everyone (A.person is wrapped: every adult extra gets seeded wings),
Jake's chick wings and his giant gold wings (hero_wings), the Great Tree (plaza symbol, trunk + glowing canopy + the top branch),
glowing forest trees with tree-houses and rope bridges (static), flyers in the sky, the Thornstorm (clouds, wind streaks, lightning,
split), Talon Gale (rival, 12 M: white-gold swept hair, cream coat, huge bronze eagle wings), old Wren (feather sweeper, grey wings,
broom), Mr. Pip (mailman: blue wings, cap, mail bag), the sky creature in the clouds (eyes on the FRONT of its face)."""
import math, numpy as np
from props_gh import *
import props_gh as G
import props_rz as PR
import adult as A
from PIL import Image, ImageDraw, ImageFont

GOLDW = '#FFC83A'                    # Jake's power colour (gold-white); the world is emerald + turquoise + pink glow
LEAF = ['#3FF2D2', '#FF7AD9', '#9BFF6A', '#6AD8FF', '#FFD86A']
WCOL = [('#FFFFFF', '#9FD4FF'), ('#2E9BFF', '#BFE4FF'), ('#FF5CB8', '#FFC2E6'), ('#5CD64A', '#CFFFBF'), ('#9A5CFF', '#DCC8FF'),
        ('#FF8A1E', '#FFD9A8'), ('#14C8B4', '#B8FFF4'), ('#FFFFFF', '#FFE07A')]
A.LOOKS.update({
 'talon': dict(skin='#F2C9A0', hair='#F6EBC8', hs='short', top='#F4EEDD', top2='#000000', tpat=None, pants='#3A3326', ppat=None, sleeves='long'),
 'wren': dict(skin='#E2B48E', hair='#DADAE0', hs='bun', top='#7A5C8E', top2='#000000', tpat=None, pants='#4A3A5A', ppat=None, sleeves='long'),
 'pip': dict(skin='#D9A27E', hair='#3A2A1E', hs='short', top='#3D6FC0', top2='#000000', tpat=None, pants='#24365E', ppat=None, sleeves='long'),
})

# ------------------------------------------------------------------ wingspan pills (camera-facing decal over a head)
FBW = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
SKYC, GOLDT, ZEROW, MAXW = (120, 230, 255), (255, 206, 60), (255, 80, 70), (255, 236, 140)
def _w_img(txt, col):
    f = ImageFont.truetype(FBW, 150); s = txt if txt == 'MAX' else f'{txt} M'; bb = f.getbbox(s, stroke_width=12); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    iw = 170; w, h = int(40 + iw + 30 + tw + 60), int(max(th, 150) + 70)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cy = h // 2
    d.rounded_rectangle([4, 4, w - 4, h - 4], h // 2 - 4, fill=(20, 26, 40, 220), outline=col + (255,), width=10)
    x0 = 40
    if txt == '0':     # a broken stub feather
        d.polygon([(x0 + 40, cy + 50), (x0 + 70, cy - 5), (x0 + 95, cy + 10), (x0 + 60, cy + 55)], fill=col + (255,))
        d.line([(x0 + 100, cy - 20), (x0 + 125, cy - 45)], fill=col + (255,), width=10); d.line([(x0 + 112, cy - 5), (x0 + 140, cy - 18)], fill=col + (255,), width=10)
    else:              # a feather
        d.ellipse([x0 + 20, cy - 62, x0 + 110, cy + 48], fill=col + (255,)); d.polygon([(x0 + 20, cy - 10), (x0 + 110, cy - 10), (x0 + 65, cy - 75)], fill=col + (255,))
        d.line([(x0 + 65, cy - 60), (x0 + 50, cy + 70)], fill=(20, 26, 40, 255), width=9)
    d.text((40 + iw + 30 - bb[0], cy - th / 2 - bb[1]), s, font=f, fill=col + (255,), stroke_width=12, stroke_fill=(10, 14, 24, 255))
    a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return np.clip(a, 0, 255).astype(np.uint8)
_WC = {}
def w_img(txt, col):
    k = (txt, col)
    if k not in _WC:
        if len(_WC) > 300: _WC.clear()
        _WC[k] = _w_img(txt, col)
    return _WC[k]
def wtag(cam, p, txt, col=SKYC, h=.42, k=1.):
    if k <= .01: return None
    img = w_img(txt, col); e = np.array(cam['eye'], np.float32); f = np.array(p, np.float32) - e; f /= np.linalg.norm(f)
    r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f); hh = h * k / 2; ww = hh * img.shape[1] / img.shape[0]
    c = np.array(p, np.float32)
    return (img, [tuple(c - r * ww + u * hh), tuple(c + r * ww + u * hh), tuple(c + r * ww - u * hh), tuple(c - r * ww - u * hh)])
def span_of(i, seed=0):
    rg = np.random.default_rng(i * 43 + seed * 17); v = int(rg.integers(2, 9)); return str(v), (GOLDT if v >= 7 else SKYC)
def wtags_for(cam, spots, k=1., seed=0, limit=40, dist=26., h=.5):
    out = []
    for i, p in enumerate(spots):
        d = math.dist(p, cam['eye'])
        if d > dist or d < 2.2: continue
        n, c = span_of(i, seed); t = wtag(cam, (p[0], p[1] + 2.75, p[2]), n, c, h, k)
        if t: out.append(t)
        if len(out) >= limit: break
    return out

# ------------------------------------------------------------------ wings
TIME = [0.]                                # set by the film each frame (for the idle flap of the crowd's wings)
def wing_pair(b, tor, top, back, span=1.2, col='#FFFFFF', col2='#CFE8FF', open_=1., flap=0., glow=0., n=7, w=.16, sh=.15):
    """feather wings on a torso matrix: shoulder joints at (+-sh, top, back); span = length of one wing (m);
    open_ 1 = spread up and out, 0 = folded down the back; flap = extra up-swing (radians); glow = emissive"""
    em = .08 + .9 * glow; fg = .3
    for s in (-1, 1):
        base = tor @ T((s * sh, top, back)) @ Rm(rotY(s * (.45 - .25 * open_))) @ Rm(rotZ(s * (-.9 + 1.25 * open_ + flap)))
        for i in range(n):
            u = i / (n - 1); a = s * (.55 - 1.25 * u) * (.35 + .65 * open_)
            L = span * (1. - .45 * u) * (.95 + .05 * math.sin(i * 1.7))
            M = base @ Rm(rotZ(a)) @ T((s * L / 2, 0, -.02 * i))
            b.addM(M @ Sc((L, w * (1.15 - .3 * u), .05)), col if i % 2 else col2, mesh=RBOX, emis=em, fog=fg)
        b.addM(base @ T((s * span * .28, .02, .03)) @ Sc((span * .58, w * 1.3, .08)), col2, mesh=RBOX, emis=em, fog=fg)   # covert bar
def chick_wings(b, tor, top=.7, back=-.17, flap=0., sh=.4):
    """Jake's two tiny yellow chick wings (fluffy puffs, flapping uselessly)"""
    for s in (-1, 1):
        M = tor @ T((s * sh, top, back)) @ Rm(rotY(-s * .15)) @ Rm(rotZ(s * (.35 + .7 * flap)))
        for i in range(3):
            b.addM(M @ T((s * (.16 + i * .13), -.07 * i, -.02)) @ Sc((.32, .36 - .05 * i, .1)), '#FFE24A' if i % 2 == 0 else '#FFD21E', mesh=SPH, emis=.12)
        b.addM(M @ T((s * .48, -.2, -.03)) @ Sc((.13, .1, .07)), '#FFB300', mesh=SPH)
def hero_wings(b, tor, top=.62, back=-.2, span=4.5, open_=1., flap=0., k=1.):
    """Jake's real wings: huge, gold and white, glowing (k scales span for the unfold)"""
    if k <= .01: return
    wing_pair(b, tor, top, back, span * k, '#FFB800', '#FFE066', open_, flap, glow=.38, n=9, w=.22 + .3 * min(1., k), sh=.2)
_person0 = A.person
def person_w(b, pos, yaw, who, wings=True, wing_open=None, wing_flap=None, **kw):
    """A.person + seeded feather wings (everyone in Featherfall has them)"""
    o = _person0(b, pos, yaw, who, **kw)
    if wings:
        h = int(abs(pos[0] * 7.31 + pos[2] * 3.17 + (hash(who) % 97))) % 997
        c = WCOL[h % len(WCOL)]; span = 1.15 + (h % 7) * .1
        fl = wing_flap if wing_flap is not None else .12 * math.sin(TIME[0] * 2.2 + h)
        op = wing_open if wing_open is not None else .85 + .07 * (h % 3)
        wing_pair(b, o['root'] @ T((0, A.LEG, 0)), A.TH - .12, -.21, span, c[0], c[1], op, fl)
    return o
A.person = person_w
def kid_torso(o): return o['root'] @ T((0, .72, 0))

# ------------------------------------------------------------------ cast
def jake(b, p, yaw, chick=True, flap=None, big=0., big_open=1., big_flap=0., glow_back=0., **kw):
    """the original Jake ('me') + his tiny chick wings (or, with big>0, his giant gold wings)"""
    kw.pop('bolt_hand', None); kw.pop('wrench', None)
    o = char(b, p, yaw, 'me', **kw); tor = kid_torso(o)
    if big > 0: hero_wings(b, tor, span=4.6, open_=big_open, flap=big_flap, k=big)
    elif chick: chick_wings(b, tor, flap=(.25 + .25 * math.sin(TIME[0] * 14)) if flap is None else flap)
    if glow_back > 0:
        c = pt(tor, (0, .4, -.24)); b.add(c, (.55 * glow_back, .6 * glow_back, .08), '#FFF2B0', mesh=SPH, emis=1., fog=.1)
        for i in range(8):
            a = i / 8 * 2 * math.pi + TIME[0] * 2; r = (.3 + .25 * glow_back)
            b.add((c[0] + math.cos(a) * r, c[1] + math.sin(a) * r, c[2] - .02), (.05, .05, .05), GOLDW, mesh=SPH, emis=1., fog=.1)
    return o
def emma(b, p, yaw, wings=True, wing_open=.6, flap=None, **kw):
    o = char(b, p, yaw, 'sis', **kw)
    if wings: wing_pair(b, kid_torso(o), .6, -.2, 1.25, '#FF5CB8', '#FFC2E6', max(wing_open, .85) if wing_open == .6 else wing_open, .12 * math.sin(TIME[0] * 2.2) if flap is None else flap, sh=.15)
    return o
def talon(b, p, yaw, wing_open=.8, wing_flap=None, **kw):
    """Talon Gale (12 M): white-gold swept hair, cream long coat with gold trim, huge bronze eagle wings"""
    o = _person0(b, p, yaw, 'talon', **kw); A._coat(b, o['root'], '#F4EEDD', long=True, collar='#E0B040'); hd = o['head']
    b.addM(hd @ T((0, .5, -.1)) @ Rm(rotX(-.4)) @ Sc((.5, .16, .44)), '#F6EBC8', mesh=RBOX)
    t = o['root'] @ T((0, A.LEG, 0))
    for sy in (.3, .55): b.addM(t @ T((0, sy, .215)) @ Sc((.14, .04, .02)), '#FFD54A', emis=.4)
    fl = .15 * math.sin(TIME[0] * 2.4) if wing_flap is None else wing_flap
    wing_pair(b, t, A.TH - .1, -.22, 2.5, '#8A5A2E', '#E8C27A', wing_open, fl, n=9, w=.22, sh=.18)
    return o
def wren(b, p, yaw, broom_=True, **kw):
    """old Wren, who sweeps the feathers under the Great Tree: purple shawl, grey bun, small grey wings, a broom"""
    o = _person0(b, p, yaw, 'wren', **kw); t = o['root'] @ T((0, A.LEG, 0))
    b.addM(t @ T((0, A.TH - .1, 0)) @ Sc((.82, .2, .46)), '#B48ACB', mesh=RBOX)
    wing_pair(b, t, A.TH - .12, -.21, .7, '#B9BCC6', '#E6E7EC', .35, .05 * math.sin(TIME[0] * 1.5), n=6)
    if broom_: PR.broom(b, o, 'r', TIME[0])
    return o
def pip(b, p, yaw, **kw):
    """Mr. Pip the mailman: blue cap, mail bag, bright blue wings"""
    o = _person0(b, p, yaw, 'pip', **kw); hd = o['head']; t = o['root'] @ T((0, A.LEG, 0))
    b.addM(hd @ T((0, .47, 0)) @ Sc((.5, .14, .5)), '#2A4C8C', mesh=CYL); b.addM(hd @ T((0, .42, .27)) @ Sc((.4, .05, .2)), '#2A4C8C')
    b.addM(t @ T((.36, .25, .05)) @ Sc((.18, .42, .5)), '#8A5A2E', mesh=RBOX); b.addM(t @ T((0, .5, 0)) @ Rm(rotZ(.7)) @ Sc((.06, 1.1, .44)), '#6A4422')
    wing_pair(b, t, A.TH - .12, -.21, 1.4, '#3FA2FF', '#DDF0FF', .95, .55 * math.sin(TIME[0] * 9), n=7)
    return o
def flyer(b, p, yaw, i, t, flap_hz=7., lean=1.1, **kw):
    """a townsperson flying (body tilted forward, wings beating)"""
    c = WCOL[i % len(WCOL)]
    o = _person0(b, p, yaw, G.CLOOKS[i % 8], lean=lean, arms={'l': (.3, .2), 'r': (.3, -.2)}, **kw)
    wing_pair(b, o['root'] @ T((0, A.LEG, 0)), A.TH - .12, -.21, 1.2 + .1 * (i % 4), c[0], c[1], .9, .6 * math.sin(t * flap_hz + i * 1.3), n=7)
    return o
SKY_LANES = [(-14, 9, -20, 1.), (12, 11, -8, -1.), (-10, 13, 10, 1.), (16, 8, 20, -1.), (-18, 15, -30, 1.), (8, 12, -40, -1.)]
def sky_flyers(b, t, n=6, z_off=0., speed=3.5, centre=None):
    """people flying across the sky in lanes over the square / street"""
    cx, cz = (centre or (G.Q[0], G.Q[2]))
    for i, (x0, y, z, s) in enumerate(SKY_LANES[:n]):
        x = ((x0 + s * t * speed + 40) % 80) - 40
        flyer(b, (cx + x, y + .5 * math.sin(t * 2 + i), cz + z + z_off), math.pi / 2 * s, i, t)
    return None

# ------------------------------------------------------------------ the Great Tree (plaza symbol)
def great_tree(b, t, lit=1., dark=0., crack=0., shards=0., glow=0., struck=0., sway=0., **kw):
    """giant glowing tree on the dais: thick trunk, a spiral of steps, branch platforms, a turquoise-pink glowing canopy.
    dark -> the glow goes out; glow -> gold burst; struck -> a glowing scar down the trunk"""
    x, y, z = PR.TW; gl = max(0., lit * (1 - dark)) + glow
    bark = '#7A4E2E'
    for k in range(9):                                               # trunk (tapering)
        r = 1.85 - k * .1; b.add((x, y + 1 + k * 2, z), (r * 2, 2.05, r * 2), bark if k % 2 else '#6A4226', mesh=CYL, tex=.35, texres=2.)
    for k in range(5): a = k * 1.26; b.addM(T((x + math.sin(a) * 1.9, y + .4, z + math.cos(a) * 1.9)) @ Rm(rotY(a)) @ Rm(rotX(.7)) @ Sc((.6, 1.4, .6)), '#5E3A20', mesh=CYL)   # roots
    for k in range(26):                                              # spiral steps round the trunk
        a = k * .5 + .3; r = 2.15 - k * .03; hh = y + .5 + k * .55
        b.addM(T((x + math.sin(a) * r, hh, z + math.cos(a) * r)) @ Rm(rotY(a)) @ Sc((1.0, .14, .55)), '#C89A62')
    # the top branch (where Jake jumps from), reaching toward the crowd side (+z) and a little to +x
    bx0, by0, bz0 = x + .8, y + 14.6, z + 1.8
    for k in range(6): b.add((bx0 + k * .25, by0 - k * .05, bz0 + k * .9), (.7 - k * .05, .55, .9), bark, mesh=RBOX)
    b.add((bx0 + .6, by0 + .3, bz0 + 1.2), (2.4, .12, 2.6), '#C89A62')          # little platform at the branch root
    for k in range(4):                                               # side branches
        a = k * 1.57 + .8; bh = y + 9 + k * 1.4
        b.addM(T((x + math.sin(a) * 2.8, bh, z + math.cos(a) * 2.8)) @ Rm(rotY(a)) @ Rm(rotX(1.2)) @ Sc((.5, 4.0, .5)), bark, mesh=CYL)
    cs = '#1E3A34' if dark > .5 else None
    rg = np.random.default_rng(4)
    for k in range(16):                                              # canopy blobs
        a = rg.uniform(0, 2 * math.pi); r = rg.uniform(1.5, 7.); hh = y + 17 + rg.uniform(-1.5, 4.5) - r * .25
        s = rg.uniform(3.2, 5.2); col = cs or ('#2FA86A' if k % 3 else '#3FC27A')
        b.add((x + math.sin(a) * r, hh, z + math.cos(a) * r - 1.0), (s, s * .8, s), col, mesh=SPH, emis=.05 + .1 * gl, fog=.4)
    if gl > .03:
        for k in range(30):                                          # glowing leaf lights
            a = rg.uniform(0, 2 * math.pi); r = rg.uniform(2, 8.); hh = y + 15 + rg.uniform(0, 7)
            b.add((x + math.sin(a) * r, hh, z + math.cos(a) * r + 1.2), (.45, .45, .45), GOLDW if glow > .3 else LEAF[k % 5], mesh=SPH, emis=min(1., gl), fog=.2)
        for k in range(14):                                          # rising motes
            a = k * 2.4 + t * .5; u = (t * .2 + k * .071) % 1.
            b.add((x + math.sin(a) * (4 - u), y + 2 + u * 20, z + math.cos(a) * (4 - u) + 1), (.16, .16, .16), '#E6FFF6', mesh=SPH, emis=1., fog=.2)
    if struck > 0:
        for k in range(8): b.add((x + .2 * math.sin(k * 2.), y + 14 - k * 1.6, z + 1.2 + k * .1), (.25, 1.7, .1), '#FFFFFF' if k % 2 else '#FFE9A0', emis=struck, fog=.1)
def tree_top(): return (PR.TW[0], PR.TW[1] + 20, PR.TW[2])
def branch_tip(): x, y, z = PR.TW; return (x + .8 + 1.25, y + 14.6 - .25 + .3, z + 1.8 + 4.5)
def branch_root(): x, y, z = PR.TW; return (x + 1.4, y + 14.6 + .36, z + 3.0)

# ------------------------------------------------------------------ glowing forest (static)
def glow_tree(b, p, h=26., r=1.8, seed=0, house=True):
    rg = np.random.default_rng(seed); x, _, z = p
    b.add((x, h / 2, z), (r * 2, h, r * 2), '#6E4A2C', mesh=CYL, tex=.3, texres=2.)
    for k in range(7):
        a = rg.uniform(0, 2 * math.pi); rr = rg.uniform(1, 5.5); s = rg.uniform(4, 7); hh = h + rg.uniform(-3, 3)
        b.add((x + math.sin(a) * rr, hh, z + math.cos(a) * rr), (s, s * .75, s), ['#2E9C64', '#38B070', '#2A8A5A'][k % 3], mesh=SPH, fog=.5)
    for k in range(10):
        a = rg.uniform(0, 2 * math.pi); rr = rg.uniform(2, 6.5); hh = h + rg.uniform(-3.5, 2)
        b.add((x + math.sin(a) * rr, hh, z + math.cos(a) * rr), (.6, .6, .6), LEAF[(k + seed) % 5], mesh=SPH, emis=1., fog=.3)
    if house:                                                        # tree-house ring with a glowing window
        hh = h * rg.uniform(.35, .55); col = PASTEL[seed % len(PASTEL)]
        b.add((x, hh - .2, z), (r * 2 + 3.4, .3, r * 2 + 3.4), '#C89A62', mesh=CYL)
        b.add((x + r + .9, hh + 1.1, z + .2), (2.0, 2.2, 2.2), col); b.addM(T((x + r + .9, hh + 2.6, z + .2)) @ Sc((2.6, 1.0, 2.6)), ROOFS[seed % len(ROOFS)], mesh=WEDGE)
        b.add((x + r + 1.92, hh + 1.2, z + .2), (.05, .7, .7), '#FFE6A0', emis=.6)
        for k in range(5): b.add((x + math.sin(k * 1.25) * (r + .2), hh * k / 5 + .3, z + math.cos(k * 1.25) * (r + .2)), (.5, .1, .5), '#C89A62')
def rope_bridge(b, a, c, n=14, sag=.8):
    for i in range(n + 1):
        u = i / n; p = (a[0] + (c[0] - a[0]) * u, a[1] + (c[1] - a[1]) * u - sag * 4 * u * (1 - u), a[2] + (c[2] - a[2]) * u)
        b.add(p, (.5, .08, 1.0), '#C89A62')
        if i % 3 == 0: b.add((p[0], p[1] + .3, p[2]), (.18, .18, .18), LEAF[i % 5], mesh=SPH, emis=1.)
GT = []
def forest(b):
    """giant glowing trees ring the square and line the street (tree-houses, rope bridges, lantern fruit)"""
    rg = np.random.default_rng(14)
    for k in range(22):
        a = -1.3 + k / 21 * 2.6; R = rg.uniform(40, 62); x, z = math.sin(a) * R, -math.cos(a) * R
        p = qp(x, 0, z - 4); h = rg.uniform(24, 36); glow_tree(b, p, h, rg.uniform(1.6, 2.4), k); GT.append((p, h))
    for i in range(0, len(GT) - 2, 2):
        (p1, h1), (p2, h2) = GT[i], GT[i + 1]; rope_bridge(b, (p1[0], h1 * .45, p1[2]), (p2[0], h2 * .45, p2[2]))
    for s in (-1, 1):
        for k in range(9): glow_tree(b, (s * 24 + rg.uniform(-2, 2), 0, -84 + k * 14), rg.uniform(22, 30), 1.8, 40 + k + (s > 0) * 9, house=k % 2 == 0)
def wing_stairs(b):
    """a long wooden stair zig-zagging up a street tree to a tree-house office (Jake's commute)"""
    x, z = 7.4, -16.
    b.add((x + 1.9, 11, z - 1.5), (2.8, 22, 2.8), '#6E4A2C', mesh=CYL, tex=.3)
    b.add((x + 1.9, 13.2, z - 1.5), (6.6, .3, 6.6), '#C89A62', mesh=CYL); b.add((x + 2.4, 15., z - 1.5), (4, 3.4, 4.2), '#F7D38A')
    b.addM(T((x + 2.4, 17.4, z - 1.5)) @ Sc((5.0, 1.6, 5.0)), '#D9534F', mesh=WEDGE); b.add((x + .38, 15.2, z - 1.5), (.05, 1.6, 1.0), '#5A3A22')
    for k in range(24):
        hh = .2 + k * .55; dx = (k % 12) * .0; zz = z + 5.5 - (k % 12) * .9 if (k // 12) % 2 == 0 else z - 5.4 + (k % 12) * .9
        b.add((x, hh, zz), (1.3, .14, .8), '#C89A62')
        if k % 2 == 0: b.add((x - .62, hh + .5, zz), (.06, 1.0, .06), '#8A6A3A')
STAIR_X = 7.4; STAIR_Z = -16.
def stair_pos(u):
    """point on the stair at progress u (0 bottom, 1 top of the first flight)"""
    k = u * 11.; return (STAIR_X, .2 + k * .55 + .14, STAIR_Z + 5.5 - k * .9)
def town_nc(seed=4, z0=-90, z1=50):
    """kit2.town() without the sky clouds (they read as two glowing eyes behind the sting)"""
    import kit2
    st = B(); r = np.random.default_rng(seed)
    st.add((0, -.5, -20), (500, 1, 500), '#6CC24A'); st.add((0, .01, (z0 + z1) / 2), (9, .04, z1 - z0), '#55585F')
    for z in np.arange(z0, z1, 4.): st.add((0, .04, z), (.18, .02, 2.), '#F4D35E')
    for s in (-1, 1): st.add((s * 6., .08, (z0 + z1) / 2), (3., .16, z1 - z0), '#D6D3CC'); st.add((s * 4.6, .1, (z0 + z1) / 2), (.2, .2, z1 - z0), '#BDB8AE')
    for s in (-1, 1):
        z = z0
        while z < z1:
            w = float(r.uniform(8, 10)); kit2.house(st, s * (7.5 + 3.4 + 3.5), z + w / 2, face=-s, w=w - 1.2, d=7., h=float(r.uniform(4.6, 5.6)), col=kit2.PASTEL[int(r.integers(len(kit2.PASTEL)))],
                                                   roof=kit2.ROOFS[int(r.integers(len(kit2.ROOFS)))], door=['#E23B3B', '#2F6FDF', '#F2C94C', '#2FAF6F'][int(r.integers(4))], seed=int(r.integers(1e6)))
            if r.random() < .6: kit2.tree(st, s * (7.5 + 1.2), z + w / 2 + w * .35, h=float(r.uniform(4, 5.5)), seed=int(r.integers(1e6)))
            z += w
    for i in range(14): x = r.uniform(-160, 160); st.add((x, -4, r.uniform(-260, -200)), (r.uniform(60, 110), r.uniform(30, 50), 40), ['#7FC66B', '#6DB85C', '#8BCF77'][i % 3], mesh=SPH, fog=1.)
    return st
def sets_wing():
    st = town_nc(); square(st); vip_box(st); forest(st); wing_stairs(st); return st

# ------------------------------------------------------------------ storm
STC = qp(0, 30, -14)
def storm_clouds(b, t, k=1., split=0.):
    """the Thornstorm: a dark swirling cloud mass over the square; split pushes the two halves apart and opens a sky gap"""
    if k <= .01: return
    rg = np.random.default_rng(6); x, y, z = STC
    for i in range(46):
        a = rg.uniform(0, 2 * math.pi); r = rg.uniform(0, 34) * k; side = 1 if math.sin(a) >= 0 else -1
        sx = side * split * (22 + r * .5)
        p = (x + math.sin(a + t * .08) * r + sx, y + rg.uniform(-4, 6) + (1 - k) * 25, z + math.cos(a + t * .08) * r * .6 - 10)
        s = rg.uniform(7, 13); b.add(p, (s, s * .55, s), ['#2A2638', '#3A3450', '#1E1C2A'][i % 3], mesh=SPH, fog=.35)
def wind_streaks(b, t, c, n=40, R=14., k=1., col='#E8EEFF'):
    """white wind streaks racing across the square (and leaves)"""
    if k <= .01: return
    rg = np.random.default_rng(8)
    for i in range(n):
        u = (t * 1.8 + i * .113) % 1.; x = c[0] - R + 2 * R * u; y = c[1] + rg.uniform(.5, 12); z = c[2] + rg.uniform(-R, R * .6)
        if i % 4 == 0: b.addM(T((x, y, z)) @ Rm(rotZ(t * 9 + i)) @ Sc((.25, .12, .03)), LEAF[i % 5], emis=.4)
        else: b.add((x, y, z), (2.2 * k, .04, .04), col, emis=.6, fog=.3)
def bolt_pts(a, c, n=9, jit=1.2, seed=0):
    rg = np.random.default_rng(seed); pts = [np.array(a, np.float32)]
    for i in range(1, n):
        q = np.array(a, np.float32) + (np.array(c, np.float32) - np.array(a, np.float32)) * (i / n); q[0] += rg.uniform(-jit, jit); q[2] += rg.uniform(-jit, jit) * .5; pts.append(q)
    pts.append(np.array(c, np.float32)); return pts
def lightning_bolt(b, a, c, k=1., seed=0, w=.25, col='#F4F0FF'):
    if k <= .01: return
    pts = bolt_pts(a, c, 9, 1.6, seed)
    for p, q in zip(pts[:-1], pts[1:]): G_beam(b, p, q, w * k, col)
def G_beam(b, p, q, w, col):
    d = q - p; L = float(np.linalg.norm(d))
    if L < 1e-3: return
    yv = d / L; xv = np.cross(yv, [0, 0, 1.]); xv = xv / (np.linalg.norm(xv) + 1e-6); zv = np.cross(xv, yv)
    b.add(tuple((p + q) / 2), (w, L, w), col, R=np.stack([xv, yv, zv], 1).astype(np.float32), emis=1., fog=.05)
def sun_shaft(b, k=1., c=None):
    """golden light pouring through the split clouds"""
    if k <= .01: return
    x, y, z = c or qp(0, 0, -6)
    for i in range(5): b.addM(T((x + (i - 2) * 1.6, 22, z + (i % 2) * 1.2)) @ Sc((1.2 * k, 40, .2)), '#FFF2C0', emis=.5 * k, fog=.85)

# ------------------------------------------------------------------ the sky creature (sting): a vast storm bird in the clouds
SKYB = qp(0, 44, 100)
def sky_bird(b, t, k_open=0., lit=0.):
    """only its face shows through the clouds: a huge dark head with a hooked beak; two eyes on the FRONT of the face, icy white-blue;
    its wing edges spread far to both sides in the clouds. returns the eye-centre point"""
    x, y, z = SKYB; M = T((x, y + .3 * math.sin(t), z)) @ Rm(rotY(math.pi)) @ Sc((7., 7., 7.))
    body = '#1C1A2C'
    b.addM(M @ Sc((3.2, 2.6, 2.8)), body, mesh=SPH, fog=.15)
    b.addM(M @ T((0, -.5, 1.5)) @ Rm(rotX(.5)) @ Sc((.8, 1.4, 1.0)), '#2A2840', mesh=WEDGE, fog=.15)          # beak
    for s in (-1, 1):                                                                                           # brow crests
        b.addM(M @ T((s * .8, .95, 1.1)) @ Rm(rotZ(s * .35)) @ Sc((1.2, .25, .4)), '#12101E', mesh=RBOX, fog=.15)
        for i in range(7): b.addM(M @ T((s * (2.4 + i * 1.3), .4 - i * .35, -.5 - i * .2)) @ Rm(rotZ(s * (.3 + i * .08))) @ Sc((1.6, .35, .3)), body, mesh=RBOX, fog=.25)   # wing edges
    hgt = .42 * max(k_open, .03)
    for s in (-1, 1):
        b.addM(M @ T((s * .78, .45, 1.32)) @ Sc((.8, hgt * 1.2, .2)), '#D8F4FF', mesh=SPH, emis=1., fog=.05)
        if k_open > .2: b.addM(M @ T((s * .72, .45, 1.42)) @ Sc((.12, hgt * .85, .05)), '#0A1630', fog=.05)
    return pt(M, (0, .45, 1.4))
