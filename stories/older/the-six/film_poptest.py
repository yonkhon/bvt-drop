"""POP STYLE test (6 Dec 2026): The Six. No blur (dof=0), everything pops in with overshoot, squash & stretch, impact flashes.
python3 film_p.py sheet | still s1:1.0 | render s1,s2"""
import sys, os, math, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from story import *
from kit6 import *
import story
story.captions = lambda fr, T_: None

# ---------------------------------------------------------------- pop helpers
def pop(t, t0, d=.22):
    """0 before t0, overshoots to ~1.15 then settles at 1 (ease-out-back)"""
    if t < t0: return 0.
    return eob((t - t0) / d)
def squash(t, t0, amt=.22, k=9.):
    """(sx, sy) squash on a landing at t0: flattens then springs back with a wobble"""
    if t < t0: return 1., 1.
    u = t - t0; w = amt * math.exp(-u * k) * math.cos(u * 26)
    return 1 + w * .55, 1 - w
def xadd(b, tmp, pivot, s=(1, 1, 1)):
    """copy batch tmp into b, scaled by s around pivot"""
    G = T(pivot) @ Sc(s) @ T(tuple(-v for v in pivot))
    for k, rows in enumerate(tmp.rows):
        for r in rows:
            M = r[:16].reshape(4, 4).T; r2 = r.copy(); r2[:16] = (G @ M).T.reshape(-1); b.rows[k].append(r2)
def beam(b, p, q, w, col, emis=1.):
    p, q = np.array(p, np.float32), np.array(q, np.float32); d = q - p; L = float(np.linalg.norm(d))
    if L < 1e-3: return
    y = d / L; x = np.cross(y, [0, 0, 1.]); x = x / (np.linalg.norm(x) or 1); z = np.cross(x, y)
    R = np.stack([x, y, z], 1).astype(np.float32); b.add(tuple((p + q) / 2), (w, L, w), col, R=R, emis=emis, fog=.2)
def burst(b, c, t, t0, col, n=10, r=1.6, size=.22):
    """shards that pop out radially and shrink away"""
    u = t - t0
    if not (0 <= u < .45): return
    k = eo(u / .45); s_ = size * (1 - k) * pop(t, t0, .08)
    for i in range(n):
        a = i / n * 2 * math.pi + .3; e = .6 * math.sin(i * 2.1)
        b.add((c[0] + math.cos(a) * r * k, c[1] + math.sin(a) * r * k * .8 + e * k, c[2] + math.sin(a + 1) * .3 * k), (s_, s_, s_), col, mesh=SPH, emis=1., fog=.2)

# ---------------------------------------------------------------- the world
COLS = ['#FF5A2A', '#3FA8FF', '#9B6BFF', '#2FD4A0', '#FFD23F', '#E8E8F0']   # fire, storm, shadow, sea, sun, moon
TZ = -34.; TOP = 9.0
THRONES = [(-10 + i * 4., TOP, TZ) for i in range(6)]
JAKE = (0., 0, 0.); EMMA = (-1.5, 0, .6)
ROWS = [(z, [(x * 1.5 + (z % 3) * .25, 0, z) for x in range(-7, 8)]) for z in (-9, -6, -3, 0, 3, 6)]
LOOKS_X = ['k4', 'k5', 'k6', 'k7', 'lily', 'bell', 'n1', 'n2', 'k3']

