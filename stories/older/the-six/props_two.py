"""The Six Part 2: The Masked King -- new sets, props and effects (8 Dec 2026). Builds on props_six (Part 1).
  plaza_set2(): Part 1 plaza WITHOUT the six static thrones (drawn dyn: whole for the recap, broken stumps now), without the plaza stalls
                and three right-hand houses (both dynamic now: rebuild + food pops), plus a fountain basin, and the LANDS BETWEEN field at LB.
  broken_thrones(b), whole_thrones(b), fountain(b, t, water, t0, dry), rebuild_house(b, i, t, t0, broken), food_stall(b, i, t, t0, full)
  crowd2(...)  Part 1 crowd + chest lights (life force), thread thickness, tired poses, grey look for the 'evil god' vision
  throne7(b, t, lit, eye)  the seventh throne (Part 1 seventh()) with an 'eye' glow on the emblem; KP = king seat; king7(b, t, **kw)
  roots(b, t, k)  glowing light-roots from the throne gripping his wrists and knees;  bowl(b, t)  offering bowl beside the throne
  lantern(b, p, t), mask_piece(b, p, yaw), photo_prop(b, c, R, w, h) (decal photo), dust(b, c, t, t0, n)  golden dust drifting up
  lands_between(b, t, k_gp, look)  glowing tree + Grandpa's silhouette;  envs: DAYW (approved neutral white sun), NIGHTS (moonlit summit + lantern), LBE (golden haze)."""
import math, numpy as np
from eng2 import B, T, Sc, Rm, rotX, rotY, rotZ, CUBE, CYL, SPH, RBOX
import story
from story import char, clamp, ease, eo, eob, blink, bob, hop, lerp, to_yaw
import props_six as P6
from props_six import *
from gods import throne, GODS, ORDER, _xadd
import king as K

KP = (SEVEN[0], SEVEN[1] + 1.05, SEVEN[2] + .35)        # approved king seat
KCH = (SEVEN[0], SEVEN[1] + 1.05 + 1.12, SEVEN[2] + .35 + .3)   # his chest (thread target)
KCAM = dict(eye=(SEVEN[0] + 1.6, SEVEN[1] + 2.0, SEVEN[2] + 6.2), tgt=(SEVEN[0], SEVEN[1] + 2.0, SEVEN[2]), fov=42)   # approved throne camera
FOUNT = (0., 0., 10.5)
RH = [(24., 0., -20 + 5.8 * k) for k in (1, 2, 3)]      # the three rebuild houses (right side, face x-)
STALLS = [(15.5, 0., 6.), (15.5, 0., 9.2), (15.5, 0., 12.4), (-14., 0., 12.4), (-14., 0., 15.6)]
LB = (-400., 0., 0.)                                   # the lands between
TREE = (LB[0], 0., LB[2] - 14.)
BOWLP = (SEVEN[0] + 1.75, SEVEN[1], SEVEN[2] + 1.25)
MUMP = (SEVEN[0] + .55, SEVEN[1], SEVEN[2] + 2.35)     # Mum kneeling at the foot of the throne (night), facing him
EMMAP = (SEVEN[0] + 1.75, SEVEN[1], SEVEN[2] + 3.45)    # Emma standing behind her
DAYW = dict(DAY, sun=(1.1, 1.07, 1.0), fog=(.95, .93, .9), amb=.5)
GOLDL = '#FFE27A'

# ---------------------------------------------------------------- static set
def plaza_set2():
    th0, ho0, st0 = P6.throne, P6.house, P6.stall
    def house_f(st, p, *a, **k):
        if any(abs(p[0] - q[0]) < .5 and abs(p[2] - q[2]) < .5 for q in RH): return
        ho0(st, p, *a, **k)
    P6.throne = lambda *a, **k: None; P6.house = house_f; P6.stall = lambda *a, **k: None
    try: st = P6.plaza_set()
    finally: P6.throne, P6.house, P6.stall = th0, ho0, st0
    x, y, z = FOUNT                                                              # fountain basin
    st.add((x, .35, z), (4.6, .7, 4.6), '#E6DCC6', mesh=CYL); st.add((x, .66, z), (4.0, .1, 4.0), '#8A7B66', mesh=CYL)
    st.add((x, 1.3, z), (.7, 2.0, .7), '#E6DCC6', mesh=CYL); st.add((x, 2.35, z), (1.8, .25, 1.8), '#E6DCC6', mesh=CYL)
    st.add((x, 2.8, z), (.4, .8, .4), '#D8C9A8', mesh=SPH)
    for k in range(3):                                                           # stair top: a little landing the lantern comes up
        st.add((0, TOP + .02, -31.4 - k * .01), (4.0, .04, .8), '#C8303A')
    lands_static(st)
    return st
