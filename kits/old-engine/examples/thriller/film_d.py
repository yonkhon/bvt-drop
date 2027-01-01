"""Dark-thriller look reference (4 Dec 2026): night street, lamp posts, lit windows, fog, a figure under the far lamp,
framing helpers (cam_on / cam_two), NIGHT_EXT preset with lightning, flicker, punch + shake scare, clue card, vote card, glitch sting.
No voice: python3 film_d.py lint | sheet | still s3:0.8 | render s1,s2   (story.captions is switched off below because there are no words)"""
import sys, os, math, numpy as np, cv2
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from story import *
from kit6 import *
import story
story.captions = lambda fr, T_: None
JX = -6.2                                   # footpath outside Jake's lilac house (house front x=-10.9, fence x=-7.7, road x>-4.5)
LAMPS = [(-7.3, 0, -18.), (-7.3, 0, -3.), (-7.3, 0, 12.)]
FIG = (-6.0, 0, 13.2)
def street(T_, fl=1.):
    b = B(); L = []
    for p in LAMPS: L.append(lamp_post(b, p))
    for z in (-13.6, -11.0): lit_window(b, (-10.86, 2.0, z), (1.0, 1.3), 'x')
    for z in (-1.2, 1.4): lit_window(b, (-10.86, 2.0, z), (1.0, 1.3), 'x', col=(.55, .7, 1.0))
    L.append(((-9.6, 2.0, -12.3), 5., (1.2, .85, .5)))
    return b, L
def figure(b, p, T_, eyes=1.):
    """tall thin figure with glowing eyes"""
    x, y, z = p; c = '#0B0C10'
    b.add((x, y + 1.6, z), (.42, 1.5, .26), c); b.add((x, y + .5, z - .0), (.36, 1.0, .24), c)
    for s in (-1, 1): b.add((x + s * .3, y + 1.25, z), (.12, 1.7, .12), c)
    b.add((x, y + 2.62, z), (.46, .56, .42), c, mesh=SPH)
    for s in (-1, 1): b.add((x + s * .1, y + 2.66, z - .2), (.07, .045, .03), (1., .95, .85), mesh=SPH, emis=eyes, fog=.05)
def env_(L, T_):
    e = dict(NIGHT_EXT, lights=L, shc=(-6.5, 0, -10.))
    if T_ >= 6.0 and T_ < 8.0: e = dict(e, amb=NIGHT_EXT['amb'] * lightning(T_, 6.5), sun=tuple(v * lightning(T_, 6.5) for v in NIGHT_EXT['sun']))
    return e
PJ = lambda T_: (JX + .35, 0.16, -14.2 + T_ * .55); PE = lambda T_: (JX - .45, 0.16, -14.0 + T_ * .55)
FACE = 0.0   # walking towards +z
def kids(b, T_, ej='worried', ee='neutral', lj=0., le=0.):
    w = T_ * 7.5
    char(b, PJ(T_), FACE + .1, 'me', walk=w, expr=ej, eyes=lj, head=bob(T_, 0), blink=blink(T_, 1))
    char(b, PE(T_), FACE - .1, 'sis', walk=w + 1.5, expr=ee, eyes=le, head=bob(T_, 1), blink=blink(T_, 3))

@shot('s1', 0.)
def s1(T_, u, d):
    b, L = street(T_); kids(b, T_); figure(b, FIG, T_)
    cam = dict(eye=(-1.6 + u * .1, 4.6, -26.0 + u * .4), tgt=(-6.0, 1.2, -10.0), fov=48)
    return dict(dyn=b, cam=cam, env=env_(L, T_), tone='thrill', title=('THE LAST\nLAMP', .15, 2.0, 400), dof=.3)
@shot('s2', 2.2)
def s2(T_, u, d):
    b, L = street(T_); kids(b, T_, 'worried', 'smile'); figure(b, FIG, T_)
    cam = cam_two(PJ(T_), PE(T_), 'medium', side=180)
    return dict(dyn=b, cam=cam, env=env_(L, T_), tone='thrill', label=('JAKE & EMMA', .1))
@shot('s3', 4.2)
def s3(T_, u, d):
    b, L = street(T_); kids(b, T_, 'worried', 'neutral', lj=.8 * ease(u / .6)); figure(b, FIG, T_)
    p = PJ(T_); cam = cam_on(p, FACE + .1, 'close', side=-25)
    return dict(dyn=b, cam=cam, env=env_(L, T_), tone='thrill', flicker=(4.6, 6.0, .5))
@shot('s4', 6.0)
def s4(T_, u, d):
    b, L = street(T_); kids(b, T_); figure(b, FIG, T_)
    p = PJ(T_); eye = (p[0] - .25, 1.75, p[2] + .3); cam = dict(eye=eye, tgt=(FIG[0], 2.1, FIG[2]), fov=17 - u * 2.5)
    return dict(dyn=b, cam=cam, env=env_(L, T_), tone='cold', dof=.2)
@shot('s5', 8.0)
def s5(T_, u, d):
    b, L = street(T_); kids(b, T_, 'shock', 'shock'); figure(b, FIG, T_)
    cam = cam_on(PE(T_), FACE - .1, 'low', side=-30)
    return dict(dyn=b, cam=cam, env=env_(L, T_), tone='thrill', punch=(8.15, 1.18, (540, 820)), shake=(8.15, .4, 16), clue=('The lamp only\ngoes out when\nit moves closer', 8.6, 9.6, 1))
@shot('s6', 9.6)
def s6(T_, u, d):
    b, L = street(T_); kids(b, T_, 'shock', 'angry'); figure(b, (FIG[0], 0, FIG[2] - u * 5), T_)
    cam = cam_two(PJ(T_), PE(T_), 'close', side=180, fov=42)
    return dict(dyn=b, cam=cam, env=env_(L, T_), tone='thrill', bubbles=[('RUN. NOW.', .1, 1.5, (PE(T_)[0], 2.15, PE(T_)[2]), 'l')])
@shot('s7', 11.2)
def s7(T_, u, d):
    b, L = street(T_); kids(b, 11.2, 'worried', 'worried')
    cam = cam_two(PJ(11.2), PE(11.2), 'medium', side=180)
    return dict(dyn=b, cam=cam, env=env_(L, T_), tone='thrill', vote=('WOULD YOU\nKEEP WALKING?', .15), glitch=(13.0, .3))
finish(13.6)
if __name__ == '__main__': run(sys.argv[1], sys.argv[2:])
