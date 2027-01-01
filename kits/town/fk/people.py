"""THE CAST (no Blender needed).  J = Jake is always here.  A new character in one line:
  MIA = person('mia', '#5DB6A0', '#3A4A66', hair='bob', hcol='#7A3E2A', skin='#EFC09A')        its face needs an entry in cfg.WHO, then python3 faces.py
top = colour or (colour, stripe colour, stripes per metre); pants; dress=(colour, length .34-.60, width .48-.60); short_sleeves=True; size (child .72, tall 1.1); hair: classic short messy bob long long2 bun pony pig beanie cap_hat None
wear(av, joint, Buf, name) sticks one more asset on a joint: head tor hips ua_r la_r ha_r (.. _l) ul_r ll_r (.. _l); put_on(av, name, False) takes it off again."""
import os, numpy as np, math
from geo import *
HERE = os.path.dirname(os.path.abspath(__file__)); PEOPLE = []; J_ = ('tor', 'head', 'ua_r', 'la_r', 'ha_r', 'ua_l', 'la_l', 'ha_l', 'ul_r', 'll_r', 'ul_l', 'll_l')
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def ramp(x, a, b): return clamp((x - a) / (b - a))
EZ = dict(io=ease, lin=clamp, out=lambda x: 1 - (1 - clamp(x)) ** 3, inn=lambda x: clamp(x) ** 3, back=lambda x: 1 + 2.7 * (clamp(x) - 1) ** 3 + 1.7 * (clamp(x) - 1) ** 2, snap=lambda x: 1 - (1 - clamp(x)) ** 5, elastic=lambda x: 1 - math.cos(clamp(x) * 14) * math.exp(-clamp(x) * 5.5), hold=lambda x: 0. if x < 1 else 1.)
def mix(a, b, k): return tuple(p + (q - p) * k for p, q in zip(a, b)) if isinstance(a, tuple) else (a if k < .5 else b) if isinstance(a, str) else a + (b - a) * k
STAND = dict(ra=(.08, .10, .20, 0), la=(.08, .10, .20, 0), rl=(-.04, .06, .05), ll=(.06, .06, .05), cr=.0, ln=.02, tw=0., sd=0., hy=0., hp=0., hr=0., roll=0., flip=0., x=0., y=0., z=0., yaw=0., face='calm', size=1., sq=1., hair=0., hl=0.)
_HV = {}
def _hair(n):
    if n not in _HV: z = np.load(f'{HERE}/hair_{n}.npz'); v = z['v']; _HV[n] = (np.stack([v[:, 0], -v[:, 2], v[:, 1]], 1), z['f'])
    return _HV[n]
