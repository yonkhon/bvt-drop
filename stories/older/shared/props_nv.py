"""Nobody Watching kit (14 Dec 2026): Neonvale, a neon city where a glowing EYE COUNTER over every head shows how many people
are watching you right now. Eye-counter decals (eye icon + number, closed red eye for 0), the Eye Tower (plaza symbol: a neon
spire with a giant eye on top), neon dressing for the plaza / street / alley, Jake's bedroom (bed, desk, window onto the neon
street, locked door), Rocco Vane (influencer: bleached quiff, white jacket with pink neon trim, phone on a selfie stick),
Miss Ida (neon-sign fixer: purple overalls, tool belt, ladder), the telescope lady, pogo stick, binoculars, pigeon, crow,
moon, puddle splash, and the eye motes that stream to Jake's counter from the camera (the 4th-wall twist)."""
import math, numpy as np
from props_gh import *
import props_gh as G
import props_rz as PR
import adult as A
from PIL import Image, ImageDraw, ImageFont

ROOM = (-800., 0., 0.)          # Jake's bedroom (world); back wall (window) at z-2.6, door wall at x+2.6
NEON = ['#FF3FD2', '#3FF2FF', '#FFE14A', '#8A5CFF', '#4DFF8A']
A.LOOKS.update({
 'rocco': dict(skin='#F2C9A0', hair='#F4F0E4', hs='messy', top='#FF3FD2', top2='#000000', tpat=None, pants='#F2F2F6', ppat=None, sleeves='long'),
 'ida': dict(skin='#C98E62', hair='#D8D8DE', hs='bun', top='#3A2E5A', top2='#000000', tpat=None, pants='#4A3A78', ppat=None, sleeves='long'),
 'lady': dict(skin='#F4D2B4', hair='#B04A2A', hs='long', top='#2E7D6E', top2='#000000', tpat=None, pants='#2A2A30', ppat=None, sleeves='long'),
})

# ------------------------------------------------------------------ eye counters (camera-facing decal over a head)
FBK2 = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
CY, GOLD2, RED2, PINK = (90, 235, 255), (255, 214, 64), (255, 60, 60), (255, 90, 220)
def _eye_img(txt, col, closed=False):
    f = ImageFont.truetype(FBK2, 150); bb = f.getbbox(txt, stroke_width=12); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    ew = 230; w, h = int(ew + 40 + tw + 70), int(max(th, 150) + 70)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cy = h // 2
    d.rounded_rectangle([4, 4, w - 4, h - 4], h // 2 - 4, fill=(14, 10, 30, 215), outline=col + (255,), width=10)
    ex0, ex1 = 40, 40 + ew
    if closed:
        d.arc([ex0, cy - 70, ex1, cy + 40], 20, 160, fill=col + (255,), width=16)
        for k in range(4): x = ex0 + 40 + k * 50; d.line([x, cy + 30, x - 8 + k * 5, cy + 62], fill=col + (255,), width=10)
    else:
        d.ellipse([ex0, cy - 58, ex1, cy + 58], fill=(255, 255, 255, 255), outline=(20, 12, 4, 255), width=10)
        d.ellipse([ex0 + ew / 2 - 46, cy - 46, ex0 + ew / 2 + 46, cy + 46], fill=col + (255,))
        d.ellipse([ex0 + ew / 2 - 22, cy - 22, ex0 + ew / 2 + 22, cy + 22], fill=(10, 6, 20, 255))
        d.ellipse([ex0 + ew / 2 + 4, cy - 30, ex0 + ew / 2 + 20, cy - 14], fill=(255, 255, 255, 255))
    d.text((ex1 + 40 - bb[0], cy - th / 2 - bb[1]), txt, font=f, fill=col + (255,), stroke_width=12, stroke_fill=(20, 8, 30, 255))
    a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return np.clip(a, 0, 255).astype(np.uint8)
_EC = {}
def eye_img(txt, col, closed=False):
    k = (txt, col, closed)
    if k not in _EC:
        if len(_EC) > 400: _EC.clear()
        _EC[k] = _eye_img(txt, col, closed)
    return _EC[k]
def etag(cam, p, txt, col=CY, h=.42, k=1., closed=None):
    """eye counter decal floating at 3D point p, facing the camera"""
    if k <= .01: return None
    if closed is None: closed = txt == '0'
    img = eye_img(txt, col, closed); e = np.array(cam['eye'], np.float32); f = np.array(p, np.float32) - e; f /= np.linalg.norm(f)
    r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f); hh = h * k / 2; ww = hh * img.shape[1] / img.shape[0]
    c = np.array(p, np.float32)
    return (img, [tuple(c - r * ww + u * hh), tuple(c + r * ww + u * hh), tuple(c + r * ww - u * hh), tuple(c - r * ww - u * hh)])
