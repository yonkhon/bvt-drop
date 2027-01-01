"""Broom Boy kit (18 Dec 2026): Cinderpeak, a village on the side of a volcano. At nineteen the Ember Stone gives everyone a lava
hammer; a HEAT pill (flame icon + 'HEAT 40') floats over every head. Jake got a broom: HEAT 0, Ash Sweeper, 'Dust Boy'.
Props: heat pills (htag_ / htags_for), lava hammers for everyone (A.person is wrapped while ON[0]: every adult extra holds a glowing
hammer; slam pose via hammer_arm()), Jake's broom (straw, or glowing cyan), the Ember Stone (black rock on the dais with orange veins
and a floating ember), the volcano backdrop (cone, glowing crater, lava streams, smoke), the village street of dark stone houses with
red roofs, lava river (lava_flow: a glowing front that rolls down the street and back), the wind wall (wind_wall), ash puffs,
falling rock, Magnus Slagg (rival, HEAT 99: black-and-gold armour coat, red mohawk, giant obsidian hammer), old Hollis (the last Ash
Sweeper: grey beard, ash-grey coat, broom), Granny Ottie (walnuts), the magma beast deep in the volcano (eyes on the FRONT, bow)."""
import math, numpy as np
from props_gh import *
import props_gh as G
import props_rz as PR
import adult as A
from PIL import Image, ImageDraw, ImageFont

WIND = '#8FF6FF'                     # Jake's power colour (cyan-white wind); the world is basalt black + lava orange + red roofs
LAVA, LAVA2 = '#FF6A1A', '#FFC24A'
A.LOOKS.update({
 'magnus': dict(skin='#E8B48E', hair='#D8261E', hs='short', top='#1C1A1E', top2='#000000', tpat=None, pants='#1C1A1E', ppat=None, sleeves='long'),
 'hollis': dict(skin='#D9A27E', hair='#E4E4E8', hs='short', top='#7A7470', top2='#000000', tpat=None, pants='#4A4644', ppat=None, sleeves='long'),
 'ottie': dict(skin='#F0C8A8', hair='#F2F2F4', hs='bun', top='#C2456A', top2='#000000', tpat=None, pants='#5A3A4A', ppat=None, sleeves='long'),
})

# ------------------------------------------------------------------ heat pills (camera-facing decal over a head)
FBL = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
ORNG, GOLDH, ZEROH, MAXH = (255, 150, 60), (255, 214, 70), (255, 64, 56), (150, 246, 255)
def _h_img(txt, col):
    f = ImageFont.truetype(FBL, 150); s = txt if txt == 'MAX' else f'HEAT {txt}'; bb = f.getbbox(s, stroke_width=12); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    iw = 150; w, h = int(40 + iw + 30 + tw + 60), int(max(th, 150) + 70)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cy = h // 2; x0 = 40
    d.rounded_rectangle([4, 4, w - 4, h - 4], h // 2 - 4, fill=(26, 16, 14, 225), outline=col + (255,), width=10)
    if txt == '0':     # a dead grey flame with a crack
        d.polygon([(x0 + 70, cy - 66), (x0 + 118, cy + 10), (x0 + 100, cy + 58), (x0 + 40, cy + 58), (x0 + 22, cy + 12)], fill=(120, 116, 112, 255))
        d.line([(x0 + 76, cy - 40), (x0 + 60, cy - 2), (x0 + 82, cy + 22), (x0 + 66, cy + 58)], fill=(26, 16, 14, 255), width=12)
    elif txt == 'MAX':  # a swirl of wind
        for k, r in enumerate((58, 40, 22)): d.arc([x0 + 70 - r, cy - r, x0 + 70 + r, cy + r], 40 + k * 60, 330 + k * 20, fill=col + (255,), width=14)
    else:              # a flame
        d.polygon([(x0 + 70, cy - 70), (x0 + 120, cy + 8), (x0 + 104, cy + 58), (x0 + 36, cy + 58), (x0 + 20, cy + 10), (x0 + 48, cy - 20)], fill=col + (255,))
        d.polygon([(x0 + 70, cy - 10), (x0 + 92, cy + 30), (x0 + 82, cy + 52), (x0 + 58, cy + 52), (x0 + 48, cy + 30)], fill=(255, 240, 180, 255))
    d.text((40 + iw + 30 - bb[0], cy - th / 2 - bb[1]), s, font=f, fill=col + (255,), stroke_width=12, stroke_fill=(16, 8, 6, 255))
    a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return np.clip(a, 0, 255).astype(np.uint8)
_HC = {}
def h_img(txt, col):
    k = (txt, col)
    if k not in _HC:
        if len(_HC) > 300: _HC.clear()
        _HC[k] = _h_img(txt, col)
    return _HC[k]
def htag_(cam, p, txt, col=ORNG, h=.42, k=1.):
    """heat pill decal at 3D point p facing the camera (same signature as props_rz.tag)"""
    if k <= .01: return None
    img = h_img(txt, col); e = np.array(cam['eye'], np.float32); f = np.array(p, np.float32) - e; f /= np.linalg.norm(f)
    r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f); hh = h * k / 2; ww = hh * img.shape[1] / img.shape[0]
    c = np.array(p, np.float32)
    return (img, [tuple(c - r * ww + u * hh), tuple(c + r * ww + u * hh), tuple(c + r * ww - u * hh), tuple(c - r * ww - u * hh)])
