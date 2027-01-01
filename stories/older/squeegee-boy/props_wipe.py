"""Squeegee Boy kit (29 Dec 2026): Glassport, a city of violet and sky-blue glass towers behind the Glass Wall; outside it the brown SMOG plain where
the SMOG TITAN lives. At nineteen the GLASS TOWER (a giant crystal prism on the plaza) gives everyone a LASER SWORD (hot-pink beam, fires pink light
rings when raised); LIGHT pills float over every head. Jake got LIGHT 0 and one yellow SQUEEGEE (lime-green rubber blade) and the lowest job in town:
washing the OUTSIDE of the wall, in the smog. Rival Zane Voltz (LIGHT 99, white hair, printed red jacket over black, a RED laser sword).
Mentor old Pearl, the last window washer, by her washer's hut outside the wall. P5 the lowest job / S3 the lowest job taught him the one skill:
ten thousand windows, one clean stroke each -> one stroke can clean anything: his wipe makes smog clouds, a smog storm, a smog mountain, then the
Smog Titan vanish into sparkles. E8: a saturated yellow/lime zero against a violet-blue glass world with pink beams; no yellow or green in the crowd.
An edited COPY of props_fork (Fork Boy) -> same beats. The film does sys.modules['props_kazoo'] = props_wipe. All characters are Roblox avatars."""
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

PNK, PNK2, PNKD = '#7CFF1A', '#E2FFB0', '#3E9A00'      # Jake: the orange fork + orange whirlpool (names kept for the beats)
SKY_, SKY2 = '#FF3DB8', '#FFC8EE'                      # everyone's trident water rings (aqua)
GOLD, GOLD2 = '#FF2E3A', '#FFC4C4'                     # Dax's golden trident
EYE_, EYE2 = '#FF8A1A', '#FFE2B8'                      # the Abyss Titan's eyes / lure (sea-green glow)
SHELL, SHELL2 = '#C8CCD8', '#F2F4FA'                   # everyone's trident: silver-teal head, pale shaft
def _set(name, fn):
    for m in (PI, PV, PS, PSL): setattr(m, name, fn)
    globals()[name] = fn
PI.AUR, PI.AUR2 = PNK, PNK2; PV.FLM, PV.FLM2, PV.FLMR = PNK, PNK2, PNKD; PS.LIL, PS.LIL2, PS.LILD = PNK, PNK2, PNKD; PSL.ORG, PSL.ORG2 = PNK, PNK2
PI.ICE, PI.ICE2, PI.ICED = SKY_, SKY2, '#B8207E'; PV.CY, PV.CY2 = SKY_, SKY2; PS.GLD, PS.GLD2 = SKY_, SKY2
PI.VIO, PI.VIO2 = GOLD, GOLD2; PV.LIM, PV.LIM2 = GOLD, GOLD2; PS.CRM, PS.CRM2 = GOLD, GOLD2; PSL.GOLD, PSL.GOLD2 = GOLD, GOLD2
PI.ICEH, PI.TOPH, PI.ZEROH, PI.MAXH = (255, 130, 215), (255, 80, 80), (255, 60, 50), (150, 255, 40)
ORG = PNK; ORG2 = PNK2
A.LOOKS.update({
 'viktor': dict(skin='#F0C8A0', hair='#F4F4F8', hs='short', top='#16161E', top2='#000000', tpat=None, pants='#22222C', ppat=None, sleeves='long', coat='#D8202E', shoe='#F4F4F4', sole='#D8202E'),
 'sven': dict(skin='#C88A64', hair='#DADAE2', hs='bun', top='#2F6FC8', top2='#000000', tpat=None, pants='#24345A', ppat=None, sleeves='long', coat='#6A7A92'),
})
for k_, (tp, pn) in dict(c1=('#E84AA8', '#25324E'), c2=('#8A5AE8', '#2A3040'), c3=('#2E7DD6', '#2E3A58'), c4=('#1FA8C8', '#2E3A58'), c5=('#F4F1EA', '#1E2A50'),
                         c6=('#E8704A', '#36395E'), c7=('#7FD8FF', '#2A3456'), c8=('#C83A6A', '#4A5478')).items():
    A.LOOKS[k_] = dict(A.LOOKS[k_], top=tp, pants=pn)
A.LOOKS['c2']['coat'] = '#3A3A8A'; A.LOOKS['c5'].update(tpat='stripes', top2='#8A5AE8'); A.LOOKS['c8']['coat'] = '#1F3A6A'
A.LOOKS['c1'].pop('coat', None); A.LOOKS['c3'].pop('coat', None)
_mix = PV._mix
def _rank_of(i, seed=0):
    rg = np.random.default_rng(i * 43 + seed * 11); v = int(rg.integers(2, 98)); return str(v), (PI.TOPH if v >= 85 else PI.ICEH)
PI.blade_of = _rank_of
# ------------------------------------------------------------------ HORN pills
FBL = PI.FBL
def _kazoo_icon(d, cx, cy, col, glow=False, broken=False):
    """a fork icon (orange); broken = grey with bent tines, glow = orange halo + swirl"""
    if glow: d.ellipse([cx - 62, cy - 62, cx + 62, cy + 62], fill=(255, 140, 20, 140))
    d.rounded_rectangle([cx - 9, cy - 8, cx + 9, cy + 62], 8, fill=col + (255,)); d.rounded_rectangle([cx - 30, cy - 26, cx + 30, cy - 2], 10, fill=col + (255,))
    for i in range(4):
        x = cx - 26 + i * 17; dx = (i - 1.5) * 10 if broken else 0
        d.line([(x + 1, cy - 24), (x + 1 + dx, cy - 66)], fill=col + (255,), width=10)
    if glow:
        for k in range(2): d.arc([cx - 50 - k * 10, cy - 30 - k * 10, cx + 50 + k * 10, cy + 40 + k * 10], 200, 340, fill=(255, 255, 255, 255), width=5)
def _horn_icon(d, cx, cy, col):
    d.rectangle([cx - 7, cy - 20, cx + 7, cy + 64], fill=col + (255,)); d.rectangle([cx - 38, cy - 24, cx + 38, cy - 10], fill=col + (255,))
    for x in (cx - 36, cx - 7, cx + 22):
        d.rectangle([x, cy - 62, x + 14, cy - 20], fill=col + (255,)); d.polygon([(x - 4, cy - 58), (x + 7, cy - 76), (x + 18, cy - 58)], fill=col + (255,))
