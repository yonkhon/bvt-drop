"""PLACES REEL: one shot per place, light and mood, to copy from.  python3 reel.py still a:.5,b:.5 out.jpg"""
from kit import *
import kit; kit.TOTAL = 16.; WD.RAW.clear()
MIA = person('mia', '#5DB6A0', '#3A4A66', hair='bob', hcol='#7A3E2A', skin='#EFC09A'); DEX = person('dex', '#D8483E', '#23283C', hair='messy', hcol='#1D1A22', skin='#C98E62', shoe='#F2C24E', size=1.06); KID = person('kid', '#F0D060', '#3E8AC8', hair='pig', hcol='#D9A24A', size=.72); KID.fc = 'mia'; CR = crowd(10, 2)
wear(DEX, 'tor', Buf().box((.80, .05, 1.0), T(0, .24, .22) @ RX(-.12), '#7A2F3A'), 'cape'); wear(DEX, 'head', props.geos()['crown'], 'crown')
@shot('a', 0)
def a(T_, u, d):
    sky('golden'); P = town.PLAZA; [c.pose(P @ T(4.5 * math.cos(i * .55 - 2.9), 4.5 * math.sin(i * .55 - 2.9) , 0), yaw=yawto(4.5 * math.cos(i * .55 - 2.9), 4.5 * math.sin(i * .55 - 2.9)), **(cheer(T_, 1, i) if i % 3 else clapping(T_, i)), face=('haha', 'grin', 'smile')[i % 3]) for i, c in enumerate(CR)]; J.pose(P @ T(0, -6.4, 0), **{**talk(T_), 'yaw': .2, 'face': 'grin'}); word('RANK F', J, pop(u, .1), col='#FF5A4A'); return hill() + draw(J, *CR), mv(fr(P, 1.5, -13.5, 2.0), fr(P, 0, -5, 1.9), 52)
def yawto(x, y): return math.atan2(-x, y + 6.4)                      # turned to the point (0, -6.4)
@shot('b', 1)
def b(T_, u, d):
    sky('night'); F = street(60); J.pose(F, **{**run(T_ * 13), 'face': 'yell'}); lamp(fr(F, 2.4, -4, 2.6), 16); lamp(fr(F, -3, -7, 3), 14); return hill() + draw(J) + streaks(F, T_), lead(F, .8, 4.2, 1.1)
@shot('c', 2)
def c(T_, u, d):
    sky('sunset'); L = town.LOOK; J.pose(L, x=-.45, **{**SIT, 'face': 'sad'}); MIA.pose(L, x=.5, **{**SIT, 'face': 'soft', 'hy': .5}); return hill() + draw(J, MIA), mv(fr(L, 0, 6.2, 2.2), fr(L, 0, -4, 1.5), 50, sr=30)
@shot('d', 3)
def d_(T_, u, d):
    inside('evening'); lamp(fr(BEDROOM, -2.4, 2.0, 1.4), 9); J.pose(BED, **{**LIE, 'face': 'tired'}); return room_bed(cover=True) + draw(J), mv(fr(BEDROOM, -1.6, -1.6, 2.5), fr(BEDROOM, 1.3, 1.5, .9), 58, sr=9)
@shot('e', 4)
def e_(T_, u, d):
    inside('day'); MIA.pose(KITCHEN, x=-.9, y=1.0, **{**hold2(), 'face': 'smile'}); J.pose(KITCHEN, x=.9, y=.9, yaw=-.5, **{**shrug(.5), 'face': 'sly'}); return room_kitchen() + draw(J, MIA) + [('gift', MIA.M['tor'] @ T(0, -.55, .28)), ('cup', KITCHEN @ T(.4, -.2, 1.02))], mv(fr(KITCHEN, .3, -2.8, 1.9), fr(KITCHEN, 0, 1, 1.25), 60, sr=9)
@shot('f', 5)
def f_(T_, u, d):
    sky('dusk', fog='#4A5A8C', ff=70, fn=8); lamp(fr(FOREST, -.6, -2.0, 1.6), 9, '#FFB060', 11); J.pose(FOREST, **{**sneak(T_ * 6), 'yaw': .3, 'face': 'pop'}); J.grab('r', J.at('tor', -.45, -.62, .75)); return in_forest() + draw(J) + [('lantern', J.M['ha_r'] @ T(0, 0, -.35))] + weather('firefly', FOREST[:3, 3], T_, 40, 6), mv(fr(FOREST, 1.6, -5.4, 1.2), fr(FOREST, 0, 0, 1.7), 56, sr=16)
@shot('g', 6)
def g_(T_, u, d):
    inside('dark'); lamp(fr(CAVE, -4, 4, 2), 22, '#5DD6E8', 14); lamp(fr(CAVE, 4, 4, 2), 20, '#8A7AF0', 14); lamp(fr(CAVE, 0, -3, 4), 12, '#FFD9A0', 12); DEX.pose(CAVE, **{**punch(.5), 'yaw': .9, 'face': 'evil'}); J.pose(CAVE, x=1.6, y=-.8, yaw=-1.2, **{**panic(T_), 'face': 'pop'}); return in_cave() + draw(DEX, J) + beam(fr(CAVE, 0, 2, 0), 9, 1.2, .3) + burst(J.at('tor', 0, 0, .5), fr(CAVE, 0, -6, 1.8), .06), mv(fr(CAVE, .6, -6, 1.5), fr(CAVE, .6, 0, 1.7), 56, sr=14)