def lands_static(st):
    x0, y0, z0 = LB
    st.add((x0, -.05, z0), (160, .1, 160), '#B8964E', tex=.08)
    for i in range(14):                                                          # soft rolling hills
        a = i * 2.39; r = 30 + (i % 4) * 9
        st.add((x0 + math.cos(a) * r, -2.5, z0 - 20 + math.sin(a) * r * .6), (26, 7 + (i % 3) * 2, 20), ['#E3C47A', '#D7B565', '#EBD08A'][i % 3], mesh=SPH)
    R = np.random.default_rng(5)
    for i in range(140):                                                         # grass tufts / flowers
        px, pz = R.uniform(-22, 22), R.uniform(-30, 14)
        st.add((x0 + px, .18, z0 + pz), (.12, .36, .12), '#C9A24A' if i % 5 else '#FFF2C0', R=rotZ(R.uniform(-.3, .3)), mesh=SPH, emis=.25 if i % 5 == 0 else 0.)
    tx, ty, tz = TREE                                                            # the tree trunk + branches (glowing canopy is dyn)
    st.add((tx, 2.6, tz), (.9, 5.2, .9), '#8A6A4A', mesh=CYL)
    for a, L in ((-.7, 2.6), (.6, 2.8), (.1, 2.0)):
        st.add((tx + math.sin(a) * L * .5, 5.0 + math.cos(a) * L * .4, tz), (.35, L, .35), '#8A6A4A', R=rotZ(-a), mesh=CYL)

# ---------------------------------------------------------------- thrones
def whole_thrones(b, eyes=1., gods=True, t=0.):
    for n in ORDER:
        tb = B(); throne(tb, (0, 0, 0), n); _xadd(b, tb, T(throne_seat(n)) @ Sc((ST, ST, ST)))
    if gods: gods_row(b, t, eyes=eyes)
BROKEN_X = dict(shadow=-15., storm=-10., fire=-5.5, sun=5.5, sea=10., stone=15.)
def broken_thrones(b, glow=.25):
    """six broken stumps (pushed apart so the seventh throne is visible from the plaza): dais, seat and a jagged half-back, cracked"""
    for i, n in enumerate(ORDER):
        c = GODS[n]; x, y, z = BROKEN_X[n], TOP, TZ
        b.add((x, y + .42, z), (5.0, .84, 4.2), '#D9CDB4', mesh=RBOX)
        b.add((x, y + 1.4, z - .3), (2.6, 1.2, 2.0), c['dark'], mesh=RBOX)
        for j, (ox, h, a) in enumerate(((-1.0, 2.6, .12), (-.2, 1.7, -.2), (.7, 2.2, .25), (1.25, 1.3, -.1))):
            b.add((x + ox, y + 2.0 + h / 2, z - 1.45), (.75, h, .55), c['dark'] if j % 2 else c['main'], R=rotZ(a), mesh=RBOX)
        for j in range(5):                                                       # rubble
            a = j * 1.3 + i; b.add((x + math.cos(a) * 2.6, y + .2, z + 1.2 + math.sin(a) * .9), (.5, .35, .45), c['main'], R=rotY(a), mesh=RBOX)
        b.add((x, y + 2.6, z - 1.15), (.08, 1.6, .05), '#FFF2C0', R=rotZ(.3 + i * .2), emis=glow, fog=.2)

def throne7(b, t, lit=1., eye=0., k=1.):
    """the seventh throne (Part 1 seventh()) + its emblem 'eye' (eye 0..1: the throne is the real god)"""
    seventh(b, t, k, lit)
    if eye > 0:   # an eye opening on the throne back, below the emblem
        SS = .62 * k; e = (SEVEN[0], SEVEN[1] + .6 + SS * 5.7, SEVEN[2] - SS * .82 + .45)
        b.add(e, (1.1 * eye, .5 * eye, .08), '#F2E6C8', mesh=SPH, emis=.3)
        b.add((e[0], e[1], e[2] + .05), (.34 * eye, .42 * eye, .06), '#FF9A2A', mesh=SPH, emis=1.6, fog=.1)
        b.add((e[0], e[1], e[2] + .08), (.1 * eye, .3 * eye, .04), '#1A1424', mesh=SPH)