def plaza():
    st = B()
    st.add((0, -.05, -10), (90, .1, 90), '#D8C9A8', pat='tiles', col2='#B8A27A')
    st.add((0, .02, -14), (4.2, .04, 34), '#B3262E')                                  # red carpet to the stairs
    for i in range(9):                                                               # temple steps up to the thrones
        h = (i + 1) * 1.0; st.add((0, h / 2, TZ + 9 - i * 1.0), (30 - i * .6, h, 2.2), '#D8C6A6', tex=.05)
    st.add((0, TOP / 2, TZ - 3), (30, TOP, 6), '#CDB994', tex=.05)
    for x in (-15, -9, -3, 3, 9, 15):                                                 # columns behind the thrones
        st.add((x, TOP + 4, TZ - 4.5), (1.2, 8, 1.2), '#F6EFE2', mesh=CYL); st.add((x, TOP + 8.2, TZ - 4.5), (1.7, .5, 1.7), '#E2D6C0')
    st.add((0, TOP + 8.8, TZ - 4.5), (33, .9, 2.2), '#E9DFCC')
    for side in (-1, 1):                                                              # city walls and houses at the sides
        for k in range(7):
            z = -26 + k * 6; hh = 5 + (k % 3) * 1.6
            st.add((side * 22, hh / 2, z), (6, hh, 5.4), ['#F1E3C6', '#E9D2B0', '#F4E9D8'][k % 3], pat='brick', col2='#C9B48E')
            st.add((side * 22, hh + .5, z), (6.6, 1, 6), ['#B8463A', '#3F6FB2', '#2F8F6A'][k % 3])
            for wy in (1.8, 3.6):
                st.add((side * 18.95, wy, z - 1.2), (.06, 1.1, .9), '#2C3550'); st.add((side * 18.95, wy, z + 1.2), (.06, 1.1, .9), '#2C3550')
    for i, c in enumerate(COLS):                                                      # tall banners in the six colours
        for side in (-1, 1):
            x = side * (17 - i * .2); z = -24 + i * 6
            st.add((x, 4.5, z), (.15, 9, .15), '#5A4A3A', mesh=CYL); st.add((x - side * .7, 6.6, z), (1.3, 3.6, .08), c)
    return st
story.STATIC = plaza

def god(b, p, col, t, rise=0., eyes=1., s=2.6, t_pop=0.):
    """one of the Six: a big armoured figure on its throne, scaled; pops in at t_pop"""
    k = pop(t, t_pop, .26)
    if k <= 0: return
    tmp = B(); x, y, z = p
    # throne
    tmp.add((x, y + .55, z - .2), (1.5, 1.1, 1.3), '#F4EEE2'); tmp.add((x, y + 2.0, z - .85), (1.6, 3.0, .3), '#F4EEE2')
    tmp.add((x, y + 3.6, z - .85), (1.1, .5, .32), col, emis=.9, fog=.3)
    for sx in (-1, 1): tmp.add((x + sx * .78, y + 1.6, z - .85), (.12, 2.6, .34), col, emis=.8, fog=.3)
    # the god (a character with armour, cape, crown and glowing eyes)
    L = dict(skin='#E9D3B8', hair='#2A2230', hs='short', top=col, top2='#FFFFFF', tpat=None, pants='#2A2438', ppat=None, sleeves='long')
    cp = (x, y + .25 * (1 - rise) + 0. * rise, z + .2 - .2 * rise)
    o = char(tmp, cp, 0., L, sit=1 - rise, expr='angry', head=(0., -.1 * rise, 0.), arms={'l': (-.4 - 1.6 * rise, .3), 'r': (-.4, .3)})
    hd = o['head'] if 'head' in o else None
    tmp.add((x, cp[1] + 1.55 + .45 * (1 - rise) * 0, z - .1), (1.0, 1.1, .25), col)            # cape
    tmp.add((x, cp[1] + (2.55 if rise > .5 else 2.05), z + .2), (.62, .2, .56), '#FFD86A', emis=.35)   # crown band
    for sx in (-.2, 0, .2): tmp.add((x + sx, cp[1] + (2.72 if rise > .5 else 2.22), z + .2), (.1, .22, .1), '#FFD86A', emis=.35)
    ey = cp[1] + (2.18 if rise > .5 else 1.68)
    for sx in (-1, 1): tmp.add((x + sx * .1, ey, z + .45), (.09, .05, .03), col, emis=eyes * 1.4, fog=.1)
    xadd(b, tmp, (x, y, z), (s * k, s * k, s * k))

