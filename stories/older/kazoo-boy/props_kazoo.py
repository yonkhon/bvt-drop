"""Kazoo Boy kit (26 Dec 2026): Shellport, a harbour town of colourful stone houses on a jade-green reef, behind a giant sea wall. Everyone touches
the Great Shell at nineteen and gets a WAR HORN (a cream conch; raised and blown it fires sky-blue sound rings); a HORN pill floats over every head.
Jake got a hot-pink kazoo: HORN 0, 'Kazoo Boy', thrown out to sleep on the black rocks outside the sea wall. Every hundred years the SEA TITAN climbs
out of the ocean. Rival Brock Hale (HORN 99, red captain's coat, golden horn). Mentor old Pearl, the lighthouse keeper on the rocks. Jake's power:
a hot-pink buzz that splits stone (E8: a saturated pink zero against a jade-green world).
RE-SKINS props_sling (-> props_sky -> props_volt -> props_ice) at import, so the ICE + VOLT + SKY + SLING beats of zth.py play in the harbour.
All characters are Roblox avatars (look dicts)."""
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

PNK, PNK2, PNKD = '#FF2E9A', '#FFA6D6', '#C8106E'      # Jake: the kazoo + pink sound
SKY_, SKY2 = '#3FB8FF', '#C6ECFF'                      # everyone's horn rings
GOLD, GOLD2 = '#FFC21A', '#FFF0A0'                     # Brock's golden horn
EYE_, EYE2 = '#FFB21A', '#FFE7A0'                      # the Sea Titan's eyes / heart (amber)
SHELL, SHELL2 = '#F0CFA0', '#C98A5A'
def _set(name, fn):
    for m in (PI, PV, PS, PSL): setattr(m, name, fn)
    globals()[name] = fn
PI.AUR, PI.AUR2 = PNK, PNK2; PV.FLM, PV.FLM2, PV.FLMR = PNK, PNK2, PNKD; PS.LIL, PS.LIL2, PS.LILD = PNK, PNK2, PNKD; PSL.ORG, PSL.ORG2 = PNK, PNK2
PI.ICE, PI.ICE2, PI.ICED = SKY_, SKY2, '#1E88C8'; PV.CY, PV.CY2 = SKY_, SKY2; PS.GLD, PS.GLD2 = SKY_, SKY2
PI.VIO, PI.VIO2 = GOLD, GOLD2; PV.LIM, PV.LIM2 = GOLD, GOLD2; PS.CRM, PS.CRM2 = GOLD, GOLD2; PSL.GOLD, PSL.GOLD2 = GOLD, GOLD2
PI.ICEH, PI.TOPH, PI.ZEROH, PI.MAXH = (110, 205, 255), (255, 200, 40), (255, 60, 50), (255, 70, 170)
ORG = PNK; ORG2 = PNK2
A.LOOKS.update({
 'viktor': dict(skin='#E0A57A', hair='#2A1A12', hs='short', top='#F4F1EA', top2='#000000', tpat=None, pants='#1E2A44', ppat=None, sleeves='long', coat='#C8202A', shoe='#1A1A22', sole='#F4F1EA'),
 'sven': dict(skin='#C98F68', hair='#E4E4E8', hs='bun', top='#F2C21A', top2='#000000', tpat=None, pants='#25324E', ppat=None, sleeves='long', coat='#1F3A6A'),
})
for k_, (tp, pn) in dict(c1=('#F2C21A', '#25324E'), c2=('#2E7DD6', '#2A3040'), c3=('#E8642A', '#2E3A58'), c4=('#1FA8A0', '#2E3A58'), c5=('#F4F1EA', '#1E2A50'),
                         c6=('#3A9A4A', '#36395E'), c7=('#F2A21A', '#2A3456'), c8=('#7FD8FF', '#4A5478')).items():
    A.LOOKS[k_] = dict(A.LOOKS[k_], top=tp, pants=pn)