def king7(b, t, **kw): return K.king(b, KP, 0., t, **kw)
import kit2
JAKE_FACE = dict(skin=kit2.LOOKS['me']['skin'], hair=kit2.LOOKS['me']['hair'])
GP_FACE = dict(skin=JAKE_FACE['skin'], hair='#3A2A1E')
def roots(b, t, k=1., o=None):
    """glowing light-roots growing out of the throne, gripping his wrists and knees"""
    if k <= 0: return
    pts = [(SEVEN[0] + sx * .45, SEVEN[1] + .62, SEVEN[2] + .9) for sx in (-1, 1)] + [(SEVEN[0] + sx * .9, SEVEN[1] + 1.3, SEVEN[2] + .3) for sx in (-1, 1)]
    tgts = [(KP[0] + sx * .2, KP[1] + .35, KP[2] + .75) for sx in (-1, 1)]
    if o is not None and o.get('l') is not None: tgts += [tuple(o['l'][:3, 3]), tuple(o['r'][:3, 3])]
    else: tgts += [(KP[0] - .5, KP[1] + .9, KP[2] + .3), (KP[0] + .5, KP[1] + .9, KP[2] + .3)]
    for i, (p, q) in enumerate(zip(pts, tgts)):
        w = .07 + .02 * math.sin(t * 9 + i)
        mid = ((p[0] + q[0]) / 2 + .15 * math.sin(i * 2.1), (p[1] + q[1]) / 2 + .1, (p[2] + q[2]) / 2)
        e1 = lerp(p, mid, min(1, k * 2)); beam(b, p, e1, w, GOLDL, 1.3)
        if k > .5: e2 = lerp(mid, q, min(1, (k - .5) * 2)); beam(b, mid, e2, w, GOLDL, 1.3)
        if k >= 1: b.add(q, (.24, .24, .24), '#FFF4C4', mesh=SPH, emis=1.2, fog=.2)
def bowl(b, t, ripple=1.):
    x, y, z = BOWLP
    b.add((x, y + .45, z), (.32, .9, .32), '#D8C9A8', mesh=CYL); b.add((x, y + .95, z), (.95, .18, .95), '#B8A27A', mesh=CYL)
    b.add((x, y + 1.02, z), (.8, .04, .8), '#2C4A6A', mesh=CYL)

def reflection(b, t):
    """the reflection in the bowl: an OLDER, grey, cracked mask in a hood, lying in the water (seen from above)"""
    x, y, z = BOWLP; yy = y + 1.06
    yy = y + 1.075
    b.add((x, yy, z), (.5, .01, .56), '#B8B2A4', mesh=SPH)                        # hood
    b.add((x, yy + .006, z + .03), (.32, .01, .38), '#7E8494', mesh=SPH)            # old mask, grey
    for sx in (-1, 1):
        b.add((x + sx * .075, yy + .012, z - .03), (.11, .005, .035), '#14161C', R=rotY(sx * .2))      # eye slits
        b.add((x + sx * .075, yy + .014, z - .03), (.06, .004, .012), '#FFE6A0', R=rotY(sx * .2), emis=.5)
    b.add((x, yy + .012, z + .11), (.1, .004, .016), '#2A2E3A')                    # mouth line
    for a, L, ox, oz in ((.5, .17, .07, .06), (-.6, .12, -.08, .1)):
        b.add((x + ox, yy + .014, z + oz), (.01, .004, L), '#14161C', R=rotY(a))
def lantern(b, p, t, k=1.):
    x, y, z = p
    b.add((x, y + .32, z), (.05, .3, .05), '#3A2A1A', mesh=CYL)
    b.add((x, y, z), (.26 * k, .34 * k, .26 * k), '#FFC870', mesh=RBOX, emis=1.1, fog=.3)
    b.add((x, y + .2, z), (.3, .06, .3), '#3A2A1A', mesh=RBOX); b.add((x, y - .2, z), (.3, .06, .3), '#3A2A1A', mesh=RBOX)
