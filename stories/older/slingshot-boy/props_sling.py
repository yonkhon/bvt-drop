"""Slingshot Boy kit (25 Dec 2026): Glowroot, a wooden town in a forest of giant glowing trees at dusk, ringed by a log wall. Everyone touches
the Elder Tree at nineteen and gets a LIGHT BOW (cyan glowing stave; a raised bow fires a light arrow into the sky); an AIM pill floats over every
head. Jake got a slingshot: AIM 0, 'Pebble Boy', the crow chaser who sleeps outside the wall. Beyond the wall are the Dark Woods, where the
THORN GIANT walks out every hundred years. Rival Ronan Vale (AIM 99, golden bow). Mentor old Fen, the last crow chaser. Jake's power: ORANGE
burning stones (E8: a hot orange zero against a cool blue-teal world).
RE-SKINS props_sky (which re-skins props_volt + props_ice) at import, so the ICE + VOLT + SKY beats of zth.py play in the forest.
All characters are Roblox avatars (look dicts)."""
import math, numpy as np
import props_ice as PI
import props_volt as PV
import props_sky as PS
from props_volt import *          # noqa  (T, Rm, Sc, pt, char, B, CYL, SPH, RBOX, WEDGE, TEAR ...)
import props_ring as PRG
import props_rz as PR
import props_bot as PB
import adult as A
from PIL import Image, ImageDraw, ImageFont

ORG, ORG2, ORGD = '#FF6A10', '#FFB060', '#D84A00'      # Jake: burning orange stones
CYN, CYN2 = '#2EE6FF', '#C8FAFF'                       # everyone's light bows
GOLD, GOLD2 = '#FFC21A', '#FFF0A0'                     # Ronan's golden bow
MAG, MAG2 = '#FF2FD0', '#FFB0F0'                       # the Thorn Giant's eyes / heart
def _set(name, fn):
    for m in (PI, PV, PS): setattr(m, name, fn)
    globals()[name] = fn
PI.AUR, PI.AUR2 = ORG, ORG2; PV.FLM, PV.FLM2, PV.FLMR = ORG, ORG2, ORGD; PS.LIL, PS.LIL2, PS.LILD = ORG, ORG2, ORGD
PI.ICE, PI.ICE2, PI.ICED = CYN, CYN2, '#14A8C8'; PV.CY, PV.CY2 = CYN, CYN2; PS.GLD, PS.GLD2 = CYN, CYN2
PI.VIO, PI.VIO2 = GOLD, GOLD2; PV.LIM, PV.LIM2 = GOLD, GOLD2; PS.CRM, PS.CRM2 = GOLD, GOLD2
PI.ICEH, PI.TOPH, PI.ZEROH, PI.MAXH = (90, 235, 255), (255, 200, 40), (255, 60, 50), (255, 140, 40)
A.LOOKS.update({
 'viktor': dict(skin='#D89A6A', hair='#C8901A', hs='short', top='#F4F1EA', top2='#000000', tpat=None, pants='#1E2A44', ppat=None, sleeves='long', coat='#E8A800', shoe='#F4F1EA', sole='#1E2A44'),
 'sven': dict(skin='#C98F68', hair='#D8D8DC', hs='bald', top='#5E7A3A', top2='#000000', tpat=None, pants='#4A3A2A', ppat=None, sleeves='long', coat='#6B4A2E'),
})
for k_, (tp, pn) in dict(c1=('#E85A9A', '#2A3456'), c2=('#3FB4FF', '#25324E'), c3=('#8C7BFF', '#2E3A58'), c4=('#30D5C8', '#2E3A58'), c5=('#5ED3A0', '#2B3550'),
                         c6=('#2E7DD6', '#36395E'), c7=('#B07CFF', '#2A3456'), c8=('#7FD8FF', '#4A5478')).items():
    A.LOOKS[k_] = dict(A.LOOKS[k_], top=tp, pants=pn)
A.LOOKS['c2']['coat'] = '#2457D6'; A.LOOKS['c5'].update(tpat='stripes', top2='#E8FFF4'); A.LOOKS['c8']['coat'] = '#3A4FA0'
A.LOOKS['c1'].pop('coat', None); A.LOOKS['c3'].pop('coat', None)
_mix = PV._mix

