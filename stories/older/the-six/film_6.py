"""The Six (7 Dec 2026). python3 film_6.py lint | sheet | still s01:1.0 | render s01,s02"""
import sys, os, math, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from story import *
import story
import words_6 as WT
from words_6 import *
from props_six import *
init(WT, hl={'six', 'gods', 'stood', 'light', 'offering', 'gate', 'back', 'cracked', 'fake', 'faked', 'noticing', 'yawned', 'dimmer', 'cracks', 'footprints',
             'out', 'mural', 'kneeling', 'pointed', 'climb', "didn't", 'kneel', 'fire', 'brighter', 'emma', 'row', 'ten', 'city', 'snapped', 'stars', 'shrank',
             'masks', 'ordinary', 'baker', 'neighbour', 'teacher', 'cheered', 'never', 'real', 'truth', 'taken', 'alone', 'seventh', 'empty', 'colour', 'me', 'throne'})
story.STATIC = plaza_set
GOLDL = '#FFE27A'

def E(shc, env=None, **kw): return dict(env or DAY, shc=shc, **kw)
def P(o, **kw):
    """pop-style defaults: no blur, moderate bloom"""
    d = dict(dof=0, bloom=.2, tone='pop'); d.update(o); d.update(kw); return d
def stair_y(z): return 0. if z > -22. else float(min(9, math.floor(-22. - z) + 1))
def spot_on(b, p, t, k=1.):
    """warm shaft of light on one person: a glowing ring on the floor + sparkles drifting down"""
    if k <= 0: return
    b.add((p[0], .04, p[2]), (2.6 * k, .02, 2.6 * k), '#FFD97A', mesh=CYL, emis=.28, fog=.3)
    b.add((p[0], .05, p[2]), (1.5 * k, .02, 1.5 * k), '#FFEFC0', mesh=CYL, emis=.42, fog=.3)
    for i in range(10):
        f = (t * .35 + i * .1) % 1.; a = i * 2.4
        b.add((p[0] + math.cos(a) * .9, 6. - 5.6 * f, p[2] + math.sin(a) * .9), (.08, .08, .08), '#FFF2B0', mesh=SPH, emis=1.2, fog=.2)
def jake_kneel(b, t, arms_up=0., expr='neutral', head=None, p=JAKE): kneeler(b, p, 'me', t, 2, arms_up=arms_up, expr=expr, head=head)
def emma_kneel(b, t, arms_up=1., expr='neutral', head=None, thread=True):
    kneeler(b, EMMA, 'sis', t, 3, arms_up=arms_up, expr=expr, head=head)
    if thread and arms_up > .8:
        g = 'sun'; h = hand_pt(EMMA); beam(b, h, emblem(g), .075, TCOL[g], 1.15); orb(b, (h[0], h[1] + .12, h[2]), .13, '#FFF6D0', TCOL[g], 1.2)
def gods_look_at(p):
    return {n: max(-.45, min(.45, math.atan2(p[0] - THX[n], p[2] - TZ))) for n in ORDER}
def jglow(b, c, k, t):
    """Jake's own light: a gold orb with sparks orbiting it"""
    if k <= 0: return
    orb(b, c, .14 * k, '#FFFFFF', GOLDL, 1.6)
    for i in range(6):
        a = t * 4 + i * 1.05; b.add((c[0] + math.cos(a) * .45 * k, c[1] + math.sin(a * 1.3) * .2 * k, c[2] + math.sin(a) * .45 * k), (.06, .06, .06), GOLDL, mesh=SPH, emis=1.4, fog=.2)
STOPPER = (-12.0, 0., -8.)          # the man who stops serving
G1 = dict(p=(-3.2, 0., -18.5), look='bell'); G2 = dict(p=(0., 0., -18.8), look='n1'); G3 = dict(p=(3.2, 0., -18.5), look='teacher')

# ================================================================ cold open (0-5.3)
T_UP = at('stood up') - .06
@shot('s01', 0.)
def s01(T_, u, d):
    b = B(); cam = cam_on(JAKE, math.pi, 'full', side=-18, lift=1.0)
    cam['eye'] = (cam['eye'][0], cam['eye'][1] - u * .2, cam['eye'][2] + u * .5)
    crowd(b, T_, skip=[JAKE], cull=(cam['eye'], 2.4))
    sx, sy = squash(T_, .02); tmp = B(); char(tmp, JAKE, math.pi, 'me', expr='angry', arms={'l': (-.25, .25), 'r': (-.25, .25)}, head=(0, .12, 0), blink=blink(T_, 2)); xadd(b, tmp, JAKE, (sx, sy, sx))
    emma_kneel(b, T_, expr='shock', head=(.6, .1, 0))
    spot_on(b, JAKE, T_)
    return P(dict(dyn=b, cam=cam, env=E(JAKE)), title=('THE SIX', .05, 1.95, 300), punch=(.9, 1.06, (540, 900)))
@shot('s02', 1.15)
def s02(T_, u, d):
    b = B(); yl = gods_look_at(JAKE); k = ease(clamp((T_ - 1.3) / .3))
    gods_row(b, T_, yaw={n: yl[n] * k + (.5 if i % 2 else -.5) * (1 - k) for i, n in enumerate(ORDER)}, eyes=1. + 1.8 * k, core=1. + .4 * k)
    for n in ORDER: burst(b, god_head(n), T_, 1.62, TCOL[n], 8, 1.6, .3)
    cam = dict(eye=(1.0 + u * .6, TOP + 2.0, -23.5 + u * .4), tgt=(0, TOP + 6.2, -36.5), fov=62)
    return P(dict(dyn=b, cam=cam, env=E((0, TOP, -34))), shake=(1.62, .3, 12), punch=(1.62, 1.08, (540, 700)))
@shot('s03', at('today'))
def s03(T_, u, d):
    b = B(); st = at('stood') - .05
    crowd(b, T_, threads=1., skip=[JAKE], cull=(cam_on(JAKE, math.pi, 'medium', side=-28)['eye'], 1.6))
    if T_ < st: jake_kneel(b, T_, arms_up=0., expr='worried', head=(0, .2, 0))
    else:
        sx, sy = squash(T_, st + .3); h = hop(T_, st, .55, .3); tmp = B()
        char(tmp, (JAKE[0], h, JAKE[2]), math.pi, 'me', expr='angry' if T_ - st > .5 else 'shock', head=(0, .15, 0), blink=blink(T_, 2)); xadd(b, tmp, JAKE, (sx, sy, sx))
        burst(b, (JAKE[0], 1.2, JAKE[2]), T_, st + .05, GOLDL, 14, 1.6, .18)
    spot_on(b, JAKE, T_, pop(T_, st, .3))
    cam = cam_on(JAKE, math.pi, 'medium', side=-28, lift=.2)
    o = P(dict(dyn=b, cam=cam, env=E(JAKE)), shake=(st + .05, .35, 14), punch=(st + .05, 1.12, (540, 760)))
    if T_ >= st: o['flash'] = st + .02
    return o
# ================================================================ the six gods pop in (5.3-10)
GOD_T = [('fire', at('fire', 0)), ('storm', at('storm')), ('stone', at('stone')), ('sea', at('sea', 0)), ('sun', at('sun')), ('shadow', at('and shadow'))]
def god_shot(n, t0):
    def f(T_, u, d):
        b = B(); x = THX[n]; k = pop(T_, t0 + .06, .26)
        gods_row(b, T_, k={m: (k if m == n else 1.) for m in ORDER}, eyes={n: 1. + 1.5 * pop(T_, t0 + .3, .2)})
        burst(b, (x, TOP + 5.5, TZ + 1.), T_, t0 + .06, TCOL[n], 14, 3.2, .45)
        side = 1 if x <= 0 else -1
        cam = dict(eye=(x + side * 3.0 - side * u * .6, TOP + 3.2 + u * .3, TZ + 11.5 - u * .8), tgt=(x, TOP + 5.6, TZ), fov=50)
        return P(dict(dyn=b, cam=cam, env=E((x, TOP, TZ))), shake=(t0 + .08, .22, 9), bloom=.25)
    return f
for n, t0 in GOD_T: shot('g_' + n, t0 - .06)(god_shot(n, t0))
# ================================================================ the world and the rule (10-26.5)
@shot('s04', at('six thrones') - .06)
def s04(T_, u, d):
    b = B(); gods_row(b, T_); crowd(b, T_, threads=0., arms_up=.0)
    k = ease(u / d); cam = dict(eye=lerp((15, 3.0, 13), (11, 9.5, 9), k), tgt=lerp((0, 6, -30), (0, 8, -32), k), fov=56)
    return P(dict(dyn=b, cam=cam, env=E((0, 0, -14))))
