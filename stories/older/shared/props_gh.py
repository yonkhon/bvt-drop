"""Gearhold kit (13 Dec 2026, 'The Oiler'): a brass town built on top of a giant engine.
Great Gear (the plaza symbol, turns, push bars), gold keys + keyhole plates, adult crowd that raises/turns keys,
Jake the Oiler (oil smudges, wrench), Mayor Rex Gleam (gold suit, top hat, gold gloves, oily hand under the glove),
Old Nell (overalls, goggles), Mr. Boone (barber apron), Dana (bus driver cap), Grandma Rosa, a bus, a barber chair,
the key bin, the golden lever (falls off; its cable leads nowhere), a giant in-world screen, the pressure gauge,
wall gears in the tunnels, sinking houses, the Oilers' name wall (cave = engine heart)."""
import math, numpy as np
from props_rz import *
import props_rz as PR
import adult as A
from PIL import Image, ImageDraw, ImageFont

BRASS, BRASS2, DARKB, OIL = '#D9A93A', '#B8862A', '#5A4626', '#17130F'
GC = qp(0, DAIS_H + 5.4, -1.5)          # Great Gear centre (axis along z)
GR_ = 4.6                                # Great Gear radius
FBK = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'

# ------------------------------------------------------------------ looks
A.LOOKS.update({
 'rex': dict(skin='#F0C8A0', hair='#C9CCD4', hs='short', top='#F3E7C8', top2='#000000', tpat=None, pants='#D9A93A', ppat=None, sleeves='long'),
 'nell': dict(skin='#E9B48C', hair='#DADADF', hs='bun', top='#6E5236', top2='#000000', tpat=None, pants='#5A4430', ppat=None, sleeves='long'),
 'boone': dict(skin='#D9A27E', hair='#2A1E16', hs='short', top='#E9E6E0', top2='#000000', tpat=None, pants='#2A2F3A', ppat=None, sleeves='short'),
 'dana': dict(skin='#8C5A3C', hair='#151012', hs='cap', cap='#1F7A6E', top='#2E8C7E', top2='#000000', tpat=None, pants='#23302E', ppat=None, sleeves='short'),
 'gran': dict(skin='#E9B48C', hair='#BDBDC4', hs='bun', top='#7FA36A', top2='#000000', tpat=None, pants='#3A3A44', ppat=None, sleeves='long'),
 'c1': dict(skin='#F2C9A0', hair='#6B3A1E', hs='long', top='#E0574F', top2='#000000', tpat=None, pants='#2E3A5C', ppat=None, sleeves='long'),
 'c2': dict(skin='#C98E62', hair='#1A1A1E', hs='short', top='#3D6FC0', top2='#000000', tpat=None, pants='#2A2A30', ppat=None, sleeves='long'),
 'c3': dict(skin='#F7D6B8', hair='#E8C15A', hs='pony', top='#5BB56A', top2='#000000', tpat=None, pants='#3A3A44', ppat=None, sleeves='long'),
 'c4': dict(skin='#8C5A3C', hair='#120E0C', hs='bun', top='#F2A93B', top2='#000000', tpat=None, pants='#2A2A30', ppat=None, sleeves='long'),
 'c5': dict(skin='#E2B48E', hair='#3A2418', hs='messy', top='#8E5BC4', top2='#000000', tpat=None, pants='#1D1D22', ppat=None, sleeves='long'),
 'c6': dict(skin='#F4D2B4', hair='#7A3E1C', hs='long', top='#F06292', top2='#000000', tpat=None, pants='#2A3550', ppat=None, sleeves='long'),
 'c7': dict(skin='#D9A27E', hair='#2B1D16', hs='short', top='#26A69A', top2='#000000', tpat=None, pants='#2E2E36', ppat=None, sleeves='long'),
 'c8': dict(skin='#F2C9A0', hair='#BDBDC4', hs='short', top='#A1887F', top2='#000000', tpat=None, pants='#3A3A44', ppat=None, sleeves='long'),
})
CLOOKS = ['c1', 'c2', 'c3', 'c4', 'c5', 'c6', 'c7', 'c8']

