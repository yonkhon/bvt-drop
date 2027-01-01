import sys, os, math
sys.path.insert(0, '/home/claude/poptest/engine'); sys.path.insert(0, '/home/claude/six2')
from story import *
from kit6 import *
import story, king as K
from eng2 import T, Sc, SPH
story.captions = lambda fr, T_: None
def room():
    b = B()
    b.add((0, -.05, 0), (12, .1, 12), '#8A5A3A', pat='planks', col2='#5E3B24')
    b.add((0, 2, -3.2), (12, 4, .2), '#C9B79C', pat='brick', col2='#A08A6A')
    b.add((-4.2, 2, 0), (.2, 4, 12), '#C9B79C', pat='brick', col2='#A08A6A')
    b.add((1.6, 2.2, -3.08), (1.6, 1.4, .05), '#1C2A4A', emis=.35)              # moonlit window
    b.add((1.6, 2.2, -3.04), (.06, 1.4, .04), '#5A3A26'); b.add((1.6, 2.2, -3.04), (1.6, .06, .04), '#5A3A26')
    b.add((1.6, 1.45, -2.95), (1.9, .08, .3), '#5A3A26')
    b.add((-1.6, .4, -1.9), (.9, .8, .6), '#6A4128')                            # side table
    b.add((-1.6, .95, -1.9), (.12, .3, .12), '#3A2A1A', mesh=CYL); b.add((-1.6, 1.25, -1.9), (.5, .35, .5), '#FFD9A0', mesh=CYL, emis=.9)  # lamp
    for i in range(4): b.add((-3.4, .5 + i * .45, -2.6), (.9, .06, .5), '#6A4128')    # shelf
    for i in range(3): b.add((-3.6 + i * .25, .7, -2.6), (.15, .35, .3), ['#B8463A', '#3F6FB2', '#2F8F6A'][i])
    b.add((-3.3, 1.6, -3.08), (.6, .5, .04), '#E8D8B8'); b.add((-3.3, 1.6, -3.06), (.5, .4, .02), '#9A8A70')   # framed photo
    b.add((.2, .25, .2), (2.4, .05, 1.6), '#7A3A3A')                             # rug
    return b
story.STATIC = room
ENV = dict(NIGHT_INT, lights=[((-1.6, 1.3, -1.6), 5.5, (1.0, .72, .45)), ((1.6, 2.2, -2.6), 2.0, (.45, .55, 1.0))])
MUM = (-1.0, 0, -.5); EMMA = (-.25, 0, -1.7); JAKE = (1.05, 0, -.3)
def chair(b, p, yaw):
    b.add((p[0], .45, p[2]), (.7, .08, .7), '#6A4128'); 
    bx = p[0] - math.sin(yaw) * .32; bz = p[2] - math.cos(yaw) * .32
    b.add((bx, .9, bz), (.7 if abs(math.cos(yaw)) > .5 else .08, .9, .08 if abs(math.cos(yaw)) > .5 else .7), '#6A4128')
def tears(b, hd, t, amt=1.):
    for sx, ph in ((-1, 0.), (1, .5)):
        u = ((t * .8 + ph) % 1.)
        b.addM(hd @ T((sx * .12, .2 - u * .22, .245)) @ Sc((.045, .07, .03)), '#9FD8FF', mesh=SPH, emis=.8 * amt, fog=.1)
        b.addM(hd @ T((sx * .12, .19, .24)) @ Sc((.03, .12, .015)), '#BFE6FF', emis=.5 * amt, fog=.1)   # wet streak
def scene(t, reach=0.):
    b = B()
    chair(b, MUM, 1.2); chair(b, (JAKE[0], 0, JAKE[2]), -1.4)
    char(b, (MUM[0], .02, MUM[2]), 1.2, 'mom', sit=1., expr='sad', head=(.25, -.1, 0), arms={'l': (-1.2, .1), 'r': (-1.0, .2)}, blink=blink(t, 1))
    o = char(b, EMMA, .35 * reach, 'sis', expr='sad', head=(.2, -.25 + .15 * reach, .05 * math.sin(t * 6)),
             arms={'l': (-2.4 + .9 * reach, .35), 'r': (-2.4 + .4 * reach, -.1)} if reach < .5 else {'l': (-1.4, .1), 'r': (-.3, .3)}, lean=.06, blink=blink(t, 4))
    tears(b, o['head'], t)
    K.king(b, (JAKE[0], .5, JAKE[2]), -1.4, t, sit=1., hand=0.)
    return b
@shot('a', 0.)
def a(T_, u, d): return dict(dyn=scene(T_), cam=dict(eye=(.1, 1.75, 3.6), tgt=(0, 1.05, -1.0), fov=50), env=ENV, tone='thrill', dof=0, bloom=.2)
@shot('b', 1.)
def b_(T_, u, d): return dict(dyn=scene(T_), cam=dict(eye=(EMMA[0] + .35, 1.8, EMMA[2] + 2.3), tgt=(EMMA[0], 1.55, EMMA[2]), fov=40), env=ENV, tone='thrill', dof=0, bloom=.2)
@shot('c', 2.)
def c_(T_, u, d): return dict(dyn=scene(T_, reach=1.), cam=dict(eye=(EMMA[0] - .6, 1.6, EMMA[2] + 3.0), tgt=(EMMA[0] + .5, 1.25, EMMA[2] + .4), fov=46), env=ENV, tone='thrill', dof=0, bloom=.2, bubbles=[('Jake... please.', 2.0, 3.0, (EMMA[0] - .1, 2.25, EMMA[2]), 'l')], nocap=True)
finish(3.)
if __name__ == '__main__': run(sys.argv[1], sys.argv[2:])