@shot('s05', at('every morning', 0) - .06)
def s05(T_, u, d):
    b = B(); gods_row(b, T_); crowd(b, T_, threads=0., kneel_t=at('kneels') - .3, arms_up=0.)
    cam = dict(eye=(-15 + u * .5, 11.5, 11 - u * .5), tgt=(2, 0, -7), fov=52)
    return P(dict(dyn=b, cam=cam, env=E((0, 0, -6))))
ROWP = (-5.9, 0., -8.)
@shot('s06', at('every morning', 1) - .06)
def s06(T_, u, d):
    b = B(); t_l = at('light', 0) - .15; gr = clamp((T_ - t_l) / .55)
    cam = cam_on(ROWP, math.pi, 'full', side=-38, height=-.5, lift=.4)
    crowd(b, T_, grow=gr, threads=1. if gr > 0 else 0., arms_up=ease(clamp((T_ - at('give') + .3) / .4)), cull=(cam['eye'], 2.6))
    gods_row(b, T_)
    return P(dict(dyn=b, cam=cam, env=E(ROWP)), punch=(t_l + .1, 1.08, (540, 800)))
@shot('s07', at('it flows') - .06)
def s07(T_, u, d):
    b = B(); crowd(b, T_, pulses=True, cull=((-1.5, 0, 8.5), 2.2)); gods_row(b, T_, core=1. + .4 * math.sin(T_ * 6))
    cam = dict(eye=(-1.5, 1.9 + u * 1.6, 8.5 - u * .8), tgt=(-1, 6.5 + u * 2.5, -30), fov=56)
    return P(dict(dyn=b, cam=cam, env=E((0, 0, -10))), bloom=.25)
@shot('s08', at('they call') - .06)
def s08(T_, u, d):
    b = B(); crowd(b, T_, pulses=True); gods_row(b, T_, core=1.6 + .6 * math.sin(T_ * 9), eyes=1.6)
    x = THX['fire']; cam = dict(eye=(x + 2.5 - u * .5, TOP + 4.2, TZ + 10.5 - u * 1.2), tgt=(x, TOP + 6.2, TZ), fov=50)
    for n in ('fire', 'sun'): burst(b, emblem(n), T_, at('offering', 0), TCOL[n], 10, 1.4, .2)
    return P(dict(dyn=b, cam=cam, env=E((x, TOP, TZ))), label=('THE OFFERING', at('offering', 0) - .05), bloom=.25)
@shot('s09', at('and if you') - .06)
def s09(T_, u, d):
    b = B(); t_s = at('stop'); k = ease(clamp((T_ - t_s + .25) / .35))
    cam = cam_on(STOPPER, math.pi, 'full', side=-30, height=-.5, lift=.3)
    crowd(b, T_, skip=[STOPPER], cull=(cam['eye'], 2.6)); gods_row(b, T_)
    kneeler(b, STOPPER, 'k7', T_, 7, arms_up=1. - k, expr='worried', head=(.5 * k, 0, 0))
    h = hand_pt(STOPPER)
    if k < 1: beam(b, h, lerp(h, emblem('shadow'), 1 - k), .075, TCOL['shadow'], 1.1)
    return P(dict(dyn=b, cam=cam, env=E(STOPPER)), punch=(t_s + .05, 1.1, (540, 820)), sweat=((STOPPER[0] + .3, 1.5, STOPPER[2]), t_s + .2))
def march(T_, t0, t1):
    k = clamp((T_ - t0) / (t1 - t0)); x = -12.0 - 4.2 * k; return (x, 0., -8.), k
@shot('s10', at('the masked') - .06)
def s10(T_, u, d):
    b = B(); t0 = at('march') - .2; t1 = at('gate', 0) + .5; mp, k = march(T_, t0, t1); w = wp(k * 4.2)
    crowd(b, T_, skip=[STOPPER], cull=((-9.5, 0, -1.0), 2.8)); portal(b, T_)
    char(b, mp, -math.pi / 2, 'k7', walk=w, expr='worried', head=(.3, 0, 0), blink=blink(T_, 7))
    for o, lk, sd in ((-1.2, 'uncle', 1), (1.2, 'mail', 2)):
        gp = (mp[0] + .9, 0., mp[2] + o); pk = pop(T_, s10.t0 + .1 + sd * .15, .25)
        if pk > 0: tmp = B(); guard(tmp, gp, -math.pi / 2, T_, lk, walk=w + 1., seed=sd); xadd(b, tmp, gp, (pk, pk, pk))
    cam = dict(eye=(-9.5 - u * .3, 2.6, -1.0), tgt=(-15.5, 1.7, -8), fov=52)
    return P(dict(dyn=b, cam=cam, env=E(GATE)), label=('THE GUARDS', at('guards') - .05))
s10.t0 = at('the masked') - .06
@shot('s11', at('nobody') - .06)
def s11(T_, u, d):
    b = B(); t_in = at('nobody') + .25; k = clamp((T_ - t_in) / .5)
    portal(b, T_, flare=1.5 * math.exp(-max(T_ - t_in - .5, 0) * 4) * (T_ > t_in + .3))
    if k < 1:
        mp = (-16.2 - .8 * k, 0, -8.); tmp = B(); char(tmp, mp, -math.pi / 2, 'k7', walk=wp(k), expr='worried', head=(.5, 0, 0)); s_ = 1 - eo(k) * .85
        xadd(b, tmp, (GATE[0], 2.0, GATE[2]), (s_, s_, s_))
    burst(b, (GATE[0] + .3, 2.5, GATE[2]), T_, t_in + .5, '#E8D8FF', 16, 2.2, .25)
    for o, lk, sd in ((-1.2, 'uncle', 1), (1.2, 'mail', 2)): guard(b, (-15.0, 0., -8. + o * 1.4), -math.pi / 2 + o * .3, T_, lk, seed=sd)
    cam = dict(eye=(-10.8 - u * .3, 2.3, -3.8), tgt=(-16.8, 2.4, -8.2), fov=52)
    o = P(dict(dyn=b, cam=cam, env=E(GATE)), shake=(t_in + .5, .3, 10), bloom=.3)
    if T_ >= t_in + .45: o['flash'] = t_in + .5
    return o
# ================================================================ Jake's first Offering (26.5-46)
@shot('s12', at('my name') - .06)
def s12(T_, u, d):
    b = B(); cam = cam_on(JAKE, math.pi, 'medium', side=-24, height=-.5, lift=.25)
    crowd(b, T_, cull=(cam['eye'], 2.6)); gods_row(b, T_); jake_kneel(b, T_, arms_up=0., expr='worried', head=(.0, .15, 0)); emma_kneel(b, T_)
    cam['eye'] = (cam['eye'][0], cam['eye'][1], cam['eye'][2] - u * .25)
    return P(dict(dyn=b, cam=cam, env=E(JAKE)), label=('JAKE, 12', at('jake', 0) - .1))
@shot('s13', at('on my twelfth') - .06)
def s13(T_, u, d):
    b = B(); cam = cam_on(JAKE, math.pi, 'high', side=-32, lift=.6)
    crowd(b, T_, cull=(cam['eye'], 2.6)); gods_row(b, T_); jake_kneel(b, T_, arms_up=0., expr='neutral', head=(0, -.2, 0)); emma_kneel(b, T_)
    return P(dict(dyn=b, cam=cam, env=E(JAKE)))
JH = (JAKE[0], 1.75, JAKE[2] - .08)
@shot('s14', at('i raised') - .06)
def s14(T_, u, d):
    b = B(); cam = cam_on(JAKE, math.pi, 'medium', side=-58, height=-.5, lift=.15)
    crowd(b, T_, cull=(cam['eye'], 2.6)); gods_row(b, T_)
    au = ease(clamp((T_ - at('raised') + .1) / .4)); jake_kneel(b, T_, arms_up=au, expr='neutral', head=(0, -.25 * au, 0)); emma_kneel(b, T_)
    t_o = at('light', 1) - .1; k = pop(T_, t_o, .25); rise = eo(clamp((T_ - t_o - .2) / 1.2))
    orb(b, (JH[0], JH[1] + .2 + .8 * rise, JH[2] - .15 - .3 * rise), .2 * k, '#FFFBEA', GOLDL, 1.4)
    burst(b, (JH[0], JH[1] + .2, JH[2]), T_, t_o, GOLDL, 10, .8, .1)
    return P(dict(dyn=b, cam=cam, env=E(JAKE)))
