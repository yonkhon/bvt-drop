"""EFFECTS: every function returns things to draw; u = seconds since the shot began, u0 = when it starts.  Give positions as (x, y, z) in the world."""
from geo import *
from people import clamp, ease, ramp, EZ
def hh(i, k=0.): x = math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - math.floor(x)
def noise(t, k=0., f=1.): return math.sin(t * 7.3 * f + k) * .5 + math.sin(t * 12.7 * f + k * 2.3) * .3 + math.sin(t * 23.1 * f + k * 3.1) * .2
def thing(g, M, a=1., glow=False, shadow=1): return (g, M, None, 0 if a < 1 or glow else shadow, a, 1 if glow else 0)          # any geometry half see-through (a) or glowing like light
def dust(p, u, u0=0., n=10, r=.35, sp=3., up=1.4, life=.7, seed=0, dirv=(0, 0, 0), g='puff'):
    o = []; v = (u - u0) / life
    if 0 <= v < 1:
        for i in range(n): a = i * 2.4 + seed; q = 1 - (1 - v) ** 2.4; d = np.array([math.cos(a), math.sin(a), 0]) * sp * (.5 + hh(i, seed)) * q * life + np.array(dirv) * q; s = r * (.5 + .7 * hh(i, seed + 2)) * min(1, v * 6) * (1 - v) ** .7; o.append((g, T(*(np.array(p, float) + d + (0, 0, up * hh(i, seed + 1) * q))) @ S(max(s, .001)), None, 0))
    return o
def debris(names, p, u, u0, n, vel=(0, 0, 4), spread=3., g=9.8, seed=0, floor=None, k=1.):
    """things that fly and fall: names = one geometry or a list; vel = their common speed; floor = height where they stay lying"""
    o = []; t = u - u0; names = [names] if isinstance(names, str) else names
    if t < 0: return o
    for i in range(n):
        v = np.array(vel, float) + spread * 2 * np.array([hh(i, seed) - .5, hh(i, seed + 1) - .5, (hh(i, seed + 2) - .2) * 1.1]); q = np.array(p, float) + v * t; q[2] -= .5 * g * t * t; sp = 9 * (hh(i, seed + 3) - .5)
        if floor is not None and q[2] < floor and v[2] - g * t < 0: tf = (v[2] + math.sqrt(max(0, v[2] ** 2 + 2 * g * (p[2] - floor)))) / g; q = np.array(p, float) + v * (tf + .12 * (1 - math.exp(-(t - tf) * 4))); q[2] = floor; sp = sp * tf / max(t, .01)
        o.append((names[i % len(names)], T(*q) @ RZ(sp * t + i) @ RX(sp * 1.3 * t + i * 2) @ S(k)))
    return o
def ring(p, u, u0=0., r=6., life=.45, h=.5):                                                              # a shock wave running over the ground
    v = (u - u0) / life; q = .3 + r * (1 - (1 - v) ** 2); return [thing('ring', T(*p) @ S(q, q, h), .75 * (1 - v), True)] if 0 <= v < 1 else []
def cracks(p, u, u0=0., r=3.5, n=9, seed=0, life=.18):                                                    # black cracks shooting over the floor from p
    v = EZ['out']((u - u0) / life); return [('crack', T(p[0], p[1], p[2] + .012) @ RZ(i * 6.283 / n + .5 * hh(i, seed)) @ S(max(.01, v) * r * (.5 + .7 * hh(i, seed + 1)), .7 + .6 * hh(i, 4), 1), None, 0) for i in range(n)] if u >= u0 else []
def sparks(p, T_, n=9, back=(0, 1, 0), seed=0, L=1.7):
    o = []
    for i in range(n): v = (T_ * 5 + hh(i, seed)) % 1; d = nrm(np.array(back, float) + .5 * np.array([hh(i, 5) - .5, 0, hh(i, 6) * 1.2])); q = np.array(p) + d * v * L - np.array([0, 0, 1.2 * v * v]); X = nrm(np.cross(d, (0, 0, 1))); o.append(('spark', basis(X, d, np.cross(X, d), q) @ S(1 - v), None, 0))
    return o