def heat_of(i, seed=0):
    rg = np.random.default_rng(i * 41 + seed * 13); v = int(rg.integers(18, 88)); return str(v), (GOLDH if v >= 75 else ORNG)
def htags_for(cam, spots, k=1., seed=0, limit=40, dist=26., h=.5):
    out = []
    for i, p in enumerate(spots):
        d = math.dist(p, cam['eye'])
        if d > dist or d < 2.2: continue
        n, c = heat_of(i, seed); t = htag_(cam, (p[0], p[1] + 2.75, p[2]), n, c, h, k)
        if t: out.append(t)
        if len(out) >= limit: break
    return out

# ------------------------------------------------------------------ hammers + broom
TIME = [0.]
ON = [False]                         # everyone holds a lava hammer while ON[0] (film_lava sets it; off for other films)
SLAM = [0.]                          # >0: the crowd slams their hammers (phase per person)
def hammer(b, hand, s=1., glow=.8, col='#24201E', hot=LAVA):
    """lava hammer held in `hand` (matrix); the handle continues the arm (local -y), obsidian head with glowing faces"""
    b.addM(hand @ T((0, -.32 * s, 0)) @ Sc((.06 * s, .7 * s, .06 * s)), '#5A3A22', mesh=CYL)
    H = hand @ T((0, -.72 * s, 0))
    b.addM(H @ Sc((.5 * s, .26 * s, .28 * s)), hot, mesh=RBOX, emis=.55 * glow, fog=.1)
    for sx in (-1, 0, 1): b.addM(H @ T((sx * .17 * s, 0, 0)) @ Sc((.05 * s, .28 * s, .3 * s)), col, mesh=RBOX)
    return pt(H)
import props_wing as _PW            # props_wing wraps A.person with wings when imported: take the original, then wrap ours
_person0 = _PW._person0
def person_h(b, pos, yaw, who, hammer_=None, **kw):
    """A.person + a lava hammer in the right hand (everyone in Cinderpeak has one); with SLAM[0] the arm swings up and down"""
    if hammer_ is None: hammer_ = ON[0]
    h = int(abs(pos[0] * 7.31 + pos[2] * 3.17 + (hash(who) % 97))) % 997
    if hammer_ and SLAM[0] > 0 and kw.get('arms') is None:
        ph = (TIME[0] * 1.6 + (h % 10) * .1) % 1.
        ax = -2.9 + 2.2 * ease(clamp((ph - .55) / .12)) if ph > .55 else -.5 - 2.4 * ease(clamp(ph / .5))
        kw['arms'] = {'r': (ax, .12)}
    o = _person0(b, pos, yaw, who, **kw)
    if hammer_:
        hp = o['hammer'] = hammer(b, o['r'], .95, .6 + .3 * math.sin(TIME[0] * 3 + h))
        if SLAM[0] > 0:
            ph = (TIME[0] * 1.6 + (h % 10) * .1) % 1.
            if .66 < ph < .86: sparks_at(b, (hp[0], max(.15, hp[1] - .2), hp[2]), ph, .66, n=10, r=1.0)
    return o