def key(b, M, s=1., glow=0.):
    """gold key in local frame M (shaft along +y)"""
    b.addM(M @ T((0, -.05, 0)) @ Rm(rotX(math.pi / 2)) @ Sc((.17 * s, .05 * s, .17 * s)), '#F2C94C', mesh=CYL, emis=.25 + .5 * glow)
    b.addM(M @ T((0, .12 * s, 0)) @ Sc((.035 * s, .26 * s, .035 * s)), '#F2C94C', emis=.25 + .5 * glow)
    for k in range(2): b.addM(M @ T((.04 * s, (.2 + k * .06) * s, 0)) @ Sc((.06 * s, .03 * s, .03 * s)), '#F2C94C', emis=.25 + .5 * glow)
def hand_key(b, o, side='r', turn=0., up=True, glow=0.):
    hp = pt(o[side]); M = T(hp) @ Rm(rotY(0.)) @ Rm(rotZ(turn)) @ (T((0, .08, 0)) if up else Rm(rotX(math.pi / 2)))
    key(b, M, 1.1, glow)
def keyhole(b, p, yaw=0., s=1.):
    M = T(p) @ Rm(rotY(yaw))
    b.addM(M @ Sc((.34 * s, .5 * s, .05)), BRASS, mesh=RBOX)
    b.addM(M @ T((0, .06 * s, .03)) @ Rm(rotX(math.pi / 2)) @ Sc((.1 * s, .02, .1 * s)), '#141210', mesh=CYL)
    b.addM(M @ T((0, -.05 * s, .03)) @ Sc((.05 * s, .14 * s, .02)), '#141210')

# ------------------------------------------------------------------ cast
def jake(b, p, yaw, wrench=True, smudge=True, **kw):
    o = PR.jake(b, p, yaw, **kw); hd = o['head']
    if smudge:
        for (x, y, s) in ((.15, .12, .07), (-.12, .02, .05), (.05, -.06, .04)): b.addM(hd @ T((x, y, .262)) @ Sc((s, s * .6, .01)), '#3A2E24')
    if wrench:
        hp = pt(o['l']); M = T(hp) @ Rm(rotZ(.25))
        b.addM(M @ T((0, -.3, 0)) @ Sc((.06, .62, .05)), '#8E959E'); b.addM(M @ T((0, -.64, 0)) @ Sc((.2, .12, .06)), '#8E959E')
    return o
def rex(b, p, yaw, gloves=True, hat=True, oil_cuff=True, **kw):
    """Mayor Rex Gleam: silver slicked hair, long gold coat, top hat, gold gloves; oil under the right glove"""
    o = A.person(b, p, yaw, 'rex', **kw); A._coat(b, o['root'], '#E2B33C', long=True, collar='#F7DC7A'); hd = o['head']
    if hat:
        b.addM(hd @ T((0, .5, 0)) @ Sc((.62, .05, .62)), '#1C1C22', mesh=CYL); b.addM(hd @ T((0, .78, 0)) @ Sc((.42, .55, .42)), '#1C1C22', mesh=CYL)
        b.addM(hd @ T((0, .58, 0)) @ Sc((.43, .08, .43)), BRASS, mesh=CYL, emis=.2)
    for side in ('l', 'r'):
        hp = pt(o[side])
        if gloves: b.add(hp, (.2, .2, .2), '#F2C94C', mesh=SPH, emis=.15)
        else: b.add(hp, (.19, .19, .19), OIL, mesh=SPH)
    if oil_cuff and gloves: b.add(pt(o['r'], (0, .12, 0)), (.14, .05, .14), OIL, mesh=CYL)
    t = o['root'] @ T((0, A.LEG, 0))
    for sy in (.3, .55): b.addM(t @ T((0, sy, .215)) @ Sc((.07, .07, .02)), '#FFF3B0', mesh=SPH, emis=.3)
    return o
def nell(b, p, yaw, **kw):
    o = A.person(b, p, yaw, 'nell', **kw); hd = o['head']; t = o['root'] @ T((0, A.LEG, 0))
    b.addM(t @ T((0, A.TH * .45, .2)) @ Sc((.5, A.TH * .7, .03)), '#8A6A44', mesh=RBOX)
    for sx in (-1, 1): b.addM(hd @ T((sx * .1, .42, .2)) @ Rm(rotX(math.pi / 2 - .5)) @ Sc((.13, .04, .13)), BRASS, mesh=CYL)
    return o
