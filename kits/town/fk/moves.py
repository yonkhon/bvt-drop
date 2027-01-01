"""MOVES: each one returns pose keys for Person.pose(..).  T_ = film time (loops), q = 0..1 (one action), w = step phase.  Mix them:  J.pose(F, **{**run(T_ * 13), 'face': 'yell'})
keys(u, (0, A), (.3, B, 'back'), (.6, C, 'snap')) = pose to pose, the third word is the ease INTO that pose: io lin out inn back snap elastic hold"""
from people import *
def _s(f, p=0.): return math.sin(f + p)
def keys(u, *K):
    cur = {}; full = []
    for t, d, *e in K: cur = {**cur, **d}; full.append((t, cur, e[0] if e else 'io'))
    if u <= full[0][0]: return dict(full[0][1])
    for (t0, a, _), (t1, b, e) in zip(full[:-1], full[1:]):
        if u < t1: k = EZ[e]((u - t0) / (t1 - t0)); return {q: (mix(a.get(q, STAND.get(q, b[q])), b[q], k) if q != 'face' else (b if u > t0 + .4 * (t1 - t0) else a).get('face', b[q])) for q in b}
    return dict(full[-1][1])
def walk(w, a=.55): s, c = _s(w), math.cos(w); return dict(rl=(a * s, .05, .12 + .9 * a * max(0, c)), ll=(-a * s, .05, .12 + .9 * a * max(0, -c)), z=.05 * a * abs(c), tw=.10 * a * s, ra=(-a * s, .10, .30, 0), la=(a * s, .10, .30, 0), hy=-.05 * a * s)
def run(w, a=1.): s, c = _s(w), math.cos(w); return dict(rl=(1.05 * a * s + .15, .05, .35 + 1.25 * a * max(0, c)), ll=(-1.05 * a * s + .15, .05, .35 + 1.25 * a * max(0, -c)), z=.16 * a * abs(c), tw=.22 * a * s, ln=.26 * a, ra=(-1.15 * a * s, .16, 1.35, 0), la=(1.15 * a * s, .16, 1.35, 0), hp=.10, sq=.97 + .05 * abs(c), hair=.18 * a)
def sprint(w): d = run(w, 1.15); return {**d, 'ln': .46, 'hair': .32}
def sneak(w): d = walk(w, .5); return {**d, 'cr': .16, 'ln': .34, 'ra': (.9, .1, 1.5, .6), 'la': (.9, .1, 1.5, .6), 'z': .03 * abs(math.cos(w))}
def idle(T_, seed=0, a=1.): return dict(cr=.008 + .008 * _s(T_ * 2.6, seed), sd=.025 * a * _s(T_ * .9, seed), hy=.06 * a * _s(T_ * .7, seed * 2), hr=.03 * a * _s(T_ * 1.1, seed), ra=(.08 + .03 * _s(T_ * 1.3, seed), .10, .22, 0), la=(.08 + .03 * _s(T_ * 1.2, seed + 1), .10, .22, 0))
def talk(T_, a=1., seed=0): b = T_ * 5.2 + seed; return dict(ra=(.65 + .30 * a * _s(b), .16 + .12 * a * _s(b * .7), 1.0 + .35 * a * _s(b * 1.3), .2), la=(.35 + .25 * a * _s(b * .8, 1), .14, .8 + .3 * a * _s(b, 2), .1), hp=.05 * a * _s(b * 1.6), hy=.10 * a * _s(b * .5), sd=.03 * a * _s(b * .6), ln=.05 + .04 * a * _s(b))
def panic(T_, a=1.): return dict(ra=(2.3 + .5 * a * _s(T_ * 21), .55 + .25 * _s(T_ * 17), .5 + .4 * _s(T_ * 25), 0), la=(2.3 + .5 * a * _s(T_ * 23, 2), .55 + .25 * _s(T_ * 19, 1), .5 + .4 * _s(T_ * 27, 1), 0), hy=.16 * _s(T_ * 13), hr=.08 * _s(T_ * 17), ln=.05 * _s(T_ * 15), hair=.10 * _s(T_ * 26))
def cheer(T_, a=1., seed=0): h = abs(_s(T_ * 7, seed)); return dict(ra=(2.75, .35 + .1 * _s(T_ * 14), .2, 0), la=(2.75, .35 + .1 * _s(T_ * 14, 1), .2, 0), z=.35 * a * h, sq=.92 + .16 * h, rl=(.15 - .3 * h, .08, .5 * h), ll=(.1 - .2 * h, .08, .6 * h), hp=.15)
def clapping(T_, seed=0): h = abs(_s(T_ * 9, seed)); return dict(ra=(1.05, -.34 - .10 * h, 1.0, 0), la=(1.05, -.34 - .10 * h, 1.0, 0), z=.03 * h, hp=.05)
def laugh(T_, a=1., seed=0): h = abs(_s(T_ * 11, seed)); return dict(ln=.28 + .12 * a * h, hp=.25 * h, ra=(.7, -.45, 1.5, 0), la=(.7, -.45, 1.5, 0), cr=.03 * h, sq=1 - .05 * h, sd=.04 * _s(T_ * 5))
def cry(T_, a=1.): h = max(0, _s(T_ * 6.5)); return dict(ln=.30 + .05 * h, hp=-.42 - .06 * h, ra=(1.55, -.30, 1.95, 0), la=(1.55, -.30, 1.95, 0), cr=.05 + .02 * a * h, tw=.03 * _s(T_ * 13) * a)
def shiver(T_): return dict(ra=(.72, -.66, 1.50, 0), la=(.62, -.66, 1.50, 0), ln=.16, tw=.03 * _s(T_ * 38), hr=.03 * _s(T_ * 41), cr=.04)
def dance(T_, a=1.): b = T_ * 6.8; return dict(z=.10 * a * abs(_s(b)), tw=.35 * a * _s(b), sd=.10 * a * _s(b), hr=.12 * _s(b), ra=(1.5 + .9 * a * _s(b), .4, .9, 0), la=(1.5 - .9 * a * _s(b), .4, .9, 0), rl=(.35 * a * max(0, _s(b)), .15, .5 * max(0, _s(b))), ll=(.35 * a * max(0, -_s(b)), .15, .5 * max(0, -_s(b))), sq=1 + .05 * _s(b * 2))
def wave(T_, k='r'): return {k + 'a': (2.75, .30 + .28 * _s(T_ * 12), .35, 0), 'hr': .07 * _s(T_ * 6)}
def look_around(T_): return dict(hy=.9 * _s(T_ * 2.2), tw=.25 * _s(T_ * 2.2, -.4), hp=.05)
def pant(T_): h = _s(T_ * 9); return dict(ln=.55 + .05 * h, ra=(1.0, .05, .15, 0), la=(1.0, .05, .15, 0), rl=(.35, .16, .55), ll=(.35, .16, .55), cr=.14 + .02 * h, hp=.25 + .06 * h)
def jump(q, h=1.4):
    """down, up, stretch, land: q 0..1; add x / y yourself"""
    a = ramp(q, 0, .18); f = ramp(q, .18, .82); l = ramp(q, .82, 1.); w = math.sin(PI * f); d = math.sin(PI * a) if a < 1 else 0; e = math.sin(PI * l)
    return dict(z=h * 4 * f * (1 - f), cr=.22 * d + .20 * e, sq=1 - .16 * d - .18 * e + (.14 * (1 - 2 * f) if 0 < f < 1 else 0), ra=(-.7 * d + 2.5 * w, .3, .3, 0), la=(-.7 * d + 2.5 * w, .3, .3, 0), rl=(.6 * d + .7 * w, .1, 1.2 * d + 1.0 * w + 1.0 * e), ll=(.6 * d + .3 * w, .1, 1.2 * d + .7 * w + 1.0 * e), hair=-.4 * (2 * f - 1) if 0 < f < 1 else 0.)