@shot('s15', at('but my light') - .06)
def s15(T_, u, d):
    b = B(); cam = cam_on(JAKE, math.pi, 'medium', side=-62, height=-.5, lift=.15)
    crowd(b, T_, cull=(cam['eye'], 2.6)); gods_row(b, T_); emma_kneel(b, T_)
    t_b = at('came back') - .1; back = clamp((T_ - t_b) / .55); jake_kneel(b, T_, arms_up=1. - .6 * ease(back), expr='shock' if back > .2 else 'neutral', head=(0, -.1, 0))
    top = (JH[0], JH[1] + 1.0, JH[2] - .45); chest = (JAKE[0], 1.05, JAKE[2] - .28)
    if back < 1:
        wob = .06 * math.sin(T_ * 20) * (T_ > t_b - .5)
        c = lerp(top, chest, eo(back)); orb(b, (c[0] + wob, c[1], c[2]), .2 * (1 - .4 * back), '#FFFBEA', GOLDL, 1.4)
    burst(b, chest, T_, t_b + .55, GOLDL, 14, 1.1, .12)
    if T_ > t_b + .55: orb(b, chest, .14 * (.6 + .4 * math.sin(T_ * 8)), '#FFFBEA', GOLDL, 1.2)
    o = P(dict(dyn=b, cam=cam, env=E(JAKE)), punch=(t_b + .55, 1.12, (540, 900)))
    return o
@shot('s16', at('the stones') - .06)
def s16(T_, u, d):
    b = B(); t_c = at('cracked', 0); crowd(b, T_, cull=((JAKE[0] - 1.9, 0, JAKE[2] - 2.0), 1.2)); emma_kneel(b, T_)
    jake_kneel(b, T_, arms_up=.4, expr='shock' if T_ > t_c else 'worried', head=(0, .2, 0))
    k = eo(clamp((T_ - t_c + .1) / .3))
    if k > 0:
        for i in range(9):
            a = i / 9 * 2 * math.pi + .4; L = (.6 + .5 * math.sin(i * 3.1)) * k
            b.add((JAKE[0] + math.cos(a) * (.35 + L / 2), .035, JAKE[2] + math.sin(a) * (.35 + L / 2)), (L, .02, .06), '#FFE9A0', R=rotY(-a), emis=1.2 * (1.2 - .5 * clamp(T_ - t_c)), fog=.2)
    cam = dict(eye=(JAKE[0] - 1.9, .75, JAKE[2] - 2.1), tgt=(JAKE[0], .55, JAKE[2]), fov=58)
    o = P(dict(dyn=b, cam=cam, env=E(JAKE)), shake=(t_c, .35, 15), puffs=[((JAKE[0], .1, JAKE[2]), t_c, 1.)])
    if T_ >= t_c - .02: o['flash'] = t_c
    return o
@shot('s17', at('i hid') - .06)
def s17(T_, u, d):
    b = B(); cam = cam_on(JAKE, math.pi, 'medium', side=-20, height=-.5, lift=.3)
    crowd(b, T_, cull=(cam['eye'], 2.6)); gods_row(b, T_); emma_kneel(b, T_)
    look = .45 * math.sin((T_ - s17.t0) * 5) * (T_ > s17.t0 + .3)
    kneeler(b, JAKE, 'me', T_, 2, arms_up=0., expr='worried', head=(look, -.1, 0), lean=.1)
    return P(dict(dyn=b, cam=cam, env=E(JAKE)), sweat=((JAKE[0] + .3, 1.55, JAKE[2]), s17.t0 + .3))
s17.t0 = at('i hid') - .06
@shot('s18', at('my sister') - .06)
def s18(T_, u, d):
    b = B(); cam = cam_on(EMMA, math.pi, 'medium', side=30, height=-.5, lift=.25)
    crowd(b, T_, cull=(cam['eye'], 2.6)); gods_row(b, T_); jake_kneel(b, T_, arms_up=0., expr='worried'); emma_kneel(b, T_, expr='smile', head=(0, -.25, 0))
    return P(dict(dyn=b, cam=cam, env=E(EMMA)), label=('EMMA, 15', at('emma', 0) - .1))
@shot('s19', SIDE_T['emma1'] - .25)
def s19(T_, u, d):
    b = B(); cam = cam_on(((JAKE[0] + EMMA[0]) / 2, 0, (JAKE[2] + EMMA[2]) / 2), math.pi, 'medium', side=-12, height=-.5, dist=3.8)
    crowd(b, T_, cull=(cam['eye'], 2.6)); gods_row(b, T_)
    jake_kneel(b, T_, arms_up=0., expr='worried', head=(-.2, 0, 0))
    t0 = SIDE_T['emma1']; kneeler(b, EMMA, 'sis', T_, 3, arms_up=1., expr='angry', head=(.3, .1, 0), mouth=talk(T_, t0, t0 + SIDE['emma1']))
    h = hand_pt(EMMA); beam(b, h, emblem('sun'), .075, TCOL['sun'], 1.15)
    hd = (EMMA[0], 1.55, EMMA[2])
    return P(dict(dyn=b, cam=cam, env=E(EMMA)), bubbles=[('Fake it. Or they take you.', t0, t0 + SIDE['emma1'] + .25, (hd[0], hd[1] + .35, hd[2]), 'r')], nocap=True)
@shot('s20', at('so i faked') - .06)
def s20(T_, u, d):
    b = B(); cam = cam_on(JAKE, math.pi, 'full', side=-30, height=-.5, lift=.6)
    crowd(b, T_, cull=(cam['eye'], 2.6)); gods_row(b, T_); emma_kneel(b, T_)
    au = ease(clamp((T_ - at('faked') + .1) / .4)); jake_kneel(b, T_, arms_up=au, expr='worried', head=(.35 * math.sin(T_ * 4), -.1, 0))
    cam['eye'] = (cam['eye'][0], cam['eye'][1], cam['eye'][2] + u * .3)
    return P(dict(dyn=b, cam=cam, env=E(JAKE)), punch=(at('every morning', 2), 1.06, (540, 820)))
@shot('s21', at('and i started') - .06)
def s21(T_, u, d):
    b = B(); cam = cam_on(JAKE, math.pi, 'close', side=-25, height=-.5)
    crowd(b, T_, cull=(cam['eye'], 2.6)); gods_row(b, T_); emma_kneel(b, T_)
    jake_kneel(b, T_, arms_up=1., expr='angry' if T_ > at('noticing', 0) else 'neutral', head=(.3 * ease(clamp((T_ - at('noticing', 0)) / .3)), .05, 0))
    return P(dict(dyn=b, cam=cam, env=E(JAKE)), punch=(at('noticing', 0), 1.1, (540, 760)))
# ================================================================ the four clues (48-63.3)
YAWNER = (-8.8, 0., -11.)
C1 = ('A yawn makes\nthe gods dim', at('one') - .05)
@shot('s22', at('one') - .06)
def s22(T_, u, d):
    b = B(); cam = cam_on(YAWNER, math.pi, 'medium', side=-8, height=-.5, lift=.1)
    crowd(b, T_, skip=[YAWNER], cull=(cam['eye'], 2.6)); gods_row(b, T_)
    t_y = at('yawned') - .3; y = clamp((T_ - t_y) / .3) * clamp((t_y + 1.2 - T_) / .3)
    kneeler(b, YAWNER, 'bell', T_, 5, arms_up=1. - .5 * y, expr='neutral', head=(0, .35 * y, 0), mouth=.9 * y)
    o_ = char  # mouth open: redraw face with mouth param
    h = hand_pt(YAWNER); fl = 1. - .7 * y; beam(b, h, emblem('storm'), .075 * fl, TCOL['storm'], 1.1 * fl)
    o = P(dict(dyn=b, cam=cam, env=E(YAWNER)), clue=(C1[0], C1[1], at('two') - .05, 1))
    return o