A.LOOKS['c2']['coat'] = '#F2C21A'; A.LOOKS['c5'].update(tpat='stripes', top2='#2457D6'); A.LOOKS['c8']['coat'] = '#1F3A6A'
A.LOOKS['c1'].pop('coat', None); A.LOOKS['c3'].pop('coat', None)
_mix = PV._mix

# ------------------------------------------------------------------ HORN pills
FBL = PI.FBL
def _kazoo_icon(d, cx, cy, col, glow=False, broken=False):
    if glow: d.ellipse([cx - 58, cy - 58, cx + 58, cy + 58], fill=(255, 60, 170, 140))
    d.polygon([(cx - 54, cy + 14), (cx + 40, cy + 26), (cx + 40, cy - 26), (cx - 54, cy - 14)], fill=col + (255,))
    d.ellipse([cx - 14, cy - 44, cx + 16, cy - 16], fill=col + (255,))
    if broken:
        for k in range(3): d.line([(cx + 46 + k * 4, cy - 10 + k * 10), (cx + 62 + k * 6, cy - 4 + k * 10)], fill=(90, 90, 100, 255), width=6)
        d.line([(cx - 30, cy - 34), (cx + 30, cy + 34)], fill=(40, 30, 40, 255), width=7)
    else:
        for k in range(3): d.arc([cx + 30 + k * 10, cy - 26 - k * 8, cx + 60 + k * 14, cy + 26 + k * 8], -50, 50, fill=(255, 255, 255, 255), width=5)
def _horn_icon(d, cx, cy, col):
    d.polygon([(cx - 60, cy + 6), (cx + 30, cy + 44), (cx + 30, cy - 44), (cx - 60, cy - 6)], fill=col + (255,))
    d.ellipse([cx + 16, cy - 46, cx + 44, cy + 46], fill=(240, 248, 255, 255))
