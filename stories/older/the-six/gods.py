"""The Six: god designs (6 Dec 2026). Each god is a distinct silhouette, not a recoloured kid:
taller body (long legs, broad armoured chest), a masked face with glowing eyes, a signature headpiece, shoulder armour, cape and an aura effect.
god(b, name, p, t, s=2.4, pose='sit'|'stand', eyes=1., k=1.)  p = feet/throne base, facing +z. k = pop scale (0..~1.15)."""
import math, numpy as np
from eng2 import B, T, Sc, Rm, rotX, rotY, rotZ, CUBE, CYL, SPH, WEDGE, RBOX

GODS = {
    'fire':   dict(main='#E8452A', dark='#5A1410', trim='#FFB23F', glow='#FF7A2A'),
    'storm':  dict(main='#2D6FD6', dark='#101E40', trim='#BFE8FF', glow='#7FD8FF'),
    'stone':  dict(main='#8A7B66', dark='#3A332B', trim='#D8C9A8', glow='#FFC86A'),
    'sea':    dict(main='#169C8C', dark='#0A3A3A', trim='#9FF2E0', glow='#4FF0D0'),
    'sun':    dict(main='#F2B91F', dark='#6A4A0A', trim='#FFF1B0', glow='#FFE36A'),
    'shadow': dict(main='#4A3A78', dark='#141022', trim='#B9A6FF', glow='#B07AFF'),
    'seven':  dict(main='#3A3050', dark='#1E1A2A', trim='#FFE27A', glow='#FFE27A'),   # Jake's throne (sting only)
}
ORDER = ['fire', 'storm', 'stone', 'sea', 'sun', 'shadow']

def _xadd(b, tmp, G):
    for k, rows in enumerate(tmp.rows):
        for r in rows:
            M = r[:16].reshape(4, 4).T; r2 = r.copy(); r2[:16] = (G @ M).T.reshape(-1); b.rows[k].append(r2)

def throne(b, p, name, h=4.2):
    c = GODS[name]; x, y, z = p
    b.add((x, y + .3, z), (3.6, .6, 3.0), '#EDE4D2', mesh=RBOX)                       # dais
    b.add((x, y + 1.1, z - .2), (2.0, 1.0, 1.6), c['dark'], mesh=RBOX)                  # seat
    b.add((x, y + 2.6 + h * .3, z - 1.05), (2.3, 3.6 + h * .4, .4), c['dark'], mesh=RBOX)  # back
    b.add((x, y + 2.6 + h * .3, z - .84), (1.9, 3.2 + h * .4, .05), c['main'], mesh=RBOX)
    b.add((x, y + 4.6 + h * .45, z - 1.05), (1.4, 1.4, .42), c['main'], mesh=SPH)          # emblem disc
    b.add((x, y + 4.6 + h * .45, z - .82), (.7, .7, .1), c['glow'], mesh=SPH, emis=1., fog=.2)
    for sx in (-1, 1):
        b.add((x + sx * 1.15, y + 2.2 + h * .3, z - 1.05), (.16, 3.0 + h * .4, .5), c['main'], emis=.55, fog=.3)
        b.add((x + sx * 1.05, y + 1.75, z - .1), (.3, .5, 1.5), '#E8C35A', mesh=RBOX)      # armrests

