"""cover background (Part 2): the white masked king on the seventh throne raising his gloved hand, threads of light from the kneeling city rising into him"""
import sys, math, cv2
import film_2 as F
import story
from story import B, char
from props_two import *
story.captions = lambda fr, T_: None
def cov(T_, u, d):
    b = B(); F.day_top(b, T_, 1.1); K.king(b, KP, 0., T_, hand=1., glow=2., chest=.6); F.sparkles(b, (KP[0], KP[1] + 1.5, KP[2]), T_, 12, 1.3)
    for i, x in enumerate(()):          # a row kneeling on the top step, backs to us
        p = (x * 1.1, TOP, -39.6 - (i >= 4) * 1.4); kneeler(b, p, LOOKS_X[i * 3 % len(LOOKS_X)], T_, i, arms_up=1.)
        h = hand_pt(p); beam(b, h, KCH, .045, GOLDL, 1.0)
    for i in range(7):
        a = i * .9; p = (KP[0] + math.cos(a) * 9, TOP - 6, KP[2] + 16 + math.sin(a) * 3); beam(b, p, KCH, .04, GOLDL, .9)
    cam = dict(eye=(1.2, TOP + 2.2, -37.6), tgt=(0, TOP + 2.75, -44.6), fov=44)
    return dict(dyn=b, cam=cam, env=F.ED(), dof=0, bloom=.2, tone='pop', nocap=True)
story.FN['cov'] = cov
e = story.engine(); fr = story.frame(e, dict(name='cov', t0=0., t1=1.), .5, 0)
cv2.imwrite('bg.jpg', cv2.cvtColor(fr, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 95]); e.close()