@shot('s23', at('the gods got') - .06)
def s23(T_, u, d):
    b = B(); t_d = at('dimmer') - .1; k = ease(clamp((T_ - t_d) / .35)); flick = .25 * (int(T_ * 15) % 2) * (0 < T_ - t_d < .5)
    gods_row(b, T_, eyes=1.4 - 1.1 * k + flick, core=1.2 - 1.0 * k)
    cam = dict(eye=(0. + u * .3, TOP + 2.4, -24.5), tgt=(0, TOP + 6, -36.5), fov=58)
    return P(dict(dyn=b, cam=cam, env=E((0, TOP, -34), amb=DAY['amb'] * (1 - .15 * k))), clue=(C1[0], C1[1], at('two') - .05, 1))
def night_summit(T_):
    L = [((THX['fire'] + 3.5, TOP + 2.2, TZ + 3.), 9., (1.6, 1.0, .5)), ((THX['fire'] - 4, TOP + 3, TZ + 5), 9., (.4, .5, 1.0))]
    return night_env(L, .55)
C2 = ('Cracks, painted\nover every night', at('two') - .05)
@shot('s24', at('two') - .06)
def s24(T_, u, d):
    b = B(); x = THX['fire']; paint = clamp((T_ - at('painted') + .1) / 1.4)
    cracks(b, 'fire', 1., glow=1. - .85 * paint)
    for i in range(int(paint * 6)): b.add((x - .9 + i * .36, TOP + 6.0 - (i % 3) * .5, TZ - ST * .84 + .09), (.5, .9, .03), GODS['fire']['dark'])
    sp = (x + .7, TOP + 1.25 * ST + .0, TZ - .15)
    b.add((x + .7, TOP + 1.65, TZ - .05), (1.2, .1, 1.0), '#6B4A2E')                         # plank on the seat
    char(b, (x + .7, TOP + 1.7, TZ - .3), math.pi, 'n2', arms={'r': (-2.4 - .4 * math.sin(T_ * 9), .2)}, head=(0, .25, 0), expr='worried', blink=blink(T_, 4))
    b.add((x + 1.3, TOP + 1.95, TZ - .1), (.35, .4, .35), '#8A5A34', mesh=CYL); b.add((x + 1.3, TOP + 2.18, TZ - .1), (.3, .05, .3), GODS['fire']['dark'], mesh=CYL)
    b.add((x + 2.6, TOP + 1.0, TZ + 1.8), (.3, .3, .3), '#FFB050', mesh=SPH, emis=1.2, fog=.3); b.add((x + 2.6, TOP + .45, TZ + 1.8), (.1, .9, .1), '#5A4A3A', mesh=CYL)
    cam = dict(eye=(x + 3.2 - u * .5, TOP + 3.0, TZ + 7.5 - u * .6), tgt=(x + .2, TOP + 4.6, TZ - 1.0), fov=52)
    return P(dict(dyn=b, cam=cam, env=night_summit(T_)), tone='night', clue=(C2[0], C2[1], at('three', 1) - .05, 2), bloom=.35)
C3 = ('Footprints going\nOUT of the gate', at('three', 1) - .05)
@shot('s25', at('three', 1) - .06)
def s25(T_, u, d):
    b = B(); portal(b, T_)
    cam = dict(eye=(-31.0 + u * .8, 2.4, -7.0), tgt=(-17, 2.2, -8.2), fov=50)
    footprints(b, T_, at('footprints') - .2)
    return P(dict(dyn=b, cam=cam, env=E(GATE)), clue=(C3[0], C3[1], at('and four') - .05, 3))
@shot('s26', at('there were') - .06)
def s26(T_, u, d):
    b = B(); portal(b, T_); footprints(b, T_, s26.t0 + .1, n=16)
    cam = dict(eye=(-16.4, 1.7 - u * .2, -5.6), tgt=(-26.5, .1, -8.4), fov=55)
    return P(dict(dyn=b, cam=cam, env=E((-21, 0, -8))), clue=(C3[0], C3[1], at('and four') - .05, 3), punch=(at('going out') + .05, 1.1, (540, 1000)))
s26.t0 = at('there were') - .06
MP = lambda T_: (MX + .8, 0., 2.0 - (T_ - at('and four')) * 1.1)
@shot('s27', at('and four') - .06)
def s27(T_, u, d):
    b = B(); jp = MP(T_); char(b, jp, math.pi, 'me', walk=wp((T_ - at('and four')) * 1.1), expr='neutral', head=bob(T_), blink=blink(T_, 2))
    for i, (lk, x, z, yw) in enumerate((('k5', MX - 2.6, -1., 0.), ('mom', MX + 2.9, 3.5, math.pi), ('old', MX - 3.6, 6., .5), ('k6', MX + 3.0, -4., -.8), ('n1', MX - 2.4, 9, math.pi))):
        char(b, (x, 0, z + math.sin(T_ * .7 + i) * .4), yw, lk, walk=T_ * 6 + i, swing=.5, head=bob(T_, i), blink=blink(T_, i))
    cam = dict(eye=(MX + 2.6, 2.9, 9.5 - u * .6), tgt=(MX + .3, 2.2, -8), fov=52)
    return P(dict(dyn=b, cam=cam, env=E((MX, 0, 0)), decals=[(mural_img(), MURAL_QUAD)]), clue=('An old mural\nin the market', at('and four') - .05, at('six ordinary', 0) - .05, 4))
@shot('s28', at('six ordinary', 0) - .06)
def s28(T_, u, d):
    b = B(); k = ease(u / d)
    cam = dict(eye=lerp((MX, 3.3, 3.5), (MX - 1.2, 3.0, .5), k), tgt=lerp((MX, 3.3, -12.6), (MX - 1.6, 3.0, -12.6), k), fov=48)
    return P(dict(dyn=b, cam=cam, env=E(MURAL), decals=[(mural_img(), MURAL_QUAD)]), clue=('Six ordinary people\nKNEELING to a crowd', at('six ordinary', 0) - .05, at("but i wasn't") - .05, 4))
# ================================================================ mid-point: the Six notice (63.3-81)
@shot('s29', at("but i wasn't") - .06)
def s29(T_, u, d):
    b = B(); t_t = at('only one') - .1; yw = gods_look_at(JAKE); k = ease(clamp((T_ - t_t) / .25))
    gods_row(b, T_, yaw={n: (yw[n] * k if n == 'fire' else 0.) for n in ORDER}, eyes={'fire': 1. + 2.2 * k})
    burst(b, god_head('fire'), T_, t_t + .25, TCOL['fire'], 12, 1.6, .3)
    x = THX['fire']; cam = dict(eye=(x + 1.2, TOP + 3.0, TZ + 9.0 - u * .7), tgt=(x, TOP + 6.6, TZ), fov=46)
    return P(dict(dyn=b, cam=cam, env=E((x, TOP, TZ))), punch=(t_t + .25, 1.14, (540, 700)), shake=(t_t + .25, .3, 10))
@shot('s30', at('the next morning') - .06)
def s30(T_, u, d):
    b = B(); t_s = at('stood up', 1) - .15; st = T_ >= t_s
    gods_row(b, T_, pose={'fire': 'stand'} if st else None, yaw={'fire': .1}, eyes={'fire': 2.2})
    if st:
        sx, sy = squash(T_, t_s + .05, .25)
    crowd(b, T_, cull=((2, 0, 11), 2.)); jake_kneel(b, T_, arms_up=1., expr='shock' if st else 'worried')
    burst(b, god_head('fire', True), T_, t_s, TCOL['fire'], 14, 2.5, .4)
    cam = dict(eye=(2. + u * .3, 2.4, 11.0), tgt=(-2.0, 8.5, -30), fov=56)
    o = P(dict(dyn=b, cam=cam, env=E((0, 0, -10))), shake=(t_s + .05, .4, 16), puffs=[((THX['fire'], TOP + .2, TZ + 2.), t_s + .05, 2.5)])
    if T_ >= t_s: o['flash'] = t_s + .02
    return o
@shot('s31', at('and pointed') - .06)
def s31(T_, u, d):
    b = B(); x = THX['fire']; ar = 1.5 * ease(clamp((T_ - at('pointed') + .1) / .25))
    gods_row(b, T_, pose={'fire': 'stand'}, ar={'fire': ar}, yaw={'fire': .12}, eyes={'fire': 2.2})
    crowd(b, T_, skip=[JAKE]); jake_kneel(b, T_, arms_up=0., expr='shock', head=(0, .4, 0)); spot_on(b, JAKE, T_, pop(T_, at('at me') - .1, .25)); emma_kneel(b, T_, head=(0, .3, 0))
    cam = dict(eye=(x + 2.2, TOP + 9.6, TZ + 1.0), tgt=(JAKE[0], 0.5, JAKE[2]), fov=24 - u * 3)
    return P(dict(dyn=b, cam=cam, env=E((2, 0, -10))), punch=(at('at me') - .05, 1.15, (540, 1100)))
