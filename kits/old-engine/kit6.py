"""Everyday props for story videos (Dec 2026): pets, gadgets, yard bits. All take a B() batch first."""
import math, numpy as np
from kit5 import *

# extra kid looks for crowds
LOOKS.update({
 'k4': dict(skin='#E9B48C', hair='#7A3E1C', hs='messy', top='#2FAF6F', top2='#FFFFFF', tpat='stripes', pants='#2E3A5C', ppat=None, sleeves='short'),
 'k5': dict(skin='#C98E62', hair='#151012', hs='pig', top='#F2C94C', top2='#000000', tpat=None, pants='#5B4BC4', ppat=None, sleeves='short', tie='#E05A9A'),
 'k6': dict(skin='#F7D6B8', hair='#E8C15A', hs='long2', top='#4DB6F0', top2='#000000', tpat=None, pants='#1D1D22', ppat=None, sleeves='long', tie='#FFFFFF'),
 'k7': dict(skin='#8C5A3C', hair='#120E0C', hs='short', top='#F08C3A', top2='#FFFFFF', tpat='stripes', pants='#24365E', ppat=None, sleeves='short'),
 'lily': dict(skin='#F7D6B8', hair='#3A2418', hs='pig', top='#F08CC0', top2='#000000', tpat=None, pants='#1E1E22', ppat=None, sleeves='short', tie='#FFD54A'),
 'bell': dict(skin='#F0CDA8', hair='#C9C9CF', hs='short', top='#7A5A3A', top2='#5E4229', tpat='knit', pants='#3A3A44', ppat=None, sleeves='long'),
})


def rock(b, p, s=1.):
    x, y, z = p
    for dx, dy, dz, r in ((0, 0, 0, .16), (.06, .03, .04, .12), (-.05, .04, -.03, .11)):
        b.add((x + dx * s, y + dy * s, z + dz * s), (r * 2 * s, r * 1.6 * s, r * 1.9 * s), '#8E9096', mesh=SPH)


def lizard(b, p, yaw, t, run=0., s=1.):
    M = T(p) @ Rm(rotY(yaw)) @ Sc((s, s, s)); w = math.sin(t * (22 if run else 3))
    b.addM(M @ T((0, .06, 0)) @ Rm(rotY(.25 * w * (1 if run else .2))) @ Sc((.12, .08, .32)), '#4CAF50', mesh=SPH)
    b.addM(M @ T((0, .08, .2)) @ Sc((.1, .07, .13)), '#5CC860', mesh=SPH)
    for sx in (-.035, .035): b.addM(M @ T((sx, .11, .24)) @ Sc((.03, .03, .03)), '#111111', mesh=SPH)
    b.addM(M @ T((0, .05, -.26)) @ Rm(rotY(.5 * w)) @ T((0, 0, -.1)) @ Sc((.05, .04, .26)), '#43A047', mesh=SPH)
    for sx, sz, ph in ((-1, .1, 0), (1, .1, 1), (-1, -.1, 1), (1, -.1, 0)):
        k = math.sin(t * 22 + ph * math.pi) * .4 * run
        b.addM(M @ T((sx * .08, .03, sz)) @ Rm(rotY(k * sx)) @ T((sx * .05, 0, 0)) @ Sc((.1, .03, .04)), '#43A047')


def drone(b, p, t, flip=0.):
    M = T(p) @ Rm(rotZ(flip))
    b.addM(M @ Sc((.22, .07, .22)), '#E9EEF2'); b.addM(M @ T((0, -.03, .08)) @ Sc((.06, .04, .04)), '#1C1C22')
    for k in range(4):
        a = k * math.pi / 2 + math.pi / 4; dx, dz = math.cos(a) * .2, math.sin(a) * .2
        b.addM(M @ T((dx / 2, 0, dz / 2)) @ Rm(rotY(-a)) @ Sc((.2, .03, .03)), '#9AA3AD')
        b.addM(M @ T((dx, .04, dz)) @ Rm(rotY(t * 40 + k)) @ Sc((.2, .01, .03)), '#2B2B30')
        b.addM(M @ T((dx, .02, dz)) @ Sc((.04, .05, .04)), '#E53935', mesh=CYL)


