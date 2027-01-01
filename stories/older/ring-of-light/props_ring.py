"""The Ring of Light kit (Part 2, 6 Dec 2026): ceremony square, rune ring, rank board, fire lion (-> kitten), light dragon,
eyes under the ring, Town Hall office, amulet (sun-stone), scroll, wings of light, crowds, looks prest/dex/keeper/mayor.
Every builder takes a B() batch first. Square centre Q (world), +z = towards the red carpet / camera side, hall to the north (-z)."""
import math, numpy as np
from kit6 import *
from story import char, lamp_post, lit_window, bob, blink, talk, hop, to_yaw, ease, eo, clamp

Q = (0., 0., -150.)          # centre of the rune ring
def qp(x, y, z): return (Q[0] + x, Q[1] + y, Q[2] + z)
RING_R = 3.6; DAIS_R = 4.4; DAIS_H = .45
HALL_Z = -15.                 # hall front wall (local z)
BOARD_C = (-8.6, 0., -5.2)    # rank board (local), faces the ring centre
OFFICE = (400., 0., 0.)       # Town Hall office interior centre (world)
CAVE = (600., 0., 0.)         # cavern under the ring (world)

LOOKS.update({
 'prest': dict(skin='#F2C9A0', hair='#EAD27A', hs='short', top='#F4EBD0', top2='#B8962E', tpat='plaid', pants='#1D2236', ppat=None, sleeves='long'),
 'dex': dict(skin='#8C5A3C', hair='#151012', hs='short', top='#6A3DB8', top2='#000000', tpat=None, pants='#1E1E24', ppat=None, sleeves='short'),
 'keeper': dict(skin='#F0CDA8', hair='#D8D8DC', hs='bun', top='#4A2A6A', top2='#E0B040', tpat='stripes', pants='#2A1A3A', ppat=None, sleeves='long'),
 'mayor': dict(skin='#EDC09A', hair='#C9A44A', hs='short', top='#23273C', top2='#000000', tpat=None, pants='#23273C', ppat=None, sleeves='long'),
 'gran': dict(skin='#E9B48C', hair='#BDBDC4', hs='bun', top='#7FA36A', top2='#000000', tpat=None, pants='#3A3A44', ppat='knit', sleeves='long'),
 'dad2': dict(skin='#C98E62', hair='#2A1A12', hs='short', top='#3D6FC0', top2='#24407A', tpat='plaid', pants='#2E2E36', ppat=None, sleeves='long'),
 'mum2': dict(skin='#F7D6B8', hair='#7A3E1C', hs='long', top='#E0574F', top2='#000000', tpat=None, pants='#2A3550', ppat=None, sleeves='long'),
})
CROWD_LOOKS = ['k1', 'k2', 'k3', 'k4', 'k5', 'k6', 'k7', 'kid', 'pink', 'lily', 'n1', 'n2', 'mail', 'teacher', 'bell', 'gran', 'dad2', 'mum2', 'mom', 'old']


def torso_of(o): return o['root'] @ T((0, .72, 0))
def pt(M, p=(0, 0, 0)): q = M @ np.array([p[0], p[1], p[2], 1.], np.float32); return tuple(float(v) for v in q[:3])