def fmt(n): return f'{int(n):,}'
def count_of(i, seed=0):
    rg = np.random.default_rng(i * 37 + seed * 11); v = int(rg.choice([rg.integers(40, 990), rg.integers(100, 700), rg.integers(1000, 9000)]))
    return fmt(v), (GOLD2 if v >= 1000 else CY)
def etags_for(cam, spots, k=1., seed=0, limit=40, dist=26., h=.5):
    out = []
    for i, p in enumerate(spots):
        d = math.dist(p, cam['eye'])
        if d > dist or d < 2.2: continue
        n, c = count_of(i, seed); t = etag(cam, (p[0], p[1] + 2.75, p[2]), n, c, h, k)
        if t: out.append(t)
        if len(out) >= limit: break
    return out
def ticker(T_, t0, v0, v1, dur=1.):
    """rolling counter value from v0 to v1 over dur (ease-out), as a formatted string"""
    u = max(0., min(1., (T_ - t0) / dur)); return fmt(v0 + (v1 - v0) * (1 - (1 - u) ** 3))

# ------------------------------------------------------------------ the Eye Tower (plaza symbol)
def eye_tower(b, t, lit=1., dark=0., look=(0., 0.), glow=0., **kw):
    """neon spire (pink crystal) with a giant eye on top facing the square (+z); look = (yaw, pitch) of the iris"""
    PR.crown_tower(b, t, lit=lit * .3, dark=dark, col='#8E52E8')
    x, y, z = PR.TW; c = (x, y + 41.5, z + .6)
    b.add(c, (5.2, 3.6, 3.2), '#FFFFFF', mesh=SPH, emis=.35 + .4 * glow, fog=.3)
    ly, lp = look; ic = (c[0] + 1.6 * math.sin(ly), c[1] + 1.0 * math.sin(lp), c[2] + 1.45)
    b.add(ic, (2.0, 2.0, .5), '#3FF2FF', mesh=SPH, emis=.8 + .2 * glow, fog=.2); b.add((ic[0], ic[1], ic[2] + .15), (1.0, 1.0, .4), '#0A0614', mesh=SPH, fog=.2)
    for s in (-1, 1): b.addM(T((c[0], c[1] + s * 1.75, c[2] + .3)) @ Sc((5.6, .35, 2.6)), '#FF3FD2', mesh=SPH, emis=.9, fog=.2)   # neon lids
def eye_top(): return (PR.TW[0], PR.TW[1] + 41.5, PR.TW[2])

# ------------------------------------------------------------------ neon dressing (static)
def neon_bar(b, p, size, col, emis=1.): b.add(p, size, col, emis=emis, fog=.25)
def neon_plaza(b):
    cx, _, cz = qp(0, 0, HALL_Z - 4.5)
    for k in range(6): neon_bar(b, (cx - 12.5 + k * 5, 9.6, cz + 6.4), (4.2, .25, .1), NEON[k % 5])        # hall cornice strips
    for k, x in enumerate((-9, -3, 3, 9)):                                                                    # hall window glow
        for side in (-1, 1): b.add((cx + x + side * 1.2, 5.0, cz + 4.6), (1.2, 2.0, .06), NEON[(k + side) % 5], emis=.55)
    for p in ((-6.5, 0, 14.5), (6.5, 0, 14.5), (-6.5, 0, -8), (6.5, 0, -8)):                                 # neon lamp heads
        x, y, z = qp(*p); b.add((x, 4.45, z), (.5, .3, .5), '#FFE6FF', emis=1., fog=.2)
    for x in (-8, 8):                                                                                          # neon poles
        for zz in (16, -9): b.add(qp(x, 7.9, zz), (.36, .36, .36), NEON[0 if x < 0 else 1], mesh=SPH, emis=1.)
    b.add(qp(0, .06, 0), (DAIS_R * 2 + .3, .04, DAIS_R * 2 + .3), '#FF3FD2', mesh=CYL, emis=.8)                # dais neon ring
    b.add(qp(0, .065, 0), (DAIS_R * 2 - .1, .045, DAIS_R * 2 - .1), '#D8D0C0', mesh=CYL, pat='tiles', col2='#B9AE98')
