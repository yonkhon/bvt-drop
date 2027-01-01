"""NINE FEATHERS: test pictures of the places"""
import stage
from stage import *
from places import *
FY = person('faye', '#2E9A98', '#E07A34', hair='bun', hcol='#33211A', skin='#96603E', shoe='#F2EDE4'); wings(FY); horns(J)
for k_, m_ in (('r', mat('sockr', '#F2BE14', .85, bump=.4, bscale=70.)), ('l', mat('sockl', '#F4EFE6', .85, stripes=('#D8484A', 9., .1, .5), bump=.4, bscale=70.))): FY.leg[k_][1].children[0].data.materials[0] = m_                  # shorts and odd socks
@shot('r1', 0.)
def r1(T, u, d):
    droof('sunset', T=T); stt(J, DX - .85, -1.1, .5, face='soft'); hornset(J); stt(FY, DX + .85, -1.1, -.5, face='smile'); wingset(FY, 1.); cam((DX + .1, -7.6, 1.9), (DX, 0, 2.35), 50, key=.4, rim=.5); return dict(warm=.2)
@shot('r2', 1.)
def r2(T, u, d):
    droof('snight', matts=True, fairy=1., washing=False, T=T); stt(J, DX + .1, -1.5, .1, z=.60, face='upsad', ra=(2.3, .5, .3, 0), la=(2.3, .5, .3, 0)); hornset(J, False); cam((DX - .1, -7.8, 1.6), (DX, 0, 3.1), 54, key=.4, rim=.6); return dict(glow=.6)
@shot('a1', 2.)
def a1(T, u, d):
    attic('day', hole=1, rubble=True, lamp=.4); stt(FY, AX + .85, -.45, -.35, face='talk'); wingset(FY, .9, .35, .75); stt(J, AX - .85, -.8, .6, face='wide'); hornset(J); cam((AX - .3, -6.4, 1.5), (AX + .25, 0, 2.05), 54, key=.4, rim=.4); return dict(day=1)
@shot('a2', 3.)
def a2(T, u, d):
    attic('dawn', hole=2, lamp=.6); stt(J, AX - .95, .75, 2.4, face='sad'); hornset(J, False); feathers([(AX - .15 + .24 * i, 1.90, .985, .5 * (i % 3) - .5) for i in range(4)]); cam((AX + .5, -2.4, 2.25), (AX - .05, 2., 1.35), 50, key=.3, rim=.5); return dict(glow=.5)
@shot('w1', 4.)
def w1(T, u, d):
    droof('day', T=T); stt(FY, DX, -1.4, PI - .3, face='smile'); wingset(FY, 1., .25, .7); cam((DX + .2, -5.6, 2.2), (DX - .1, 0, 2.0), 50, key=.4, rim=.5); return dict(day=1)
@shot('w2', 5.)
def w2(T, u, d):
    droof('sunset', washing=False, T=T); stt(FY, DX - .85, 1.0, PI - .1, face='smile'); wingset(FY, .25, .1, .6); stt(J, DX + .80, 1.0, PI + .1, face='smile'); hornset(J); cam((DX, -5.2, 2.9), (DX, 4, 2.7), 52, key=.4, rim=.5); return dict(warm=.2)
@shot('w3', 6.)
def w3(T, u, d):
    attic('snight', hole=1, lamp=1.); stt(J, AX - .1, -.3, .2, face='upsad'); hornset(J); cam((AX - 1.7, -3.6, .75), (AX + .55, .2, 2.35), 56, key=.3, rim=.5); return dict(glow=.5)
stage.TOTAL = 9.; TOTAL = 9.
if __name__ == '__main__': main()
