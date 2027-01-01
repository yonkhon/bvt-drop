"""Fridge Boy kit (27 Dec 2026): Ironhaven, a steel scrapyard town of cranes and corrugated houses behind a riveted iron wall. Everyone touches
the IRON STAR at nineteen and gets a GIANT MAGNET (a blue horseshoe as long as an arm; raised it fires violet magnetic rings); a PULL pill floats over every head.
Jake got a tiny red fridge magnet: PULL 0, 'Fridge Boy', thrown out to sleep in the scrapyard outside the wall. Every hundred years the IRON TITAN wakes
under the scrapyard. Rival Rex Calder (PULL 99, printed yellow jacket, chrome-cyan magnet). Mentor old Gus, the scrapyard keeper by his yellow crane tower.
Jake's power (S5): his magnet can't lift a paperclip because it only pulls GIANT things; a red wave folds cars, trucks, a ship, then tears the Titan apart.
E8: a saturated red zero against a steel-blue / grey world with violet magnet rings; no red in the crowd.
A full re-skin copy of props_kazoo (-> props_sling -> props_sky -> props_volt -> props_ice). The film does sys.modules['props_kazoo'] = props_mag so the
KAZOO beats (buzz_sign, keeper_visit) use this module. All characters are Roblox avatars (look dicts)."""
import math, numpy as np
import props_ice as PI
import props_volt as PV
import props_sky as PS
import props_sling as PSL
from props_volt import *          # noqa
import props_ring as PRG
import props_rz as PR
import props_bot as PB
import adult as A
from PIL import Image, ImageDraw, ImageFont

PNK, PNK2, PNKD = '#FF1E1E', '#FFB0A8', '#B80A0A'      # Jake: the red fridge magnet + red pull (names kept for the beats)
SKY_, SKY2 = '#8A5CFF', '#D6C8FF'                      # everyone's magnet rings (violet)
GOLD, GOLD2 = '#22D8F0', '#C8F8FF'                     # Rex's chrome-cyan magnet
EYE_, EYE2 = '#9CFF2E', '#E2FFB0'                      # the Iron Titan's eyes / heart (toxic green)
SHELL, SHELL2 = '#4E66D8', '#DDE2EA'                   # everyone's magnet: blue body, silver tips
def _set(name, fn):
    for m in (PI, PV, PS, PSL): setattr(m, name, fn)
    globals()[name] = fn
PI.AUR, PI.AUR2 = PNK, PNK2; PV.FLM, PV.FLM2, PV.FLMR = PNK, PNK2, PNKD; PS.LIL, PS.LIL2, PS.LILD = PNK, PNK2, PNKD; PSL.ORG, PSL.ORG2 = PNK, PNK2
PI.ICE, PI.ICE2, PI.ICED = SKY_, SKY2, '#1E88C8'; PV.CY, PV.CY2 = SKY_, SKY2; PS.GLD, PS.GLD2 = SKY_, SKY2
PI.VIO, PI.VIO2 = GOLD, GOLD2; PV.LIM, PV.LIM2 = GOLD, GOLD2; PS.CRM, PS.CRM2 = GOLD, GOLD2; PSL.GOLD, PSL.GOLD2 = GOLD, GOLD2
PI.ICEH, PI.TOPH, PI.ZEROH, PI.MAXH = (175, 145, 255), (40, 220, 245), (255, 60, 50), (255, 215, 40)
ORG = PNK; ORG2 = PNK2
A.LOOKS.update({
 'viktor': dict(skin='#E8B48A', hair='#141418', hs='short', top='#1C1C24', top2='#000000', tpat=None, pants='#2A2A32', ppat=None, sleeves='long', coat='#F2C21A', shoe='#1A1A22', sole='#F2C21A'),
 'sven': dict(skin='#B87A55', hair='#D8D8DC', hs='short', top='#2E9CC8', top2='#000000', tpat='plaid', pants='#3A3F4A', ppat=None, sleeves='long', coat='#3A4A5A'),
})
for k_, (tp, pn) in dict(c1=('#F2C21A', '#25324E'), c2=('#2E7DD6', '#2A3040'), c3=('#7A5CD6', '#2E3A58'), c4=('#1FA8A0', '#2E3A58'), c5=('#F4F1EA', '#1E2A50'),
                         c6=('#3A9A4A', '#36395E'), c7=('#9ACD32', '#2A3456'), c8=('#7FD8FF', '#4A5478')).items():
    A.LOOKS[k_] = dict(A.LOOKS[k_], top=tp, pants=pn)
A.LOOKS['c2']['coat'] = '#F2C21A'; A.LOOKS['c5'].update(tpat='stripes', top2='#5A6FD8'); A.LOOKS['c8']['coat'] = '#1F3A6A'
A.LOOKS['c1'].pop('coat', None); A.LOOKS['c3'].pop('coat', None)
_mix = PV._mix

# ------------------------------------------------------------------ HORN pills
FBL = PI.FBL
def _kazoo_icon(d, cx, cy, col, glow=False, broken=False):
    """a horseshoe magnet icon (red, silver tips); broken = grey with a crack, glow = red halo + field lines"""
    if glow: d.ellipse([cx - 60, cy - 60, cx + 60, cy + 60], fill=(255, 40, 40, 140))
    d.arc([cx - 44, cy - 50, cx + 44, cy + 38], 0, 180, fill=col + (255,), width=26)
    for sx in (-1, 1):
        d.rectangle([cx + sx * 31 - 13, cy - 44, cx + sx * 31 + 13, cy - 6], fill=col + (255,)); d.rectangle([cx + sx * 31 - 13, cy - 58, cx + sx * 31 + 13, cy - 40], fill=(230, 234, 240, 255))
    if broken: d.line([(cx - 30, cy - 34), (cx + 30, cy + 34)], fill=(40, 30, 40, 255), width=7)
    elif glow:
        for k in range(3): d.arc([cx - 20 - k * 14, cy - 92 - k * 10, cx + 20 + k * 14, cy - 40], 180, 360, fill=(255, 255, 255, 255), width=5)
