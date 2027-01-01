"""EXAMPLE: every shot of FOUR SEASONS (77.9 s, 40 shots), as it was posted.  Look things up here: how a walk, a hand-over, a dance, a season change, a macro or a loop is written.  Do not copy its story."""
from stage import *
HA = person('hana', '#8CC6F2', hair='long', hcol='#4A2A1C', dress=('#8CC6F2', .44, .58), short_sleeves=True, shoe='#FFFFFF')
GP = person('gramps', '#8A5A3C', '#4A4E5C', 'short', '#D6D6DC', skin='#F0C8A6', shoe='#4A3226'); GL = person('granny', '#9A7AB8', None, 'bun', '#E2E0E8', skin='#F2CFB2', shoe='#5A3E6E', dress=('#8A6AA8', .50, .56))
C1 = person('c1', '#E0A030', '#3B4A2E', 'beanie', '#2D7E9E', skin='#A86F48'); C2 = person('c2', '#4FA08C', '#46506E', 'pony', '#B4472A')
JP, HP_ = (-.74, -1.25), (.72, -1.15)
def tableau(q):
    """frame 0 and the last shot: he comes up to her with two coffees.  q = seconds from the loop point"""
    a = ramp(q, -2.4, -1.62); w = 1 - ease(ramp(q, -1.80, -1.55)); wk = walk((q + 3) * 7.5, .42 * w, False); jf = tk(q, -1.60, -.42, 'smile') if q < -.3 else 'soft' if q < 1.05 else 'upsad' if q < 1.5 else 'sadsmile'
    st(J, mix(-2.3, JP[0], EZ['out'](a) * .4 + a * .6), JP[1], .92, **(wk if w > .02 else {}), hy=.08, cr=.01 + br(q), ln=.03 + .03 * ease(ramp(q, -1.6, -1.4)), face=jf, hp=.02 + .10 * ease(ramp(q, 1.05, 1.4)), la=(.72 + .10 * ease(ramp(q, -.2, .5)), .02, .98, 0), ra=(.60, .08, 1.02, 0))
    t = ease(ramp(q, -.62, .22)); st(HA, *HP_, mix(2.35, -.80, t), hy=mix(-.35, -.06, t) - .10 * math.sin(PI * t), hr=.13 * ease(ramp(q, .55, .95)), hp=.02, cr=.01 + br(q + 1), ra=mix((.05, .1, .2, 0), (.62, -.42, 1.55, 0), ease(ramp(q, .15, .5))), la=(.06, .10, .22, 0), face=tk(q, .10, 2.0, 'soft') if q > 0 else 'soft')
    cup('cupa', J, 'l'); cup('cupb', J, 'r'); pcam((.02, -6.35 + .30 * q, 1.72), (-.02, 0, 1.88 + .02 * q), 48, key=.55, rim=.5)
SPR = dict(day=1, petal=.7, warm=.15)
@shot('p01', 0., two=False)
def p01(T, u, d): park('spring', city=.0); tableau(u); return dict(SPR, title=1)
@shot('p02', at('in this city') - .08)
def p02(T, u, d):                                   # he knew.  the smile stays on a little too long
    park('spring'); st(J, JP[0], JP[1], .55, **W2, hy=.10 - .25 * ease(ramp(u, .55, .95)), hp=-.02 - .14 * ease(ramp(u, .55, .95)), cr=.01 + br(T), face='sadsmile'); cup('cupa', J, 'l'); cup('cupb', J, 'r'); pcam((-.42, -4.05 + .2 * u, 1.86), (-.70, 0, 1.86), 38, key=.6, rim=.5); return dict(SPR)
@shot('p03', at('no one gets') - .06)
def p03(T, u, d):                                   # the whole city under him, and love after love goes out
    park('spring', 'dawn', city=1.5, lamp=1., haze=.8); st(J, -4.1, 2.4, PI + .12, **W2, cr=br(T)); cup('cupa', J, 'l'); cup('cupb', J, 'r'); s_ = T - u
    for i, (x, z, h, t) in enumerate(((-5.2, 7.0, 1.7, .55), (4.6, 5.6, 1.6, .85), (-1.2, 9.4, 1.8, 1.10), (6.0, 10.4, 1.7, 1.30), (-6.0, 11.6, 1.7, 1.48))): v = 1 - ramp(u, t, t + .10); icons((PX - 4.4 + x, 32, z), [0, 0, 0, v], (0, 0, 0, pop(u, -.3) * (1 + .5 * v * ramp(u, t - .15, t))), 1., h * 1.5)
    pcam((-4.3, -3.6 + .5 * u, 2.75), (-4.1, 10, 3.5), 46, key=.25, rim=.4); return dict(petal=.35, glow=.9)
@shot('p04', at("and i'm no exception") - .08)
def p04(T, u, d):
    park('spring', 'dawn', city=1.2, lamp=1.); st(J, 0, -.9, .22, **W2, hy=.05, hp=mix(-.12, .06, ease(ramp(u, .15, .5))), cr=br(T), face='sadsmile' if u > .32 else 'down'); cup('cupa', J, 'l'); cup('cupb', J, 'r'); icons(headp(J, up=.56), [0] * 4, [pop(u, .05 + .06 * i) for i in range(4)], 1., .27); pcam((.12, -4.45 + .2 * u, 1.75), (0, 0, 2.02), 42, key=.6, rim=.8); return dict(petal=.35, glow=.7)