def crowd(b, t, stand_t=None, threads=True):
    """kneeling rows with raised arms; light threads from hands to the thrones. stand_t: row stands up in a wave at that time"""
    for ri, (z, row) in enumerate(ROWS):
        for ci, p in enumerate(row):
            if abs(p[0] - JAKE[0]) < .8 and abs(p[2] - JAKE[2]) < .8: continue
            if abs(p[0] - EMMA[0]) < .8 and abs(p[2] - EMMA[2]) < .8: continue
            look = LOOKS_X[(ri * 5 + ci) % len(LOOKS_X)]; st_ = stand_t + ri * .16 + abs(ci - 7) * .03 if stand_t is not None else 1e9
            if t < st_:
                char(b, p, math.pi, look, sit=1., lean=-.15, arms={'l': (-2.7, .15), 'r': (-2.7, .15)}, head=(0, -.3, 0), expr='neutral', blink=blink(t, ci + ri))
                if threads and (ci + ri) % 3 == 0:
                    g = THRONES[(ci + ri) % 6]; beam(b, (p[0], 1.85, p[2] - .1), (g[0], g[1] + 4.0, g[2]), .035, COLS[(ci + ri) % 6], .9)
            else:
                sx, sy = squash(t, st_ + .2); h = hop(t, st_, .55, .3)
                tmp = B(); char(tmp, (p[0], h, p[2]), math.pi, look, arms={'l': (-2.9, .4), 'r': (-2.9, .4)} if t - st_ < .6 else None, expr='smile', head=bob(t, ci))
                xadd(b, tmp, p, (sx, sy, sx))
def jake(b, t, standing=True, t_stand=0., orb=None):
    p = JAKE
    if not standing or t < t_stand:
        char(b, p, math.pi, 'me', sit=1., lean=-.15, arms={'l': (-2.7, .15), 'r': (-2.7, .15)}, head=(0, -.3, 0)); return
    sx, sy = squash(t, t_stand + .28); h = hop(t, t_stand, .7, .28)
    tmp = B(); char(tmp, (p[0], h, p[2]), math.pi, 'me', expr='shock' if t - t_stand < 1.2 else 'neutral', arms={'l': (-.5, .3), 'r': (-.5, .3)} if orb else None, head=bob(t, .4), blink=blink(t, 2))
    xadd(b, tmp, p, (sx, sy, sx))
def emma(b, t):
    char(b, EMMA, math.pi, 'sis', sit=1., lean=-.15, arms={'l': (-2.7, .15), 'r': (-2.7, .15)}, head=(0.5, -.1, 0), expr='worried', blink=blink(t, 3))

ENV = dict(SUNNY, L=(.45, .75, .55), sun=(1.25, 1.02, .78), amb=.62, sky=(.75, .7, .62), top=(.38, .55, .92), mid=(.9, .78, .62), hor=(1.0, .86, .66), fogd=240., fog=(1.0, .9, .75))

@shot('s1', 0.)
def s1(T_, u, d):
    b = B()
    for i, g in enumerate(THRONES): god(b, g, COLS[i], T_, t_pop=.25 + i * .2); burst(b, (g[0], g[1] + 3.5, g[2] + .5), T_, .25 + i * .2, COLS[i], 10, 2.4, .4)
    crowd(b, T_, threads=T_ > 1.6); emma(b, T_); jake(b, T_, True, 1.95)
    cam = dict(eye=(0. + u * .4, 6.2 - u * .3, 13.5 - u * .6), tgt=(0, 6.5, -20), fov=50)
    flash = 1.95 if T_ >= 1.9 else None
    o = dict(dyn=b, cam=cam, env=ENV, tone='pop', dof=0, bloom=.22, title=('THE SIX', .12, 2.8, 330), shake=(1.98, .3, 14))
    if flash: o['flash'] = 1.95
    return o