def mask_piece(b, p, yaw=0., s=1.):
    """a broken half of a steel mask (Grandpa's)"""
    G = T(p) @ Rm(rotY(yaw)) @ Sc((s, s, s))
    b.addM(G @ T((.0, 0, 0)) @ Sc((.26, .5, .17)), '#6F7A8E', mesh=SPH)
    b.addM(G @ T((.07, .09, .07)) @ Rm(rotZ(.15)) @ Sc((.12, .035, .02)), '#14161C')
    b.addM(G @ T((-.12, 0, .06)) @ Sc((.02, .5, .1)), '#3A4252')                   # the broken edge
    b.addM(G @ T((.02, -.05, .085)) @ Rm(rotZ(.7)) @ Sc((.012, .2, .01)), '#14161C')
def dust(b, c, t, t0, n=24, rise=3.5, spread=.7, col=GOLDL, dur=3.):
    """soft golden dust drifting up and away from c (someone's light going to the lands between)"""
    u = t - t0
    if u < 0: return
    for i in range(n):
        ph = (i * .618) % 1.; f = clamp((u - ph * .8) / dur)
        if f <= 0 or f >= 1: continue
        a = i * 2.4 + u * .7; r = spread * (.3 + f)
        s = .07 * (1 - f) + .02
        b.add((c[0] + math.cos(a) * r, c[1] + (i % 5) * .12 - .3 + f * rise, c[2] + math.sin(a) * r), (s, s, s), col, mesh=SPH, emis=1.3, fog=.2)
def tears(b, hd, t, amt=1.):
    """crying face (house_test.py style): drops sliding down the cheeks + a wet streak"""
    for sx, ph in ((-1, 0.), (1, .5)):
        u = ((t * .8 + ph) % 1.)
        b.addM(hd @ T((sx * .12, .2 - u * .22, .245)) @ Sc((.045, .07, .03)), '#9FD8FF', mesh=SPH, emis=.8 * amt, fog=.1)
        b.addM(hd @ T((sx * .12, .19, .24)) @ Sc((.03, .12, .015)), '#BFE6FF', emis=.5 * amt, fog=.1)
def chest(b, p, k=1., col='#FFD45A', y=1.15, z=.27, yaw=math.pi):
    """a person's light glowing in their chest (their life force); k scales it"""
    if k <= 0: return
    z = abs(z); c = (p[0] + math.sin(yaw) * z, p[1] + y, p[2] + math.cos(yaw) * z)   # always on the front of the chest
    b.add(c, (.13 * k, .13 * k, .13 * k), '#FFF6D0', mesh=SPH, emis=1.4, fog=.2); b.add(c, (.24 * k, .24 * k, .05), col, mesh=SPH, emis=.6, fog=.2)
    return c

# ---------------------------------------------------------------- the city: fountain, rebuild houses, stalls
def fountain(b, t, water=1., t0=-9., dry=0.):
    x, y, z = FOUNT
    if water <= 0:
        for j in range(4): b.add((x + math.cos(j * 1.6) * 1.2, .74, z + math.sin(j * 1.6) * 1.2), (.4, .06, .3), '#6A5A46', R=rotY(j))   # cracked dry bed
        return
    k = pop(t, t0, .3) * water
    b.add((x, .72, z), (3.9 * min(1, k), .05, 3.9 * min(1, k)), '#5AB0E8', mesh=CYL, emis=.15)
    b.add((x, 3.2 + .6 * k, z), (.28, 1.4 * k + .01, .28), '#BFE6FF', mesh=CYL, emis=.35, fog=.3)
    for i in range(10):                                                          # arcs of droplets
        a = i / 10 * 2 * math.pi
        for j in range(4):
            f = ((t * 1.3 + j / 4) % 1.); r = .3 + f * 1.4 * k; hh = 3.8 * k + 1.6 * f * (1 - f) * 4 * k - f * 2.6 * k
            b.add((x + math.cos(a) * r, max(.75, hh), z + math.sin(a) * r), (.1, .14, .1), '#CFEFFF', mesh=SPH, emis=.4, fog=.2)
    if t0 > -5: burst(b, (x, 3.6, z), t, t0, '#CFEFFF', 16, 2.6, .25)