def _horn_icon(d, cx, cy, col):
    d.arc([cx - 50, cy - 54, cx + 50, cy + 44], 0, 180, fill=col + (255,), width=28)
    for sx in (-1, 1): d.rectangle([cx + sx * 36 - 14, cy - 50, cx + sx * 36 + 14, cy - 2], fill=col + (255,)); d.rectangle([cx + sx * 36 - 14, cy - 64, cx + sx * 36 + 14, cy - 46], fill=(235, 240, 248, 255))
def _b_img(txt, col):
    f = ImageFont.truetype(FBL, 150); s = txt if txt == 'MAX' else f'PULL {txt}'; bb = f.getbbox(s, stroke_width=12); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    iw = 130; w, h = int(40 + iw + 24 + tw + 60), int(max(th, 150) + 70)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cy = h // 2; cx = 40 + 62
    d.rounded_rectangle([4, 4, w - 4, h - 4], h // 2 - 4, fill=(16, 18, 30, 230), outline=col + (255,), width=10)
    if txt == 'MAX': _kazoo_icon(d, cx, cy, (255, 40, 40), glow=True)
    elif txt == '0': _kazoo_icon(d, cx, cy, (200, 90, 90), broken=True)
    else: _horn_icon(d, cx, cy, col)
    d.text((40 + iw + 24 - bb[0], cy - th / 2 - bb[1]), s, font=f, fill=col + (255,), stroke_width=12, stroke_fill=(6, 18, 26, 255))
    a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return np.clip(a, 0, 255).astype(np.uint8)
PI._b_img = _b_img; PI._BC.clear()

# ------------------------------------------------------------------ sound rings
def lring(b, M, y, r, col, th=.05, emis=.85, n=None, fog=.1):
    """a ring of small boxes in the local x-z plane at local height y of frame M"""
    n = n or max(10, int(r * 9))
    for i in range(n):
        a = i / n * 2 * math.pi
        b.addM(M @ T((math.cos(a) * r, y, math.sin(a) * r)) @ Rm(rotY(-a)) @ Sc((th, th, r * 2 * math.pi / n * 1.05)), col, emis=emis, fog=fog)
def _frame_to(a, c):
    """matrix at a whose local +y points to c"""
    a = np.array(a, np.float32); c = np.array(c, np.float32); d = c - a; L = float(np.linalg.norm(d)) or 1.
    yv = d / L; xv = np.cross(yv, [0, 0, 1.]); n_ = np.linalg.norm(xv); xv = xv / n_ if n_ > 1e-3 else np.array([1., 0, 0], np.float32); zv = np.cross(xv, yv)
    M = np.eye(4, dtype=np.float32); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = xv, yv, zv, a; return M, L
def zap(b, a, c, t, w=.12, col=GOLD, core='#FFFFFF', n=7, amp=.35, forks=2, seed=0):
    """a sound blast a -> c: a thin bright core with rings rolling along it"""
    M, L = _frame_to(a, c)
    if L < .05: return
    PV.seg(b, a, c, w * .45, core, .9, .05)
    k = max(3, int(L / 1.4))
    for i in range(k):
        u = (i / k + t * 1.6 + seed * .13) % 1.; lring(b, M, L * u, w * (2.0 + 2.5 * u), col, th=w * .35, emis=.9, n=12)
_set('zap', zap)

# ------------------------------------------------------------------ war horns
BROKE = PS.BROKE
def _horn(b, M, s, col, rim, emis, broken=0.):
    """a GIANT horseshoe magnet in frame M: the bend in the fist at the origin, the two prongs along local -y with silver tips; returns the gap centre
    (kept the old name so sword() and the beats work unchanged). broken = one prong snapped off and bent"""
    if col == '#FFD040': col, rim = GOLD, '#F4FCFF'
    w, L, th = .19 * s, .62 * s, .11 * s
    b.addM(M @ T((0, -.02 * s, 0)) @ Sc((w * 2 + th, th, th * 1.1)), col, mesh=RBOX, emis=emis)
    for sx in (-1, 1):
        if broken > .5 and sx > 0:
            b.addM(M @ T((sx * w, -.16 * s, 0)) @ Rm(rotZ(.7)) @ Sc((th, .22 * s, th * 1.1)), col, mesh=RBOX, emis=emis); continue
        b.addM(M @ T((sx * w, -(L - .14 * s) / 2 - .02 * s, 0)) @ Sc((th, L - .14 * s, th * 1.1)), col, mesh=RBOX, emis=emis)
        b.addM(M @ T((sx * w, -L + .05 * s, 0)) @ Sc((th * 1.04, .16 * s, th * 1.14)), rim, mesh=RBOX, emis=emis * .5 + .05)
    return pt(M, (0, -L + .02 * s, 0))
def sword(b, hand, s=1., glow=.6, col=SKY_, edge=SKY2, broken=0.):
    """a war horn held in the fist (bell along the arm); raised + SWING = it blasts rings into the sky; broken = cracked off"""
    broken = max(broken, BROKE[0]); M = hand @ T((0, .02 * s, 0))
    shell = '#FFD040' if col == GOLD else SHELL; rim = '#C8901A' if col == GOLD else SHELL2
    tip = _horn(b, M, s * 1.3, shell, rim, .1 + .15 * glow * (col == GOLD), broken)
    if PI.SWING[0] > 0 and tip[1] - pt(hand)[1] > -.02 and broken < .5:
        for j in range(3):
            u = (PI.TIME[0] * 1.6 + j / 3 + tip[0] * .37 + tip[2] * .21) % 1.
            c = (tip[0], tip[1] + .15 + 4.0 * u, tip[2]); PS.ring(b, c, .18 + .6 * u, col, .045, .9 * (1 - u * .7))
    return tuple(float(v) for v in tip)
_set('sword', sword)
def shards(b, p, t, t0, n=14, r=1.6, col=SKY_):
    """a horn cracking: shell bits + blue sound sparks"""
    u = t - t0
    if not (0 <= u < 1.0): return
    rg = np.random.default_rng(int(t0 * 31) % 9999)
    for i in range(n):
        a = rg.uniform(0, 6.28); e = rg.uniform(-.2, 1.); v = r * (.4 + .6 * rg.random()) * (1 - math.exp(-u * 5)); s = (.06 + .08 * rg.random()) * (1 - u * .6)
        q = (p[0] + math.cos(a) * v, p[1] + e * v * .7 - 2.5 * u * u, p[2] + math.sin(a) * v)
        b.addM(T(q) @ Rm(rotY(i + u * 6)) @ Rm(rotX(i * .7 + u * 9)) @ Sc((s * 1.6, s * .5, s * 1.2)), col if i % 3 == 0 else SHELL, mesh=RBOX, emis=.8 if i % 3 == 0 else 0., fog=.1)
_set('shards', shards)
SPRAY = ('#C8CAD2', '#8A8E98', '#FFB040')
def snow_burst(b, p, t, t0, k=1., n=20, r=2.0, rise=1.4, col=SPRAY):
    u = t - t0
    if u < 0 or u > 1.4: return
    rg = np.random.default_rng(int(t0 * 10) % 999)
    for i in range(n):
        a = rg.uniform(0, 2 * math.pi); e = rg.uniform(-.3, 1.); v = r * (.4 + .6 * rg.random()) * (1 - math.exp(-u * 4)); s = (.12 + .2 * rg.random()) * k * (1 + .8 * u) * max(0., 1 - u / 1.4)
        b.add((p[0] + math.cos(a) * v, p[1] + e * .3 + u * rise * rg.random(), p[2] + math.sin(a) * v), (s, s, s), col[i % 3], mesh=SPH, fog=.4)
_set('snow_burst', snow_burst)

# ------------------------------------------------------------------ the kazoo (Jake), pink buzz, the giant sound wave
def flame(b, p, h, t, w=None, seed=0):
    """a pink buzz of size h: a glowing pink core with two wobbling rings around it (replaces the burning stone)"""
    if h <= .01: return
    r = (w or h * .45) * .55; ph = t * 14 + seed
    b.add((p[0], p[1] + r, p[2]), (r * 1.6, r * 1.6, r * 1.6), PNK, mesh=SPH, emis=.4, fog=.05)
    b.add((p[0], p[1] + r, p[2]), (r * .8, r * .8, r * .8), '#FFE4DC', mesh=SPH, emis=.6, fog=.05)
    for j in range(2):
        u = (t * 2.2 + j * .5 + seed * .17) % 1.; M = T((p[0], p[1] + r, p[2])) @ Rm(rotX(.4 * math.sin(ph + j))) @ Rm(rotZ(.4 * math.cos(ph * .7 + j)))
        lring(b, M, 0., r * (1.0 + 1.4 * u), PNK2, th=.035 + .02 * r, emis=.9 * (1 - u * .6), n=14)
_set('flame', flame)
def _kazoo(b, M, s, col, emis):
    """Jake's small RED horseshoe magnet along local +y: the bend at the origin, prongs up, silver tips (E8: saturated red in a steel-blue town)"""
    w, L, th = .085 * s, .3 * s, .06 * s
    b.addM(M @ T((0, .02 * s, 0)) @ Sc((w * 2 + th, th, th * 1.1)), col, mesh=RBOX, emis=emis)
    for sx in (-1, 1):
        b.addM(M @ T((sx * w, .02 * s + (L - .07 * s) / 2, 0)) @ Sc((th, L - .07 * s, th * 1.1)), col, mesh=RBOX, emis=emis)
        b.addM(M @ T((sx * w, L - .015 * s, 0)) @ Sc((th * 1.05, .075 * s, th * 1.15)), '#EEF2F8', mesh=RBOX, emis=.1 + emis * .5)
    return np.array(pt(M, (0, L + .02 * s, 0)), np.float32)
def icicle(b, hand, glow=0., s=1., snap=0., drip=0.):
    """Jake's hot-pink kazoo held up in his fist (E8: saturated pink in a jade-green world). glow 0..1 = it glows and buzzes pink rings;
    snap = a sad grey fizzle puff out of the top; drip = a tiny grey note falling. Returns the open end."""
    t = PI.TIME[0]; s = s * 1.7 * PV.CS[0] * (1 + .15 * glow); h_ = pt(hand, (0, -.04, 0))
    M = T((h_[0], h_[1] - .14, h_[2])) @ Rm(rotZ(.55 + .08 * math.sin(t * 2.3)))
    col = _mix(PNK, '#FF5A3A', glow * .5)
    top = _kazoo(b, M, s, col, .12 + .25 * glow); top_y = .36 * s
    if glow > .05:
        for j in range(3):
            u = (t * 2.4 + j / 3) % 1.; lring(b, M @ T((0, top_y, 0)), .05 + .5 * u * s, (.06 + .16 * u) * s * (1 + .5 * glow), PNK2, th=.022 * s, emis=.9 * glow * (1 - u * .5), n=14)
        for k in range(8):
            a = t * 2.5 + k * .78; v = (k * .29 + t * .8) % 1.; b.add((h_[0] + math.sin(a) * .3 * s, h_[1] + .1 + v * 1.0 * s, h_[2] + math.cos(a) * .3 * s), (.03 * s,) * 3, PNK if k % 2 else PNK2, mesh=SPH, emis=.8 * glow, fog=.1)
    if snap:
        u = (t * 1.1) % 1.; q = (top[0] - .1, top[1] + .1 + .45 * u, top[2]); g = (.1 + .16 * u) * s
        b.add(q, (g, g, g), '#A8A0A8', mesh=SPH, fog=.1); b.add((q[0] + .07 * s, q[1] - .05, q[2]), (g * .7,) * 3, '#BDB6BD', mesh=SPH, fog=.1)
    if drip > 0: b.add((top[0] + .1, top[1] + .2 * s - 1.2 * drip * drip, top[2] + .05), (.06, .09, .06), '#9A94A0', mesh=SPH)
    return tuple(float(v) for v in top)
_set('icicle', icicle)
def big_blade(b, base, yaw, pitch, L=60., w=4., k=1., t=0.):
    """the giant pink sound wave: a cone of pink rings grows k 0..1 out of his kazoo along the aim (pitch 0 = up), a pink shock dome at its head"""
    if k <= .01: return None
    M = T(base) @ Rm(rotY(yaw)) @ Rm(rotX(pitch)); LL = L * k; W_ = w * min(1., .3 + k)
    b.addM(M @ Sc((W_ * .35, LL * .98, W_ * .35)), PNK, mesh=PV.TEAR, emis=.3, fog=.03)
    b.addM(M @ T((0, LL * .05, 0)) @ Sc((W_ * .14, LL * .9, W_ * .14)), '#FFE4DC', mesh=PV.TEAR, emis=.5, fog=.03)
    n = 9
    for i in range(n):
        u = (i / n + t * 1.3) % 1.; y = LL * u; r = W_ * (.25 + 1.05 * u)
        lring(b, M, y, r, PNK if i % 2 else PNK2, th=.10 + .25 * u, emis=.85, n=int(16 + 14 * u), fog=.03)
    hd = pt(M, (0, LL, 0)); R_ = W_ * .8
    b.add(hd, (R_ * 2, R_ * 1.3, R_ * 2), PNK, mesh=SPH, emis=.3, fog=.03)
    rg = np.random.default_rng(7)
    for i in range(30):
        u = (rg.random() + t * .5) % 1.; a = rg.uniform(0, 6.28) + t * 2.5; r = (W_ * .5 + R_ * u) * (.6 + .5 * rg.random())
        q = pt(M, (math.cos(a) * r, LL * (.3 + .75 * u), math.sin(a) * r)); sz = .2 + .3 * rg.random()
        b.add(q, (sz, sz, sz), PNK2 if i % 3 else '#FFFFFF', mesh=SPH, emis=.5, fog=.05)
    return hd
_set('big_blade', big_blade)

# ------------------------------------------------------------------ the Great Shell (plaza symbol)
def glacier_heart(b, t, lit=1., dark=0., crack=0., shards=0., glow=0., gift=0., **kw):
    """the IRON STAR: a black-iron meteor with violet glowing cracks hovering over a steel pedestal, violet rings rolling off it"""
    x, y, z = PR.TW; gl = max(0., lit * (1 - .6 * dark)); bob = .25 * math.sin(t * 1.3)
    b.add((x, y + .45, z), (4.8, .9, 4.8), '#3E4450', mesh=CYL); b.add((x, y + .92, z), (4.2, .06, 4.2), SKY_, mesh=CYL, emis=.3 * gl)
    b.add((x, y + 1.6, z), (1.6, 1.4, 1.6), '#4A505C', mesh=CYL); b.add((x, y + 2.35, z), (2.4, .2, 2.4), '#2A2E38', mesh=CYL)
    c = (x, y + 5.0 + bob, z); b.add(c, (4.0, 3.7, 4.0), '#2E2A30', mesh=SPH, fog=.1, tex=.25)
    rg = np.random.default_rng(3)
    for k in range(14):                                                     # iron lumps + spikes
        a = rg.uniform(0, 6.28); e = rg.uniform(-1.1, 1.1); d_ = (math.cos(a) * math.cos(e), math.sin(e), math.sin(a) * math.cos(e))
        q = (c[0] + d_[0] * 1.8, c[1] + d_[1] * 1.7, c[2] + d_[2] * 1.8)
        if k % 2: b.add(q, (1.1, .9, 1.1), '#3A3438', mesh=SPH, fog=.1)
        else: M_, L_ = _frame_to(q, (c[0] + d_[0] * 3.0, c[1] + d_[1] * 2.8, c[2] + d_[2] * 3.0)); b.addM(M_ @ T((0, L_ * .4, 0)) @ Sc((.55, L_ * .9, .55)), '#4A4248', mesh=WEDGE, fog=.1)
    for k in range(5):                                                      # glowing violet cracks on the front
        a = -.9 + k * .45; b.addM(T((c[0] + math.sin(a) * 1.55, c[1] + .5 - .25 * k, c[2] + math.cos(a) * 1.55)) @ Rm(rotY(a)) @ Rm(rotZ(.6 * (k % 2 * 2 - 1))) @ Sc((.08, 1.1, .05)), SKY2, emis=.9 * gl, fog=.05)
    for k in range(14):
        u = (t * .3 + k * .37) % 1.; a = k * 2.1; b.add((x + math.cos(a) * 3.2, y + 1.4 + 8 * u, z + math.sin(a) * 3.2), (.1, .1, .1), SKY2, mesh=SPH, emis=.9 * gl, fog=.1)
    if gl > .3 and not dark:
        u = (t * .8) % 1.; PS.ring(b, (x, y + 1.0, z), 1.6 + 4 * u, SKY_, .07, .8 * (1 - u))
    if glow > .02:
        for k in range(3): zap(b, (x, y + 4, z + 1.6), (x + (k - 1) * .7, y + 1.2, z + 2.4), t, .08 * glow, SKY_, seed=k + 9)
_set('glacier_heart', glacier_heart)
def heart_top(): return (PR.TW[0], PR.TW[1] + 8.5, PR.TW[2])
PI.heart_top = heart_top; PS.heart_top = heart_top; PSL.heart_top = heart_top

# ------------------------------------------------------------------ the harbour town (static)
PS.BR.MAP = {'#C0262E': '#3A4A6A', '#E8C25A': '#8A5CFF', '#9C6B43': '#5E646E', '#6E4426': '#3E424C', '#C9925E': '#7E8490', '#7A5233': '#4E545E', '#5A3A22': '#363A44',
             '#A0703F': '#5E646E', '#E8E2D4': '#7A808C', '#D8D0C0': '#727884', '#D0C7B6': '#6C727E', '#CFC6B4': '#686E7A', '#C9C0AE': '#646A76', '#B9AE98': '#5C626E'}
PS.WALLS = ('#5E86B0', '#F2C21A', '#4E9A96', '#8A96A8'); PS.ROOFS = ('#2E3A4A', '#3A4A5E', '#24343E', '#4A5060')
SEA, SEA2 = '#44464E', '#6A5CB8'
def boat(st, x, z, yaw, s=1., i=0, fog=.8):
    """a yellow scrapyard crane (tower + boom + hook) instead of a fishing boat"""
    M = T((x, 0, z)) @ Rm(rotY(yaw)) @ Sc((s, s, s)); c = ('#F2C21A', '#E8B010', '#F2C21A', '#5E86B0')[i % 4]
    st.addM(M @ T((0, .4, 0)) @ Sc((3.0, .8, 3.0)), '#3A3E48', fog=fog)
    st.addM(M @ T((0, 6.5, 0)) @ Sc((.9, 12., .9)), c, fog=fog)
    st.addM(M @ T((0, 12.6, -2.5)) @ Sc((.7, .7, 11.)), c, fog=fog)
    st.addM(M @ T((0, 10.5, -7.6)) @ Sc((.06, 4., .06)), '#2A2A2E', fog=fog); st.addM(M @ T((0, 8.4, -7.6)) @ Sc((1.2, .5, 1.2)), '#3A3E48', fog=fog)
def rock(st, x, z, r, fog=.8, col='#2E3438'):
    """a heap of rusty scrap (was a black rock)"""
    st.add((x, r * .25, z), (r * 2, r, r * 1.6), {'#2E3438': '#5A4438', '#3A4A44': '#6A5040', '#2A3034': '#4E3E36', '#363E40': '#5E4A3E', '#24343A': '#46404A'}.get(col, col), mesh=SPH, fog=fog, tex=.2)
    if r > .9:
        for k in range(3): st.addM(T((x + (k - 1) * r * .5, r * .55, z + (k % 2 - .5) * r * .4)) @ Rm(rotY(k * 1.3 + x)) @ Rm(rotZ(.3 * (k - 1))) @ Sc((r * .5, r * .22, r * .35)), ('#7A8290', '#8A5A3A', '#5E6E8A')[k], mesh=RBOX, fog=fog)
def sea_dress(st, c=(0, 0, -20), R0=70, R1=150, n=26, seed=3):
    """open jade sea around the town, rock islets and fishing boats"""
    st.add((c[0], -.35, c[2]), (900, .2, 900), SEA, emis=.05, tex=.12, texres=6.)
    rg = np.random.default_rng(seed)
    for k in range(n):
        a = rg.uniform(0, 6.28); R = rg.uniform(R0, R1); x, z = c[0] + math.sin(a) * R, c[2] + math.cos(a) * R
        if any(math.hypot(x - q[0], z - q[1]) < q[2] for q in PS.AVOID): continue
        if k % 3: rock(st, x, z, rg.uniform(3, 9), col=('#2E3438', '#3A4A44')[k % 2])
        else: boat(st, x, z, rg.uniform(0, 6.28), rg.uniform(1., 1.6), k)
PS.sky_dress = sea_dress
def ice_town(seed=6, z0=-90, z1=50):
    st = B(); r = np.random.default_rng(9)
    st.add((0, -.5, -60), (64, 1, 700), '#56706A'); st.add((0, .01, -20), (9, .04, 140), '#6E7E78', pat='tiles', col2='#5E6E68')
    for s in (-1, 1):
        st.add((s * 6., .08, -20), (3., .16, 140), '#8A9A92', pat='tiles', col2='#76867E'); st.add((s * 4.55, .1, -20), (.14, .22, 140), SKY_, emis=.25)
    for x, z, d, h, i, f in PS.STREET: PS.house(st, x + (-f) * 3.2, z, 6.4, d, h, i, f)
    for k in range(16):
        s = 1 if k % 2 else -1; boat(st, s * r.uniform(36, 48), 50 - k * 15, r.uniform(-.4, .4), 1.2, k, fog=1.)
    sea_dress(st, (0, 0, -20), 80, 170, 22, 5)
    return st
_set('ice_town', ice_town)
def glacier(b):
    """the iron wall (north, behind the plaza): riveted steel plates, yellow-black hazard band, a violet light strip"""
    x, _, z = PS.GLACW
    b.add((x, 6., z), (262, 12, 3.), '#5A6270', fog=.5, tex=.15, texres=4.)
    for k in range(44): b.add((x - 130 + k * 6, 12.8, z), (3.4, 1.6, 3.), '#4A505C', fog=.5)
    for k in range(66): b.add((x - 130 + k * 4, 11.3, z + 1.55), (2., .7, .1), '#F2C21A' if k % 2 else '#22242A', fog=.5)
    b.add((x, 9.0, z + 1.6), (262, .3, .1), SKY_, emis=.35, fog=.4)
_set('glacier', glacier)
OUT = PI.LAKE; WH = PV.WH
OLAMPS = PS.OLAMPS
LIGHTHOUSE = (OUT[0] - 13., 0., OUT[2] + 16.)
def lighthouse(b, p=LIGHTHOUSE, lit=1.):
    """Gus's yellow-and-black crane tower with a warm lamp on top (was the lighthouse)"""
    x, _, z = p
    for k in range(6): b.add((x, 1.2 + k * 2.4, z), (2.6, 2.4, 2.6), '#F2C21A' if k % 2 == 0 else '#26282E')
    b.add((x, 15.2, z), (3.0, 1.4, 3.0), '#3A3E48'); b.add((x, 15.2, z + 1.55), (1.6, .8, .1), '#FFE08A', emis=.5 * lit)
    b.add((x, 16.3, z - 3.0), (.7, .7, 9.0), '#F2C21A')
def outside(b):
    """OUTSIDE the sea wall: a strip of dark sand and black rocks between the wall and the open jade sea, Pearl's red-and-white lighthouse"""
    x, _, z = OUT
    b.add((x, -.05, z + 12), (140, .1, 26), '#5A5048', tex=.18, texres=3.); b.add((x, -.04, z - 16), (120, .1, 30), '#585E68')
    b.add((x, -.25, z + 70), (300, .2, 90), SEA, emis=.06, tex=.12, texres=6.)
    for k in range(9): b.add((x - 60 + k * 15, -.08, z + 25.5 + (k % 2)), (14, .06, 1.4), '#F2C21A', emis=.08)
    for s in (-1, 1):
        b.add((x + s * 33.9, WH / 2, z), (60, WH, 3.), '#5A6270', tex=.15, texres=4.)
        for k in range(10): b.add((x + s * (6 + k * 6), WH + .8, z), (3.4, 1.6, 3.), '#4A505C')
        b.add((x + s * 18, WH - 1.4, z + 1.6), (30, .22, .08), SKY_, emis=.35, fog=.3)
        b.add((x + s * 3.0, WH / 2 + .2, z + .1), (1.4, WH + 1.6, 2.6), '#3A3E48', mesh=RBOX)
    b.add((x, WH - .4, z + .1), (6.4, 1.6, 2.6), '#3A3E48', mesh=RBOX)
    rg = np.random.default_rng(4)
    for k in range(12):                                                     # the town's roofs behind the wall
        xx = x - 50 + k * 9; zz = z - rg.uniform(10, 26); h = rg.uniform(9, 15)
        b.add((xx, h / 2, zz), (6, h, 6), PS.WALLS[k % 4], fog=.6); b.addM(T((xx, h + 1, zz)) @ Sc((6.4, 2, 6.4)), PS.ROOFS[k % 4], mesh=WEDGE, fog=.6)
    for k in range(34):                                                     # black rocks and tide pools
        a = rg.uniform(-40, 40); zz = z + rg.uniform(4, 30); s = rg.uniform(.5, 2.4)
        if abs(a) < 5 and zz < z + 22: continue
        if -13 < a < 1 and zz < z + 16: continue
        if math.hypot(x + a - LIGHTHOUSE[0], zz - LIGHTHOUSE[2]) < 3: continue
        rock(b, x + a, zz, s, fog=.6, col=('#2A3034', '#363E40', '#24343A')[k % 3])
        if k % 5 == 0: b.add((x + a + s * 1.6, -.02, zz), (s * 1.4, .05, s * 1.2), SEA2, mesh=CYL, emis=.15)
    lighthouse(b)
_set('frozen_lake', outside); PV.outside = outside
def gate(b, k=0., bolt=0., t=0.):
    """the iron sea gate: k 0 = shut, 1 = raised; bolt>0 = Brock's golden sound blast slams into it"""
    x, _, z = OUT; y0 = 5.6 * k
    for i in range(7):
        xx = x - 2.1 + i * .7; b.add((xx, y0 + 3.0, z + .3), (.16, 6.0, .16), '#3A4448', mesh=CYL)
        b.add((xx, y0 + .1, z + .3), (.18, .5, .18), '#8A8A92', mesh=WEDGE)
    for j in range(4): b.add((x, y0 + .9 + j * 1.5, z + .3), (4.8, .14, .16), '#2A3236')
    if bolt > 0:
        for i in range(2): PS.ring(b, (x, y0 + 2.5, z + .9 + i * .5), 1.6 + 1.6 * ((t * 3 + i * .5) % 1.), GOLD, .08, .9)
_set('gate', gate)
def city_glow(b, k=1.): b.add((OUT[0], 2.8, OUT[2] - 9.), (6., 5.6, .1), '#F2E2B0', emis=.12 * k, fog=0.)
_set('city_glow', city_glow)
def soup(b, p, t):
    for k, (dx, dz) in enumerate(((-.12, 0), (.12, .02), (0, .14))): b.add((p[0] + dx, p[1] + .08 + .1 * (k == 2), p[2] + dz), (.17, .16, .17), '#E8B030', mesh=SPH)
_set('soup', soup)
_SG = {}
def sign_img(txt):
    """a painted harbour sign (navy board, sky-blue frame, yellow letters)"""
    if txt not in _SG:
        im = Image.new('RGBA', (1080, 300), (30, 32, 42, 255)); d = ImageDraw.Draw(im); d.rounded_rectangle([14, 14, 1066, 286], 40, outline=(242, 194, 26, 255), width=16)
        f = ImageFont.truetype(FBL, 104); bb = f.getbbox(txt)
        while bb[2] - bb[0] > 960: f = ImageFont.truetype(FBL, f.size - 4); bb = f.getbbox(txt)
        d.text((540 - (bb[2] + bb[0]) / 2, 150 - (bb[3] + bb[1]) / 2), txt, font=f, fill=(255, 255, 255, 255)); _SG[txt] = np.array(im)
    return _SG[txt]
_set('sign_img', sign_img)
def sets_ice():
    st = ice_town(); sh = PS.BR(); h0, t0 = PRG.hall, PRG.town_ring; PRG.hall = PV._no_hall; PRG.town_ring = lambda b: None
    try: PRG.square(sh); PRG.vip_box(sh)
    finally: PRG.hall, PRG.town_ring = h0, t0
    st.extend(sh); r = np.random.default_rng(12)
    for k in range(9):                                                      # colourful harbour houses around the plaza
        for s in (-1, 1):
            p = PRG.qp(s * (24 + r.uniform(0, 3)), 0, -14 + k * 6.4); h = r.uniform(6, 11); w = 5.6
            st.add((p[0], h / 2, p[2]), (w, h, w), PS.WALLS[(k + (s > 0)) % 4], fog=.7); st.addM(T((p[0], h + 1.2, p[2])) @ Sc((w * 1.1, 2.4, w * 1.1)), PS.ROOFS[(k * 2 + (s > 0)) % 4], mesh=WEDGE, fog=.7)
            for j in range(int(h / 2.6)): st.add((p[0] - s * 2.82, 2 + j * 2.6, p[2]), (.05, 1., 1.4), '#FFE6A8', emis=.15, fog=.5)
    sea_dress(st, PRG.qp(0, 0, 0), 70, 150, 20, 11)
    glacier(st); outside(st); return st
_set('sets_ice', sets_ice)
def _no_hall(b):
    """a stone harbour arch with a sky-blue band instead of the columned hall"""
    for sx in (-1, 1): b.add(PRG.qp(sx * 9, 4.5, -19), (2.4, 9, 2.4), '#4A505C', mesh=CYL)
    b.add(PRG.qp(0, 9.6, -19), (22, 1.6, 2.4), '#5A6270', mesh=RBOX)
    b.add(PRG.qp(0, 9.6, -17.7), (18, .35, .1), SKY_, emis=.35)
PV._no_hall = _no_hall

# ------------------------------------------------------------------ the SEA TITAN
STONE, STONE2, CORAL = '#5E4A40', '#8A8E98', '#B8BCC6'
def titan(b, p, yaw, s=3.0, eye_k=1., arms=None, walk=0., lean=0., crumble=0., t=0., head=(0., 0.), mouth=None, bow=None, lit=None, belly=None, grow=None):
    """the Sea Titan: a dark blue-slate stone giant (PB.mech body) crusted with orange coral and barnacles, dripping seaweed, amber eyes on the FRONT
    of its face, an amber heart in its chest. crumble 0..1 = it bursts into a storm of shells, spray and pink sparks"""
    bw = PV.BOW[0] if bow is None else bow
    if crumble >= 1: return None
    if crumble > 0:
        rg = np.random.default_rng(5); top = 16 * s / 3
        for i in range(80):
            q = (p[0] + rg.uniform(-3, 3) * s / 3 * (1 + 2.5 * crumble), max(.3, top * rg.random() + 6 * crumble * rg.uniform(-.3, 1.) - 4 * crumble * crumble), p[2] + rg.uniform(-2, 2) * s / 3 * (1 + 2 * crumble))
            c = rg.uniform(.3, .8) * s / 3 * (1 - .5 * crumble)
            if i % 5 == 0: b.add(q, (c * .6, c * .6, c * .6), PNK2, mesh=SPH, emis=.8 * (1 - crumble), fog=.2)
            elif i % 5 == 1: b.add(q, (c * .7, c * .7, c * .7), '#FFB040', mesh=SPH, emis=.6 * (1 - crumble), fog=.2)
            else: b.addM(T(q) @ Rm(rotY(i + crumble * 5)) @ Rm(rotX(i * .7 + crumble * 6)) @ Sc((c, c * .45, c * .8)), ('#7A8290', '#8A5A3A', STONE2, '#C8CCD4')[i % 4], mesh=SPH if i % 2 else WEDGE, fog=.3)
        return None
    o = PB.mech(b, p, yaw, s, body=STONE, trim=STONE2, eye=EYE_, eye_k=eye_k, arms=arms, walk=walk, lean=lean + .25 * bw, head=head, chest=EYE_)
    for nm in ('shoulder_l', 'shoulder_r'):                                 # coral crowns on its shoulders
        q = o[nm]
        for k in range(5):
            a = k * 1.26 + .3; b.addM(T((q[0], q[1] + .15 * s, q[2])) @ Rm(rotY(a + yaw)) @ Rm(rotZ(.6)) @ Sc((.2 * s, .8 * s, .2 * s)), CORAL, mesh=CYL, fog=.3)
            b.add((q[0] + math.cos(a + yaw) * .25 * s, q[1] + .55 * s, q[2] + math.sin(a + yaw) * .25 * s), (.22 * s,) * 3, '#6A6E78', mesh=SPH, fog=.3)
    for k in range(8):                                                      # barnacles + seaweed on its back and hips
        a = k * .785; c = pt(o['root'], (math.cos(a) * .9, 2.0 + .35 * (k % 3), math.sin(a) * .5))
        b.addM(T(c) @ Rm(rotY(k)) @ Sc((.34 * s, .22 * s, .3 * s)), ('#7A8290', '#5E86B0', '#8A5A3A')[k % 3], mesh=RBOX, fog=.3)
        if k % 2: b.addM(T((c[0], c[1] - .6 * s, c[2])) @ Sc((.08 * s, 1.2 * s, .18 * s)), '#1E1E22', fog=.3)
    hb = .5 + .5 * math.sin(t * 5); ch = pt(o['root'], (0, 2.6, .55)); b.add(ch, (.5 * s, .5 * s, .3 * s), EYE_, mesh=SPH, emis=(.3 + .2 * hb) * eye_k, fog=.1)
    for k in range(4):                                                      # water pouring off it
        u = (t * 1.2 + k * .25) % 1.; q = pt(o['root'], ((k - 1.5) * .5, 3.2 - 3. * u, .4)); b.add(q, (.08 * s, .08 * s, .08 * s), '#FFB040', mesh=SPH, emis=.8, fog=.2)
    o['mouth'] = o['eye']; o['belly'] = ch; o['top'] = pt(o['root'], (0, 5.2, 0))
    return o
_set('titan', titan)

# ------------------------------------------------------------------ boulders that split (the hidden sign + training)
def boulder(b, p, r, split=0., t=0., col='#5E6A70', seed=0, tall=1.):
    """a scrap vehicle of size r at p (r small = car, bigger = truck, tall>1 = a rusty ship hull) in two halves; split 0..1 = a red crack flashes down the
    middle and the halves FOLD in toward each other with dust (the magnet pulls it in half)"""
    k = min(1., max(0., split)); off = r * .25 * k; h = r * .9 * tall
    body = '#5E7A9A' if tall > 1.5 else ('#2E7DD6', '#F2C21A', '#3FA87A')[int(r * 3) % 3]
    for sx in (-1, 1):
        M = T((p[0] + sx * (r * .5 - off), 0, p[2])) @ Rm(rotZ(sx * .55 * k)) @ T((0, h / 2 + .25, 0))
        b.addM(M @ Sc((r * .98, h, r * 1.5)), body if sx < 0 else _mix(body, '#20242C', .2), mesh=RBOX, tex=.2)
        if tall > 1.5:
            b.addM(M @ T((0, h * .3, 0)) @ Sc((r * 1.0, h * .08, r * 1.52)), '#C8C8D0', mesh=RBOX)
            for j in range(3): b.add(pt(M, (sx * r * .2, -h * .1, (j - 1) * r * .4)), (r * .12, r * .12, r * .05), '#FFE6A8', mesh=CYL, emis=.2)
        else:
            b.addM(M @ T((0, h * .72, 0)) @ Sc((r * .9, h * .5, r * .9)), _mix(body, '#FFFFFF', .15), mesh=RBOX)
            b.addM(M @ T((0, h * .74, r * .46)) @ Sc((r * .8, h * .3, .04)), '#9CD8FF', mesh=RBOX, emis=.1)
            for wz in (-1, 1): b.add(pt(M, (0, -h * .5, wz * r * .5)), (r * .9, r * .45, r * .45), '#1A1A1E', mesh=CYL)
    if 0 < k < 1: b.add((p[0], h * .5 + .25, p[2]), (max(.05, r * .08), h * (1 - .3 * k), r * 1.6), PNK, mesh=RBOX, emis=.95 * (1 - k * .6), fog=.1)
# ------------------------------------------------------------------ cast
def viktor(b, p, yaw, sword_k=1., broken=0., **kw):
    """Rex Calder (PULL 99): black hair, printed yellow work jacket over black, a huge chrome-cyan magnet"""
    o = PI._person0(b, p, yaw, 'viktor', **PV._strip(kw))
    if sword_k > 0: o['sword'] = sword(b, o['r'], 1.4, .9, GOLD, GOLD2, broken)
    return o
_set('viktor', viktor)
def sven(b, p, yaw, chisel=True, **kw): return PI._person0(b, p, yaw, 'sven', **PV._strip(kw))
_set('sven', sven)
jake = PS.jake; emma = PS.emma
