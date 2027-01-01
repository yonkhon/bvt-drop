"""cover background: one boy standing in the kneeling crowd under the six gods (no captions)"""
import sys, math, cv2
import film_6 as F
import story
from story import B, char
from props_six import *
story.captions = lambda fr, T_: None
def cov(T_, u, d):
    b = B(); gods_row(b, T_, yaw=F.gods_look_at(JAKE), eyes=2.6, core=1.3)
    eye = (JAKE[0] + .6, 5.6, JAKE[2] + 9.0)
    crowd(b, T_, skip=[JAKE], cull=(eye, 1.6))
    char(b, JAKE, math.pi, 'me', arms={'l': (-.25, .25), 'r': (-.25, .25)}, head=(0, .3, 0)); F.emma_kneel(b, T_, head=(.6, .2, 0))
    F.spot_on(b, JAKE, T_)
    cam = dict(eye=eye, tgt=(JAKE[0] - 2.4, 1.2, -30), fov=58)
    return F.P(dict(dyn=b, cam=cam, env=F.E((2, 0, -12))))
story.FN['cov'] = cov
e = story.engine(); fr = story.frame(e, dict(name='cov', t0=0., t1=1.), .5, 0)
cv2.imwrite('bg.jpg', cv2.cvtColor(fr, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 95]); e.close()