def neon_street(b):
    rg = np.random.default_rng(3)
    for s in (-1, 1):
        for k in range(22):
            z = -88 + k * 6.3; x = s * 10.8
            neon_bar(b, (x, 4.0 + rg.uniform(-.3, .6), z), (.12, .5, rg.uniform(2.5, 4.)), NEON[int(rg.integers(5))], .9)
            if k % 3 == 0: neon_bar(b, (x + s * .1, 2.6, z + 2), (.08, 1.6, .9), NEON[int(rg.integers(5))], .8)
def neon_alley(b):
    x, y, z = DQ
    for k, zz in enumerate((5, 0, -5, -10, -15)):
        for s in (-1, 1): neon_bar(b, (x + s * 3.45, 4.2 + .4 * (k % 2), z + zz), (.08, .3, 2.6), NEON[(k + (s > 0)) % 5], .9)
    neon_bar(b, (x + 3.42, 3.2, z - 2.6), (.08, 1.0, 1.6), '#3A3A44', .0)                                    # Ida's broken sign board

# ------------------------------------------------------------------ Jake's bedroom
def bedroom(b):
    x, y, z = ROOM
    b.add((x, -.05, z), (6, .1, 6), '#5A4A6A', pat='planks', col2='#4A3A58')
    b.add((x, 1.6, z - 3.0), (6, 3.2, .2), '#3E3A66')                                   # back wall (window)
    b.add((x - 3.0, 1.6, z), (.2, 3.2, 6), '#463F70')                                   # left wall
    b.add((x + 3.0, 1.6, z), (.2, 3.2, 6), '#463F70')                                   # right wall (door)
    b.add((x, 3.25, z), (6.2, .1, 6.2), '#2A2648')                                      # ceiling
    b.add((x + .4, 1.75, z - 2.92), (2.0, 1.5, .06), '#120E24')                          # window hole (dark glass)
    for dx in (-1.0, 0., 1.0): b.add((x + .4 + dx, 1.75, z - 2.88), (.08, 1.6, .06), '#2A2240')
    b.add((x + .4, 1.75, z - 2.88), (2.1, .08, .06), '#2A2240'); b.add((x + .4, .98, z - 2.82), (2.3, .1, .3), '#D8D0E8')   # sill
    for k in range(7):                                                                  # the neon city outside the window
        bx = x - .6 + k * .38; hgt = .5 + (k * 37 % 5) * .18
        b.add((bx, 1.0 + hgt / 2, z - 3.6), (.3, hgt, .1), '#241C44'); b.add((bx, 1.0 + hgt - .08, z - 3.58), (.26, .05, .05), NEON[k % 5], emis=1.)
    b.add((x - 2.0, .3, z - .6), (1.6, .6, 2.8), '#6A5ACD'); b.add((x - 2.0, .65, z - .6), (1.5, .14, 2.7), '#EDE7F6')      # bed
    b.add((x - 2.0, .78, z - 1.7), (1.0, .16, .5), '#FFFFFF', mesh=RBOX); b.add((x - 2.0, .74, z + .1), (1.52, .1, 1.5), '#3FB6FF')   # pillow, blanket
    b.add((x + 2.1, .75, z - 1.6), (1.4, .08, .8), '#8A6A4A'); b.add((x + 2.1, .38, z - 1.6), (1.3, .74, .7), '#6A4E36')            # desk
    b.add((x + 2.1, 1.05, z - 1.85), (.7, .45, .05), '#1C1C22'); b.add((x + 2.1, 1.05, z - 1.82), (.62, .38, .02), '#3FF2FF', emis=.6)  # monitor
    b.add((x - 2.88, 1.9, z + .8), (.04, 1.0, .7), '#FF3FD2', emis=.35)                   # poster
    b.add((x + 2.9, 1.1, z + 1.2), (.06, 2.2, 1.1), '#5A3A2A')                            # door
    b.add((x + 2.84, 1.1, z + .8), (.08, .12, .2), '#C9CCD4'); b.add((x + 2.84, 1.3, z + .8), (.08, .12, .12), '#C9CCD4')       # lock + handle
    b.add((x + 1.2, 3.1, z), (.5, .12, .5), '#FFE6B0', mesh=CYL, emis=.7)                 # ceiling lamp
