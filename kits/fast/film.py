"""STARTER: replace everything here with your film.  kit.py's first lines show how a shot is written; reel.py = every place once; example_film.py = a finished film"""
from kit import *
MIA = person('mia', '#5DB6A0', '#3A4A66', hair='bob', hcol='#7A3E2A', skin='#EFC09A')
@shot('a1', 0.)
def a1(T_, u, d): sky('day'); F = street(40 + 5.5 * u); J.pose(F, **{**run(T_ * 13), 'face': 'yell'}); return hill() + draw(J) + streaks(F, T_), lead(F, .5, 4.6, 1.2, hand=.04, t=T_ * 2)
@shot('a2', at('no one'))
def a2(T_, u, d): sky('day'); F = street(62); J.pose(F, y=2.2 - 5.5 * u, **{**run(T_ * 13), 'face': 'yell'}); MIA.pose(F, x=1.6, yaw=-.5, **{**laugh(T_), 'face': 'haha'}); return hill() + draw(J, MIA) + dust(fr(F, 0, 0, .1), u, .4), mv(fr(F, 3.4, -5.2, 1.5), fr(F, .5, -.6, 1.4), 56, sk=shk(u, .4, .1), hand=.03, t=T_)
@shot('a3', MK['h1'][0] - .1)
def a3(T_, u, d): sky('day'); F = street(62); MIA.pose(F, **{**idle(T_), 'face': tk(T_, *MK['h1'], 'smirk')}); word('LATE', MIA, pop(u, .5), col='#FF5A4A'); return hill() + draw(MIA), close(MIA, .25, 2.6 - .3 * ease(u / d))
def cover(): sky('golden'); F = street(60); J.pose(F, **{**run(1.), 'face': 'yell'}); return hill() + draw(J), lead(F, .8, 3.6, 1.1)
if __name__ == '__main__': main()