class Person:
    def __init__(s, who, top, pants, hair, hcol, skin, shoe, size, sleeve=None, skirt=None):
        PEOPLE.append(s); s.who = who; s.fc = who; s.size = size; s.extra = []; s.on = {}; s.f = 'calm'; s.M = {}; I = np.eye(4)
        def cl(c, z0, off):                                                              # clothes: plain or striped (stripes run on through the joints)
            if isinstance(c, str): return dict(col=c)
            return dict(col=c[0], pt=(1, c[2], off - z0 * c[2], c[3] if len(c) > 3 else .56), c2=c[1])
        B = {k: Buf() for k in J_ + ('hair', 'face')}; box = lambda k, sz, z, r, y=0., **c: B[k].rbox(sz, T(0, y, z), c.pop('col'), r, **c); sl = sleeve or top
        box('tor', (.74, .38, .74), .37, .07, **cl(top, .37, 0.)); B['head'].rev([(.001, .01), (.175, .01), (.215, .03), (.238, .06), (.245, .09), (.245, .39), (.238, .42), (.215, .45), (.175, .47), (.001, .47)], I, skin, n=36); B['head'].cyl(.11, .1, T(0, 0, 0), skin)
        if hair: V, F = _hair(hair); B['hair'].mesh(V, F, I, hcol, low=.28)
        if hair == 'long': B['hair'].rbox((.58, .17, .76), T(0, .275, .09), hcol, .08)
        n = 24; V, U = [], []
        for j in range(2):
            for i in range(n + 1): a = (i / n * 2 - 1) * .86; V.append((.2475 * math.sin(a), -.2475 * math.cos(a), .03 + .42 * j)); U.append((i / n, j))
        B['face'].raw(V, [(v[0] * 4, v[1] * 4, 0) for v in V], U, [q for i in range(n) for q in ((i, i + 1, n + 2 + i), (i, n + 2 + i, n + 1 + i))], I, '#FFFFFF')
        s.skirt = Buf().rev([(.30, .10), (.37, .10), (.40, .02), (skirt[2] - .02, -skirt[1]), (skirt[2], -skirt[1] - .02), (skirt[2] - .03, -skirt[1] - .03), (.30, -.05)], T(0, 0, .06), skirt[0], n=28, low=.2) if skirt else None
        for k in 'rl':
            box('ua_' + k, (.34, .34, .44), -.13, .08, **cl(sl, -.13, .2)); c = cl(sl, -.34, .1); B['ua_' + k].sph(.155, T(0, 0, -.34), c.pop('col'), **c); box('la_' + k, (.32, .32, .34), -.13, .08, **cl(sl, -.13, .35)); box('ha_' + k, (.31, .31, .2), -.06, .08, col=skin)
            box('ul_' + k, (.355, .36, .42), -.17, .07, col=pants); B['ul_' + k].sph(.165, T(0, 0, -.36), pants); box('ll_' + k, (.345, .35, .32), -.13, .07, col=pants); box('ll_' + k, (.36, .44, .15), -.285, .05, y=-.04, col=shoe); box('ll_' + k, (.38, .47, .06), -.352, .02, y=-.04, col='#F2F0EA')
        s.B = B
    def load(s, E): [E.geo(f'{s.who}.{k}', b) for k, b in s.B.items() if b.V]; s.skirt and E.geo(s.who + '.skirt', s.skirt); [E.geo(n, b) for n, j, b in s.extra]
    def pose(s, F=None, **k):
        """F = the frame (4x4) it stands in (street(s), a boat, a bed ..); keys of STAND: x y z yaw | cr crouch ln lean tw twist sd sway | hy hp hr head turn, up, tilt | ra la = (forward, out, elbow, wrist) | rl ll = (forward, out, knee) | flip roll whole body | face | sq squash < 1 < stretch | hair how far it flies back"""
        p = {**STAND, **k}; s.p = p; s.f = p['face']; q = p['sq']; R = (F if F is not None else np.eye(4)) @ T(p['x'], p['y'], p['z']) @ RZ(p['yaw']) @ S(s.size * p['size']) @ T(0, 0, .9) @ RX(p['flip']) @ RY(p['roll']) @ T(0, 0, -.9) @ S(q ** -.5, q ** -.5, q); M = s.M; M['root'] = R
        M['hips'] = R @ T(0, 0, .74 - p['cr']) @ RX(p['hl']); M['tor'] = M['hips'] @ RZ(p['tw']) @ RX(p['ln']) @ RY(p['sd']); M['head'] = M['tor'] @ T(0, 0, .74) @ RZ(p['hy']) @ RX(-p['hp']) @ RY(p['hr']); M['hair'] = M['head'] @ T(0, .06, .42) @ RX(-p['hair']) @ T(0, -.06, -.42); M['face'] = M['head']
        for c, sg in (('r', 1), ('l', -1)):
            f, a, e, w = (tuple(p[c + 'a']) + (0,))[:4]; M['ua_' + c] = M['tor'] @ T(-sg * .555, 0, .62) @ RX(-f) @ RY(sg * a); M['la_' + c] = M['ua_' + c] @ T(0, 0, -.34) @ RX(-e); M['ha_' + c] = M['la_' + c] @ T(0, 0, -.32) @ RX(-w); f, a, kn = p[c + 'l']; M['ul_' + c] = M['hips'] @ T(-sg * .19, 0, 0) @ RX(-f) @ RY(sg * a); M['ll_' + c] = M['ul_' + c] @ T(0, 0, -.36) @ RX(kn)
        return s
    def arm(s, k, f, a, e, w=0.):
        sg = 1 if k == 'r' else -1; M = s.M; M['ua_' + k] = M['tor'] @ T(-sg * .555, 0, .62) @ RX(-f) @ RY(sg * a); M['la_' + k] = M['ua_' + k] @ T(0, 0, -.34) @ RX(-e); M['ha_' + k] = M['la_' + k] @ T(0, 0, -.32) @ RX(-w); return s
    def grab(s, k, p, bend=.9, w=0.):
        """after pose(): the hand 'r' or 'l' goes exactly to the world point p (or as near as the arm reaches).  Two hands on one thing: grab('r', ..) and grab('l', ..)"""
        p = np.array(p, float); lo, hi = np.array([-1.2, -1.5, 0.]), np.array([3.1, 1.3, 2.4]); F = lambda x: s.arm(k, *x, w).at('ha_' + k, 0, 0, -.16) - p; best = (9e9, None)
        for x in ((1.2, -.2, bend), (1.9, -.3, 1.7), (.4, -.6, 1.4)):
            x = np.array(x, float)
            for _ in range(12):
                r = F(x); G = np.stack([(F(x + d) - r) / 1e-3 for d in np.eye(3) * 1e-3], 1); x = np.clip(x - np.clip(np.linalg.solve(G.T @ G + 2e-3 * np.eye(3), G.T @ r), -.5, .5), lo, hi)
            e = np.linalg.norm(F(x)); best = (e, x) if e < best[0] - .02 else best
            if best[0] < .03: break
        x = best[1]
        s.arm(k, *x, w); s.ang = tuple(round(float(v), 2) for v in x); return s
    def draw(s):
        o = [(f'{s.who}.{k}', s.M[k], f'{s.fc}_{s.f}') if k == 'face' else (f'{s.who}.{k}', s.M[k]) for k, b in s.B.items() if b.V]; s.skirt and o.append((s.who + '.skirt', s.M['hips'])); return o + [(n, s.M[j]) for n, j, b in s.extra if s.on.get(n, True)]
    def at(s, j='head', *o): return (s.M[j] @ np.array([*(o or (0, 0, .24)), 1.]))[:3]
    def hand(s, k='r', *o): return s.at('ha_' + k, *(o or (0, 0, -.10)))
    @property
    def pos(s): return s.M['root'][:3, 3]