CPL = (.76, -1.3)
@shot('p05', at('every love') - .08)
def p05(T, u, d):                                   # four seasons in two seconds, one light each
    E = [0., .58, 1.06, 1.52]; i = max(j for j in range(4) if u >= E[j]); se = ('spring', 'summer', 'autumn', 'winter')[i]; v = u - E[i]; park(se); q = .035 * math.exp(-v * 9)
    st(C1, -CPL[0], CPL[1], .28, la=(.10, .20, .12, 0), hy=.30, hr=.06 * wob(T), cr=.01 + q + br(T), face=('grin', 'smile', 'grin', 'soft')[i]); st(C2, CPL[0], CPL[1], -.28, ra=(.10, .20, .12, 0), hy=-.30, hr=-.08, cr=.01 + q + br(T + 1), face=('smile', 'grin', 'smile', 'soft')[i])
    icons((PX, -1.3, 2.98), [1. if j > i else 1. if j == i else 0. for j in range(4)], [pop(u, .02 + .05 * j) * (1 + (.30 * math.exp(-v * 10) if j == i else 0)) for j in range(4)], 1., .40); pcam((0, -7.2, 1.75), (0, 0, 1.98), 46, key=.45, rim=.5); return dict(day=1, petal=.6 * (i == 0), leaf=.8 * (i == 2), snow=.6 * (i == 3))
@shot('p06', at('and when the last') - .08)
def p06(T, u, d):                                   # the last of the snow, going
    k = ramp(u, 0, d); park('thaw', snow=mix(.34, .02, k)); st(C1, -CPL[0], CPL[1], .28, la=(.10, .20, .12, 0), hy=.30, cr=.01 + br(T), face='soft'); st(C2, CPL[0], CPL[1], -.28, ra=(.10, .20, .12, 0), hy=-.30, cr=.01 + br(T + 1), face='soft')
    s_ = mix(1., .10, EZ['io'](k)); p = Vector((PX + .05, -4.4, pz(.05, -4.4))); put('ball', TR(p.x, p.y, p.z + .02) @ Matrix.Diagonal((3.0 * s_, 2.2 * s_, 1.5 * s_, 1))); fl = 1. if u < .8 else (.35 + .65 * (int(u * 11) % 2)); icons((PX, -1.3, 2.98), [0, 0, 0, fl], (1,) * 4, 1., .40); pcam((.0, -7.2, .62), (0, -1, 1.62), 48, key=.45, rim=.5); return dict(day=1)
@shot('p07', at('one of you forgets') - .10)
def p07(T, u, d):                                   # and one of them does not know the other
    park('thaw', snow=0.); k = ramp(u, .10, .22); t = EZ['io'](ramp(u, .45, .85)); g_ = ramp(u, .85, d); w = walk(u * 8, .42 * ramp(u, .8, .95), False)
    st(C2, CPL[0] + .85 * g_, CPL[1], mix(-.28, 1.25, t), **(w if u > .8 else {}), ra=mix((.10, .20, .12, 0), (.05, .08, .2, 0), ramp(u, .3, .45)), hy=mix(-.42, .1, t), face='soft' if u < .16 else 'blink' if u < .28 else 'blank'); st(C1, -CPL[0] + .10 * ramp(u, .7, 1.1), CPL[1], mix(.28, .75, ramp(u, .6, 1.)), la=mix((.10, .20, .12, 0), (1.0, .10, .35, 0), ease(ramp(u, .55, .95))), hy=.30, cr=.01, face='soft' if u < .4 else 'wide' if u < .8 else 'plead')
    icons((PX, -1.3, 2.98), [0, 0, 0, 1 - k], (1, 1, 1, 1 + .5 * math.sin(PI * ramp(u, .06, .26))), 1., .40); pcam((.05, -7.0 + .3 * u, 1.75), (.05, 0, 1.98), 46, key=.45, rim=.5); return dict(day=1, hit=.35 * math.exp(-max(0, u - .1) * 6) * (u > .1), cold=.35 * k)
@shot('p08', at('that old man') - .08)
def p08(T, u, d):
    mood('day'); cart(.30, 1.5); r = ease(ramp(u, .5, 1.15)); st_ = ease(ramp(u, 0, .3)); stt(GP, -.80, -.50, .98, la=mix((.45, .05, 1.1, 0), (1.12, -.04, .42, 0), r), ln=.10 + .06 * r, cr=.03 + br(T), hp=-.04, face='soft' if u < .9 else 'smile'); stt(GL, .80, -.50, -.92, ra=mix((.1, .1, .3, 0), (.95, -.02, .62, 0), ease(ramp(u, .95, 1.45))), la=(.5, -.35, 1.5, 0), hr=.06, cr=.05 + br(T + 1), face='calm' if u < .7 else 'smile' if u < 1.3 else 'grin')
    cup('cupa', GP, 'l'); icons((0, -.5, 2.92), [0] * 4, [pop(u, .10 + .06 * i) for i in range(4)], 1., .34); cam((0, -6.1 + .2 * u, 1.75), (0, 0, 1.92), 46, key=.45, rim=.4); return dict(day=1)
