"""The Six: sets, props, crowd, guards and effects (7 Dec 2026).
World (metres, +z = towards the plaza / city, gods face +z):
  plaza floor y=0, crowd rows z=-14..4, red carpet aisle |x|<2.2 from z=12 to the steps
  temple steps z=-22 (base) .. -31 (top), 9 steps of 1 m; summit y=TOP=9, z=-31..-50
  six thrones at z=TZ, x = THX[name]; seventh throne SEVEN (only in the sting); columns at z=-48
  glowing gate on the left of the plaza at GATE (arch facing +x), alley + footprints behind it going -x
  market street far away at MX (mural wall facing +z at MURAL)
"""
import math, numpy as np
from eng2 import B, T, Sc, Rm, rotX, rotY, rotZ, CUBE, CYL, SPH, RBOX
import story
from story import char, clamp, ease, eo, eob, blink, bob, hop, lerp, to_yaw
import kit6
from gods import god, throne, GODS, ORDER, _xadd

TOP = 9.; TZ = -36.5; ST = 1.4                     # summit height, throne row z, throne+god scale
THX = dict(shadow=-15., storm=-9., fire=-3., sun=3., sea=9., stone=15.)
TCOL = {n: GODS[n]['glow'] for n in GODS}
SEVEN = (0., TOP, -45.)
GATE = (-17., 0., -8.)
MX = 140.; MURAL = (MX, 0., -12.)
JAKE = (4.0, 0., -5.); EMMA = (2.3, 0., -4.3)
JTOP = (-2.6, TOP, -31.9)                            # where Jake stands on the summit

# ---------------------------------------------------------------- helpers
def pop(t, t0, d=.22):
    if t < t0: return 0.
    return eob((t - t0) / d)
def popout(t, t0, t1, d=.22, d2=.15):
    """pop in at t0, shrink away by t1"""
    if t < t0 or t > t1: return 0.
    return pop(t, t0, d) * clamp((t1 - t) / d2)
def squash(t, t0, amt=.22, k=9.):
    if t < t0: return 1., 1.
    u = t - t0; w = amt * math.exp(-u * k) * math.cos(u * 26)
    return 1 + w * .55, 1 - w
def xadd(b, tmp, pivot, s=(1, 1, 1)):
    G = T(pivot) @ Sc(s) @ T(tuple(-v for v in pivot)); _xadd(b, tmp, G)
def xaddM(b, tmp, G): _xadd(b, tmp, G)
def beam(b, p, q, w, col, emis=1., fog=.2):
    p, q = np.array(p, np.float32), np.array(q, np.float32); d = q - p; L = float(np.linalg.norm(d))
    if L < 1e-3: return
    y = d / L; x = np.cross(y, [0, 0, 1.]);
    if np.linalg.norm(x) < 1e-4: x = np.cross(y, [1., 0, 0])
    x = x / np.linalg.norm(x); z = np.cross(x, y)
    R = np.stack([x, y, z], 1).astype(np.float32); b.add(tuple((p + q) / 2), (w, L, w), col, R=R, emis=emis, fog=fog)
def burst(b, c, t, t0, col, n=10, r=1.6, size=.22, dur=.45):
    u = t - t0
    if not (0 <= u < dur): return
    k = eo(u / dur); s_ = size * (1 - k) * pop(t, t0, .08)
    for i in range(n):
        a = i / n * 2 * math.pi + .3; e = .6 * math.sin(i * 2.1)
        b.add((c[0] + math.cos(a) * r * k, c[1] + math.sin(a) * r * k * .8 + e * k, c[2] + math.sin(a + 1) * .3 * k), (s_, s_, s_), col, mesh=SPH, emis=1., fog=.2)
def orb(b, c, r, col='#FFF4C4', halo='#FFD45A', emis=1.2):
    if r <= 0: return
    b.add(c, (r, r, r), col, mesh=SPH, emis=emis * 1.3, fog=.2); b.add(c, (r * 1.55, r * 1.55, r * 1.55), halo, mesh=SPH, emis=.75, fog=.2)
def emblem(name): x = THX[name]; return (x, TOP + ST * 6.5, TZ - ST * .82 + .2)   # glowing disc on the throne back
def throne_seat(name): return (THX[name], TOP, TZ)

