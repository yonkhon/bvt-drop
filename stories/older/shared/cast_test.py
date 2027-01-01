import sys, math
sys.path.insert(0, '/home/claude/poptest/engine'); sys.path.insert(0, '/home/claude/adult')
from story import *
from kit6 import *
import story, adult as A
story.captions = lambda fr, T_: None
def street():
    b = B()
    b.add((0, -.05, 0), (16, .1, 10), '#8A8F99', pat='tiles', col2='#6A6F78')
    b.add((0, 2.5, -2.6), (16, 5, .2), '#9A5A44', pat='brick', col2='#6E3E2E')
    b.add((-1.2, 1.6, -2.48), (2.6, 1.8, .05), '#FFC98A', emis=.35)            # café window
    for x in (-2.5, .1): b.add((x, 1.6, -2.44), (.12, 2.0, .06), '#2A2A30')
    b.add((-1.2, .7, -2.44), (2.7, .1, .06), '#2A2A30'); b.add((-1.2, 2.55, -2.44), (2.7, .1, .06), '#2A2A30')
    b.add((-1.2, 2.95, -2.4), (2.4, .45, .08), '#20232C'); b.add((-1.2, 2.95, -2.35), (1.9, .22, .02), '#FF5C8A', emis=1.)   # neon sign
    for i in range(7): b.add((-3.6 + i * 1.1, 3.6, -2.2), (.12, .12, .12), '#FFE3A0', mesh=SPH, emis=1.)  # string lights
    b.add((2.6, 1.5, -2.44), (1.1, 2.6, .08), '#3A2A22'); b.add((2.95, 1.4, -2.38), (.06, .06, .06), '#E8C15A', mesh=SPH)  # door
    b.add((3.9, 1.8, -1.9), (.12, 3.6, .12), '#2A2A30', mesh=CYL); b.add((3.9, 3.7, -1.9), (.4, .3, .4), '#FFE6B0', mesh=CYL, emis=1.)  # lamp
    b.add((-4.2, .5, -1.9), (.7, 1., .7), '#5B6E4A', mesh=CYL); b.add((-4.2, 1.3, -1.9), (.9, .8, .9), '#3E7C49', mesh=SPH)
    b.add((1.5, .35, -2.1), (.6, .7, .5), '#6A4128'); b.add((1.5, .8, -2.1), (.4, .3, .4), '#C9B79C')
    return b
story.STATIC = street
ENV = dict(SUNNY, L=(.35, .7, .62), sun=(1.15, .98, .85), amb=.75, lights=[((-1.2, 1.8, -1.6), 5.0, (1.0, .75, .5)), ((3.9, 3.5, -1.5), 4.0, (1.0, .85, .6)), ((0, 3, 4), 3.0, (.7, .75, 1.0))])
def scene(t):
    b = B()
    A.person(b, (-1.2, 0, -.2), .3, 'emma', expr='neutral', arms={'l': (-.05, .04), 'r': (-.05, -.04)}, head=(.15, 0, 0), blink=blink(t, 2))
    A.person(b, (0, 0, .25), 0., 'jake', expr='smile', arms={'l': (0., .04), 'r': (0., -.04)}, blink=blink(t, 3))
    A.person(b, (1.2, 0, -.1), -.3, 'mira', expr='happy', arms={'l': (-.3, .05), 'r': (-.05, -.04)}, head=(-.2, .05, .06), blink=blink(t, 5))
    return b
@shot('a', 0.)
def a(T_, u, d): return dict(dyn=scene(T_), cam=dict(eye=(0, 1.8, 13.5), tgt=(0, 1.35, 0), fov=28), env=ENV, tone='eve', dof=0, bloom=.2)
finish(1.)
if __name__ == '__main__': run(sys.argv[1], sys.argv[2:])