@shot('p09', at("she thinks he's") - .10)
def p09(T, u, d):                                   # she says thank you the way one does to strangers, and goes
    mood('day'); cart(.30, 1.5); t = EZ['io'](ramp(u, .75, 1.15)); g_ = ramp(u, 1.05, d); stt(GL, .62 + 1.2 * g_, -.35, mix(-.92, 1.45, t), **(walk(u * 7.5, .34, False) if u > 1.05 else {}), la=(.92, -.10, 1.25, 0), ra=(.1, .1, .3, 0), hp=-.16 * math.sin(PI * ramp(u, .1, .55)), cr=.05, face='grin' if u < .75 else 'smile'); cup('cupa', GL, 'l')
    stt(GP, -.62, -.75, .75, la=mix((.80, .05, .45, 0), (.12, .08, .25, 0), ease(ramp(u, .0, .45))), cr=.03 + .02 * ramp(u, 1., 2.), hy=.18 + .2 * g_, hp=-.05, ln=.08, face='smile' if u < .95 else 'sadsmile'); cam((-.30, -4.9 + .1 * u, 1.72), (.10, 0, 1.76), 45, key=.35, rim=.5); return dict(day=1)
BEN = dict(la=(.50, -.04, 1.30, 0), ra=(.10, .12, .30, 0))
@shot('p10', at('so i promised') - .10)
def p10(T, u, d):                                   # alone on purpose
    park('spring'); e = .5 + .5 * math.sin(u * 5.4); eat = ease(ramp(u, .1, .5)) * (1 - ease(ramp(u, .75, 1.05))); sit(J, -.50, .06, la=(.50, -.04, 1.30, 0), ra=mix((.55, -.30, 1.30, 0), (1.42, -.40, 1.62, 0), eat), hy=mix(0, -.38, ease(ramp(u, 1.25, 1.55))), hp=.02, hr=.03, face='calm' if u < 1.2 else 'side', cr=br(T)); fries(J); p = hold(J, 'r'); eat > .3 and u < .62 and put('fry1', TR(p.x + .02, p.y - .05, p.z + .10) @ RY(-.3)); bench_cam(.25 * u / d, -.12); return dict(SPR, petal=.4)
@shot('p11', at('then hana sat') - .06, two=False)
def p11(T, u, d):                                   # and there she is
    park('spring'); a = ramp(u, .10, .62); s_ = ease(ramp(u, .55, .80)); b = .045 * math.exp(-max(0, u - .80) * 7) * math.sin((u - .80) * 26) * (u > .80); w = walk(u * 11, .45 * (1 - ramp(u, .45, .6)), True)
    if u < .56: st(HA, mix(2.5, .60, EZ['out'](a)), -.40, mix(-1.25, -.1, ramp(u, .40, .56)), **w, face='grin')
    else: HA.pose(mixp(dict(STAND, x=PX + .60, y=-.40, z=0., yaw=-.10, face='grin'), dict(STAND) | SIT | dict(x=PX + .52, y=-.02, yaw=-.12, z=-.06 + b, ra=(.35, .10, .55, 0), la=(.35, .10, .55, 0), hy=-.38, hr=.10, face='grin'), s_))
    sit(J, -.50, .06, la=(.50, -.04, 1.30, 0), ra=(.20, .10, .60, 0), z=-.06 - b * .8, hy=mix(-.38, .42, ease(ramp(u, .82, 1.0))), hp=.03, face='calm' if u < .80 else 'wide', cr=br(T)); fries(J); icons((PX, -.1, 2.42), [ramp(u, 1.05 + .16 * i, 1.10 + .16 * i) for i in range(4)], [pop(u, 1.02 + .16 * i) for i in range(4)], 1., .34); bench_cam(.25, 0); return dict(SPR)
@shot('p12', at('in spring') - .10)
def p12(T, u, d):                                   # the fries
    s0 = at('stole') - (T - u); park('spring'); r = ease(ramp(u, s0 - .25, s0 + .05)); b = ease(ramp(u, s0 + .15, s0 + .45)); sit(J, -.50, .10, la=(.62, -.02, 1.20, 0), ra=(.20, .10, .60, 0), hy=mix(-.30, .45, ease(ramp(u, s0 + .1, s0 + .3))), hp=.02, face='smile' if u < s0 + .12 else 'wide', cr=br(T)); fries(J)
    ra = mix(mix((.35, .10, .55, 0), (1.02, -.42, .42, 0), r), (1.30, .02, 1.75, 0), b); sit(HA, .52, -.22, ra=ra, la=(.35, .10, .55, 0), hy=mix(.25, -.35, ease(ramp(u, s0 - .5, s0 - .2))) + .3 * b, hr=.08, tw=-.16 * r * (1 - b), face='side' if u < s0 - .3 else 'smirk' if u < s0 + .3 else 'grin')
    if r > .95: p = hold(HA, 'r'); put('fry1', TR(p.x, p.y - .16, p.z + .05) @ RY(.3))
    icons((PX, -.1, 2.42), [1] * 4, (1,) * 4, 1., .34); pcam((.02, -4.3, 1.55), (0, 0, 1.55), 45, key=.5, rim=.5); return dict(SPR)