A.person = person_h
def clamp(x, a=0., b_=1.): return max(a, min(b_, x))
def broom(b, hand, glow=0., s=1., col=None):
    """Jake's broom held in `hand` (matrix): handle along the arm (local -y) both ways, straw head below; glow 0..1 = cyan power"""
    hc = col or ('#CFFBFF' if glow > .5 else '#9A6A3A')
    b.addM(hand @ T((0, -.25 * s, 0)) @ Sc((.05 * s, 1.5 * s, .05 * s)), hc, mesh=CYL, emis=.8 * glow)
    Hd = hand @ T((0, -1.0 * s, 0))
    b.addM(Hd @ Sc((.14 * s, .1 * s, .1 * s)), '#7A4A2A', mesh=RBOX)
    b.addM(Hd @ T((0, -.22 * s, 0)) @ Sc((.36 * s, .38 * s, .1 * s)), WIND if glow > .3 else '#E2B85A', mesh=RBOX, emis=.9 * glow, fog=.2 * (glow > .3))
    for k in range(4): b.addM(Hd @ T(((-.13 + k * .087) * s, -.42 * s, 0)) @ Sc((.05 * s, .1 * s, .09 * s)), '#C9963E' if glow < .3 else '#FFFFFF', emis=glow)
    return pt(Hd, (0, -.3 * s, 0))
def ash_puff(b, p, t, t0, k=1., col='#8A8680', n=14, r=1.0, rise=1.2):
    """a grey ash cloud bursting from p at t0"""
    u = t - t0
    if u < 0 or u > 1.6: return
    rg = np.random.default_rng(int(t0 * 10) % 999)
    for i in range(n):
        a = rg.uniform(0, 2 * math.pi); e = rg.uniform(-.3, 1.); v = r * (.4 + .6 * rg.random()) * (1 - math.exp(-u * 4))
        s = (.07 + .16 * rg.random()) * k * (1 + .8 * u) * max(0., 1 - u / 1.6)
        b.add((p[0] + math.cos(a) * v, p[1] + e * .3 + u * rise * rg.random(), p[2] + math.sin(a) * v), (s, s, s), ['#4E4A48', '#66625E', '#3E3A38'][i % 3], mesh=SPH, fog=.5)
def sparks_at(b, p, t, t0, col=LAVA2, n=12, r=1.2):
    u = t - t0
    if u < 0 or u > .7: return
    rg = np.random.default_rng(int(t0 * 37) % 9999)
    for i in range(n):
        a = rg.uniform(0, 2 * math.pi); v = rg.uniform(.4, 1.) * r * u / .7; up = rg.uniform(.5, 1.6) * u - 2.5 * u * u
        b.add((p[0] + math.cos(a) * v, p[1] + up, p[2] + math.sin(a) * v), (.08, .08, .08), col if i % 3 else '#FFFFFF', mesh=SPH, emis=1., fog=.1)