def god(b, name, p, t, s=2.4, pose='sit', eyes=1., k=1., ar=0., al=0., yaw=0., core=1.):
    if k <= 0: return
    c = GODS[name]; tmp = B(); sit = pose == 'sit'
    hipy = 1.45 if sit else 1.55                     # body in god units (1 = about a kid's metre)
    # legs (long, armoured boots)
    for sx in (-1, 1):
        if sit:
            tmp.add((sx * .24, hipy, .45), (.36, .36, .95), c['dark'], mesh=RBOX)
            tmp.add((sx * .24, hipy - .62, .9), (.34, 1.0, .36), c['dark'], mesh=RBOX)
            tmp.add((sx * .24, hipy - 1.15, 1.0), (.4, .2, .55), c['trim'], mesh=RBOX)
        else:
            tmp.add((sx * .24, .85, 0), (.36, 1.45, .36), c['dark'], mesh=RBOX)
            tmp.add((sx * .24, .1, .08), (.42, .22, .58), c['trim'], mesh=RBOX)
    # robe skirt + belt
    tmp.add((0, hipy - .05, .05), (.95, .55, .62), c['main'], mesh=RBOX)
    tmp.add((0, hipy + .22, .05), (.9, .14, .6), c['trim'], emis=.25)
    # chest: broad armoured torso with a glowing core
    cy = hipy + .85
    tmp.add((0, cy, 0), (1.15, 1.15, .62), c['main'], mesh=RBOX)
    tmp.add((0, cy + .5, .12), (.9, .18, .5), '#E8C35A', mesh=RBOX)
    tmp.add((0, cy + .05, .31), (.22, .22, .05), c['glow'], mesh=SPH, emis=1.3 * core, fog=.2)
    for sx in (-1, 1): tmp.add((sx * .3, cy - .1, .31), (.06, .6, .03), '#E8C35A')
    # pauldrons + arms
    for sx in (-1, 1):
        tmp.add((sx * .74, cy + .45, 0), (.62, .42, .7), c['trim'], mesh=SPH)
        a = (ar if sx == 1 else al)
        if a == 0:
            tmp.add((sx * .72, cy - .15, .08 if sit else 0), (.34, .95, .34), c['dark'], mesh=RBOX)
            tmp.add((sx * .72, cy - .7, .2 if sit else .05), (.4, .3, .4), c['trim'], mesh=RBOX)   # gauntlet
        else:   # arm raised forward by angle a around the shoulder (pi/2 = pointing straight ahead)
            pv = np.array((sx * .72, cy + .33, 0.)); dv = np.array((0., -math.cos(a), math.sin(a)))
            tmp.add(tuple(pv + dv * .5), (.34, .95, .34), c['dark'], R=rotX(-a), mesh=RBOX)
            tmp.add(tuple(pv + dv * 1.02), (.4, .3, .4), c['trim'], R=rotX(-a), mesh=RBOX)
    # cape
    tmp.add((0, cy - .2, -.42), (1.3, 1.9, .1), c['dark'])
    # head: a smooth mask with glowing eyes (no kid face)
    hy = cy + 1.0
    tmp.add((0, hy - .45, 0), (.34, .25, .34), c['dark'], mesh=CYL)          # neck
    tmp.add((0, hy, 0), (.64, .74, .64), c['main'], mesh=RBOX)
    tmp.add((0, hy - .02, .3), (.5, .54, .06), c['dark'], mesh=RBOX)        # dark mask
    tmp.add((0, hy + .2, .33), (.54, .08, .04), '#E8C35A')                  # gold brow band
    for sx in (-1, 1): tmp.add((sx * .13, hy + .04, .345), (.16, .085, .03), c['glow'], R=rotZ(sx * .25), emis=1.6 * eyes, fog=.05)
    _headpiece(tmp, name, c, hy, t)
    _aura(tmp, name, c, cy, hy, t)
    x, y, z = p; G = T((x, y, z)) @ Rm(rotY(yaw)) @ Sc((s * k, s * k, s * k))
    _xadd(b, tmp, G)

def _headpiece(b, name, c, hy, t):
    top = hy + .38
    if name == 'fire':    # flame crown: flickering spikes
        for i, ox in enumerate((-.24, -.12, 0, .12, .24)):
            h = .7 + .35 * (i == 2) + .1 * math.sin(t * 13 + i * 1.7)
            b.add((ox * 1.3, top + h / 2, 0), (.15, h, .15), c['glow'], mesh=SPH, emis=1., fog=.2)
    elif name == 'storm':  # two lightning horns
        for sx in (-1, 1):
            b.add((sx * .24, top + .15, 0), (.1, .35, .1), c['trim'], R=rotZ(-sx * .5), mesh=RBOX)
            b.add((sx * .38, top + .42, 0), (.09, .35, .09), c['glow'], R=rotZ(sx * .5), emis=1., fog=.2)
            b.add((sx * .32, top + .72, 0), (.08, .3, .08), c['glow'], R=rotZ(-sx * .4), emis=1., fog=.2)
    elif name == 'stone':  # heavy flat helm + rock shoulders
        b.add((0, top + .05, 0), (1.0, .3, .85), c['dark'], mesh=RBOX); b.add((0, top + .3, 0), (.35, .3, .35), c['glow'], mesh=SPH, emis=.8)
        for sx in (-1, 1): b.add((sx * .95, hy - .45, 0), (.55, .5, .55), c['main'], mesh=SPH)
    elif name == 'sea':    # fin crest
        b.add((0, top + .4, -.05), (.1, .9, .75), c['glow'], R=rotX(-.2), emis=.7, fog=.3)
        for sx in (-1, 1): b.add((sx * .32, top - .05, 0), (.06, .35, .35), c['glow'], R=rotZ(sx * .6), emis=.6)
    elif name == 'sun':    # halo of rays
        for i in range(12):
            a = i / 12 * 2 * math.pi + t * .4
            b.add((math.cos(a) * .8, hy + .1 + math.sin(a) * .8, -.2), (.1, .45, .05), c['glow'], R=rotZ(a - math.pi / 2), emis=1., fog=.2)
        b.add((0, hy, -.25), (1.0, 1.0, .03), c['glow'], mesh=SPH, emis=.25, fog=.3)
    elif name == 'shadow':  # tall hood
        b.add((0, hy + .1, -.05), (.82, 1.0, .78), c['dark'], mesh=RBOX)
        b.add((0, top + .35, -.12), (.4, .45, .4), c['dark'], R=rotX(-.4), mesh=RBOX)

def _aura(b, name, c, cy, hy, t):
    """small signature effect around each god (orbiting sparks)"""
    n = 6
    for i in range(n):
        a = i / n * 2 * math.pi + t * (1.6 if name != 'stone' else .6)
        r = .95 + .1 * math.sin(t * 3 + i)
        b.add((math.cos(a) * r, cy + .3 + .35 * math.sin(a * 2 + t), math.sin(a) * r * .6), (.07, .07, .07), c['glow'], mesh=SPH, emis=1., fog=.2)