@shot('p13', MK['h2'][0] - .10)
def p13(T, u, d):
    park('spring'); sw = math.sin(PI * ramp(u, .55, .95)); sit(HA, .52, -.10, ra=(1.55 + .10 * wob(T, 1, 7), .10, 1.45, 0), la=(.35, .10, .55, 0), hy=-.28 + .12 * sw, hr=.16 * math.sin(u * 6), sd=.10 * sw, face=tk(T, *MK['h2'], 'grin', 'talk') if u < 1.1 else 'grin'); p = hold(HA, 'r'); put('fry1', TR(p.x, p.y - .15, p.z + .10) @ RY(.35)); sit(J, -.62, .55, la=mix((.6, 0, 1.2, 0), (1.55, .02, .10, 0), sw), ra=(.2, .1, .6, 0), hy=.30, face='grit' if u < 1. else 'smile'); pcam((-.02, -3.35, 1.62), (.12, 0, 1.52), 43, key=.55, rim=.6); return dict(SPR)
@shot('p14', at('in summer') - .10, two=False)
def p14(T, u, d):                                   # string lights, fireflies, and he steps on her feet
    park('summer', 'snight', city=1.5, lamp=1., lights=1.); a = .62 * math.sin(u * 2.2 - .5); R = .66; hop = abs(math.sin(u * 4.4)) * .05; c, s_ = math.cos(a), math.sin(a); f = .28 + .30 * math.sin(u * 4.4); lg = dict(rl=(f * .6, .05, .25 * max(0, f)), ll=(-f * .6, .05, .25 * max(0, -f)))
    st(J, -R * c, -1.5 - R * s_, math.atan2(c, -s_) , ra=(1.12, .16, .55, 0), la=(1.12, .16, .55, 0), z=hop, sd=.09 * math.sin(u * 4.4), hr=-.08 * math.sin(u * 4.4), face='wide' if u < .55 else 'smile' if u < 1.5 else 'grin', **lg); st(HA, R * c, -1.5 + R * s_, math.atan2(-c, s_), ra=(1.12, .16, .55, 0), la=(1.12, .16, .55, 0), z=.05 - hop, sd=-.09 * math.sin(u * 4.4), hr=.12 * math.sin(u * 4.4), face='grin', **lg)
    icons((PX, -1.5, 2.98), [0, 1, 1, 1], (1, 1 + .4 * math.exp(-u * 6), 1, 1), 1., .34); pcam((.35 * math.sin(u * .5), -7.0 + .25 * u, 1.65), (0, 0, 1.95), 45, key=.42, rim=1.1); return dict(fly=1., glow=1., warm=.25)
@shot('p15', at('and in autumn') - .10)
def p15(T, u, d):
    park('autumn'); st(J, -.70, -1.3, .95, hy=.05, cr=.01 + br(T), ra=(.1, .1, .3, 0), la=(.1, .1, .3, 0), face='soft'); k = ease(ramp(u, 1.3, 1.7)); st(HA, .68, -1.2, -.92, ra=(.55, -.45, 1.55, 0), la=(.55, -.45, 1.55, 0), hp=mix(-.26, .02, k), hy=mix(.28, 0, k), hr=.06, cr=.01 + br(T + 1), sd=.03 * wob(T, 1, 4), face='shy' if k < .5 else 'soft'); icons((PX, -1.25, 2.94), [0, 0, 1, 1], (1, 1, 1 + .4 * math.exp(-u * 6), 1), 1., .34); pcam((.02, -6.3 + .3 * u / d, 1.72), (0, 0, 1.92), 46, key=.45, rim=.8); return dict(day=1, leaf=1., warm=.2)
@shot('p16', MK['h3'][0] - .10)
def p16(T, u, d):                                   # "I love you, dummy."
    park('autumn'); st(HA, .30, -1.2, -.30, ra=(.55, -.45, 1.55, 0), la=(.55, -.45, 1.55, 0), hy=-.10, hr=.10 * ease(ramp(u, .5, .8)), hp=.02, cr=br(T), face=tk(T, MK['h3'][0], MK['h3'][1] - .1, 'shy') if u < 1.0 else 'shy'); pcam((-.12, -4.0 + .15 * u, 1.80), (.26, 0, 1.78), 38, key=.6, rim=.9); return dict(day=1, leaf=.9, warm=.25)
@shot('p16b', MK['h3'][1] + .06)
def p16b(T, u, d):
    park('autumn'); st(J, -.30, -1.2, .30, hy=.10, hp=.03, cr=br(T) - .02 * math.sin(PI * ramp(u, 0, .25)), face='wide' if u < .42 else 'shy', hr=-.06 * ramp(u, .4, .6)); pcam((.12, -4.0 + .15 * u, 1.86), (-.26, 0, 1.84), 38, key=.6, rim=.9); return dict(day=1, leaf=.9, warm=.25)