# ------------------------------------------------------------------ the Ember Stone (plaza symbol)
def ember_stone(b, t, lit=1., dark=0., crack=0., shards=0., glow=0., gift=0., **kw):
    """big black rock on the dais with glowing orange veins and a floating ember crystal; glow -> power burst, dark -> veins go dim"""
    x, y, z = PR.TW; gl = max(0., lit * (1 - .85 * dark)) + .6 * glow
    b.addM(T((x, y + 2.2, z)) @ Sc((5.0, 4.6, 4.2)), '#26221F', mesh=RBOX, tex=.35, texres=2.)
    b.addM(T((x - 1.4, y + 4.6, z + .3)) @ Rm(rotZ(.3)) @ Sc((2.4, 2.4, 2.6)), '#2E2926', mesh=RBOX, tex=.35)
    b.addM(T((x + 1.2, y + 5.1, z - .2)) @ Rm(rotZ(-.25)) @ Sc((2.2, 2.8, 2.4)), '#2A2522', mesh=RBOX, tex=.35)
    rg = np.random.default_rng(5)
    for k in range(16):                                                     # lava veins on the front
        a = rg.uniform(-1.2, 1.2); hh = rg.uniform(.6, 5.2); L = rg.uniform(.8, 2.)
        b.addM(T((x + a * 2., y + hh, z + 2.12)) @ Rm(rotZ(rg.uniform(-.5, .5))) @ Sc((.07, L * .5, .03)), LAVA if gl > .2 else '#3A2A22', emis=.7 * gl, fog=.1)
    ey = y + 8.0 + .25 * math.sin(t * 1.4)                                   # the floating ember crystal
    b.addM(T((x, ey, z + .4)) @ Rm(rotY(t * .8)) @ Sc((.9, 1.6, .9)), LAVA2 if gl > .2 else '#4A3A30', mesh=WEDGE, emis=.9 * gl, fog=.1)
    b.addM(T((x, ey - 1.0, z + .4)) @ Rm(rotY(t * .8)) @ Rm(rotX(math.pi)) @ Sc((.9, .8, .9)), LAVA if gl > .2 else '#3A2A22', mesh=WEDGE, emis=.9 * gl, fog=.1)
    if gl > .05:
        for k in range(12):
            u = (t * .4 + k * .083) % 1.; a = k * 2.4 + t
            b.add((x + math.sin(a) * (1.6 - u), ey - 1 + u * 6, z + .4 + math.cos(a) * (1.6 - u)), (.14, .14, .14), LAVA2, mesh=SPH, emis=1., fog=.2)
    if gift > 0:                                                            # a beam of light down onto the dais
        b.add((x, y + 4, z + 3.6), (1.2 * gift, 8, 1.2 * gift), '#FFE8B0', mesh=CYL, emis=.7 * gift, fog=.3)
def stone_top(): return (PR.TW[0], PR.TW[1] + 9, PR.TW[2])

# ------------------------------------------------------------------ volcano backdrop + village
VOLC = qp(0, 0, -105)                 # volcano centre (behind the square, north)
VTOP = (VOLC[0], 62., VOLC[2])
def volcano(b):
    x, _, z = VOLC
    for k, (r, h) in enumerate(((70, 14), (58, 26), (46, 38), (34, 50), (24, 60))):
        b.add((x, h / 2 - 7, z), (r * 2, h, r * 2), ['#4A403A', '#433934', '#3C332F', '#362E2A', '#302925'][k], mesh=CYL, tex=.3, texres=4., fog=.7)
    b.add((x, 60.5, z), (40, 2.5, 40), '#1E1A18', mesh=CYL, fog=.7)
    b.add((x, 61.2, z), (30, 1.2, 30), LAVA, mesh=CYL, emis=1., fog=.4)                     # glowing crater
    rg = np.random.default_rng(21)
    TERR = ((70, 7), (58, 19), (46, 31), (34, 43), (24, 53))
    for k in range(6):                                                                    # lava streams down the face (a glowing strip per terrace)
        a = -.75 + k * .3 + rg.uniform(-.05, .05); sa, ca = math.sin(a), math.cos(a)
        for j, (r, top) in enumerate(TERR):
            if j < 1 + k % 3: continue
            b.addM(T((x + sa * (r + .3), top - 6, z + ca * (r + .3))) @ Rm(rotY(a)) @ Sc((2.2, 12., .4)), LAVA, emis=.9, fog=.5)
            b.addM(T((x + sa * (r - 6), top + .05, z + ca * (r - 6))) @ Rm(rotY(a)) @ Sc((2.2, .3, 12.)), LAVA2, emis=.9, fog=.5)
def smoke(b, t, c=None, k=1.):
    x, y, z = c or VTOP
    for i in range(10):
        u = (t * .05 + i / 10) % 1.
        b.add((x + 6 * math.sin(i * 1.7 + t * .2) + 20 * u, y + 6 + u * 40, z - u * 10), ((16 + 30 * u) * k, (10 + 18 * u) * k, (16 + 30 * u) * k), '#4E4844' if i % 2 else '#3E3836', mesh=SPH, fog=.9)