# ---------------------------------------------------------------- static set
HOUSE_C = ['#F1E3C6', '#E9D2B0', '#F4E9D8', '#EAD9BE']
ROOF_C = ['#B8463A', '#3F6FB2', '#2F8F6A', '#C9892E', '#7A4FA8', '#B8463A']
def house(st, p, w=5.4, d=5.4, h=5., k=0, face='x+'):
    x, y, z = p
    st.add((x, y + h / 2, z), (w, h, d), HOUSE_C[k % 4], pat='brick', col2='#C9B48E')
    st.add((x, y + h + .45, z), (w + .6, .9, d + .6), ROOF_C[k % 6])
    st.add((x, y + h + 1.1, z), (w * .55, .5, d * .55), ROOF_C[k % 6])
    for wy in (1.6, 3.4) if h > 4 else (1.6,):
        for o in (-1.3, 1.3):
            if face == 'x+': st.add((x + w / 2 + .03, y + wy, z + o), (.06, 1.0, .8), '#2C3550'); st.add((x + w / 2 + .05, y + wy + .55, z + o), (.1, .12, 1.0), '#FFFFFF')
            elif face == 'x-': st.add((x - w / 2 - .03, y + wy, z + o), (.06, 1.0, .8), '#2C3550'); st.add((x - w / 2 - .05, y + wy + .55, z + o), (.1, .12, 1.0), '#FFFFFF')
            elif face == 'z-': st.add((x + o, y + wy, z - d / 2 - .03), (.8, 1.0, .06), '#2C3550'); st.add((x + o, y + wy + .55, z - d / 2 - .05), (1.0, .12, .1), '#FFFFFF')
    if face == 'x+': st.add((x + w / 2 + .03, y + 1., z), (.06, 2., 1.1), '#6B4423')
    elif face == 'x-': st.add((x - w / 2 - .03, y + 1., z), (.06, 2., 1.1), '#6B4423')
    elif face == 'z-': st.add((x, y + 1., z - d / 2 - .03), (1.1, 2., .06), '#6B4423')
def banner(st, p, col, h=9., side=1):
    x, y, z = p; st.add((x, y + h / 2, z), (.16, h, .16), '#5A4A3A', mesh=CYL); st.add((x, y + h + .15, z), (.3, .3, .3), '#E8C35A', mesh=SPH)
    st.add((x, y + h - 2.2, z + .05), (1.4, 3.8, .08), col); st.add((x, y + h - 4.2, z + .05), (1.4, .25, .1), '#E8C35A')
def gate_static(st):
    x, y, z = GATE
    for o in (-2.0, 2.0):
        st.add((x, 2.9, z + o), (1.0, 5.8, 1.0), '#3A3346', tex=.05); st.add((x, 6.0, z + o), (1.3, .4, 1.3), '#E8C35A')
    st.add((x, 6.5, z), (1.2, 1.1, 5.4), '#3A3346'); st.add((x + .62, 6.5, z), (.06, .5, 3.2), '#E8C35A')
    st.add((x, .1, z), (1.4, .2, 5.4), '#2A2433')
    for k, c in enumerate(['#E8452A', '#2D6FD6', '#8A7B66', '#169C8C', '#F2B91F', '#4A3A78']):
        st.add((x + .62, 7.25, z - 1.9 + k * .76), (.08, .3, .5), c, emis=.4)
def city_wall(st):
    st.add((-36., 3.5, -10.), (1.6, 7., 60.), '#C9B48E', pat='brick', col2='#A8946E')
    st.add((-36., 7.3, -10.), (2.0, .6, 60.), '#E9DFCC')