@shot('p17', at('then it snowed') - .12)
def p17(T, u, d):                                   # her first snow with him.  he knows what it means
    park('winter', snow=.55); st(J, -.74, -1.25, .35, hy=.10, hp=mix(.22, -.05, ease(ramp(u, .85, 1.2))), cr=br(T), face='upsmile' if u < .55 else 'upsad' if u < .95 else 'sad'); st(HA, .74, -1.15, -.25, ra=(1.25, .12, .75, 0), la=(.15, .12, .3, 0), hy=.10, hp=.28, hr=.06, cr=.01 + br(T + 1), face='upsmile'); icons((PX, -1.25, 3.0), [0, 0, max(0., 1 - ramp(u, .35, .5)), 1], (1,) * 4, 1., .36); pcam((0, -6.6 + .2 * u, 1.75), (0, 0, 1.98), 46, key=.45, rim=.5); return dict(snow=.9, day=1)
@shot('p18', at('but if the last') - .10)
def p18(T, u, d):                                   # snow in his hand, and an idea
    park('winter'); i_ = ramp(u, 1.15, 1.35); st(J, 0, -1.2, .16, ra=(.92, -.30, 1.10, 0), la=(.92, -.30, 1.10, 0), hp=mix(-.34, .02, ease(i_)), hy=0, cr=br(T), face='down' if u < .9 else 'soft' if u < 1.2 else 'wide'); p = (hold(J, 'l') + hold(J, 'r')) / 2 + fwd(J, .06) + Vector((0, 0, .03)); ball(p, .95); pcam((.10, -4.4 + .25 * u, 1.95), (0, 0, 1.48), 40, key=.55, rim=.5); return dict(snow=.8, day=1, hit=.3 * math.exp(-max(0, u - 1.2) * 6) * (u > 1.2))
@shot('p19', at("she'd never forget") - .10)
def p19(T, u, d):                                   # what he would be keeping
    park('winter'); w = math.sin(u * 13) * .30; st(HA, .10, -.9, -.12, ra=(2.65, .30 + w * .6, .55 + w, 0), la=(.2, .15, .4, 0), hr=.10 * math.sin(u * 4), hy=-.08, cr=.015 * abs(math.sin(u * 7)), face='grin' if u < 1. else 'heart'); icons(headp(HA, up=.60) + Vector((.0, 0, .30)), [0, 0, 0, 1], (1,) * 4, 1., .27); pcam((-.12, -4.9 + .25 * u, 1.78), (.0, 0, 1.98), 42, key=.55, rim=.5); return dict(snow=.8, day=1)
@shot('p20', at('so i hid') - .12)
def p20(T, u, d):                                   # from inside the freezer: the door opens, the snowball comes in, a look over the shoulder, shut
    a = 1.9 * ease(ramp(u, 0., .28)) * (1 - EZ['inn'](ramp(u, 1.95, 2.22))); freezer(a, 1., .0); r = ease(ramp(u, .22, .62)) * (1 - ease(ramp(u, .92, 1.2))); lk = math.sin(PI * ramp(u, 1.15, 1.75))
    peek(.04 , mix(-1.25, -.98, ease(ramp(u, .1, .4))), hy=.75 * lk, hp=-.03, ra=mix((.55, -.25, 1.3, 0), (1.32, -.30, .34, 0), r), la=mix((.55, -.25, 1.3, 0), (1.32, -.30, .34, 0), r), face='calm' if u < 1.0 else 'side' if u < 1.75 else 'smirk'); q = ramp(u, .62, .80); p0 = (hold(J, 'l') + hold(J, 'r')) / 2 + Vector((0, .06, .16)); p1 = Vector((FX, .16, .17)); ball(p1 if q >= 1 else p0.lerp(p1, ease(q)), 1.); fcam(shake(u, 2.2, .02, 9)); return dict(cold=.25, glow=.5)
@shot('p21', at('and it worked') - .10)
def p21(T, u, d):
    a = 1.9 * ease(ramp(u, -.10, .22)); freezer(a, 1., 1.); f = ease(ramp(u, .30, .50)); peek(.04, -1.0 + .05 * f, hp=.04, hr=.08 * math.sin(u * 9), cr=-.03 * abs(math.sin(u * 9)) * f, ra=mix((.2, .1, .4, 0), (1.9, .20, 1.9, 0), f), la=mix((.2, .1, .4, 0), (1.9, .20, 1.9, 0), f), face='wide' if u < .30 else 'grin'); ball((FX, .16, .17), 1.); fcam(); return dict(cold=.15, glow=.5)
@shot('p22', at('for eleven days') - .06)
def p22(T, u, d):                                   # no snow left anywhere, and she still knows him
    park('thaw', snow=0.); s_ = math.sin(u * 5); sit(J, -.50, .16, la=(.45, .06, .8, 0), ra=(.20, .10, .60, 0), hy=.34, hr=.10, face='grin', cr=br(T)); sit(HA, .52, -.20, ra=(1.05 + .1 * s_, -.10, .95, 0), la=(.35, .10, .55, 0), hy=-.34, hr=-.12 + .04 * s_, sd=-.05, face='grin'); icons((PX, -.1, 2.46), [0, 0, 0, 1], (1, 1, 1, 1 + .04 * math.sin(u * 6)), 1., .36); n = min(11, 1 + int(u / (d - .55) * 11)); bench_cam(.15 * u / d, 0); return dict(day=1, count=f'DAY {n}')