def lava_town(seed=4, z0=-90, z1=50):
    """the village street: dark stone houses with red roofs, a basalt road with glowing lava gutters"""
    import kit2
    st = B(); r = np.random.default_rng(seed)
    st.add((0, -.5, -20), (500, 1, 500), '#4A4240'); st.add((0, .01, (z0 + z1) / 2), (9, .04, z1 - z0), '#3A3634', tex=.3, texres=3.)
    for s in (-1, 1): st.add((s * 6., .08, (z0 + z1) / 2), (3., .16, z1 - z0), '#6E6460'); st.add((s * 4.6, .1, (z0 + z1) / 2), (.2, .2, z1 - z0), LAVA, emis=.8)
    WALL = ['#8A7A6E', '#6E625A', '#A08A76', '#7A6A62', '#94806E', '#5E5652']; ROOF = ['#B5342A', '#C2452E', '#8E2A22', '#D0602E']
    for s in (-1, 1):
        z = z0
        while z < z1:
            w = float(r.uniform(8, 10)); kit2.house(st, s * (7.5 + 3.4 + 3.5), z + w / 2, face=-s, w=w - 1.2, d=7., h=float(r.uniform(4.6, 5.6)), col=WALL[int(r.integers(6))],
                                                   roof=ROOF[int(r.integers(4))], door=['#3A2A22', '#5A2A1E', '#2A2A2E'][int(r.integers(3))], seed=int(r.integers(1e6)))
            if r.random() < .5:                                                  # a forge chimney with a glowing mouth
                xx = s * (7.5 + 1.3); zz = z + w / 2 + w * .32
                st.add((xx, 1.2, zz), (1.4, 2.4, 1.4), '#4A4240', tex=.3); st.add((xx - s * .71, 1.0, zz), (.05, .9, .9), LAVA2, emis=.9)
                st.add((xx, 3.6, zz), (.7, 2.6, .7), '#3A3432', mesh=CYL)
            z += w
    for i in range(10):                                                          # black rock spires on the horizon
        x = r.uniform(-160, 160); st.add((x, 10, r.uniform(-260, -200)), (r.uniform(14, 30), r.uniform(20, 50), 20), '#2E2826', mesh=WEDGE, fog=1.)
    return st
def sets_lava():
    st = lava_town(); square(st); vip_box(st); volcano(st); cave(st, '#3A1E16'); return st

# ------------------------------------------------------------------ lava river + wind
def lava_flow(b, t, zf, x0=0., width=8.5, z_back=-95., k=1.):
    """a river of lava filling the street from z_back down to its glowing front at zf (+z = toward the village)"""
    if zf <= z_back + .5: return
    L = zf - z_back; zc = (zf + z_back) / 2
    b.add((x0, .25, zc), (width, .5, L), LAVA, emis=.85 * k, fog=.3)
    b.add((x0, .32, zc), (width * .55, .5, L), LAVA2, emis=1. * k, fog=.2)
    rg = np.random.default_rng(3)
    for i in range(int(min(60, L * 1.5))):                                     # crust chunks + bubbles
        zz = zf - (i * .73 + t * .9) % L; xx = x0 + rg.uniform(-width / 2 + .4, width / 2 - .4)
        if i % 3: b.addM(T((xx, .55, zz)) @ Rm(rotY(i)) @ Sc((rg.uniform(.6, 1.4), .2, rg.uniform(.6, 1.2))), '#2A1C16', mesh=RBOX)
        else: s = .3 + .3 * abs(math.sin(t * 3 + i)); b.add((xx, .6, zz), (s, s, s), LAVA2, mesh=SPH, emis=1., fog=.1)
    for i in range(14):                                                        # the rolling front (a wall of glowing blobs)
        a = i / 13; xx = x0 - width / 2 + a * width; h = 1.2 + .6 * abs(math.sin(t * 2.5 + i * 1.3))
        b.add((xx, h / 2, zf), (1.1, h, 1.4), LAVA if i % 2 else LAVA2, mesh=SPH, emis=1., fog=.15)