def person(who, top, pants=None, hair='short', hcol='#5A3622', skin='#EFBE96', shoe='#F2F2F2', dress=None, short_sleeves=False, size=1.): return Person(who, top, pants or (skin if dress else '#3A4A6E'), hair, hcol, skin, shoe, size, sleeve=skin if short_sleeves else top, skirt=dress)
def wear(av, joint, buf, name): av.extra.append((f'{av.who}+{name}', joint, buf)); av.on[f'{av.who}+{name}'] = True
def put_on(av, name, on=True): av.on[f'{av.who}+{name}'] = on
def draw(*A): return [q for a in A for q in a.draw()]
J = person('jake', ('#EDE6D6', '#23283C', 4.6, .56), '#27407C', 'classic', '#5A3622', '#EDB98A', '#2E3448')
_CL = ['#E8694A', '#F0D060', '#8CC56A', '#5DB6C9', '#EE8FA4', '#F6F1E4', '#9A6BB0', '#D9743C', '#3E8AC8', '#6FAE9E']; _PA = ['#3A4A66', '#5B4A3A', '#2E4A7A', '#7A5236', '#4B5563']; _SK = ['#F2C8A4', '#E8B08A', '#C98E62', '#96603E', '#7A4A34', '#EFC09A']; _HC = ['#2A1E1A', '#5A3622', '#D9A24A', '#8A4A2A', '#C9BEAE', '#3A2A22']; _HR = ['short', 'messy', 'bob', 'pony', 'bun', 'beanie', 'cap_hat', 'long2', 'pig']
def crowd(n, seed=1):
    """n townspeople, all different (their faces crowd1..crowd4 are always drawn by faces.py)"""
    r = np.random.default_rng(seed); out = []
    for i in range(n): d = r.uniform() < .35; c = _CL[int(r.integers(10))]; a = person('cr%d_%d' % (seed, i), c, None if d else _PA[int(r.integers(5))], _HR[int(r.integers(9))], _HC[int(r.integers(6))], _SK[int(r.integers(6))], dress=(c, .5, .55) if d else None, size=float(r.uniform(.92, 1.06))); a.fc = 'crowd%d' % (i % 4 + 1); out.append(a)
    return out