@shot('s32', SIDE_T['god1'] - .3)
def s32(T_, u, d):
    b = B(); x = THX['fire']; t0 = SIDE_T['god1']
    gods_row(b, T_, pose={'fire': 'stand'}, ar={'fire': 1.5}, yaw={'fire': .12}, eyes={'fire': 2.4 + .6 * math.sin(T_ * 12)})
    crowd(b, T_, threads=.8)
    cam = dict(eye=(x + 3.4, TOP + 1.4, TZ + 9.8 - u * .4), tgt=(x - .3, TOP + 6.6, TZ + 1.0), fov=58)
    hd = god_head('fire', True)
    return P(dict(dyn=b, cam=cam, env=E((x, TOP, TZ))), bubbles=[('YOU. Boy. Come up here.', t0, t0 + SIDE['god1'] + .3, (hd[0] + .5, hd[1] + .9, hd[2]), 'r')], nocap=True,
             shake=(t0 + .05, .25, 8))
def climb_pos(T_):
    t0 = at('the whole city', 1) - .1; t1 = SIDE_T['god2'] - .3; c = clamp((T_ - t0) / (t1 - t0))
    z = -21.4 - c * (31.9 - 21.4); x = 0. if z > -30.5 else -2.6 * clamp((-30.5 - z) / 1.4)
    st_ = stair_y(z); yy = st_ + .18 * abs(math.sin(c * 9 * math.pi)) if z < -22 else 0.
    return (x, yy, z), c
def city_watch(b, T_, cull=None):
    crowd(b, T_, threads=0., arms_up=0., cull=cull)
@shot('s33', at('the whole city', 1) - .06)
def s33(T_, u, d):
    b = B(); jp, c = climb_pos(T_); char(b, jp, math.pi, 'me', walk=wp(c * 14), expr='worried', head=bob(T_))
    city_watch(b, T_); gods_row(b, T_, pose={'fire': 'stand'}, eyes={'fire': 2.})
    for o, g in ((-3, G1), (0, G2), (3, G3)): guard(b, g['p'], 0., T_, g['look'], seed=o)
    cam = dict(eye=(15.5 - u * .6, 5.5, -11.5), tgt=(0, 3.5, -24), fov=52)
    return P(dict(dyn=b, cam=cam, env=E((0, 0, -20))))
@shot('s34', at('two hundred') - .06)
def s34(T_, u, d):
    b = B(); jp, c = climb_pos(T_); char(b, jp, math.pi, 'me', walk=wp(c * 14), expr='worried', head=bob(T_))
    gods_row(b, T_, pose={'fire': 'stand'}, eyes={'fire': 2.})
    cam = dict(eye=(jp[0] + .9, jp[1] + 1.2, jp[2] + 3.4), tgt=(jp[0] - .6, jp[1] + 5.0, jp[2] - 10), fov=55)
    return P(dict(dyn=b, cam=cam, env=E(jp)))
@shot('s35', at('my heart') - .06)
def s35(T_, u, d):
    b = B(); jp, c = climb_pos(T_); char(b, jp, math.pi, 'me', walk=wp(c * 14), expr='worried', head=(0, .2, 0), blink=blink(T_, 2))
    gods_row(b, T_, pose={'fire': 'stand'}, eyes={'fire': 2.})
    cam = cam_on(jp, math.pi, 'medium', side=15, lift=.5); city_watch(b, T_)
    beat = at('pounded') - .1
    return P(dict(dyn=b, cam=cam, env=E(jp)), punch=(beat, 1.07, (540, 800)), sweat=((jp[0] + .3, jp[1] + 2.0, jp[2]), at('my heart') + .1))
@shot('s36', SIDE_T['god2'] - .3)
def s36(T_, u, d):
    b = B(); t0 = SIDE_T['god2']; gods_row(b, T_, pose={'fire': 'stand'}, ar={'fire': .6}, yaw={'fire': .05}, eyes={'fire': 2.4})
    char(b, JTOP, math.pi, 'me', expr='worried', head=(0, .35, 0), blink=blink(T_, 2))
    hd = god_head('fire', True); cam = dict(eye=(JTOP[0] + 1.3, TOP + 1.9, JTOP[2] + 2.4), tgt=(hd[0], hd[1] - 1.0, hd[2]), fov=60)
    return P(dict(dyn=b, cam=cam, env=E(JTOP)), bubbles=[('Kneel. In front of everyone.', t0, t0 + SIDE['god2'] + .4, (hd[0] + .3, hd[1] + .9, hd[2]), 'l')], nocap=True)
@shot('s37', at("i didn't") - .06)
def s37(T_, u, d):
    b = B(); t_k = at('kneel') - .1; gods_row(b, T_, pose={'fire': 'stand'}, eyes={'fire': 2.4})
    sx, sy = squash(T_, t_k, .18); tmp = B(); char(tmp, JTOP, math.pi, 'me', expr='angry', head=(0, .1, 0), arms={'l': (-.15, .5), 'r': (-.15, .5)}); xadd(b, tmp, JTOP, (sx, sy, sx))
    city_watch(b, T_)
    cam = cam_on(JTOP, math.pi, 'low', side=-25)
    o = P(dict(dyn=b, cam=cam, env=E(JTOP)), punch=(t_k, 1.12, (540, 800)), shake=(t_k, .25, 10))
    if T_ >= t_k: o['flash'] = t_k
    return o
# ================================================================ the revolution (81-119)
FIRE_H = lambda: (THX['fire'], TOP + 5.6, TZ + 3.6)
@shot('s38', at('the fire god', 1) - .06)
def s38(T_, u, d):
    b = B(); t_r = at('roared') - .1; t_b = at('blasted') - .1; a = 1.4 * ease(clamp((T_ - t_r) / .3))
    gods_row(b, T_, pose={'fire': 'stand'}, ar={'fire': a}, eyes={'fire': 3.0}, core={'fire': 2.2})
    char(b, JTOP, math.pi, 'me', expr='angry', head=(0, .2, 0))
    if T_ > t_b:
        k = eo(clamp((T_ - t_b) / .3)); h = FIRE_H(); tgt = (0., 1.5, -6.)
        q = lerp(h, tgt, k); beam(b, h, q, .5, '#FF7A2A', 1.4); beam(b, h, q, .25, '#FFE0A0', 1.6)
        for i in range(8): f = (T_ * 2.5 + i / 8) % 1. * k; c = lerp(h, tgt, f); orb(b, c, .3, '#FFE0A0', '#FF5A1A', 1.4)
    burst(b, god_head('fire', True), T_, t_r, '#FF5A1A', 14, 2.2, .35)
    cam = dict(eye=(9.5 - u * .5, TOP + 4.8, -25.5), tgt=(-2.5, TOP + 4.0, -33.5), fov=54)
    return P(dict(dyn=b, cam=cam, env=E(JTOP)), shake=(t_r, .5, 14), bloom=.3)
@shot('s39', at('into our') - .06)
def s39(T_, u, d):
    b = B(); pl = .5 + .5 * math.sin(T_ * 7)
    crowd(b, T_, thr_col='#FF6A2A', pull=.8 + .2 * pl, pulses=True)
    gods_row(b, T_, pose={'fire': 'stand'}, ar={'fire': 1.4}, core=2.0, eyes=2.2)
    h = FIRE_H(); beam(b, h, (0., 1.5, -6.), .45, '#FF7A2A', 1.4)
    cam = dict(eye=(-13 + u * .6, 9.5, 10), tgt=(0, 1, -9), fov=54)
    return P(dict(dyn=b, cam=cam, env=E((0, 0, -6))), shake=(s39.t0, d, 5), bloom=.28)