def plaza_set():
    st = B()
    st.add((0, -.05, -10), (130, .1, 130), '#D8C9A8', pat='tiles', col2='#B8A27A')
    st.add((0, .02, -4), (4.4, .04, 36), '#B3262E'); st.add((0, .03, -4), (3.6, .04, 36), '#C8303A')     # red carpet aisle
    for i in range(9):                                                                               # temple steps
        h = (i + 1) * 1.0; st.add((0, h / 2, -22.5 - i * 1.0), (34 - i * .4, h, 1.0), '#E2D2B2' if i % 2 else '#D8C6A6', tex=.04)
        st.add((0, h + .005, -22.05 - i * 1.0), (3.6, .02, .12), '#C8303A')
    st.add((0, TOP / 2, -41.), (42, TOP, 20), '#CDB994', tex=.05)                                    # summit block
    st.add((0, TOP + .02, -38.), (40, .04, 13), '#D2C3A4', pat='tiles', col2='#B8A684')
    for sx in (-1, 1):                                                                               # stair side walls with braziers
        st.add((sx * 17.6, 4.6, -26.5), (1.2, 9.2, 10.), '#BFA983', tex=.05)
        for k in range(3):
            z = -23 - k * 3.5; yb = 2.5 + k * 3.2
            st.add((sx * 17.6, yb + 4.8, z), (1.4, .5, 1.4), '#5A4A3A'); st.add((sx * 17.6, yb + 5.3, z), (.9, .5, .9), '#FF9A3A', mesh=SPH, emis=1., fog=.3)
    for x in (-18, -12, -6, 6, 12, 18):                                                              # columns behind the thrones
        st.add((x, TOP + 5, -49.5), (1.4, 10, 1.4), '#F6EFE2', mesh=CYL); st.add((x, TOP + 10.3, -49.5), (2.0, .6, 2.0), '#E2D6C0'); st.add((x, TOP + .3, -49.5), (2.0, .6, 2.0), '#E2D6C0')
    st.add((0, TOP + 11., -49.5), (40, 1.0, 2.6), '#E9DFCC'); st.add((0, TOP + 12.2, -49.5), (30, 1.4, 2.2), '#E2D6C0')
    for n in ORDER:                                                                                  # the six thrones (static; cracks are drawn in dyn)
        tb = B(); throne(tb, (0, 0, 0), n); _xadd(st, tb, T(throne_seat(n)) @ Sc((ST, ST, ST)))
    # city: houses on both sides of the plaza (an alley behind the gate on the left) + rising rings behind the plaza
    for side in (-1, 1):
        for k in range(8):
            z = -20 + k * 5.8
            if side < 0 and abs(z - GATE[2]) < 4: continue
            house(st, (side * 24, 0, z), h=5 + (k % 3) * 1.4, k=k + (side > 0) * 3, face='x+' if side < 0 else 'x-')
    for ring, (zz, yy) in enumerate(((20., 0.), (28., 2.), (36., 4.), (44., 6.))):
        st.add((0, yy / 2 - .05, zz), (110, yy + .1, 8), '#CDB994', tex=.05)
        for k in range(-7, 8):
            if ring == 0 and abs(k) < 1: continue
            house(st, (k * 6.6 + (ring % 2) * 3.3, yy, zz), w=5.6, d=5.2, h=4.4 + ((k + ring) % 3) * 1.2, k=k + ring * 2, face='z-')
    for i, n in enumerate(ORDER):                                                                    # banners in the six colours
        for side in (-1, 1):
            banner(st, (side * (19.5 - (i % 2) * .4), 0, -19 + i * 5.2), GODS[n]['main'])
    for i, n in enumerate(ORDER): banner(st, (THX[n] + 3., TOP, -48.5), GODS[n]['main'], h=7.)
    gate_static(st); city_wall(st)
    for k in range(6):                                                                               # stalls at the edge of the plaza
        x = 15.5 if k % 2 else -14.0; z = 6 + (k // 2) * 3.2
        if x < 0 and abs(z - GATE[2]) < 4: continue
        stall(st, (x, 0, z), ROOF_C[k])
    market_set(st)
    return st
def stall(st, p, col):
    x, y, z = p
    st.add((x, .55, z), (2.2, 1.1, 1.2), '#8A5A34', pat='planks', col2='#6A4224')
    for o in (-1, 1): st.add((x + o * 1.05, 1.4, z + .55), (.1, 2.8, .1), '#5A3A24')
    st.add((x, 2.85, z + .2), (2.6, .12, 1.8), col, R=rotX(.25))
    for k in range(5): st.add((x - .8 + k * .4, 1.22, z), (.28, .24, .28), ['#E84A3A', '#F2B91F', '#5AB04A', '#F08C3A', '#B04AE0'][k], mesh=SPH)
def market_set(st):
    x0 = MX
    st.add((x0, .01, 0), (12, .02, 50), '#B8A88A', pat='tiles', col2='#9A8A6A')
    for side in (-1, 1):
        for k in range(7):
            z = -8 + k * 5.8
            house(st, (x0 + side * 8.5, 0, z), h=5.5 + (k % 3), k=k + 2 * (side > 0), face='x+' if side < 0 else 'x-')
            stall(st, (x0 + side * 4.6, 0, z + 1.5), ROOF_C[(k + side) % 6])
    st.add((x0, 3.2, -12.6), (14, 6.4, 1.0), '#E9DCC0', pat='brick', col2='#C9B48E')                 # mural wall
    st.add((x0, 6.6, -12.4), (14.4, .5, 1.4), '#B8463A')
    for k in range(12):                                                                              # bunting across the street
        z = -6 + (k // 6) * 12; x = x0 - 3.5 + (k % 6) * 1.4
        st.add((x, 5.2 - .25 * math.sin((k % 6) / 5 * math.pi), z), (.5, .5, .05), GODS[ORDER[k % 6]]['main'], R=rotZ(math.pi / 4))
    st.add((x0, 5.4, -6), (8.4, .04, .04), '#3A3346'); st.add((x0, 5.4, 6), (8.4, .04, .04), '#3A3346')

# ---------------------------------------------------------------- mural (clue 4): six plain people kneeling to a crowd
def mural_img(w=1400, h=640):
    from PIL import Image, ImageDraw
    im = Image.new('RGBA', (w, h), (226, 206, 160, 255)); d = ImageDraw.Draw(im)
    for k in range(60): d.rectangle([k * 23 % w, (k * 71) % h, k * 23 % w + 14, (k * 71) % h + 3], fill=(205, 184, 140, 255))
    d.rectangle([0, 0, w - 1, h - 1], outline=(120, 84, 50, 255), width=14)
    def person(cx, base, s, col, kneel):
        if kneel:
            d.rectangle([cx - 12 * s, base - 40 * s, cx + 12 * s, base - 10 * s], fill=col); d.rectangle([cx - 14 * s, base - 12 * s, cx + 18 * s, base], fill=col)
            d.ellipse([cx - 11 * s, base - 64 * s, cx + 11 * s, base - 42 * s], fill=(236, 200, 160, 255))
            d.line([cx + 8 * s, base - 34 * s, cx + 26 * s, base - 58 * s], fill=col, width=int(6 * s))
        else:
            d.rectangle([cx - 11 * s, base - 62 * s, cx + 11 * s, base - 28 * s], fill=col); d.rectangle([cx - 9 * s, base - 28 * s, cx + 9 * s, base], fill=(70, 60, 80, 255))
            d.ellipse([cx - 10 * s, base - 84 * s, cx + 10 * s, base - 64 * s], fill=(236, 200, 160, 255))
    cols = [(232, 69, 42, 255), (45, 111, 214, 255), (138, 123, 102, 255), (22, 156, 140, 255), (242, 185, 31, 255), (74, 58, 120, 255)]
    for i, c in enumerate(cols): person(110 + i * 100, 590, 2.3, c, True)                              # the six, kneeling, small
    for r in range(3):
        for k in range(8): person(790 + k * 70 + r * 22, 300 + r * 120, 1.35, [(120, 90, 160, 255), (200, 120, 80, 255), (90, 140, 110, 255)][(k + r) % 3], False)
    for k in range(8): d.ellipse([790 + k * 70 - 20, 130, 790 + k * 70 + 20, 170], fill=(255, 236, 140, 255))   # the crowd's lights above them
    d.line([140, 470, 620, 470], fill=(120, 84, 50, 180), width=4)
    import numpy as _np
    return story.pil2np(im)
MURAL_QUAD = ((MX - 6.2, 6.0, -12.08), (MX + 6.2, 6.0, -12.08), (MX + 6.2, .6, -12.08), (MX - 6.2, .6, -12.08))

# ---------------------------------------------------------------- crowd
LOOKS_X = ['k4', 'k5', 'k6', 'k7', 'lily', 'bell', 'n1', 'n2', 'k3', 'mom', 'k1', 'k2', 'teacher', 'pink', 'kid', 'old']
ROWZ = [-14., -11., -8., -5., -2., 1., 4.]
XS = [s * (2.7 + k * 1.6) for s in (-1, 1) for k in range(7)]
def spots():
    out = []
    for ri, z in enumerate(ROWZ):
        for ci, x in enumerate(XS):
            p = (x + (ri % 2) * .3 * (1 if x > 0 else -1), 0., z)
            if abs(p[0] - JAKE[0]) < .9 and abs(p[2] - JAKE[2]) < .9: continue
            if abs(p[0] - EMMA[0]) < .9 and abs(p[2] - EMMA[2]) < .9: continue
            out.append((ri, ci, p))
    return out
SPOTS = spots()
def thread_god(x): return ORDER_X[min(5, max(0, int((x + 18) / 6)))]
ORDER_X = sorted(THX, key=lambda n: THX[n])
def has_thread(ri, ci): return (ri * 3 + ci) % 4 == 0
def hand_pt(p, yaw=math.pi): return (p[0], 1.42, p[2] - .05)
def kneeler(b, p, look, t, seed, yaw=math.pi, arms_up=1., expr='neutral', head=None, lean=-.15, mouth=0.):
    a = -2.7 * arms_up - .3 * (1 - arms_up)
    char(b, (p[0], p[1] - .5, p[2]), yaw, look, sit=-1., lean=lean * .6, arms={'l': (a, .15), 'r': (a, .15)}, head=head if head is not None else (0, -.3 * arms_up, 0), expr=expr, blink=blink(t, seed), mouth=mouth)
def stander(b, p, look, t, seed, t_st, yaw=math.pi, cheer=False, glow=0.):
    sx, sy = squash(t, t_st + .2); h = hop(t, t_st, .5, .3)
    tmp = B(); arms = {'l': (-2.8, .5), 'r': (-2.8, .5)} if cheer or t - t_st < .7 else None
    char(tmp, (p[0], h, p[2]), yaw, look, arms=arms, expr='happy' if cheer else 'smile', head=bob(t, seed), blink=blink(t, seed))
    xadd(b, tmp, p, (sx, sy, sx))
    if glow > 0: orb(b, (p[0], h + 1.25, p[2] + .25 * math.cos(yaw)), .16 * glow, '#FFF6D0', '#FFD45A', 1.3)
def crowd(b, t, threads=1., stand_t=None, cull=None, thr_col=None, dim=1., cheer=False, glow=0., yaw=math.pi, kneel_t=None, pull=0.,
          grow=1., pulses=False, skip=(), stand_from=None, stand_rate=.07, snap=None, target=None, arms_up=1.):
    """kneeling rows with light threads (a few per row) to the gods' emblems.
    threads 0..1 strength; grow 0..1 thread length (pops up from the hands); pulses: light blobs travelling up the threads;
    stand_t + stand_from (x,z): people stand in a wave spreading out from that point (stand_rate s per metre);
    snap=(t0): threads retract from the emblems back down into the hands (t0..t0+.8) and the owners glow;
    cull=(eye, r) skips extras within r of the camera eye; skip=[points] leaves those spots empty; kneel_t: wave of kneeling down;
    target: point the threads go to instead of the emblems (the seventh throne in the sting)"""
    for ri, ci, p in SPOTS:
        if cull and math.hypot(p[0] - cull[0][0], p[2] - cull[0][2]) < cull[1]: continue
        if any(abs(p[0] - q[0]) < .8 and abs(p[2] - q[2]) < .8 for q in skip): continue
        look = LOOKS_X[(ri * 5 + ci) % len(LOOKS_X)]
        if stand_t is None: st_ = 1e9
        elif stand_from is not None: st_ = stand_t + math.hypot(p[0] - stand_from[0], p[2] - stand_from[1]) * stand_rate
        else: st_ = stand_t + ri * .22 + abs(XS[ci]) * .015
        if kneel_t is not None and t < kneel_t + (ROWZ[-1] - p[2]) * .05 + abs(p[0]) * .02:
            char(b, p, yaw, look, expr='neutral', blink=blink(t, ci + ri), head=bob(t, ci)); continue
        if t < st_:
            lp = (p[0], 0., p[2] - .25 * pull) if pull else p
            kneeler(b, lp, look, t, ci + ri, yaw, lean=-.15 - .25 * pull, arms_up=arms_up, expr='worried' if pull > .3 else 'neutral')
            if threads > 0 and has_thread(ri, ci):
                g = thread_god(p[0]); e = target or emblem(g); h = hand_pt(lp)
                col = thr_col or TCOL[g]; w = .075 * threads * (1 + .6 * pull)
                if snap is not None and t >= snap: continue
                q = tuple(h[i] + (e[i] - h[i]) * grow for i in range(3))
                if grow > 0: beam(b, h, q, w, col, 1.15 * dim)
                orb(b, (h[0], h[1] + .12, h[2]), .13 * threads * eob(min(1., grow * 4)), '#FFF6D0', col, 1.2 * dim)
                if pulses and grow >= 1:
                    for j in range(2):
                        f = ((t * .55 + j * .5 + ci * .13) % 1.)
                        orb(b, tuple(h[i] + (e[i] - h[i]) * f for i in range(3)), .2 * threads, '#FFFFFF', col, 1.4 * dim)
        else:
            gl = glow
            if snap is not None:
                gl = max(gl, pop(t, snap + .5 + (p[2] - ROWZ[0]) * .02, .25))
            stander(b, p, look, t, ci + ri, st_, yaw, cheer, gl)
        if snap is not None and t >= st_ and has_thread(ri, ci) and snap <= t < snap + .9:
            g = thread_god(p[0]); e = emblem(g); h = (p[0], 1.6, p[2]); f = eo((t - snap) / .7)
            top = tuple(e[i] + (h[i] - e[i]) * f for i in range(3))
            if f < 1: beam(b, top, h, .075, TCOL[g], 1.3); orb(b, top, .25, '#FFFFFF', TCOL[g], 1.5)

# ---------------------------------------------------------------- gods on thrones
def gods_row(b, t, k=None, eyes=1., core=1., pose=None, skip=(), shrink=None, ar=None, yaw=None):
    """the six gods on their thrones. k: dict name->pop scale (default 1); pose: dict name->'stand'"""
    for n in ORDER:
        if n in skip: continue
        kk = 1. if k is None else k.get(n, 1.)
        if kk <= 0: continue
        x, y, z = throne_seat(n); st_ = (pose or {}).get(n, 'sit')
        pz = z + (1.3 if st_ == 'stand' else 0.)
        god(b, n, (x, y + (.62 if st_ == 'stand' else 0.) * ST, pz + (.3 if st_ == 'stand' else 0) * ST), t, s=1.5 * ST, pose=st_, eyes=eyes if not isinstance(eyes, dict) else eyes.get(n, 1.),
            k=kk, core=core if not isinstance(core, dict) else core.get(n, 1.), ar=(ar or {}).get(n, 0.), yaw=(yaw or {}).get(n, 0.))
def god_head(n, stand=False):
    x, y, z = throne_seat(n)
    return (x, y + (8.2 if stand else 7.0), z + (1.6 if stand else .3))
def cracks(b, n, amt=1., glow=1., col='#FFF2C0', seed=0):
    """jagged glowing cracks on a throne back + dais (amt 0..1 grows them)"""
    if amt <= 0: return
    x, y, z = throne_seat(n); R = np.random.default_rng(hash(n) % 1000 + seed)
    for c in range(4):
        px, py = x + R.uniform(-1.1, 1.1), y + R.uniform(4.0, 8.5); ang = R.uniform(-1.2, -.4) if c % 2 else R.uniform(.4, 1.2)
        segs = int(1 + 5 * amt)
        for s in range(segs):
            L = R.uniform(.6, 1.1); ang += R.uniform(-.7, .7)
            nx, ny = px + math.cos(ang - math.pi / 2) * L * .5, py - abs(math.sin(ang - math.pi / 2)) * L
            b.add(((px + nx) / 2, (py + ny) / 2, z - ST * .84 + .06), (.09, math.hypot(nx - px, ny - py) + .05, .05), col, R=rotZ(math.atan2(nx - px, -(ny - py))), emis=1.2 * glow, fog=.2)
            px, py = nx, ny
def seventh(b, t, k=1., lit=1.):
    """the seventh throne: kid-sized, dark with gold light (Jake's colour); only in the sting"""
    if k <= 0: return
    SS = .62 * k; tb = B(); throne(tb, (0, 0, 0), 'seven')
    G = T((SEVEN[0], SEVEN[1] + .6 * k, SEVEN[2])) @ Sc((SS, SS, SS)); _xadd(b, tb, G)
    b.add((SEVEN[0], SEVEN[1] + .3, SEVEN[2]), (3.4 * k, .6, 3.0 * k), '#2A2438', mesh=RBOX); b.add((SEVEN[0], SEVEN[1] + .62, SEVEN[2]), (3.5 * k, .05, 3.1 * k), '#FFE27A', emis=.7 * lit)
    for i in range(3): b.add((SEVEN[0], SEVEN[1] + .1 + i * .2, SEVEN[2] + 1.6 + i * -.15), (2.0, .2, .3), '#2A2438')
    e = (SEVEN[0], SEVEN[1] + .6 + SS * 6.5, SEVEN[2] - SS * .82 + .15)
    orb(b, e, .22 * lit * k, '#FFFFFF', '#FFE27A', 1.8)
    for sx in (-1, 1): b.add((SEVEN[0] + sx * .9 * k, SEVEN[1] + .6 + 2.6 * k, SEVEN[2] - .6), (.12, 3.4 * k, .16), '#FFE89A', emis=1.2 * lit, fog=.3)
    for i in range(8):
        a_ = t * 1.5 + i * .785; b.add((SEVEN[0] + math.cos(a_) * 1.6, SEVEN[1] + 2.2 + .5 * math.sin(a_ * 2), SEVEN[2] + math.sin(a_) * 1.2), (.07, .07, .07), '#FFE27A', mesh=SPH, emis=1.4 * lit, fog=.2)

# ---------------------------------------------------------------- shrunken gods: ordinary people in oversized armour
SHRUNK_LOOK = dict(fire='uncle', storm='n2', stone='old', sea='teacher', sun='bell', shadow='mom')
def shrunk(b, n, p, yaw, t, expr='worried', helmet=1., k=1.):
    c = GODS[n]; tmp = B()
    o = char(tmp, (0, 0, 0), 0., SHRUNK_LOOK[n], expr=expr, blink=blink(t, ORDER.index(n)), head=bob(t, ORDER.index(n), .1), arms={'l': (-.4, .35), 'r': (-.4, .35)})
    for sx in (-1, 1):                                                              # huge pauldrons slipping off
        tmp.add((sx * .62, 1.42, 0), (.75, .5, .8), c['trim'], mesh=SPH)
    tmp.add((0, 1.05, .02), (1.15, .95, .7), c['main'], mesh=RBOX)                  # breastplate far too big
    tmp.add((0, .55, .02), (1.2, .2, .74), '#E8C35A')
    tmp.add((0, 1.0, -.42), (1.4, 1.6, .08), c['dark'])                             # cape dragging
    tmp.add((0, .02, -.9), (1.4, .04, 1.2), c['dark'])
    if helmet > 0: tmp.add((.25, 2.25, -.05), (.85, .55, .8), c['main'], R=rotZ(-.5), mesh=RBOX)   # helmet sliding off
    G = T(p) @ Rm(rotY(yaw)) @ Sc((k, k, k)); _xadd(b, tmp, G)
def mask(b, n, p, t, t0, spin=0.):
    """a fallen god mask: falls from p at t0, bounces, lies on the floor"""
    c = GODS[n]; u = t - t0
    if u < 0: return
    y0 = p[1]; fall = min(u / .45, 1.); y = y0 * (1 - fall ** 2) + .12 + abs(math.sin(min(u - .45, .6) * 9)) * .25 * math.exp(-max(u - .45, 0) * 5) * (u > .45)
    R = rotY(spin) @ rotX(-1.4 * fall)
    b.add((p[0], y, p[2]), (.62, .7, .14), c['dark'], R=R, mesh=RBOX)
    b.add((p[0], y + .02, p[2]), (.5, .07, .16), '#E8C35A', R=R)

# ---------------------------------------------------------------- guards
def guard(b, p, yaw, t, look='n1', walk=0., masked=1., spear=1., spear_drop=None, mask_off=None, seed=0, expr='neutral'):
    arms = {'r': (-.9, .2)} if spear > 0 and spear_drop is None else None
    if mask_off is not None and t >= mask_off and t < mask_off + .5: arms = {'r': (-2.3, .2), 'l': (-2.3, .2)}
    o = char(b, p, yaw, look, walk=walk, swing=.6, arms=arms, expr=expr, blink=blink(t, seed), head=bob(t, seed, .04))
    hd = o['head']
    off = mask_off is not None and t >= mask_off + .2
    if not off:
        b.addM(hd @ T((0, .2, 0)) @ Sc((.62, .5, .62)), '#B8BCC8', mesh=RBOX)        # helmet
        b.addM(hd @ T((0, .55, 0)) @ Sc((.12, .25, .5)), '#C8303A', mesh=RBOX)        # crest
        b.addM(hd @ T((0, -.04, .27)) @ Sc((.52, .44, .06)), '#3A3E4A', mesh=RBOX)    # face mask
        for sx in (-1, 1): b.addM(hd @ T((sx * .11, .02, .31)) @ Sc((.12, .04, .02)), '#9FE8FF', emis=.9)
    else:
        u = t - mask_off - .2; cy_ = hd[1, 3] - min(u, .5) * 2.6
        if cy_ > .15: b.add((hd[0, 3] + .3, cy_, hd[2, 3]), (.5, .44, .1), '#3A3E4A', mesh=RBOX)
        else: b.add((hd[0, 3] + .35, .1, hd[2, 3] + .2), (.5, .1, .44), '#3A3E4A', mesh=RBOX)
    b.addM(o['root'] @ T((0, 1.0, .02)) @ Sc((.78, .62, .5)), '#7E8696', mesh=RBOX)   # chest plate
    if spear > 0:
        if spear_drop is None or t < spear_drop:
            c, s_ = math.cos(yaw), math.sin(yaw); sp = (p[0] + c * .5 + s_ * .25, p[1] + 1.6, p[2] - s_ * .5 + c * .25)
            b.add(sp, (.07, 3.2, .07), '#6B4A2E', mesh=CYL); b.add((sp[0], sp[1] + 1.75, sp[2]), (.16, .45, .16), '#D8DCE6', mesh=SPH)
        else:
            u = min((t - spear_drop) / .35, 1.); c, s_ = math.cos(yaw), math.sin(yaw); a = 1.45 * u ** 2
            base = (p[0] + c * .5 + s_ * .7 * u, .05, p[2] - s_ * .5 + c * .7 * u)
            dirv = np.array((s_ * math.sin(a), math.cos(a), c * math.sin(a)))
            ctr = np.array(base) + dirv * 1.6; R = rotY(yaw) @ rotX(a)
            b.add(tuple(ctr), (.07, 3.2, .07), '#6B4A2E', R=R, mesh=CYL)

# ---------------------------------------------------------------- gate effects
def portal(b, t, k=1., flare=0.):
    x, y, z = GATE
    if k <= 0: return
    for i in range(3):
        r = (1.0 + .25 * math.sin(t * 3 + i * 2)) * k
        b.add((x + .05 + i * .02, 2.9, z), (.05, 5.4 * k - i * 1.2, 3.2 * k - i * .9), ['#5A2AB0', '#8A5AE8', '#C8A8FF'][i], emis=.5 + .3 * i * .5 + flare, fog=.3)
    for i in range(6):
        a = t * 2 + i; b.add((x + .2, 2.9 + math.sin(a) * 2.2 * k, z + math.cos(a) * 1.3 * k), (.12, .12, .12), '#FFFFFF', mesh=SPH, emis=1.5, fog=.2)
def footprints(b, t, t0, n=14, col='#5A4630'):
    """footprints in the dust behind the gate, appearing one by one going AWAY from the gate (-x)"""
    x, y, z = GATE
    for i in range(n):
        ti = t0 + i * .09
        if t < ti: break
        s_ = pop(t, ti, .15); fx = x - 1.0 - i * .75; fz = z + (.22 if i % 2 else -.22)
        b.add((fx, .03, fz), (.6 * s_, .02, .3 * s_), col); b.add((fx - .38 * s_, .03, fz), (.2 * s_, .02, .26 * s_), col)

# ---------------------------------------------------------------- sky / lights
DAY = dict(story.SUNNY if hasattr(story, 'SUNNY') else {}, L=(.45, .75, .55), sun=(1.25, 1.02, .78), amb=.62, sky=(.75, .7, .62), top=(.38, .55, .92), mid=(.9, .78, .62), hor=(1.0, .86, .66), fogd=240., fog=(1.0, .9, .75), shr=40.)
GOLD = dict(DAY, L=(.6, .45, .6), sun=(1.35, .92, .55), amb=.6, top=(.45, .42, .75), mid=(1.0, .7, .45), hor=(1.0, .68, .38), fog=(1.0, .78, .55), fogd=200.)
def night_env(lights=(), amb=.5):
    return dict(story.NIGHT_EXT, amb=amb, sun=(.26, .3, .5), lights=list(lights)[:11], fogd=150., shr=40.)