def room_env(env0, k=1., extra=()):
    x, y, z = ROOM
    return dict(env0, amb=.75 * max(k, .45), shc=ROOM, lights=[((x + 1.2, 2.8, z), 7., (1.2 * k, 1.05 * k, .9 * k)), ((x + .4, 1.8, z - 2.5), 4., (.6, .3, .9)),
                                                                  ((x - 1.5, 2.0, z + 1.5), 6., (.5 * k + .2, .45 * k + .2, .7 * k + .3))] + list(extra))

def sets_nv():
    st = town(); square(st); neon_plaza(st); vip_box(st); sky_towers(st); neon_street(st); dim_quarter(st); neon_alley(st); bedroom(st)
    G.cave_gh(st); return st

# ------------------------------------------------------------------ cast
def jake(b, p, yaw, **kw):
    kw.pop('wrench', None); return PR.jake(b, p, yaw, **kw)
def rocco(b, p, yaw, stick=True, **kw):
    """Rocco Vane: bleached quiff, white jacket with pink neon trim, phone on a selfie stick"""
    o = A.person(b, p, yaw, 'rocco', **kw); A._coat(b, o['root'], '#F7F7FA', collar='#FF3FD2'); hd = o['head']
    b.addM(hd @ T((0, .52, .1)) @ Rm(rotX(-.5)) @ Sc((.42, .2, .34)), '#F4F0E4', mesh=RBOX)
    t = o['root'] @ T((0, A.LEG, 0))
    for s in (-1, 1): b.addM(t @ T((s * .39, A.TH / 2, .0)) @ Sc((.02, A.TH, .42)), '#FF3FD2', emis=.8)
    for s in (-1, 1): b.addM(hd @ T((s * .1, .25, .27)) @ Sc((.17, .09, .02)), '#14141A')                 # shades
    b.addM(hd @ T((0, .27, .27)) @ Sc((.06, .03, .02)), '#14141A')
    if stick:
        hp = pt(o['r']); tip = pt(o['r'], (0, .9, .25)); P_beam(b, hp, tip, .035, '#C9CCD4')
        b.add(tip, (.2, .34, .04), '#14141A'); b.add((tip[0], tip[1], tip[2] + .021), (.17, .3, .01), '#FF8AE6', emis=.7)
    return o
def P_beam(b, p, q, w, col):
    p, q = np.array(p, np.float32), np.array(q, np.float32); d = q - p; L = float(np.linalg.norm(d))
    if L < 1e-3: return
    yv = d / L; xv = np.cross(yv, [0, 0, 1.]); xv = xv / (np.linalg.norm(xv) + 1e-6); zv = np.cross(xv, yv)
    b.add(tuple((p + q) / 2), (w, L, w), col, R=np.stack([xv, yv, zv], 1).astype(np.float32))
def ida(b, p, yaw, **kw):
    o = A.person(b, p, yaw, 'ida', **kw); t = o['root'] @ T((0, A.LEG, 0))
    b.addM(t @ T((0, A.TH * .45, .2)) @ Sc((.5, A.TH * .7, .03)), '#5A46A0', mesh=RBOX)
    b.addM(o['root'] @ T((0, A.LEG + .05, 0)) @ Sc((.8, .12, .44)), '#6A4E36', mesh=RBOX)     # tool belt
    return o
def lady(b, p, yaw, **kw): return A.person(b, p, yaw, 'lady', **kw)
def emma(b, p, yaw, **kw): return PR.emma(b, p, yaw, **kw)

# ------------------------------------------------------------------ small props
def pogo(b, p, h=0., tilt=0.):
    M = T((p[0], p[1] + h, p[2])) @ Rm(rotZ(tilt))
    b.addM(M @ T((0, .75, 0)) @ Sc((.07, 1.5, .07)), '#E53935', mesh=CYL); b.addM(M @ T((0, .32, 0)) @ Sc((.5, .06, .12)), '#2A2A30')
    b.addM(M @ T((0, 1.45, 0)) @ Rm(rotZ(math.pi / 2)) @ Sc((.06, .6, .06)), '#2A2A30', mesh=CYL); b.addM(M @ T((0, .08, 0)) @ Sc((.14, .16, .14)), '#2A2A30', mesh=CYL)