def rebuild_house(b, i, t, t0=None, broken=0.):
    """one of the three right-hand houses. t0: pieces pop back in from t0; broken 0..1 crumbles it (vision)"""
    p = RH[i]; hb = B(); P6.house(hb, p, h=5 + ((i + 1) % 3) * 1.4, k=i + 4, face='x-')
    if t0 is None and broken <= 0: _xadd(b, hb, np.eye(4, dtype=np.float32)); return
    if t0 is not None and t < t0:   # broken state: low walls, no roof, rubble
        x, y, z = p
        b.add((x, 1.2, z), (5.4, 2.4, 5.4), HOUSE_C[i % 4], pat='brick', col2='#C9B48E')
        for j in range(6): b.add((x - 3.0 - (j % 3) * .5, .3, z - 2 + j * .8), (.8, .6, .7), '#B9A688', R=rotY(j), mesh=RBOX)
        return
    rows = [r for rs in hb.rows for r in rs]
    for kk, rs in enumerate(hb.rows):
        for j, r in enumerate(rs):
            if t0 is not None: s = pop(t, t0 + (j % 7) * .07, .2)
            else: s = 1. - clamp((broken * 1.4) - (j % 7) * .06)
            if s <= 0: continue
            M = r[:16].reshape(4, 4).T; c = M[:3, 3].copy()
            if broken > 0: c[1] -= (1 - s) * 2.5
            G = T(tuple(c)) @ Sc((s, s, s)) @ T(tuple(-M[:3, 3])); r2 = r.copy(); r2[:16] = (G @ M).T.reshape(-1); b.rows[kk].append(r2)