@shot('h', 7)
def h_(T_, u, d):
    inside('day'); J.pose(HALL, y=2, **{**walk(T_ * 9), 'face': 'sad'}); return in_hall() + draw(J), mv(fr(HALL, .5, -3.0, 1.1), fr(HALL, 0, 3, 1.6), 60, sr=12)
@shot('i', 8)
def i_(T_, u, d):
    sky('storm'); R = town.roof_frame(); lamp(fr(R, 1.8, -4, 2.4), 10, '#BFD4FF'); J.pose(R, **{**shiver(T_), 'face': 'sob', 'y': -1.}); return hill() + draw(J) + weather('rain', fr(R, 0, -2, 0), T_, 160, 7), orbit(fr(R, 0, -1, 1.5), 5.5, -.5, .5, .8, .5, 56)
@shot('j', 9)
def j_(T_, u, d):
    sky('dawn'); P = town.PIER; J.pose(P, y=-20, **{**jump(.5, 1.6), 'face': 'wow'}); KID.pose(P, x=.8, y=-18.6, yaw=-.4, **{**cheer(T_), 'face': 'grin'}); return hill() + draw(J, KID) + pet('dog', P @ T(-.9, -18.4, .08), T_, 1.), mv(fr(P, 2.6, -26, 1.4), fr(P, 0, -20, 1.9), 56)
@shot('k', 10)
def k_(T_, u, d):
    inside('day'); C = CLASS; [c.pose(C @ T(-3 + 2 * (i % 4), 1.6 + 1.6 * (i // 4), 0), **{**laugh(T_, 1, i), 'face': 'haha'}) for i, c in enumerate(CR[:8])]; J.pose(C, x=.2, y=-2.6, **{**facepalm(1.), 'face': 'sad'}); return room_class() + draw(J, *CR[:8]) + [('door', C @ T(-1.8, 6, 0)), ('door', C @ T(1.8, 6, 0) @ RZ(PI))], mv(fr(C, .6, -5.4, 1.5), fr(C, 0, 0, 1.6), 58, sr=12)
@shot('l', 11)
def l_(T_, u, d):
    sky('snow'); F = street(100); DEX.pose(F, y=-2, size=4.2, **{**idle(T_), 'face': 'evil', 'ra': (1.2, .3, .4, 0)}); J.pose(F, x=1.2, y=-8.5, yaw=PI - .3, **{**trip(.62)}); q = fr(F, 0, -5, 0); return hill() + draw(DEX, J) + weather('snow', fr(F, 0, -8, 0), T_, 160, 8) + cracks(q, .3) + ring(q, .12) + debris(['stone', 'plank'], q, .25, 0, 14, (0, 0, 5), 3) + dust(q, .15), mv(fr(F, 1.8, -13, .7), fr(F, 0, -2, 3.6), 64, roll=.1)
@shot('m', 12)
def m_(T_, u, d):
    sky('day'); F = street(128); J.pose(F, **{**think(T_), 'face': 'sideL'}); MIA.pose(F, x=1.5, y=.4, **{**cry(T_), 'face': 'sob'}); return hill() + draw(J, MIA) + pet('cat', F @ T(-1.4, -.4, 0), T_), medium(J, -.25, 4.6, fov=46)
@shot('n', 13)
def n_(T_, u, d):
    sky('day'); F = street(236); J.pose(F, **{**sprint(T_ * 13), 'face': 'yell'}); return hill() + draw(J) + smoke(fr(F, 0, 1, 0), T_, 6), chase(F, .6, 4.4)
@shot('o', 14)
def o_(T_, u, d):
    sky('day', 'night', .6); S_ = town.QUAY @ T(0, 26, 0); J.pose(S_, **{**push_(.7), 'face': 'angry'}); return hill() + draw(J) + [('stall2', S_ @ T(0, -2.2, 0)), ('lantern', S_ @ T(-1.4, -1, .3)), ('umbrella', S_ @ T(1.6, .5, .1)), ('sign', S_ @ T(-1.8, .6, 0)), ('cart', S_ @ T(2.6, 1.8, 0))], mv(fr(S_, 4.4, -5.2, 2.2), fr(S_, 0, -.6, 1.2), 58)
@shot('p', 15)
def p_(T_, u, d):
    inside('evening'); C = CLASS; J.pose(C, x=-.6, y=0, **{**hold2(), 'face': 'wow'}); its = ['cup', 'book', 'phone', 'letter', 'key', 'ball', 'trophy', 'sword', 'shield', 'hammer', 'spoon', 'apple', 'flower', 'candle', 'gull', 'crate', 'gift', 'stool']; return room_class() + [(n, C @ T(-1.5 + .6 * (i % 6), -1.0 - .1 * (i // 6), .5 + .75 * (i // 6)) @ RZ(.4)) for i, n in enumerate(its)], mv(fr(C, 0, -4.6, 1.7), fr(C, 0, 0, 1.3), 58, sr=9)
def cover(): sky('golden'); F = street(60); J.pose(F, **{**run(1.), 'face': 'yell'}); return hill() + draw(J), lead(F, .8, 3.6, 1.1)
if __name__ == '__main__': main()