def boone(b, p, yaw, **kw):
    o = A.person(b, p, yaw, 'boone', **kw); t = o['root'] @ T((0, A.LEG, 0)); hd = o['head']
    b.addM(t @ T((0, A.TH * .3, .2)) @ Sc((.6, A.TH * .95, .03)), '#FFFFFF', mesh=RBOX)
    b.addM(hd @ T((0, .1, .27)) @ Sc((.2, .05, .04)), '#2A1E16', mesh=RBOX)
    return o
def dana(b, p, yaw, **kw): return A.person(b, p, yaw, 'dana', **kw)
def rosa(b, p, yaw, **kw): return A.person(b, p, yaw, 'gran', **kw)
def extra(b, p, yaw, i, **kw): return A.person(b, p, yaw, CLOOKS[i % len(CLOOKS)], **kw)

def acrowd(b, spots, t, look_at, react='happy', laugh=0., jump=0., seed=0, scared=0., cam=None, cull=3.0, sit=0., keys=0., key_up=1., turn=0., push=0.):
    """ADULT crowd (replaces the kid crowd in zth). keys>0: everyone holds a gold key; key_up raises it; turn rotates it"""
    rg = np.random.default_rng(seed); out = []
    for i, p in enumerate(spots):
        if cam is not None and math.dist((p[0], p[1] + 2., p[2]), cam['eye']) < cull: continue
        yaw = to_yaw(p, look_at) + rg.uniform(-.25, .25)
        ex = react if isinstance(react, str) else react[i % len(react)]
        bo = abs(math.sin(t * 9 + i)) * .06 * laugh + hop(((t * 1.3 + i * .37) % 1.2), .0, .25, .4) * jump
        if keys > 0: arms = {'r': (-1.3 - 1.3 * key_up + .1 * math.sin(t * 3 + i), .15)}
        elif jump and i % 2: arms = {'l': (-2.6 + .3 * math.sin(t * 8 + i), .4), 'r': (-2.6 + .3 * math.cos(t * 8 + i), .4)}
        elif scared and i % 3 == 0: arms = {'l': (-1.2, .2), 'r': (-1.2, -.2)}
        elif push: arms = {'l': (-1.45, .15), 'r': (-1.45, -.15)}
        else: arms = None
        pp = (p[0], p[1] + bo - (.26 if sit else 0.), p[2])
        o = A.person(b, pp, yaw, CLOOKS[(i * 7 + seed) % len(CLOOKS)], sit=sit, expr=ex, head=(.15 * math.sin(t * 1.1 + i), -.08 * laugh * abs(math.sin(t * 9 + i)), 0),
                     blink=blink(t, i), arms=arms, mouth=(.45 + .3 * math.sin(t * 12 + i)) * max(laugh, jump * .6), lean=.12 * push)
        if keys > 0: hand_key(b, o, 'r', turn * (1 if i % 2 else .8), glow=keys - 1 if keys > 1 else 0.)
        out.append(o)
    return out