def _b_img(txt, col):
    f = ImageFont.truetype(FBL, 150); s = txt if txt == 'MAX' else f'HORN {txt}'; bb = f.getbbox(s, stroke_width=12); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    iw = 130; w, h = int(40 + iw + 24 + tw + 60), int(max(th, 150) + 70)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cy = h // 2; cx = 40 + 62
    d.rounded_rectangle([4, 4, w - 4, h - 4], h // 2 - 4, fill=(10, 28, 36, 230), outline=col + (255,), width=10)
    if txt == 'MAX': _kazoo_icon(d, cx, cy, (255, 60, 160), glow=True)
    elif txt == '0': _kazoo_icon(d, cx, cy, (190, 120, 150), broken=True)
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
    """a conch horn in frame M, mouthpiece at the origin, the bell opening along local -y; returns the bell centre"""
    segs = ((.04, .10), (.06, .12), (.085, .12), (.11, .1))
    y = 0.
    for i, (r, l) in enumerate(segs):
        if broken > .5 and i == 3: break
        b.addM(M @ T((0, -(y + l / 2) * s, 0)) @ Sc((r * 2 * s, l * s, r * 2 * s)), col if i % 2 == 0 else rim, mesh=CYL, emis=emis)
        y += l
    if broken > .5:
        b.addM(M @ T((.05 * s, -(y + .05) * s, .03 * s)) @ Rm(rotZ(.6)) @ Sc((.1 * s, .05 * s, .1 * s)), col, mesh=WEDGE)
        return pt(M, (0, -y * s, 0))
    b.addM(M @ T((0, -(y + .03) * s, 0)) @ Sc((.30 * s, .06 * s, .30 * s)), rim, mesh=CYL, emis=emis)
    b.addM(M @ T((0, -.16 * s, .07 * s)) @ Rm(rotX(.5)) @ Sc((.05 * s, .14 * s, .05 * s)), rim, mesh=WEDGE)
    return pt(M, (0, -(y + .06) * s, 0))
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
SPRAY = ('#E8F6F2', '#9ED8C8', '#C9B48A')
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
    b.add((p[0], p[1] + r, p[2]), (r * .8, r * .8, r * .8), '#FFE0F0', mesh=SPH, emis=.6, fog=.05)
    for j in range(2):
        u = (t * 2.2 + j * .5 + seed * .17) % 1.; M = T((p[0], p[1] + r, p[2])) @ Rm(rotX(.4 * math.sin(ph + j))) @ Rm(rotZ(.4 * math.cos(ph * .7 + j)))
        lring(b, M, 0., r * (1.0 + 1.4 * u), PNK2, th=.035 + .02 * r, emis=.9 * (1 - u * .6), n=14)
_set('flame', flame)
def _kazoo(b, M, s, col, emis):
    """a kazoo along local +y: narrow mouth end at the origin, widening to the open end, the round buzzer bump on its +x side"""
    segs = ((.034, .12), (.042, .12), (.05, .12), (.058, .12), (.066, .1))
    y = 0.
    for r, l in segs:
        b.addM(M @ T((0, (y + l / 2) * s, 0)) @ Sc((r * 2 * s, l * s, r * 2 * s)), col, mesh=CYL, emis=emis); y += l
    b.addM(M @ T((.055 * s, .3 * s, 0)) @ Rm(rotZ(-math.pi / 2)) @ Sc((.075 * s, .07 * s, .075 * s)), col, mesh=CYL, emis=emis)
    b.addM(M @ T((.092 * s, .3 * s, 0)) @ Rm(rotZ(-math.pi / 2)) @ Sc((.062 * s, .02 * s, .062 * s)), '#FFE24A', mesh=CYL, emis=.15)
    b.addM(M @ T((0, (y + .008) * s, 0)) @ Sc((.15 * s, .02 * s, .15 * s)), '#FFE24A', mesh=CYL, emis=.15)
    return np.array(pt(M, (0, (y + .02) * s, 0)), np.float32)
def icicle(b, hand, glow=0., s=1., snap=0., drip=0.):
    """Jake's hot-pink kazoo held up in his fist (E8: saturated pink in a jade-green world). glow 0..1 = it glows and buzzes pink rings;
    snap = a sad grey fizzle puff out of the top; drip = a tiny grey note falling. Returns the open end."""
    t = PI.TIME[0]; s = s * 1.7 * PV.CS[0] * (1 + .15 * glow); h_ = pt(hand, (0, -.04, 0))
    M = T((h_[0], h_[1] - .14, h_[2])) @ Rm(rotZ(.55 + .08 * math.sin(t * 2.3)))
    col = _mix(PNK, '#FF6AC0', glow * .5)
    top = _kazoo(b, M, s, col, .12 + .25 * glow); top_y = .62 * s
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
    b.addM(M @ T((0, LL * .05, 0)) @ Sc((W_ * .14, LL * .9, W_ * .14)), '#FFE0F0', mesh=PV.TEAR, emis=.5, fog=.03)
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
    x, y, z = PR.TW; gl = max(0., lit * (1 - .6 * dark))
    b.add((x, y + .45, z), (4.8, .9, 4.8), '#4A5A5E', mesh=CYL); b.add((x, y + .92, z), (4.2, .06, 4.2), SKY_, mesh=CYL, emis=.3 * gl)
    for i in range(9):                                                      # the spiral conch, bell facing the plaza (+z)
        u = i / 8.; r = 1.55 * (1 - .8 * u); a = u * 4.2
        c = (x + math.cos(a) * .6 * (1 - u), y + 1.9 + 5.4 * u, z + math.sin(a) * .6 * (1 - u) - .4)
        b.add(c, (r * 2, r * 1.5, r * 2), SHELL if i % 2 == 0 else '#E7B98A', mesh=SPH, fog=.1)
        if i % 2: b.add((c[0], c[1] - r * .55, c[2]), (r * 2.05, .12, r * 2.05), SHELL2, mesh=CYL, fog=.1)
    b.addM(T((x, y + 7.9, z - .4)) @ Sc((.4, 1.2, .4)), '#E7B98A', mesh=WEDGE)
    b.add((x, y + 2.4, z + 1.25), (1.5, 1.2, .25), '#B86A5A', mesh=SPH)
    for k in range(14):
        u = (t * .3 + k * .37) % 1.; a = k * 2.1; b.add((x + math.cos(a) * 3.2, y + 1.4 + 8 * u, z + math.sin(a) * 3.2), (.1, .1, .1), SKY2, mesh=SPH, emis=.9 * gl, fog=.1)
    if gl > .3 and not dark:
        u = (t * .8) % 1.; PS.ring(b, (x, y + 1.0, z), 1.6 + 4 * u, SKY_, .07, .8 * (1 - u))
    if glow > .02:
        for k in range(3): zap(b, (x, y + 4, z + .8), (x + (k - 1) * .7, y + 1.2, z + 2.2), t, .08 * glow, SKY_, seed=k + 9)
_set('glacier_heart', glacier_heart)
def heart_top(): return (PR.TW[0], PR.TW[1] + 8.5, PR.TW[2])
PI.heart_top = heart_top; PS.heart_top = heart_top; PSL.heart_top = heart_top

# ------------------------------------------------------------------ the harbour town (static)
PS.BR.MAP = {'#C0262E': '#1F7A6A', '#E8C25A': '#3FB8FF', '#9C6B43': '#5E6E66', '#6E4426': '#3E4A46', '#C9925E': '#7A8A80', '#7A5233': '#4E5A54', '#5A3A22': '#36403C',
             '#A0703F': '#5E6E66', '#E8E2D4': '#6E8A82', '#D8D0C0': '#64807A', '#D0C7B6': '#5E7A74', '#CFC6B4': '#5A766E', '#C9C0AE': '#567068', '#B9AE98': '#4E6862'}
PS.WALLS = ('#F2C21A', '#2E9CC8', '#E8742A', '#3FA87A'); PS.ROOFS = ('#1F3A6A', '#2A5A4A', '#7A2E22', '#24606A')
SEA, SEA2 = '#1FA08E', '#2EC4A8'
def boat(st, x, z, yaw, s=1., i=0, fog=.8):
    M = T((x, -.1, z)) @ Rm(rotY(yaw)) @ Sc((s, s, s))
    st.addM(M @ T((0, .5, 0)) @ Sc((2.2, 1.0, 6.)), ('#C8402A', '#2457D6', '#F2C21A', '#F4F1EA')[i % 4], mesh=RBOX, fog=fog)
    st.addM(M @ T((0, 3.5, 0)) @ Sc((.18, 6., .18)), '#4A3424', mesh=CYL, fog=fog)
    st.addM(M @ T((.05, 4., -.9)) @ Sc((.06, 4., 2.4)), '#F4F1EA', fog=fog)
def rock(st, x, z, r, fog=.8, col='#2E3438'):
    st.add((x, r * .25, z), (r * 2, r, r * 1.6), col, mesh=SPH, fog=fog)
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
    """the sea wall (north, behind the plaza): grey-green stone blocks with a sky-blue band"""
    x, _, z = PS.GLACW
    b.add((x, 6., z), (262, 12, 3.), '#5A6E68', fog=.5, tex=.15, texres=4.)
    for k in range(44): b.add((x - 130 + k * 6, 12.8, z), (3.4, 1.6, 3.), '#4E625C', fog=.5)
    b.add((x, 9.0, z + 1.6), (262, .3, .1), SKY_, emis=.35, fog=.4)
_set('glacier', glacier)
OUT = PI.LAKE; WH = PV.WH
OLAMPS = PS.OLAMPS
LIGHTHOUSE = (OUT[0] - 13., 0., OUT[2] + 16.)
def lighthouse(b, p=LIGHTHOUSE, lit=1.):
    x, _, z = p
    for k in range(6): b.add((x, 1.2 + k * 2.4, z), (3.2 - k * .2, 2.4, 3.2 - k * .2), '#F4F1EA' if k % 2 == 0 else '#C8202A', mesh=CYL)
    b.add((x, 15.4, z), (2.4, 1.6, 2.4), '#FFE08A', mesh=CYL, emis=.5 * lit); b.add((x, 16.6, z), (2.8, 1.0, 2.8), '#1F3A6A', mesh=WEDGE)
def outside(b):
    """OUTSIDE the sea wall: a strip of dark sand and black rocks between the wall and the open jade sea, Pearl's red-and-white lighthouse"""
    x, _, z = OUT
    b.add((x, -.05, z + 12), (140, .1, 26), '#7A6A52', tex=.18, texres=3.); b.add((x, -.04, z - 16), (120, .1, 30), '#5E6A64')
    b.add((x, -.25, z + 70), (300, .2, 90), SEA, emis=.06, tex=.12, texres=6.)
    for k in range(9): b.add((x - 60 + k * 15, -.08, z + 25.5 + (k % 2)), (14, .06, 1.4), '#DDF2EA', emis=.08)
    for s in (-1, 1):
        b.add((x + s * 33.9, WH / 2, z), (60, WH, 3.), '#5A6E68', tex=.15, texres=4.)
        for k in range(10): b.add((x + s * (6 + k * 6), WH + .8, z), (3.4, 1.6, 3.), '#4E625C')
        b.add((x + s * 18, WH - 1.4, z + 1.6), (30, .22, .08), SKY_, emis=.35, fog=.3)
        b.add((x + s * 3.0, WH / 2 + .2, z + .1), (1.4, WH + 1.6, 2.6), '#3E4A46', mesh=RBOX)
    b.add((x, WH - .4, z + .1), (6.4, 1.6, 2.6), '#3E4A46', mesh=RBOX)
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
        im = Image.new('RGBA', (1080, 300), (26, 46, 80, 255)); d = ImageDraw.Draw(im); d.rounded_rectangle([14, 14, 1066, 286], 40, outline=(63, 184, 255, 255), width=16)
        f = ImageFont.truetype(FBL, 104); bb = f.getbbox(txt)
        while bb[2] - bb[0] > 960: f = ImageFont.truetype(FBL, f.size - 4); bb = f.getbbox(txt)
        d.text((540 - (bb[2] + bb[0]) / 2, 150 - (bb[3] + bb[1]) / 2), txt, font=f, fill=(255, 220, 60, 255)); _SG[txt] = np.array(im)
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
            for j in range(int(h / 2.6)): st.add((p[0] - s * 2.82, 2 + j * 2.6, p[2]), (.05, 1., 1.4), '#BFE8FF', emis=.15, fog=.5)
    sea_dress(st, PRG.qp(0, 0, 0), 70, 150, 20, 11)
    glacier(st); outside(st); return st
_set('sets_ice', sets_ice)
def _no_hall(b):
    """a stone harbour arch with a sky-blue band instead of the columned hall"""
    for sx in (-1, 1): b.add(PRG.qp(sx * 9, 4.5, -19), (2.4, 9, 2.4), '#4E625C', mesh=CYL)
    b.add(PRG.qp(0, 9.6, -19), (22, 1.6, 2.4), '#5A6E68', mesh=RBOX)
    b.add(PRG.qp(0, 9.6, -17.7), (18, .35, .1), SKY_, emis=.35)
PV._no_hall = _no_hall

# ------------------------------------------------------------------ the SEA TITAN
STONE, STONE2, CORAL = '#4A5E66', '#6A8088', '#F28A2A'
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
            elif i % 5 == 1: b.add(q, (c * .7, c * .7, c * .7), '#E8F6F2', mesh=SPH, fog=.2)
            else: b.addM(T(q) @ Rm(rotY(i + crumble * 5)) @ Rm(rotX(i * .7 + crumble * 6)) @ Sc((c, c * .45, c * .8)), (SHELL, '#E7B98A', STONE2, CORAL)[i % 4], mesh=SPH if i % 2 else WEDGE, fog=.3)
        return None
    o = PB.mech(b, p, yaw, s, body=STONE, trim=STONE2, eye=EYE_, eye_k=eye_k, arms=arms, walk=walk, lean=lean + .25 * bw, head=head, chest=EYE_)
    for nm in ('shoulder_l', 'shoulder_r'):                                 # coral crowns on its shoulders
        q = o[nm]
        for k in range(5):
            a = k * 1.26 + .3; b.addM(T((q[0], q[1] + .15 * s, q[2])) @ Rm(rotY(a + yaw)) @ Rm(rotZ(.6)) @ Sc((.2 * s, .8 * s, .2 * s)), CORAL, mesh=CYL, fog=.3)
            b.add((q[0] + math.cos(a + yaw) * .25 * s, q[1] + .55 * s, q[2] + math.sin(a + yaw) * .25 * s), (.22 * s,) * 3, '#FFB060', mesh=SPH, fog=.3)
    for k in range(8):                                                      # barnacles + seaweed on its back and hips
        a = k * .785; c = pt(o['root'], (math.cos(a) * .9, 2.0 + .35 * (k % 3), math.sin(a) * .5))
        b.add(c, (.3 * s, .22 * s, .3 * s), '#D8D2C0', mesh=SPH, fog=.3)
        if k % 2: b.addM(T((c[0], c[1] - .6 * s, c[2])) @ Sc((.08 * s, 1.2 * s, .18 * s)), '#2E8A4A', fog=.3)
    hb = .5 + .5 * math.sin(t * 5); ch = pt(o['root'], (0, 2.6, .55)); b.add(ch, (.5 * s, .5 * s, .3 * s), EYE_, mesh=SPH, emis=(.3 + .2 * hb) * eye_k, fog=.1)
    for k in range(4):                                                      # water pouring off it
        u = (t * 1.2 + k * .25) % 1.; q = pt(o['root'], ((k - 1.5) * .5, 3.2 - 3. * u, .4)); b.add(q, (.12 * s, .3 * s, .12 * s), '#BFEFE6', mesh=SPH, fog=.2)
    o['mouth'] = o['eye']; o['belly'] = ch; o['top'] = pt(o['root'], (0, 5.2, 0))
    return o
_set('titan', titan)

# ------------------------------------------------------------------ boulders that split (the hidden sign + training)
def boulder(b, p, r, split=0., t=0., col='#5E6A70', seed=0, tall=1.):
    """a chunky grey rock (two halves) of size r at p; tall>1 = a cliff block. split 0..1 = a pink crack flashes down the middle and the halves
    tip apart with dust"""
    k = min(1., max(0., split)); off = r * .5 * k; h = r * 1.5 * tall
    for sx in (-1, 1):
        M = T((p[0] + sx * (r * .5 + off), 0, p[2])) @ Rm(rotZ(-sx * .3 * k)) @ T((0, h / 2, 0))
        b.addM(M @ Sc((r * .98, h, r * 1.5)), col if sx < 0 else '#56626A', mesh=RBOX, tex=.2)
        b.addM(M @ T((sx * r * .15, h * .5, 0)) @ Sc((r * .7, r * .35, r * 1.2)), '#6E7A80', mesh=RBOX)
    if 0 < k < 1: b.add((p[0], h * .5, p[2]), (max(.04, off * 1.6), h * (1 - .4 * k), r * 1.3), PNK, mesh=RBOX, emis=.95 * (1 - k * .6), fog=.1)

# ------------------------------------------------------------------ cast
def viktor(b, p, yaw, sword_k=1., broken=0., **kw):
    """Brock Hale (HORN 99): dark hair, printed red captain's coat over white, a huge golden war horn"""
    o = PI._person0(b, p, yaw, 'viktor', **PV._strip(kw))
    if sword_k > 0: o['sword'] = sword(b, o['r'], 1.4, .9, GOLD, GOLD2, broken)
    return o
_set('viktor', viktor)
def sven(b, p, yaw, chisel=True, **kw): return PI._person0(b, p, yaw, 'sven', **PV._strip(kw))
_set('sven', sven)
jake = PS.jake; emma = PS.emma
