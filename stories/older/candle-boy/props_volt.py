"""Candle Boy kit (22 Dec 2026): Voltara, a neon city behind a giant wall. Everyone puts a hand on the Storm Tower and gets LIGHTNING (a glowing
zig-zag bolt in the hand, a VOLT pill over the head). Jake got a candle: VOLT 0, 'Candle Boy'. Rival Kane Rook (VOLT 99, acid-green bolts). Outside
the wall lives the NIGHT EATER (huge black round-bodied monster, two slanted red eyes on the FRONT, a mouth full of teeth, glowing swallowed lights
in its belly). RE-SKINS props_ice at import (PI.sword -> bolt, PI.icicle -> candle, PI.big_blade -> pillar of fire, PI.titan -> Night Eater ...),
so the ICE beats keep working; the new VOLT beats in zth.py use it too. All characters are Roblox avatars (look dicts only, no added blocks).
State (set per frame by the film): LIGHTS[0] 0..1 city lights (street by street), GROW[0] Eater size, MOUTH[0], BOW[0], LIT[0], BELLY[0]."""
import math, numpy as np
import props_ice as PI
from props_ice import *          # noqa
import props_ring as PRG
import props_rz as PR
import props_gh as G
import adult as A
import kit2
from PIL import Image, ImageDraw, ImageFont

FLM, FLM2, FLMR = '#FF8A14', '#FFD98A', '#F2420E'     # Jake: candle fire
CY, CY2 = '#3FD8FF', '#D8FAFF'                        # everyone's lightning
LIM, LIM2 = '#5BDB0A', '#D8FF9A'                      # Kane's lightning
RED = '#FF2A2A'
PI.AUR, PI.AUR2 = FLM, FLM2
PI.ICE, PI.ICE2, PI.ICED = CY, CY2, '#1E9AD0'
PI.VIO, PI.VIO2 = LIM, LIM2
PI.ICEH, PI.TOPH, PI.ZEROH, PI.MAXH = (110, 226, 255), (178, 255, 80), (255, 74, 66), (255, 196, 70)
CS = [1.]          # candle size multiplier
LIGHTS, GROW, MOUTH, BOW, LIT, BELLY = [1.], [1.], [0.], [0.], [0.], [0.]
A.LOOKS.update({
 'viktor': dict(skin='#F2D2B8', hair='#F6E7A8', hs='classic', top='#15171C', top2='#000000', tpat=None, pants='#1B1E26', ppat=None, sleeves='long', coat='#6CC21E', shoe='#D8FF6A', sole='#15171C'),
 'sven': dict(skin='#E6B898', hair='#EDEDF0', hs='bald', top='#F2E2B8', top2='#000000', tpat=None, pants='#5A4636', ppat=None, sleeves='long', coat='#8A4A2A'),
})
for k_, (tp, pn) in dict(c1=('#FF5FA2', '#2A2550'), c2=('#2FB7E8', '#1E2238'), c3=('#F5D547', '#33305A'), c4=('#FF8A3D', '#26284A'), c5=('#8B6BFF', '#1D1F36'),
                         c6=('#38D6B0', '#2B2A52'), c7=('#F25F5C', '#24264A'), c8=('#D8DEEE', '#3A3C66')).items():
    A.LOOKS[k_] = dict(A.LOOKS[k_], top=tp, pants=pn)
A.LOOKS['c2']['coat'] = '#2F4FD0'; A.LOOKS['c5'].update(tpat='stripes', top2='#E8DCFF'); A.LOOKS['c8']['coat'] = '#C23A8E'
def _mix(a, b_, k):
    k = max(0., min(1., k)); a, b_ = a.lstrip('#'), b_.lstrip('#')
    return '#' + ''.join('%02X' % int(int(a[i:i + 2], 16) * (1 - k) + int(b_[i:i + 2], 16) * k) for i in (0, 2, 4))

