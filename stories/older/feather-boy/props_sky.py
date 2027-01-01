"""Feather Boy kit (23 Dec 2026): Skyhold, a city on floating islands above a sea of clouds, ringed by a white wall. Everyone touches the Sky Stone
at nineteen and gets a STORM HAMMER (gold glowing head; a slam rings out a gold shock ring); a GRAV pill floats over every head. Jake got a feather:
GRAV 0, 'Feather Boy'. Outside the wall is the Edge (a bare rock ledge over the clouds), where the CLOUD TITAN climbs up first. Rival Dax Thorne (GRAV 99,
crimson hammer). Mentor old Tobin the kite maker. Jake's power: lilac, a feather that lifts things (pebbles, rocks) and grows into a 60 m glowing feather.
RE-SKINS props_volt (which re-skins props_ice) at import, so the ICE + VOLT beats of zth.py play in the sky. All characters are Roblox avatars (look dicts)."""
import math, numpy as np
import props_ice as PI
import props_volt as PV
from props_volt import *          # noqa  (T, Rm, Sc, pt, char, B, CYL, SPH, RBOX, WEDGE, TEAR ...)
import props_ring as PRG
import props_rz as PR
import props_bot as PB
import adult as A
from PIL import Image, ImageDraw, ImageFont

LIL, LIL2, LILD = '#B25CFF', '#D9A4FF', '#8A3FD6'      # Jake: lilac feather power
GLD, GLD2 = '#FFC23A', '#FFF0B8'                       # everyone's hammers (gold)
CRM, CRM2 = '#FF2E55', '#FFC0CC'                       # Dax's hammer (crimson)
def _set(name, fn):
    setattr(PI, name, fn); setattr(PV, name, fn); globals()[name] = fn
PI.AUR, PI.AUR2 = LIL, LIL2; PV.FLM, PV.FLM2, PV.FLMR = LIL, LIL2, LILD
PI.ICE, PI.ICE2, PI.ICED = GLD, GLD2, '#D8961A'; PV.CY, PV.CY2 = GLD, GLD2
PI.VIO, PI.VIO2 = CRM, CRM2; PV.LIM, PV.LIM2 = CRM, CRM2
PI.ICEH, PI.TOPH, PI.ZEROH, PI.MAXH = (255, 200, 70), (255, 70, 100), (255, 70, 60), (214, 150, 255)
A.LOOKS.update({
 'viktor': dict(skin='#E8B890', hair='#16161C', hs='short', top='#16161C', top2='#000000', tpat=None, pants='#2A2A33', ppat=None, sleeves='long', coat='#C8102E', shoe='#FFC23A', sole='#16161C'),
 'sven': dict(skin='#D9A47E', hair='#EDEDF0', hs='bald', top='#E8A33A', top2='#000000', tpat=None, pants='#4A5A6A', ppat=None, sleeves='long', coat='#2E7D7A'),
})
for k_, (tp, pn) in dict(c1=('#FF7AA8', '#33405E'), c2=('#3FB4FF', '#25324E'), c3=('#FFD447', '#3A4466'), c4=('#FF9A3D', '#2E3A58'), c5=('#7ED957', '#2B3550'),
                         c6=('#30D5C8', '#36395E'), c7=('#F2635F', '#2A3456'), c8=('#F4F1EA', '#4A5478')).items():
    A.LOOKS[k_] = dict(A.LOOKS[k_], top=tp, pants=pn)
A.LOOKS['c2']['coat'] = '#2457D6'; A.LOOKS['c5'].update(tpat='stripes', top2='#F4FFE8'); A.LOOKS['c8']['coat'] = '#E0A030'
A.LOOKS['c1'].pop('coat', None); A.LOOKS['c3'].pop('coat', None)
_mix = PV._mix

# ------------------------------------------------------------------ GRAV pills
FBL = PI.FBL
def _feather_icon(d, cx, cy, col, glow=False, broken=False):
    pts = [(cx, cy - 66), (cx + 30, cy - 20), (cx + 22, cy + 30), (cx, cy + 50), (cx - 22, cy + 30), (cx - 30, cy - 20)]
    if broken: pts = [(cx, cy - 20), (cx + 26, cy + 4), (cx + 18, cy + 34), (cx, cy + 50), (cx - 18, cy + 34), (cx - 26, cy + 4)]
    if glow: d.polygon([(x + (x - cx) * .35, y + (y - cy) * .25) for x, y in pts], fill=(200, 130, 255, 160))
    d.polygon(pts, fill=col + (255,)); d.line([(cx, cy + 66), (cx, cy - (60 if not broken else 16))], fill=(60, 50, 80, 255), width=7)
    if broken:
        for k in range(3): d.line([(cx - 10 + k * 10, cy - 34 - k * 8), (cx - 4 + k * 10, cy - 46 - k * 8)], fill=col + (255,), width=6)