def lava_burst(b, t, t0, c=None, k=1., n=26):
    """lava fountaining out of the crater from t0"""
    x, y, z = c or VTOP; u = t - t0
    if u < 0: return
    rg = np.random.default_rng(11)
    for i in range(n):
        ph = (u * .6 + i / n) % 1.; a = rg.uniform(0, 2 * math.pi); v = rg.uniform(6, 16)
        b.add((x + math.cos(a) * v * ph, y + 30 * ph - 26 * ph * ph, z + math.sin(a) * v * ph), ((2.4 - 1.4 * ph) * k,) * 3, LAVA2 if i % 3 else LAVA, mesh=SPH, emis=1., fog=.4)
def wind_wall(b, t, p, yaw, k=1., L=9., w=9.):
    """a wall of cyan wind rushing forward from p along yaw: curved streaks + glowing gusts; k 0..1 = how far it has travelled"""
    if k <= .01: return
    fx, fz = math.sin(yaw), math.cos(yaw); rx, rz = fz, -fx
    rg = np.random.default_rng(4)
    for i in range(70):
        s = rg.uniform(-1, 1); hgt = rg.uniform(.2, 5.5); d = k * L * rg.uniform(.6, 1.) - ((t * 6 + i * .37) % 2.)
        if d < 0: continue
        q = (p[0] + fx * d + rx * s * w / 2, hgt, p[2] + fz * d + rz * s * w / 2)
        b.addM(T(q) @ Rm(rotY(yaw)) @ Sc((.05, .05, 2.4)), '#FFFFFF' if i % 3 == 0 else WIND, emis=1., fog=.1)
    for i in range(16):
        s = -1 + 2 * i / 15; d = k * L
        q = (p[0] + fx * d + rx * s * w / 2, 1.6 + 1.4 * abs(math.sin(i + t * 4)), p[2] + fz * d + rz * s * w / 2)
        b.add(q, (1.4, 2.6, .6), WIND, mesh=SPH, emis=.8, fog=.3)
def wind_swirl(b, o, t, k=1., r=.9):
    """cyan wind ribbons spiralling around a character (Jake's aura)"""
    if k <= .02: return
    rt = o['root']; c = pt(rt, (0, 1.0, 0))
    for i in range(20):
        a = t * 5 + i * .5; y = .1 + (i * .13 + t * 1.4) % 2.4
        b.addM(T((c[0] + math.sin(a) * r, rt[1, 3] + y, c[2] + math.cos(a) * r)) @ Rm(rotY(a + math.pi / 2)) @ Sc((.04, .04, .5 * k)), WIND if i % 2 else '#FFFFFF', emis=1., fog=.1)

# ------------------------------------------------------------------ cast
def kid_hand(o, side='r'): return o[side]
HOLD = [True]                        # Jake holds his broom while HOLD[0] (off before his Stone Day gift)
def jake(b, p, yaw, broom_=None, glow=0., **kw):
    """the original Jake ('me') + his broom in the right hand (glow 0..1 = cyan power)"""
    for k_ in ('chick', 'flap', 'big', 'big_open', 'big_flap', 'glow_back', 'bolt_hand', 'wrench'): kw.pop(k_, None)
    o = char(b, p, yaw, 'me', **kw)
    if broom_ is None: broom_ = HOLD[0]
    if broom_: o['broom'] = broom(b, o['r'], glow, .8)
    return o
def emma(b, p, yaw, **kw):
    for k_ in ('wings', 'wing_open', 'flap'): kw.pop(k_, None)
    return char(b, p, yaw, 'sis', **kw)
def magnus(b, p, yaw, hammer_k=1., **kw):
    """Magnus Slagg (HEAT 99): red mohawk, black coat with gold plates, a GIANT obsidian hammer with a molten head"""
    for k_ in ('wing_open', 'wing_flap'): kw.pop(k_, None)
    o = _person0(b, p, yaw, 'magnus', **kw); A._coat(b, o['root'], '#1C1A1E', long=True, collar='#E0A030'); hd = o['head']
    for k in range(5): b.addM(hd @ T((0, .5 + .03 * (k % 2), .18 - k * .1)) @ Sc((.1, .22, .1)), '#E0301E', mesh=WEDGE)
    t_ = o['root'] @ T((0, A.LEG, 0))
    for sx in (-1, 1): b.addM(t_ @ T((sx * .3, A.TH - .05, 0)) @ Sc((.34, .14, .34)), '#E0A030', mesh=RBOX, emis=.15)
    if hammer_k > 0: o['hammer'] = hammer(b, o['r'], 1.6, .9, '#141214', LAVA2)
    return o