def backpack(b, p, yaw, col='#3D6FC0', open_=0.):
    M = T(p) @ Rm(rotY(yaw))
    b.addM(M @ T((0, .25, 0)) @ Sc((.42, .5, .24)), col); b.addM(M @ T((0, .2, .14)) @ Sc((.3, .22, .06)), '#2A4C8C')
    b.addM(M @ T((0, .5 + .08 * open_, -.04 * open_)) @ Rm(rotX(-1.2 * open_)) @ Sc((.42, .06, .24)), col)


def basket(b, p, upside=True, tilt=(0., 0.), col='#3FA9F5', sc=1.):
    """laundry basket; upside=True turns it into a 'cage' (open side down)"""
    M = T(p) @ Rm(rotX(tilt[0])) @ Rm(rotZ(tilt[1])) @ Sc((sc, sc, sc))
    top_y, bot_y = (.62, .0) if upside else (.0, .62)
    b.addM(M @ T((0, top_y + (.02 if upside else -.02), 0)) @ Sc((.86, .05, .62)), col)
    for k in range(9):
        x = -.4 + k * .1
        for sz in (-1, 1): b.addM(M @ T((x, .31, sz * .3)) @ Sc((.026, .62, .03)), col)
    for k in range(6):
        z = -.25 + k * .1
        for sx in (-1, 1): b.addM(M @ T((sx * .42, .31, z)) @ Sc((.03, .62, .026)), col)
    for y in (.04, .58):
        b.addM(M @ T((0, y, .3)) @ Sc((.86, .05, .04)), col); b.addM(M @ T((0, y, -.3)) @ Sc((.86, .05, .04)), col)
        b.addM(M @ T((.42, y, 0)) @ Sc((.04, .05, .62)), col); b.addM(M @ T((-.42, y, 0)) @ Sc((.04, .05, .62)), col)


def sign(b, p, yaw, w=.9, h=.6, post=1.0):
    """wooden sign on a stake; returns the 4 corners (TL, TR, BR, BL) of the white board for a text decal"""
    M = T(p) @ Rm(rotY(yaw))
    b.addM(M @ T((0, post / 2, -.03)) @ Sc((.07, post, .05)), '#8A5A2B')
    b.addM(M @ T((0, post + h / 2 - .05, -.01)) @ Sc((w + .06, h + .06, .03)), '#8A5A2B')
    b.addM(M @ T((0, post + h / 2 - .05, .012)) @ Sc((w, h, .01)), '#FFFDF4')
    cs = []
    for sx, sy in ((-1, 1), (1, 1), (1, -1), (-1, -1)):
        q = M @ np.array([sx * w / 2, post - .05 + h / 2 + sy * h / 2, .02, 1.], np.float32); cs.append(tuple(float(v) for v in q[:3]))
    return cs


def hedge(b, p, length=2., axis='z', h=.9, d=.6):
    x, y, z = p; L = length
    sz = (d, h, L) if axis == 'z' else (L, h, d)
    b.add((x, h / 2, z), sz, '#2E7D32')
    r = np.random.default_rng(int(abs(x * 7 + z * 13)))
    for k in range(int(L * 5)):
        o = -L / 2 + (k + .5) * L / int(L * 5)
        q = (x + (r.uniform(-.2, .2) if axis == 'z' else o), h - .05 + r.uniform(0, .12), z + (o if axis == 'z' else r.uniform(-.2, .2)))
        b.add(q, (.38, .32, .38), ['#2E7D32', '#388E3C', '#43A047'][k % 3], mesh=SPH)


def fishbowl(b, p, water=False):
    x, y, z = p
    b.add((x, y + .14, z), (.32, .28, .32), '#CFEFFF', mesh=SPH, emis=.15)
    b.add((x, y + .27, z), (.2, .02, .2), '#E8F7FF', mesh=CYL)
    if water: b.add((x, y + .1, z), (.29, .14, .29), '#5DADE2', mesh=SPH)


def paint_pot(b, p, col='#1C1C22'):
    x, y, z = p
    b.add((x, y + .07, z), (.16, .14, .16), '#B0BEC5', mesh=CYL); b.add((x, y + .145, z), (.14, .01, .14), col, mesh=CYL)