# ------------------------------------------------------------------ AIM pills
FBL = PI.FBL
def _sling_icon(d, cx, cy, col, glow=False, broken=False):
    if glow: d.ellipse([cx - 52, cy - 70, cx + 52, cy + 62], fill=(255, 150, 40, 150))
    d.line([(cx, cy + 62), (cx, cy + 4)], fill=col + (255,), width=18)
    d.line([(cx, cy + 8), (cx - 32, cy - 52)], fill=col + (255,), width=16); d.line([(cx, cy + 8), (cx + 32, cy - 52)], fill=col + (255,), width=16)
    if broken: d.line([(cx - 32, cy - 52), (cx - 20, cy - 8)], fill=(60, 50, 50, 255), width=6); d.line([(cx + 32, cy - 52), (cx + 26, cy - 14)], fill=(60, 50, 50, 255), width=6)
    else: d.line([(cx - 32, cy - 52), (cx, cy - 22), (cx + 32, cy - 52)], fill=(60, 40, 30, 255), width=7)
def _bow_icon(d, cx, cy, col):
    d.arc([cx - 70, cy - 70, cx + 20, cy + 70], -70, 70, fill=col + (255,), width=14); d.line([(cx - 8, cy - 64), (cx - 8, cy + 64)], fill=(230, 240, 255, 255), width=4)
