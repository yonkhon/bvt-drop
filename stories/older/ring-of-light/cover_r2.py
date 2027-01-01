import sys, cv2
import film_r2 as Fm, story
story.captions = lambda fr, T_: None
f0 = Fm.FN['s01']
def cov(T_, u, d):
    o = dict(f0(T_, u, d)); o.pop('title', None); o['bloom'] = .25
    e, t = o['cam']['eye'], o['cam']['tgt']; o['cam'] = dict(eye=(e[0] + .4, e[1] + .9, e[2] + 1.2), tgt=(t[0], t[1] + 1.6, t[2]), fov=58); return o
Fm.FN['s01'] = cov
s = [x for x in Fm.SH if x['name'] == 's01'][0]; e = story.engine()
fr = story.frame(e, s, 1.3, 0); cv2.imwrite('bg.jpg', cv2.cvtColor(fr, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 95]); e.close()