def _b_img(txt, col):
    f = ImageFont.truetype(FBL, 150); s = txt if txt == 'MAX' else f'GRAV {txt}'; bb = f.getbbox(s, stroke_width=12); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    iw = 120; w, h = int(40 + iw + 24 + tw + 60), int(max(th, 150) + 70)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cy = h // 2; cx = 40 + 58
    d.rounded_rectangle([4, 4, w - 4, h - 4], h // 2 - 4, fill=(16, 26, 58, 230), outline=col + (255,), width=10)
    if txt == 'MAX': _feather_icon(d, cx, cy, (246, 232, 255), glow=True)
    elif txt == '0': _feather_icon(d, cx, cy, (190, 190, 205), broken=True)
    else:                                                                    # a hammer
        d.rectangle([cx - 8, cy - 20, cx + 8, cy + 72], fill=(150, 110, 70, 255)); d.rounded_rectangle([cx - 46, cy - 66, cx + 46, cy - 14], 10, fill=col + (255,))
    d.text((40 + iw + 24 - bb[0], cy - th / 2 - bb[1]), s, font=f, fill=col + (255,), stroke_width=12, stroke_fill=(8, 14, 36, 255))
    a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return np.clip(a, 0, 255).astype(np.uint8)
PI._b_img = _b_img; PI._BC.clear()
def blade_of(i, seed=0):
    rg = np.random.default_rng(i * 53 + seed * 17); v = int(rg.integers(21, 88)); return str(v), PI.ICEH
_set('blade_of', blade_of)

# ------------------------------------------------------------------ force beam (replaces lightning) + hammers
def seg(b, a, c, w, col, emis=.9, fog=.1): PV.seg(b, a, c, w, col, emis, fog)
def zap(b, a, c, t, w=.12, col=GLD, core='#FFFFFF', n=7, amp=.35, forks=2, seed=0):
    """a straight shimmering force beam a -> c with shock rings travelling along it (no lightning zig-zag)"""
    a = np.array(a, np.float32); c = np.array(c, np.float32); d = c - a; L = float(np.linalg.norm(d))
    if L < .05: return
    wob = 1 + .15 * math.sin(t * 50 + seed); PV.seg(b, a, c, w * 1.0 * wob, col, .5, .1); PV.seg(b, a, c, w * .55, core, 1., .05)
    yv = d / L; xv = np.cross(yv, [0, 0, 1.]); n_ = np.linalg.norm(xv); xv = xv / n_ if n_ > 1e-3 else np.array([1., 0, 0], np.float32); zv = np.cross(xv, yv)
    R_ = np.stack([xv, yv, zv], 1).astype(np.float32)
    for k in range(4):
        u = (t * 2.2 + k / 4 + seed * .13) % 1.; q = a + d * u; r = w * (1.7 + 1.1 * math.sin(u * math.pi))
        b.add(tuple(q), (r, w * .22, r), col, R=R_, mesh=CYL, emis=.45, fog=.1)
_set('zap', zap)
def ring(b, c, r, col=GLD, th=.06, emis=.85):
    """flat shock ring (thin ring of small boxes)"""
    n = max(10, int(r * 10))
    for i in range(n):
        a = i / n * 2 * math.pi; b.addM(T((c[0] + math.cos(a) * r, c[1], c[2] + math.sin(a) * r)) @ Rm(rotY(-a)) @ Sc((th, th, r * 2 * math.pi / n * 1.05)), col, emis=emis, fog=.1)
BROKE = [0.]                                                   # 1 = every hammer in town is only a haft
def sword(b, hand, s=1., glow=.6, col=GLD, edge=GLD2, broken=0.):
    """a storm hammer: wooden haft + stone head with a glowing band; SWING (head up) rings a gold shock ring; broken = only the haft"""
    broken = max(broken, BROKE[0]); M = hand @ T((0, -.10 * s, 0))
    b.addM(M @ T((0, -.30 * s, 0)) @ Sc((.07 * s, .72 * s, .07 * s)), '#8A5A34', mesh=CYL)
    if broken > .5:
        b.addM(M @ T((0, -.68 * s, 0)) @ Rm(rotZ(.4)) @ Sc((.09 * s, .1 * s, .09 * s)), '#6B4A2E', mesh=WEDGE); return pt(M, (0, -.66 * s, 0))
    H_ = M @ T((0, -.72 * s, 0))
    b.addM(H_ @ Sc((.52 * s, .30 * s, .30 * s)), '#5C6684', mesh=RBOX); b.addM(H_ @ Sc((.20 * s, .32 * s, .32 * s)), col, mesh=RBOX, emis=.35 + .35 * glow)
    for sx in (-1, 1): b.addM(H_ @ T((sx * .27 * s, 0, 0)) @ Sc((.03 * s, .26 * s, .26 * s)), edge, mesh=RBOX, emis=.6 * glow)
    tip = pt(H_)
    if PI.SWING[0] > 0 and tip[1] - pt(M)[1] > .35 * s:
        u = (PI.TIME[0] * 2.4 + tip[0] * .7) % 1.; ring(b, (tip[0], tip[1], tip[2]), .25 + 1.2 * u, col, .05, .9 * (1 - u))
    return tip
_set('sword', sword)
def frost(b, p, t, t0, col=GLD2, n=10, r=1.0):
    u = t - t0
    if u < 0 or u > .5: return
    rg = np.random.default_rng(int(t0 * 37) % 9999)
    for i in range(n):
        a = rg.uniform(0, 2 * math.pi); v = rg.uniform(.4, 1.) * r * u / .5; up = rg.uniform(.2, 1.3) * u; s = .06 * (1 - u / .5) + .015
        b.add((p[0] + math.cos(a) * v, p[1] + up, p[2] + math.sin(a) * v), (s, s, s), col, mesh=SPH, emis=1., fog=.1)
_set('frost', frost)
def shards(b, p, t, t0, n=14, r=1.6, col=GLD):
    """a hammer head bursting into stone chunks + glowing bits"""
    u = t - t0
    if not (0 <= u < 1.0): return
    rg = np.random.default_rng(int(t0 * 31) % 9999)
    for i in range(n):
        a = rg.uniform(0, 6.28); e = rg.uniform(-.2, 1.); v = r * (.4 + .6 * rg.random()) * (1 - math.exp(-u * 5)); s = (.08 + .12 * rg.random()) * (1 - u * .6)
        q = (p[0] + math.cos(a) * v, p[1] + e * v * .7 - 2.5 * u * u, p[2] + math.sin(a) * v)
        b.addM(T(q) @ Rm(rotY(i + u * 6)) @ Rm(rotX(i * .7 + u * 9)) @ Sc((s, s, s)), col if i % 3 == 0 else '#5C6684', mesh=RBOX, emis=.7 if i % 3 == 0 else 0., fog=.1)
_set('shards', shards)

# ------------------------------------------------------------------ the feather (Jake) + the giant feather
def flame(b, p, h, t, w=None, seed=0):
    """a glowing lilac feather-wisp of height h (replaces the candle flame): a flat curved vane + white shaft, swaying"""
    if h <= .01: return
    w = w or h * .42; sway = .18 * math.sin(t * 3.1 + seed * 1.7); M = T(p) @ Rm(rotY(seed * 1.3 + t * .4)) @ Rm(rotZ(sway))
    b.addM(M @ Sc((w, h, w * .16)), LIL, mesh=PV.TEAR, emis=.26, fog=.05)
    b.addM(M @ T((0, h * .05, 0)) @ Sc((w * .6, h * .8, w * .2)), LIL2, mesh=PV.TEAR, emis=.34, fog=.05)
    b.addM(M @ T((0, h * .45, 0)) @ Sc((w * .05, h * .95, w * .05)), '#FFFFFF', mesh=CYL, emis=.6, fog=.05)
_set('flame', flame)
def barbs(b, M, w, h, n, col, th, z, emis=0., fog=.05):
    """the slanted barbs that make a flat drop read as a feather (M = the vane's frame, w x h = its size)"""
    for i in range(n):
        y = .13 + .66 * i / max(1, n - 1); hw = float(np.interp(y + .05, [0, .1, .3, .5, .7, .9, 1.], [.12, .30, .47, .42, .28, .10, 0.]))
        for sx in (-1, 1):
            L = .84 * hw * w / math.sin(.8); b.addM(M @ T((0, h * y, 0)) @ Rm(rotZ(-sx * .8)) @ T((0, L / 2, 0)) @ Sc((th, L, z)), col, mesh=RBOX, emis=emis, fog=fog)
def _feather(b, M, s, col='#FFFFFF', emis=.08, limp=0.):
    """a feather along local +y from M (length ~.7*s): vane (TEAR, flattened) + quill"""
    Mv = M @ Rm(rotX(-1.2 * limp)) @ Rm(rotZ(.25 * limp))
    b.addM(Mv @ T((0, -.06 * s, 0)) @ Sc((.05 * s, .26 * s, .05 * s)), '#E8E2D6', mesh=CYL, emis=emis)
    b.addM(Mv @ T((0, .06 * s, 0)) @ Sc((.30 * s, .68 * s, .06 * s)), col, mesh=PV.TEAR, emis=emis)
    b.addM(Mv @ T((0, .38 * s, .0)) @ Sc((.012 * s, .62 * s, .07 * s)), '#D8D0E8', mesh=RBOX, emis=emis)
    barbs(b, Mv @ T((0, .06 * s, 0)), .30 * s, .68 * s, 6, _mix(col, '#7A5CB0', .42), .011 * s, .066 * s, emis * .5)
    return pt(Mv, (0, .72 * s, 0))
def icicle(b, hand, glow=0., s=1., snap=0., drip=0.):
    """Jake's feather held up in his fist: white, a lilac sheen when it glows (glow 0..1 grows it a little and adds motes); snap = it flops over
    limp and sheds fluff; drip = one bit of fluff drifting down. Returns the feather tip."""
    t = PI.TIME[0]; s = s * 1.3 * PV.CS[0] * (1 + .25 * glow); h_ = pt(hand, (0, -.04, 0))
    M = T((h_[0], h_[1] + .05, h_[2])) @ Rm(rotZ(.12 * math.sin(t * 2.3)))
    col = _mix('#F4F1FA', '#C88BFF', glow) if glow > .02 else '#F4F1FA'
    tip = _feather(b, M, s, col, .06 + .20 * glow, limp=min(1., snap))
    if glow > .05:
        for k in range(10):
            a = t * 2.5 + k * .63; v = (k * .29 + t * .8) % 1.; b.add((h_[0] + math.sin(a) * .28 * s, h_[1] + .1 + v * 1.0 * s, h_[2] + math.cos(a) * .28 * s), (.03 * s,) * 3, LIL if k % 2 else LIL2, mesh=SPH, emis=.9 * glow, fog=.1)
    if snap:
        for k in range(5): u = (t * .5 + k / 5) % 1.; q = .03 + .03 * u; b.add((tip[0] + .25 * math.sin(u * 6 + k) * u, tip[1] - .2 - 1.4 * u, tip[2] + .1 * k * u), (q, q, q), '#F4F1EA', mesh=SPH, fog=.1)
    if drip > 0: b.add((h_[0] + .2 * math.sin(drip * 6), h_[1] + .6 * s - 1.2 * drip, h_[2] + .05), (.04, .04, .04), '#FFFFFF', mesh=SPH)
    return tip
_set('icicle', icicle)
def big_blade(b, base, yaw, pitch, L=60., w=4., k=1., t=0.):
    """the giant feather: grows k 0..1 out of his fist, L m long, glowing lilac, with a white quill and swirling wind motes"""
    if k <= .01: return None
    M = T(base) @ Rm(rotY(yaw)) @ Rm(rotX(pitch)) @ Rm(rotY(1.05 * max(0., 1. - abs(pitch) / .9))); LL = L * k; W_ = w * 2.1 * min(1., .3 + k)
    b.addM(M @ T((0, LL * .02, 0)) @ Sc((W_, LL, W_ * .14)), LIL, mesh=PV.TEAR, emis=.24, fog=.03)
    b.addM(M @ T((0, LL * .06, 0)) @ Sc((W_ * .62, LL * .85, W_ * .18)), LIL2, mesh=PV.TEAR, emis=.30, fog=.03)
    b.addM(M @ T((0, LL * .48, 0)) @ Sc((W_ * .05, LL * .96, W_ * .05)), '#EBD6FF', mesh=CYL, emis=.3, fog=.03)
    barbs(b, M @ T((0, LL * .02, 0)), W_, LL, 11, LILD, W_ * .022, W_ * .19, .12, .03)
    rg = np.random.default_rng(7)
    for i in range(40):
        u = (rg.random() + t * .35) % 1.; a = rg.uniform(0, 6.28) + t * 2.; r = W_ * (.5 + .6 * rg.random()) * math.sin(math.pi * min(1., u * 1.1))
        q = pt(M, (math.cos(a) * r, LL * u, math.sin(a) * r * .5)); sz = .25 + .35 * rg.random()
        b.add(q, (sz, sz, sz), LIL2 if i % 3 else '#FFFFFF', mesh=SPH, emis=.45, fog=.05)
    return pt(M, (0, LL, 0))
_set('big_blade', big_blade)
CLOUD = ('#FFFFFF', '#E6EEF8', '#CCD8EA')
def snow_burst(b, p, t, t0, k=1., n=20, r=2.0, rise=1.4, col=CLOUD):
    u = t - t0
    if u < 0 or u > 1.4: return
    rg = np.random.default_rng(int(t0 * 10) % 999)
    for i in range(n):
        a = rg.uniform(0, 2 * math.pi); e = rg.uniform(-.3, 1.); v = r * (.4 + .6 * rg.random()) * (1 - math.exp(-u * 4)); s = (.14 + .24 * rg.random()) * k * (1 + .8 * u) * max(0., 1 - u / 1.4)
        b.add((p[0] + math.cos(a) * v, p[1] + e * .3 + u * rise * rg.random(), p[2] + math.sin(a) * v), (s, s, s), col[i % 3], mesh=SPH, fog=.4)
_set('snow_burst', snow_burst)

# ------------------------------------------------------------------ the Sky Stone (plaza symbol): a floating rock with a gold crystal, orbiting stones
def glacier_heart(b, t, lit=1., dark=0., crack=0., shards=0., glow=0., gift=0., **kw):
    x, y, z = PR.TW; gl = max(0., lit * (1 - .6 * dark)); bob = .25 * math.sin(t * 1.3); yy = y + 8.2 + bob
    b.add((x, y + .45, z), (4.6, .9, 4.6), '#EDE6D6', mesh=CYL); b.add((x, y + .92, z), (4.0, .06, 4.0), GLD, mesh=CYL, emis=.3 * gl)
    b.addM(T((x, yy - .9, z)) @ Rm(rotX(math.pi)) @ Sc((2.6, 2.6, 2.6)), '#8D8A96', mesh=PV.TEAR)           # inverted rock (point down)
    b.addM(T((x, yy - .1, z)) @ Sc((2.7, .5, 2.7)), '#7BC86C', mesh=SPH)                                     # grassy top
    c = (x, yy + 1.5, z); b.addM(T((x, yy + .2, z)) @ Rm(rotY(t * .5)) @ Sc((1.1, 2.6, 1.1)), '#FFE07A' if gl > .2 else '#8A8470', mesh=WEDGE, emis=.55 * gl, fog=.1)
    b.add(c, (1.2, 1.2, 1.2), '#FFF4C8' if gl > .2 else '#7A7666', mesh=SPH, emis=.8 * gl, fog=.1)
    for k in range(6):
        a = t * .7 + k * 1.047; b.addM(T((x + math.cos(a) * 3.6, yy + .6 * math.sin(a * 2), z + math.sin(a) * 3.6)) @ Rm(rotY(a)) @ Sc((.6, .5, .5)), '#9A96A4', mesh=RBOX)
    if gl > .3 and not dark:
        u = (t * .8) % 1.; ring(b, (x, yy + .2, z), 1.5 + 5 * u, GLD, .08, .8 * (1 - u))
    if glow > .02:
        for k in range(3): zap(b, c, (x + (k - 1) * .7, y + 1.2, z + 1.5), t, .10 * glow, GLD, seed=k + 9)
_set('glacier_heart', glacier_heart)
def heart_top(): return (PR.TW[0], PR.TW[1] + 9, PR.TW[2])
PI.heart_top = heart_top

# ------------------------------------------------------------------ the sky city (static)
class BR(B):
    """recolours the plaza set: cream stone stays, red carpet -> royal blue, wood -> white/teal"""
    MAP = {'#C0262E': '#2457D6', '#E8C25A': '#FFD447', '#9C6B43': '#E9E4DA', '#6E4426': '#2E7D7A', '#C9925E': '#FFB347', '#7A5233': '#D8D2C6', '#5A3A22': '#2E7D7A', '#A0703F': '#E9E4DA'}
    def addM(s, M, col, *a, **k):
        if isinstance(col, str): col = s.MAP.get(col.upper(), col)
        if 'col2' in k: k['col2'] = s.MAP.get(k['col2'].upper(), k['col2'])
        return super().addM(M, col, *a, **k)
WALLS = ('#F4F1EA', '#EDE6D6', '#F7F2E6', '#E9E2D2'); ROOFS = ('#2E9C9A', '#E86A4A', '#3E7FD6', '#E8A33A')
def house(st, x, z, w, d, h, i, face):
    st.add((x, h / 2, z), (w, h, d), WALLS[i % 4], mesh=RBOX, fog=.8)
    st.addM(T((x, h + .9, z)) @ Rm(rotY(math.pi / 2 if face else 0.)) @ Sc((d + .5 if face else w + .5, 1.8, w + .5 if face else d + .5)), ROOFS[i % 4], mesh=WEDGE, fog=.8)
    for k in range(int(h / 2.6)):
        for j in (-1, 1): st.add((x + face * (w / 2 + .01), 1.9 + k * 2.6, z + j * d * .25), (.05, 1.0, .8), '#6FB8E8', emis=.08, fog=.7)
    st.add((x + face * (w / 2 + .02), 1.0, z), (.05, 2.0, 1.1), '#2E7D7A')
def island(st, p, r, h=None, tree=True, seed=0):
    """a floating island far off: inverted rock, green top, a tiny house"""
    h = h or r * 1.3; x, y, z = p
    for q in AVOID:
        if math.hypot(x - q[0], z - q[1]) < q[2] + r: return
    st.addM(T((x, y - h * .55, z)) @ Rm(rotX(math.pi)) @ Sc((r * 2, h, r * 2)), '#9A92A0', mesh=PV.TEAR, fog=1.)
    st.add((x, y, z), (r * 2.05, r * .35, r * 2.05), '#7BC86C', mesh=SPH, fog=1.)
    if tree: st.add((x + r * .3, y + r * .45, z), (r * .5, r * .6, r * .5), WALLS[seed % 4], mesh=RBOX, fog=1.); st.addM(T((x + r * .3, y + r * .9, z)) @ Sc((r * .6, r * .35, r * .6)), ROOFS[seed % 4], mesh=WEDGE, fog=1.)
def sky_dress(st, c=(0, 0, -20), R0=70, R1=150, n=26, seed=3):
    rg = np.random.default_rng(seed)
    for k in range(n):
        a = rg.uniform(0, 6.28); R = rg.uniform(R0, R1); island(st, (c[0] + math.sin(a) * R, rg.uniform(-6, 40), c[2] + math.cos(a) * R), rg.uniform(3, 9), seed=k)
    for k in range(60):                                                    # the sea of clouds far below
        a = rg.uniform(0, 6.28); R = rg.uniform(R0 * .8, R1 * 1.4); s = rg.uniform(8, 22); st.add((c[0] + math.sin(a) * R, -14 + rg.uniform(-3, 3), c[2] + math.cos(a) * R), (s * 1.6, s * .5, s), CLOUD[k % 3], mesh=SPH, fog=.9)
STREET = []
AVOID = [(0., -151.5, 55.), (PI.LAKE[0], PI.LAKE[2] + 15., 45.)] + [(0., z_, 32.) for z_ in range(-110, 70, 20)]
def _plan():
    r = np.random.default_rng(6)
    for s in (-1, 1):
        z = -90.
        while z < 50:
            d = float(r.uniform(7, 10)); h = float(r.uniform(5., 8.)); STREET.append((s * 10.4, z + d / 2, d - .7, h, int(r.integers(30)), -s)); z += d
_plan()
def ice_town(seed=6, z0=-90, z1=50):
    st = B(); r = np.random.default_rng(9)
    st.add((0, -.5, -60), (60, 1, 700), '#C9C1B0'); st.add((0, .01, -20), (9, .04, 140), '#D9D2C2', pat='tiles', col2='#C4BCAA')
    for s in (-1, 1):
        st.add((s * 6., .08, -20), (3., .16, 140), '#EDE6D6', pat='tiles', col2='#D8D0C0'); st.add((s * 4.55, .1, -20), (.14, .22, 140), '#FFD447', emis=.1)
        st.add((s * 30, -.5, -20), (24, 1, 160), '#7BC86C')
    for x, z, d, h, i, f in STREET: house(st, x + (-f) * 3.2, z, 6.4, d, h, i, f)
    for k in range(30):                                                    # towers behind the first row
        s = 1 if k % 2 else -1; x = s * r.uniform(26, 50); z = 50 - k * 8.6; h = r.uniform(10, 24); w = r.uniform(5, 8)
        st.add((x, h / 2, z), (w, h, w), WALLS[k % 4], mesh=CYL, fog=1.); st.addM(T((x, h + w * .6, z)) @ Sc((w * 1.1, w * 1.3, w * 1.1)), ROOFS[k % 4], mesh=PV.TEAR, fog=1.)
    sky_dress(st, (0, 0, -20), 80, 170, 22, 5)
    return st
_set('ice_town', ice_town)
def neon(b, k=1., near=None): return None
PV.neon = neon
def glacier(b):
    """the city wall (north, behind the plaza): white stone with gold trim and battlements"""
    x, _, z = GLACW; b.add((x, 5.5, z), (260, 11, 5), '#EDE6D6', mesh=RBOX, fog=.5, tex=.12, texres=2.)
    for k in range(27): b.add((x - 130 + k * 10, 11.8, z), (4, 1.8, 5), '#F4F1EA', mesh=RBOX, fog=.5)
    b.add((x, 9.6, z + 2.6), (260, .3, .1), GLD, emis=.3, fog=.4)
GLACW = PV.GLACW
_set('glacier', glacier); PI.glacier_glow = lambda *a, **k: None

# ------------------------------------------------------------------ OUTSIDE the wall: THE EDGE (bare rock ledge, then the drop into the clouds)
OUT = PI.LAKE; WH = PV.WH
OLAMPS = [(OUT[0] + s * (3.2 + (k % 3) * 1.6), 0., OUT[2] + 13.5 + k * 2.4) for k in range(6) for s in (-1, 1)]
def outside(b):
    x, _, z = OUT
    b.add((x, -.05, z + 16), (90, .1, 34), '#5E5A58', tex=.18, texres=3.); b.add((x, -.04, z - 16), (120, .1, 30), '#D9D2C2')
    b.addM(T((x, -9, z + 33)) @ Sc((90, 18, 3)), '#7A746E', mesh=RBOX, fog=.4)                             # the cliff edge
    for s in (-1, 1):
        b.add((x + s * 32.6, WH / 2, z), (60, WH, 3), '#EDE6D6', mesh=RBOX, tex=.12, texres=2.)
        for k in range(12): b.add((x + s * (4.6 + k * 4.6), WH + .45, z + 1.2), (2.4, .9, .5), '#F4F1EA', mesh=RBOX)
        b.add((x + s * 32.6, WH - 1.2, z + 1.56), (60, .22, .08), GLD, emis=.35, fog=.3)
        b.add((x + s * 3.0, WH / 2 + .2, z + .1), (1.0, WH + 1.2, 3.8), '#F7F2E6', mesh=RBOX); b.add((x + s * 3.0, WH / 2, z + 2.05), (.25, WH - .6, .08), GLD, emis=.35)
    b.add((x, WH - .6, z + .1), (6.2, 2.6, 3.6), '#F4F1EA', mesh=RBOX)
    rg = np.random.default_rng(4)
    for k in range(22):                                                     # the city's towers behind the wall
        xx = x - 55 + k * 5.2; h = rg.uniform(13, 26); zz = z - rg.uniform(12, 30)
        b.add((xx, h / 2, zz), (4.2, h, 4.2), WALLS[k % 4], mesh=CYL, fog=.6); b.addM(T((xx, h + 2.4, zz)) @ Sc((4.6, 5.0, 4.6)), ROOFS[k % 4], mesh=PV.TEAR, fog=.6)
    for k in range(30):                                                     # loose rocks on the ledge
        a = rg.uniform(-40, 40); zz = z + rg.uniform(6, 30); s = rg.uniform(.4, 1.6)
        if abs(a) < 6.5: continue
        b.add((x + a, s * .3, zz), (s * 1.5, s, s * 1.2), '#4E4A48', mesh=RBOX if k % 2 else SPH, fog=.8)
    for k in range(70):                                                     # the sea of clouds below the edge
        a = rg.uniform(-120, 120); zz = z + rg.uniform(40, 160); s = rg.uniform(6, 18); b.add((x + a, -10 + rg.uniform(-2, 2), zz), (s * 1.7, s * .55, s), CLOUD[k % 3], mesh=SPH, fog=.9)
    sky_dress(b, (x, 0, z + 60), 70, 160, 16, 8)
_set('frozen_lake', outside); PV.outside = outside
def olamps(b, t, k=0.):
    """the loose rocks of the Edge float up one after another (k 0..1), glowing lilac underneath; returns lights"""
    L = []
    for i, p in enumerate(OLAMPS):
        on = max(0., min(1., k * 7 - i // 2)); y = .35 + 3.2 * (1 - (1 - on) ** 2) + .15 * math.sin(t * 2 + i) * on
        s = .8 + .35 * (i % 3); b.addM(T((p[0], y, p[2])) @ Rm(rotY(i + t * .3 * on)) @ Sc((s * 1.4, s, s * 1.2)), '#A39BB0', mesh=RBOX)
        if on > .1:
            b.add((p[0], y - s * .56, p[2]), (s * 1.25, .16, s * 1.25), LIL, mesh=CYL, emis=.75 * on, fog=.05)
            if len(L) < 8: L.append(((p[0], y - .7, p[2]), 7.5, (1.0 * on, .5 * on, 1.7 * on)))
    return L
_set('olamps', olamps)
def gate(b, k=0., bolt=0., t=0.):
    """the white-and-gold iron gate: k 0 = shut, 1 = raised; bolt>0 = Dax's crimson force crackles across it"""
    x, _, z = OUT; y0 = 5.6 * k
    for i in range(7):
        xx = x - 2.1 + i * .7; b.add((xx, y0 + 3.0, z + .3), (.11, 6.0, .11), '#D9C27A', mesh=CYL, emis=.05)
        b.add((xx, y0 + .1, z + .3), (.14, .5, .14), '#D9C27A', mesh=WEDGE)
    for j in range(4): b.add((x, y0 + .9 + j * 1.5, z + .3), (4.8, .11, .13), '#C9B068', emis=.05)
    if bolt > 0:
        for i in range(3): zap(b, (x - 2.2, y0 + .8 + i * 1.8, z + .7), (x + 2.2, y0 + 1.0 + i * 1.7, z + .7), t, .10 * bolt, CRM, seed=i)
_set('gate', gate)
def city_glow(b, k=1.): b.add((OUT[0], 2.8, OUT[2] - 9.), (6., 5.6, .1), '#F2E2B0', emis=.12 * k, fog=0.)
_set('city_glow', city_glow)
def soup(b, p, t):
    """a folded blanket bundle passed through the bars (replaces the soup)"""
    b.add((p[0], p[1] + .02, p[2]), (.55, .22, .4), '#E2574C', mesh=RBOX); b.add((p[0], p[1] + .14, p[2]), (.5, .06, .36), '#F4F1EA', mesh=RBOX)
_set('soup', soup)
_SG = {}
def sign_img(txt):
    """a painted wall sign (white board, gold frame, navy letters)"""
    if txt not in _SG:
        im = Image.new('RGBA', (1080, 300), (246, 242, 232, 255)); d = ImageDraw.Draw(im); d.rounded_rectangle([14, 14, 1066, 286], 40, outline=(230, 170, 40, 255), width=16)
        f = ImageFont.truetype(FBL, 104); bb = f.getbbox(txt)
        while bb[2] - bb[0] > 960: f = ImageFont.truetype(FBL, f.size - 4); bb = f.getbbox(txt)
        d.text((540 - (bb[2] + bb[0]) / 2, 150 - (bb[3] + bb[1]) / 2), txt, font=f, fill=(26, 40, 90, 255)); _SG[txt] = np.array(im)
    return _SG[txt]
_set('sign_img', sign_img)
def sets_ice():
    st = ice_town(); sh = BR(); h0, t0 = PRG.hall, PRG.town_ring; PRG.hall = PV._no_hall; PRG.town_ring = lambda b: None
    try: PRG.square(sh); PRG.vip_box(sh)
    finally: PRG.hall, PRG.town_ring = h0, t0
    st.extend(sh); r = np.random.default_rng(12)
    for k in range(9):                                                      # white towers with coloured roofs around the plaza
        for s in (-1, 1):
            p = PRG.qp(s * (24 + r.uniform(0, 3)), 0, -14 + k * 6.4); h = r.uniform(7, 14); w = 5.6
            st.add((p[0], h / 2, p[2]), (w, h, w), WALLS[(k + (s > 0)) % 4], mesh=CYL, fog=.7); st.addM(T((p[0], h + 2.8, p[2])) @ Sc((w * 1.1, 6., w * 1.1)), ROOFS[(k * 2 + (s > 0)) % 4], mesh=PV.TEAR, fog=.7)
            for j in range(int(h / 2.6)): st.add((p[0] - s * 2.82, 2 + j * 2.6, p[2]), (.05, 1., 1.4), '#6FB8E8', emis=.08, fog=.5)
    for k in range(9):
        p = PRG.qp(-34 + k * 8.5, 0, -34 - 4 * (k % 2)); h = r.uniform(10, 18)
        if abs(p[0]) < 9: continue
        st.add((p[0], h / 2, p[2]), (6, h, 6), WALLS[k % 4], mesh=CYL, fog=.7); st.addM(T((p[0], h + 3., p[2])) @ Sc((6.6, 6.5, 6.6)), ROOFS[k % 4], mesh=PV.TEAR, fog=.7)
    sky_dress(st, PRG.qp(0, 0, 0), 70, 150, 20, 11)
    glacier(st); outside(st); return st
_set('sets_ice', sets_ice)
def _no_hall(b):
    """a white arch gate with a gold band instead of the columned hall"""
    for sx in (-1, 1): b.add(PRG.qp(sx * 9, 4.5, -19), (3, 9, 3), '#EDE6D6', mesh=RBOX)
    b.add(PRG.qp(0, 9.6, -19), (22, 1.6, 3), '#F4F1EA', mesh=RBOX)
    b.add(PRG.qp(0, 9.6, -17.4), (18, .35, .1), GLD, emis=.3)
PV._no_hall = _no_hall

# ------------------------------------------------------------------ the CLOUD TITAN
STM, STM2, STE = '#5B6A8E', '#8796B8', '#FFE14A'
def titan(b, p, yaw, s=3.0, eye_k=1., arms=None, walk=0., lean=0., crumble=0., t=0., head=(0., 0.), mouth=None, bow=None, lit=None, belly=None, grow=None):
    """the Cloud Titan: a storm-grey stone giant (PB.mech body) wrapped in thunderclouds, yellow eyes on the FRONT of its face.
    crumble 0..1 = it blows apart into clouds"""
    bw = PV.BOW[0] if bow is None else bow
    if crumble >= 1: return None
    if crumble > 0:
        rg = np.random.default_rng(5); top = 16 * s / 3
        for i in range(70):
            q = (p[0] + rg.uniform(-3, 3) * s / 3 * (1 + 2.5 * crumble), max(.4, top * rg.random() + 6 * crumble * rg.uniform(-.3, 1.)), p[2] + rg.uniform(-2, 2) * s / 3 * (1 + 2 * crumble))
            c = rg.uniform(.8, 1.8) * s / 3 * (1 - .5 * crumble)
            b.add(q, (c * 1.4, c, c * 1.2), CLOUD[i % 3] if i % 4 else STM2, mesh=SPH, fog=.3)
        return None
    o = PB.mech(b, p, yaw, s, body=STM, trim=STM2, eye=STE, eye_k=eye_k, arms=arms, walk=walk, lean=lean + .25 * bw, head=head, chest='#B9C6E4')
    rg = np.random.default_rng(3)
    for nm in ('shoulder_l', 'shoulder_r'):                                 # thunderclouds on its shoulders + head
        q = o[nm]
        for k in range(5): a = k * 1.3 + t * .4; b.add((q[0] + math.cos(a) * .7 * s, q[1] + .35 * s + .2 * s * math.sin(a * 2), q[2] + math.sin(a) * .5 * s), (.75 * s, .5 * s, .6 * s), CLOUD[k % 3] if k % 2 else '#AEB9D0', mesh=SPH, fog=.3)
    for k in range(10):
        a = k * .63 + t * .3; r = 1.1 * s; b.add(pt(o['root'], (math.cos(a) * r / s, .3 + .15 * math.sin(a * 3 + t), math.sin(a) * r / s)), (.9 * s, .4 * s, .7 * s), CLOUD[k % 3], mesh=SPH, fog=.35)
    if int(t * 3) % 4 == 0:                                                   # a crackle of storm light across the chest
        ch = pt(o['root'], (0, 2.6, .5)); zap(b, ch, (ch[0] + .8 * s, ch[1] + .6 * s, ch[2] + .2), t, .05 * s, '#FFF6B0', seed=int(t * 3))
    o['mouth'] = o['eye']; o['belly'] = pt(o['root'], (0, 2.4, .6)); o['top'] = pt(o['root'], (0, 5.2, 0))
    return o
_set('titan', titan)

# ------------------------------------------------------------------ cast
_strip = PV._strip
def jake(b, p, yaw, icicle_=None, glow=0., snap=0., drip=0., **kw):
    a_ = dict(kw.get('arms') or {})
    if 'r' in a_ and a_['r'][0] < -.8: a_['r'] = (a_['r'][0], max(.10, a_['r'][1])); kw['arms'] = a_
    o = char(b, p, yaw, 'me', **_strip(kw))
    if icicle_ is None: icicle_ = PI.HOLD[0]
    o['icicle'] = icicle(b, o['r'], glow, 1., snap, drip) if icicle_ else pt(o['r'])
    return o
_set('jake', jake)
def emma(b, p, yaw, sword_=True, **kw):
    o = char(b, p, yaw, 'sis', **_strip(kw))
    if sword_ and PI.ON[0]: o['sword'] = sword(b, o['r'], .8, .5)
    return o
_set('emma', emma)
def viktor(b, p, yaw, sword_k=1., broken=0., **kw):
    """Dax Thorne (GRAV 99): black hair, printed crimson coat over black, gold shoes, a huge crimson storm hammer"""
    o = PI._person0(b, p, yaw, 'viktor', **_strip(kw))
    if sword_k > 0: o['sword'] = sword(b, o['r'], 1.35, .9, CRM, CRM2, broken)
    return o
_set('viktor', viktor)
def sven(b, p, yaw, chisel=True, **kw): return PI._person0(b, p, yaw, 'sven', **_strip(kw))
_set('sven', sven)