def falling(T_): return dict(ra=(2.9 + .2 * _s(T_ * 19), .5, .2, 0), la=(2.9 + .2 * _s(T_ * 23), .5, .2, 0), rl=(.8 + .4 * _s(T_ * 15), .25, .8), ll=(.5 - .4 * _s(T_ * 15), .25, .8), hair=-.5, hy=.2 * _s(T_ * 9))
def trip(q): return keys(q, (0, dict(ln=.1)), (.3, dict(ln=.8, flip=.25, ra=(1.9, .5, .3, 0), la=(1.9, .5, .3, 0), rl=(-.8, .1, .9)), 'out'), (.6, dict(flip=1.45, z=-.55, ln=.1, ra=(2.9, .4, .1, 0), la=(2.9, .4, .1, 0), rl=(-.1, .2, .9), ll=(-.1, .2, .7), sq=.86), 'inn'), (.75, dict(sq=1.04, z=-.50), 'out'), (1, dict(sq=1., z=-.55, rl=(0, .2, .1), ll=(0, .2, .1))))
def getup(q): return keys(q, (0, dict(flip=1.45, z=-.55, ra=(2.4, .3, .8, 0), la=(2.4, .3, .8, 0))), (.45, dict(flip=.6, z=-.35, ra=(1.6, .2, .4, 0), la=(1.6, .2, .4, 0), rl=(1.2, .1, 1.6), ll=(.4, .1, 1.4))), (1, dict(flip=0., z=0., ra=(.1, .1, .2, 0), la=(.1, .1, .2, 0), rl=(0, .06, .05), ll=(0, .06, .05)), 'back'))
def punch(q, k='r'): o = 'l' if k == 'r' else 'r'; g = 1 if k == 'r' else -1; return keys(q, (0, {k + 'a': (.6, .1, 1.9, 0), o + 'a': (1.0, .1, 1.7, 0), 'tw': 0., 'ln': .1}), (.35, {k + 'a': (-.6, .2, 1.9, 0), 'tw': .55 * g, 'ln': -.05, 'cr': .08}, 'out'), (.55, {k + 'a': (1.6, -.05, .0, 0), 'tw': -.65 * g, 'ln': .42, 'cr': .10, 'sq': 1.08}, 'snap'), (.8, {'sq': 1.}), (1, {k + 'a': (.6, .1, 1.6, 0), 'tw': 0., 'ln': .1, 'cr': 0.}))
def push_(q): return keys(q, (0, dict(ra=(.9, .1, 1.7, 0), la=(.9, .1, 1.7, 0), ln=-.05)), (.4, dict(ra=(.5, .1, 2.0, 0), la=(.5, .1, 2.0, 0), ln=-.18, cr=.06), 'out'), (.6, dict(ra=(1.55, .05, .05, .4), la=(1.55, .05, .05, .4), ln=.40, cr=.08), 'snap'), (1, dict(ln=.25)))
def throw(q, k='r'): g = 1 if k == 'r' else -1; return keys(q, (0, {k + 'a': (.8, .1, 1.2, 0), 'tw': 0.}), (.4, {k + 'a': (-1.9, .3, 1.3, 0), 'tw': .5 * g, 'ln': -.22}, 'out'), (.6, {k + 'a': (1.9, .05, .1, .3), 'tw': -.45 * g, 'ln': .35}, 'snap'), (1, {k + 'a': (.7, .1, .3, 0), 'tw': -.2 * g, 'ln': .15}))
def kick(q): return keys(q, (0, dict(rl=(0, .05, .1))), (.35, dict(rl=(-.8, .05, 1.2), ln=.12), 'out'), (.55, dict(rl=(1.5, .05, .1), ln=-.25, ra=(-.5, .5, .3, 0), la=(1.1, .4, .3, 0)), 'snap'), (1, dict(rl=(0, .05, .1), ln=.02)))
def shrug(q): h = math.sin(PI * clamp(q)); return dict(ra=(.55 * h, .45 * h + .1, 1.25 * h, -.5 * h), la=(.55 * h, .45 * h + .1, 1.25 * h, -.5 * h), hr=.16 * h, cr=-.02 * h, hp=.05 * h)
def facepalm(q): return keys(q, (0, dict(ra=(.1, .1, .2, 0))), (.5, dict(ra=(1.74, -.9, .4, 0), hp=-.32, ln=.12), 'snap'), (1, dict(hp=-.38)))
def think(T_): return dict(ra=(.93, -1.27, 1.33, 0), la=(.55, -.55, 1.45, 0), hr=.12 + .03 * _s(T_ * 1.4), hp=.08, sd=.03)
def point(k='r', up=0.): return {k + 'a': (1.55 + up, .06, .02, 0), 'ln': .08}
def hug(): return dict(ra=(1.35, -.42, .75, 0), la=(1.25, -.42, .75, 0), ln=.14, hp=-.10, hr=.12)
def hold2(up=0.): return dict(ra=(1.15 + up, -.12, .55, 0), la=(1.15 + up, -.12, .55, 0))                 # both hands in front: a tray, a box, a present
def reach(up=.6): return dict(ra=(1.6 + up, .10, .05, 0), la=(1.6 + up, .10, .05, 0), ln=.25, hp=.2, sq=1.04)
SIT = dict(z=-.06, rl=(1.48, .06, 1.45), ll=(1.48, .06, 1.45), ln=.10)                                     # on a seat .50 m high, feet on the floor
FLOOR = dict(z=-.56, rl=(1.50, .10, .15), ll=(1.50, .10, .15), ln=-.05)                                   # legs straight on the ground
KNEEL = dict(z=-.40, rl=(.15, .08, 1.65), ll=(.15, .08, 1.65), ln=.12)
CURL = dict(z=-.52, rl=(1.95, .04, 1.9), ll=(1.95, .04, 1.9), ln=.55, ra=(1.35, -.25, .9, 0), la=(1.35, -.25, .9, 0), hp=-.45)   # arms round the knees
LIE = dict(flip=-1.45, z=-.62, ra=(.1, .15, .1, 0), la=(.1, .15, .1, 0))                                    # on the back
def ride(T_): return dict(SIT, ra=(1.1 + .05 * _s(T_ * 20), .05, .2, 0), la=(1.1 + .05 * _s(T_ * 22), .05, .2, 0), hair=.2 + .06 * _s(T_ * 25))
def tk(T_, a, b, base='soft', op='talk'): return op if a <= T_ <= b and int((T_ - a) * 9) % 2 == 0 else base   # a mouth that talks between a and b
def blink(T_, seed=0, face='calm'): return 'sleep' if (T_ * .31 + seed * .37) % 1 < .035 and face in ('calm', 'soft', 'sad', 'smile') else face