def hollis(b, p, yaw, **kw):
    """old Hollis, the last Ash Sweeper: white beard, ash-grey coat, a worn broom"""
    o = _person0(b, p, yaw, 'hollis', **kw); hd = o['head']
    b.addM(hd @ T((0, .0, .2)) @ Sc((.44, .34, .14)), '#F2F2F4', mesh=RBOX)
    A._coat(b, o['root'], '#8A8480', long=True, collar='#6A6460')
    broom(b, o['r'], 0., .95)
    return o
def ottie(b, p, yaw, **kw):
    o = _person0(b, p, yaw, 'ottie', **kw); return o
def rock(b, p, s=1., rot=0.):
    b.addM(T(p) @ Rm(rotY(rot)) @ Rm(rotX(rot * .7)) @ Sc((s, s * .8, s * .9)), '#3A3230', mesh=RBOX, tex=.3)
    b.addM(T(p) @ Rm(rotY(rot)) @ Rm(rotX(rot * .7)) @ T((0, 0, s * .46)) @ Sc((s * .5, .04, .02)), LAVA, emis=.8)

# ------------------------------------------------------------------ the thing deep inside the volcano
def magma_beast(b, t, k_open=0., bow=0., lit=1.):
    """a huge basalt dragon head rising out of a lava lake in CAVE; eyes on the FRONT (cyan-white when open); bow 0..1 dips the head"""
    x, y, z = CAVE
    b.add((x, .1, z - 2), (30, .3, 24), LAVA, emis=.9, fog=.2)
    M = T((x, 4.4 - 1.8 * bow + .12 * math.sin(t * 1.3), z - 4.0)) @ Rm(rotX(.55 * bow)) @ Sc((2.8, 2.8, 2.8))
    body = '#2A2220'
    b.addM(M @ Sc((1.9, 1.4, 2.4)), body, mesh=RBOX, tex=.4)
    b.addM(M @ T((0, -.15, 1.65)) @ Sc((1.4, .8, 1.5)), body, mesh=RBOX, tex=.4)
    rg = np.random.default_rng(2)
    for k in range(14):                                                     # glowing cracks in the skin
        b.addM(M @ T((rg.uniform(-.9, .9), rg.uniform(-.5, .6), rg.uniform(-1, 1.2))) @ Rm(rotZ(rg.uniform(-1, 1))) @ Sc((.05, rg.uniform(.3, .7), 1.22 if k % 2 else .05)), LAVA2, emis=.9 * lit)
    b.addM(M @ T((0, -.62, 1.3)) @ Sc((1.25, .3, 1.8)), '#3A2A24', mesh=RBOX)
    hgt = .4 * max(k_open, .03)
    for sx in (-1, 1):
        b.addM(M @ T((sx * .52, .47, 1.2)) @ Sc((.55, hgt, .2)), '#DFFFFF' if k_open > .1 else LAVA, mesh=SPH, emis=1., fog=.05)
        if k_open > .3: b.addM(M @ T((sx * .52, .47, 1.31)) @ Sc((.1, hgt * .8, .03)), WIND, emis=1.)
        b.addM(M @ T((sx * .52, .47 + hgt / 2 + .05, 1.22)) @ Sc((.7, .1, .2)), '#141010', mesh=RBOX)
        b.addM(M @ T((sx * .52, .47 - hgt / 2 - .05, 1.22)) @ Sc((.7, .1, .2)), '#141010', mesh=RBOX)
        for kk in range(3): b.addM(M @ T((sx * (.55 + kk * .12), .85 + kk * .35, -.7 - kk * .45)) @ Rm(rotX(-.7)) @ Sc((.22 - kk * .05, .7, .22 - kk * .05)), '#4A3A34', mesh=CYL)
    for kk in range(5): b.addM(M @ T((0, .75 - kk * .05, -.2 - kk * .45)) @ Sc((.16, .45, .3)), '#3A2A24', mesh=SPH)
    return pt(M, (0, .47, 1.2))