# ------------------------------------------------------------------ the Great Gear (plaza symbol)
def great_gear(b, t, lit=1., dark=0., crack=0., shards=0., ang=None, glow=0., **kw):
    """giant vertical brass gear on the dais; ang = rotation (default slow turn); dark -> stopped + dull; glow -> power burst"""
    if ang is None: ang = t * .25 * (1 - dark)
    c1 = '#8A7448' if dark > .5 else BRASS; em = .1 + .25 * lit * (1 - dark) + .6 * glow
    M = T(GC) @ Rm(rotZ(ang))
    b.add((GC[0], DAIS_H + 1.4, GC[2]), (1.6, 2.8, 1.6), DARKB, mesh=CYL)                       # stand
    b.add((GC[0], DAIS_H + .3, GC[2]), (3.4, .6, 2.4), '#6E5530', mesh=RBOX)
    for k in range(28):                                                                           # rim + teeth
        a = k / 28 * 2 * math.pi
        b.addM(M @ Rm(rotZ(a)) @ T((0, GR_ - .2, 0)) @ Sc((1.1, .6, .9)), c1, mesh=RBOX, emis=em)
        b.addM(M @ Rm(rotZ(a)) @ T((0, GR_ + .35, 0)) @ Sc((.6, .7, .8)), c1, mesh=RBOX, emis=em)
    for k in range(6):                                                                            # spokes
        a = k / 6 * 2 * math.pi; b.addM(M @ Rm(rotZ(a)) @ T((0, GR_ / 2, 0)) @ Sc((.55, GR_, .5)), BRASS2, mesh=RBOX, emis=em * .8)
    b.addM(M @ Rm(rotX(math.pi / 2)) @ Sc((2.0, 1.0, 2.0)), BRASS2, mesh=CYL, emis=em)             # hub
    b.addM(M @ T((0, 0, .5)) @ Rm(rotX(math.pi / 2)) @ Sc((1.3, .08, 1.3)), '#F2D27A', mesh=CYL, emis=em)
    b.addM(T(GC) @ T((0, .18, .56)) @ Rm(rotX(math.pi / 2)) @ Sc((.42, .04, .42)), '#141210', mesh=CYL)   # big keyhole (does not spin)
    b.addM(T(GC) @ T((0, -.22, .56)) @ Sc((.22, .6, .04)), '#141210')
    for k in range(12):                                                                           # push bars (capstan handles)
        a = k / 12 * 2 * math.pi + math.pi / 12; q = M @ Rm(rotZ(a)) @ T((0, GR_ - .3, .9))
        b.addM(q @ Rm(rotX(math.pi / 2)) @ Sc((.14, 1.2, .14)), '#6E5A44', mesh=CYL)
    if lit > .05 and dark < .5:
        for k in range(14):
            a = k / 14 * 2 * math.pi; b.addM(M @ Rm(rotZ(a)) @ T((0, GR_ - .2, .48)) @ Sc((.22, .22, .1)), '#FFF3B0', mesh=SPH, emis=.9 * lit, fog=.3)
    if glow > .02:
        for k in range(16):
            a = k * .393 + t * 2.; r = GR_ + .8 + .6 * math.sin(t * 5 + k)
            b.add((GC[0] + math.sin(a) * r, GC[1] + math.cos(a) * r, GC[2] + .6), (.22 * glow,) * 3, '#FFE9A0', mesh=SPH, emis=1., fog=.2)
def gear_bottom(): return (GC[0], DAIS_H, GC[2] + 1.6)

# ------------------------------------------------------------------ machine-town dressing (static)
def wall_gear_static(b, p, r, axis='z', col=BRASS2):
    R = rotX(math.pi / 2) if axis == 'z' else rotZ(math.pi / 2)
    b.add(p, (r * 2, .3, r * 2), col, mesh=CYL, R=R)
    for k in range(12):
        a = k / 12 * 2 * math.pi
        if axis == 'z': b.addM(T(p) @ Rm(rotZ(a)) @ T((0, r, 0)) @ Sc((r * .35, r * .3, .32)), col, mesh=RBOX)
        else: b.addM(T(p) @ Rm(rotX(a)) @ T((0, r, 0)) @ Sc((.32, r * .3, r * .35)), col, mesh=RBOX)
    b.add(p, (r * .5, .4, r * .5), DARKB, mesh=CYL, R=R)
def machine_dress(b):
    rg = np.random.default_rng(21)
    for k in range(9):                                                   # giant gears + chimneys behind the plaza houses
        a = -1.1 + k / 8 * 2.2; R = 40 + rg.uniform(0, 12); p = qp(math.sin(a) * R, 0, -math.cos(a) * R - 4)
        r = rg.uniform(4, 7); wall_gear_static(b, (p[0], r + 3, p[2]), r, 'z', [BRASS2, '#A8763A', '#C99A3E'][k % 3])
        h = rg.uniform(14, 24); b.add((p[0] + 6, h / 2, p[2] - 3), (1.6, h, 1.6), '#7A5A44', mesh=CYL); b.add((p[0] + 6, h, p[2] - 3), (2.0, .6, 2.0), '#3A2E24', mesh=CYL)
    for x in (-27 + 7, 27 - 7):                                          # pipes along the plaza houses
        b.add(qp(x, 5.8, 10), (.5, 50, .5), '#9A7A4A', mesh=CYL, R=rotX(math.pi / 2))
    for z in np.arange(-80, 50, 9.):                                     # street: pipes + small gears on house fronts
        for s in (-1, 1):
            wall_gear_static(b, (s * 10.85, 4.2, z + 2.5), .9, 'x')
            b.add((s * 10.9, 6.0, z), (.3, 9., .3), '#9A7A4A', mesh=CYL, R=rotX(math.pi / 2))
    x, y, z = DQ                                                          # tunnel: pipes overhead already; add brass ribs
    for k in range(7): b.add((x, 4.2, z + 8 - k * 5.5), (7.2, .3, .3), '#7A5A3A')