def streaks(C, T_, n=14, L=5., seed=0, sp=2.6, r=2.0):                                                     # thin air lines rushing along the y axis of the frame C
    o = []
    for i in range(n): a = 6.28 * hh(i, seed + 1); q = r + 1.6 * hh(i, seed + 2); o.append(('streak', C @ T(q * math.cos(a), -9 + 18 * ((T_ * sp + hh(i, seed)) % 1), 1.6 + q * .8 * math.sin(a)) @ S(1, L * (.4 + .6 * hh(i, 9)), 1), None, 0))
    return o
def burst(p, eye, u, u0=0., n=16, r=2.4, life=.22, seed=0):                                                # white hit lines round p, facing the camera at eye
    v = (u - u0) / life
    if not 0 <= v < 1: return []
    Z = nrm(np.array(eye, float) - np.array(p, float)); X = nrm(np.cross((0, 0, 1), Z)); B = basis(X, np.cross(Z, X), Z, p); return [('streak', B @ RZ(i * 6.283 / n + .3 * hh(i, seed)) @ T(0, r * (.35 + .65 * v) * (.8 + .4 * hh(i, 2)), 0) @ S(2.2, r * .5 * (1 - v), 1), None, 0) for i in range(n)]
def splash(p, u, u0=0., n=26, k=1., seed=0):
    t = u - u0
    if not 0 <= t < 1.1: return []
    return [('drop', T(p[0] + k * 4.4 * t * (hh(i, seed) - .5), p[1] + k * 4.4 * t * (hh(i, seed + 1) - .5), max(p[2] - .1, p[2] + k * (2.5 + 4 * hh(i, seed + 2)) * t - 4.9 * t * t)) @ S(k * (.5 + .8 * hh(i, 3))), None, 0) for i in range(n)] + ring(p, u, u0, 2.6 * k, .7, .1)
def weather(kind, c, T_, n=90, R=9., H=7., seed=0):
    """kind rain | snow | petal | leaf | confetti | firefly round the point c"""
    o = []; sp = dict(rain=13., snow=.9, petal=1.1, leaf=1.5, confetti=1.6, firefly=0.)[kind]
    for i in range(n):
        x, y = c[0] + R * 2 * (hh(i, seed) - .5), c[1] + R * 2 * (hh(i, seed + 1) - .5); z = c[2] - 1 + (H * hh(i, seed + 2) - T_ * sp) % H; w = 0 if kind == 'rain' else .5
        if kind == 'firefly': o.append(thing('orb', T(x + .6 * math.sin(T_ * .8 + i), y + .6 * math.cos(T_ * .7 + i * 2), c[2] + .3 + 2.2 * hh(i, 3) + .3 * math.sin(T_ + i)) @ S(.05), .35 + .6 * max(0, math.sin(T_ * 2.5 + i * 3)), True)); continue
        M = T(x + w * math.sin(T_ * 1.7 + i), y + w * math.cos(T_ * 1.3 + i * 2), z); o.append(('rain', M, None, 0) if kind == 'rain' else ('flake', M @ S(.6 + .8 * hh(i, 4)), None, 0) if kind == 'snow' else (kind + str(i % 3), M @ RX(T_ * 3 + i) @ RY(T_ * 2 + i * 2), None, 0))
    return o