def brush(b, M, col='#1C1C22'):
    b.addM(M @ T((0, -.2, .1)) @ Rm(rotX(1.2)) @ Sc((.03, .26, .03)), '#C8935A', mesh=CYL)
    b.addM(M @ T((0, -.25, .23)) @ Rm(rotX(1.2)) @ Sc((.045, .08, .04)), col)


def tiger_cat(b, p, yaw, t, s=1.5, stripes=1., smear=0., sleep=0., run=0., col='#E8913A', lean=0.):
    """big orange cat; stripes 0..1 painted on (0..1 partly drawn), smear 0..1 turns stripes into grey smudges"""
    M = T(p) @ Rm(rotY(yaw)) @ Rm(rotX(lean)) @ Sc((s, s, s)); tail = .3 * math.sin(t * (14 if run else 3))
    bounce = abs(math.sin(t * 16)) * .06 * run
    M = M @ T((0, bounce, 0))
    b.addM(M @ T((0, .22, 0)) @ Sc((.28, .22, .46)), col)
    b.addM(M @ T((0, .4, .28)) @ Sc((.26, .23, .23)), col)
    for sx in (-.08, .08):
        b.addM(M @ T((sx, .54, .3)) @ Rm(rotZ(-sx * 2)) @ Sc((.07, .09, .04)), col)
        if sleep > .5: b.addM(M @ T((sx, .42, .395)) @ Sc((.06, .012, .01)), '#1C1C22')
        else: b.addM(M @ T((sx, .42, .395)) @ Sc((.05, .055, .01)), '#F5F07A'); b.addM(M @ T((sx, .42, .4)) @ Sc((.02, .05, .01)), '#1C1C22')
    b.addM(M @ T((0, .35, .397)) @ Sc((.13, .07, .01)), '#FFF3E0'); b.addM(M @ T((0, .375, .403)) @ Sc((.045, .03, .01)), '#E86A9A')
    for sx in (-.1, .1):
        for sz in (-.17, .17):
            k = math.sin(t * 20 + (sx + sz) * 20) * .5 * run
            b.addM(M @ T((sx, .07, sz)) @ Rm(rotX(k)) @ Sc((.08, .14, .08)), col)
            b.addM(M @ T((sx, .005, sz + .02)) @ Sc((.085, .02, .1)), '#FFF3E0')
    b.addM(M @ T((0, .3, -.3)) @ Rm(rotX(-.9 + tail * .3)) @ Rm(rotZ(tail)) @ T((0, .14, 0)) @ Sc((.06, .3, .06)), col)
    if stripes > 0:
        sc = '#1C1C22' if smear < .5 else '#5E5A62'
        n = int(round(5 * stripes))
        for k in range(n):
            z = .17 - k * .085
            if smear < .5:
                b.addM(M @ T((0, .333, z)) @ Sc((.22, .012, .035)), sc)
                for sx in (-1, 1): b.addM(M @ T((sx * .142, .23, z + .01 * sx)) @ Rm(rotX(.15 * sx)) @ Sc((.006, .15, .033)), sc)
            else:
                b.addM(M @ T((.04 * math.sin(k * 2), .33, z)) @ Sc((.22, .03, .09)), sc, mesh=SPH)
                b.addM(M @ T((.142 * (1 if k % 2 else -1), .21, z)) @ Sc((.02, .12, .1)), sc, mesh=SPH)
        if stripes > .8:
            if smear < .5:
                for dx in (-.055, 0., .055): b.addM(M @ T((dx, .47, .398)) @ Sc((.022, .07, .006)), sc)
            else: b.addM(M @ T((.05, .46, .398)) @ Sc((.13, .08, .006)), sc, mesh=SPH)
            for k in range(3): b.addM(M @ T((0, .3 + .095 * k * math.cos(-.9), -.33 - .095 * k * math.sin(.9))) @ Rm(rotX(-.9)) @ Sc((.066, .025, .066)), sc, mesh=CYL)


def zzz(b, p, t):
    """little floating Z blocks over a sleeping animal"""
    for k in range(3):
        u = (t * .6 + k / 3) % 1.; x, y, z = p
        s = .05 + .06 * u; b.add((x + .15 * u, y + .1 + .5 * u, z), (s, s * .25, .01), '#FFFFFF', emis=.6)