def cave_dress(b):
    x, y, z = CAVE
    b.add((x, 9, z - 6.6), (30, 18, .6), '#3A2E22', tex=.3, texres=1.5)
    for (dx, dy, r) in ((-8, 6, 4.), (8, 6.5, 4.5), (-3, 12, 3.), (4, 13, 2.6)): wall_gear_static(b, (x + dx, dy, z - 6.0), r, 'z', '#8A6A34')
    b.add((x, 2.6, z - 6.15), (7.6, 5.0, .25), '#6E5530')                 # name wall frame
def cave_gh(b):
    x, y, z = CAVE
    b.add((x, -.1, z), (30, .2, 30), '#3A3028', tex=.3, texres=2.)
    b.add((x, 9, z - 7), (30, 18, 1), '#2A2018', tex=.35, texres=1.5)
    for s_ in (-1, 1): b.add((x + s_ * 9, 9, z), (1, 18, 30), '#2E241C', tex=.3)
    b.add((x, 15, z), (30, 1, 30), '#1E1812')
    for k in range(6): b.add((x - 7 + k * 2.8, 12.5, z - 3 + (k % 2) * 3), (.5, .5, 14), '#6E5530', mesh=CYL, R=rotX(math.pi / 2))
def sets_gh():
    st = town(); square(st); machine_dress(st); dim_quarter(st); cave_gh(st); cave_dress(st); return st

# ------------------------------------------------------------------ dynamic props
def spin_gear(b, p, r, ang, axis='x', col=BRASS2, emis=0.):
    Rb = Rm(rotZ(math.pi / 2)) if axis == 'x' else Rm(rotX(math.pi / 2))
    M = T(p) @ (Rm(rotX(ang)) if axis == 'x' else Rm(rotZ(ang)))
    b.addM(T(p) @ Rb @ Sc((r * 2, .25, r * 2)), col, mesh=CYL, emis=emis)
    for k in range(10):
        a = k / 10 * 2 * math.pi
        if axis == 'x': b.addM(M @ Rm(rotX(a)) @ T((0, r, 0)) @ Sc((.28, r * .3, r * .32)), col, mesh=RBOX, emis=emis)
        else: b.addM(M @ Rm(rotZ(a)) @ T((0, r, 0)) @ Sc((r * .32, r * .3, .28)), col, mesh=RBOX, emis=emis)
    for k in range(4):
        a = k / 4 * math.pi
        if axis == 'x': b.addM(M @ Rm(rotX(a)) @ Sc((.2, r * 1.8, .18)), DARKB, emis=emis)
        else: b.addM(M @ Rm(rotZ(a)) @ Sc((.18, r * 1.8, .2)), DARKB, emis=emis)
def tunnel_gears(b, t, speed=1.):
    x, y, z = DQ
    for k, zz in enumerate((6, 1, -4, -9, -14)):
        for s in (-1, 1): spin_gear(b, (x + s * 3.25, 1.6 + (k % 2) * .5, z + zz), .9 + .2 * (k % 2), s * t * 1.2 * speed + k, 'x')
def oil_can(b, M):
    b.addM(M @ Sc((.22, .26, .22)), '#C0392B', mesh=CYL); b.addM(M @ T((0, .2, .12)) @ Rm(rotX(.9)) @ Sc((.04, .3, .04)), '#8E959E', mesh=CYL)
def drip(b, p, t, ph=0.):
    u = (t * 1.4 + ph) % 1.; b.add((p[0], p[1] - u * .9, p[2]), (.05, .09, .05), OIL, mesh=SPH)
def bus(b, p, yaw=0., smoke=0., t=0.):
    M = T(p) @ Rm(rotY(yaw))
    b.addM(M @ T((0, 1.7, 0)) @ Sc((2.6, 2.6, 9.)), '#F5C518', mesh=RBOX)
    b.addM(M @ T((0, .55, 0)) @ Sc((2.65, .3, 9.05)), '#2B2F38')
    for k in range(5):
        for s in (-1, 1): b.addM(M @ T((s * 1.31, 2.2, -3.2 + k * 1.6)) @ Sc((.04, .9, 1.3)), '#BFE3F7', emis=.2)
    b.addM(M @ T((0, 2.2, 4.51)) @ Sc((2.2, 1.1, .04)), '#BFE3F7', emis=.2)
    b.addM(M @ T((0, 3.1, 4.52)) @ Sc((1.6, .35, .04)), '#1C1C22')
    for s in (-1, 1):
        for zz in (-3., 3.): b.addM(M @ T((s * 1.25, .45, zz)) @ Rm(rotZ(math.pi / 2)) @ Sc((.9, .4, .9)), '#1C1C22', mesh=CYL)
        b.addM(M @ T((s * .8, 1.0, 4.52)) @ Sc((.3, .2, .04)), '#FFF3B0', emis=.6)
    if smoke > 0:
        for k in range(6):
            u = (t * .6 + k / 6) % 1.; b.add(pt(M, (.9, 3.2 + u * 2.4, -4.2 - u)), (.6 + u, .6 + u, .6 + u), '#9A9AA4', mesh=SPH, fog=.6)
    return M