s39.t0 = at('into our') - .06
@shot('s40', at('but my light', 1) - .06)
def s40(T_, u, d):
    b = B(); t_br = at('brighter') - .15; k = .7 + 1.0 * ease(clamp((T_ - at('it burned')) / .6))
    gods_row(b, T_, pose={'fire': 'stand'}, ar={'fire': 1.4}, eyes={'fire': 2.6})
    char(b, JTOP, math.pi, 'me', expr='angry', head=(0, .15, 0), arms={'l': (-.3, .6), 'r': (-.3, .6)})
    jglow(b, (JTOP[0], TOP + 1.2, JTOP[2] - .35), k, T_)
    burst(b, (JTOP[0], TOP + 1.2, JTOP[2] - .3), T_, t_br, GOLDL, 18, 2.6, .3)
    if T_ > t_br: b.add((JTOP[0], TOP + .05, JTOP[2]), (3.0, .02, 3.0), '#FFE9A0', mesh=CYL, emis=.7, fog=.3)
    cam = cam_on(JTOP, math.pi, 'low', side=-65, lift=.1)
    o = P(dict(dyn=b, cam=cam, env=E(JTOP)), punch=(t_br, 1.12, (540, 900)), shake=(t_br, .3, 12), bloom=.3)
    if T_ >= t_br: o['flash'] = t_br
    return o
s40.t0 = at('but my light', 1) - .06
EMMA_UP = at('emma stood') + .25
def emma_stand(b, T_, look_up=True):
    if T_ < EMMA_UP: emma_kneel(b, T_, expr='angry', head=(0, .3, 0)); return
    sx, sy = squash(T_, EMMA_UP + .28); h = hop(T_, EMMA_UP, .6, .3); tmp = B()
    char(tmp, (EMMA[0], h, EMMA[2]), math.pi, 'sis', expr='angry', head=(0, .45 if look_up else 0, 0), arms={'r': (-2.9, .3)} if T_ > EMMA_UP + .25 else None, blink=blink(T_, 3))
    xadd(b, tmp, EMMA, (sx, sy, sx))
@shot('s41', at('and down') - .06)
def s41(T_, u, d):
    b = B(); cam = cam_on(EMMA, math.pi, 'high', side=-30, lift=.6)
    crowd(b, T_, thr_col='#FF6A2A', pull=.8, cull=(cam['eye'], 2.6)); jake_spot = None
    emma_stand(b, T_); burst(b, (EMMA[0], 1.2, EMMA[2]), T_, EMMA_UP, '#FFFFFF', 12, 1.4, .15)
    o = P(dict(dyn=b, cam=cam, env=E(EMMA)), punch=(EMMA_UP, 1.1, (540, 800)), puffs=[((EMMA[0], .1, EMMA[2]), EMMA_UP + .28, 1.)])
    return o
@shot('s42', SIDE_T['emma2'] - .25)
def s42(T_, u, d):
    b = B(); t0 = SIDE_T['emma2']; cam = cam_on(EMMA, math.pi, 'low', side=-20)
    crowd(b, T_, thr_col='#FF6A2A', pull=.8, cull=(cam['eye'], 2.6)); emma_stand(b, T_)
    hd = (EMMA[0], 2.05, EMMA[2])
    return P(dict(dyn=b, cam=cam, env=E(EMMA)), bubbles=[("Jake! I'm with you!", t0, t0 + SIDE['emma2'] + .25, hd, 'r')], nocap=True)
STAND = at('then one') - .1
@shot('s43', at('then one') - .06)
def s43(T_, u, d):
    b = B(); cam = dict(eye=(-4.5, 1.7, 7.0), tgt=(3.0, 1.2, -5.5), fov=54)
    crowd(b, T_, thr_col='#FF6A2A', pull=.6, stand_t=STAND, stand_from=(EMMA[0], EMMA[2]), stand_rate=.11, cull=(cam['eye'], 2.6)); emma_stand(b, T_, False)
    return P(dict(dyn=b, cam=cam, env=E((0, 0, -4))))
@shot('s44', at('then ten') - .06)
def s44(T_, u, d):
    b = B(); crowd(b, T_, thr_col='#FF6A2A', pull=.6, stand_t=STAND, stand_from=(EMMA[0], EMMA[2]), stand_rate=.11); emma_stand(b, T_, False)
    gods_row(b, T_, pose={'fire': 'stand'}, eyes={'fire': 2.})
    cam = dict(eye=(13, 10.5, 9), tgt=(1, 0, -6), fov=54)
    return P(dict(dyn=b, cam=cam, env=E((0, 0, -4))), shake=(s44.t0 + .1, .2, 6))
s44.t0 = at('then ten') - .06
@shot('s45', at('then the whole') - .06)
def s45(T_, u, d):
    b = B(); crowd(b, T_, thr_col='#FF6A2A', pull=.6, stand_t=STAND, stand_from=(EMMA[0], EMMA[2]), stand_rate=.11, cheer=True); emma_stand(b, T_, False)
    gods_row(b, T_, pose={'fire': 'stand'}, eyes={'fire': 2.})
    char(b, JTOP, 0., 'me', expr='happy', arms={'l': (-.4, .4), 'r': (-.4, .4)}); jglow(b, (JTOP[0], TOP + 1.2, JTOP[2] + .35), 1.4, T_)
    cam = dict(eye=(JTOP[0] - 2.2, TOP + 3.0, JTOP[2] - 4.0), tgt=(0, 0, -3), fov=56)
    return P(dict(dyn=b, cam=cam, env=E((0, 0, -6), env=GOLD)), tone='pop')
SNAP = at('snapped') - .25
@shot('s46', at('every thread') - .06)
def s46(T_, u, d):
    b = B(); crowd(b, T_, stand_t=STAND, stand_from=(EMMA[0], EMMA[2]), stand_rate=.11, snap=SNAP, cheer=True); emma_stand(b, T_, False)
    gods_row(b, T_, pose={'fire': 'stand'}, eyes=1.2 - .6 * clamp(T_ - SNAP))
    cam = dict(eye=(-7 + u * .6, 4.5, 9), tgt=(0, 3.5, -16), fov=56)
    o = P(dict(dyn=b, cam=cam, env=E((0, 0, -6), env=GOLD)), shake=(SNAP + .7, .25, 8), bloom=.28)
    return o
@shot('s47', at('the plaza lit') - .06)
def s47(T_, u, d):
    b = B(); crowd(b, T_, stand_t=STAND, stand_from=(EMMA[0], EMMA[2]), stand_rate=.11, snap=SNAP, cheer=True, glow=1.6); emma_stand(b, T_, False)
    orb(b, (EMMA[0], 1.25, EMMA[2] - .25), .25, '#FFF6D0', '#FFD45A', 1.3)
    gods_row(b, T_, pose={'fire': 'stand'}, eyes=.5, core=.3)
    k = ease(u / d); cam = dict(eye=lerp((14, 14, 12), (9, 17, 8), k), tgt=(0, 0, -5), fov=55)
    return P(dict(dyn=b, cam=cam, env=E((0, 0, -6), env=dict(GOLD, amb=.5, sun=(1.0, .7, .45)))), bloom=.32)
CRK = at('cracked', 1) - .05
@shot('s48', at('the six thrones') - .06)
def s48(T_, u, d):
    b = B(); k = eo(clamp((T_ - CRK + .15) / .35))
    gods_row(b, T_, pose={'fire': 'stand'}, eyes=.6 - .4 * k, core=.3, yaw={n: .1 * math.sin(T_ * 30) * k for n in ORDER})
    for n in ORDER: cracks(b, n, k, 1.2)
    for n in ORDER: burst(b, emblem(n), T_, CRK, '#FFFFFF', 10, 2.5, .3)
    cam = dict(eye=(0 + u * .4, TOP + 2.4, -23.5), tgt=(0, TOP + 5.5, -36.5), fov=64)
    o = P(dict(dyn=b, cam=cam, env=E((0, TOP, -34), env=GOLD)), shake=(CRK, .6, 22), punch=(CRK, 1.1, (540, 800)))
    if T_ >= CRK: o['flash'] = CRK
    return o
SHR = at('shrank') - .15
def six_small(b, T_, k=1., mask_t=None):
    for i, n in enumerate(ORDER):
        x = THX[n] * .42; p = (x, TOP, -33.4 - abs(x) * .1)
        kk = pop(T_, SHR + .1 + i * .04, .25) * k
        if kk > 0: shrunk(b, n, p, -x * .04, T_, expr='shock' if mask_t and T_ < mask_t + .8 else 'worried', k=kk)
        if mask_t is not None: mask(b, n, (p[0] + .15, TOP + 1.75, p[2] + .45), T_, mask_t + i * .07, i * .7)