def _b_img(txt, col):
    f = ImageFont.truetype(FBL, 150); s = 'RANK 1' if txt == 'MAX' else ('RANK 300' if txt == '0' else f'RANK {txt}'); bb = f.getbbox(s, stroke_width=12); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    iw = 130; w, h = int(40 + iw + 24 + tw + 60), int(max(th, 150) + 70)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cy = h // 2; cx = 40 + 62
    d.rounded_rectangle([4, 4, w - 4, h - 4], h // 2 - 4, fill=(10, 22, 34, 230), outline=col + (255,), width=10)
    if txt == 'MAX': _kazoo_icon(d, cx, cy, (255, 140, 20), glow=True)
    elif txt == '0': _kazoo_icon(d, cx, cy, (170, 150, 150), broken=True)
    else: _horn_icon(d, cx, cy, col)
    d.text((40 + iw + 24 - bb[0], cy - th / 2 - bb[1]), s, font=f, fill=col + (255,), stroke_width=12, stroke_fill=(4, 14, 24, 255))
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
    """everyone's TRIDENT in frame M: the shaft runs through the fist along local -y, a crossbar and three pointed prongs at the far end; returns the
    prong tip (kept the old name so sword() and the beats work unchanged). broken = the shaft snapped half way, the head gone"""
    if col == '#FFD040': col, rim = GOLD, '#FFF6D0'
    L, th = 1.0 * s, .05 * s
    b.addM(M @ T((0, .16 * s, 0)) @ Sc((th, .36 * s, th)), rim, mesh=CYL, emis=emis * .4)
    if broken > .5:
        b.addM(M @ T((0, -L * .22, 0)) @ Sc((th, L * .44, th)), rim, mesh=CYL, emis=emis * .4)
        b.addM(M @ T((.03 * s, -L * .46, 0)) @ Rm(rotZ(.7)) @ Sc((th * 1.3, .1 * s, th * 1.3)), '#6A6A78', mesh=RBOX)
        return pt(M, (0, -L * .47, 0))
    b.addM(M @ T((0, -L * .5, 0)) @ Sc((th, L, th)), rim, mesh=CYL, emis=emis * .4)
    b.addM(M @ T((0, -L, 0)) @ Sc((.4 * s, .07 * s, .08 * s)), col, mesh=RBOX, emis=emis)
    for sx in (-1, 0, 1):
        ln = (.36 if sx == 0 else .27) * s
        b.addM(M @ T((sx * .18 * s, -L - ln / 2, 0)) @ Sc((.055 * s, ln, .055 * s)), col, mesh=RBOX, emis=emis)
        b.addM(M @ T((sx * .18 * s, -L - ln - .05 * s, 0)) @ Rm(rotZ(math.pi)) @ Sc((.1 * s, .12 * s, .07 * s)), col, mesh=WEDGE, emis=emis)
    return pt(M, (0, -L - .45 * s, 0))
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
    """an orange swirl of size h: a glowing orange core with two tilted whirl rings around it"""
    if h <= .01: return
    r = (w or h * .45) * .55; ph = t * 14 + seed
    b.add((p[0], p[1] + r, p[2]), (r * 1.6, r * 1.6, r * 1.6), PNK, mesh=SPH, emis=.4, fog=.05)
    b.add((p[0], p[1] + r, p[2]), (r * .8, r * .8, r * .8), '#FFF0D8', mesh=SPH, emis=.6, fog=.05)
    for j in range(2):
        u = (t * 2.2 + j * .5 + seed * .17) % 1.; M = T((p[0], p[1] + r, p[2])) @ Rm(rotX(.4 * math.sin(ph + j))) @ Rm(rotZ(.4 * math.cos(ph * .7 + j)))
        lring(b, M, 0., r * (1.0 + 1.4 * u), PNK2, th=.035 + .02 * r, emis=.9 * (1 - u * .6), n=14)
_set('flame', flame)
def _kazoo(b, M, s, col, emis):
    """Jake's orange plastic FORK along local +y: the handle from the fist, a wide neck, four tines up (E8: saturated orange in a deep-teal sea)"""
    L, w, th = .36 * s, .036 * s, .024 * s
    b.addM(M @ T((0, L * .4, 0)) @ Sc((w * 1.5, L * .8, th * 1.4)), col, mesh=RBOX, emis=emis)
    b.addM(M @ T((0, L * .86, 0)) @ Sc((w * 4.4, L * .14, th * 1.4)), col, mesh=RBOX, emis=emis)
    for i in range(4):
        b.addM(M @ T(((-1.5 + i) * w * 1.08, L * 1.1, 0)) @ Sc((w * .6, L * .36, th * 1.2)), col, mesh=RBOX, emis=emis)
    return np.array(pt(M, (0, L * 1.3, 0)), np.float32)
def icicle(b, hand, glow=0., s=1., snap=0., drip=0.):
    """Jake's orange fork held up in his fist. glow 0..1 = it glows and spins orange whirl rings; snap = a sad little puff of bubbles off the tines;
    drip = one tiny bubble wobbling up. Returns the tine tips."""
    t = PI.TIME[0]; s = s * 1.7 * PV.CS[0] * (1 + .15 * glow); h_ = pt(hand, (0, -.04, 0))
    M = T((h_[0], h_[1] - .14, h_[2])) @ Rm(rotZ(.55 + .08 * math.sin(t * 2.3)))
    col = _mix(PNK, '#FFA040', glow * .5)
    top = _kazoo(b, M, s, col, .12 + .25 * glow); top_y = .44 * s
    if glow > .05:
        for j in range(3):
            u = (t * 2.4 + j / 3) % 1.; lring(b, M @ T((0, top_y, 0)) @ Rm(rotY(t * 6 + j)), .05 + .5 * u * s, (.06 + .16 * u) * s * (1 + .5 * glow), PNK2, th=.022 * s, emis=.9 * glow * (1 - u * .5), n=14)
        for k in range(8):
            a = t * 3.5 + k * .78; v = (k * .29 + t * .8) % 1.; b.add((h_[0] + math.sin(a) * .3 * s, h_[1] + .1 + v * 1.0 * s, h_[2] + math.cos(a) * .3 * s), (.03 * s,) * 3, PNK if k % 2 else PNK2, mesh=SPH, emis=.8 * glow, fog=.1)
    if snap:
        for j in range(3):
            u = (t * 1.1 + j * .33) % 1.; q = (top[0] - .05 + .06 * j, top[1] + .05 + .45 * u, top[2]); g = (.04 + .04 * j) * s * (1 - .4 * u)
            b.add(q, (g, g, g), '#CFEFF8', mesh=SPH, emis=.15, fog=.1)
    if drip > 0: b.add((top[0] + .05, top[1] + .1 + .5 * drip, top[2] + .05), (.05, .05, .05), '#DFF6FF', mesh=SPH, emis=.2)
    return tuple(float(v) for v in top)
_set('icicle', icicle)
def big_blade(b, base, yaw, pitch, L=60., w=4., k=1., t=0.):
    """the giant ORANGE WHIRLPOOL: a spinning cone of orange rings and spiral streaks grows k 0..1 out of his fork along the aim (pitch 0 = up)"""
    if k <= .01: return None
    M = T(base) @ Rm(rotY(yaw)) @ Rm(rotX(pitch)); LL = L * k; W_ = w * min(1., .3 + k)
    b.addM(M @ Sc((W_ * .35, LL * .98, W_ * .35)), PNK, mesh=PV.TEAR, emis=.3, fog=.03)
    b.addM(M @ T((0, LL * .05, 0)) @ Sc((W_ * .14, LL * .9, W_ * .14)), '#FFF0D8', mesh=PV.TEAR, emis=.5, fog=.03)
    n = 9
    for i in range(n):
        u = (i / n + t * 1.3) % 1.; y = LL * u; r = W_ * (.25 + 1.05 * u)
        lring(b, M @ Rm(rotY(t * 5 + i)), y, r, PNK if i % 2 else PNK2, th=.10 + .25 * u, emis=.85, n=int(16 + 14 * u), fog=.03)
    for j in range(3):                                                      # spiral streaks
        for i in range(14):
            u = i / 14; a = t * 7 + j * 2.09 + u * 9; r = W_ * (.3 + 1.05 * u)
            b.add(pt(M, (math.cos(a) * r, LL * u, math.sin(a) * r)), (.16 + .3 * u,) * 3, '#FFFFFF' if i % 4 == 0 else PNK2, mesh=SPH, emis=.6, fog=.05)
    hd = pt(M, (0, LL, 0)); R_ = W_ * .8
    b.add(hd, (R_ * 2, R_ * 1.3, R_ * 2), PNK, mesh=SPH, emis=.3, fog=.03)
    return hd
_set('big_blade', big_blade)

# ------------------------------------------------------------------ the Great Shell (plaza symbol)
def glacier_heart(b, t, lit=1., dark=0., crack=0., shards=0., glow=0., gift=0., **kw):
    """the TIDE STONE: a giant aqua pearl in an open lilac clam on a coral pedestal, aqua rings and bubbles rolling off it"""
    x, y, z = PR.TW; gl = max(0., lit * (1 - .6 * dark)); bob = .12 * math.sin(t * 1.3)
    b.add((x, y + .45, z), (4.8, .9, 4.8), '#5A4A70', mesh=CYL); b.add((x, y + .92, z), (4.2, .06, 4.2), SKY_, mesh=CYL, emis=.3 * gl)
    b.add((x, y + 1.5, z), (1.8, 1.2, 1.8), '#6A5A80', mesh=CYL)
    b.add((x, y + 2.5, z), (3.4, .9, 3.0), '#B48ACB', mesh=SPH, tex=.2)
    b.addM(T((x, y + 3.3, z - 1.25)) @ Rm(rotX(-1.05)) @ Sc((3.4, .8, 3.0)), '#A47ABC', mesh=SPH, tex=.2)
    for k in range(7):
        a = -1.2 + k * .4; b.addM(T((x + math.sin(a) * 1.5, y + 2.62, z + math.cos(a) * 1.3)) @ Rm(rotY(a)) @ Sc((.06, .05, .9)), '#E4C8F0', fog=.1)
    c = (x, y + 3.55 + bob, z + .1); b.add(c, (2.1, 2.1, 2.1), '#7AF4F0', mesh=SPH, emis=.4 * gl + .05, fog=.05)
    b.add((c[0] - .35, c[1] + .4, c[2] + .75), (.5, .5, .3), '#FFFFFF', mesh=SPH, emis=.5 * gl, fog=.05)
    for k in range(14):
        u = (t * .3 + k * .37) % 1.; a = k * 2.1; b.add((x + math.cos(a) * 2.6, y + 1.4 + 8 * u, z + math.sin(a) * 2.6), (.1, .1, .1), SKY2, mesh=SPH, emis=.9 * gl, fog=.1)
    if gl > .3 and not dark:
        u = (t * .8) % 1.; PS.ring(b, (x, y + 1.0, z), 1.6 + 4 * u, SKY_, .07, .8 * (1 - u))
    if glow > .02:
        for k in range(3): zap(b, (x, y + 3.6, z + 1.2), (x + (k - 1) * .7, y + 1.2, z + 2.4), t, .08 * glow, SKY_, seed=k + 9)
_set('glacier_heart', glacier_heart)
def heart_top(): return (PR.TW[0], PR.TW[1] + 6.0, PR.TW[2])
PI.heart_top = heart_top; PS.heart_top = heart_top; PSL.heart_top = heart_top

# ------------------------------------------------------------------ the harbour town (static)
PS.BR.MAP = {'#C0262E': '#5A3A7A', '#E8C25A': '#38F0FF', '#9C6B43': '#7A6A58', '#6E4426': '#4A3E50', '#C9925E': '#9A8A6A', '#7A5233': '#5E5060', '#5A3A22': '#3E3448',
             '#A0703F': '#7A6A58', '#E8E2D4': '#A8987A', '#D8D0C0': '#A09070', '#D0C7B6': '#988868', '#CFC6B4': '#948464', '#C9C0AE': '#908060', '#B9AE98': '#887858'}
PS.WALLS = ('#E8608A', '#9A5AE0', '#F2C83A', '#2EB8A8'); PS.ROOFS = ('#3A2A5A', '#2A4A6A', '#5A2A4A', '#1E5A5A')
SEA, SEA2 = '#2A5A6A', '#38F0FF'
def boat(st, x, z, yaw, s=1., i=0, fog=.8):
    """a giant kelp stalk (even i) or a tall branching coral tree (odd i)"""
    M = T((x, 0, z)) @ Rm(rotY(yaw)) @ Sc((s, s, s))
    if i % 2 == 0:
        for k in range(8):
            xo = math.sin(k * .9 + i) * .7
            st.addM(M @ T((xo, 1.1 + k * 2.1, 0)) @ Sc((.5, 2.3, .5)), '#2E8A4A', fog=fog)
            sd = 1 if k % 2 else -1; st.addM(M @ T((xo + sd * .9, 1.5 + k * 2.1, 0)) @ Rm(rotZ(sd * .8)) @ Sc((.22, 1.7, .8)), '#5AC85A', fog=fog)
    else:
        c = ('#E8608A', '#9A5AE0', '#F2C83A', '#2EC8B8')[(i // 2) % 4]
        st.addM(M @ T((0, 3, 0)) @ Sc((1.2, 6, 1.2)), c, mesh=CYL, fog=fog)
        for k in range(4):
            a = k * 1.57 + .4; st.addM(M @ T((math.cos(a) * 1.2, 6.2 + k * .5, math.sin(a) * 1.2)) @ Rm(rotZ(.5 * math.cos(a))) @ Rm(rotX(-.5 * math.sin(a))) @ Sc((.6, 3.2, .6)), c, mesh=CYL, fog=fog)
            q = pt(M, (math.cos(a) * 2.0, 7.8 + k * .5, math.sin(a) * 2.0)); st.add(tuple(float(v) for v in q), (1.1, 1.1, 1.1), c, mesh=SPH, fog=fog)
def rock(st, x, z, r, fog=.8, col='#2E3438'):
    """a violet-grey sea rock with coral blobs on it"""
    st.add((x, r * .25, z), (r * 2, r, r * 1.6), {'#2E3438': '#4A4660', '#3A4A44': '#3E4A5E', '#2A3034': '#3A3850', '#363E40': '#46425C', '#24343A': '#36405A'}.get(col, col), mesh=SPH, fog=fog, tex=.2)
    if r > .9:
        for k in range(3): st.add((x + (k - 1) * r * .5, r * .6, z + (k % 2 - .5) * r * .4), (r * .45, r * .4, r * .45), ('#E8608A', '#F2C83A', '#9A5AE0')[k], mesh=SPH, fog=fog)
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
    st.add((0, -.5, -60), (64, 1, 700), '#7E7058'); st.add((0, .01, -20), (9, .04, 140), '#8E8064', pat='tiles', col2='#7E7056')
    for s in (-1, 1):
        st.add((s * 6., .08, -20), (3., .16, 140), '#9A8C6E', pat='tiles', col2='#887A5E'); st.add((s * 4.55, .1, -20), (.14, .22, 140), SKY_, emis=.25)
    for x, z, d, h, i, f in PS.STREET: PS.house(st, x + (-f) * 3.2, z, 6.4, d, h, i, f)
    for k in range(16):
        s = 1 if k % 2 else -1; boat(st, s * r.uniform(36, 48), 50 - k * 15, r.uniform(-.4, .4), 1.2, k, fog=1.)
    sea_dress(st, (0, 0, -20), 80, 170, 22, 5)
    return st
_set('ice_town', ice_town)
def glacier(b):
    """the REEF WALL (north, behind the plaza): violet stone crowned with coral blobs, an aqua light strip"""
    x, _, z = PS.GLACW
    b.add((x, 6., z), (262, 12, 3.), '#5A4A6E', fog=.5, tex=.15, texres=4.)
    for k in range(44): b.add((x - 130 + k * 6, 12.4, z), (3.8, 1.8 + (k % 3) * .7, 3.6), ('#E8608A', '#9A5AE0', '#F2C83A', '#2EC8B8')[k % 4], mesh=SPH, fog=.5)
    b.add((x, 9.0, z + 1.6), (262, .3, .1), SKY_, emis=.35, fog=.4)
_set('glacier', glacier)
OUT = PI.LAKE; WH = PV.WH
OLAMPS = PS.OLAMPS
LIGHTHOUSE = (OUT[0] - 13., 0., OUT[2] + 16.)
def lighthouse(b, p=LIGHTHOUSE, lit=1.):
    """old Moss's stone beacon: stacked violet stones banded with coral, a warm lamp on top, nets hanging off a pole"""
    x, _, z = p
    for k in range(6): b.add((x, 1.2 + k * 2.4, z), (2.6 - .12 * k, 2.4, 2.6 - .12 * k), '#5A4A6E' if k % 2 == 0 else '#E8608A')
    b.add((x, 15.2, z), (2.4, 1.4, 2.4), '#3A3050'); b.add((x, 15.2, z + 1.25), (1.4, .8, .1), '#FFE08A', emis=.5 * lit)
    b.add((x, 16.3, z - 2.6), (.3, .3, 6.0), '#6A4A32')
    for j in range(5): b.add((x, 14.2 - (j % 2) * .4, z - 1.2 - j * 1.0), (.04, 2.4, .9), '#C8B890', fog=.3)
def outside(b):
    """OUTSIDE the Reef Wall: a strip of dark seabed and rocks, the black edge of the trench beyond, old Moss's beacon"""
    x, _, z = OUT
    b.add((x, -.05, z + 12), (140, .1, 26), '#56606A', tex=.18, texres=3.); b.add((x, -.04, z - 16), (120, .1, 30), '#5A6270')
    b.add((x, -.25, z + 70), (300, .2, 90), '#0E2232', emis=.03, tex=.12, texres=6.)
    for k in range(9): b.add((x - 60 + k * 15, -.08, z + 25.5 + (k % 2)), (14, .06, 1.0), SKY_, emis=.1)
    for s in (-1, 1):
        b.add((x + s * 33.9, WH / 2, z), (60, WH, 3.), '#5A4A6E', tex=.15, texres=4.)
        for k in range(10): b.add((x + s * (6 + k * 6), WH + .6, z), (3.6, 1.8, 3.4), ('#E8608A', '#9A5AE0', '#F2C83A', '#2EC8B8')[k % 4], mesh=SPH)
        b.add((x + s * 18, WH - 1.4, z + 1.6), (30, .22, .08), SKY_, emis=.35, fog=.3)
        b.add((x + s * 3.0, WH / 2 + .2, z + .1), (1.4, WH + 1.6, 2.6), '#3A3050', mesh=RBOX)
    b.add((x, WH - .4, z + .1), (6.4, 1.6, 2.6), '#3A3050', mesh=RBOX)
    rg = np.random.default_rng(4)
    for k in range(12):                                                     # the town's roofs behind the wall
        xx = x - 50 + k * 9; zz = z - rg.uniform(10, 26); h = rg.uniform(9, 15)
        b.add((xx, h / 2, zz), (6, h, 6), PS.WALLS[k % 4], fog=.6); b.addM(T((xx, h + 1, zz)) @ Sc((6.4, 2, 6.4)), PS.ROOFS[k % 4], mesh=WEDGE, fog=.6)
    for k in range(34):                                                     # rocks and coral
        a = rg.uniform(-40, 40); zz = z + rg.uniform(4, 30); s = rg.uniform(.5, 2.4)
        if abs(a) < 5 and zz < z + 22: continue
        if -13 < a < 1 and zz < z + 16: continue
        if math.hypot(x + a - LIGHTHOUSE[0], zz - LIGHTHOUSE[2]) < 3: continue
        rock(b, x + a, zz, s, fog=.6, col=('#2A3034', '#363E40', '#24343A')[k % 3])
        if k % 5 == 0: boat(b, x + a + s * 2, zz + 2, k, .45, k, fog=.6)
    lighthouse(b)
_set('frozen_lake', outside); PV.outside = outside
def gate(b, k=0., bolt=0., t=0.):
    """the Reef Gate (pale whale-bone bars): k 0 = shut, 1 = raised; bolt>0 = Dax's golden water blast slams into it"""
    x, _, z = OUT; y0 = 5.6 * k
    for i in range(7):
        xx = x - 2.1 + i * .7; b.add((xx, y0 + 3.0, z + .3), (.18, 6.0, .18), '#D8CFB0', mesh=CYL)
        b.add((xx, y0 + .1, z + .3), (.2, .5, .2), '#E8E0C8', mesh=WEDGE)
    for j in range(4): b.add((x, y0 + .9 + j * 1.5, z + .3), (4.8, .14, .16), '#8A7A60')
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
    """a painted reef sign (deep-blue board, aqua frame, white letters)"""
    if txt not in _SG:
        im = Image.new('RGBA', (1080, 300), (16, 36, 56, 255)); d = ImageDraw.Draw(im); d.rounded_rectangle([14, 14, 1066, 286], 40, outline=(56, 240, 255, 255), width=16)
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
    """a coral stone arch with an aqua band instead of the columned hall"""
    for sx in (-1, 1): b.add(PRG.qp(sx * 9, 4.5, -19), (2.4, 9, 2.4), '#6A5A80', mesh=CYL)
    b.add(PRG.qp(0, 9.6, -19), (22, 1.6, 2.4), '#5A4A6E', mesh=RBOX)
    b.add(PRG.qp(0, 9.6, -17.7), (18, .35, .1), SKY_, emis=.35)
PV._no_hall = _no_hall

# ------------------------------------------------------------------ the ABYSS TITAN
STONE, STONE2, CORAL = '#3A2A5A', '#6A5A8A', '#E8608A'
def titan(b, p, yaw, s=3.0, eye_k=1., arms=None, walk=0., lean=0., crumble=0., t=0., head=(0., 0.), mouth=None, bow=None, lit=None, belly=None, grow=None):
    """the ABYSS TITAN: a deep-violet stone giant from the trench (PB.mech body) with black spikes down its back, a glowing sea-green LURE hanging
    from its head like an anglerfish, sea-green eyes on the FRONT of its face and a glowing heart. crumble 0..1 = it spins apart into shells and orange sparks"""
    bw = PV.BOW[0] if bow is None else bow
    if crumble >= 1: return None
    if crumble > 0:
        rg = np.random.default_rng(5); top = 16 * s / 3
        for i in range(80):
            a0 = rg.uniform(0, 6.28) + crumble * 6; rr = rg.uniform(.5, 3) * s / 3 * (1 + 2.5 * crumble)
            q = (p[0] + math.cos(a0) * rr, max(.3, top * rg.random() + 6 * crumble * rg.uniform(-.3, 1.) - 3 * crumble * crumble), p[2] + math.sin(a0) * rr)
            c = rg.uniform(.3, .8) * s / 3 * (1 - .5 * crumble)
            if i % 5 == 0: b.add(q, (c * .6, c * .6, c * .6), PNK2, mesh=SPH, emis=.8 * (1 - crumble), fog=.2)
            elif i % 5 == 1: b.add(q, (c * .7, c * .7, c * .7), PNK, mesh=SPH, emis=.6 * (1 - crumble), fog=.2)
            else: b.addM(T(q) @ Rm(rotY(i + crumble * 5)) @ Rm(rotX(i * .7 + crumble * 6)) @ Sc((c, c * .45, c * .8)), ('#4A3A6A', '#E4C8F0', STONE2, '#2A1E40')[i % 4], mesh=SPH if i % 2 else WEDGE, fog=.3)
        return None
    o = PB.mech(b, p, yaw, s, body=STONE, trim=STONE2, eye=EYE_, eye_k=eye_k, arms=arms, walk=walk, lean=lean + .25 * bw, head=head, chest=EYE_)
    for k in range(6):                                                      # black spikes down its back
        c = pt(o['root'], (0, 4.4 - k * .55, -.55)); b.addM(T(c) @ Rm(rotY(yaw)) @ Rm(rotX(-.9)) @ Sc((.35 * s, .9 * s, .35 * s)), '#1E1430', mesh=WEDGE, fog=.3)
    a_ = pt(o['root'], (0, 5.0, .2)); m1 = pt(o['root'], (0, 5.9, 1.0)); m2 = pt(o['root'], (0, 5.5, 1.7)); lp = pt(o['root'], (0, 4.95, 1.95))
    PV.seg(b, a_, m1, .06 * s, '#2A1E40', 0., .2); PV.seg(b, m1, m2, .05 * s, '#2A1E40', 0., .2); PV.seg(b, m2, lp, .04 * s, '#2A1E40', 0., .2)
    hb = .5 + .5 * math.sin(t * 4); b.add(lp, (.42 * s, .42 * s, .42 * s), EYE_, mesh=SPH, emis=(.55 + .3 * hb) * max(.3, eye_k), fog=.05)
    b.add(lp, (.22 * s, .22 * s, .22 * s), EYE2, mesh=SPH, emis=.9 * max(.3, eye_k), fog=.05)
    for k in range(8):                                                      # seaweed hanging off its arms and hips
        a = k * .785; c = pt(o['root'], (math.cos(a) * .9, 2.0 + .35 * (k % 3), math.sin(a) * .5))
        if k % 2: b.addM(T((c[0], c[1] - .6 * s, c[2])) @ Sc((.08 * s, 1.2 * s, .18 * s)), '#2E7A3A', fog=.3)
        else: b.add(c, (.3 * s, .22 * s, .3 * s), ('#E8608A', '#9A5AE0')[k % 4 // 2], mesh=SPH, fog=.3)
    ch = pt(o['root'], (0, 2.6, .55)); b.add(ch, (.5 * s, .5 * s, .3 * s), EYE_, mesh=SPH, emis=(.3 + .2 * hb) * eye_k, fog=.1)
    for k in range(5):                                                      # bubbles streaming off it
        u = (t * .9 + k * .2) % 1.; q = pt(o['root'], ((k - 2) * .5, 2.5 + 3. * u, .5)); b.add(q, (.1 * s, .1 * s, .1 * s), '#D8F8FF', mesh=SPH, emis=.3, fog=.2)
    o['mouth'] = o['eye']; o['belly'] = ch; o['top'] = pt(o['root'], (0, 5.2, 0))
    return o
_set('titan', titan)

# ------------------------------------------------------------------ boulders that split (the hidden sign + training)
def boulder(b, p, r, split=0., t=0., col='#5E6A70', seed=0, tall=1.):
    """a sea rock of size r at p (small = rock, bigger = boulder, tall>1.5 = an old wooden shipwreck); split 0..1 = an orange whirlpool wraps it and the
    two halves TWIST apart (one spins each way) and lift off the sand"""
    k = min(1., max(0., split)); h = r * .9 * tall; ship = tall > 1.5
    for sx in (-1, 1):
        M = T((p[0], 0, p[2])) @ Rm(rotY(sx * 2.4 * k)) @ T((sx * (r * .3 + r * .45 * k), h / 2 + .25 + .7 * r * k, 0))
        if ship:
            b.addM(M @ Sc((r * .6, h, r * 1.5)), '#A8703E' if sx < 0 else '#946036', mesh=RBOX, tex=.3)
            b.addM(M @ T((0, h * .3, 0)) @ Sc((r * .62, h * .06, r * 1.52)), '#C8A86A', mesh=RBOX)
            for j in range(3): b.add(pt(M, (sx * r * .31, -h * .05, (j - 1) * r * .4)), (r * .14, r * .14, r * .05), '#FFE6A8', mesh=CYL, emis=.2)
        else:
            b.addM(M @ Sc((r * .75, h, r * 1.3)), '#544E6E' if sx < 0 else '#48425E', mesh=SPH, tex=.2)
            b.add(pt(M, (0, h * .45, 0)), (r * .35, r * .3, r * .35), ('#E8608A', '#F2C83A')[sx > 0], mesh=SPH)
    if 0 < k < 1:
        for j in range(4):
            lring(b, T((p[0], 0, p[2])) @ Rm(rotY(t * 8 + j)), h * (.2 + .3 * j), r * (1.0 + .35 * j), PNK if j % 2 else PNK2, th=.07 + .03 * r, emis=.9 * (1 - k * .5), n=18)
# ------------------------------------------------------------------ cast
def viktor(b, p, yaw, sword_k=1., broken=0., **kw):
    """Dax Marlow (RANK 1): platinum hair, printed teal jacket over white, a huge golden trident"""
    o = PI._person0(b, p, yaw, 'viktor', **PV._strip(kw))
    if sword_k > 0: o['sword'] = sword(b, o['r'], 1.4, .9, GOLD, GOLD2, broken)
    return o
_set('viktor', viktor)
def sven(b, p, yaw, chisel=True, **kw): return PI._person0(b, p, yaw, 'sven', **PV._strip(kw))
_set('sven', sven)
jake = PS.jake; emma = PS.emma

# ====================================================================== SQUEEGEE BOY overrides (29 Dec 2026)
YEL, YEL2 = '#FFD000', '#FFF2A0'                       # the squeegee's handle (narration: "one yellow squeegee")
def _kazoo_icon(d, cx, cy, col, glow=False, broken=False):
    """a squeegee icon: a handle and a wide blade on top; broken = grey, the blade bent; glow = lime halo + wipe arcs"""
    if glow: d.ellipse([cx - 62, cy - 62, cx + 62, cy + 62], fill=(124, 255, 26, 140))
    d.rounded_rectangle([cx - 9, cy - 20, cx + 9, cy + 64], 8, fill=col + (255,))
    if broken: d.polygon([(cx - 50, cy - 46), (cx + 2, cy - 30), (cx + 48, cy - 56), (cx + 48, cy - 40), (cx + 2, cy - 14), (cx - 50, cy - 30)], fill=col + (255,))
    else:
        d.rounded_rectangle([cx - 54, cy - 44, cx + 54, cy - 18], 8, fill=col + (255,)); d.rectangle([cx - 54, cy - 56, cx + 54, cy - 44], fill=(124, 255, 26, 255) if glow else (40, 40, 48, 255))
    if glow:
        for k in range(2): d.arc([cx - 52 - k * 10, cy - 40 - k * 10, cx + 52 + k * 10, cy + 40 + k * 10], 200, 340, fill=(255, 255, 255, 255), width=5)
def _horn_icon(d, cx, cy, col):
    """a laser sword icon: a glowing blade, a crossguard and a grip"""
    d.rounded_rectangle([cx - 9, cy - 70, cx + 9, cy + 18], 8, fill=col + (255,)); d.rectangle([cx - 30, cy + 18, cx + 30, cy + 28], fill=(200, 200, 215, 255))
    d.rectangle([cx - 7, cy + 28, cx + 7, cy + 64], fill=(70, 70, 84, 255))
def _b_img(txt, col):
    f = ImageFont.truetype(FBL, 150); s = 'LIGHT MAX' if txt == 'MAX' else f'LIGHT {txt}'; bb = f.getbbox(s, stroke_width=12); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    iw = 130; w, h = int(40 + iw + 24 + tw + 60), int(max(th, 150) + 70)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cy = h // 2; cx = 40 + 62
    d.rounded_rectangle([4, 4, w - 4, h - 4], h // 2 - 4, fill=(16, 14, 34, 230), outline=col + (255,), width=10)
    if txt == 'MAX': _kazoo_icon(d, cx, cy, (255, 208, 0), glow=True)
    elif txt == '0': _kazoo_icon(d, cx, cy, (170, 160, 150), broken=True)
    else: _horn_icon(d, cx, cy, col)
    d.text((40 + iw + 24 - bb[0], cy - th / 2 - bb[1]), s, font=f, fill=col + (255,), stroke_width=12, stroke_fill=(8, 6, 22, 255))
    a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return np.clip(a, 0, 255).astype(np.uint8)
PI._b_img = _b_img; PI._BC.clear()

def _horn(b, M, s, col, rim, emis, broken=0.):
    """everyone's LASER SWORD in frame M: grip in the fist, a crossguard, a glowing beam blade along local -y with a white core; returns the blade tip.
    broken = the beam flickered out (only the dead hilt is left)"""
    beam = GOLD if col == '#FFD040' else SKY_; core = GOLD2 if col == '#FFD040' else SKY2
    L, th = 1.0 * s, .045 * s
    b.addM(M @ T((0, .12 * s, 0)) @ Sc((th * 1.3, .3 * s, th * 1.3)), '#3A3A48', mesh=CYL)
    b.addM(M @ T((0, -.04 * s, 0)) @ Sc((.26 * s, .05 * s, .07 * s)), '#C8C8D8', mesh=RBOX, emis=.05)
    if broken > .5:
        b.addM(M @ T((0, -.1 * s, 0)) @ Sc((th * 1.1, .08 * s, th * 1.1)), '#55555F', mesh=CYL)
        return pt(M, (0, -.14 * s, 0))
    b.addM(M @ T((0, -.06 * s - L * .5, 0)) @ Sc((th * 1.5, L, th * 1.5)), beam, mesh=CYL, emis=.75)
    b.addM(M @ T((0, -.06 * s - L * .5, 0)) @ Sc((th * .7, L * 1.01, th * .7)), core, mesh=CYL, emis=.95)
    return pt(M, (0, -.06 * s - L, 0))
def _kazoo(b, M, s, col, emis):
    """Jake's SQUEEGEE along local +y: a yellow handle from the fist, a wide yellow blade holder on top and a lime-green rubber strip (E8: saturated
    yellow + lime against the violet-blue glass world)"""
    L, w, th = .36 * s, .036 * s, .028 * s
    b.addM(M @ T((0, L * .45, 0)) @ Sc((w * 1.3, L * .95, w * 1.3)), YEL if col == PNK or col.startswith('#7C') else col, mesh=CYL, emis=emis)
    b.addM(M @ T((0, L * .97, 0)) @ Sc((w * 9.5, L * .12, th * 1.6)), YEL, mesh=RBOX, emis=emis)
    b.addM(M @ T((0, L * 1.08, 0)) @ Sc((w * 9.8, L * .07, th * .9)), PNK, mesh=RBOX, emis=emis + .15)
    return np.array(pt(M, (0, L * 1.15, 0)), np.float32)
def _sq(b, M, s, col, emis): return _kazoo(b, M, s, col, emis)
def icicle(b, hand, glow=0., s=1., snap=0., drip=0.):
    """Jake's squeegee held up in his fist. glow 0..1 = it glows and throws lime wipe rings + sparkles; snap = a sad puff of soap bubbles;
    drip = one soap drop. Returns the blade top."""
    t = PI.TIME[0]; s = s * 1.7 * PV.CS[0] * (1 + .15 * glow); h_ = pt(hand, (0, -.04, 0))
    M = T((h_[0], h_[1] - .14, h_[2])) @ Rm(rotZ(.45 + .08 * math.sin(t * 2.3)))
    top = _kazoo(b, M, s, PNK, .12 + .25 * glow); top_y = .42 * s
    if glow > .05:
        for j in range(3):
            u = (t * 2.4 + j / 3) % 1.; lring(b, M @ T((0, top_y, 0)) @ Rm(rotY(t * 6 + j)), .05 + .5 * u * s, (.06 + .16 * u) * s * (1 + .5 * glow), PNK2, th=.022 * s, emis=.9 * glow * (1 - u * .5), n=14)
        for k in range(8):
            a = t * 3.5 + k * .78; v = (k * .29 + t * .8) % 1.; b.add((h_[0] + math.sin(a) * .3 * s, h_[1] + .1 + v * 1.0 * s, h_[2] + math.cos(a) * .3 * s), (.03 * s,) * 3, PNK if k % 2 else '#FFFFFF', mesh=SPH, emis=.8 * glow, fog=.1)
    if snap:
        for j in range(3):
            u = (t * 1.1 + j * .33) % 1.; q = (top[0] - .05 + .06 * j, top[1] + .05 + .45 * u, top[2]); g = (.04 + .04 * j) * s * (1 - .4 * u)
            b.add(q, (g, g, g), '#F0F4FF', mesh=SPH, emis=.15, fog=.1)
    if drip > 0: b.add((top[0] + .05, top[1] - .1 - .5 * drip, top[2] + .05), (.05, .06, .05), '#E8F4FF', mesh=SPH, emis=.2)
    return tuple(float(v) for v in top)
_set('icicle', icicle)

def glacier_heart(b, t, lit=1., dark=0., crack=0., shards=0., glow=0., gift=0., **kw):
    """the GLASS TOWER: a tall violet crystal prism on a steel pedestal, pink light rings rolling off it"""
    x, y, z = PR.TW; gl = max(0., lit * (1 - .6 * dark)); bob = .1 * math.sin(t * 1.3)
    b.add((x, y + .45, z), (4.8, .9, 4.8), '#4A4E66', mesh=CYL); b.add((x, y + .92, z), (4.2, .06, 4.2), SKY_, mesh=CYL, emis=.3 * gl)
    b.add((x, y + 1.5, z), (1.8, 1.2, 1.8), '#5A5E78', mesh=CYL)
    c = (x, y + 4.2 + bob, z)
    b.addM(T(c) @ Rm(rotY(t * .3)) @ Sc((1.5, 4.2, 1.5)), '#9C84FF', mesh=CYL, emis=.28 * gl + .05, fog=.05)
    b.addM(T((c[0], c[1] + 2.6, c[2])) @ Rm(rotY(t * .3 + .4)) @ Rm(rotX(.785)) @ Rm(rotZ(.615)) @ Sc((1.05, 1.05, 1.05)), '#C8B8FF', mesh=RBOX, emis=.35 * gl + .05, fog=.05)
    b.addM(T((c[0] - .35, c[1] + .6, c[2] + .7)) @ Sc((.18, 2.4, .08)), '#FFFFFF', emis=.5 * gl, fog=.05)
    for k in range(14):
        u = (t * .3 + k * .37) % 1.; a = k * 2.1; b.add((x + math.cos(a) * 2.4, y + 1.4 + 8 * u, z + math.sin(a) * 2.4), (.09, .09, .09), SKY2, mesh=SPH, emis=.9 * gl, fog=.1)
    if gl > .3 and not dark:
        u = (t * .8) % 1.; PS.ring(b, (x, y + 1.0, z), 1.6 + 4 * u, SKY_, .07, .8 * (1 - u))
    if glow > .02:
        for k in range(3): zap(b, (x, y + 4.4, z + 1.0), (x + (k - 1) * .7, y + 1.2, z + 2.4), t, .08 * glow, SKY_, seed=k + 9)
_set('glacier_heart', glacier_heart)
def heart_top(): return (PR.TW[0], PR.TW[1] + 7.2, PR.TW[2])
PI.heart_top = heart_top; PS.heart_top = heart_top; PSL.heart_top = heart_top

PS.BR.MAP = {'#C0262E': '#4A3A8A', '#E8C25A': '#FF3DB8', '#9C6B43': '#6A6E80', '#6E4426': '#3E4058', '#C9925E': '#8A8EA0', '#7A5233': '#50546A', '#5A3A22': '#383A50',
             '#A0703F': '#6A6E80', '#E8E2D4': '#9A9EB2', '#D8D0C0': '#9296AA', '#D0C7B6': '#8A8EA2', '#CFC6B4': '#868A9E', '#C9C0AE': '#82869A', '#B9AE98': '#7A7E92'}
PS.WALLS = ('#6F6CF0', '#4AA2E8', '#A07CF0', '#5EC2E0'); PS.ROOFS = ('#2A2A5A', '#1E3A6A', '#3A2A6A', '#22445E')
def boat(st, x, z, yaw, s=1., i=0, fog=.8):
    """a glass skyscraper (even i) or a crystal spire (odd i)"""
    M = T((x, 0, z)) @ Rm(rotY(yaw)) @ Sc((s, s, s))
    if i % 2 == 0:
        h = 14 + (i * 7) % 12; c = PS.WALLS[(i // 2) % 4]
        st.addM(M @ T((0, h / 2, 0)) @ Sc((4.2, h, 4.2)), c, fog=fog)
        for k in range(int(h / 2.2)): st.addM(M @ T((0, 1.4 + k * 2.2, 2.12)) @ Sc((3.6, .18, .06)), '#E8F2FF', emis=.25, fog=fog)
        st.addM(M @ T((0, h + .4, 0)) @ Sc((4.4, .8, 4.4)), '#C8D0E0', fog=fog)
    else:
        c = ('#B8A8FF', '#9CD8FF')[(i // 2) % 2]
        st.addM(M @ T((0, 5, 0)) @ Sc((1.6, 10, 1.6)), c, mesh=CYL, emis=.12, fog=fog)
        st.addM(M @ T((0, 10.8, 0)) @ Rm(rotX(.785)) @ Rm(rotZ(.615)) @ Sc((1.3, 1.3, 1.3)), c, mesh=RBOX, emis=.2, fog=fog)
def rock(st, x, z, r, fog=.8, col='#2E3438'):
    """a grey smog-stained rock, small crystals on the big ones"""
    st.add((x, r * .25, z), (r * 2, r, r * 1.6), {'#2E3438': '#5A5650', '#3A4A44': '#4E4C48', '#2A3034': '#55524C', '#363E40': '#5E5A52', '#24343A': '#4A4844'}.get(col, col), mesh=SPH, fog=fog, tex=.2)
    if r > .9:
        for k in range(2): st.addM(T((x + (k - .5) * r * .6, r * .7, z)) @ Rm(rotZ(.3 * (k - .5))) @ Sc((r * .18, r * .7, r * .18)), '#B8A8FF', mesh=CYL, emis=.15, fog=fog)
def sea_dress(st, c=(0, 0, -20), R0=70, R1=150, n=26, seed=3):
    """the brown SMOG plain around the city with grey rocks and far glass towers"""
    st.add((c[0], -.35, c[2]), (900, .2, 900), '#6A625A', emis=.03, tex=.12, texres=6.)
    rg = np.random.default_rng(seed)
    for k in range(n):
        a = rg.uniform(0, 6.28); R = rg.uniform(R0, R1); x, z = c[0] + math.sin(a) * R, c[2] + math.cos(a) * R
        if any(math.hypot(x - q[0], z - q[1]) < q[2] for q in PS.AVOID): continue
        if k % 3: rock(st, x, z, rg.uniform(3, 9), col=('#2E3438', '#3A4A44')[k % 2])
        else: boat(st, x, z, rg.uniform(0, 6.28), rg.uniform(1., 1.6), k)
PS.sky_dress = sea_dress
def ice_town(seed=6, z0=-90, z1=50):
    st = B(); r = np.random.default_rng(9)
    st.add((0, -.5, -60), (64, 1, 700), '#6A6E80'); st.add((0, .01, -20), (9, .04, 140), '#7E8296', pat='tiles', col2='#6E7286')
    for s in (-1, 1):
        st.add((s * 6., .08, -20), (3., .16, 140), '#8A8EA2', pat='tiles', col2='#7A7E92'); st.add((s * 4.55, .1, -20), (.14, .22, 140), SKY_, emis=.25)
    for x, z, d, h, i, f in PS.STREET: PS.house(st, x + (-f) * 3.2, z, 6.4, d, h, i, f)
    for k in range(16):
        s = 1 if k % 2 else -1; boat(st, s * r.uniform(36, 48), 50 - k * 15, r.uniform(-.4, .4), 1.2, k, fog=1.)
    sea_dress(st, (0, 0, -20), 80, 170, 22, 5)
    return st
_set('ice_town', ice_town)
def glacier(b):
    """the GLASS WALL (north, behind the plaza): pale-blue glass panels in steel frames, a pink light strip"""
    x, _, z = PS.GLACW
    b.add((x, 6., z), (262, 12, 3.), '#7E9CC8', emis=.06, fog=.5, tex=.1, texres=4.)
    for k in range(45): b.add((x - 132 + k * 6, 6., z + 1.55), (.5, 12.2, .2), '#C8D0E0', fog=.5)
    b.add((x, 12.3, z), (262, .8, 3.4), '#C8D0E0', fog=.5)
    b.add((x, 9.0, z + 1.7), (262, .3, .1), SKY_, emis=.35, fog=.4)
_set('glacier', glacier)
def lighthouse(b, p=LIGHTHOUSE, lit=1.):
    """old Pearl's washer's hut: a steel scaffold tower banded yellow, buckets and ropes, a warm lamp on top"""
    x, _, z = p
    for k in range(6): b.add((x, 1.2 + k * 2.4, z), (2.6 - .12 * k, 2.4, 2.6 - .12 * k), '#5A6078' if k % 2 == 0 else YEL)
    b.add((x, 15.2, z), (2.4, 1.4, 2.4), '#3A3E52'); b.add((x, 15.2, z + 1.25), (1.4, .8, .1), '#FFE08A', emis=.5 * lit)
    b.add((x, 16.3, z - 2.6), (.3, .3, 6.0), '#8A8EA0')
    for j in range(4): b.add((x, 13.4 - j * 1.3, z - 1.4 - j * 1.1), (.05, 3.4 + j * .8, .05), '#E8DCC0', fog=.3)
    for j in range(3): b.add((x + 1.8 + j * .7, .3, z + 1.4), (.5, .6, .5), ('#2F6FC8', YEL, '#E84AA8')[j], mesh=CYL)
def outside(b):
    """OUTSIDE the Glass Wall: a strip of grey ground and rocks, the brown smog plain beyond, old Pearl's washer's hut"""
    x, _, z = OUT
    b.add((x, -.05, z + 12), (140, .1, 26), '#6A665E', tex=.18, texres=3.); b.add((x, -.04, z - 16), (120, .1, 30), '#6E6A62')
    b.add((x, -.25, z + 70), (300, .2, 90), '#4A4038', emis=.03, tex=.12, texres=6.)
    for k in range(9): b.add((x - 60 + k * 15, -.08, z + 25.5 + (k % 2)), (14, .06, 1.0), '#8A7A6A', emis=.05)
    for s in (-1, 1):
        b.add((x + s * 33.9, WH / 2, z), (60, WH, 3.), '#7E9CC8', emis=.06, tex=.1, texres=4.)
        for k in range(10): b.add((x + s * (6 + k * 6), WH / 2, z + 1.55), (.5, WH, .2), '#C8D0E0')
        b.add((x + s * 33.9, WH + .3, z), (60, .7, 3.4), '#C8D0E0')
        b.add((x + s * 18, WH - 1.4, z + 1.6), (30, .22, .08), SKY_, emis=.35, fog=.3)
        b.add((x + s * 3.0, WH / 2 + .2, z + .1), (1.4, WH + 1.6, 2.6), '#3E4258', mesh=RBOX)
    b.add((x, WH - .4, z + .1), (6.4, 1.6, 2.6), '#3E4258', mesh=RBOX)
    rg = np.random.default_rng(4)
    for k in range(12):                                                     # the glass towers behind the wall
        xx = x - 50 + k * 9; zz = z - rg.uniform(10, 26); h = rg.uniform(14, 24)
        b.add((xx, h / 2, zz), (6, h, 6), PS.WALLS[k % 4], fog=.6)
        for j in range(int(h / 2.4)): b.add((xx, 1.5 + j * 2.4, zz + 3.02), (5.2, .2, .05), '#E8F2FF', emis=.2, fog=.6)
    for k in range(34):                                                     # rocks and smog-stained crystals
        a = rg.uniform(-40, 40); zz = z + rg.uniform(4, 30); s = rg.uniform(.5, 2.4)
        if abs(a) < 5 and zz < z + 22: continue
        if -13 < a < 1 and zz < z + 16: continue
        if math.hypot(x + a - LIGHTHOUSE[0], zz - LIGHTHOUSE[2]) < 3: continue
        rock(b, x + a, zz, s, fog=.6, col=('#2A3034', '#363E40', '#24343A')[k % 3])
    lighthouse(b)
_set('frozen_lake', outside); PV.outside = outside
def gate(b, k=0., bolt=0., t=0.):
    """the Glass Gate (steel bars): k 0 = shut, 1 = raised; bolt>0 = Zane's red laser slices into it"""
    x, _, z = OUT; y0 = 5.6 * k
    for i in range(7):
        xx = x - 2.1 + i * .7; b.add((xx, y0 + 3.0, z + .3), (.16, 6.0, .16), '#C8D0DC', mesh=CYL)
        b.add((xx, y0 + .1, z + .3), (.2, .5, .2), '#E0E6F0', mesh=WEDGE)
    for j in range(4): b.add((x, y0 + .9 + j * 1.5, z + .3), (4.8, .14, .16), '#6A7088')
    if bolt > 0:
        for i in range(2): PS.ring(b, (x, y0 + 2.5, z + .9 + i * .5), 1.6 + 1.6 * ((t * 3 + i * .5) % 1.), GOLD, .08, .9)
_set('gate', gate)
def soup(b, p, t):
    """a blue washer's bucket with soap suds"""
    b.add((p[0], p[1] + .14, p[2]), (.3, .28, .3), '#2F6FC8', mesh=CYL)
    for k, (dx, dz) in enumerate(((-.07, 0), (.07, .03), (0, -.06))): b.add((p[0] + dx, p[1] + .3, p[2] + dz), (.12, .1, .12), '#F4F8FF', mesh=SPH)
_set('soup', soup)
_SG = {}
def sign_img(txt):
    """a glass-city sign (deep-violet board, pink frame, white letters)"""
    if txt not in _SG:
        im = Image.new('RGBA', (1080, 300), (30, 22, 64, 255)); d = ImageDraw.Draw(im); d.rounded_rectangle([14, 14, 1066, 286], 40, outline=(255, 61, 184, 255), width=16)
        f = ImageFont.truetype(FBL, 104); bb = f.getbbox(txt)
        while bb[2] - bb[0] > 960: f = ImageFont.truetype(FBL, f.size - 4); bb = f.getbbox(txt)
        d.text((540 - (bb[2] + bb[0]) / 2, 150 - (bb[3] + bb[1]) / 2), txt, font=f, fill=(255, 255, 255, 255)); _SG[txt] = np.array(im)
    return _SG[txt]
_set('sign_img', sign_img)
def _no_hall(b):
    """a steel-and-glass arch with a pink band instead of the columned hall"""
    for sx in (-1, 1): b.add(PRG.qp(sx * 9, 4.5, -19), (2.0, 9, 2.0), '#8A8EA2', mesh=CYL)
    b.add(PRG.qp(0, 9.6, -19), (22, 1.6, 2.4), '#5A5E78', mesh=RBOX)
    b.add(PRG.qp(0, 9.6, -17.7), (18, .35, .1), SKY_, emis=.35)
PV._no_hall = _no_hall

SMOG, SMOG2, SMOG3 = '#4E4642', '#6E6660', '#2E2826'
def titan(b, p, yaw, s=3.0, eye_k=1., arms=None, walk=0., lean=0., crumble=0., t=0., head=(0., 0.), mouth=None, bow=None, lit=None, belly=None, grow=None):
    """the SMOG TITAN: a giant of dark brown-grey smog (PB.mech body) with smoke boiling off its back and head, glowing orange eyes on the FRONT of
    its face and an orange glow in its chest. crumble 0..1 = it is wiped away into lime and white sparkles and thin grey puffs"""
    bw = PV.BOW[0] if bow is None else bow
    if crumble >= 1: return None
    if crumble > 0:
        rg = np.random.default_rng(5); top = 16 * s / 3
        for i in range(90):
            a0 = rg.uniform(0, 6.28) + crumble * 3; rr = rg.uniform(.5, 3) * s / 3 * (1 + 2.0 * crumble)
            q = (p[0] + math.cos(a0) * rr, max(.3, top * rg.random() + 5 * crumble * rg.uniform(-.2, 1.)), p[2] + math.sin(a0) * rr)
            c = rg.uniform(.25, .7) * s / 3 * (1 - .6 * crumble)
            if i % 3 == 0: b.add(q, (c * .5, c * .5, c * .5), '#FFFFFF', mesh=SPH, emis=.9 * (1 - crumble * .5), fog=.1)
            elif i % 3 == 1: b.add(q, (c * .6, c * .6, c * .6), PNK, mesh=SPH, emis=.8 * (1 - crumble * .5), fog=.1)
            elif crumble < .6: b.add(q, (c * 1.2 * (1 - crumble), c * (1 - crumble), c * 1.2 * (1 - crumble)), (SMOG, SMOG2)[i % 2], mesh=SPH, fog=.3)
        return None
    o = PB.mech(b, p, yaw, s, body=SMOG, trim=SMOG2, eye=EYE_, eye_k=eye_k, arms=arms, walk=walk, lean=lean + .25 * bw, head=head, chest=EYE_)
    for k in range(10):                                                     # smoke boiling off its back and head
        u = (t * .35 + k * .1) % 1.; c = pt(o['root'], ((k % 3 - 1) * .5, 3.4 + (k % 4) * .5 + 2.2 * u, -.5 - .4 * u))
        r_ = (.35 + .5 * u) * s * (1 - .5 * u); b.add(c, (r_, r_ * .85, r_), (SMOG2, SMOG, SMOG3)[k % 3], mesh=SPH, fog=.35)
    for k in range(8):                                                      # smog clumps on the arms and hips
        a = k * .785; c = pt(o['root'], (math.cos(a) * .9, 2.0 + .35 * (k % 3), math.sin(a) * .5))
        b.add(c, (.34 * s, .26 * s, .34 * s), (SMOG2, SMOG3)[k % 2], mesh=SPH, fog=.3)
    hb = .5 + .5 * math.sin(t * 4); ch = pt(o['root'], (0, 2.6, .55)); b.add(ch, (.5 * s, .5 * s, .3 * s), EYE_, mesh=SPH, emis=(.3 + .2 * hb) * eye_k, fog=.1)
    o['mouth'] = o['eye']; o['belly'] = ch; o['top'] = pt(o['root'], (0, 5.2, 0))
    return o
_set('titan', titan)
def boulder(b, p, r, split=0., t=0., col='#5E6A70', seed=0, tall=1.):
    """a SMOG CLOUD of size r at p (small = cloud, bigger = storm, tall>1.5 = a smog mountain); split 0..1 = a lime wipe passes through it and both
    halves thin out, drift apart and turn into sparkles until the air is clean"""
    r = r * 1.5; k = min(1., max(0., split)); h = r * .9 * tall
    for sx in (-1, 1):
        M = T((p[0], 0, p[2])) @ T((sx * (r * .3 + r * .8 * k), h / 2 + .35 + .5 * r * k, 0)); f = max(0., 1 - k * 1.15)
        if f > 0:
            for j in range(5):
                q = pt(M, (((j * 37) % 5 - 2) * r * .12 * sx, (j - 2) * h * .17, ((j * 53) % 3 - 1) * r * .25))
                rr = r * (.5 + .12 * (j % 3)) * f * (1 + .06 * math.sin(t * 2 + j)); b.add(q, (rr, rr * min(1.6, tall) * .7, rr), (SMOG, SMOG2, SMOG3)[(j + (sx > 0)) % 3], mesh=SPH, fog=.3)
        if k > 0:
            rg = np.random.default_rng(seed + (sx > 0) * 7)
            for j in range(12):
                q = pt(M, (rg.uniform(-1, 1) * r * .8, rg.uniform(-.5, .5) * h, rg.uniform(-1, 1) * r * .6)); g = .05 + .05 * r * (1 - k * .5)
                b.add(q, (g, g, g), '#FFFFFF' if j % 2 else PNK, mesh=SPH, emis=.9, fog=.1)
    if 0 < k < 1:
        for j in range(4):
            lring(b, T((p[0], 0, p[2])) @ Rm(rotY(t * 8 + j)), h * (.2 + .3 * j), r * (1.0 + .35 * j), PNK if j % 2 else PNK2, th=.07 + .03 * r, emis=.9 * (1 - k * .5), n=18)
def viktor(b, p, yaw, sword_k=1., broken=0., **kw):
    """Zane Voltz (LIGHT 99): white hair, printed red jacket over black, a huge RED laser sword"""
    o = PI._person0(b, p, yaw, 'viktor', **PV._strip(kw))
    if sword_k > 0: o['sword'] = sword(b, o['r'], 1.4, .9, GOLD, GOLD2, broken)
    return o
_set('viktor', viktor)