def barber(b, p, yaw=0., pole_t=0.):
    M = T(p) @ Rm(rotY(yaw))
    b.addM(M @ T((0, .5, 0)) @ Sc((.7, .12, .7)), '#3A2E24'); b.addM(M @ T((0, .25, 0)) @ Sc((.2, .5, .2)), '#8E959E', mesh=CYL)
    b.addM(M @ T((0, .62, 0)) @ Sc((.8, .2, .8)), '#B3262E', mesh=RBOX); b.addM(M @ T((0, 1.15, -.38)) @ Sc((.8, 1.0, .16)), '#B3262E', mesh=RBOX)
    q = pt(M, (1.3, 0, -.6)); b.add((q[0], 1.2, q[2]), (.14, 2.4, .14), '#D8D8DC', mesh=CYL)
    for k in range(6):
        b.add((q[0], .5 + k * .3 + (pole_t * .3) % .3, q[2]), (.24, .12, .24), '#E53935' if k % 2 else '#FFFFFF', mesh=CYL)
    b.add((q[0], 2.45, q[2]), (.3, .2, .3), BRASS, mesh=SPH)
    keyhole(b, (q[0], 1.45, q[2] + .14), 0., .7)
    return M
def rocking_chair(b, p, yaw=0., rock=0.):
    M = T(p) @ Rm(rotY(yaw)) @ Rm(rotX(rock))
    b.addM(M @ T((0, .55, 0)) @ Sc((.9, .1, .8)), '#8A5A3B'); b.addM(M @ T((0, 1.15, -.38)) @ Rm(rotX(-.15)) @ Sc((.9, 1.1, .1)), '#8A5A3B')
    for s in (-1, 1): b.addM(M @ T((s * .42, .1, 0)) @ Sc((.08, .08, 1.3)), '#6E4426', mesh=RBOX)
def key_bin(b, p, fill=1.):
    x, y, z = p
    b.add((x, 1.0, z), (3.4, 2.0, 2.4), '#5A6470', mesh=RBOX); b.add((x, 2.02, z), (3.5, .12, 2.5), '#3A424C')
    rg = np.random.default_rng(5)
    for k in range(int(70 * fill)):
        M = T((x + rg.uniform(-1.5, 1.5), 2.0 + rg.uniform(0, .45) * fill, z + rg.uniform(-1.0, 1.0))) @ Rm(rotZ(rg.uniform(0, 6))) @ Rm(rotX(rg.uniform(-1, 1)))
        key(b, M, 1.0)
def lever(b, p, pull=0., off=0., t=0.):
    """the mayor's golden lever: base + rod (pull 0..1 = up..down); off>0: rod falls off; cable from the base ends in nothing"""
    x, y, z = p
    b.add((x, .45, z), (.9, .9, .9), '#C9A44A', mesh=RBOX); b.add((x, .95, z), (1.0, .1, 1.0), '#F2D27A', emis=.2)
    if off <= 0:
        M = T((x, 1.0, z)) @ Rm(rotX(.7 - 1.4 * pull)); b.addM(M @ T((0, .7, 0)) @ Sc((.12, 1.4, .12)), '#F2C94C', mesh=CYL, emis=.2); b.add(pt(M, (0, 1.45, 0)), (.32, .32, .32), '#E53935', mesh=SPH, emis=.2)
    else:
        u = clamp(off / .5); M = T((x + .6 * u, 1.0 - .8 * u * u, z + .5 * u)) @ Rm(rotX(.7 + 1.0 * u)) @ Rm(rotZ(1.3 * u))
        b.addM(M @ T((0, .7, 0)) @ Sc((.12, 1.4, .12)), '#F2C94C', mesh=CYL, emis=.2); b.add(pt(M, (0, 1.45, 0)), (.32, .32, .32), '#E53935', mesh=SPH, emis=.2)
    for k in range(10): b.add((x - .5 - k * .22, .55, z + .3 + k * .05), (.14, .26, .14), '#2A2A30', mesh=CYL, R=rotZ(math.pi / 2))
    b.add((x - 2.75, .55, z + .8), (.12, .16, .16), '#C87533', emis=.2)   # frayed copper end: connected to nothing
    for k in range(4): b.addM(T((x - 2.84, .55, z + .8)) @ Rm(rotY(k * .6 - .9)) @ Rm(rotZ(k * .3 - .4)) @ T((-.1, 0, 0)) @ Sc((.2, .03, .03)), '#E08A44', emis=.3)