@shot('s49', at('and the gods') - .06)
def s49(T_, u, d):
    b = B(); ks = 1. - eo(clamp((T_ - SHR) / .35))
    for n in ORDER: cracks(b, n, 1., .9)
    if ks > 0: gods_row(b, T_, pose={'fire': 'stand'}, k={n: ks for n in ORDER}, eyes=.4)
    six_small(b, T_)
    for n in ORDER: burst(b, (THX[n] * .42, TOP + 1.2, -33.4), T_, SHR + .1, TCOL[n], 10, 1.4, .2)
    cam = dict(eye=(0, TOP + 2.6, -26.0), tgt=(0, TOP + 2.4, -35), fov=58)
    return P(dict(dyn=b, cam=cam, env=E((0, TOP, -33), env=GOLD)), puffs=[((THX[n] * .42, TOP + .3, -33.4), SHR + .1, 1.4) for n in ORDER])
MSK = at('masks fell') - .2
@shot('s50', at('their masks') - .06)
def s50(T_, u, d):
    b = B();
    for n in ORDER: cracks(b, n, 1., .9)
    six_small(b, T_, mask_t=MSK)
    cam = dict(eye=(-1.6, TOP + 1.6, -29.2), tgt=(-.6, TOP + 1.1, -33.6), fov=54)
    return P(dict(dyn=b, cam=cam, env=E((0, TOP, -33), env=GOLD)), shake=(MSK + .45, .2, 6))
@shot('s51', at('six ordinary', 1) - .06)
def s51(T_, u, d):
    b = B()
    for n in ORDER: cracks(b, n, 1., .9)
    six_small(b, T_, mask_t=MSK)
    char(b, (JTOP[0] + 2.4, TOP, -30.9), math.pi, 'me', expr='neutral', head=bob(T_)); jglow(b, (JTOP[0] + 2.4, TOP + 1.2, -31.25), .6, T_)
    cam = dict(eye=(5.5 - u * .4, TOP + 2.2, -27.2), tgt=(-.4, TOP + 1.1, -33.5), fov=56)
    return P(dict(dyn=b, cam=cam, env=E((0, TOP, -33), env=GOLD)))
@shot('s52', SIDE_T['god3'] - .3)
def s52(T_, u, d):
    b = B(); t0 = SIDE_T['god3']
    for n in ORDER: cracks(b, n, 1., .9)
    six_small(b, T_, mask_t=MSK)
    p = (THX['fire'] * .42, TOP, -33.4 - abs(THX['fire'] * .42) * .1)
    cam = cam_on(p, -THX['fire'] * .42 * .04, 'medium', side=18, lift=.1)
    return P(dict(dyn=b, cam=cam, env=E(p, env=GOLD)), bubbles=[('We were... just people.', t0, t0 + SIDE['god3'] + .3, (p[0], p[1] + 2.15, p[2]), 'r')], nocap=True)
DROP = at('dropped') - .1; UNMASK = at('pulled off') - .15
def guards3(b, T_, drop=True):
    for i, g in enumerate((G1, G2, G3)):
        guard(b, g['p'], 0., T_, g['look'], spear_drop=DROP + i * .08 if drop else None, mask_off=UNMASK + i * .1 if drop else None, seed=i, expr='smile' if T_ > UNMASK + .6 else 'neutral')
@shot('s53', at('the guards') - .06)
def s53(T_, u, d):
    b = B(); guards3(b, T_)
    crowd(b, T_, stand_t=0., stand_from=(0, 0), stand_rate=0., cheer=False, glow=1.2)
    cam = dict(eye=(0.6, 2.3, -13.6), tgt=(0, 1.3, -18.6), fov=56)
    return P(dict(dyn=b, cam=cam, env=E((0, 0, -18), env=GOLD)), shake=(DROP + .3, .2, 7))
def guard_close(name, g, lab, t_l, extra=None):
    def f(T_, u, d):
        b = B(); guards3(b, T_)
        if extra: extra(b, g)
        cam = cam_on(g['p'], 0., 'medium', side=(-15 if g['p'][0] < 0 else 15))
        return P(dict(dyn=b, cam=cam, env=E(g['p'], env=GOLD)), label=(lab, t_l), punch=(t_l, 1.06, (540, 800)))
    return f
def chef_hat(b, g): x, y, z = g['p']; b.add((x, 2.25, z), (.5, .45, .5), '#FFFFFF', mesh=CYL); b.add((x, 2.5, z), (.62, .25, .62), '#FFFFFF', mesh=SPH)
shot('s54', at('the baker') - .06)(guard_close('s54', G1, 'THE BAKER', at('baker') - .05, chef_hat))
shot('s55', at('our neighbour') - .06)(guard_close('s55', G2, 'OUR NEIGHBOUR', at('neighbour') - .05))
shot('s56', at("emma's teacher") - .06)(guard_close('s56', G3, "EMMA'S TEACHER", at("emma's") - .05))
CHEER = at('cheered') - .1
@shot('s57', at('the city cheered') - .06)
def s57(T_, u, d):
    b = B(); crowd(b, T_, stand_t=0., stand_from=(0, 0), stand_rate=0., cheer=True, glow=1.4); guards3(b, T_)
    for i, n in enumerate(ORDER):
        tb = CHEER + i * .18; burst(b, (-12 + i * 5, 14 + (i % 2) * 3, -10), T_, tb, GODS[n]['glow'], 16, 3.2, .4, .7)
    for n in ORDER: cracks(b, n, 1., .6)
    cam = dict(eye=(-2, 3.5, 12 - u * .5), tgt=(0, 6, -14), fov=58)
    return P(dict(dyn=b, cam=cam, env=E((0, 0, -6), env=GOLD)), bloom=.28)
# ================================================================ the twist: fast blue flashback (119-131)
def replay(name, uu, extra=None):
    def f(T_, u, d):
        s = [x for x in SH if x['name'] == name][0]; T2 = s['t0'] + uu + u * .5
        o = dict(FN[name](T2, T2 - s['t0'], s['t1'] - s['t0'])); o['fx'] = 'blue'
        for k_ in ('bubbles', 'label', 'clue', 'punch', 'shake', 'flash', 'title', 'puffs', 'sweat'): o.pop(k_, None)
        o['nocap'] = False
        if extra: o.update(extra(T_, u, d))
        return o
    return f
TW = at('because') - .06
shot('f1', TW)(replay('s49', .9, lambda T_, u, d: dict(flash=TW + .02, punch=(TW + .05, 1.1, (540, 800)))))
shot('f2', at('their power') - .06)(replay('s07', .6))
shot('f3', at('the cracks') - .06)(replay('s24', 2.6))
shot('f4', at('the mural') - .06)(replay('s28', 2.2))
OUT_T = at('and the people') - .06
@shot('f5', OUT_T)
def f5(T_, u, d):
    b = B(); portal(b, T_); footprints(b, T_, -10)
    k = clamp((T_ - OUT_T - .3) / 3.0); mp = (-17.6 - 5.5 * k, 0, -8.)
    if T_ > OUT_T + .3: char(b, mp, -math.pi / 2, 'k7', walk=wp(k * 5.5), expr='worried', head=(.3 * math.sin(T_ * 2), 0, 0))
    guard(b, (-18.8, 0, -10.6), -.4, T_, 'uncle', seed=1)
    cam = dict(eye=(-23.5, 2.6, -1.2), tgt=(-18.5, 1.6, -8.4), fov=55)
    return P(dict(dyn=b, cam=cam, env=E(GATE)), fx='blue', label=('WALKED OUT', at('walked') - .1))
@shot('f6', at('and were told') - .06)
def f6(T_, u, d):
    b = B(); k = clamp((T_ - OUT_T - .3) / 3.0 + (T_ - at('and were told')) * 0.)
    mp = (-23.0 - (T_ - at('and were told')) * 1.4, 0, -8.)
    char(b, mp, -math.pi / 2, 'k7', walk=wp((T_ - OUT_T) * 1.4), expr='sad', head=(-.4, 0, 0))
    guard(b, (-20.5, 0, -9.0), -math.pi / 2 + .3, T_, 'uncle', seed=1)
    b.add((-20.1, 1.45, -8.7), (.7, .12, .12), '#7E8696', R=rotY(.3))
    footprints(b, T_, -10)
    cam = dict(eye=(-18.4, 2.2, -4.2), tgt=(-26, 1.4, -8.5), fov=52)
    return P(dict(dyn=b, cam=cam, env=E((-22, 0, -8))), fx='blue')
