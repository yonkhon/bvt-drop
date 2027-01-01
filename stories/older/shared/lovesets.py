"""Love-story sets and props (9 Dec 2026, 'The Yellow Umbrella'). One static world, each place at its own x offset.
STREET (0,0,0): rainy night shopping street. Shop row facade at z=-3.2 (fronts face +z), footpath z -3.2..1, kerb at z=1, road z 1..9,
   opposite row at z=10.5 (fronts face -z). The KEY SHOP is x -2.6..2.6 (window x -2.3..-.3, door x .4..1.6). Lamps at x=-5.5 and 6.5.
SHOP interior KI=(60,0,0): room x 56..64, z -4..3; front window wall z=3 (looking out at the rain), counter along x at z=-.6 (x 57.6..61.4),
   key wall z=-3.9, old safe at SAFE (63,0,-3.1) facing +z, umbrella stand at (63.3,0,2.3), stairs up in the back-left corner.
ARCADE AR=(120,0,0): neon arcade, cabinets along z=-3.3, claw machine at CLAW (121.6,0,-1.4).
MARKET MK=(180,0,0): night market, stalls along z=-3.5 and z=5, lantern lines overhead, table + two stools at MTABLE (180,0,.6).
ROOF RF=(240,0,0): rooftop slab 16x12 at y=0, parapet z=-5 (city skyline beyond at z<-20), bench at (240,0,-2.8) facing +z... (people sit facing -z to the sunset).
Use: story.STATIC = love_world.  Dynamic props: umbrella(), rain(), black_car(), frog(), phone(), key_necklace(), safe_door(), bowl(), headphones(), puddle_key()."""
import math, numpy as np
from eng2 import B, T, Sc, Rm, rotX, rotY, rotZ, CUBE, CYL, SPH, RBOX
import story
from story import clamp, ease, eo, lamp_post
from pophelp import pop, xadd, heart, burst

KI = (60., 0., 0.); AR = (120., 0., 0.); MK = (180., 0., 0.); RF = (240., 0., 0.)
SAFE = (63.0, 0., -3.1); CLAW = (121.6, 0., -1.4); MTABLE = (180., 0., .6); STAND = (63.3, 0., 2.3)
CAR = (2.2, 0., 5.6)          # the black car (parked across the street, along x)
LAMPS = [(-5.5, 0., .6), (6.5, 0., .6)]
YEL = '#F5C518'