def binoculars(b, M):
    for s in (-1, 1): b.addM(M @ T((s * .07, 0, 0)) @ Rm(rotX(math.pi / 2)) @ Sc((.09, .2, .09)), '#1C1C22', mesh=CYL)
def telescope(b, p, yaw=0., pitch=.7):
    x, y, z = p
    for k in range(3): a = k * 2.1; b.addM(T((x + .25 * math.sin(a), .55, z + .25 * math.cos(a))) @ Rm(rotY(a)) @ Rm(rotX(.25)) @ Sc((.04, 1.1, .04)), '#2A2A30', mesh=CYL)
    M = T((x, 1.15, z)) @ Rm(rotY(yaw)) @ Rm(rotX(-pitch))
    b.addM(M @ T((0, 0, .3)) @ Rm(rotX(math.pi / 2)) @ Sc((.16, 1.1, .16)), '#D9A93A', mesh=CYL); b.addM(M @ T((0, 0, .86)) @ Rm(rotX(math.pi / 2)) @ Sc((.22, .1, .22)), '#2A2A30', mesh=CYL)
def bird(b, p, yaw, col='#8E95A6', s=1., head=0., peck=0.):
    M = T(p) @ Rm(rotY(yaw)) @ Sc((s, s, s))
    b.addM(M @ T((0, .18, 0)) @ Sc((.26, .24, .38)), col, mesh=SPH); b.addM(M @ T((0, .36, .16 - .05 * peck)) @ Rm(rotY(head)) @ Rm(rotX(.6 * peck)) @ Sc((.17, .17, .17)), col, mesh=SPH)
    Hd = M @ T((0, .36, .16 - .05 * peck)) @ Rm(rotY(head)) @ Rm(rotX(.6 * peck))
    b.addM(Hd @ T((0, -.01, .12)) @ Sc((.05, .04, .1)), '#F2B33C')
    for s_ in (-1, 1): b.addM(Hd @ T((s_ * .06, .03, .07)) @ Sc((.035, .035, .02)), '#FFFFFF', mesh=SPH); b.addM(Hd @ T((s_ * .06, .03, .085)) @ Sc((.02, .02, .01)), '#000000', mesh=SPH)
    b.addM(M @ T((0, .2, -.25)) @ Rm(rotX(-.4)) @ Sc((.16, .04, .22)), col)
def moon(b, p, r=6.): b.add(p, (r, r, r), '#FFF6D8', mesh=SPH, emis=1., fog=0.)
def splash(b, p, t, t0):
    u = t - t0
    if not (0 <= u < .8): return
    for i in range(14):
        a = i / 14 * 2 * math.pi; v = 2.2 + (i % 3) * .5
        b.add((p[0] + math.cos(a) * v * u * .6, p[1] + 2.6 * u - 4 * u * u + .2, p[2] + math.sin(a) * v * u * .4), (.12, .12, .12), '#8FD8FF', mesh=SPH, emis=.4, fog=.2)
def ladder(b, p, yaw=0., h=3.4):
    M = T(p) @ Rm(rotY(yaw))
    for s in (-1, 1): b.addM(M @ T((s * .25, h / 2, 0)) @ Sc((.06, h, .06)), '#C9CCD4')
    for k in range(int(h / .35)): b.addM(M @ T((0, .3 + k * .35, 0)) @ Sc((.5, .04, .04)), '#C9CCD4')
def motes_to(b, a, c, t, n=16, col='#3FF2FF', spread=.6, ph=0.):
    """little glowing eye motes flying from point a to point c (the watchers arriving)"""
    a = np.array(a, np.float32); c = np.array(c, np.float32)
    for i in range(n):
        u = (t * .9 + i / n + ph) % 1.; q = a + (c - a) * u + np.array([math.sin(i * 2.3) * spread * (1 - u), math.cos(i * 1.7) * spread * (1 - u), 0], np.float32)
        s = .035 + .03 * (1 - u); b.add(tuple(q), (s * 1.6, s, s), col, mesh=SPH, emis=1., fog=.1); b.add(tuple(q + np.array([0, 0, .02], np.float32)), (s * .6, s * .6, s * .5), '#FFFFFF', mesh=SPH, emis=1., fog=.1)