# ================================================================ the sting: the seventh throne (131-150)
def night_plaza():
    L = [((-8, 3, -6), 14., (1.4, 1.0, .55)), ((8, 3, -6), 14., (1.4, 1.0, .55)), ((0, 3, 4), 14., (1.2, .9, .5)), ((0, TOP + 3, -36), 14., (.6, .7, 1.2)),
         ((JTOP[0], TOP + 2.5, JTOP[2] + 1), 6., (.55, .45, .3)), ((0, TOP + 4, -40), 9., (.7, .55, .3))]
    return night_env(L, .38)
def lanterns(b, T_):
    for i in range(10):
        x = -12 + i * 2.7; y = 4.2 + .3 * math.sin(i * 1.7 + T_)
        b.add((x, y, -6 + (i % 3) * 5), (.45, .55, .45), ['#FF9A3A', '#FFD45A', '#FF6A6A'][i % 3], mesh=SPH, emis=1.2, fog=.3)
    for k in range(-6, 7): b.add((k * 2.2, 4.6 + .25 * math.cos(k), -1.), (.12, .12, .12), ROOF_C[k % 6], mesh=SPH, emis=.9)
@shot('n1', at('that night') - .06)
def n1(T_, u, d):
    b = B(); crowd(b, T_, stand_t=0., stand_from=(0, 0), stand_rate=0., cheer=True, glow=1.2); lanterns(b, T_)
    for n in ORDER: cracks(b, n, 1., .3)
    char(b, JTOP, 0., 'me', expr='neutral', head=(0, -.25, 0)); jglow(b, (JTOP[0], TOP + 1.2, JTOP[2] + .35), .5, T_)
    cam = dict(eye=(JTOP[0] + .5 - u * .3, TOP + 2.5, JTOP[2] - 3.8), tgt=(JTOP[0] + 1.6, 1.0, -6), fov=56)
    return P(dict(dyn=b, cam=cam, env=night_plaza()), tone='night', bloom=.35, fill=.12)
SEVEN_T = at('a seventh') - .05
J7 = lambda T_: (-1.0 + clamp((T_ - at('and behind')) / 2.4) * 1.0, TOP, -40.3 + 0 * T_)
@shot('n2', at('and behind') - .06)
def n2(T_, u, d):
    b = B(); k = clamp((T_ - at('and behind')) / 2.0); jp = (-6.2 + 5.4 * k, TOP, -40.6)
    for n in ORDER: cracks(b, n, 1., .35)
    char(b, jp, math.pi / 2, 'me', walk=wp(k * 5.4), expr='neutral', head=(-.5, 0, 0), blink=blink(T_, 2)); jglow(b, (jp[0] + .35, TOP + 1.2, jp[2]), .5, T_)
    seventh(b, T_, 1., .08)
    cam = dict(eye=(-9.5 + u * 1.6, TOP + 2.6, -43.6), tgt=(jp[0] + 2, TOP + 2.2, -39.5), fov=58)
    return P(dict(dyn=b, cam=cam, env=night_plaza()), tone='night', bloom=.35, fill=.12)
@shot('n3', at('i found') - .06)
def n3(T_, u, d):
    b = B(); lit = .08 + 1.2 * pop(T_, SEVEN_T, .3)
    for n in ORDER: cracks(b, n, 1., .35)
    jp = (-.8, TOP, -40.6); char(b, jp, math.pi, 'me', expr='shock' if T_ > SEVEN_T else 'neutral', head=(0, .35, 0)); jglow(b, (jp[0], TOP + 1.2, jp[2] - .35), .6, T_)
    seventh(b, T_, 1., lit); burst(b, (0, TOP + 3.5, -45.), T_, SEVEN_T, GOLDL, 18, 2.4, .3)
    cam = dict(eye=(3.4, TOP + 1.8, -39.8), tgt=(-.2, TOP + 2.4, -45), fov=56)
    o = P(dict(dyn=b, cam=cam, env=night_plaza()), tone='night', bloom=.35, fill=.12, shake=(SEVEN_T, .35, 14), punch=(SEVEN_T, 1.1, (540, 700)))
    if T_ >= SEVEN_T: o['flash'] = SEVEN_T
    return o
@shot('n4', at('empty') - .06)
def n4(T_, u, d):
    b = B(); seventh(b, T_, 1., 1.2 + .2 * math.sin(T_ * 4))
    for n in ORDER: cracks(b, n, 1., .3)
    cam = dict(eye=(1.4 - u * .3, TOP + 2.2, -40.3 - u * .4), tgt=(0, TOP + 2.6, -45.5), fov=50)
    return P(dict(dyn=b, cam=cam, env=night_plaza()), tone='night', bloom=.35, fill=.12)
KN2 = at('started kneeling') - .1
@shot('n5', at('down below') - .06)
def n5(T_, u, d):
    b = B(); crowd(b, T_, threads=0., kneel_t=KN2, arms_up=0., glow=1.); lanterns(b, T_)
    char(b, JTOP, 0., 'me', expr='worried', head=(0, -.3, 0)); jglow(b, (JTOP[0], TOP + 1.2, JTOP[2] + .35), .9, T_)
    cam = dict(eye=(JTOP[0] + 1.8, TOP + 3.3, JTOP[2] - 3.8), tgt=(0., 0., -4.), fov=56)
    return P(dict(dyn=b, cam=cam, env=night_plaza()), tone='night', bloom=.35, fill=.12)
PULLP = (6.5, 0., -11.)
@shot('n6', at('their light') - .06)
def n6(T_, u, d):
    b = B(); cam = cam_on(PULLP, math.pi, 'medium', side=-30, height=-.5, lift=.3)
    gr = .25 * ease(clamp((T_ - at('pulled at') + .2) / .8))
    crowd(b, T_, threads=1., grow=gr, thr_col=GOLDL, target=(JTOP[0], TOP + 1.2, JTOP[2]), arms_up=.6, cull=(cam['eye'], 2.6), skip=[PULLP]); lanterns(b, T_)
    kneeler(b, PULLP, 'n2', T_, 9, arms_up=.35 + .3 * gr * 4, expr='worried', head=(0, .3, 0))
    h = hand_pt(PULLP); beam(b, h, lerp(h, (JTOP[0], TOP + 1.2, JTOP[2]), gr), .075, GOLDL, 1.2); orb(b, (h[0], h[1] - .2, h[2]), .12, '#FFF6D0', GOLDL, 1.2)
    return P(dict(dyn=b, cam=cam, env=dict(night_plaza(), lights=night_plaza()['lights'] + [((6.0, 2.4, -8.6), 6., (1.3, 1.0, .6))])), tone='night', bloom=.35, fill=.22)
@shot('n7', at("they're kneeling") - .06)
def n7(T_, u, d):
    b = B(); seventh(b, T_, 1., 1.3)
    for n in ORDER: cracks(b, n, 1., .3)
    char(b, JTOP, 0., 'me', expr='worried' if T_ < at('to me', 1) else 'neutral', head=(0, -.25, 0), blink=blink(T_, 2)); jglow(b, (JTOP[0], TOP + 1.1, JTOP[2] + .35), 1.0 + .3 * math.sin(T_ * 5), T_)
    cam = cam_on(JTOP, 0., 'medium', side=25)
    cam['eye'] = (cam['eye'][0], cam['eye'][1], cam['eye'][2] - u * .15)
    return P(dict(dyn=b, cam=cam, env=night_plaza()), tone='night', bloom=.35, fill=.12)
@shot('n8', at('should i') - .06)
def n8(T_, u, d):
    b = B(); seventh(b, T_, 1., 1.3 + .2 * math.sin(T_ * 4))
    for n in ORDER: cracks(b, n, 1., .3)
    jp = (-1.7, TOP, -42.6); char(b, jp, .35, 'me', expr='neutral', head=(-.2, .25, 0), blink=blink(T_, 2)); jglow(b, (jp[0] + .1, TOP + 1.2, jp[2] + .35), .9, T_)
    cam = dict(eye=(-4.8 + u * .2, TOP + 1.5, -39.0), tgt=(-.6, TOP - .4, -45.0), fov=60)
    return P(dict(dyn=b, cam=cam, env=night_plaza()), tone='night', bloom=.35, fill=.12, vote=('TAKE THE\nTHRONE?', at('should i') + .05))
@shot('outro', VEND + .25 + REACT)
def outro(T_, u, d): return outro_shot(T_, u, d, dark=True)
finish(TOTAL)
if __name__ == '__main__': run(sys.argv[1], sys.argv[2:])