@shot('p23', at('then the power') - .10)
def p23(T, u, d):                                   # the city goes dark, row after row
    s0 = at('went out') - (T - u); park('thaw', 'snight', city=1.6, lamp=1. * (u < s0 + .02), snow=0.); [setem_(CM[2 - i], 1.7 * (u < s0 + .14 * i) + .0) for i in range(3)]; fl = .55 if s0 - .22 < u < s0 - .12 else 1.; [setem_(m, m.node_tree.nodes[m['_b']].inputs['Emission Strength'].default_value * fl) for m in CM]; pcam((-.4, -5.0, 2.6), (.6, 10, 3.2), 50, key=.12, rim=.0); return dict(glow=1.)
@shot('p24', ate('went out') + .10)
def p24(T, u, d):                                   # the light in the freezer dies
    on = 1. if u < .10 else .5 if .16 < u < .22 else 0.; freezer(1.9 * ease(ramp(u, .0, .10)) + .0, on, 0., .0); KIL.data.energy = 14.; KIL.data.color = hexc('#6A88E0')[:3]; FBL.data.energy = 1.1; peek(.04, -.95, hp=-.04, face='wide', ra=(1.0, .1, 1.0, 0), la=(1.0, .1, 1.0, 0)); ball((FX, .16, .165), .96); drip3((FX, .10, .08), T, 3, .08, .10, 1.6); fcam(shake(u, .0, .015, 3), 4 * u); return dict(cold=.4)
@shot('p25', ate('went out') + .82, two=False)
def p25(T, u, d):                                   # everything he has, down a dark street
    mood('dark'); town(0.); y = 7. - 5.4 * u; w = walk(u * 15.5, .95, False); s_ = mix(.95, .62, u / d); J.pose(dict(STAND, x=.12 * math.sin(u * 3), y=y, yaw=.0) | w | dict(ln=.24, hp=.16, ra=(.80, -.42, 1.20, 0), la=(.80, -.42, 1.20, 0), face='grit' if u < 1.1 else 'plead')); p = (hold(J, 'l') + hold(J, 'r')) / 2 + Vector((0, -.10, .10)); ball(p, s_); drip3(p + Vector((0, .2, -.12)), T, 5, .10, 1.1, 2.4); lamp_at(p + Vector((0, -.3, .1)), 7, '#A8D0FF', .2); cam((.25 + .05 * math.sin(u * 11), y - 4.3, 1.5 + .04 * math.sin(u * 15.5)), (.05, y, 1.42), 47, key=.55, rim=1.1); return dict(cold=.3, glow=.8, lines=0)
KM = Vector((PX, -1.25, 1.12))
@shot('p26', MK['h4'][0] - .14)
def p26(T, u, d):                                   # he makes it, with almost nothing left
    park('thaw', 'dawn', city=0., snow=0.); r = ease(ramp(u, .45, .85)); pan = .02 * math.sin(u * 13); st(J, -.72, -1.3, 1.02, ln=.16 + pan, cr=.05 + pan, hp=.05, hy=.0, ra=(.95, -.28, .72, 0), la=(.95, -.28, .72, 0), face='plead'); st(HA, .70, -1.2, -1.0, ra=mix((.2, .1, .4, 0), (.98, -.10, .52, 0), r), la=mix((.2, .1, .4, 0), (.98, -.10, .52, 0), r), hy=0, hp=-.04, hr=.06, cr=.01, face=tk(T, MK['h4'][0], MK['h4'][1], 'plead')); p = (hold(J, 'l') + hold(J, 'r')) / 2 + Vector((.02, -.05, .20)); ball(p, .60); drip3(p + Vector((0, 0, -.18)), T, 2, .05, .9, 1.2); icons((PX, -1.25, 2.94), [0, 0, 0, .55 + .45 * (int(T * 9) % 3 > 0)], (1,) * 4, 1., .34); pcam((0, -6.1 + .3 * u / d, 1.72), (0, 0, 1.90), 46, key=.45, rim=.8); return dict(warm=.15)
@shot('p27', MK['h4'][1] + .12)
def p27(T, u, d):                                   # the last drop of the last snow
    park('thaw', 'dawn', city=0., snow=0.); fell = 1.25; st(J, -.80, -1.2, 1.50, ln=.12, cr=.05, ra=(1.0, -.10, .50, 0), la=(1.0, -.30, .50, 0), face='down', hp=-.2); st(HA, .78, -1.12, -1.46, ra=(.98, -.22, .50, 0), la=(.98, -.10, .50, 0), hp=-.2, face='plead'); hr_ = hold(J, 'r'); p = hr_ + Vector((.0, .10, .27)); k = mix(.82, .0, EZ['io'](ramp(u, 0, fell + .15))); ball(p, k); wm = mat('wat', '#6FB4F2', .05, emis=.18, ecol='#8CC8FF'); lo = hr_ + Vector((.02, -.05, -.15)); g_ = ramp(u, .45, fell)
    if u < fell and g_ > .02: fx(sph('dp', .030 * g_, wm, None, lo - Vector((0, 0, .03 * g_)), (1, 1, 1.25)))
    elif u >= fell: z = lo.z - .03 - 1.1 * (u - fell) ** 2 * 1.6; z > .02 and fx(sph('dp', .030, wm, None, (lo.x, lo.y, z), (1, 1, 1.4)))
    dn = .55 * ease(ramp(u, fell, fell + .75)); off = ramp(u, fell + .50, fell + .60); icons(Vector((PX, -1.2, 2.02)), [0, 0, 0, (1 - off) * (1 - .3 * ramp(u, .3, fell))], (1, 1, 1, 1 + .5 * math.sin(PI * ramp(u, fell + .44, fell + .66))), 1., .20); pcam((0, -4.7, 1.50 - .10 * dn), (0, -1.2, 1.42 - dn * .15), 37, key=.5, rim=.8); return dict(cold=.15 + .3 * off, warm=.1)