def _b_img(txt, col):
    f = ImageFont.truetype(FBL, 150); s = txt if txt == 'MAX' else f'AIM {txt}'; bb = f.getbbox(s, stroke_width=12); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    iw = 120; w, h = int(40 + iw + 24 + tw + 60), int(max(th, 150) + 70)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cy = h // 2; cx = 40 + 58
    d.rounded_rectangle([4, 4, w - 4, h - 4], h // 2 - 4, fill=(14, 22, 48, 230), outline=col + (255,), width=10)
    if txt == 'MAX': _sling_icon(d, cx, cy, (255, 140, 40), glow=True)
    elif txt == '0': _sling_icon(d, cx, cy, (150, 120, 100), broken=True)
    else: _bow_icon(d, cx + 20, cy, col)
    d.text((40 + iw + 24 - bb[0], cy - th / 2 - bb[1]), s, font=f, fill=col + (255,), stroke_width=12, stroke_fill=(8, 14, 36, 255))
    a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return np.clip(a, 0, 255).astype(np.uint8)
PI._b_img = _b_img; PI._BC.clear()

# ------------------------------------------------------------------ light bows
BROKE = PS.BROKE
def _arc(b, M, s, col, emis, th=.045, half=.62, bulge=.2, broken=0.):
    """a bow stave as 7 short segments along local z (half length), bulging toward local -y; returns the two tips"""
    n = 7; pts = []
    for i in range(n + 1):
        u = -1 + 2 * i / n; pts.append(np.array(pt(M, (0, -bulge * s * (1 - u * u), u * half * s)), np.float32))
    for i in range(n):
        if broken > .5 and i in (3,): continue
        a, c = pts[i], pts[i + 1]
        if broken > .5: c = a + (c - a) * .9; a = a + np.array([0, -.12 * s * abs(i - 3) / 3, 0], np.float32) * (i > 3 or i < 3)
        PV.seg(b, a, c, th * s, col, emis, .1)
    return pts[0], pts[-1]
def sword(b, hand, s=1., glow=.6, col=CYN, edge=CYN2, broken=0.):
    """a light bow held at its grip: a glowing stave (local z) with a bright string; with SWING and the arm up it fires a light arrow into the sky;
    broken = snapped in two halves hanging from the string"""
    broken = max(broken, BROKE[0]); M = hand @ T((0, -.08 * s, 0))
    b.addM(M @ Sc((.08 * s, .14 * s, .1 * s)), '#5A3A26', mesh=RBOX)
    t0, t1 = _arc(b, M, s, col, .35 + .35 * glow, broken=broken)
    if broken < .5: PV.seg(b, t0, t1, .012 * s, edge, .8, .05)
    tip = pt(M, (0, -.22 * s, 0))
    if PI.SWING[0] > 0 and tip[1] - pt(hand)[1] > -.02 and broken < .5:
        u = (PI.TIME[0] * 1.7 + tip[0] * .37 + tip[2] * .21) % 1.; q = (tip[0], tip[1] + .3 + 16 * u, tip[2])
        PV.seg(b, (q[0], q[1] - 1.2, q[2]), q, .05, col, .9 * (1 - u * .6), .05); b.add(q, (.12, .2, .12), edge, mesh=SPH, emis=1., fog=.05)
    return tuple(float(v) for v in tip)
_set('sword', sword)
def shards(b, p, t, t0, n=14, r=1.6, col=CYN):
    """a bow snapping: splinters + cyan light bits"""
    u = t - t0
    if not (0 <= u < 1.0): return
    rg = np.random.default_rng(int(t0 * 31) % 9999)
    for i in range(n):
        a = rg.uniform(0, 6.28); e = rg.uniform(-.2, 1.); v = r * (.4 + .6 * rg.random()) * (1 - math.exp(-u * 5)); s = (.05 + .08 * rg.random()) * (1 - u * .6)
        q = (p[0] + math.cos(a) * v, p[1] + e * v * .7 - 2.5 * u * u, p[2] + math.sin(a) * v)
        b.addM(T(q) @ Rm(rotY(i + u * 6)) @ Rm(rotX(i * .7 + u * 9)) @ Sc((s * .5, s * 2.4, s * .5)), col if i % 3 == 0 else '#6B4A2E', mesh=RBOX, emis=.8 if i % 3 == 0 else 0., fog=.1)
_set('shards', shards)
DUST = ('#A89878', '#8C7B62', '#5FAE6A')
def snow_burst(b, p, t, t0, k=1., n=20, r=2.0, rise=1.4, col=DUST):
    u = t - t0
    if u < 0 or u > 1.4: return
    rg = np.random.default_rng(int(t0 * 10) % 999)
    for i in range(n):
        a = rg.uniform(0, 2 * math.pi); e = rg.uniform(-.3, 1.); v = r * (.4 + .6 * rg.random()) * (1 - math.exp(-u * 4)); s = (.12 + .2 * rg.random()) * k * (1 + .8 * u) * max(0., 1 - u / 1.4)
        b.add((p[0] + math.cos(a) * v, p[1] + e * .3 + u * rise * rg.random(), p[2] + math.sin(a) * v), (s, s, s), col[i % 3], mesh=SPH, fog=.4)
_set('snow_burst', snow_burst)

# ------------------------------------------------------------------ the slingshot (Jake), burning stones, the giant fireball
def flame(b, p, h, t, w=None, seed=0):
    """a burning stone of size h: hot orange ball with a yellow heart and a short flickering fire tail (replaces the feather-wisp)"""
    if h <= .01: return
    r = (w or h * .45) * .55; ph = t * 9 + seed
    b.add((p[0], p[1] + r, p[2]), (r * 2, r * 2, r * 2), ORG, mesh=SPH, emis=.34, fog=.05)
    b.add((p[0], p[1] + r * 1.05, p[2] + r * .25), (r * 1.3, r * 1.3, r * 1.3), '#FFD24A', mesh=SPH, emis=.42, fog=.05)
    S1 = np.eye(4, dtype=np.float32); S1[0, 1] = .25 * math.sin(ph)
    b.addM(T((p[0], p[1] + r * 1.2, p[2])) @ Sc((r * 1.5, h * 1.1, r * 1.5)) @ S1, ORG2, mesh=PV.TEAR, emis=.36, fog=.05)
_set('flame', flame)
def _sling(b, M, s, col, emis, snap=0., pull=0., stone=True):
    """a slingshot in frame M (handle along +y): chunky handle, two fork arms, a dark band with a pouch (pull draws it back along -z)"""
    b.addM(M @ T((0, .12 * s, 0)) @ Sc((.075 * s, .26 * s, .075 * s)), col, mesh=CYL, emis=emis)
    tips = []
    for sx in (-1, 1):
        A_ = M @ T((0, .24 * s, 0)) @ Rm(rotZ(-sx * .5)); b.addM(A_ @ T((0, .1 * s, 0)) @ Sc((.065 * s, .22 * s, .065 * s)), col, mesh=CYL, emis=emis)
        tips.append(np.array(pt(A_, (0, .21 * s, 0)), np.float32))
    pc = np.array(pt(M, (0, .40 * s, -(.04 + .45 * pull) * s)), np.float32)
    if snap:
        for tp in tips: PV.seg(b, tp, tp + np.array([0, -.16 * s, .04 * s], np.float32), .018 * s, '#3A2622', 0., .1)
        return pc
    for tp in tips: PV.seg(b, tp, pc, .016 * s, '#3A2622', 0., .1)
    b.add(tuple(pc), (.09 * s, .05 * s, .07 * s), '#5A3A2A', mesh=RBOX)
    if stone: b.add(tuple(pc), (.075 * s,) * 3, '#8E8A82', mesh=SPH)
    return pc
def icicle(b, hand, glow=0., s=1., snap=0., drip=0.):
    """Jake's slingshot held up in his fist: saturated orange wood (E8), a dark band; glow 0..1 = burning orange with sparks; snap = the band
    snapped and the pebble drops out; drip = a pebble falling. Returns the pouch point."""
    t = PI.TIME[0]; s = s * 1.45 * PV.CS[0] * (1 + .2 * glow); h_ = pt(hand, (0, -.04, 0))
    M = T((h_[0], h_[1] - .06, h_[2])) @ Rm(rotZ(.10 * math.sin(t * 2.3)))
    col = _mix('#FF7A1A', '#FFB050', glow * .5)
    pc = _sling(b, M, s, col, .10 + .22 * glow, snap=min(1., snap))
    if glow > .05:
        flame(b, (pc[0], pc[1] - .05 * s, pc[2]), .16 * s * (1 + glow), t)
        for k in range(10):
            a = t * 2.5 + k * .63; v = (k * .29 + t * .8) % 1.; b.add((h_[0] + math.sin(a) * .28 * s, h_[1] + .1 + v * 1.0 * s, h_[2] + math.cos(a) * .28 * s), (.03 * s,) * 3, ORG if k % 2 else ORG2, mesh=SPH, emis=.8 * glow, fog=.1)
    if snap:
        u = (t * .9) % 1.; b.add((pc[0] + .05, pc[1] - 1.3 * u * u, pc[2] + .05), (.07 * s,) * 3, '#8E8A82', mesh=SPH)
    if drip > 0: b.add((h_[0] + .1, h_[1] + .4 * s - 1.2 * drip * drip, h_[2] + .05), (.06, .06, .06), '#8E8A82', mesh=SPH)
    return tuple(float(v) for v in pc)
_set('icicle', icicle)
def big_blade(b, base, yaw, pitch, L=60., w=4., k=1., t=0.):
    """the giant fireball: a column of fire grows k 0..1 out of his slingshot along the aim (pitch 0 = straight up), a fireball as big as a house
    at its head, sparks swirling"""
    if k <= .01: return None
    M = T(base) @ Rm(rotY(yaw)) @ Rm(rotX(pitch)); LL = L * k; W_ = w * min(1., .3 + k)
    b.addM(M @ Sc((W_ * .8, LL * .92, W_ * .8)), ORG, mesh=PV.TEAR, emis=.26, fog=.03)
    b.addM(M @ T((0, LL * .1, 0)) @ Sc((W_ * .42, LL * .8, W_ * .42)), '#FFC040', mesh=PV.TEAR, emis=.34, fog=.03)
    hd = pt(M, (0, LL, 0)); R_ = W_ * 1.6
    b.add(hd, (R_ * 2, R_ * 2, R_ * 2), ORG, mesh=SPH, emis=.32, fog=.03); b.add(hd, (R_ * 1.4, R_ * 1.4, R_ * 1.4), '#FFC040', mesh=SPH, emis=.4, fog=.03)
    b.add(hd, (R_ * .8, R_ * .8, R_ * .8), '#FFF0C0', mesh=SPH, emis=.45, fog=.03)
    rg = np.random.default_rng(7)
    for i in range(44):
        u = (rg.random() + t * .5) % 1.; a = rg.uniform(0, 6.28) + t * 2.5; r = (W_ * .6 + R_ * u) * (.6 + .5 * rg.random())
        q = pt(M, (math.cos(a) * r, LL * (.3 + .75 * u), math.sin(a) * r)); sz = .2 + .35 * rg.random()
        b.add(q, (sz, sz, sz), ORG2 if i % 3 else '#FFFFFF', mesh=SPH, emis=.5, fog=.05)
    return hd
_set('big_blade', big_blade)

# ------------------------------------------------------------------ the Elder Tree (plaza symbol)
def glacier_heart(b, t, lit=1., dark=0., crack=0., shards=0., glow=0., gift=0., **kw):
    x, y, z = PR.TW; gl = max(0., lit * (1 - .6 * dark))
    b.add((x, y + .45, z), (4.6, .9, 4.6), '#6B5440', mesh=CYL); b.add((x, y + .92, z), (4.0, .06, 4.0), CYN, mesh=CYL, emis=.3 * gl)
    b.add((x, y + 5.5, z), (1.7, 10, 1.7), '#5A4030', mesh=CYL); b.add((x, y + 1.6, z), (2.6, 1.6, 2.6), '#5A4030', mesh=CYL)
    for k in range(4):                                                                     # roots
        a = k * 1.57 + .4; b.addM(T((x + math.cos(a) * 1.3, y + 1.0, z + math.sin(a) * 1.3)) @ Rm(rotY(-a)) @ Rm(rotZ(.9)) @ Sc((.5, 1.6, .5)), '#5A4030', mesh=CYL)
    for k, (dx, dy, dz, r) in enumerate(((0, 11.5, 0, 4.2), (2.8, 10.2, 1.0, 3.0), (-2.9, 10.4, -.6, 3.1), (.6, 13.6, -1.2, 2.9), (-1.0, 9.8, 2.6, 2.6), (1.4, 9.9, -2.8, 2.6))):
        sw = .12 * math.sin(t * .8 + k)
        b.add((x + dx + sw, y + dy, z + dz), (r * 2, r * 1.6, r * 2), ('#1FB8C8', '#2E9CD6', '#26C9B0')[k % 3] if gl > .2 else '#3A5A60', mesh=SPH, emis=.22 * gl, fog=.1)
    for k in range(18):                                                                    # glowing motes falling from the canopy
        u = (t * .25 + k * .37) % 1.; a = k * 2.1; b.add((x + math.cos(a) * 3.4, y + 10 - 9 * u, z + math.sin(a) * 3.4), (.12, .12, .12), CYN2, mesh=SPH, emis=.9 * gl, fog=.1)
    if gl > .3 and not dark:
        u = (t * .8) % 1.; PS.ring(b, (x, y + 1.0, z), 1.5 + 4 * u, CYN, .07, .8 * (1 - u))
    if glow > .02:
        for k in range(3): PS.zap(b, (x, y + 4, z + .8), (x + (k - 1) * .7, y + 1.2, z + 2.2), t, .08 * glow, CYN, seed=k + 9)
_set('glacier_heart', glacier_heart)
def heart_top(): return (PR.TW[0], PR.TW[1] + 14, PR.TW[2])
PI.heart_top = heart_top; PS.heart_top = heart_top

# ------------------------------------------------------------------ the forest town (static)
PS.BR.MAP = {'#C0262E': '#2B5FA8', '#E8C25A': '#2EE6FF', '#9C6B43': '#7A5A40', '#6E4426': '#4A3424', '#C9925E': '#9A7A5A', '#7A5233': '#6A4A34', '#5A3A22': '#3E2A1C', '#A0703F': '#7A5A40', '#E8E2D4': '#8C96A8', '#D8D0C0': '#7E889C', '#D0C7B6': '#788296', '#CFC6B4': '#747E92', '#C9C0AE': '#6E788C', '#B9AE98': '#646E82'}
PS.WALLS = ('#9C6B48', '#8A5A3C', '#A8774F', '#7A4E34'); PS.ROOFS = ('#2F8F6A', '#3A6FB0', '#6A4FB0', '#2E9C9A')
GLOWC = ('#22C8E0', '#3AA0FF', '#2ED8B0', '#7A8CFF')
def gtree(st, x, z, h, r, i, fog=.9, glow=.26):
    """a giant glowing tree: dark trunk, three stacked glowing canopy balls"""
    st.add((x, h * .45, z), (r * .28, h * .9, r * .28), '#3E2C22', mesh=CYL, fog=fog)
    for k, (dy, sc) in enumerate(((.78, 1.0), (.95, .78), (1.08, .55))):
        st.add((x + .15 * r * (k - 1), h * dy, z), (r * 2 * sc, r * 1.5 * sc, r * 2 * sc), GLOWC[(i + k) % 4], mesh=SPH, emis=glow, fog=fog)
def forest_dress(st, c=(0, 0, -20), R0=70, R1=150, n=26, seed=3):
    rg = np.random.default_rng(seed)
    for k in range(int(n * 1.6)):
        a = rg.uniform(0, 6.28); R = rg.uniform(R0 * .7, R1); x, z = c[0] + math.sin(a) * R, c[2] + math.cos(a) * R
        if any(math.hypot(x - q[0], z - q[1]) < q[2] for q in PS.AVOID): continue
        gtree(st, x, z, rg.uniform(22, 44), rg.uniform(5, 9), k)
PS.sky_dress = forest_dress
def ice_town(seed=6, z0=-90, z1=50):
    st = B(); r = np.random.default_rng(9)
    st.add((0, -.5, -60), (60, 1, 700), '#4E6A44'); st.add((0, .01, -20), (9, .04, 140), '#8A7A62', pat='tiles', col2='#76684F')
    for s in (-1, 1):
        st.add((s * 6., .08, -20), (3., .16, 140), '#9C8C72', pat='tiles', col2='#86775F'); st.add((s * 4.55, .1, -20), (.14, .22, 140), CYN, emis=.25)
        st.add((s * 30, -.5, -20), (24, 1, 160), '#3E6A44')
    for x, z, d, h, i, f in PS.STREET: PS.house(st, x + (-f) * 3.2, z, 6.4, d, h, i, f)
    for k in range(30):
        s = 1 if k % 2 else -1; x = s * r.uniform(26, 50); z = 50 - k * 8.6; gtree(st, x, z, r.uniform(18, 30), r.uniform(4, 6.5), k, fog=1.)
    forest_dress(st, (0, 0, -20), 80, 170, 22, 5)
    return st
_set('ice_town', ice_town)
def glacier(b):
    """the city wall (north, behind the plaza): a log palisade with pointed tops and a cyan lantern band"""
    x, _, z = PS.GLACW
    for k in range(87): b.addM(T((x - 130 + k * 3, 5.5, z)) @ Sc((1.5, 11, 1.5)), '#6B4A30' if k % 2 else '#5E4028', mesh=CYL, fog=.5)
    for k in range(87): b.addM(T((x - 130 + k * 3, 11.6, z)) @ Sc((1.5, 1.4, 1.5)), '#7A5838', mesh=WEDGE, fog=.5)
    b.add((x, 9.0, z + 1.0), (260, .3, .1), CYN, emis=.35, fog=.4)
_set('glacier', glacier)
OUT = PI.LAKE; WH = PV.WH
OLAMPS = PS.OLAMPS
def outside(b):
    """OUTSIDE the wall: a mossy clearing between the log wall and the Dark Woods (dark purple-grey trees, a few glowing mushrooms)"""
    x, _, z = OUT
    b.add((x, -.05, z + 30), (140, .1, 70), '#3F5A3A', tex=.18, texres=3.); b.add((x, -.04, z - 16), (120, .1, 30), '#6A5A44')
    b.add((x, -.03, z + 20), (5, .06, 40), '#6E5E48')
    for s in (-1, 1):
        for k in range(20): b.addM(T((x + s * (3.9 + k * 1.5), WH / 2, z)) @ Sc((1.4, WH, 1.4)), '#6B4A30' if k % 2 else '#5E4028', mesh=CYL)
        for k in range(20): b.addM(T((x + s * (3.9 + k * 1.5), WH + .6, z)) @ Sc((1.4, 1.3, 1.4)), '#7A5838', mesh=WEDGE)
        b.add((x + s * 18, WH - 1.4, z + .8), (30, .22, .08), CYN, emis=.35, fog=.3)
        b.add((x + s * 3.0, WH / 2 + .2, z + .1), (1.2, WH + 1.6, 1.8), '#4A3424', mesh=RBOX)
    b.add((x, WH - .4, z + .1), (6.4, 1.6, 1.8), '#4A3424', mesh=RBOX)
    rg = np.random.default_rng(4)
    for k in range(16):                                                     # the glowing town's treetops behind the wall
        xx = x - 55 + k * 7.2; zz = z - rg.uniform(14, 34); gtree(b, xx, zz, rg.uniform(18, 30), rg.uniform(4, 6), k, fog=.6)
    for k in range(46):                                                     # the Dark Woods
        a = rg.uniform(-70, 70); zz = z + rg.uniform(30, 120)
        if abs(a) < 6 and zz < 60: continue
        h = rg.uniform(16, 32); r = rg.uniform(3, 6); b.add((x + a, h * .45, zz), (r * .3, h * .9, r * .3), '#2A2028', mesh=CYL, fog=.7)
        b.add((x + a, h * .8, zz), (r * 2, r * 1.6, r * 2), ('#3A3450', '#2E3A48', '#44385A')[k % 3], mesh=SPH, fog=.7)
    for k in range(26):                                                     # glowing mushrooms + rocks on the clearing
        a = rg.uniform(-30, 30); zz = z + rg.uniform(5, 28); s = rg.uniform(.3, .8)
        if abs(a) < 5: continue
        if k % 2: b.add((x + a, s * .3, zz), (s * 1.5, s, s * 1.2), '#4E4A48', mesh=SPH, fog=.8)
        else: b.add((x + a, s * .5, zz), (.15 * s, s, .15 * s), '#E8E0D0', mesh=CYL); b.add((x + a, s, zz), (s * 1.2, s * .5, s * 1.2), ('#2EE6FF', '#B07CFF')[k % 4 // 2], mesh=SPH, emis=.3)
_set('frozen_lake', outside); PV.outside = outside
def olamps(b, t, k=0.):
    """lanterns on posts along the path into the woods light up orange one after another (k 0..1); returns lights"""
    L = []
    for i, p in enumerate(OLAMPS):
        on = max(0., min(1., k * 7 - i // 2)); x, z = p[0], p[2]
        b.add((x, 1.2, z), (.14, 2.4, .14), '#4A3424', mesh=CYL); b.add((x, 2.45, z), (.42, .1, .42), '#3A2A1E', mesh=RBOX)
        b.add((x, 2.2, z), (.34, .42, .34), '#FFB050' if on > .1 else '#4A4458', mesh=RBOX, emis=.45 * on)
        if on > .1:
            flame(b, (x, 2.08, z), .22 * on, t, seed=i)
            if len(L) < 8: L.append(((x, 2.3, z), 7.5, (1.7 * on, .8 * on, .25 * on)))
    return L
_set('olamps', olamps)
def gate(b, k=0., bolt=0., t=0.):
    """the wooden portcullis: k 0 = shut, 1 = raised; bolt>0 = Ronan's golden light crackles across it"""
    x, _, z = OUT; y0 = 5.6 * k
    for i in range(7):
        xx = x - 2.1 + i * .7; b.add((xx, y0 + 3.0, z + .3), (.16, 6.0, .16), '#7A5838', mesh=CYL)
        b.add((xx, y0 + .1, z + .3), (.18, .5, .18), '#8A8A92', mesh=WEDGE)
    for j in range(4): b.add((x, y0 + .9 + j * 1.5, z + .3), (4.8, .14, .16), '#5E4028')
    if bolt > 0:
        for i in range(3): PS.zap(b, (x - 2.2, y0 + .8 + i * 1.8, z + .7), (x + 2.2, y0 + 1.0 + i * 1.7, z + .7), t, .10 * bolt, GOLD, seed=i)
_set('gate', gate)
def soup(b, p, t):
    """a little pile of red apples passed through the bars"""
    for k, (dx, dz) in enumerate(((-.12, 0), (.12, .02), (0, .14), (0, -.12))): b.add((p[0] + dx, p[1] + .08 + .1 * (k == 2), p[2] + dz), (.17, .16, .17), '#E23A2E', mesh=SPH)
_set('soup', soup)
_SG = {}
def sign_img(txt):
    """a carved wooden sign (dark wood board, cyan frame, cream letters)"""
    if txt not in _SG:
        im = Image.new('RGBA', (1080, 300), (92, 62, 40, 255)); d = ImageDraw.Draw(im); d.rounded_rectangle([14, 14, 1066, 286], 40, outline=(46, 230, 255, 255), width=16)
        f = ImageFont.truetype(FBL, 104); bb = f.getbbox(txt)
        while bb[2] - bb[0] > 960: f = ImageFont.truetype(FBL, f.size - 4); bb = f.getbbox(txt)
        d.text((540 - (bb[2] + bb[0]) / 2, 150 - (bb[3] + bb[1]) / 2), txt, font=f, fill=(255, 240, 210, 255)); _SG[txt] = np.array(im)
    return _SG[txt]
_set('sign_img', sign_img)
def sets_ice():
    st = ice_town(); sh = PS.BR(); h0, t0 = PRG.hall, PRG.town_ring; PRG.hall = PV._no_hall; PRG.town_ring = lambda b: None
    try: PRG.square(sh); PRG.vip_box(sh)
    finally: PRG.hall, PRG.town_ring = h0, t0
    st.extend(sh); r = np.random.default_rng(12)
    for k in range(9):                                                      # wooden tree-houses around the plaza
        for s in (-1, 1):
            p = PRG.qp(s * (24 + r.uniform(0, 3)), 0, -14 + k * 6.4); h = r.uniform(6, 11); w = 5.6
            st.add((p[0], h / 2, p[2]), (w, h, w), PS.WALLS[(k + (s > 0)) % 4], mesh=CYL, fog=.7); st.addM(T((p[0], h + 2.4, p[2])) @ Sc((w * 1.3, 5., w * 1.3)), PS.ROOFS[(k * 2 + (s > 0)) % 4], mesh=PV.TEAR, fog=.7)
            for j in range(int(h / 2.6)): st.add((p[0] - s * 2.82, 2 + j * 2.6, p[2]), (.05, 1., 1.4), '#7FE3FF', emis=.25, fog=.5)
    for k in range(9):
        p = PRG.qp(-34 + k * 8.5, 0, -34 - 4 * (k % 2))
        if abs(p[0]) < 9: continue
        gtree(st, p[0], p[2], r.uniform(20, 30), r.uniform(4.5, 6.5), k, fog=.7)
    forest_dress(st, PRG.qp(0, 0, 0), 70, 150, 20, 11)
    glacier(st); outside(st); return st
_set('sets_ice', sets_ice)
def _no_hall(b):
    """a carved wooden arch with a cyan band instead of the columned hall"""
    for sx in (-1, 1): b.add(PRG.qp(sx * 9, 4.5, -19), (2.4, 9, 2.4), '#5E4028', mesh=CYL)
    b.add(PRG.qp(0, 9.6, -19), (22, 1.6, 2.4), '#6B4A30', mesh=RBOX)
    b.add(PRG.qp(0, 9.6, -17.7), (18, .35, .1), CYN, emis=.35)
PV._no_hall = _no_hall

# ------------------------------------------------------------------ the THORN GIANT
BARK, BARK2, THN = '#6A5040', '#8A6A52', '#8A2E9C'
LEAF = ('#3FAE5A', '#2E8C6A', '#8A2E9C')
def titan(b, p, yaw, s=3.0, eye_k=1., arms=None, walk=0., lean=0., crumble=0., t=0., head=(0., 0.), mouth=None, bow=None, lit=None, belly=None, grow=None):
    """the Thorn Giant: a bark-brown giant (PB.mech body) bristling with purple thorns, magenta eyes on the FRONT of its face, a glowing magenta
    heart in its chest. crumble 0..1 = it blows apart into a storm of leaves and orange embers"""
    bw = PV.BOW[0] if bow is None else bow
    if crumble >= 1: return None
    if crumble > 0:
        rg = np.random.default_rng(5); top = 16 * s / 3
        for i in range(80):
            q = (p[0] + rg.uniform(-3, 3) * s / 3 * (1 + 2.5 * crumble), max(.3, top * rg.random() + 6 * crumble * rg.uniform(-.3, 1.) - 4 * crumble * crumble), p[2] + rg.uniform(-2, 2) * s / 3 * (1 + 2 * crumble))
            c = rg.uniform(.3, .8) * s / 3 * (1 - .5 * crumble)
            if i % 5 == 0: b.add(q, (c * .6, c * .6, c * .6), ORG2, mesh=SPH, emis=.8 * (1 - crumble), fog=.2)
            else: b.addM(T(q) @ Rm(rotY(i + crumble * 5)) @ Rm(rotX(i * .7 + crumble * 6)) @ Sc((c * 1.4, c * .12, c)), LEAF[i % 3] if i % 7 else BARK, mesh=RBOX, fog=.3)
        return None
    o = PB.mech(b, p, yaw, s, body=BARK, trim=BARK2, eye=MAG, eye_k=eye_k, arms=arms, walk=walk, lean=lean + .25 * bw, head=head, chest=MAG)
    for nm in ('shoulder_l', 'shoulder_r'):                                 # thorn crowns on its shoulders
        q = o[nm]
        for k in range(5):
            a = k * 1.26 + .3; b.addM(T((q[0], q[1] + .15 * s, q[2])) @ Rm(rotY(a + yaw)) @ Rm(rotZ(.7)) @ Sc((.22 * s, .9 * s, .22 * s)), THN, mesh=WEDGE, fog=.3)
    for k in range(8):                                                     # thorns on its back and hips
        a = k * .785; c = pt(o['root'], (math.cos(a) * .9, 2.0 + .35 * (k % 3), math.sin(a) * .5))
        b.addM(T(c) @ Rm(rotY(-a + yaw)) @ Rm(rotZ(1.2)) @ Sc((.18 * s, .7 * s, .18 * s)), THN, mesh=WEDGE, fog=.3)
    hb = .5 + .5 * math.sin(t * 5); ch = pt(o['root'], (0, 2.6, .55)); b.add(ch, (.5 * s, .5 * s, .3 * s), MAG, mesh=SPH, emis=(.35 + .25 * hb) * eye_k, fog=.1)
    o['mouth'] = o['eye']; o['belly'] = ch; o['top'] = pt(o['root'], (0, 5.2, 0))
    return o
_set('titan', titan)

# ------------------------------------------------------------------ cast
def viktor(b, p, yaw, sword_k=1., broken=0., **kw):
    """Ronan Vale (AIM 99): platinum hair, printed gold coat over white, white shoes, a huge golden light bow"""
    o = PI._person0(b, p, yaw, 'viktor', **PV._strip(kw))
    if sword_k > 0: o['sword'] = sword(b, o['r'], 1.4, .9, GOLD, GOLD2, broken)
    return o
_set('viktor', viktor)
def sven(b, p, yaw, chisel=True, **kw): return PI._person0(b, p, yaw, 'sven', **PV._strip(kw))
_set('sven', sven)
jake = PS.jake; emma = PS.emma