def smoke(p, T_, n=9, r=.35, h=4., wind=(.5, 0), c='smoke'): return [thing(c, T(p[0] + wind[0] * h * v, p[1] + wind[1] * h * v, p[2] + h * v) @ S(r * (.4 + 1.5 * v)), .55 * (1 - v)) for v in [((T_ * .35 + i / n) % 1) for i in range(n)]]
def flame(p, T_, k=1., n=7): return [thing('flame%d' % (i % 3), T(p[0] + .06 * k * noise(T_ * 2, i), p[1] + .06 * k * noise(T_ * 2, i + 5), p[2] + .8 * k * v) @ S(.20 * k * (1 - v) ** .8 + .001), .9, True) for i, v in enumerate([((T_ * 1.8 + i / n) % 1) for i in range(n)])]
def beam(p, h=14., r=.8, a=.35, c='beam'): return [thing(c, T(*p) @ S(r, r, h), a, True)]                  # a column of light
def glow(p, r=.5, a=.5, c='orb'): return [thing(c, T(*p) @ S(r), a, True), thing(c, T(*p) @ S(r * 1.7), a * .35, True)]
def _ringm(): n = 48; V = [(math.cos(a) * r, math.sin(a) * r, z) for r, z in ((.80, 0), (1., .5), (1.06, 0)) for a in np.linspace(0, 2 * PI, n, endpoint=False)]; return V, [(0, 0, 1)] * len(V), [(0, 0)] * len(V), [q for k in range(2) for i in range(n) for q in ((k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n), (k * n + i, (k + 1) * n + (i + 1) % n, (k + 1) * n + i))]
def _star(): P = [(0, .05, 0)] + [((.26 if i % 2 == 0 else .11) * math.sin(i * PI / 5), 0, (.26 if i % 2 == 0 else .11) * math.cos(i * PI / 5)) for i in range(10)] + [(0, -.05, 0)]; return P, [(0, -1, 0)] * 12, [(0, 0)] * 12, [(0, 1 + i, 1 + (i + 1) % 10) for i in range(10)] + [(11, 1 + (i + 1) % 10, 1 + i) for i in range(10)]
def geos():
    """the little shapes the effects use"""
    I = np.eye(4); q = {}
    def B(n, *f): b = Buf(); [g(b) for g in f]; q[n] = b
    B('puff', lambda b: b.sph(1., I, '#EDE4D4', em=.12)); B('smoke', lambda b: b.sph(1., I, '#C9CDD6', em=.1)); B('soot', lambda b: b.sph(1., I, '#3A3A46')); B('streak', lambda b: b.box((.022, 1., .022), I, '#FFFFFF', em=.7)); B('spark', lambda b: b.box((.05, .22, .05), I, '#FFD24A', em=1.2)); B('plank', lambda b: b.box((.9, .16, .05), I, '#A8703E')); B('stone', lambda b: b.rbox((.42, .34, .30), I, '#A79C90', .08)); B('glass', lambda b: b.box((.22, .16, .02), I, '#CDEBF6', em=.3)); B('paper', lambda b: b.box((.21, .30, .004), I, '#FFFDF4', em=.15)); B('coin', lambda b: b.cyl(.13, .03, I, '#F2C24E', em=.2))
    B('ring', lambda b: b.raw(*_ringm(), I, '#FFFFFF')); B('crack', lambda b: b.raw([(0, -.05, 0), (.3, .05, 0), (.3, -.04, 0), (.62, .10, 0), (.62, .05, 0), (1, -.02, 0), (0, .05, 0)], [(0, 0, 1)] * 7, [(0, 0)] * 7, [(0, 2, 1), (0, 1, 6), (1, 2, 3), (2, 4, 3), (3, 4, 5)], I, '#1D1A22')); B('drop', lambda b: b.sph(.10, I, '#A8E0F2', em=.25)); B('rain', lambda b: b.box((.012, .012, .55), I, '#CFE4FF', em=.35)); B('flake', lambda b: b.sph(.035, I, '#FFFFFF', em=.5)); B('tear', lambda b: b.sph((.035, .02, .05), I, '#8FD2F6', em=.4)); B('star', lambda b: b.raw(*_star(), I, '#FFD24A', em=.6))
    for n, c in dict(orb='#FFD98A', orbb='#8AC8FF', orbr='#FF7A5A', orbg='#9CF0A8', orbw='#FFFFFF', flame0='#FF8A2A', flame1='#FFC24A', flame2='#FF5A2A').items(): B(n, lambda b, c=c: b.sph(1., I, c))
    for n, c in dict(beam='#FFE9B0', beamb='#8AC8FF').items(): B(n, lambda b, c=c: b.cyl(1., 1., T(0, 0, .5), c))
    for n, C in dict(petal=('#F7B6CF', '#FBD9E6', '#E98BB0'), leaf=('#E08A2E', '#C8542E', '#E8B84A'), confetti=('#E84A3E', '#F6C23E', '#3E8AC8')).items(): [B(f'{n}{i}', lambda b, c=c: b.box((.13, .09, .006), I, c, em=.15)) for i, c in enumerate(C)]
    B('heart', *[lambda b, sx=sx: b.sph((.13, .07, .13), T(sx * .09, 0, .06), '#F2486A', em=.25) for sx in (-1, 1)], lambda b: b.cone(.205, .30, T(0, 0, .02) @ RX(PI) @ S(1, .4, 1), '#F2486A', em=.25)); B('note', lambda b: b.sph((.11, .06, .08), I, '#22262E'), lambda b: b.box((.025, .03, .40), T(.09, 0, .2), '#22262E'), lambda b: b.box((.16, .03, .06), T(.16, 0, .38) @ RY(.4), '#22262E')); return q