@shot('s2', 2.8)
def s2(T_, u, d):
    b = B(); crowd(b, T_); emma(b, T_); jake(b, T_, True, 1.95, orb=True)
    for i, g in enumerate(THRONES): god(b, g, COLS[i], T_)
    hands = (JAKE[0] + .55, .95, JAKE[2] - .5)
    k = pop(T_, 3.05, .2); back = clamp((T_ - 3.75) / .25)
    if k > 0 and back < 1:
        c = (hands[0] - .45 * ease(back), hands[1] + .2 * k + .5 * ease(back), hands[2] + .45 * ease(back)); r = .2 * k * (1 - back)
        b.add(c, (r, r, r), '#FFF4C4', mesh=SPH, emis=1.2, fog=.2); b.add(c, (r * 1.7, r * 1.7, r * 1.7), '#FFE27A', mesh=SPH, emis=.35, fog=.2)
    burst(b, (hands[0], hands[1] + .4, hands[2]), T_, 3.05, '#FFE27A', 12, 1.1, .12)
    burst(b, (JAKE[0], 1.4, JAKE[2]), T_, 4.0, '#FFFFFF', 14, 1.4, .14)
    cam = cam_on(JAKE, math.pi, 'medium', side=-32)
    o = dict(dyn=b, cam=cam, env=ENV, tone='pop', dof=0, bloom=.22, label=('JAKE, 12', 2.95), punch=(4.0, 1.16, (540, 880)), shake=(4.0, .25, 10))
    if 3.98 <= T_ < 4.1: o['flash'] = 4.0
    return o
@shot('s3', 4.6)
def s3(T_, u, d):
    b = B(); crowd(b, T_, threads=False); jake(b, T_, True, 1.95)
    rise = 0.
    for i, g in enumerate(THRONES): god(b, g, COLS[i], T_, rise=rise if i == 0 else 0., eyes=1. + 2.5 * (T_ > 5.2))
    burst(b, (THRONES[0][0], TOP + 5.8, TZ + 1.0), T_, 5.2, COLS[0], 14, 3.0, .5)
    g = THRONES[0]; cam = dict(eye=(g[0] + 3.0, g[1] + .8, g[2] + 13.5 - u * 1.5), tgt=(g[0], g[1] + 3.4, g[2]), fov=44)
    o = dict(dyn=b, cam=cam, env=ENV, tone='pop', dof=0, bloom=.25, shake=(5.2, .35, 18), punch=(5.2, 1.12, (540, 760)),
             bubbles=[('KNEEL.', 5.35, 6.5, (g[0] + .4, g[1] + 6.4, g[2] + .4), 'l')], nocap=True)
    if 5.18 <= T_ < 5.3: o['flash'] = 5.2
    return o
@shot('s4', 6.5)
def s4(T_, u, d):
    b = B(); crowd(b, T_, stand_t=6.75, threads=True); jake(b, T_, True, 1.95)
    for i, g in enumerate(THRONES): god(b, g, COLS[i], T_, rise=1. if i == 0 else 0.)
    st_e = 6.6
    if T_ < st_e: emma(b, T_)
    else:
        sx, sy = squash(T_, st_e + .25); tmp = B(); char(tmp, (EMMA[0], hop(T_, st_e, .5, .25), EMMA[2]), math.pi, 'sis', expr='angry', head=bob(T_, 1)); xadd(b, tmp, EMMA, (sx, sy, sx))
    cam = cam_on(EMMA, math.pi, 'high', side=-25, lift=1.2)
    return dict(dyn=b, cam=cam, env=ENV, tone='pop', dof=0, bloom=.2, label=('EMMA, 15', 6.55),
                puffs=[((EMMA[0], .1, EMMA[2]), st_e + .25, 1.)] + [((x * 1.5, .1, z), 6.75 + ri * .16 + .2, .8) for ri, (z, _) in enumerate(ROWS[2:5]) for x in (-3, 0, 3)])
finish(8.6)
if __name__ == '__main__': run(sys.argv[1], sys.argv[2:])