@shot('p28', MK['h5'][0] - .46)
def p28(T, u, d):                                   # and she is gone, standing right there
    park('thaw', 'dawn', snow=0.); b_ = ease(ramp(u, 2.25, 2.75)); h_ = mix((.98, -.02, .52, 0), (.62, -.36, 1.62, 0), b_); st(HA, .32 + .05 * b_, -1.25 + .16 * b_, -.42 - .10 * b_, ra=h_, la=h_, hy=-.08, hp=mix(.0, -.10, math.sin(PI * ramp(u, 1.1, 1.8))), hr=.12 * ease(ramp(u, .9, 1.3)), cr=br(T) + .01 * b_, face='soft' if u < .16 else 'sleep' if u < .36 else tk(T, *MK['h5'], 'lost')); pcam((.12, -4.0 + .12 * u, 1.82), (.36, 0, 1.76), 38, key=.55, rim=.9); return dict(warm=.1, cold=.15)
@shot('p29', at('and just like that') - .10)
def p29(T, u, d):
    park('thaw', 'dawn', snow=0.); s0 = at('i was a stranger') - (T - u); k = ease(ramp(u, .3, 1.1)); st(J, -.30, -1.25, .34, ra=mix((.95, -.05, .60, 0), (.18, .08, .3, 0), k), la=mix((.95, -.05, .60, 0), (.18, .08, .3, 0), k), hy=.08, hp=mix(.04, -.12, ease(ramp(u, s0 - .1, s0 + .5))), cr=.02 * k + br(T), face='wide' if u < .55 else 'sad' if u < s0 + .1 else 'tear'); icons(headp(J, up=.60) + Vector((0, 0, -.08)), [0] * 4, (1,) * 4, .9, .25); pcam((-.12, -4.1 + .14 * u, 1.86), (-.34, 0, 1.94), 40, key=.55, rim=.9); return dict(cold=.25)
@shot('p30', ate('i was a stranger') + .06)
def p30(T, u, d):                                   # she walks off and spring comes anyway
    k = ramp(u, .0, d); park('thaw', 'dawn', sky2='spring', k=ease(ramp(u, .3, 2.6)), snow=0., bloom=EZ['io'](ramp(u, .10, 2.7)), litter=False); g_ = u * .95; st(HA, .70 + .62 * g_, -1.2 + .95 * g_, 2.55, **walk(u * 7.6, .42)); st(J, -.80, -1.55, 2.15 + .12 * k, cr=.02 + br(T), ra=(.06, .08, .2, 0), la=mix((.95, .02, .45, 0), (.10, .08, .22, 0), ease(ramp(u, .3, 1.4))), hp=-.06, face='sad'); pcam((-.1, -7.3 - .55 * u, 1.9 + .10 * u), (.1, 0, 2.25), 47, key=.4, rim=.6); return dict(day=ramp(u, .8, 2.), petal=.9 * ramp(u, 1.1, 2.2))
@shot('p31', at('that was six') - .10)
def p31(T, u, d):                                   # six hearts in the bark
    s0 = .28; i = int(clamp((u - .0) / s0, 0, 5)); se = ('spring', 'autumn', 'winter', 'summer', 'autumn', 'spring')[i]; v = u - i * s0; park(se, hearts=i + 1); k = ease(ramp(u, 5 * s0, 5 * s0 + .5)); st(J, TX - 1.28, TY - .62, 1.62, la=(1.45, .02, .20, 0), ra=(.1, .1, .3, 0), hy=.12, hp=.02, cr=br(T), face='soft', sd=.0); pcam((TX - .45, TY - 4.9 + .2 * k, 1.74), (TX - .55, TY, 1.70), 40, key=.55, rim=.4); return dict(day=1, petal=.5 * (se == 'spring'), leaf=.7 * (se == 'autumn'), snow=.6 * (se == 'winter'), hit=.12 * math.exp(-v * 16) * (i < 6))
def hi(T, u, k):
    w = .28 * math.sin(u * 17); arm = (2.55, .25 + w * .5, .55 + w, 0)
    if k == 0: park('spring'); st(J, -.74, -1.25, .55, la=arm, hy=.12, cr=br(T), face='smile'); st(HA, .72, -1.15, -.75, ra=(.62, -.42, 1.55, 0), hr=.12, face='blank'); pcam((0, -5.9, 1.72), (0, 0, 1.90), 46, key=.5, rim=.5); return dict(SPR)
    if k == 1: mood('day'); cart(.30, 1.5); stt(J, -.74, -.55, .55, la=arm, hy=.12, cr=br(T), face='sadsmile'); stt(HA, .74, -.45, -.75, ra=(.55, .02, 1.15, 0), hr=.12, face='blank'); cup('cupa', HA, 'r'); cam((0, -5.6, 1.72), (0, 0, 1.86), 46, key=.5, rim=.5); return dict(day=1, petal=.4)
    park('spring'); sit(J, -.46, .22, ra=arm, hy=.25, face='smile'); sit(HA, .60, -.10, ra=(.35, .1, .55, 0), la=(.35, .1, .55, 0), hy=-.36, hr=.10, face='blank'); bench_cam(-.35, -.16); return dict(SPR)
