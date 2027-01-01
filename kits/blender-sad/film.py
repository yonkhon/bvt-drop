"""STARTER: three shots that show how a film is written.  Copy the folder, replace cfg.py and everything below the import."""
from stage import *
# ---- the cast (Jake = J is already there; every name needs a face in cfg.WHO)
HA = person('hana', '#8CC6F2', hair='long', hcol='#4A2A1C', dress=('#8CC6F2', .44, .58), short_sleeves=True, shoe='#FFFFFF')
# ---- the shots: T = film time, u = seconds into the shot, d = its length.  Return what post.py adds (day, petal, leaf, snow, rain, fly, glow, warm, cold, title, count ..)
@shot('a1', 0.)
def a1(T, u, d):                                    # the park: two people, two coffees
    park('spring'); st(J, -.74, -1.25, .92, **W2, cr=.01 + br(T), face='soft'); cup('cupa', J, 'l'); cup('cupb', J, 'r'); t = ease(ramp(u, .0, .4)); st(HA, .72, -1.15, mix(1.2, -.80, t), hy=-.1, cr=.01 + br(T + 1), face='soft')
    icons(headp(J, HA, up=.95), [1, 1, 0, 0], [pop(u, .1 * i) for i in range(4)], 1., .30); pcam((0, -6.2 + .2 * u, 1.72), (0, 0, 1.90), 48); return dict(day=1, petal=.7, warm=.15, title=1)
@shot('a2', at('no one gets') - .05)
def a2(T, u, d):                                    # the street in the rain, a word over his head
    mood('rain'); stt(J, 0, -1.2, .15, face='sad', hp=-.05, cr=br(T), **{k: v for k, v in UMB.items()}); word('NOBODY', J, 'friend', slam(u, .3)); ripples(T); cam((.1, -5.2, 1.7), (0, 0, 1.8), 44, key=.55, rim=.9); return dict(rain=1., glow=.95)
@shot('a3', MK['h1'][0] - .10)
def a3(T, u, d):                                    # a room at night
    room(0., lamp=1.); chair(J, face='soft', hp=-.1); bed(HA, face='sleep'); cam((BX - .1, -3.6, 1.9), (BX, 1., .95), 50, key=.3, rim=.3); return dict(glow=.6)
def cover():                                         # the thumbnail: the feeling of the whole story in one picture
    park('winter'); st(J, -.42, -2.3, .30, **W2, hy=-.10, face='tear'); cup('cupa', J, 'l'); cup('cupb', J, 'r'); st(HA, 1.02, -.70, 2.75, **walk(1.1, .42)); pcam((-.05, -6.2, 1.62), (.02, 0, 2.02), 44); return dict(day=1, snow=.8)
if __name__ == '__main__': main()