LEVER = qp(3.2, DAIS_H, 2.2)

# ------------------------------------------------------------------ in-world screen + gauge + name wall
def _screen_img(lines, col=(255, 214, 64), w=1400, h=800, scan=0.):
    im = Image.new('RGBA', (w, h), (18, 26, 52, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w - 1, h - 1], outline=(242, 201, 76, 255), width=24)
    n = len(lines); sz = int(min(260, (h - 120) / n * .82))
    f = ImageFont.truetype(FBK, sz); mw = max(f.getlength(l) for l in lines)
    if mw > w - 140: sz = int(sz * (w - 140) / mw); f = ImageFont.truetype(FBK, sz)
    for i, ln in enumerate(lines):
        y = h / 2 + (i - (n - 1) / 2) * sz * 1.12
        d.text((w / 2, y), ln, font=f, fill=col + (255,), anchor='mm', stroke_width=6, stroke_fill=(60, 30, 0, 255))
    sy = 24 + int(scan * (h - 80)); d.rectangle([24, sy, w - 24, sy + 26], fill=(255, 255, 255, 60))
    a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return np.clip(a, 0, 255).astype(np.uint8)
SCREEN_C = qp(-7.5, 8.2, -12.)
def screen_frame(b, glow=1.):
    x, y, z = SCREEN_C
    b.add((x, y, z - .15), (7.6, 4.6, .3), '#2B2F38'); b.add((x - 2.6, y / 2 - 1, z - .2), (.3, y, .3), '#2B2F38'); b.add((x + 2.6, y / 2 - 1, z - .2), (.3, y, .3), '#2B2F38')
def screen_quad():
    x, y, z = SCREEN_C; return [(x - 3.6, y + 2.05, z + .02), (x + 3.6, y + 2.05, z + .02), (x + 3.6, y - 2.05, z + .02), (x - 3.6, y - 2.05, z + .02)]
_SC = {}
def screen_decal(lines, col=(255, 214, 64), scan=0.):
    k = (tuple(lines), col, int(scan * 16) / 16)
    if k not in _SC: _SC[k] = _screen_img(k[0], col, scan=k[2])
    return (_SC[k], screen_quad())
GAUGE = (DQ[0] - 1.2, 2.3, DQ[2] - 16.2)
def gauge(b, val=1.):
    x, y, z = GAUGE
    b.add((x, y, z - .1), (1.9, 1.9, .2), BRASS, mesh=CYL, R=rotX(math.pi / 2)); b.add((x, y, z + .01), (1.6, 1.6, .05), '#F4EFE2', mesh=CYL, R=rotX(math.pi / 2), emis=.3)
    for k in range(9):
        a = -2.2 + k * 4.4 / 8; b.addM(T((x, y, z + .05)) @ Rm(rotZ(-a)) @ T((0, .66, 0)) @ Sc((.04, .14, .02)), '#E53935' if k == 0 else '#1C1C22')
    b.addM(T((x, y, z + .05)) @ Rm(rotZ(2.2)) @ T((-.42, .5, 0)) @ Rm(rotZ(-.6)) @ Sc((.36, .1, .015)), '#E53935', emis=.3)
    a = -2.2 + 4.4 * clamp(val); b.addM(T((x, y, z + .08)) @ Rm(rotZ(-a)) @ T((0, .3, 0)) @ Sc((.05, .62, .02)), '#1C1C22')
    b.add((x, y, z + .09), (.14, .03, .14), '#1C1C22', mesh=CYL, R=rotX(math.pi / 2))
    b.add((x, y - 1.25, z), (.2, 1.0, .2), '#5A4626', mesh=CYL); b.add((x, -0.0, z), (.6, .1, .6), '#3A2E24')