@shot('p32a', at('every spring') - .10)
def p32a(T, u, d): return hi(T, u, 0)
@shot('p32b', at('i say hi') - .04)
def p32b(T, u, d): return hi(T, u, 1)
@shot('p32c', at('hi again') + .30)
def p32c(T, u, d): return hi(T, u, 2)
@shot('p33', at('and every year') - .10)
def p33(T, u, d): return hi(T, u, 0)                 # made of pictures from the spring, summer and autumn they had: see reuse()
@shot('p34', at('and every winter') - .10)
def p34(T, u, d):                                   # her hand, out of his
    park('winter', snow=.8); a = EZ['io'](ramp(u, .35, 1.05)); st(J, -.86, -1.2, 1.1, la=(1.02, .0, .30, 0), ra=(.1, .1, .3, 0), face='sad'); st(HA, .80 + .62 * a, -1.15, -1.1 + .3 * a, ra=mix((1.0, .0, .34, 0), (.35, .05, .45, 0), a), face='blank'); p = hold(J, 'l'); icons(Vector((PX, -1.2, 2.05)), [0, 0, 0, 1 - ramp(u, .18, .30)], (1,) * 4, 1., .28); pcam((.02, -6.0, 1.62), (.02, 0, 1.74), 42, key=.5, rim=.6); return dict(snow=.9, day=1, cold=.3)
@shot('p34b', at('i lose her again') - .06)
def p34b(T, u, d):
    park('winter'); g_ = .8 + u * .95; st(HA, .35 + .10 * g_, .6 + 1.0 * g_, 2.95, **walk(u * 7.4, .40)); st(J, -.45, -2.0, PI - .15, cr=.02 + br(T), la=mix((.75, .05, .4, 0), (.08, .08, .2, 0), ease(ramp(u, .2, 1.))), hp=-.10 * ramp(u, .6, 1.4)); pcam((.10, -6.6 - .15 * u, 2.05), (.10, 2, 1.95), 44, key=.35, rim=.6); return dict(snow=1., day=.7, cold=.35)
@shot('p35', at('but for four seasons') - .10)
def p35(T, u, d):                                   # two coffees.  the old man knows
    mood('day'); cart(.45, 1.5); n_ = math.sin(PI * ramp(u, .75, 1.25)); stt(GP, -.86, -.35, .80, hp=-.02 - .20 * n_, hy=.10, cr=.03 + br(T), la=(.55, .0, 1.15, 0), ra=(.1, .1, .3, 0), face='sadsmile' if u < .6 else 'smile'); cup('cupc', GP, 'l'); m_ = math.sin(PI * ramp(u, 1.05, 1.55)); stt(J, .62, -.55, -.62, **W2, hy=-.20, hp=-.02 - .16 * m_, cr=br(T), face='soft' if u < 1. else 'smile'); cup('cupa', J, 'l'); cup('cupb', J, 'r'); cam((0, -5.5 + .15 * u, 1.72), (0, 0, 1.82), 46, key=.5, rim=.5); return dict(day=1, petal=.45)
@shot('p36', at('she knows my name') - .12)
def p36(T, u, d):                                   # her face in all four of them
    n = 4; i = min(3, int(u / d * 4)); se = ('spring', 'summer', 'autumn', 'winter')[i]; v = u - i * d / 4; park(se); st(HA, .10, -1.2, -.12, hy=[-.10, .06, -.06, .04][i], hr=[.10, -.08, .10, -.06][i] + .03 * math.sin(T * 5), hp=[.02, .05, .0, .04][i], cr=br(T) + .02 * math.exp(-v * 10), ra=(.62, -.42, 1.55, 0) if i in (0, 2) else (.1, .1, .3, 0), la=(.62, -.42, 1.55, 0) if i == 2 else (.1, .1, .3, 0), face=('smile', 'grin', 'shy', 'grin')[i]); icons(headp(HA, up=.60) + Vector((0, 0, -.06)), [float(j >= i) for j in range(4)], [1 + (.35 * math.exp(-v * 9) if j == i else 0) for j in range(4)], 1., .24); pcam((-.02, -4.0, 1.82), (.06, 0, 1.92), 39, key=.6, rim=.7); return dict(day=1, petal=.7 * (i == 0), leaf=.9 * (i == 2), snow=.8 * (i == 3))
@shot('p37', TOTAL - 2.42)
def p37(T, u, d): park('spring', city=.0); tableau(T - TOTAL); return dict(SPR)
REUSED['p33'] = [('p13', .25), ('p14', .75), ('p11', 1.05), ('p14', 1.75), ('p16b', .45), ('p16', .25)]    # made of pictures already drawn
if __name__ == '__main__': main()