# ------------------------------------------------------------------ the square (static)
def bunting(b, p0, p1, n=14, sag=.6, seed=0):
    cols = ['#E53935', '#FFD54A', '#42A5F5', '#66BB6A', '#FFFFFF', '#AB47BC']
    for k in range(n):
        u = (k + .5) / n; x = p0[0] + (p1[0] - p0[0]) * u; z = p0[2] + (p1[2] - p0[2]) * u; y = p0[1] + (p1[1] - p0[1]) * u - sag * 4 * u * (1 - u)
        yaw = math.atan2(p1[0] - p0[0], p1[2] - p0[2])
        b.addM(T((x, y - .18, z)) @ Rm(rotY(yaw)) @ Rm(rotX(math.pi)) @ Sc((.05, .4, .34)), cols[(k + seed) % 6], mesh=WEDGE)
    L = math.dist(p0, p1); b.add(((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 - sag * .7, (p0[2] + p1[2]) / 2), (.03, .03, L), '#EEEEEE', R=rotY(math.atan2(p1[0] - p0[0], p1[2] - p0[2])))


def hall(b):
    """columned hall at the north side with the four rank banners"""
    cx, _, cz = qp(0, 0, HALL_Z - 4.5)
    b.add((cx, 4.5, cz), (30, 9, 9), '#EFE6D2', pat='brick', col2='#D8CDB4')
    b.add((cx, .35, cz + 5.6), (26, .7, 2.6), '#E3DACA'); b.add((cx, .15, cz + 7.0), (26, .3, 1.6), '#D9D0BF')   # steps
    for k in range(9):
        x = cx - 12 + k * 3.
        b.add((x, 4.6, cz + 5.7), (.9, 8.2, .9), '#F6F0E2', mesh=CYL); b.add((x, .85, cz + 5.7), (1.2, .3, 1.2), '#E0D6C2'); b.add((x, 8.75, cz + 5.7), (1.2, .3, 1.2), '#E0D6C2')
    b.add((cx, 9.15, cz + 5.0), (28, .6, 2.4), '#E8DFCC')
    b.addM(T((cx, 10.3, cz + 3.5)) @ Sc((27, 1.8, 5.5)), '#E8DFCC', mesh=WEDGE)
    b.add((cx, 10.1, cz + 6.25), (6, 1.0, .1), '#C9A44A'); b.add((cx, 10.1, cz + 6.3), (5.4, .7, .05), '#F2D27A', emis=.15)
    b.add((cx, 2.2, cz + 4.52), (3.0, 4.4, .1), '#6B3A22'); b.add((cx, 2.2, cz + 4.56), (2.6, 4.0, .05), '#7E4A2C', pat='planks', col2='#5A3018')
    for k, x in enumerate((-9, -3, 3, 9)):
        for side in (-1, 1):
            b.add((cx + x + side * 1.5 - side * .3, 5.0, cz + 4.55), (1.2, 2.0, .1), '#3A5BA8', emis=.05)   # windows
    cols = ['#43A047', '#1E88E5', '#F9B21D', '#F4F4F4']
    for k, x in enumerate((-10.5, -4.5, 4.5, 10.5)):
        b.add((cx + x, 5.6, cz + 6.35), (1.5, 5.6, .08), cols[k]); b.addM(T((cx + x, 2.62, cz + 6.35)) @ Rm(rotZ(math.pi / 4)) @ Sc((1.06, 1.06, .08)), cols[k])
        b.add((cx + x, 8.45, cz + 6.37), (1.8, .14, .14), '#C9A44A', mesh=CYL, R=rotZ(math.pi / 2))
        b.add((cx + x, 6.4, cz + 6.4), (.7, .7, .04), '#FFFFFF' if k < 3 else '#F9B21D', mesh=CYL, R=rotX(math.pi / 2), emis=.1)


def stands(b, side):
    """bleachers on the east/west side, facing the ring"""
    x0 = 11.5 * side
    for k in range(4):
        x = x0 + side * k * 1.1; h = .45 + k * .55
        b.add(qp(x, h / 2, 2.5), (1.1, h, 18), '#9C6B43', pat='planks', col2='#6E4426')
        b.add(qp(x - side * .5, h + .02, 2.5), (.25, .06, 18), '#C9925E')
    b.add(qp(x0 + side * 4.6, 2.2, 2.5), (.3, 4.4, 18.2), '#7A5233')
    for z in (-6.3, 11.3):
        b.add(qp(x0 + side * 2.2, 1.3, z), (4.6, 2.6, .25), '#7A5233')
    for k in range(7):
        b.add(qp(x0 + side * 4.8, 4.9, -5.6 + k * 2.7), (.12, 1.2, .12), '#5A3A22')
        b.add(qp(x0 + side * 4.8, 5.4, -5.6 + k * 2.7), (.5, .7, .04), ['#E53935', '#FFD54A', '#42A5F5'][k % 3], R=rotY(math.pi / 2))


def stall(b, p, yaw, col):
    M = T(p) @ Rm(rotY(yaw))
    b.addM(M @ T((0, .5, 0)) @ Sc((2.4, 1.0, 1.1)), '#A0703F', pat='planks', col2='#6E4426')
    for sx in (-1.1, 1.1):
        for sz in (-.5, .5): b.addM(M @ T((sx, 1.3, sz)) @ Sc((.1, 2.6, .1)), '#7A5233')
    for k in range(6): b.addM(M @ T((-1.0 + k * .4, 2.65, 0)) @ Rm(rotX(-.25)) @ Sc((.4, .08, 1.6)), col if k % 2 == 0 else '#FFFFFF')
    for k in range(5): b.addM(M @ T((-.9 + k * .45, 1.1, .1)) @ Sc((.24, .2, .24)), ['#E53935', '#FFB74D', '#8BC34A', '#FFD54A', '#AB47BC'][k], mesh=SPH)


def rope_posts(b):
    for side in (-1, 1):
        for k in range(8):
            z = 5.4 + k * 1.6
            b.add(qp(side * 1.6, .5, z), (.12, 1.0, .12), '#C9A44A', mesh=CYL); b.add(qp(side * 1.6, 1.03, z), (.2, .2, .2), '#E8C25A', mesh=SPH)
            if k < 7: b.add(qp(side * 1.6, .85, z + .8), (.06, .06, 1.6), '#B3262E')


def town_ring(b):
    """houses and trees around the square so no shot shows a void"""
    r = np.random.default_rng(7)
    for k in range(7):
        z = -10 + k * 8.5
        for side in (-1, 1):
            house(b, Q[0] + side * 27, Q[2] + z, face=-side, w=7.5, d=7, h=float(r.uniform(4.6, 6.2)), col=PASTEL[(k * 2 + (side > 0)) % 8], roof=ROOFS[k % 5], seed=k * 3 + side + 5)
    for k in range(6):
        x = -22 + k * 8.8
        house(b, Q[0] + x, Q[2] + 30, face=1, w=7.5, d=7, h=float(r.uniform(4.6, 6.)), col=PASTEL[(k + 3) % 8], roof=ROOFS[(k + 2) % 5], seed=40 + k)
    for x, z in ((-19, -8), (19, -9), (-20, 18), (20, 19), (-16, 25), (16, 26), (-24, -20), (24, -20)): tree(b, Q[0] + x, Q[2] + z, 4.8, seed=int(abs(x * 3 + z)))


def square(b):
    b.add(qp(0, .02, 3), (46, .06, 52), '#E8E2D4', pat='tiles', col2='#C9C0AE')
    b.add(qp(0, .055, 10.2), (2.4, .02, 11.6), '#C0262E')                # red carpet
    b.add(qp(0, .045, 10.2), (2.7, .015, 11.6), '#E8C25A')
    rope_posts(b); hall(b); stands(b, -1); stands(b, 1)
    stall(b, qp(-15.5, 0, 15), .6, '#E53935'); stall(b, qp(15.5, 0, 15), -.6, '#42A5F5'); stall(b, qp(-16, 0, -10), .9, '#66BB6A'); stall(b, qp(16, 0, -10), -.9, '#F9B21D')
    for x in (-8, 8):
        b.add(qp(x, 4, 16), (.18, 8, .18), '#5A5A64', mesh=CYL); b.add(qp(x, 4, -9), (.18, 8, .18), '#5A5A64', mesh=CYL)
    bunting(b, qp(-8, 7.8, 16), qp(8, 7.8, 16), 18, .9); bunting(b, qp(-8, 7.8, -9), qp(8, 7.8, -9), 18, .9, 2)
    bunting(b, qp(-8, 7.8, 16), qp(-8, 7.8, -9), 26, 1.1, 1); bunting(b, qp(8, 7.8, 16), qp(8, 7.8, -9), 26, 1.1, 3)
    # dais
    b.add(qp(0, DAIS_H / 2, 0), (DAIS_R * 2, DAIS_H, DAIS_R * 2), '#D8D0C0', mesh=CYL, pat='tiles', col2='#B9AE98')
    b.add(qp(0, DAIS_H + .01, 0), (DAIS_R * 2 - .6, .02, DAIS_R * 2 - .6), '#CFC6B4', mesh=CYL)
    for k in range(3): b.add(qp(0, .12 + k * .0, DAIS_R + .3 + k * .0), (2.4, .24, .8), '#D0C7B6')
    board_frame(b); town_ring(b)
    for p in ((-6.5, 0, 14.5), (6.5, 0, 14.5), (-6.5, 0, -8), (6.5, 0, -8)):
        x, y, z = qp(*p); b.add((x, 2.1, z), (.14, 4.2, .14), '#2B2F38', mesh=CYL); b.add((x, 4.15, z), (.4, .3, .4), '#2B2F38')


def stones(b, t, col=None, lit=0., crack=0., chip_red=0.):
    """12 rune stones on the dais; col=None -> dark runes; lit 0..1 glow; chip_red>0: the dark night version for the sting"""
    for k in range(12):
        a = (k + .5) / 12 * 2 * math.pi; x, z = math.sin(a) * RING_R, math.cos(a) * RING_R
        M = T(qp(x, DAIS_H, z)) @ Rm(rotY(a + math.pi))
        b.addM(M @ T((0, 1.2, 0)) @ Sc((.85, 2.4, .5)), '#8C8F98', mesh=RBOX, tex=.25, texres=3.)
        b.addM(M @ T((0, 2.45, 0)) @ Sc((.7, .25, .42)), '#7D808A', mesh=RBOX)
        rc = col if col is not None else '#3A3D46'; em = (.15 + .85 * lit) if col is not None else 0.
        for (dy, w, h) in ((1.6, .08, .55), (1.2, .4, .08), (.85, .08, .35)):
            b.addM(M @ T((0, dy, .26)) @ Sc((w, h, .02)), rc, emis=em, fog=.4)
    if col is not None and lit > 0:
        b.add(qp(0, DAIS_H + .03, 0), (RING_R * 2 - .2, .015, RING_R * 2 - .2), col, mesh=CYL, emis=.35 * lit)


def pillar(b, p, col, k=1., h=26., r=1.4):
    """light pillar from the ring (core bright, outer shell darker so it never blows the frame)"""
    if k <= 0: return
    b.add((p[0], h / 2, p[2]), (r * .55 * k, h, r * .55 * k), col, mesh=CYL, emis=.95, fog=.2)
    b.add((p[0], h / 2, p[2]), (r * 1.25 * k, h, r * 1.25 * k), col, mesh=CYL, emis=.35, fog=.4)


def sparks(b, p, t, col='#FFD54A', n=14, r=1.2, h=3., seed=0, size=.08):
    rg = np.random.default_rng(seed)
    for k in range(n):
        ph = rg.uniform(0, 1); a = rg.uniform(0, 2 * math.pi); rr = rg.uniform(.3, r); u = (t * rg.uniform(.35, .7) + ph) % 1.
        b.add((p[0] + math.sin(a + u) * rr, p[1] + u * h, p[2] + math.cos(a + u) * rr), (size, size, size), col, mesh=SPH, emis=1., fog=.2)


# ------------------------------------------------------------------ rank board
def board_frame(b):
    x, _, z = qp(*BOARD_C); yaw = math.atan2(-BOARD_C[0], -BOARD_C[2])
    M = T((x, 0, z)) @ Rm(rotY(yaw))
    for sx in (-2.7, 2.7): b.addM(M @ T((sx, 2.3, -.1)) @ Sc((.25, 4.6, .25)), '#6E4426')
    b.addM(M @ T((0, 3.2, -.12)) @ Sc((5.8, 3.6, .2)), '#C9A44A')
    b.addM(M @ T((0, 5.2, -.1)) @ Sc((3.0, .5, .25)), '#C9A44A')
def board_quad(flip=0.):
    """corners of the board face; flip 0..1 rotates the panel about its horizontal axis (the 'board flipped' moment)"""
    x, _, z = qp(*BOARD_C); yaw = math.atan2(-BOARD_C[0], -BOARD_C[2]); M = T((x, 0, z)) @ Rm(rotY(yaw)) @ T((0, 3.2, .0)) @ Rm(rotX(math.pi * flip))
    s = 1 if flip < .5 else -1
    return [pt(M, (-2.7, 1.62 * s, .02 * s)), pt(M, (2.7, 1.62 * s, .02 * s)), pt(M, (2.7, -1.62 * s, .02 * s)), pt(M, (-2.7, -1.62 * s, .02 * s))]
def board_panel(b, flip=0.):
    x, _, z = qp(*BOARD_C); yaw = math.atan2(-BOARD_C[0], -BOARD_C[2]); M = T((x, 0, z)) @ Rm(rotY(yaw)) @ T((0, 3.2, 0)) @ Rm(rotX(math.pi * flip))
    b.addM(M @ Sc((5.4, 3.24, .06)), '#141A3A', emis=.08)


def board_img(state='p1'):
    """RGBA image for the board face. state: 'p1' (Preston BLAZE / Jake ???) or 'fake' (Preston ZERO (FAKE))"""
    from PIL import Image, ImageDraw
    from story import F, FD
    w, h = 1080, 648; im = Image.new('RGBA', (w, h), (20, 26, 58, 255)); d = ImageDraw.Draw(im)
    fb = F(FD + 'InterDisplay-Black.otf', 64); fs = F(FD + 'InterDisplay-Black.otf', 50)
    d.text((w / 2, 60), 'RANK BOARD', font=fb, fill=(255, 214, 64, 255), anchor='mm')
    rows = [('PRESTON VALE', 'BLAZE', (249, 178, 29)), ('EMMA', 'FLARE', (66, 165, 245)), ('JAKE', '???', (255, 255, 255))] if state == 'p1' else \
           [('PRESTON VALE', 'ZERO', (229, 57, 53)), ('EMMA', 'FLARE', (66, 165, 245)), ('JAKE', '???', (255, 255, 255))]
    for i, (n, r_, c) in enumerate(rows):
        y = 175 + i * 150; d.rounded_rectangle([50, y - 55, w - 50, y + 55], 26, fill=(32, 40, 84, 255))
        d.text((90, y), n, font=fs, fill=(255, 255, 255, 255), anchor='lm'); d.text((w - 90, y), r_, font=fb, fill=c + (255,), anchor='rm')
    if state == 'fake':
        d.rounded_rectangle([600, 85, 1010, 150], 20, fill=(229, 57, 53, 255)); d.text((805, 118), '(FAKE)', font=fs, fill=(255, 255, 255, 255), anchor='mm')
    return np.array(im)


# ------------------------------------------------------------------ amulet / sun-stone / scroll / page
def amulet(b, M, glow=0., crack=0., t=0.):
    """gold amulet with the sun-stone, on a matrix at the chest (z forward). crack 0..1: cracks + light leaking"""
    b.addM(M @ Rm(rotX(math.pi / 2)) @ Sc((.3, .04, .3)), '#D4AF37', mesh=CYL, emis=.15)
    b.addM(M @ T((0, 0, .03)) @ Sc((.16, .16, .08)), '#FF8A3D' if crack < .5 else '#7A4A2A', mesh=SPH, emis=min(1., .35 + .65 * glow) * (1 - .6 * crack), fog=.3)
    for k in range(10): a = k / 10 * 2 * math.pi; b.addM(M @ T((math.cos(a) * .17, math.sin(a) * .17, .01)) @ Sc((.05, .05, .04)), '#E8C25A', mesh=SPH)
    if crack > 0:
        for k, (ang, L) in enumerate(((0.3, .2), (2.1, .17), (3.9, .19), (5.2, .14))):
            b.addM(M @ T((0, 0, .075)) @ Rm(rotZ(ang)) @ T((L / 2, 0, 0)) @ Sc((L * crack, .022, .01)), '#FFF6D0', emis=1., fog=.1)
        if crack < 1.:
            for k in range(8):
                a = k / 8 * 2 * math.pi; L = .6 * crack
                b.addM(M @ T((0, 0, .1)) @ Rm(rotZ(a)) @ T((L / 2 + .1, 0, 0)) @ Sc((L, .03, .01)), '#FFF3B0', emis=.9, fog=.1)
    for s in (-1, 1): b.addM(M @ T((s * .12, .28, -.05)) @ Rm(rotZ(s * .5)) @ Sc((.025, .4, .025)), '#C9A44A')   # chain


def mayor(b, p, yaw, glow=0., crack=0., gone=False, **kw):
    o = char(b, p, yaw, 'mayor', **kw); tor = torso_of(o)
    for sx in (-.37, .37): b.addM(tor @ T((sx, .36, .19)) @ Sc((.03, .7, .02)), '#D4AF37')
    b.addM(tor @ T((0, .02, .19)) @ Sc((.74, .05, .02)), '#D4AF37')
    b.addM(tor @ T((0, .56, .17)) @ Sc((.24, .22, .03)), '#FFFFFF'); b.addM(tor @ T((0, .5, .19)) @ Sc((.08, .3, .02)), '#B3262E')
    if not gone: amulet(b, tor @ T((0, .3, .22)), glow, crack)
    o['amulet'] = pt(tor, (0, .3, .26)); return o


def glow_aura(b, o, t, k=1., col='#FFD54A'):
    """Preston's gold glow: orbiting sparks + a faint shell; k=0 off"""
    if k <= .02: return
    c = pt(o['root'], (0, 1.2, 0))
    for i in range(10):
        a = t * 2.2 + i * .628; y = .3 + (i * .37 + t * .8) % 1.6
        b.add((c[0] + math.sin(a) * .75, o['root'][1, 3] + y, c[2] + math.cos(a) * .75), (.07 * k + .02, .07 * k + .02, .07 * k + .02), col, mesh=SPH, emis=k, fog=.2)
    b.add((c[0], o['root'][1, 3] + .02, c[2]), (1.6 * k, .02, 1.6 * k), col, mesh=CYL, emis=.5 * k, fog=.3)


def red_eyes(b, o, k=1.):
    if k <= 0: return
    hd = o['head']
    for sx in (-.1, .1):
        b.addM(hd @ T((sx * .75, .245, .24)) @ Sc((.075, .085, .025)), '#FF0A0A', mesh=SPH, emis=k, fog=0.)
        b.addM(hd @ T((sx * .75, .25, .252)) @ Sc((.03, .035, .01)), '#FFE0D0', mesh=SPH, emis=k, fog=0.)


def scroll(b, M, torn=True):
    b.addM(M @ Sc((.9, .62, .015)), '#F3E6C4')
    for s in (-1, 1): b.addM(M @ T((s * .47, 0, 0)) @ Rm(rotX(math.pi / 2)) @ Sc((.08, .7, .08)), '#A0703F', mesh=CYL)
    if torn:
        for k in range(7): b.addM(M @ T((.08 + (k % 2) * .03, .27 - k * .09, .012)) @ Rm(rotZ(.4 if k % 2 else -.4)) @ Sc((.06, .1, .006)), '#6B4A2E')
def page_img(kind='rule'):
    from PIL import Image, ImageDraw
    from story import F, FD
    w, h = 700, 900; im = Image.new('RGBA', (w, h), (243, 230, 196, 255)); d = ImageDraw.Draw(im)
    for k in range(0, h, 26): d.line([(0, k), (w, k + 6)], fill=(232, 216, 178, 255), width=2)
    f = F(FD + 'InterDisplay-Black.otf', 70); fs = F(FD + 'Inter-Medium.otf' if False else FD + 'InterDisplay-Black.otf', 40)
    d.text((w / 2, 90), 'PAGE 13', font=fs, fill=(120, 80, 40, 255), anchor='mm')
    for i, l in enumerate(('A SUN-STONE', 'CAN FAKE', 'ANY LIGHT')): d.text((w / 2, 210 + i * 95), l, font=f, fill=(150, 30, 30, 255), anchor='mm')
    cx, cy = w / 2, 640; d.ellipse([cx - 130, cy - 130, cx + 130, cy + 130], outline=(150, 110, 30, 255), width=14)
    d.ellipse([cx - 62, cy - 62, cx + 62, cy + 62], fill=(255, 138, 61, 255), outline=(120, 60, 20, 255), width=6)
    for k in range(10): a = k / 10 * 2 * math.pi; d.ellipse([cx + math.cos(a) * 150 - 14, cy + math.sin(a) * 150 - 14, cx + math.cos(a) * 150 + 14, cy + math.sin(a) * 150 + 14], fill=(200, 160, 50, 255))
    d.text((w / 2, 840), 'SUN-STONE', font=fs, fill=(120, 80, 40, 255), anchor='mm')
    # torn left edge
    a = np.array(im); rg = np.random.default_rng(3)
    for y in range(h): a[y, :int(10 + 18 * abs(math.sin(y * .07)) + rg.integers(0, 6))] = 0
    return a
def scroll_img():
    from PIL import Image, ImageDraw
    from story import F, FD
    w, h = 1000, 680; im = Image.new('RGBA', (w, h), (243, 230, 196, 255)); d = ImageDraw.Draw(im); f = F(FD + 'InterDisplay-Black.otf', 52)
    d.text((250, 70), 'RING RULES', font=f, fill=(90, 60, 30, 255), anchor='mm')
    for k in range(9): d.rounded_rectangle([60, 140 + k * 55, 60 + (300 + (k * 53) % 120), 158 + k * 55], 8, fill=(120, 90, 60, 255))
    # the torn-out page: a jagged gap with stubs
    pts = [(560, 0)] + [(560 + (18 if k % 2 else -14), k * 40) for k in range(1, 18)] + [(560, h), (w, h), (w, 0)]
    d.polygon(pts, fill=(0, 0, 0, 0))
    d.text((800, h / 2), 'PAGE\nMISSING', font=f, fill=(229, 57, 53, 255), anchor='mm', align='center')
    return np.array(im)


# ------------------------------------------------------------------ wings of light
def wings(b, o, t, k=1., flap=0.):
    if k <= 0: return
    tor = torso_of(o)
    for s in (-1, 1):
        base = tor @ T((s * .25, .55, -.25)) @ Rm(rotY(s * .35)) @ Rm(rotZ(s * (.35 + .35 * math.sin(flap))))
        for i in range(6):
            a = s * (.25 + i * .22)
            M = base @ Rm(rotZ(a)) @ T((s * (.55 + i * .1) * k, 0, 0))
            b.addM(M @ Sc(((1.1 + i * .16) * k, .2, .05)), '#BFE6FF' if i % 2 else '#E8F7FF', mesh=RBOX, emis=.55, fog=.3)
            b.addM(M @ T((s * .5 * k, 0, .01)) @ Sc((.3 * k, .14, .04)), '#7FD0FF', mesh=SPH, emis=.8, fog=.3)


# ------------------------------------------------------------------ fire lion (and kitten)
def fire_lion(b, p, yaw, t, s=1., run=0., bow=0., roar=0., lit=1., sneeze=0.):
    """real anatomy: muzzle + jaw + eyes + flame mane + 4 legs + tail; dark ember body under the glow (never a blob)"""
    M = T(p) @ Rm(rotY(yaw)) @ Sc((s, s, s)); ph = t * (11 if run else 2.)
    body, ember, flame, tip = '#8A2E0C', '#C2410C', '#FF8A1E', '#FFD54A'
    e1 = .22 * lit; e2 = .6 * lit
    B_ = M @ T((0, 1.35 - .25 * bow + abs(math.sin(ph)) * .08 * run, 0)) @ Rm(rotX(.18 * bow))
    b.addM(B_ @ Sc((1.25, 1.05, 2.4)), body, mesh=RBOX, emis=e1)
    b.addM(B_ @ T((0, .1, .75)) @ Sc((1.45, 1.25, 1.1)), body, mesh=SPH, emis=e1)
    for k in range(5): b.addM(B_ @ T((0, .55, -.9 + k * .38)) @ Sc((.25, .3, .3)), ember, mesh=SPH, emis=e2)   # back flames
    # legs
    for sx, sz, o_ in ((-.45, .85, 0), (.45, .85, 1), (-.45, -.85, 1), (.45, -.85, 0)):
        a = math.sin(ph + o_ * math.pi) * .55 * run + (-.9 * bow if sz > 0 else 0)
        L = B_ @ T((sx, -.35, sz)) @ Rm(rotX(a))
        b.addM(L @ T((0, -.55, 0)) @ Sc((.42, 1.1, .42)), body, mesh=RBOX, emis=e1)
        b.addM(L @ T((0, -1.12, .12)) @ Sc((.5, .2, .62)), ember, mesh=RBOX, emis=e1)
    # head
    Hd = B_ @ T((0, .65 + .2 * roar, 1.45)) @ Rm(rotX(.6 * bow - .25 * roar + .3 * sneeze * math.sin(min(1, sneeze) * math.pi)))
    for i in range(16):   # mane: ring of flame petals
        a = i / 16 * 2 * math.pi; r_ = .78 + .1 * math.sin(t * 9 + i)
        b.addM(Hd @ T((math.cos(a) * r_, math.sin(a) * r_ + .05, -.25)) @ Rm(rotZ(a - math.pi / 2)) @ Sc((.36, .75 + .15 * math.sin(t * 7 + i * 2), .32)), flame if i % 2 else ember, mesh=SPH, emis=e2)
        b.addM(Hd @ T((math.cos(a) * (r_ + .38), math.sin(a) * (r_ + .38) + .05, -.3)) @ Sc((.16, .16, .16)), tip, mesh=SPH, emis=.8 * lit)
    b.addM(Hd @ Sc((.95, .9, .85)), body, mesh=RBOX, emis=e1)
    b.addM(Hd @ T((0, -.12, .5)) @ Sc((.55, .4, .45)), '#A8401A', mesh=RBOX, emis=e1)   # muzzle
    b.addM(Hd @ T((0, .02, .74)) @ Sc((.22, .14, .08)), '#2A0E06', mesh=SPH)            # nose
    b.addM(Hd @ T((0, -.35 - .2 * roar, .42)) @ Rm(rotX(.5 * roar)) @ Sc((.5, .14, .45)), '#7A260A', mesh=RBOX, emis=e1)   # jaw
    if roar > .1: b.addM(Hd @ T((0, -.3, .5)) @ Sc((.36, .25 * roar, .3)), '#3A0A04', mesh=RBOX)
    for sx in (-.24, .24):
        b.addM(Hd @ T((sx, .2, .43)) @ Sc((.2, .14, .05)), '#FFF3B0', mesh=SPH, emis=1.)
        b.addM(Hd @ T((sx, .2, .46)) @ Sc((.06, .12, .03)), '#2A0E06')
        b.addM(Hd @ T((sx * 1.3, .5, -.05)) @ Sc((.22, .22, .12)), body, mesh=SPH, emis=e1)   # ears
    # tail
    for k in range(6):
        b.addM(B_ @ T((0, .2 + k * .12 + .1 * math.sin(t * 4 + k), -1.25 - k * .28)) @ Sc((.16, .16, .3)), body, mesh=SPH, emis=e1)
    b.addM(B_ @ T((0, .95 + .1 * math.sin(t * 4 + 6), -2.9)) @ Sc((.45, .6, .45)), flame, mesh=SPH, emis=e2)
    if sneeze > 0: pass
    return pt(Hd, (0, 0, .7))


# ------------------------------------------------------------------ light dragon
def dragon_head(b, M, t, jaw=0., lit=1., eye='#EAF6FF'):
    """M: head matrix (z forward, y up), head ~3 m long. Returns dict of points (top, mouth)"""
    body, scale, glow = '#B8913C', '#D8B866', '#FFF1B0'
    e = .18 * lit
    b.addM(M @ Sc((1.9, 1.4, 2.4)), body, mesh=RBOX, emis=e)
    b.addM(M @ T((0, -.15, 1.65)) @ Sc((1.4, .8, 1.5)), body, mesh=RBOX, emis=e)              # snout
    b.addM(M @ T((0, .3, 2.0)) @ Sc((.9, .25, .9)), scale, mesh=RBOX, emis=e)
    for sx in (-.35, .35): b.addM(M @ T((sx, .12, 2.38)) @ Sc((.14, .1, .06)), '#2A1A08', mesh=SPH)   # nostrils
    J = M @ T((0, -.6, .3)) @ Rm(rotX(.55 * jaw)) @ T((0, 0, 1.0))
    b.addM(J @ Sc((1.25, .35, 2.0)), '#9C7A30', mesh=RBOX, emis=e)
    if jaw > .1:
        b.addM(M @ T((0, -.6, 1.2)) @ Sc((1.0, .5 * jaw + .1, 1.6)), '#3A1A08', mesh=RBOX)
        for k in range(5):
            for sx in (-.48, .48): b.addM(M @ T((sx, -.75, .6 + k * .4)) @ Sc((.1, .25, .1)), '#FFFDF0', mesh=SPH)
    for sx in (-1, 1):
        b.addM(M @ T((sx * .82, .3, .45)) @ Sc((.12, .38, .55)), eye, mesh=SPH, emis=1., fog=.2)        # eyes
        b.addM(M @ T((sx * .89, .3, .5)) @ Sc((.04, .32, .1)), '#1A1A28')                                  # slit pupil
        b.addM(M @ T((sx * .8, .62, .4)) @ Sc((.3, .1, .8)), '#8C6A28', mesh=RBOX)                         # brow
        for k in range(3):   # horns
            b.addM(M @ T((sx * (.55 + k * .12), .85 + k * .35, -.7 - k * .45)) @ Rm(rotX(-.7)) @ Sc((.22 - k * .05, .7, .22 - k * .05)), '#F2E6C4', mesh=CYL)
        b.addM(M @ T((sx * 1.05, .1, -.6)) @ Rm(rotZ(sx * .6)) @ Sc((.1, .7, .5)), glow, mesh=RBOX, emis=.45 * lit)   # frills
    for k in range(4): b.addM(M @ T((0, .75 - k * .05, -.2 - k * .45)) @ Sc((.16, .45, .3)), glow, mesh=SPH, emis=.6 * lit)   # head ridge
    return dict(top=pt(M, (0, .72, .15)), mouth=pt(M, (0, -.55, 2.5)), M=M)


def dragon(b, base, yaw, t, rise=1., head_drop=0., jaw=0., wing=1., lit=1., neck_h=12., head_fwd=6.):
    """light dragon rising from the ring: body below the dais, long neck curving up to the head. base = world point (ring centre).
    rise 0..1 lifts it out; head_drop 0..1 lowers the head (bow / down to the ground). Returns head points."""
    body, glow = '#B8913C', '#FFF1B0'; e = .18 * lit
    R0 = T(base) @ Rm(rotY(yaw))
    h = neck_h * rise - head_drop * (neck_h - 2.5); f = head_fwd
    # neck: bezier from body (behind ring) to head
    P0 = np.array([0, -2. + 4. * rise, -4.5]); P1 = np.array([0, h * .9, -4.]); P2 = np.array([0, h + 1.5, f * .5]); P3 = np.array([0, h, f])
    pts = []
    for k in range(22):
        u = k / 21; q = (1 - u) ** 3 * P0 + 3 * (1 - u) ** 2 * u * P1 + 3 * (1 - u) * u * u * P2 + u ** 3 * P3; pts.append(q)
    for k, q in enumerate(pts[:-1]):
        r_ = 1.75 - k * .035
        b.addM(R0 @ T(tuple(q)) @ Sc((r_, r_, r_ * 1.1)), body, mesh=SPH, emis=e)
        b.addM(R0 @ T((q[0], q[1] + r_ * .5, q[2] - .1)) @ Sc((.25, .5, .35)), glow, mesh=SPH, emis=.55 * lit)
        b.addM(R0 @ T((q[0], q[1] - r_ * .25, q[2] + r_ * .3)) @ Sc((r_ * .75, r_ * .6, r_ * .5)), '#D8B866', mesh=SPH, emis=e)
    # body + wings (behind the ring)
    Bd = R0 @ T((0, -1.5 + 4.5 * rise, -6.))
    b.addM(Bd @ Sc((5., 4., 7.)), body, mesh=SPH, emis=e)
    for sx in (-1, 1):
        W0 = Bd @ T((sx * 2.2, 1.6, .5)) @ Rm(rotZ(sx * (.35 + .25 * math.sin(t * 1.6) * wing))) @ Rm(rotY(sx * .2))
        b.addM(W0 @ T((sx * 4., 0, 0)) @ Sc((8., .35, .35)), body, mesh=RBOX, emis=e)          # arm bone
        for k in range(4):
            b.addM(W0 @ T((sx * (1.5 + k * 2.), -.2 - k * .1, -1.8 - k * .35)) @ Rm(rotX(.15)) @ Sc((2.1, .12, 3.6 + k * .5)), '#E8D49A', mesh=RBOX, emis=.28 * lit)   # membrane
            b.addM(W0 @ T((sx * (1.5 + k * 2.), -.1, -.1)) @ Sc((.25, .25, 1.)), glow, mesh=SPH, emis=.6 * lit)
    Hd = R0 @ T(tuple(P3)) @ Rm(rotX(.35 * head_drop))
    return dragon_head(b, Hd, t, jaw, lit)


def beam(b, a, c, k=1., col='#F4FBFF'):
    """beam of white light from a to c"""
    if k <= 0: return
    a = np.array(a, np.float32); c = np.array(c, np.float32); c = a + (c - a) * min(1., k); d = c - a; L = float(np.linalg.norm(d))
    if L < .05: return
    yaw = math.atan2(d[0], d[2]); pitch = -math.asin(d[1] / L); m = (a + c) / 2
    M = T(tuple(m)) @ Rm(rotY(yaw)) @ Rm(rotX(pitch))
    b.addM(M @ Sc((.35, .35, L)), col, mesh=CYL if False else RBOX, emis=1., fog=.1)
    b.addM(M @ Sc((.6, .6, L)), '#BFE6FF', mesh=RBOX, emis=.4, fog=.2)
    b.add(tuple(c), (.45, .45, .45), '#FFFFFF', mesh=SPH, emis=1., fog=.1)


# ------------------------------------------------------------------ cavern + eyes
def cave(b, col='#2A2F4A'):
    x, y, z = CAVE
    b.add((x, -.1, z), (30, .2, 30), '#2B2E3E', tex=.3, texres=2.)
    b.add((x, 9, z - 7), (30, 18, 1), col, tex=.35, texres=1.5)
    for k in range(10):
        a = k / 10 * math.pi
        if abs(math.cos(a)) < .55: continue
        b.add((x + math.cos(a) * 9, 3 + (k % 3), z - 3 - math.sin(a) * 2.5), (3, 6 + k % 4, 3), '#262A3C', mesh=SPH, tex=.3)
    rg = np.random.default_rng(4)
    for k in range(22):
        px, pz = x + rg.uniform(-10, 10), z + rg.uniform(-6, 6)
        if abs(px - x) < 4 and pz < z - 1: continue
        b.addM(T((px, rg.uniform(0, 1.), pz)) @ Rm(rotZ(rg.uniform(-.4, .4))) @ Sc((.35, rg.uniform(.8, 2.), .35)), ['#5AD6FF', '#9A7BFF', '#7FFFD4'][k % 3], mesh=WEDGE, emis=.7, fog=.5)
    for k in range(9): b.add((x - 8 + k * 2, 10 - (k % 2), z - 1), (1.2, 3 + k % 3, 1.2), '#1E2130', mesh=SPH)   # ceiling rocks
def big_eye(b, k_open, col='#FFB43A', pupil='#160A04', look=0.):
    """huge eye set in the cavern wall; k_open 0..1"""
    x, y, z = CAVE; c = (x, 3.6, z - 6.2)
    b.add(c, (7.4, 4.6, 1.2), '#3A2E22', mesh=SPH)                       # socket/brow
    hgt = 3.6 * max(k_open, .04)
    b.add((c[0], c[1], c[2] + .35), (6.2, hgt, .9), col, mesh=SPH, emis=.85, fog=.2)
    b.add((c[0] + look, c[1], c[2] + .8), (.55, hgt * .9, .3), pupil, mesh=SPH)
    for sy in (-1, 1): b.add((c[0], c[1] + sy * (hgt / 2 + .35), c[2] + .6), (7.0, .7, 1.0), '#4A3A2A', mesh=SPH)   # lids
    for k in range(5): b.add((c[0] - 3 + k * 1.5, c[1] + 2.4, c[2] + .7), (1.2, .5, .6), '#2A2018', mesh=SPH)          # scales
    return c


# ------------------------------------------------------------------ Town Hall office (static, at OFFICE)
def office(b):
    x, y, z = OFFICE
    b.add((x, -.05, z), (9, .1, 8), '#6E4426', pat='planks', col2='#4A2A16')
    b.add((x, 3.6, z), (9, .1, 8), '#3A2A22')
    b.add((x, 1.8, z - 4), (9, 3.6, .2), '#5B3A2A', pat='planks', col2='#3E2418'); b.add((x - 4.5, 1.8, z), (.2, 3.6, 8), '#5B3A2A', pat='planks', col2='#3E2418')
    b.add((x + 4.5, 1.8, z), (.2, 3.6, 8), '#5B3A2A', pat='planks', col2='#3E2418')
    b.add((x, 1.8, z + 4), (9, 3.6, .2), '#5B3A2A', pat='planks', col2='#3E2418')
    b.add((x, .5, z - 3.88), (9, 1., .06), '#3E2418')
    b.add((x, 3.3, z - 3.85), (9, .2, .1), '#C9A44A')
    # big arched window (moon outside) on the back wall
    b.add((x + 2.2, 2.0, z - 3.9), (1.8, 2.4, .12), '#E8DFCC'); b.add((x + 2.2, 2.0, z - 3.86), (1.6, 2.2, .05), '#1E2E5A', emis=.35)
    b.add((x + 2.2, 2.0, z - 3.82), (.08, 2.2, .04), '#E8DFCC'); b.add((x + 2.2, 2.0, z - 3.82), (1.6, .08, .04), '#E8DFCC')
    b.add((x + 2.55, 2.55, z - 3.84), (.4, .4, .02), '#F4F1D8', mesh=CYL, R=rotX(math.pi / 2), emis=1.)
    # bookshelf left
    b.add((x - 2.6, 1.4, z - 3.6), (2.4, 2.8, .5), '#4A2A16')
    for r in range(4):
        b.add((x - 2.6, .5 + r * .65, z - 3.4), (2.2, .05, .4), '#6E4426')
        for k in range(10): b.add((x - 3.55 + k * .21, .74 + r * .65, z - 3.42), (.16, .42 - (k % 3) * .06, .32), ['#B3262E', '#2E57B8', '#2E7D32', '#C9A44A', '#5B4BC4'][(k + r) % 5])
    # portrait of the mayor with the amulet
    b.add((x - .3, 2.35, z - 3.86), (1.2, 1.4, .06), '#C9A44A'); b.add((x - .3, 2.35, z - 3.83), (1.0, 1.2, .02), '#23273C')
    b.add((x - .3, 2.55, z - 3.81), (.45, .45, .02), '#EDC09A'); b.add((x - .3, 2.78, z - 3.8), (.48, .14, .02), '#C9A44A'); b.add((x - .3, 2.15, z - 3.8), (.16, .16, .02), '#FF8A3D', mesh=CYL, R=rotX(math.pi / 2), emis=.3)
    # flags
    for sx, c in ((-4.2, '#B3262E'), (4.2, '#2E57B8')):
        b.add((x + sx, 1.3, z - 3.4), (.06, 2.6, .06), '#C9A44A', mesh=CYL); b.add((x + sx + (.32 if sx < 0 else -.32), 2.1, z - 3.4), (.6, .9, .03), c)
    # rug
    b.add((x, .01, z - .5), (4.2, .02, 3.2), '#7A1E24'); b.add((x, .02, z - .5), (3.6, .01, 2.6), '#A83A3A')
    # desk + drawer + chair
    b.add((x, .78, z - 1.6), (2.8, .1, 1.2), '#5A3018'); b.add((x - 1.25, .4, z - 1.6), (.3, .78, 1.1), '#4A2410'); b.add((x + 1.25, .4, z - 1.6), (.3, .78, 1.1), '#4A2410')
    b.add((x, .6, z - 2.15), (2.2, .35, .05), '#4A2410')
    b.add((x, .55, z - 2.6), (.7, 1.1, .7), '#2A1A12'); b.add((x, 1.35, z - 2.95), (.7, 1.2, .12), '#2A1A12')
    b.add((x - .8, .9, z - 1.8), (.3, .12, .4), '#F3E6C4'); b.add((x + .9, .87, z - 1.7), (.2, .06, .2), '#C9A44A', mesh=CYL)
    b.add((x + .9, 1.15, z - 1.7), (.05, .5, .05), '#C9A44A', mesh=CYL); b.add((x + .9, 1.45, z - 1.7), (.4, .3, .4), '#2E7D32', mesh=CYL)
    b.add((x - 3.9, 2.4, z + 1.5), (.08, 1.6, 1.2), '#C9A44A'); b.add((x - 3.88, 2.4, z + 1.5), (.04, 1.4, 1.0), '#3A5BA8')
    # door (east wall) + ceiling lamp
    b.add((x + 4.42, 1.15, z + 1.8), (.1, 2.3, 1.2), '#3E2418'); b.add((x + 4.38, 1.1, z + 2.25), (.06, .06, .06), '#C9A44A', mesh=SPH)
    b.add((x, 3.3, z), (.06, .6, .06), '#2A2A2A'); b.add((x, 2.95, z), (.6, .3, .6), '#C9A44A', mesh=CYL)
def office_drawer(b, open_=1., page=True):
    x, y, z = OFFICE; dz = .45 * open_
    b.add((x + .55, .63, z - 1.6 + dz), (.8, .22, 1.0), '#6E4426'); b.add((x + .55, .63, z - 1.08 + dz), (.82, .24, .04), '#5A3018')
    b.add((x + .55, .63, z - 1.05 + dz), (.2, .05, .04), '#C9A44A')
    if page: b.addM(T((x + .55, .76, z - 1.5 + dz)) @ Rm(rotY(.2)) @ Sc((.5, .01, .62)), '#F3E6C4')


# ------------------------------------------------------------------ crowds
def crowd(b, spots, t, look_at, react='happy', laugh=0., jump=0., seed=0, scared=0., cam=None, cull=3.0, sit=0.):
    """spots: list of world points; each extra gets a look, faces look_at, bobs; laugh -> mouth + bounce; jump -> cheering hops"""
    rg = np.random.default_rng(seed)
    for i, p in enumerate(spots):
        if cam is not None and math.dist((p[0], p[1] + 1.6, p[2]), cam['eye']) < cull: continue
        lk = CROWD_LOOKS[(i * 7 + seed) % len(CROWD_LOOKS)]; yaw = to_yaw(p, look_at) + rg.uniform(-.25, .25)
        ex = react if isinstance(react, str) else react[i % len(react)]
        bo = abs(math.sin(t * 9 + i)) * .06 * laugh + hop(((t * 1.3 + i * .37) % 1.2), .0, .25, .4) * jump
        arms = {'l': (-2.6 + .3 * math.sin(t * 8 + i), .4), 'r': (-2.6 + .3 * math.cos(t * 8 + i), .4)} if (jump and i % 2) else ({'l': (-1.2, .2), 'r': (-1.2, -.2)} if scared and i % 3 == 0 else None)
        char(b, (p[0], p[1] + bo, p[2]), yaw, lk, sit=sit, expr=ex, head=(.15 * math.sin(t * 1.1 + i), -.08 * laugh * abs(math.sin(t * 9 + i)), 0), blink=blink(t, i), arms=arms,
             mouth=(.45 + .3 * math.sin(t * 12 + i)) * max(laugh, jump * .6))
def stand_spots(side, rows=(0, 1, 2, 3), n=8, z0=-4.5, z1=9.5, seed=0):
    rg = np.random.default_rng(seed); out = []
    for r in rows:
        x = (11.5 + r * 1.1) * side; y = .45 + r * .55
        for k in range(n):
            z = z0 + (z1 - z0) * (k + .5) / n + rg.uniform(-.3, .3)
            out.append(qp(x - side * .05, y - .72 + .18, z))
    return out
def floor_spots(n, x0, x1, z0, z1, seed=0, avoid=()):
    rg = np.random.default_rng(seed); out = []
    while len(out) < n:
        x, z = rg.uniform(x0, x1), rg.uniform(z0, z1)
        if any(math.hypot(x - a, z - c) < r for a, c, r in avoid): continue
        if any(math.hypot(x - q[0] + Q[0], z - q[2] + Q[2]) < .9 for q in out): continue
        out.append(qp(x, 0, z))
    return out


def sets_ring():
    st = town(); square(st); office(st); cave(st); return st


VIP = (-6.2, 0., 11.2); VIP_H = .6
NOTICE = (-8.7, 0., 13.6)
def vip_box(b):
    x, _, z = qp(*VIP)
    b.add((x, VIP_H / 2, z), (3.0, VIP_H, 2.6), '#7A5233', pat='planks', col2='#5A3A22')
    b.add((x, VIP_H + .01, z), (2.8, .02, 2.4), '#B3262E')
    for sx in (-1.45, 1.45):
        for sz in (-1.25, 1.25): b.add((x + sx, VIP_H + 1.6, z + sz), (.1, 3.2, .1), '#C9A44A', mesh=CYL)
    b.add((x, VIP_H + 3.2, z), (3.2, .12, 2.8), '#B3262E'); b.add((x, VIP_H + 3.32, z), (3.3, .1, 2.9), '#C9A44A')
    for k in range(7): b.add((x - 1.5 + k * .5, VIP_H + 3.0, z + 1.4), (.45, .35, .05), '#B3262E' if k % 2 else '#F2D27A')
    b.add((x + 1.45, VIP_H + .5, z), (.06, .06, 2.5), '#C9A44A'); b.add((x, VIP_H + .5, z + 1.25), (2.9, .06, .06), '#C9A44A')
    b.add((x + .9, VIP_H / 2, z + 1.55), (.9, VIP_H * .5, .5), '#6E4426')
def notice_post(b):
    x, _, z = qp(*NOTICE)
    for sx in (-.75, .75): b.add((x + sx, 1.1, z), (.12, 2.2, .12), '#6E4426')
    b.add((x, 1.7, z), (1.8, 1.2, .1), '#7A5233'); b.add((x, 1.7, z + .06), (1.65, 1.05, .02), '#C9A46A')
def notice_quad():
    x, _, z = qp(*NOTICE); return [(x - .6, 2.12, z + .09), (x + .6, 2.12, z + .09), (x + .6, 1.28, z + .09), (x - .6, 1.28, z + .09)]
def sets_ring():
    st = town(); square(st); vip_box(st); notice_post(st); office(st); cave(st); return st