def gauge_label():
    x, y, z = GAUGE; img = _txt_img('PRESSURE', (30, 24, 20), 70)
    return (img, [(x - .5, y - .22, z + .07), (x + .5, y - .22, z + .07), (x + .5, y - .38, z + .07), (x - .5, y - .38, z + .07)])
def _txt_img(t, col, sz, stroke=0, sc=(0, 0, 0)):
    f = ImageFont.truetype(FBK, sz); bb = f.getbbox(t, stroke_width=stroke); im = Image.new('RGBA', (bb[2] - bb[0] + 20, bb[3] - bb[1] + 20), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10 - bb[0], 10 - bb[1]), t, font=f, fill=col + (255,), stroke_width=stroke, stroke_fill=sc + (255,))
    a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return np.clip(a, 0, 255).astype(np.uint8)
NAMES = ['OILERS OF GEARHOLD', 'TOBIAS RUNE  1726', 'MARTA COGG  1771', 'ELI FENN  1810', 'HUGO VANCE  1855', 'IDA PRATT  1899',
         'SAM OKORO  1932', 'NELL MARSH  1961', 'REX GLEAM  1986', 'JAKE  2026']
def _names_img(hi=0.):
    w, h = 1500, 1000; im = Image.new('RGBA', (w, h), (110, 85, 48, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w - 1, h - 1], outline=(70, 52, 28, 255), width=30)
    for i, n in enumerate(NAMES):
        sz = 92 if i == 0 else 76; f = ImageFont.truetype(FBK, sz); y = 80 + i * 92
        hl = (n.startswith('REX') and hi > 0)
        col = (255, 226, 120, 255) if hl else ((248, 230, 190, 255) if i == 0 or n.startswith('JAKE') else (60, 42, 22, 255))
        d.text((w / 2, y), n, font=f, fill=col, anchor='mm', stroke_width=4 if (hl or i == 0) else 0, stroke_fill=(40, 26, 10, 255))
    a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return np.clip(a, 0, 255).astype(np.uint8)
_NI = {}
def names_decal(hi=0.):
    k = hi > 0
    if k not in _NI: _NI[k] = _names_img(1. if k else 0.)
    x, y, z = CAVE; return (_NI[k], [(x - 3.6, 5.0, z - 6.0), (x + 3.6, 5.0, z - 6.0), (x + 3.6, .2, z - 6.0), (x - 3.6, .2, z - 6.0)])
def name_point(name):
    i = [n.split('  ')[0] for n in NAMES].index(name); x, y, z = CAVE; return (x, 5.0 - (80 + i * 92) / 1000 * 4.8, z - 6.0)

# ------------------------------------------------------------------ sinking houses (dynamic), tag text
def sink_house(b, x, z, sink=0., tilt=0., col='#F4B6C2', face=1, w=7., h=5., yaw=None):
    M = T((x, -sink, z)) @ Rm(rotY(yaw if yaw is not None else (0 if face > 0 else math.pi))) @ Rm(rotX(tilt))
    b.addM(M @ T((0, h / 2, 0)) @ Sc((6., h, w)), col); b.addM(M @ T((0, h + 1.1, 0)) @ Rm(rotY(math.pi / 2)) @ Sc((6.6, 2.2, w + .6)), '#8A5A44', mesh=WEDGE)
    for zz in (-w * .25, w * .25):
        b.addM(M @ T((3.02, h * .62, zz)) @ Sc((.08, 1.3, 1.3)), '#FFE6A8', emis=.3)
    b.addM(M @ T((3.02, 1.2, 0)) @ Sc((.08, 2.4, 1.2)), '#E23B3B')
    b.addM(M @ T((3.1, 3.4, w * .35)) @ Rm(rotZ(math.pi / 2)) @ Sc((1.6, .2, 1.6)), BRASS2, mesh=CYL)
def cracks(b, c, n, L=6., col='#1C1814', seed=3, y=.09):
    rg = np.random.default_rng(seed)
    for i in range(n):
        a = rg.uniform(0, 2 * math.pi); l_ = rg.uniform(1., L)
        b.addM(T((c[0] + math.sin(a) * l_ / 2, y, c[2] + math.cos(a) * l_ / 2)) @ Rm(rotY(a)) @ Sc((.12, .03, l_)), col)