def food_stall(b, i, t, t0=None, full=1.):
    x, y, z = STALLS[i]; col = ROOF_C[i]
    b.add((x, .55, z), (2.2, 1.1, 1.2), '#8A5A34', pat='planks', col2='#6A4224')
    for o in (-1, 1): b.add((x + o * 1.05, 1.4, z + .55), (.1, 2.8, .1), '#5A3A24')
    b.add((x, 2.85, z + .2), (2.6, .12, 1.8), col, R=rotX(.25))
    for k in range(10):
        s = (pop(t, t0 + k * .06, .2) if t0 is not None else 1.) * full
        if s <= 0: continue
        b.add((x - .85 + (k % 5) * .42, 1.22 + (k // 5) * .22, z - .15 + (k // 5) * .3), (.3 * s, .26 * s, .3 * s), ['#E84A3A', '#F2B91F', '#5AB04A', '#F08C3A', '#B04AE0'][k % 5], mesh=SPH)

# ---------------------------------------------------------------- crowd with life lights
GREY_LOOK = dict(skin='#B8B8B8', hair='#6A6A6A', hs='short', top='#8A8A8A', top2='#6A6A6A', tpat=None, pants='#5A5A5A', ppat=None, sleeves='long')
def crowd2(b, t, threads=1., w=1., cull=None, skip=(), target=KCH, tired=0., chests=1., grey=0., stand=False, cheer=False, arms_up=1., grow=1., pulses=True, dim=1., col=GOLDL, kneel=True):
    """the city kneeling to the masked king: threads from their hands to his chest, a light in every chest.
    w thread thickness; tired 0..1 slumps them (sad faces); grey 0..1 drains their lights (vision); stand/cheer = standing crowd"""
    for ri, ci, p in SPOTS:
        if cull and math.hypot(p[0] - cull[0][0], p[2] - cull[0][2]) < cull[1]: continue
        if any(abs(p[0] - q[0]) < .8 and abs(p[2] - q[2]) < .8 for q in skip): continue
        look = LOOKS_X[(ri * 5 + ci) % len(LOOKS_X)] if grey < .5 else GREY_LOOK
        old = look == 'old'
        if stand or not kneel:
            if cheer:
                sx, sy = squash(t, (ri + ci) * .07 % 1.); h = abs(math.sin(t * 5 + ri + ci)) * .25
                tmp = B(); char(tmp, (p[0], h, p[2]), math.pi, look, arms={'l': (-2.8, .5), 'r': (-2.8, .5)}, expr='happy', head=bob(t, ci), blink=blink(t, ci + ri)); xadd(b, tmp, p, (sx, sy, sx))
            else:
                char(b, p, math.pi, look, expr='sad' if tired > .5 else 'neutral', head=(0, .3 * tired, 0), blink=blink(t, ci + ri))
            if chests: chest(b, (p[0], 0, p[2]), chests * (1 - grey) * (.55 if old else 1.), y=1.15, z=-.27)
            continue
        kneeler(b, p, look, t, ci + ri, lean=-.15 + .35 * tired, arms_up=arms_up * (1 - .4 * tired), expr='sad' if tired > .4 else 'neutral',
                head=(0, -.3 * arms_up + .45 * tired, 0))
        if chests: chest(b, (p[0], -.5, p[2]), chests * (1 - .8 * grey) * (.5 if old else 1.), y=1.15, z=-.27)
        if threads > 0 and has_thread(ri, ci):
            h = hand_pt(p); q = tuple(h[i] + (target[i] - h[i]) * grow for i in range(3))
            ww = .075 * threads * w * (.45 if old else 1.); cc = col if grey < .5 else '#9AA0B0'
            if grow > 0: beam(b, h, q, ww, cc, 1.15 * dim * (.5 if old else 1.))
            if pulses and grow >= 1:
                for j in range(2):
                    f = ((t * .55 + j * .5 + ci * .13) % 1.)
                    orb(b, tuple(h[i] + (target[i] - h[i]) * f for i in range(3)), .17 * threads * min(w, 1.6), '#FFFFFF', cc, 1.3 * dim)

# ---------------------------------------------------------------- the lands between
def lands_between(b, t, k_gp=1., look_back=1., gp_pos=None):
    tx, ty, tz = TREE
    for i in range(26):                                                          # glowing canopy
        a = i * 2.4; r = 1.2 + (i % 4) * .7
        b.add((tx + math.cos(a) * r, 6.6 + math.sin(i * 1.7) * 1.2, tz + math.sin(a) * r * .7), (1.5, 1.2, 1.4), ['#E8C860', '#F2D470', '#D8B04A'][i % 3], mesh=SPH, emis=.35, fog=.4)
    for i in range(30):                                                          # drifting motes
        f = (t * .08 + i * .033) % 1.; a = i * 1.9
        b.add((LB[0] + math.cos(a) * (4 + i % 9), .5 + f * 9, LB[2] - 8 + math.sin(a) * 6), (.07, .07, .07), '#FFF6D0', mesh=SPH, emis=1.2, fog=.3)
    if k_gp > 0:   # Grandpa's silhouette under the tree, looking back
        gp = gp_pos or (tx + 1.3, 0., tz + 1.6)
        DARK = dict(skin='#4A3A30', hair='#2A2018', hs='short', top='#5A4A3A', top2='#5A4A3A', tpat=None, pants='#3A2E26', ppat=None, sleeves='long')
        tmp = B(); char(tmp, gp, math.pi + .6 * (1 - look_back), DARK, head=(.0, 0, 0), blink=0.); xadd(b, tmp, gp, (k_gp, k_gp, k_gp))
        b.add((gp[0], 1.2, gp[2] - .25), (.14, .14, .06), '#FFF6D0', mesh=SPH, emis=1.2, fog=.2)
LBE = dict(DAY, L=(.3, .8, .5), sun=(1.0, .88, .66), amb=.5, sky=(.8, .7, .5), top=(.75, .62, .4), mid=(.95, .8, .55), hor=(1.0, .88, .66), fog=(.92, .8, .58), fogd=120., shr=30.)
def night_summit(extra=()):
    L = [((KP[0] + 1.3, TOP + .9, KP[2] + 2.6), 4.5, (1.1, .75, .42)),          # Mum's lantern (warm)
         ((0, TOP + 9, -30), 26., (.45, .55, 1.1)),                               # moon fill (cool)
         ((0, TOP + 4, -40), 8., (.5, .45, .35)), ((-8, 3, -6), 14., (1.2, .9, .5)), ((8, 3, -6), 14., (1.2, .9, .5))] + list(extra)
    return night_env(L, .42)
def night_floor(b):
    """darker summit floor for night shots (the pale tiles read bluish-white at night)"""
    b.add((0, TOP + .045, -40.), (40, .02, 18), '#4A4660', pat='tiles', col2='#3A364E')
def moon(b):
    b.add((-30, TOP + 38, -110), (9, 9, 1), '#E8EEFF', mesh=SPH, emis=1.0, fog=0.)