# ---------------------------------------------------------------- street
def _facade(st, x0, x1, h, col, col2, z=-3.2, face=1):
    st.add(((x0 + x1) / 2, h / 2, z - face * .15), (x1 - x0, h, .3), col, pat='brick', col2=col2)
    st.add(((x0 + x1) / 2, h + .12, z), (x1 - x0 + .2, .24, .5), '#3A3238')                      # cornice
    for k in range(int((x1 - x0) // 1.8)):                                                     # upper windows
        wx = x0 + .9 + k * 1.8
        if wx > x1 - .6: break
        lit = (int(wx * 7) % 3) != 0
        st.add((wx, 3.9, z + face * .02), (.9, 1.1, .06), '#FFC98A' if lit else '#2A3348', emis=.55 if lit else .05)
        st.add((wx, 3.32, z + face * .06), (1.1, .1, .14), '#3A3238')
def street(st):
    st.add((0, -.06, 3), (70, .1, 40), '#2E3138', pat='tiles', col2='#24262C')                    # wet road
    st.add((0, .02, -1.1), (70, .08, 4.2), '#5A5E68', pat='tiles', col2='#44474F')                 # footpath
    st.add((0, .09, 1.0), (70, .12, .25), '#8A8E96')                                              # kerb
    st.add((0, .02, 9.4), (70, .08, 2.2), '#5A5E68', pat='tiles', col2='#44474F')                  # far footpath
    for k in range(-6, 7): st.add((k * 4.2, -.005, 5.2), (1.8, .02, .16), '#D8D2B0')               # lane marks
    # ---- the key shop
    st.add((0, 2.6, -3.35), (5.2, 5.2, .3), '#4A2E2A', pat='planks', col2='#2E1C18')               # dark wood front
    st.add((-1.3, 1.45, -3.18), (2.0, 1.9, .05), '#FFC98A', emis=.6, fog=.4)                       # shop window (warm)
    for kx in (-2.3, -.3): st.add((kx, 1.45, -3.14), (.12, 2.1, .1), '#1E1412')
    st.add((-1.3, .45, -3.14), (2.1, .12, .1), '#1E1412'); st.add((-1.3, 2.45, -3.14), (2.1, .12, .1), '#1E1412')
    for i in range(14): st.add((-2.1 + (i % 7) * .3, 1.0 + (i // 7) * .5, -3.12), (.08, .22, .02), '#E8C15A', emis=.4)   # keys hanging in the window
    st.add((1.0, 1.25, -3.18), (1.2, 2.5, .06), '#FFD9A0', emis=.45, fog=.4)                       # glass door
    st.add((1.0, 1.25, -3.14), (1.3, 2.6, .04), '#1E1412', emis=0.)                                 # (frame drawn behind glass)
    st.add((1.0, 1.25, -3.12), (1.05, 2.3, .03), '#FFD9A0', emis=.5, fog=.4)
    st.add((0, 3.6, -3.0), (4.6, .7, .2), '#1E2A22')                                               # sign board (above the awning)
    st.add((0, 3.6, -2.88), (4.2, .45, .02), '#3A2A1A')
    for i in range(7):                                                                             # striped awning
        st.add((-2.4 + i * .8, 2.75, -2.5), (.8, .1, 1.5), ['#2E6B4A', '#E8E2D6'][i % 2], R=rotX(.28))
    # ---- neighbours: café (pink neon) on the right, flower shop + closed shutter on the left
    _facade(st, 2.6, 9.0, 5.4, '#8A5A48', '#5E3A2E'); _facade(st, -9.5, -2.6, 5.0, '#6E6A78', '#4E4A58')
    _facade(st, 9.0, 16.0, 6.0, '#5E6E7A', '#3E4E5A'); _facade(st, -17.0, -9.5, 6.2, '#7A5A4A', '#5A3A2E')
    st.add((5.8, 1.5, -3.02), (3.6, 1.8, .05), '#FFB98A', emis=.5, fog=.4)                         # café window
    st.add((5.8, 2.85, -2.95), (2.8, .5, .1), '#20232C'); st.add((5.8, 2.85, -2.88), (2.3, .22, .03), '#FF5C8A', emis=1.1)
    for i in range(3): st.add((4.6 + i * 1.2, .55, -1.9), (.7, .06, .7), '#2A2A30', mesh=CYL)        # café tables outside
    for i in range(3): st.add((4.6 + i * 1.2, .28, -1.9), (.08, .55, .08), '#2A2A30', mesh=CYL)
    st.add((-6.0, 1.3, -3.02), (4.8, 2.4, .06), '#5A5E68', pat='planks', col2='#44474F')            # closed shutter
    st.add((-12.0, 1.5, -3.02), (3.0, 1.8, .05), '#BFE6C8', emis=.35, fog=.4)                       # flower shop window
    for i in range(6): st.add((-13.2 + i * .5, .5, -2.5), (.38, .6, .38), ['#E84A6A', '#F2B91F', '#E86A3A'][i % 3], mesh=SPH)
    for i in range(6): st.add((-13.2 + i * .5, .2, -2.5), (.4, .4, .4), '#6A4A3A', mesh=CYL)
    # ---- opposite row (fronts face -z)
    for x0, x1, h, c, c2 in ((-16, -8, 7, '#4E5668', '#3A4050'), (-8, -1, 6, '#6A4E4A', '#4A322E'), (-1, 7, 7.5, '#4E5E58', '#36443E'), (7, 15, 6.5, '#5E4E68', '#423650')):
        _facade(st, x0, x1, h, c, c2, z=10.6, face=-1)
        st.add(((x0 + x1) / 2, 1.4, 10.42), (x1 - x0 - 1.5, 1.6, .05), '#FFC98A' if x0 % 2 else '#9FD0FF', emis=.35, fog=.4)
    # ---- lamps (static poles; lights in env), bins, bikes, hydrant
    for p in LAMPS: lamp_post(st, p)
    st.add((-3.4, .45, .5), (.5, .9, .5), '#2E4A3A', mesh=CYL); st.add((8.5, .4, .7), (.3, .8, .3), '#C0303A', mesh=CYL)
    for i, x in enumerate((-8.5, -7.6)):
        st.add((x, .45, .4), (.06, .9, 1.4), '#1E1E24'); st.add((x, .4, -.1), (.05, .8, .8), '#1E1E24', mesh=CYL, R=rotX(math.pi / 2) @ rotY(0))
    # far cross street lights (depth)
    for i in range(8): st.add((-30 + i * 9, 6.5, 30), (3, 4, .4), '#FFC98A' if i % 2 else '#9FD0FF', emis=.4, fog=.6)

def rain(b, c, t, n=150, r=7., h=9., col='#C4D8F4', speed=16., k=1.):
    """falling rain streaks in a box around c (dynamic; deterministic per frame)"""
    if k <= 0: return
    for i in range(int(n * k)):
        a = (i * 0.618034) % 1.; bb = (i * 0.414214) % 1.; ph = (i * 0.732051) % 1.
        x = c[0] + (a - .5) * 2 * r; z = c[2] + (bb - .5) * 2 * r
        y = (h - ((t * speed / h + ph) % 1.) * h)
        b.add((x, c[1] + y, z), (.022, .6, .022), col, emis=.8, fog=.3)
def splashes(b, c, t, n=30, r=5.):
    for i in range(n):
        a = (i * .618) % 1.; bb = (i * .377) % 1.; f = (t * 2.3 + i * .37) % 1.
        if f > .25: continue
        s = .12 * (1 - f * 4) + .02
        b.add((c[0] + (a - .5) * 2 * r, .06, c[2] + (bb - .5) * 2 * r), (s * 2.2, .02, s * 2.2), '#C8DCF8', mesh=CYL, emis=.4, fog=.3)
def puddles(st):
    for x, z, s in ((-1.0, -.2, 1.4), (2.6, 2.4, 2.0), (-4.2, 3.8, 1.6), (4.8, -.5, 1.1), (.4, 4.0, 1.3)):
        st.add((x, .07 if z < 1 else -.005, z), (s, .01, s * .6), '#3A4A6A', mesh=CYL, emis=.12)

def black_car(b, p=CAR, yaw=0., lights=1., t=0., door=0.):
    """boxy black car along x (front at +x)"""
    x, y, z = p; G = T((x, y, z)) @ Rm(rotY(yaw))
    def A(pos, size, col, R=None, **k): b.addM(G @ T(pos) @ (Rm(R) if R is not None else np.eye(4, dtype=np.float32)) @ Sc(size), col, mesh=k.pop('mesh', RBOX), **k)
    A((0, .65, 0), (4.4, .75, 1.9), '#121318'); A((-.2, 1.25, 0), (2.4, .6, 1.75), '#16171C')
    A((-.2, 1.27, .89), (2.2, .46, .02), '#3A4458', mesh=CUBE, emis=.08); A((-.2, 1.27, -.89), (2.2, .46, .02), '#3A4458', mesh=CUBE, emis=.08)
    A((1.0, 1.25, 0), (.02, .46, 1.6), '#3A4458', mesh=CUBE, emis=.08)
    for sx in (-1.4, 1.4):
        for sz in (-.92, .92): A((sx, .38, sz), (.72, .72, .3), '#0A0A0C', mesh=CYL, R=rotX(math.pi / 2))
    for sz in (-.6, .6):
        A((2.21, .75, sz), (.04, .18, .36), '#FFF4D8', mesh=CUBE, emis=1.2 * lights, fog=.3)
        A((-2.21, .75, sz), (.04, .16, .32), '#FF2A2A', mesh=CUBE, emis=.9 * lights, fog=.3)

# ---------------------------------------------------------------- key shop interior
def shop(st):
    x0, y0, z0 = KI
    st.add((x0, -.05, z0 - .5), (8.4, .1, 7.4), '#7A5236', pat='planks', col2='#4E3420')
    st.add((x0, 3.45, z0 - .5), (8.4, .1, 7.4), '#3A2A24')
    st.add((x0, 1.7, z0 - 4.05), (8.4, 3.4, .2), '#5E7A6A', pat='brick', col2='#465E50')           # back wall (green)
    st.add((x0 - 4.1, 1.7, z0 - .5), (.2, 3.4, 7.4), '#5E7A6A', pat='brick', col2='#465E50')
    st.add((x0 + 4.1, 1.7, z0 - .5), (.2, 3.4, 7.4), '#5E7A6A', pat='brick', col2='#465E50')
    # front wall with big window (rain outside) + door
    st.add((x0 - 3.2, 1.7, z0 + 3.05), (1.8, 3.4, .2), '#4A2E2A', pat='planks', col2='#2E1C18')
    st.add((x0 + .3, .35, z0 + 3.05), (5.2, .7, .2), '#4A2E2A', pat='planks', col2='#2E1C18')
    st.add((x0 + .3, 3.0, z0 + 3.05), (5.2, .9, .2), '#4A2E2A', pat='planks', col2='#2E1C18')
    st.add((x0 + .3, 1.6, z0 + 3.12), (5.2, 1.8, .04), '#20304E', emis=.35, fog=.4)                   # night outside
    for i in range(9): st.add((x0 - 2.0 + i * .55, 1.75, z0 + 3.09), (.02, 1.4, .01), '#8FA8D8', emis=.6)   # rain on the glass
    st.add((x0 + 3.4, 1.25, z0 + 3.05), (1.2, 2.5, .2), '#2E1C18'); st.add((x0 + 3.4, 1.4, z0 + 2.95), (.8, 1.4, .04), '#20304E', emis=.3)
    # counter + till + bell
    st.add((x0 - .5, .5, z0 - .6), (3.8, 1.0, .9), '#6A4128', pat='planks', col2='#4A2C1A')
    st.add((x0 - .5, 1.03, z0 - .6), (4.0, .08, 1.0), '#3A2418')
    st.add((x0 - 1.6, 1.25, z0 - .7), (.6, .4, .5), '#2A2A30'); st.add((x0 - 1.6, 1.36, z0 - .44), (.45, .14, .02), '#7FE0A0', emis=.6)
    st.add((x0 + .6, 1.12, z0 - .4), (.18, .1, .18), '#E8C15A', mesh=SPH)
    st.add((x0 + .1, 1.12, z0 - .7), (.5, .14, .3), '#8A8A92')                                       # key-cutting machine
    # key wall: pegboard with rows of keys
    st.add((x0 - .5, 1.9, z0 - 3.92), (4.4, 1.9, .05), '#C9A878', pat='planks', col2='#A08458')
    for r in range(5):
        for c in range(14):
            kx = x0 - 2.5 + c * .3; ky = 1.2 + r * .35
            st.add((kx, ky, z0 - 3.86), (.07, .2, .02), ['#E8C15A', '#C8C8D0', '#D89A5A'][(r + c) % 3], emis=.12)
    # the old safe (door is dynamic: safe_door())
    sx, sy, sz = SAFE
    st.add((sx, .75, sz), (1.2, 1.5, 1.0), '#2E4A3A', mesh=RBOX); st.add((sx, 1.55, sz), (1.3, .1, 1.1), '#1E2E24')
    st.add((sx, .05, sz), (1.3, .1, 1.1), '#1E2E24')
    # umbrella stand + spare umbrellas (dark)
    ux, uy, uz = STAND
    st.add((ux, .35, uz), (.45, .7, .45), '#3A3A44', mesh=CYL)
    for i, c in enumerate(('#2A2A30', '#3A2A4A')): st.add((ux - .08 + i * .16, .85, uz), (.06, .9, .06), c, mesh=CYL, R=rotZ(.1 - .2 * i))
    # stairs up (back-left)
    for i in range(10): st.add((x0 - 3.5, .16 + i * .32, z0 + 1.6 - i * .42), (1.0, .32, .42), '#6A4128')
    # shelves, clock, plant, lamp
    for i in range(3): st.add((x0 + 3.85, 1.0 + i * .6, z0 - .6), (.3, .06, 2.2), '#4A2C1A')
    for i in range(8): st.add((x0 + 3.8, 1.18 + (i // 4) * .6, z0 - 1.5 + (i % 4) * .55), (.22, .3, .3), ['#B8463A', '#3F6FB2', '#2F8F6A', '#C9892E'][i % 4])
    st.add((x0 + 1.6, 2.7, z0 - 3.9), (.6, .6, .06), '#E8E2D6', mesh=CYL, R=rotX(math.pi / 2)); st.add((x0 + 1.6, 2.7, z0 - 3.86), (.04, .22, .02), '#1E1E24')
    st.add((x0 - 3.4, .4, z0 - 3.4), (.5, .8, .5), '#8A5A3A', mesh=CYL); st.add((x0 - 3.4, 1.2, z0 - 3.4), (.9, 1.0, .9), '#3E7C49', mesh=SPH)
    st.add((x0 - .5, 3.0, z0 - .6), (.06, .8, .06), '#1E1E24'); st.add((x0 - .5, 2.55, z0 - .6), (.6, .3, .6), '#FFD9A0', mesh=CYL, emis=.9)
    st.add((x0 - .5, .02, z0 + 1.2), (2.6, .03, 1.6), '#7A3A3A')                                     # rug

def safe_door(b, open_=0., scratch=0., t=0.):
    sx, sy, sz = SAFE
    G = T((sx - .55, 0, sz + .51)) @ Rm(rotY(-open_ * 1.6))
    b.addM(G @ T((.55, .75, .03)) @ Sc((1.06, 1.36, .07)), '#3A5A48', mesh=RBOX)
    b.addM(G @ T((.55, .95, .08)) @ Rm(rotX(math.pi / 2)) @ Sc((.34, .06, .34)), '#C9A84A', mesh=CYL)    # dial
    b.addM(G @ T((.55, .95, .11)) @ Sc((.04, .12, .02)), '#1E1E24')
    b.addM(G @ T((.85, .55, .08)) @ Sc((.26, .06, .06)), '#C9A84A', mesh=RBOX)                          # handle
    if scratch > 0:
        for i, (ox, oy, a) in enumerate(((.3, .7, .5), (.42, .62, .4), (.7, 1.1, -.6), (.78, .5, .3), (.25, 1.15, -.3))):
            if i / 5 < scratch: b.addM(G @ T((ox, oy, .075)) @ Rm(rotZ(a)) @ Sc((.3, .025, .01)), '#E8E8F0', emis=.3)

# ---------------------------------------------------------------- arcade
def arcade(st):
    x0, y0, z0 = AR
    st.add((x0, -.05, z0), (12, .1, 10), '#2A1E44', pat='tiles', col2='#3A2A5E')
    st.add((x0, 3.6, z0), (12, .1, 10), '#14101E')
    st.add((x0, 1.8, z0 - 4.2), (12, 3.6, .2), '#1E1830', pat='brick', col2='#2A2240')
    st.add((x0 - 5.2, 1.8, z0), (.2, 3.6, 10), '#1E1830', pat='brick', col2='#2A2240')
    st.add((x0 + 5.2, 1.8, z0), (.2, 3.6, 10), '#1E1830', pat='brick', col2='#2A2240')
    for i, c in enumerate(('#FF3FA4', '#3FD8FF', '#FFE23F', '#7A5CFF', '#3FFF9A', '#FF7A3F')):          # cabinets
        cx = x0 - 4.2 + i * 1.3
        st.add((cx, 1.0, z0 - 3.4), (1.0, 2.0, .9), '#1A1A24', mesh=RBOX)
        st.add((cx, 1.45, z0 - 2.93), (.75, .6, .04), c, emis=.9, fog=.4)
        st.add((cx, 2.15, z0 - 2.98), (.9, .22, .1), c, emis=1.1, fog=.3)
        st.add((cx, .95, z0 - 2.85), (.8, .1, .3), '#2A2A34')
        for j in range(3): st.add((cx - .2 + j * .2, 1.02, z0 - 2.75), (.08, .05, .08), ['#FF3F3F', '#3F9FFF', '#FFE23F'][j], mesh=SPH, emis=.6)
    for k, c in enumerate(('#FF3FA4', '#3FD8FF')):                                                    # neon strips
        st.add((x0, 3.2 - k * .15, z0 - 4.08), (11, .06, .04), c, emis=1.2)
    st.add((x0 - 1.0, 2.9, z0 - 4.06), (3.0, .5, .04), '#FF3FA4', emis=.9)
    # claw machine body (glass + plushies are static too; the claw is dynamic)
    cx, cy, cz = CLAW
    st.add((cx, .5, cz), (1.3, 1.0, 1.3), '#E8406A', mesh=RBOX); st.add((cx, 2.75, cz), (1.3, .3, 1.3), '#E8406A', mesh=RBOX)
    for sx in (-1, 1):
        for sz in (-1, 1): st.add((cx + sx * .62, 1.75, cz + sz * .62), (.06, 2.1, .06), '#FFE23F', emis=.5)
    st.add((cx, 2.62, cz), (1.2, .04, 1.2), '#FFF4D8', emis=.9)
    for i in range(9):
        px = cx - .4 + (i % 3) * .4; pz = cz - .4 + (i // 3) * .4
        st.add((px, 1.15 + (i % 2) * .08, pz), (.32, .3, .32), ['#FF8AB0', '#8AD8FF', '#FFE28A', '#B88AFF'][i % 4], mesh=SPH)
    st.add((cx + .4, .7, cz + .66), (.3, .3, .04), '#20202A')
    for i in range(4): st.add((x0 - 4.5 + i * 3, 3.3, z0 + 2), (.7, .08, .7), '#FFF4D8', emis=.6, mesh=CYL)
    # second row of machines on the right + ticket counter
    for i in range(3):
        st.add((x0 + 4.4, 1.0, z0 - 1.5 + i * 1.6), (.9, 2.0, 1.1), '#1A1A24', mesh=RBOX)
        st.add((x0 + 3.93, 1.45, z0 - 1.5 + i * 1.6), (.04, .6, .8), ['#3FFF9A', '#FFE23F', '#3FD8FF'][i], emis=.9)
def claw_glass(b, alpha=1.):
    cx, cy, cz = CLAW
    b.add((cx, 1.75, cz + .64), (1.18, 1.95, .02), '#BFE6FF', emis=.05, fog=.2)
def frog(b, p, s=1., yaw=0.):
    G = T(p) @ Rm(rotY(yaw)) @ Sc((s, s, s))
    b.addM(G @ T((0, .16, 0)) @ Sc((.42, .32, .36)), '#5ABF4A', mesh=SPH)
    for sx in (-1, 1):
        b.addM(G @ T((sx * .11, .33, .08)) @ Sc((.14, .14, .14)), '#5ABF4A', mesh=SPH)
        b.addM(G @ T((sx * .11, .35, .14)) @ Sc((.08, .08, .04)), '#FFFFFF', mesh=SPH); b.addM(G @ T((sx * .11, .35, .16)) @ Sc((.04, .04, .02)), '#14141A', mesh=SPH)
    b.addM(G @ T((0, .18, .17)) @ Sc((.16, .03, .02)), '#C0304A')
def claw(b, t, drop=0., grab=0.):
    cx, cy, cz = CLAW; y = 2.5 - drop * 1.1
    b.add((cx, (2.6 + y) / 2, cz), (.03, 2.6 - y, .03), '#C8C8D0')
    b.add((cx, y, cz), (.16, .12, .16), '#C8C8D0', mesh=CYL)
    for a in range(3):
        aa = a * 2.1; o = .12 * (1 - grab * .5)
        b.add((cx + math.cos(aa) * o, y - .15, cz + math.sin(aa) * o), (.04, .25, .04), '#C8C8D0', R=rotZ(.4 * (1 - grab)))

# ---------------------------------------------------------------- night market
def market(st):
    x0, y0, z0 = MK
    st.add((x0, -.05, z0), (24, .1, 16), '#4A4448', pat='tiles', col2='#3A3438')
    for side, zz, face in ((0, -3.6, 1), (1, 7.0, -1)):
        for i in range(5):
            sx = x0 - 8 + i * 4.0; col = ['#C8303A', '#2F6FB2', '#E8A020', '#2F8F6A', '#8A3AB0'][(i + side * 2) % 5]
            st.add((sx, .55, zz), (3.0, 1.1, 1.2), '#7A4A2A', pat='planks', col2='#5A3218')
            for o in (-1, 1): st.add((sx + o * 1.45, 1.4, zz - face * .5), (.1, 2.8, .1), '#4A2A18')
            for j in range(5): st.add((sx - 1.2 + j * .6, 2.75, zz + face * .1), (.6, .1, 1.7), [col, '#F2EDE2'][j % 2], R=rotX(-face * .25))
            for j in range(6): st.add((sx - 1.1 + j * .44, 1.25, zz + face * .1), (.28, .26, .28), ['#E84A3A', '#F2B91F', '#5AB04A', '#F08C3A'][(i + j) % 4], mesh=SPH)
            st.add((sx, 3.35, zz + face * .2), (2.0, .4, .06), '#20232C'); st.add((sx, 3.35, zz + face * .24), (1.6, .2, .02), ['#FF5C8A', '#FFE23F', '#3FD8FF'][i % 3], emis=1.)
    # lantern strings overhead (two lines, red + warm)
    for line, zz in enumerate((-1.2, 2.6)):
        for i in range(14):
            px = x0 - 10 + i * 1.55; py = 3.9 - .35 * math.sin(i / 13 * math.pi * 3) ** 2
            st.add((px, py, zz), (.36, .44, .36), '#FF4A3A' if (i + line) % 2 else '#FFC060', mesh=SPH, emis=.9, fog=.3)
        st.add((x0, 4.0, zz), (22, .02, .02), '#2A2A2A')
    # table + two stools (the noodle date)
    tx, ty, tz = MTABLE
    st.add((tx, .75, tz), (1.1, .06, .8), '#8A5A34'); st.add((tx, .37, tz), (.1, .74, .1), '#4A2A18', mesh=CYL)
    for sx in (-1, 1): st.add((tx + sx * .9, .25, tz), (.45, .5, .45), '#C8303A', mesh=CYL)
    # noodle stall with a steaming pot
    st.add((x0 + 6, 1.2, z0 - 3.0), (.8, .5, .8), '#C8C8D0', mesh=CYL)
    # back buildings
    for i in range(6): st.add((x0 - 12 + i * 5, 4.5, z0 - 7), (4.6, 9, .3), ['#3A3448', '#4A3A3A', '#2E3A48'][i % 3], pat='brick', col2='#22202A')
    for i in range(6): st.add((x0 - 12 + i * 5, 4.5, z0 + 8.5), (4.6, 9, .3), ['#3A3448', '#4A3A3A', '#2E3A48'][i % 3], pat='brick', col2='#22202A')
    for i in range(18): st.add((x0 - 12.5 + (i % 6) * 5, 5.5 + (i // 6) * 1.5, z0 - 6.8), (.8, .8, .05), '#FFC98A' if i % 3 else '#2A3348', emis=.5)
def steam(b, p, t, n=8):
    for i in range(n):
        f = (t * .5 + i / n) % 1.
        b.add((p[0] + .15 * math.sin(i * 2 + t), p[1] + f * 1.4, p[2]), (.1 + f * .14,) * 3, '#E8EEF4', mesh=SPH, emis=.25 * (1 - f), fog=.2)
def noodles(b, p, forks=2):
    x, y, z = p
    b.add((x, y + .09, z), (.42, .18, .42), '#E8E2D6', mesh=CYL); b.add((x, y + .17, z), (.36, .03, .36), '#E8B85A', mesh=CYL)
    for i in range(forks): b.add((x - .08 + i * .16, y + .3, z), (.02, .35, .02), '#8A5A34', R=rotZ(.4 - .8 * i))

# ---------------------------------------------------------------- rooftop at sunset
def rooftop(st):
    x0, y0, z0 = RF
    st.add((x0, -.05, z0), (16, .1, 12), '#8A8580', pat='tiles', col2='#6E6A66')
    for sx in (-1, 1): st.add((x0 + sx * 8, .5, z0), (.3, 1.0, 12), '#7A6E66', pat='brick', col2='#5A504A')
    st.add((x0, .5, z0 - 6), (16, 1.0, .3), '#7A6E66', pat='brick', col2='#5A504A')
    st.add((x0 + 5.5, 2.0, z0 + 3.5), (1.8, 2.6, 1.8), '#6A5A4A', mesh=CYL); st.add((x0 + 5.5, 3.45, z0 + 3.5), (2.0, .3, 2.0), '#4A3A2E', mesh=CYL)
    for i in range(4): st.add((x0 + 5.5 + math.cos(i * 1.57) * .7, .4, z0 + 3.5 + math.sin(i * 1.57) * .7), (.12, .8, .12), '#3A2A1E')
    st.add((x0 - 5, .5, z0 + 3), (1.4, 1.0, 1.0), '#9A9AA2'); st.add((x0 - 5, .5, z0 + 3.52), (.8, .8, .04), '#4A4A52', mesh=CYL, R=rotX(math.pi / 2))
    # bench facing the sunset (-z)
    st.add((x0, .45, z0 - 1.2), (2.2, .1, .6), '#8A5A34'); st.add((x0, .75, z0 - .9), (2.2, .5, .08), '#8A5A34')
    for sx in (-1, 1): st.add((x0 + sx * .95, .22, z0 - 1.2), (.1, .45, .5), '#3A2A1E')
    # string lights + potted plants
    for i in range(12): st.add((x0 - 7 + i * 1.27, 2.6 - .3 * math.sin(i / 11 * math.pi), z0 - 5.6), (.12, .12, .12), '#FFE3A0', mesh=SPH, emis=1.1)
    for i in range(3): st.add((x0 - 6.5 + i * .9, .3, z0 - 5.3), (.5, .6, .5), '#8A5A3A', mesh=CYL); st.add((x0 - 6.5 + i * .9, .85, z0 - 5.3), (.7, .7, .7), '#4A8A4A', mesh=SPH)
    # skyline far away
    R = np.random.default_rng(3)
    for i in range(26):
        bx = x0 - 60 + i * 4.8 + R.uniform(-1, 1); bh = R.uniform(8, 30); bz = z0 - 34 - R.uniform(0, 20)
        st.add((bx, bh / 2 - 8, bz), (R.uniform(3, 4.6), bh, 3.5), ['#4A3A5A', '#5A3A4A', '#3A3A5A'][i % 3])
        for j in range(5): st.add((bx + R.uniform(-1.2, 1.2), R.uniform(-6, bh - 9), bz + 1.8), (.5, .6, .05), '#FFC98A', emis=.6)
    st.add((x0, 6, z0 - 120), (30, 30, 1), '#FFB060', mesh=SPH, emis=1.0, fog=0.)                    # sun
def headphones(b, ha, hb_):
    """one pair of headphones shared: a wire from head ha's right ear to head hb's left ear (head matrices)"""
    pa = (ha @ T((.26, .2, 0)))[:3, 3]; pb = (hb_ @ T((-.26, .2, 0)))[:3, 3]
    b.addM(ha @ T((.26, .2, 0)) @ Sc((.08, .14, .14)), '#F2F2F6', mesh=SPH); b.addM(hb_ @ T((-.26, .2, 0)) @ Sc((.08, .14, .14)), '#F2F2F6', mesh=SPH)
    mid = ((pa[0] + pb[0]) / 2, min(pa[1], pb[1]) - .55, (pa[2] + pb[2]) / 2)
    from pophelp import beam
    beam(b, pa, mid, .015, '#F2F2F6', 0.); beam(b, mid, pb, .015, '#F2F2F6', 0.)

# ---------------------------------------------------------------- small props
def umbrella(b, M, open_=1., col=YEL, tilt=0.):
    """umbrella with its handle at matrix M; open_ 0 = closed, 1 = open (a stepped dome just above the holder's head)"""
    G = M @ Rm(rotZ(tilt))
    b.addM(G @ T((0, .5, 0)) @ Sc((.035, 1.05, .035)), '#2A2A30', mesh=CYL)
    b.addM(G @ T((.05, -.02, 0)) @ Rm(rotZ(1.2)) @ Sc((.04, .14, .04)), '#2A2A30', mesh=CYL)
    if open_ > 0:
        s = open_; top = 1.08
        for i, (r, h) in enumerate(((1.2, .08), (1.02, .1), (.8, .1), (.52, .08), (.24, .06))):
            b.addM(G @ T((0, top - .15 + i * .07 * s, 0)) @ Sc((r * s, h, r * s)), col, mesh=CYL)
        for i in range(8):
            a = i / 8 * 2 * math.pi
            b.addM(G @ T((math.cos(a) * .6 * s, top - .2, math.sin(a) * .6 * s)) @ Sc((.04, .04, .04)), '#2A2A30', mesh=SPH)
        b.addM(G @ T((0, top + .24 * s, 0)) @ Sc((.04, .12, .04)), '#2A2A30', mesh=CYL)
    else:
        b.addM(G @ T((0, .8, 0)) @ Sc((.14, .7, .14)), col, mesh=SPH)
def hand_umbrella(b, o, side='r', open_=1., col=YEL, up=.0):
    """umbrella in a person's hand (o from person()); the hand is raised so the canopy is over the head"""
    M = o[side] @ T((0, -.05, 0)); p = M[:3, 3]
    G = T((float(p[0]), float(p[1]) + up, float(p[2])))
    umbrella(b, G, open_, col)
def key_necklace(b, p, s=1., glow=.3, yaw=0.):
    G = T(p) @ Rm(rotY(yaw)) @ Sc((s, s, s))
    b.addM(G @ T((0, .06, 0)) @ Sc((.08, .08, .02)), '#E8C15A', mesh=CYL, emis=glow) if False else None
    b.addM(G @ T((0, .07, 0)) @ Rm(rotX(math.pi / 2)) @ Sc((.08, .02, .08)), '#E8C15A', mesh=CYL, emis=glow)
    b.addM(G @ T((0, -.03, 0)) @ Sc((.022, .14, .02)), '#E8C15A', emis=glow)
    b.addM(G @ T((.025, -.08, 0)) @ Sc((.04, .022, .02)), '#E8C15A', emis=glow)
    b.addM(G @ T((.025, -.04, 0)) @ Sc((.035, .02, .02)), '#E8C15A', emis=glow)
def neck_key(b, o, glow=.35):
    """the brass key hanging on a chain at a person's chest (o from person())"""
    import adult as A
    t = o['root'] @ T((0, A.LEG + A.TH - .32, .215)); p = t[:3, 3]
    for s in (-1, 1): b.addM(o['root'] @ T((s * .09, A.LEG + A.TH - .14, .205)) @ Rm(rotZ(s * .5)) @ Sc((.012, .22, .01)), '#E8C15A', emis=.2)
    key_necklace(b, tuple(map(float, p)), 1.1, glow, yaw=float(math.atan2(o['root'][0, 2], o['root'][2, 2])))
def phone(b, M, screen='#7FB8FF', glow=.8):
    b.addM(M @ Sc((.1, .19, .02)), '#16161C', mesh=RBOX); b.addM(M @ T((0, 0, .012)) @ Sc((.085, .16, .005)), screen, emis=glow)
def bag(b, M, col='#C89A5A'):
    b.addM(M @ Sc((.38, .3, .14)), col, mesh=RBOX); b.addM(M @ T((0, .2, 0)) @ Sc((.3, .02, .02)), '#6A4A2A')
def photo_prop(b, p, R=None, s=1.):
    b.add(p, (.22 * s, .006, .27 * s), '#F2EEE6', R=R); b.add((p[0], p[1] + .004, p[2] - .02 * s), (.18 * s, .005, .18 * s), '#6A5A4A', R=R)
def love_world():
    st = B(); street(st); puddles(st); shop(st); arcade(st); market(st); rooftop(st); return st