# ------------------------------------------------------------------ VOLT pills
FBL = PI.FBL
def _b_img(txt, col):
    f = ImageFont.truetype(FBL, 150); s = txt if txt == 'MAX' else f'VOLT {txt}'; bb = f.getbbox(s, stroke_width=12); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    iw = 120; w, h = int(40 + iw + 24 + tw + 60), int(max(th, 150) + 70)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cy = h // 2; cx = 40 + 58
    d.rounded_rectangle([4, 4, w - 4, h - 4], h // 2 - 4, fill=(22, 14, 44, 230), outline=col + (255,), width=10)
    if txt in ('0', 'MAX'):          # a candle
        d.rectangle([cx - 20, cy - 8, cx + 20, cy + 62], fill=(238, 226, 200, 255))
        if txt == 'MAX': d.polygon([(cx, cy - 92), (cx + 36, cy - 30), (cx, cy - 4), (cx - 36, cy - 30)], fill=(255, 150, 30, 255)); d.ellipse([cx - 16, cy - 46, cx + 16, cy - 8], fill=(255, 240, 170, 255))
        else: d.line([(cx, cy - 10), (cx, cy - 26)], fill=(120, 110, 130, 255), width=8); d.arc([cx - 16, cy - 66, cx + 16, cy - 30], 90, 300, fill=(170, 170, 185, 255), width=8)
    else: d.polygon([(cx + 16, cy - 74), (cx - 42, cy + 10), (cx - 4, cy + 10), (cx - 18, cy + 74), (cx + 44, cy - 16), (cx + 4, cy - 16)], fill=col + (255,))
    d.text((40 + iw + 24 - bb[0], cy - th / 2 - bb[1]), s, font=f, fill=col + (255,), stroke_width=12, stroke_fill=(14, 6, 26, 255))
    a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return np.clip(a, 0, 255).astype(np.uint8)
PI._b_img = _b_img; PI._BC.clear()
def blade_of(i, seed=0):
    rg = np.random.default_rng(i * 53 + seed * 17); v = int(rg.integers(21, 88)); return str(v), PI.ICEH
PI.blade_of = blade_of

# ------------------------------------------------------------------ lightning
def seg(b, a, c, w, col, emis=.9, fog=.1):
    a = np.array(a, np.float32); c = np.array(c, np.float32); d = c - a; L = float(np.linalg.norm(d))
    if L < .01: return
    yv = d / L; xv = np.cross(yv, [0, 0, 1.]); n = np.linalg.norm(xv)
    xv = xv / n if n > 1e-3 else np.array([1., 0, 0], np.float32); zv = np.cross(xv, yv)
    b.add(tuple((a + c) / 2), (w, L * 1.06, w), col, R=np.stack([xv, yv, zv], 1).astype(np.float32), emis=emis, fog=fog)
def zap(b, a, c, t, w=.12, col=CY, core='#FFFFFF', n=7, amp=.35, forks=2, seed=0):
    """jagged lightning a -> c, re-rolled ~14 times a second"""
    rg = np.random.default_rng(int(t * 14) * 7 + seed); a = np.array(a, np.float32); c = np.array(c, np.float32); L = float(np.linalg.norm(c - a)); P_ = [a]
    for i in range(1, n): P_.append(a + (c - a) * (i / n) + rg.uniform(-1, 1, 3) * amp * L / n)
    P_.append(c)
    for p, q in zip(P_[:-1], P_[1:]): seg(b, p, q, w, col, .75)
    for p, q in zip(P_[:-1], P_[1:]): seg(b, p + np.array([0, 0, w * .4]), q + np.array([0, 0, w * .4]), w * .55, core, 1.)
    for k in range(forks):
        p = P_[int(rg.integers(1, n))]; seg(b, p, p + rg.uniform(-1, 1, 3) * L / n * 1.1, w * .5, col, .8)
def sword(b, hand, s=1., glow=.6, col=CY, edge=CY2, broken=0.):
    """a lightning bolt held in the hand (4 zig-zag bars along the arm); SWING -> it shoots up into the sky; broken = a sad fizzle"""
    M = hand @ T((0, -.14 * s, 0))
    if broken > .5:
        for k in range(3): a = PI.TIME[0] * 20 + k * 2.1; b.add(pt(M, (.12 * math.sin(a), -.1 - .05 * k, .12 * math.cos(a))), (.05, .05, .05), col, mesh=SPH, emis=.9)
        return pt(M)
    pts = [(0, 0, 0), (.17, -.30, 0), (-.13, -.42, 0), (.06, -.95, 0)]; jit = .02 * math.sin(PI.TIME[0] * 60)
    P_ = [pt(M, (x * s + jit, y * s, z)) for x, y, z in pts]
    for (p, q), w in zip(zip(P_[:-1], P_[1:]), (.15, .13, .10)): seg(b, p, q, w * s, col, .55)
    for (p, q), w in zip(zip(P_[:-1], P_[1:]), (.07, .06, .05)): seg(b, tuple(np.array(p) + (0, 0, .06 * s)), tuple(np.array(q) + (0, 0, .06 * s)), w * s, edge, 1.)
    if PI.SWING[0] > 0 and P_[-1][1] - P_[0][1] > .45 * s:
        zap(b, P_[-1], (P_[-1][0] + .5 * math.sin(P_[0][0] * 9), P_[-1][1] + 7., P_[-1][2] - .5), PI.TIME[0], .13 * s, col, seed=int(abs(P_[0][0] * 31)))
    return P_[-1]
PI.sword = sword
def frost(b, p, t, t0, col=CY2, n=10, r=1.0):
    u = t - t0
    if u < 0 or u > .5: return
    rg = np.random.default_rng(int(t0 * 37) % 9999)
    for i in range(n):
        a = rg.uniform(0, 2 * math.pi); v = rg.uniform(.4, 1.) * r * u / .5; up = rg.uniform(.2, 1.3) * u; s = .06 * (1 - u / .5) + .015
        b.add((p[0] + math.cos(a) * v, p[1] + up, p[2] + math.sin(a) * v), (s, s, s), col, mesh=SPH, emis=1., fog=.1)
PI.frost = frost
def shards(b, p, t, t0, n=14, r=1.6, col=CY):
    u = t - t0
    if 0 <= u < .5: 
        for k in range(5): a = k * 1.26 + t0; zap(b, p, (p[0] + math.cos(a) * r * 1.2, p[1] + abs(math.sin(a)) * r, p[2] + math.sin(a) * r), t, .07 * (1 - u), col, n=4, forks=0, seed=k)
PI.shards = shards

# ------------------------------------------------------------------ the candle + the fire
import eng2 as _E2
def _tear(nu=22, na=20):
    """one smooth teardrop mesh (y 0..1, max diameter 1), registered before the engine starts: flames, tongues of fire, the giant's hood"""
    us = np.linspace(0, 1, nu); us_ = np.maximum(us, .3); rr = np.where(us < .3, .5 * np.sqrt(np.clip(1 - ((.3 - us) / .3) ** 2, 0, 1)), .5 * np.clip(1 - ((us_ - .3) / .7) ** 1.55, 0, 1) ** 1.25); V, I = [], []
    dr = np.gradient(rr, us)
    for k in range(nu):
        for a in range(na):
            th = a / na * 2 * math.pi; n = np.array([math.cos(th), -np.clip(dr[k], -6, 6), math.sin(th)]); n /= np.linalg.norm(n); V.append([rr[k] * math.cos(th), us[k], rr[k] * math.sin(th), *n])
    for k in range(nu - 1):
        for a in range(na):
            p0, p1, q0, q1 = k * na + a, k * na + (a + 1) % na, (k + 1) * na + a, (k + 1) * na + (a + 1) % na; I += [[p0, q0, p1], [p1, q0, q1]]
    return np.array(V, np.float32), np.array(I, np.uint32)
TEAR = _E2.add_mesh(*_tear())
def flame(b, p, h, t, w=None, seed=0):
    """a flame: smooth teardrop (orange skin, yellow heart, white core that peek out front and back), height h, licking (shear)"""
    if h <= .01: return
    w = w or h * .46; ph = t * 10 + seed; h = h * (1 + .06 * math.sin(ph * 1.7)); S1 = np.eye(4, dtype=np.float32); S1[0, 1] = .16 * math.sin(ph) * h / max(w, .01) * .6; S1[2, 1] = .08 * math.cos(ph * .8) * h / max(w, .01) * .6
    b.addM(T(p) @ Sc((w, h, w)) @ S1, FLM, mesh=TEAR, emis=.45, fog=.05)
    for sz in (-1, 1): b.addM(T((p[0], p[1] + h * .04, p[2] + sz * w * .20)) @ Sc((w * .66, h * .62, w * .70)) @ S1, '#FFD24A', mesh=TEAR, emis=.62, fog=.05)
    for sz in (-1, 1): b.addM(T((p[0], p[1] + h * .05, p[2] + sz * w * .34)) @ Sc((w * .36, h * .34, w * .46)) @ S1, '#FFFFFF', mesh=TEAR, emis=.75, fog=.05)
def icicle(b, hand, glow=0., s=1., snap=0., drip=0.):
    """Jake's candle: a fat cream candle in a brass dish standing upright on his fist; snap = blown out (grey smoke curl); glow 0..1 = the flame
    grows; returns the flame base point"""
    h_ = pt(hand, (0, -.06, 0)); s = s * 1.25 * CS[0]; y0 = h_[1] + .16; x, z = h_[0], h_[2]; t = PI.TIME[0]
    b.add((x, y0, z), (.36 * s, .05 * s, .36 * s), '#D9A23A', mesh=CYL, emis=.08)
    b.add((x, y0 + .20 * s, z), (.19 * s, .36 * s, .19 * s), '#FFF1D0', mesh=CYL, emis=.12)
    for a, l in ((.6, .16), (2.4, .10), (4.4, .2)): b.add((x + math.cos(a) * .09 * s, y0 + (.36 - l / 2) * s, z + math.sin(a) * .09 * s), (.06 * s, l * s, .06 * s), '#FFE3B0', mesh=SPH, emis=.1)
    b.add((x, y0 + .42 * s, z), (.025 * s, .09 * s, .025 * s), '#2A2020', mesh=CYL)
    c = (x, y0 + .42 * s, z)
    if snap:
        for k in range(6): u = (t * 1.1 + k / 6) % 1.; q = .05 + .13 * u; b.add((x + .10 * math.sin(u * 9 + k), c[1] + .1 + u * .8, z), (q, q, q), '#B9B4C8', mesh=SPH, fog=.1)
    else: flame(b, c, (.24 + .30 * glow) * s, t)
    if drip > 0: b.add((x + .1 * s, y0 + (.34 - .3 * drip) * s, z + .06 * s), (.05 * s, .07 * s, .05 * s), '#FFF6DC', mesh=SPH, emis=.2)
    return c
PI.icicle = icicle
def fire_col(b, a, c, t, w=2.2, k=1., n=120, seed=0):
    """a roaring column of fire from a to c (k = how far it has grown): bright core + orange/red tongues streaming along it, sparks"""
    if k <= .01: return a
    a = np.array(a, np.float32); d = (np.array(c, np.float32) - a) * k; L = float(np.linalg.norm(d)); yv = d / L
    xv = np.cross(yv, [0, .2, 1.]); xv /= np.linalg.norm(xv); zv = np.cross(xv, yv); R_ = np.stack([xv, yv, zv], 1).astype(np.float32)
    ns = max(6, int(L / 1.6))
    for i in range(ns):
        u = (i + .5) / ns; r = w * min(1., .10 + (u * L / 7.) ** .8) * (1. if u < .8 else max(.15, (1 - u) / .2)); wob = .25 * r
        p = a + d * u + xv * wob * math.sin(t * 13 + i * .9) + zv * wob * math.cos(t * 11 + i * 1.3)
        b.add(tuple(p), (r * 1.0, L / ns * 2.6, r * 1.0), '#FFB02E' if i % 2 else '#FFC850', R=R_, mesh=SPH, emis=.42, fog=.08)
    rg = np.random.default_rng(seed + 5)
    for i in range(n):
        ph = rg.random(); an = rg.uniform(0, 2 * math.pi) + t * 2.5; u = (ph + t * 24. / max(L, 8.)) % 1.
        r = w * min(1., .10 + (u * L / 7.) ** .8) * (1. if u < .8 else max(.15, (1 - u) / .2)) * .62; sz = w * (.22 + .3 * rg.random()) * min(1., .2 + u * L / 7.)
        p = a + d * u + (xv * math.cos(an) + zv * math.sin(an)) * r
        Mt = np.eye(4, dtype=np.float32); Mt[:3, :3] = R_; b.addM(T(tuple(p)) @ Mt @ Rm(rotZ(.25 * math.sin(t * 9 + i))) @ Sc((sz * 1.35, sz * 4.4, sz * 1.35)), [FLM, FLMR, '#FF6A10', '#FFA82A'][i % 4], mesh=TEAR, emis=.36, fog=.08)
    for i in range(26):
        ph = rg.random(); an = rg.uniform(0, 6.28); u = (ph + t * 1.1) % 1.; rr = w * (.8 + 1.2 * rg.random()); s_ = .08 + .12 * rg.random()
        p = a + d * u + (xv * math.cos(an) + zv * math.sin(an)) * rr * min(1., .2 + u * L / 5.); b.add(tuple(p), (s_, s_, s_), FLM2, mesh=SPH, emis=1., fog=.05)
    return tuple(a + d)
def big_blade(b, base, yaw, pitch, L=60., w=4., k=1., t=0.):
    if k <= .01: return None
    M = T(base) @ Rm(rotY(yaw)) @ Rm(rotX(pitch)); return fire_col(b, base, pt(M, (0, L, 0)), t, w * .62, k)
PI.big_blade = big_blade
def snow_burst(b, p, t, t0, k=1., n=20, r=2.0, rise=1.4, col=('#6A5AA0', '#54468A', '#7E6CB8')):
    u = t - t0
    if u < 0 or u > 1.4: return
    rg = np.random.default_rng(int(t0 * 10) % 999)
    for i in range(n):
        a = rg.uniform(0, 2 * math.pi); e = rg.uniform(-.3, 1.); v = r * (.4 + .6 * rg.random()) * (1 - math.exp(-u * 4)); s = (.1 + .2 * rg.random()) * k * (1 + .6 * u) * max(0., 1 - u / 1.4)
        b.add((p[0] + math.cos(a) * v, p[1] + e * .3 + u * rise * rg.random(), p[2] + math.sin(a) * v), (s, s, s), col[i % 3], mesh=SPH, fog=.5)
PI.snow_burst = snow_burst
def spark_rain(b, c, t, t0, n=170, r=16., dur=4., seed=3):
    """a million sparks: the swallowed lights fly out of the monster in every colour and drift back to the city"""
    u = t - t0
    if u < 0: return
    rg = np.random.default_rng(seed); ex = 1 - math.exp(-u * 2.6)
    for i in range(n):
        a = rg.uniform(0, 6.28); e = rg.uniform(-.25, 1.); v = r * (.25 + .75 * rg.random()); s = (.25 + .5 * rg.random()) * max(.0, 1 - u / dur) + .06
        p = (c[0] + math.cos(a) * v * ex + .3 * math.sin(t * 3 + i), max(.2, c[1] + e * v * ex * .8 - .9 * max(0., u - .8) ** 1.6), c[2] + math.sin(a) * v * ex)
        b.add(p, (s, s, s), [FLM, FLM2, CY, '#FF6AC8', LIM, '#FFFFFF'][i % 6], mesh=SPH, emis=1., fog=.05)

# ------------------------------------------------------------------ the Storm Tower (plaza symbol)
def glacier_heart(b, t, lit=1., dark=0., crack=0., shards=0., glow=0., gift=0., **kw):
    x, y, z = PR.TW; gl = LIGHTS[0] * max(0., lit * (1 - .55 * dark))
    b.add((x, y + .5, z), (5.0, 1.0, 5.0), '#4A3F8C', mesh=CYL); b.add((x, y + 1.02, z), (4.4, .1, 4.4), CY, mesh=CYL, emis=.5 * gl)
    for i in range(5):
        w = 2.6 - i * .42; b.add((x, y + 2.2 + i * 2.2, z), (w, 2.2, w), '#5D50A8' if i % 2 else '#6E60BE', mesh=CYL)
        b.add((x, y + 3.3 + i * 2.2, z), (w + .9, .32, w + .9), '#FF6AC8' if i % 2 else CY, mesh=CYL, emis=.55 * gl + .03)
    c = (x, y + 14.2, z); b.add((x, y + 12.8, z), (.7, 1.6, .7), '#8A7CD8', mesh=CYL); b.add(c, (2.7, 2.7, 2.7), '#BFF4FF' if gl > .2 else '#5A548A', mesh=SPH, emis=.75 * gl, fog=.1)
    if gl > .3 and not dark:
        for k in range(4): a = k * 1.57 + int(t * 7) * .9; zap(b, c, (x + math.cos(a) * 3.6, c[1] - 1. + 2.4 * math.sin(k * 2 + int(t * 7)), z + math.sin(a) * 3.6), t, .10, CY, n=5, forks=1, seed=k)
    if glow > .02: 
        for k in range(3): zap(b, c, (x + (k - 1) * .7, y + 1.2, z + 1.5), t, .13 * glow, CY, n=8, seed=k + 9)
PI.glacier_heart = glacier_heart

# ------------------------------------------------------------------ the neon city (static dark shells + dynamic neon in neon())
class BR(B):
    """a batch that recolours what a set builder adds (cream plaza -> indigo night-city plaza)"""
    MAP = {'#E8E2D4': '#5A4C9A', '#C9C0AE': '#4A3E86', '#C0262E': '#2AA8D8', '#E8C25A': '#8FEFFF', '#D8D0C0': '#6A5CB0', '#B9AE98': '#574A9A', '#CFC6B4': '#6456A8', '#D0C7B6': '#6456A8',
           '#9C6B43': '#3E3578', '#6E4426': '#2E2860', '#C9925E': '#FF6AC8', '#7A5233': '#352D6A', '#5A3A22': '#2E2860', '#A0703F': '#3E3578'}
    def addM(s, M, col, *a, **k):
        if isinstance(col, str): col = s.MAP.get(col.upper(), col)
        if 'col2' in k: k['col2'] = s.MAP.get(k['col2'].upper(), k['col2'])
        return super().addM(M, col, *a, **k)
def _no_hall(b):
    """a neon arch gate instead of the columned hall"""
    for sx in (-1, 1): b.add(PRG.qp(sx * 9, 4.5, -19), (3, 9, 3), '#4A3F8C', mesh=RBOX)
    b.add(PRG.qp(0, 9.6, -19), (22, 1.6, 3), '#5D50A8', mesh=RBOX)
    b.add(PRG.qp(0, 9.6, -17.4), (18, .35, .1), '#FF6AC8', emis=.7)
SHELL = ('#4A3E8E', '#3C4C9C', '#5C3F8C', '#33589A', '#6A4796', '#444098')
NEONS = (CY, '#FF6AC8', '#FFD84A', '#8C7BFF', '#4AF0B0')
def _tower(st, x, z, w, d, h, i, face):
    st.add((x, h / 2, z), (w, h, d), SHELL[i % 6], mesh=RBOX, fog=.8)
    st.add((x, h + .15, z), (w + .3, .3, d + .3), '#2E2660')
    for k in range(int(h / 2.4)): st.add((x + face * (w / 2 + .01), 2.2 + k * 2.4, z), (.05, 1.1, d * .72), '#1C1A44')
STREET = []                                                                 # (x_front, z, d, h, i, face)
def _plan():
    r = np.random.default_rng(6)
    for s in (-1, 1):
        z = -90.
        i = 0
        while z < 50:
            d = float(r.uniform(7, 10)); h = float(r.uniform(5.5, 9.)); STREET.append((s * 10.4, z + d / 2, d - .7, h, int(r.integers(30)), -s)); z += d; i += 1
_plan()
def ice_town(seed=6, z0=-90, z1=50):
    st = B(); r = np.random.default_rng(9)
    st.add((0, -.5, -60), (700, 1, 700), '#3A3270'); st.add((0, .01, -20), (9, .04, 140), '#352E66')
    for k in range(18): st.add((0, .035, 46 - k * 7.7), (.28, .02, 3.2), '#8FEFFF', emis=.35)
    for s in (-1, 1):
        st.add((s * 6., .08, -20), (3., .16, 140), '#5E52A6', pat='tiles', col2='#4C418C'); st.add((s * 4.55, .1, -20), (.14, .22, 140), CY if s < 0 else '#FF6AC8', emis=.6)
    for x, z, d, h, i, f in STREET: _tower(st, x + (-f) * 3.2, z, 6.4, d, h, i, f)
    for k in range(34):                                                      # tall skyline behind the first row
        s = 1 if k % 2 else -1; x = s * r.uniform(30, 62); z = 50 - k * 8.2; h = r.uniform(16, 38); w = r.uniform(8, 13)
        st.add((x, h / 2, z), (w, h, w), SHELL[k % 6], mesh=RBOX, fog=1.)
        for j in range(int(h / 4)): st.add((x - s * (w / 2 + .03), 3 + j * 4, z), (.06, .8, w * .7), NEONS[(k + j) % 5], emis=.45, fog=.8)
    return st
PI.ice_town = ice_town
def neon(b, k=1., near=None):
    """the street's dynamic neon: window bands, vertical signs, awning strips. k 1 = all on; k 0..1 = the lights die street by street (far end first)"""
    n = len(STREET)
    for j, (x, z, d, h, i, f) in enumerate(STREET):
        if near is not None and abs(z - near) > 62: continue
        on = 1. if z > -95 + (1 - k) * 150 else 0.
        c = NEONS[i % 5]; c2 = NEONS[(i + 2) % 5]; xf = x + f * .05
        for q in range(int(h / 2.4)):
            col = ['#FFE08A', c, '#FFE08A'][(q + i) % 3]
            for w_ in range(3): b.add((xf, 2.2 + q * 2.4, z + (w_ - 1) * d * .25), (.05, .95, d * .2), col if on else '#14122E', emis=.55 * on, fog=.5)
        b.add((x + f * .4, 3.35, z), (.75, .14, d * .8), c, emis=.75 * on + .02, fog=.4)
        if i % 2: b.add((x + f * .75, h * .62, z + d * .36), (.9, 2.6, .22), c2 if on else '#201C48', emis=.6 * on, fog=.3); b.add((x + f * .75, h * .62, z + d * .36 + .12), (.5, 1.9, .06), '#FFFFFF' if on else '#2A2658', emis=.8 * on, fog=.3)
def glacier(b):
    """the city wall (north, behind the plaza)"""
    x, _, z = GLACW; b.add((x, 5.5, z), (260, 11, 5), '#3E3580', mesh=RBOX, fog=.5)
    for k in range(27): b.add((x - 130 + k * 10, 11.8, z), (4, 1.8, 5), '#4A4092', mesh=RBOX, fog=.5)
    b.add((x, 9.6, z + 2.6), (260, .3, .1), CY, emis=.6, fog=.4)
    b.add((x, 4, z + 2.6), (8, 8, .3), '#241E54'); b.add((x, 8.2, z + 2.8), (9, .35, .3), '#FF6AC8', emis=.7)
GLACW = PI.qp(0, 0, -58)
PI.glacier = glacier; PI.glacier_glow = lambda *a, **k: None

# ------------------------------------------------------------------ OUTSIDE the wall (place OUT: wall along x at z=0, the city behind it at z<0)
OUT = PI.LAKE; WH = 8.6                                                       # wall height
OLAMPS = [(OUT[0] + s * 5.6, 0., OUT[2] + 17.5 + k * 4.2) for k in range(6) for s in (-1, 1)]
def outside(b):
    x, _, z = OUT
    b.add((x, -.05, z + 40), (240, .1, 82), '#3B3468', tex=.12, texres=3.); b.add((x, .0, z + 30), (3.4, .04, 60), '#4E4684')
    b.add((x, -.04, z - 16), (120, .1, 30), '#5A4C9A')
    for s in (-1, 1):
        b.add((x + s * 32.6, WH / 2, z), (60, WH, 3), '#4A4092', mesh=RBOX, tex=.12, texres=2.)
        for k in range(12): b.add((x + s * (4.6 + k * 4.6), WH + .45, z + 1.2), (2.4, .9, .5), '#5A4EA8', mesh=RBOX)
        b.add((x + s * 32.6, WH - 1.2, z + 1.56), (60, .22, .08), CY, emis=.7, fog=.3)
        b.add((x + s * 3.0, WH / 2 + .2, z + .1), (1.0, WH + 1.2, 3.8), '#6A5CC0', mesh=RBOX); b.add((x + s * 3.0, WH / 2, z + 2.05), (.25, WH - .6, .08), '#FF6AC8', emis=.7)
    b.add((x, WH - .6, z + .1), (6.2, 2.6, 3.6), '#5A4EA8', mesh=RBOX)
    rg = np.random.default_rng(4)
    for k in range(26):                                                      # the city's skyline glowing behind the wall
        xx = x - 60 + k * 4.8; h = rg.uniform(13, 30); zz = z - rg.uniform(12, 30)
        b.add((xx, h / 2, zz), (4.6, h, 4.6), SHELL[k % 6], mesh=RBOX, fog=.6)
        for j in range(int(h / 2.6)): b.add((xx, 2.6 + j * 2.6, zz + 2.33), (3.4, .9, .05), NEONS[(k * 3 + j) % 5] if (k + j) % 3 else '#FFE08A', emis=.6, fog=.4)
    for k in range(40):                                                      # dead rocks + stumps in the wasteland
        a = rg.uniform(-60, 60); zz = z + rg.uniform(8, 75); s = rg.uniform(.5, 2.2)
        if abs(a) < 6.5: continue
        b.add((x + a, s * .3, zz), (s * 1.5, s, s * 1.2), '#4A4278', mesh=RBOX if k % 2 else SPH, fog=.8)
    for p in OLAMPS:
        b.add((p[0], 1.6, p[2]), (.16, 3.2, .16), '#2A2550', mesh=CYL); b.add((p[0], 3.3, p[2]), (.62, .1, .62), '#2A2550'); b.add((p[0], 4.0, p[2]), (.7, .12, .7), '#2A2550')
PI.frozen_lake = outside
def olamps(b, t, k=0.):
    """the dead lamps outside: k 0..1 = they light up one after the other away from the wall; returns lights"""
    L = []
    for i, p in enumerate(OLAMPS):
        on = max(0., min(1., k * 7 - i // 2)); b.add((p[0], 3.65, p[2]), (.44, .56, .44), '#FFB84A' if on > .1 else '#4E4880', emis=.8 * on, fog=.1)
        if on > .1:
            flame(b, (p[0], 3.45, p[2] + .24), .4 * on, t, seed=i)
            if len(L) < 8: L.append(((p[0], 3.4, p[2]), 7., (1.7 * on, 1.0 * on, .4 * on)))
    return L
def gate(b, k=0., bolt=0., t=0.):
    """the neon portcullis: k 0 = shut, 1 = raised; bolt>0 crackles acid green"""
    x, _, z = OUT; y0 = 5.6 * k
    for i in range(7):
        xx = x - 2.1 + i * .7; h = 6.2 - y0 * .0; b.add((xx, y0 + 3.0, z + .3), (.11, 6.0, .11), '#93A2E6', mesh=CYL, emis=.05)
        b.add((xx, y0 + .1, z + .3), (.14, .5, .14), '#93A2E6', mesh=WEDGE)
    for j in range(4): b.add((x, y0 + .9 + j * 1.5, z + .3), (4.8, .11, .13), '#7F8EDA', emis=.05)
    if bolt > 0:
        for i in range(5): zap(b, (x - 2.2, y0 + .5 + i * 1.2, z + .7), (x + 2.2, y0 + 1.2 + i * 1.1, z + .7), t, .13 * bolt, LIM, seed=i)
def city_glow(b, k=1.): b.add((OUT[0], 2.8, OUT[2] - 9.), (6., 5.6, .1), '#5E4FB4', emis=.12 * k, fog=0.)
def bedroll(b, p, yaw=0.):
    """Jake's bed outside the wall: a mattress on the ground with a pillow and a patched blanket"""
    M = T(p) @ Rm(rotY(yaw)); b.addM(M @ T((0, .12, 0)) @ Sc((1.1, .24, 2.1)), '#C9C2DE', mesh=RBOX); b.addM(M @ T((0, .27, .25)) @ Sc((1.14, .12, 1.5)), '#E2574C', mesh=RBOX)
    b.addM(M @ T((0, .32, -.75)) @ Sc((.8, .2, .4)), '#FFFFFF', mesh=RBOX)
def soup(b, p, t):
    b.add(p, (.36, .2, .36), '#E2574C', mesh=CYL); b.add((p[0], p[1] + .1, p[2]), (.3, .03, .3), '#FFB84A', mesh=CYL, emis=.2)
    for k in range(4): u = (t * .7 + k * .25) % 1.; b.add((p[0] + .06 * math.sin(u * 7 + k), p[1] + .15 + .5 * u, p[2]), (.08 + .08 * u,) * 3, '#EDEAFF', mesh=SPH, fog=.2)
def sets_ice():
    st = ice_town(); sh = BR(); h0, t0 = PRG.hall, PRG.town_ring; PRG.hall = _no_hall; PRG.town_ring = lambda b: None
    try: PRG.square(sh); PRG.vip_box(sh)
    finally: PRG.hall, PRG.town_ring = h0, t0
    st.extend(sh); r = np.random.default_rng(12)
    for k in range(9):                                                      # neon towers around the plaza
        for s in (-1, 1):
            p = PRG.qp(s * (24 + r.uniform(0, 3)), 0, -14 + k * 6.4); h = r.uniform(8, 17); st.add((p[0], h / 2, p[2]), (6, h, 5.6), SHELL[(k * 2 + (s > 0)) % 6], mesh=RBOX, fog=.7)
            for j in range(int(h / 2.4)): st.add((p[0] - s * 3.03, 2 + j * 2.4, p[2]), (.05, 1., 4.2), ['#FFE08A', NEONS[(k + j) % 5]][j % 2], emis=.55, fog=.5)
    for k in range(9):
        p = PRG.qp(-34 + k * 8.5, 0, -34 - 4 * (k % 2)); h = r.uniform(12, 24)
        if abs(p[0]) < 9: continue
        st.add((p[0], h / 2, p[2]), (7, h, 6), SHELL[k % 6], mesh=RBOX, fog=.7)
        for j in range(int(h / 2.4)): st.add((p[0], 2 + j * 2.4, p[2] + 3.03), (5.4, 1., .05), ['#FFE08A', NEONS[(k + j) % 5]][j % 2], emis=.55, fog=.5)
    glacier(st); outside(st); return st
PI.sets_ice = sets_ice

# ------------------------------------------------------------------ the NIGHT EATER
SK, SK2 = '#2B2148', '#3A2C60'
def titan(b, p, yaw, s=3.0, eye_k=1., arms=None, walk=0., lean=0., crumble=0., t=0., head=(0., 0.), mouth=None, bow=None, lit=None, belly=None, grow=None):
    """the Night Eater, ~5 m * s tall. mouth 0..1 opens, bow 0..1 leans its head down and forward, lit 0..1 fills with fire from the inside,
    belly = how many swallowed lights glow in it"""
    mouth = MOUTH[0] if mouth is None else mouth; bow = BOW[0] if bow is None else bow; lit = LIT[0] if lit is None else lit
    belly = BELLY[0] if belly is None else belly; s = s * (GROW[0] if grow is None else grow)
    if crumble >= 1: return None
    M = T(p) @ Rm(rotY(yaw)) @ Sc((s, s, s)); e = .22 * lit; sk = _mix(SK, '#F2560E', lit); sk2 = _mix(SK2, '#FF9A24', lit); br = 1 + .02 * math.sin(t * 2.2)
    for sx in (-1, 1):                                                       # legs + clawed feet
        a = .5 * math.sin(walk + (0 if sx > 0 else math.pi)) if walk else 0.; Lg = M @ T((sx * .72, 1.35, 0)) @ Rm(rotX(a))
        b.addM(Lg @ T((0, -.6, 0)) @ Sc((.85, 1.5, .9)), sk, mesh=RBOX, emis=e); b.addM(Lg @ T((0, -1.2, .22)) @ Sc((1.0, .34, 1.35)), sk2, mesh=RBOX, emis=e)
        for q in (-1, 0, 1): b.addM(Lg @ T((q * .3, -1.24, .95)) @ Rm(rotX(math.pi / 2)) @ Sc((.2, .4, .2)), '#E8E0F4', mesh=WEDGE)
    Bd = M @ T((0, 1.3, 0)) @ Rm(rotX(lean + .32 * bow))
    b.addM(Bd @ T((0, 1.25, 0)) @ Sc((2.7 * br, 2.7, 2.1 * br)), sk, mesh=SPH, emis=e); b.addM(Bd @ T((0, 1.0, .28)) @ Sc((2.0, 1.9, 1.75)), sk2, mesh=SPH, emis=e)
    for k in range(5): b.addM(Bd @ T((0, 2.4 - k * .42, -.72 - .18 * math.sin(k))) @ Rm(rotX(-.9 - .15 * k)) @ Sc((.42, .8, .34)), sk, mesh=WEDGE, emis=e)
    rg = np.random.default_rng(2)
    for k in range(int(min(18, belly))):                                      # swallowed lights glowing through its belly
        a = rg.uniform(-.9, .9); el = rg.uniform(-.7, .7); q = (math.sin(a) * 1.0 * math.cos(el), 1.0 + .95 * math.sin(el), .28 + .9 * math.cos(a) * math.cos(el))
        w = .17 + .05 * math.sin(t * 5 + k); b.addM(Bd @ T(q) @ Sc((w, w, w)), NEONS[k % 5], mesh=SPH, emis=1., fog=0.)
    out = dict(root=M)
    for sx, nm in ((-1, 'l'), (1, 'r')):                                    # long arms, big clawed hands
        ax, az = (arms or {}).get(nm, (.25 * math.sin(walk + (math.pi if sx > 0 else 0)) - .15, .22))
        Sh = Bd @ T((sx * 1.28, 1.95, .1)); b.addM(Sh @ Sc((.95, .95, .95)), sk, mesh=SPH, emis=e); A_ = Sh @ Rm(rotX(ax)) @ Rm(rotZ(sx * az))
        b.addM(A_ @ T((0, -.75, 0)) @ Sc((.5, 1.4, .5)), sk, mesh=RBOX, emis=e); b.addM(A_ @ T((0, -1.6, .05)) @ Sc((.58, 1.0, .58)), sk2, mesh=RBOX, emis=e)
        b.addM(A_ @ T((0, -2.2, .08)) @ Sc((.85, .6, .6)), sk, mesh=RBOX, emis=e)
        for q in (-1, 0, 1): b.addM(A_ @ T((q * .28, -2.62, .1)) @ Rm(rotX(math.pi)) @ Sc((.2, .5, .2)), '#E8E0F4', mesh=WEDGE)
        out['fist_' + nm] = pt(A_, (0, -2.3, 0)); out['shoulder_' + nm] = pt(Sh)
    Hd = Bd @ T((0, 2.75 - .75 * bow, .35 + 1.0 * bow)) @ Rm(rotY(head[0])) @ Rm(rotX(head[1] + .2 * bow))
    b.addM(Hd @ T((0, .3, 0)) @ Sc((2.0, 1.45, 1.6)), sk, mesh=SPH, emis=e)
    for sx in (-1, 1):                                                       # horns
        for k in range(4): b.addM(Hd @ T((sx * (.62 + .13 * k), .85 + .24 * k, -.12 - .04 * k)) @ Rm(rotZ(-sx * (.5 - .1 * k))) @ Sc((.34 - .06 * k, .36, .34 - .06 * k)), sk2, mesh=CYL, emis=e)
        hk = .34 * max(.06, eye_k); ec = '#FFF2B0' if lit > .5 else RED
        b.addM(Hd @ T((sx * .43, .46, .64)) @ Rm(rotZ(sx * .28)) @ Sc((.56, hk, .26)), ec, mesh=SPH, emis=1., fog=0.)
        if eye_k > .4: b.addM(Hd @ T((sx * .41, .45, .76)) @ Rm(rotZ(sx * .28)) @ Sc((.11, hk * .8, .06)), '#1A0208', mesh=SPH, fog=0.)
        b.addM(Hd @ T((sx * .43, .46 + .22 + .0 * hk, .62)) @ Rm(rotZ(sx * .42)) @ Sc((.7, .16, .34)), sk, mesh=RBOX, emis=e)
    mh = .10 + .85 * mouth; mc = '#FFC23A' if lit > .15 else '#6A0E40'
    J = Hd @ T((0, -.10 - .42 * mouth, .42)); b.addM(J @ Sc((1.35, mh, .85)), mc, mesh=SPH, emis=.18 + .5 * lit, fog=0.)
    b.addM(Hd @ T((0, -.22 - .9 * mouth, .1)) @ Rm(rotX(.25 * mouth)) @ Sc((1.7, .5, 1.3)), sk, mesh=SPH, emis=e)
    for k in range(7):
        x_ = (k - 3) * .185; zz = .86 - .055 * abs(k - 3) ** 1.3
        b.addM(Hd @ T((x_, .0, zz)) @ Rm(rotX(math.pi)) @ Sc((.17, .26 + .08 * mouth, .13)), '#FFFFFF', mesh=WEDGE, emis=.12, fog=0.)
        if k % 2: b.addM(Hd @ T((x_, -.2 - .86 * mouth, zz - .06)) @ Sc((.17, .24, .13)), '#FFFFFF', mesh=WEDGE, emis=.12, fog=0.)
    if lit > .1:                                                             # fire leaking out of the cracks
        for k in range(18):
            a = rg.uniform(0, 6.28); el = rg.uniform(-.8, 1.); q = pt(Bd, (1.38 * math.cos(a) * math.cos(el), 1.25 + 1.38 * math.sin(el), 1.08 * math.sin(a) * math.cos(el))); flame(b, q, 1.6 * lit * (.6 + .4 * math.sin(t * 9 + k)) * s / 3, t, seed=k)
    out['mouth'] = pt(Hd, (0, -.15 - .3 * mouth, .8)); out['eye'] = pt(Hd, (0, .46, .8)); out['head'] = Hd; out['belly'] = pt(Bd, (0, 1.1, .9)); out['top'] = pt(Hd, (0, 1.5, 0)); return out
PI.titan = titan
def eyes_far(b, p, s=1., k=1., t=0.):
    """only two red eyes in the dark (the Night Eater far away), eyes facing -z"""
    for sx in (-1, 1): b.addM(T((p[0] + sx * .9 * s, p[1], p[2])) @ Rm(rotZ(-sx * .28)) @ Sc((1.15 * s, .62 * s * k, .3)), RED, mesh=SPH, emis=1., fog=0.)
    for sx in (-1, 1): b.addM(T((p[0] + sx * .86 * s, p[1], p[2] - .2)) @ Sc((.2 * s, .5 * s * k, .1)), '#1A0208', mesh=SPH, fog=0.)
def candle_giant(b, p, t, k=0.):
    """THE STING: far out in the dark something mountain-sized lights a candle: a tower-sized candle, its flame, and behind it the face it lights up
    (facing -z): hooded black shoulders, two calm golden eyes. k 0..1 = the flame catches"""
    x, y, z = p; b.add((x, 5, z), (7.5, 14, 7.5), '#FFF1D0' if k > .1 else '#2A2450', mesh=CYL, emis=.18 * k, fog=.1); b.add((x, -1., z), (17, 1.4, 17), '#D9A23A' if k > .1 else '#241E48', mesh=CYL, emis=.1 * k, fog=.1)
    if k > .03: flame(b, (x, 12., z), 15. * k, t * .55, w=6.6 * k)
    hc = _mix('#150F2C', '#4A3A9A', .8 * k); hd = _mix('#120D26', '#C2602A', .85 * k)
    b.add((x, 4, z + 24), (92, 58, 24), hc, mesh=SPH, fog=.1)
    for sx in (-1, 1): b.addM(T((x + sx * 17, 14, z + 14)) @ Rm(rotZ(-sx * .35)) @ Sc((15, 34, 13)), hc, mesh=SPH, fog=.1)                             # broad cloaked shoulders
    b.add((x, 43, z + 18), (31, 36, 22), hc, mesh=SPH, fog=.1); b.addM(T((x, 30, z + 19)) @ Sc((35, 46, 25)), hc, mesh=TEAR, fog=.1)                # hood with a peak
    b.add((x, 41, z + 9.5), (20, 24, 10), _mix('#0A0718', '#1C0E2E', k), mesh=SPH, fog=.1)                                                            # the dark inside the hood
    for sx in (-1, 1):
        b.addM(T((x + sx * 4.7, 42.5, z + 4.6)) @ Rm(rotZ(-sx * .2)) @ Sc((6.0, 3.6 * max(.03, k), 1.6)), '#FFC21E', mesh=SPH, emis=1. * k, fog=0.)
        b.add((x + sx * 4.5, 42.5, z + 3.7), (1.3, 2.9 * max(.03, k), .5), '#1A0802', mesh=SPH, fog=0.)
        b.add((x + sx * 10.5, 5, z + 3), (11, 10, 11), hd, mesh=RBOX, fog=.1)                                                                         # hands round the candle
    return (x, 18, z)

# ------------------------------------------------------------------ cast
def _strip(kw):
    for k_ in ('chick', 'flap', 'big', 'big_open', 'big_flap', 'glow_back', 'bolt_hand', 'wrench', 'broom_', 'pip', 'wings', 'wing_open', 'wing_flap', 'hammer_k'): kw.pop(k_, None)
    return kw
def jake(b, p, yaw, icicle_=None, glow=0., snap=0., drip=0., **kw):
    a_ = dict(kw.get('arms') or {})
    if 'r' in a_ and a_['r'][0] < -.8: a_['r'] = (a_['r'][0], max(.10, a_['r'][1])); kw['arms'] = a_
    if 'r' in a_ and -2.5 < a_['r'][0] < -1.62: a_['r'] = (-1.5, a_['r'][1]); kw['arms'] = a_
    o = char(b, p, yaw, 'me', **_strip(kw))
    if icicle_ is None: icicle_ = PI.HOLD[0]
    o['icicle'] = icicle(b, o['r'], glow, 1., snap, drip) if icicle_ else pt(o['r'])
    return o
PI.jake = jake
def emma(b, p, yaw, sword_=True, **kw):
    o = char(b, p, yaw, 'sis', **_strip(kw))
    if sword_ and PI.ON[0]: o['sword'] = sword(b, o['r'], .6, .5)
    return o
PI.emma = emma
def viktor(b, p, yaw, sword_k=1., broken=0., **kw):
    """Kane Rook (VOLT 99): blond hair, printed acid-green jacket, black shirt, a huge acid-green bolt"""
    o = PI._person0(b, p, yaw, 'viktor', **_strip(kw))
    if sword_k > 0: o['sword'] = sword(b, o['r'], 1.25, .9, LIM, LIM2, broken)
    return o
PI.viktor = viktor
def sven(b, p, yaw, chisel=True, **kw): return PI._person0(b, p, yaw, 'sven', **_strip(kw))
PI.sven = sven
def sculpture(b, p, k=1.):
    b.add((p[0], .4, p[2]), (1.1, .8, 1.0), '#5A4A9A', mesh=RBOX)
    for i, dx in enumerate((-.32, 0., .32)): b.add((p[0] + dx, .95 + .08 * i, p[2]), (.18, .3 + .16 * i, .18), '#FFF1D0', mesh=CYL, emis=.1); flame(b, (p[0] + dx, 1.12 + .16 * i, p[2]), .22, PI.TIME[0], seed=i)
PI.sculpture = sculpture
_SG = {}
def sign_img(txt):
    """a neon sign panel (dark board, pink frame, cyan letters)"""
    if txt not in _SG:
        im = Image.new('RGBA', (1080, 300), (20, 14, 44, 255)); d = ImageDraw.Draw(im); d.rounded_rectangle([14, 14, 1066, 286], 40, outline=(255, 106, 200, 255), width=16)
        f = ImageFont.truetype(FBL, 104); bb = f.getbbox(txt)
        while bb[2] - bb[0] > 960: f = ImageFont.truetype(FBL, f.size - 4); bb = f.getbbox(txt)
        d.text((540 - (bb[2] + bb[0]) / 2, 150 - (bb[3] + bb[1]) / 2), txt, font=f, fill=(150, 240, 255, 255)); _SG[txt] = np.array(im)
    return _SG[txt]
