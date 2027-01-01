"""The Six Part 2: The Masked King (8 Dec 2026). python3 film_2.py lint | sheet | still s01:1.0 | render s01,s02"""
import sys, os, math, numpy as np, cv2
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from story import *
import story
import words_2 as WT
from words_2 import *
from props_two import *
import props_six as P6
import king as K
init(WT, hl={'throne', 'mistake', 'seventh', 'mask', 'robe', 'hood', 'amazing', 'fountain', 'water', 'rebuilt', 'food', 'cheered', 'light', 'us', 'die',
             'dust', 'lands', 'between', 'bigger', 'thicker', 'tired', "emma's", 'never', 'kneels', 'emptied', 'go', 'off', 'older', 'cracked', 'strangest',
             'night', 'lantern', 'photo', 'grandpa', 'left', 'broken', 'steel', 'free', 'field', 'back', 'understood', 'real', 'gods', 'wears', 'holds', 'break',
             'pay', 'futures', 'dark', 'crumbles', 'pulled', 'safe', 'fade', 'loved', 'anything', 'sorry', 'evil', 'god', 'destroy', 'next'})
story.STATIC = plaza_set2

def P(o, **kw):
    d = dict(dof=0, bloom=.2, tone='pop'); d.update(o); d.update(kw); return d
def ED(shc=SEVEN, **kw): return dict(DAYW, shc=shc, **kw)
def EF(shc=SEVEN): return dict(DAYW, shc=shc, amb=.4, sun=(.9, .86, .8))
def EN(shc=SEVEN, extra=(), **kw): return dict(night_summit(extra), shc=shc, **kw)
def NP(o, **kw):
    d = dict(tone='night', bloom=.3, fill=.15); d.update(kw); return P(o, **d)
def day_top(b, t, lit=.5): broken_thrones(b); throne7(b, t, lit)
def night_top(b, t, lit=.6): broken_thrones(b, .4); throne7(b, t, lit); moon(b); night_floor(b)
def kcam(dx=0., dy=0., dz=0., fov=42, ty=0.):
    return dict(eye=(KCAM['eye'][0] + dx, KCAM['eye'][1] + dy, KCAM['eye'][2] + dz), tgt=(KCAM['tgt'][0], KCAM['tgt'][1] + ty, KCAM['tgt'][2]), fov=fov)
def face_cam(push=0., dx=.45, fov=40):
    """close on the mask (head ~ KP.y + 1.68), hood and shoulders in frame"""
    return dict(eye=(KP[0] + dx * 1.4, KP[1] + 1.85, KP[2] + 3.7 - push), tgt=(KP[0], KP[1] + 1.4, KP[2]), fov=fov)
def aerial(u=0., k=0.):
    return dict(eye=(7.5 - u * .4, 19. + k, 9. - u * .5), tgt=(0., 7.5, -36.), fov=50)
KHEAD = (KP[0], KP[1] + 2.05, KP[2] + .2)
def sparkles(b, c, t, n=8, r=.9, col=GOLDL):
    for i in range(n):
        a = t * 2.2 + i * 6.28 / n; b.add((c[0] + math.cos(a) * r, c[1] + .4 * math.sin(a * 1.7), c[2] + math.sin(a) * r * .7), (.06, .06, .06), col, mesh=SPH, emis=1.4, fog=.2)
def aura(b, t, k=1.):
    """a soft gold halo behind the king so he pops out of the wide shots"""
    b.add((KP[0], KP[1] + 1.6, KP[2] - .6), (2.6 * k, 2.6 * k, .1), '#FFE9A0', mesh=SPH, emis=.45, fog=.2)
KN_FACE = None

# ================================================================ cold open
@shot('s01', 0.)
def s01(T_, u, d):
    b = B(); day_top(b, T_, .7); h = ease(clamp((T_ - .1) / 1.1))
    o = king7(b, T_, hand=h, glow=1. + 1.5 * h, chest=.5)
    sparkles(b, (KP[0], KP[1] + 1.5, KP[2]), T_, 10, 1.1)
    if h > .6: burst(b, tuple(o['r'][:3, 3]), T_, .95, GOLDL, 12, 1.0, .12)
    cam = kcam(dx=-.2 * u, dz=-.6 * u)
    return P(dict(dyn=b, cam=cam, env=ED()), title=('THE SIX\nPART 2', .06, 2.6, 330), punch=(.95, 1.06, (560, 860)))
@shot('s02', at('so i did') - .06)
def s02(T_, u, d):
    b = B(); day_top(b, T_, .8); king7(b, T_, hand=1., glow=2.); aura(b, T_)
    cam = aerial(u, -u * .8); crowd2(b, T_, w=1.2, cull=(cam['eye'], 3.))
    fountain(b, T_)
    for i in range(3): rebuild_house(b, i, T_)
    return P(dict(dyn=b, cam=cam, env=ED((0, 0, -14))), bloom=.24)
@shot('s03', at('that was') - .06)
def s03(T_, u, d):
    b = B(); day_top(b, T_, .8); t0 = at('mistake')
    king7(b, T_, hand=1., glow=1. + 3. * pop(T_, t0, .2))
    o = P(dict(dyn=b, cam=face_cam(.4 * u), env=ED()), punch=(t0, 1.12, (540, 800)), shake=(t0, .3, 12))
    if T_ >= t0: o['flash'] = t0
    return o
# ================================================================ recap (Part 1)
@shot('r1', at('last time') - .06)
def r1(T_, u, d):
    b = B(); whole_thrones(b, t=T_); P6.crowd(b, T_, threads=1., pulses=True)
    cam = dict(eye=(13 - u * .6, 9.5, 9), tgt=(0, 5, -26), fov=55)
    return P(dict(dyn=b, cam=cam, env=dict(DAY, shc=(0, 0, -14))), label=('PART 1', at('last time')))
@shot('r2', at('i stood up') - .06)
def r2(T_, u, d):
    b = B(); st = at('stood') - .03; cam = cam_on(P6.JAKE, math.pi, 'full', side=-20, lift=.8)
    P6.crowd(b, T_, skip=[P6.JAKE], cull=(cam['eye'], 2.4))
    sx, sy = squash(T_, st); tmp = B(); char(tmp, (P6.JAKE[0], hop(T_, st, .45, .3), P6.JAKE[2]), math.pi, 'me', expr='angry', head=(0, .15, 0)); xadd(b, tmp, P6.JAKE, (sx, sy, sx))
    burst(b, (P6.JAKE[0], 1.2, P6.JAKE[2]), T_, st, GOLDL, 14, 1.5, .18)
    return P(dict(dyn=b, cam=cam, env=dict(DAY, shc=P6.JAKE)), shake=(st, .25, 10))
@shot('r3', at('they shrank') - .06)
def r3(T_, u, d):
    b = B(); t0 = at('shrank'); whole_thrones(b, gods=False)
    n = 'fire'; x = THX[n]; k = 1. - eo(clamp((T_ - t0) / .35))
    if k > .02: god(b, n, (x, TOP, TZ), T_, s=1.5 * ST * k, eyes=2.)
    else: shrunk(b, n, (x, TOP, TZ + 1.8), 0., T_, k=pop(T_, t0 + .35, .2))
    burst(b, (x, TOP + 2, TZ + 1.8), T_, t0 + .3, GODS[n]['glow'], 12, 2., .3)
    cam = dict(eye=(x + 1.5, TOP + 3.2, TZ + 9.5), tgt=(x, TOP + 2.8, TZ), fov=50)
    return P(dict(dyn=b, cam=cam, env=dict(DAY, shc=(0, TOP, TZ))), shake=(t0 + .3, .25, 10))
@shot('r4', at('and behind their') - .06)
def r4(T_, u, d):
    b = B(); night_top(b, T_, .1 + 1.3 * pop(T_, at('a seventh'), .3)); t0 = at('a seventh')
    burst(b, (0, TOP + 3.5, SEVEN[2]), T_, t0, GOLDL, 18, 2.4, .3)
    cam = dict(eye=(2.6 - u * .3, TOP + 2.2, SEVEN[2] + 6.5 - u * .4), tgt=(0, TOP + 2.2, SEVEN[2]), fov=50)
    o = NP(dict(dyn=b, cam=cam, env=EN()), shake=(t0, .3, 12), punch=(t0, 1.08, (540, 800)))
    if T_ >= t0: o['flash'] = t0
    return o
# ================================================================ the crowning
T_SIT = at('sat down') - .05; T_ROBE = at('white robe') - .05; T_HOOD = at('a hood') - .02; T_MASK = at('and a mask') + .35
def jake_or_king(b, T_, **kw):
    if T_ < T_ROBE:
        sx, sy = squash(T_, T_SIT + .25); h = max(0., 1 - clamp((T_ - T_SIT) / .3)) * .6
        tmp = B(); char(tmp, (KP[0], KP[1] + h, KP[2]), 0., 'me', sit=1., expr='shock' if T_ > at('light wrapped') else 'neutral', head=(0, .1, 0), blink=blink(T_, 2))
        xadd(b, tmp, KP, (sx, sy, sx)); return None
    sx, sy = squash(T_, T_ROBE, .3); m = pop(T_, T_MASK, .22) if T_ >= T_MASK else 0.
    tmp = B(); o = K.king(tmp, KP, 0., T_, mask=m, face=JAKE_FACE, expr='shock' if m == 0 else 'neutral', chest=.4, **kw); xadd(b, tmp, KP, (sx, sy, sx)); return o
def wrap_light(b, T_, k=1.):
    """light spiralling around him while the robe forms"""
    for i in range(16):
        f = (T_ * .9 + i / 16) % 1.; a = f * 12 + i
        b.add((KP[0] + math.cos(a) * .9 * k, KP[1] + .1 + f * 2.2, KP[2] + .3 + math.sin(a) * .7 * k), (.08, .08, .08), '#FFF4C4', mesh=SPH, emis=1.5, fog=.2)
@shot('c1', at('so i sat') - .06)
def c1(T_, u, d):
    b = B(); day_top(b, T_, .6 + .6 * pop(T_, T_SIT + .2, .3)); jake_or_king(b, T_)
    burst(b, (KP[0], KP[1] + .2, KP[2] + .5), T_, T_SIT + .25, GOLDL, 12, 1.4, .14)
    return P(dict(dyn=b, cam=kcam(dz=-.3 * u), env=ED()), shake=(T_SIT + .25, .2, 8), puffs=[((KP[0], KP[1] + .1, KP[2] + .6), T_SIT + .25, .8)])
@shot('c2', at('light wrapped') - .06)
def c2(T_, u, d):
    b = B(); day_top(b, T_, 1.2); jake_or_king(b, T_); wrap_light(b, T_, 1.)
    for t0 in (T_ROBE, T_HOOD): burst(b, (KP[0], KP[1] + 1.2, KP[2] + .3), T_, t0, '#FFFFFF', 16, 1.6, .16)
    cam = kcam(dx=-.5 + .3 * u, dz=-1.4 - .4 * u, ty=-.2)
    o = P(dict(dyn=b, cam=cam, env=ED()), shake=(T_ROBE, .2, 8), punch=(T_HOOD, 1.06, (540, 760)))
    if T_ROBE <= T_ < T_ROBE + .1: o['flash'] = T_ROBE
    return o
@shot('c3', at('and a mask') - .06)
def c3(T_, u, d):
    b = B(); day_top(b, T_, 1.4); jake_or_king(b, T_, glow=1. + 2 * pop(T_, T_MASK + .1, .3)); wrap_light(b, T_, max(0., 1 - (T_ - T_MASK) * 2))
    burst(b, KHEAD, T_, T_MASK, '#CFE0FF', 18, 1.4, .14)
    o = P(dict(dyn=b, cam=face_cam(.5 * u), env=ED()), shake=(T_MASK, .35, 14), punch=(T_MASK, 1.12, (540, 800)))
    if T_ >= T_MASK: o['flash'] = T_MASK
    return o
# ================================================================ the happy montage
@shot('m1', at('at first') - .06)
def m1(T_, u, d):
    b = B(); day_top(b, T_, .9); king7(b, T_, chest=.5, glow=1.4); sparkles(b, (KP[0], KP[1] + 1.4, KP[2]), T_, 10, 1.2)
    cam = dict(eye=(KP[0] - 2.4 + u * .5, TOP + .9, KP[2] + 5.6), tgt=(KP[0], KP[1] + 1.3, KP[2]), fov=46)
    return P(dict(dyn=b, cam=cam, env=ED()), punch=(at('amazing'), 1.06, (540, 820)))
@shot('m2', at('i raised my') - .06)
def m2(T_, u, d):
    b = B(); day_top(b, T_, .9); h = ease(clamp((T_ - at('raised') + .05) / .45)); o = king7(b, T_, hand=h, glow=1.5)
    if h > .9: burst(b, tuple(o['r'][:3, 3]), T_, at('raised') + .45, GOLDL, 14, 1.4, .14)
    return P(dict(dyn=b, cam=kcam(dx=.4, dz=-.5 * u), env=ED()), shake=(at('raised') + .45, .2, 8))
@shot('m3', at('the dry fountain') - .06)
def m3(T_, u, d):
    b = B(); t0 = at('burst') - .02; fountain(b, T_, 1. if T_ >= t0 else 0., t0)
    cam = dict(eye=(-5.5 + u * .5, 4.8, 21.5), tgt=(0, 2.2, 9.5), fov=50)
    crowd2(b, T_, stand=True, cheer=T_ > t0 + .2, threads=0, cull=(cam['eye'], 3.))
    for i in range(3): food_stall(b, i, T_, None, 0.)
    o = P(dict(dyn=b, cam=cam, env=ED(FOUNT)), shake=(t0, .3, 12), punch=(t0, 1.08, (540, 900)))
    if T_ >= t0: o['flash'] = t0
    return o
@shot('m4', at('broken houses') - .06)
def m4(T_, u, d):
    b = B(); t0 = at('rebuilt') - .1
    for i in range(3): rebuild_house(b, i, T_, t0 + i * .25)
    for i in range(3): burst(b, (RH[i][0] - 3, 4, RH[i][2]), T_, t0 + i * .25 + .1, '#FFFFFF', 12, 2.4, .25)
    cam = dict(eye=(9.5 - u * .4, 4.2, 6.5), tgt=(21, 3.2, -8.5), fov=55)
    crowd2(b, T_, stand=True, cheer=T_ > t0 + .6, threads=0, cull=(cam['eye'], 3.))
    return P(dict(dyn=b, cam=cam, env=ED(RH[1])), shake=(t0 + .25, .2, 8), puffs=[((RH[i][0] - 2.8, .2, RH[i][2]), t0 + i * .25, 1.4) for i in range(3)])
@shot('m5', at('the market filled') - .06)
def m5(T_, u, d):
    b = B(); t0 = at('filled') - .05
    for i in range(5): food_stall(b, i, T_, t0 + i * .1)
    for i in range(3): rebuild_house(b, i, T_)
    cam = dict(eye=(9.5, 3.4, 18.5 - u * .5), tgt=(15.5, 1.3, 7.5), fov=50)
    crowd2(b, T_, stand=True, cheer=T_ > t0 + .4, threads=0, cull=(cam['eye'], 3.))
    return P(dict(dyn=b, cam=cam, env=ED(STALLS[1])), punch=(t0 + .15, 1.06, (540, 1000)))
@shot('m6', at('the whole city cheered') - .06)
def m6(T_, u, d):
    b = B(); day_top(b, T_, 1.); king7(b, T_, hand=1., glow=1.6); aura(b, T_)
    cam = aerial(u, -1.); crowd2(b, T_, stand=True, cheer=True, threads=0, cull=(cam['eye'], 3.)); fountain(b, T_)
    for i in range(3): rebuild_house(b, i, T_)
    for i in range(5): burst(b, (-14 + i * 7, 12 + (i % 2) * 3, -8 + i), T_, at('cheered') + i * .2, ['#FF5A2A', '#3FA8FF', '#FFD23F', '#2FD4A0', '#E8E8F0'][i], 16, 3., .4, .8)
    return P(dict(dyn=b, cam=cam, env=ED((0, 0, -10))), bloom=.24)
# ================================================================ the rule: your light is your life
CIT = (3.0, 0., 2.0)
@shot('l1', at('but you need') - .06)
def l1(T_, u, d):
    b = B(); t0 = at('our light') + .1
    cam = cam_on(CIT, math.pi, 'medium', side=-25)
    crowd2(b, T_, stand=True, threads=0, chests=pop(T_, t0 + .3, .3), skip=[CIT], cull=(cam['eye'], 2.4))
    char(b, CIT, math.pi, 'k5', expr='neutral' if T_ < t0 else 'smile', head=(0, .35 * clamp((T_ - t0) / .3), 0), arms={'l': (-.9, .2), 'r': (-.9, .2)}, blink=blink(T_, 5))
    chest(b, CIT, 1.3 * pop(T_, t0, .3))
    burst(b, (CIT[0], 1.15, CIT[2] - .3), T_, t0, GOLDL, 10, .7, .08)
    cam['eye'] = (cam['eye'][0] - u * .15, cam['eye'][1], cam['eye'][2] - u * .35)
    return P(dict(dyn=b, cam=cam, env=ED(CIT)))
CIT2 = (-3.4, 0., 1.0)
@shot('l1b', at("it's us") - .06)
def l1b(T_, u, d):
    b = B(); cam = cam_on(CIT2, math.pi, 'medium', side=30, lift=.1)
    cam['eye'] = (cam['eye'][0], cam['eye'][1], cam['eye'][2] - u * .3)
    crowd2(b, T_, stand=True, threads=0, skip=[CIT2, (CIT2[0] + .9, 0, CIT2[2])], cull=(cam['eye'], 2.4))
    char(b, CIT2, math.pi, 'n1', expr='smile', head=(.2, 0, 0), arms={'l': (-.6, .2), 'r': (-.6, .2)}, blink=blink(T_, 6))
    char(b, (CIT2[0] + .9, 0, CIT2[2]), math.pi, 'kid', expr='happy', head=(-.3, .1, 0), blink=blink(T_, 7))
    for q, k in ((CIT2, 1.2), ((CIT2[0] + .9, 0, CIT2[2]), 1.0)): chest(b, q, k * pop(T_, at("it's us") + .1, .3), y=1.15 if q is CIT2 else .9)
    burst(b, (CIT2[0] + .45, 1.1, CIT2[2] - .3), T_, at("it's us") + .1, GOLDL, 12, .9, .08)
    return P(dict(dyn=b, cam=cam, env=ED(CIT2)), punch=(at("it's us") + .1, 1.08, (540, 900)))
ROWP = (-5.9, 0., -8.)
@shot('l2', at('every morning', 0) - .06)
def l2(T_, u, d):
    b = B(); cam = cam_on(ROWP, math.pi, 'full', side=-38, height=-.5, lift=.6)
    k = clamp((T_ - at('gave')) / 1.2)
    crowd2(b, T_, threads=1., grow=ease(k), w=.9, cull=(cam['eye'], 2.6), chests=1. - .25 * k)
    return P(dict(dyn=b, cam=cam, env=ED(ROWP)))
OLDP = (8.6, 0., -2.)
@shot('l3', at("and when someone's") - .06)
def l3(T_, u, d):
    """an old man's thread is thin and faint; then a figure of light dissolving into golden dust"""
    b = B(); t0 = at('they fade') - .05
    cam = dict(eye=(OLDP[0] + 1.0, 1.9, OLDP[2] - 3.4), tgt=(OLDP[0], 1.0, OLDP[2]), fov=50)
    if T_ < t0:
        kneeler(b, OLDP, 'bell', T_, 4, expr='sad', head=(0, .1, 0), arms_up=.6)
        chest(b, (OLDP[0], -.5, OLDP[2]), .45 * (1 - .5 * clamp((T_ - at('goes out')) / .6)), z=-.27)
        h = hand_pt(OLDP); beam(b, h, lerp(h, KCH, .2), .03, GOLDL, .5)
    else:   # a figure of soft light (no face) drifting up as dust
        f = clamp((T_ - t0) / 2.2); R = np.random.default_rng(3)
        for i in range(60):
            px, py, pz = R.uniform(-.3, .3), R.uniform(0., 1.3), R.uniform(-.15, .15)
            if i < 10: px, py, pz = R.uniform(-.17, .17), 1.45 + R.uniform(0, .3), R.uniform(-.15, .15)
            ph = i / 60; ff = clamp((f - ph * .5) * 2)
            s = .1 * (1 - ff) + .02
            b.add((OLDP[0] + px * (1 + ff), py + ff * 3.5, OLDP[2] + pz), (s, s, s), '#FFC850', mesh=SPH, emis=1.1, fog=.2)
    return P(dict(dyn=b, cam=cam, env=ED(OLDP)), bloom=.25)
@shot('l4', at('lands between', 0) - .06)
def l4(T_, u, d):
    b = B(); lands_between(b, T_, 0.)
    cam = dict(eye=(LB[0] + 4 - u * .6, 3.2, LB[2] + 6 - u * .8), tgt=(TREE[0], 3.6, TREE[2]), fov=52)
    return P(dict(dyn=b, cam=cam, env=dict(LBE, shc=TREE)), label=('THE LANDS BETWEEN', at('lands between', 0) + .1), bloom=.25)
@shot('l5', at('every morning', 1) - .06)
def l5(T_, u, d):
    b = B(); day_top(b, T_, .9); king7(b, T_, chest=.6, glow=1.3); t0 = at('bigger')
    w = 1. + 1.2 * ease(clamp((T_ - at('every morning', 1)) / 2.))
    cam = aerial(u, -2.5); cam['fov'] = 38
    crowd2(b, T_, w=w, cull=(cam['eye'], 3.))
    return P(dict(dyn=b, cam=cam, env=ED()), punch=(t0, 1.1, (500, 820)), shake=(t0, .25, 9))
# ================================================================ the clues
CL = [('THE THREADS\nGOT THICKER', at('one'), at('two') - .05), ("EMMA'S LIGHT\nFLOWED TO ME", at('two'), at('three') - .05),
      ("THE THRONE\nWON'T LET GO", at('three'), at('four') - .05), ("THE MASK\nWON'T COME OFF", at('four'), at('and five') - .05),
      ('AN OLDER\nCRACKED MASK', at('and five'), at('but the strangest') - .05)]
def clue(n): c = CL[n]; return (c[0], c[1], c[2], n + 1)
@shot('k1', at('one') - .06)
def k1(T_, u, d):
    b = B(); day_top(b, T_, 1.); king7(b, T_, glow=1.3); aura(b, T_, .8)
    cam = aerial(u, -.5); crowd2(b, T_, w=2.4, tired=.6, cull=(cam['eye'], 3.))
    fountain(b, T_)
    return P(dict(dyn=b, cam=cam, env=ED((0, 0, -10))), clue=clue(0))
TIREDP = (-6.1, 0., -2.)
@shot('k1b', at('the people below') - .06)
def k1b(T_, u, d):
    b = B(); cam = dict(eye=(TIREDP[0] + 1.2, 2.3, TIREDP[2] - 4.6), tgt=(TIREDP[0], .9, TIREDP[2]), fov=50)
    crowd2(b, T_, w=2.4, tired=1., cull=(cam['eye'], 4.2))
    return P(dict(dyn=b, cam=cam, env=ED(TIREDP)), clue=clue(0))
EMP = (1.0, 0., -2.3)
def emma_hands(b, T_, look=1.):
    o = char(b, EMP, math.pi, 'sis', expr='worried', arms={'l': (-1.15, .25), 'r': (-1.15, .25)}, head=(0, .45 * look, 0), blink=blink(T_, 3))
    c = chest(b, EMP, 1.1); beam(b, c, KCH, .07, GOLDL, 1.2)
    for j in range(2):
        f = (T_ * .55 + j * .5) % 1.; orb(b, lerp(c, KCH, f), .12, '#FFFFFF', GOLDL, 1.3)
    return o
@shot('k2', at('two') - .06)
def k2(T_, u, d):
    b = B(); cam = cam_on(EMP, math.pi, 'full', side=-60, lift=1.7)
    crowd2(b, T_, w=1.6, tired=.5, skip=[EMP], cull=(cam['eye'], 3.4)); emma_hands(b, T_, .2 + .6 * clamp((T_ - at('two')) / .6))
    return P(dict(dyn=b, cam=cam, env=ED(EMP)), clue=clue(1), label=('EMMA, 15', at("emma's") + .1))
@shot('k2b', at('and she never') - .06)
def k2b(T_, u, d):
    b = B(); cam = cam_on(EMP, math.pi, 'medium', side=-45, lift=.4)
    cam['eye'] = (cam['eye'][0], cam['eye'][1], cam['eye'][2] - u * .25)
    crowd2(b, T_, w=1.6, tired=.5, skip=[EMP], cull=(cam['eye'], 3.0)); emma_hands(b, T_, .9)
    return P(dict(dyn=b, cam=cam, env=ED(EMP)), clue=clue(1), punch=(at('kneels'), 1.06, (540, 820)))
@shot('k3', at('three') - .06)
def k3(T_, u, d):
    b = B(); day_top(b, T_, .8); king7(b, T_); fountain(b, T_)
    for i in range(3): rebuild_house(b, i, T_)
    for i in range(5): food_stall(b, i, T_)
    cam = aerial(u, -1.5)
    return P(dict(dyn=b, cam=cam, env=ED((0, 0, -10))), clue=clue(2))
T_STAND = at('stand up') - .1; T_ROOT = at("the throne wouldn't") - .1
@shot('k3b', at('i tried to stand') - .06)
def k3b(T_, u, d):
    b = B(); day_top(b, T_, 1. + .8 * pop(T_, T_ROOT, .2))
    up = ease(clamp((T_ - T_STAND) / .35)) * (1 - ease(clamp((T_ - T_ROOT - .35) / .25)))
    rk = clamp((T_ - T_ROOT) / .4)
    sx, sy = squash(T_, T_ROOT + .6, .25)
    tmp = B(); o = K.king(tmp, (KP[0], KP[1] + .28 * up, KP[2] + .08 * up), 0., T_, sit=1. - .55 * up, lean=.25 * up, tug=rk * (T_ < T_ROOT + 1.2)); xadd(b, tmp, KP, (sx, sy, sx))
    roots(b, T_, rk, o); burst(b, (KP[0], KP[1] + .5, KP[2] + .6), T_, T_ROOT, GOLDL, 14, 1.4, .14)
    cam = dict(eye=(KP[0] - 2.3, KP[1] + 1.6, KP[2] + 4.4), tgt=(KP[0], KP[1] + 1.0, KP[2]), fov=46)
    o_ = P(dict(dyn=b, cam=cam, env=ED()), clue=clue(2), shake=(T_ROOT + .6, .3, 12), punch=(T_ROOT, 1.08, (540, 900)))
    if T_ >= T_ROOT + .55: o_['flash'] = T_ROOT + .6
    return o_
@shot('k4', at('four') - .06)
def k4(T_, u, d):
    b = B(); day_top(b, T_, 1.2); g = ease(clamp((T_ - at('four') - .1) / .3))
    o = king7(b, T_, grip=g, tug=g * (.6 + .4 * math.sin(T_ * 3)), glow=1.3); roots(b, T_, .5)
    return P(dict(dyn=b, cam=face_cam(.3 * u, dx=-.35), env=ED()), clue=clue(3), shake=(at('come off'), .25, 9))
@shot('k5', at('and five') - .06)
def k5(T_, u, d):
    b = B(); day_top(b, T_, .8); king7(b, T_, head=(-.55, .45, 0), lean=.1); bowl(b, T_)
    cam = dict(eye=(KP[0] + 4.2, KP[1] + 1.5, KP[2] + 3.6), tgt=(KP[0] + .9, KP[1] + .8, KP[2] + .6), fov=46)
    return P(dict(dyn=b, cam=cam, env=ED()), clue=clue(4))
@shot('k5b', at('in the offering') - .06)
def k5b(T_, u, d):
    b = B(); throne7(b, T_, .8); bowl(b, T_); reflection(b, T_); t0 = at('cracked') - .02
    x, y, z = BOWLP; cam = dict(eye=(x + .2, y + 2.7 - .5 * u / max(d, 1), z + 1.5 - .3 * u / max(d, 1)), tgt=(x, y + 1.0, z), fov=38)
    o = P(dict(dyn=b, cam=cam, env=ED(BOWLP)), clue=clue(4), punch=(t0, 1.12, (540, 900)), shake=(t0, .25, 10))
    if T_ >= t0: o['flash'] = t0
    return o
# ================================================================ night: Mum and Emma
@shot('n0', at('but the strangest') - .06)
def n0(T_, u, d):
    b = B(); night_top(b, T_); king7(b, T_, glow=1.4)
    cam = dict(eye=(KP[0] - 4.5 + u * .4, TOP + 4.0, KP[2] + 10.), tgt=(KP[0], TOP + 1.8, KP[2]), fov=48)
    return NP(dict(dyn=b, cam=cam, env=EN()), punch=(at('night', 0), 1.06, (540, 820)))
@shot('n1', at('the summit was') - .06)
def n1(T_, u, d):
    b = B(); night_top(b, T_); king7(b, T_, glow=1.3)
    cam = dict(eye=(-5.5 + u * .4, TOP + 2.2, KP[2] + 6.5 - u * .3), tgt=(KP[0], TOP + 1.6, KP[2]), fov=48)
    return NP(dict(dyn=b, cam=cam, env=EN()))
STAIR_TOP = (0., TOP, -31.6)
def walkers(T_, t0, dur=2.6):
    k = clamp((T_ - t0) / dur)
    mp = lerp((-.5, TOP - 1.2, -30.4), (MUMP[0] - .2, TOP, MUMP[2] + 1.2), ease(k)); ep = lerp((.8, TOP - 1.6, -29.8), (EMMAP[0], TOP, EMMAP[2]), ease(k))
    up_m = clamp((T_ - t0) / .9); up_e = clamp((T_ - t0 - .3) / .9)
    mp = (mp[0], TOP - 1.2 * (1 - up_m), mp[2]); ep = (ep[0], TOP - 1.4 * (1 - up_e), ep[2])
    return mp, ep, k
@shot('n2', at('then a lantern') - .06)
def n2(T_, u, d):
    b = B(); night_top(b, T_); king7(b, T_, head=(0, .1, 0)); t0 = at('lantern') - .6
    mp, ep, k = walkers(T_, t0, 3.8)
    char(b, mp, to_yaw(mp, KP), 'mom', walk=wp(k * 8), expr='worried', arms={'r': (-1.3, .2)}); lp = (mp[0] + .45, mp[1] + 1.0, mp[2] - .35); lantern(b, lp, T_)
    char(b, ep, to_yaw(ep, KP), 'sis', walk=wp(k * 8 + 1), expr='worried')
    cam = dict(eye=(KP[0] - 1.5, KP[1] + 2.6, KP[2] - 2.0), tgt=(0., TOP + .8, -33.5), fov=50)
    return NP(dict(dyn=b, cam=cam, env=EN(extra=[(lp, 6., (1.3, .9, .5))])))
@shot('n3', at('mum and emma', 0) - .06)
def n3(T_, u, d):
    b = B(); night_top(b, T_); king7(b, T_, head=(.35, .1, 0)); mp, ep, k = walkers(T_, at('lantern') - .6, 3.8)
    char(b, mp, to_yaw(mp, KP), 'mom', walk=wp(k * 8), expr='sad', arms={'r': (-1.3, .2)}, blink=blink(T_, 1)); lp = (mp[0] + .45, mp[1] + 1.0, mp[2] - .35); lantern(b, lp, T_)
    char(b, ep, to_yaw(ep, KP), 'sis', walk=wp(k * 8 + 1), expr='worried', blink=blink(T_, 3))
    cam = dict(eye=(mp[0] + 1.8, TOP + 2.1, mp[2] - 3.6), tgt=(mp[0] + .2, TOP + 1.3, mp[2]), fov=50)
    return NP(dict(dyn=b, cam=cam, env=EN(extra=[(lp, 5., (1.2, .85, .5))])), label=('MUM', at('mum and emma', 0) + .05))
# --- the visit: Mum kneeling on the dais beside him, Emma behind her
MUMK = (MUMP[0], TOP, MUMP[2])
EMMS = EMMAP
LANT = (1.05, TOP + .45, KP[2] + 1.15)
MYAW = to_yaw(MUMK, KP)
EREACH = (.85, TOP + .3, KP[2] + 1.75)
def visit(b, T_, mum_expr='sad', mum_talk=None, emma_cry=1., emma_reach=0., photo=0., piece=0., ktears=0., khead=(0., .25, 0), kgrip=0., mum_head=(0, -.45, 0)):
    night_top(b, T_, .5); ko = king7(b, T_, head=khead, tears=ktears, grip=kgrip)
    arms = {'l': (-.5, .2), 'r': (-.5, .2)}
    if photo > 0: arms = {'l': (-1.75, -.15), 'r': (-1.75, -.15)}
    if piece > 0: arms = {'l': (-1.25, -.2), 'r': (-1.25, -.2)}
    mo = char(b, (MUMK[0], MUMK[1] - .5, MUMK[2]), MYAW, 'mom', sit=-1., lean=-.05, arms=arms, expr=mum_expr, head=mum_head,
              mouth=talk(T_, *mum_talk) if mum_talk else 0., blink=blink(T_, 1))
    lantern(b, LANT, T_)
    if emma_reach > 0:
        ep = lerp(EMMS, EREACH, ease(emma_reach))
        eo_ = char(b, ep, to_yaw(ep, KP), 'sis', expr='sad', arms={'l': (-1.5 * emma_reach - .2, .1), 'r': (-.4, .2)}, head=(0, -.15, .04 * math.sin(T_ * 6)), blink=blink(T_, 3))
    else:
        eo_ = char(b, EMMS, to_yaw(EMMS, KP) + .5, 'sis', expr='sad', arms={'l': (-2.2, .4), 'r': (-.5, .2)}, head=(-.4, -.2, .04 * math.sin(T_ * 6)), blink=blink(T_, 3))
    if emma_cry: tears(b, eo_['head'], T_, emma_cry)
    return ko, mo, eo_
def lant_env(extra=()): return EN(extra=[((LANT[0], LANT[1] + .7, LANT[2] + .3), 3.6, (1.2, .82, .48))] + list(extra))
VIS_WIDE = dict(eye=(-3.6, TOP + 3.4, KP[2] + 6.8), tgt=(.6, TOP + 1.3, KP[2] + 1.5), fov=48)       # group: king's face, Mum kneeling, Emma
def vis_two(u=0.): return dict(eye=(-1.05, KP[1] + 2.45 - u * .1, KP[2] + .1 + u * .25), tgt=(MUMK[0] + .1, TOP + 1.15, MUMK[2]), fov=46)   # over the king's shoulder onto Mum's face
def mum_close(u=0.): return dict(eye=(-.95, TOP + 2.1, KP[2] + .5 + u * .3), tgt=(MUMK[0], TOP + 1.15, MUMK[2]), fov=42)
@shot('v0', SIDE_T['mum1'] - .25)
def v0(T_, u, d):
    t0 = SIDE_T['mum1']; b = B(); visit(b, T_, mum_talk=(t0, t0 + SIDE['mum1']), mum_expr='smile')
    return NP(dict(dyn=b, cam=vis_two(u / max(d, 1)), env=lant_env()), bubbles=[('My brave boy.\nI brought you something.', t0, t0 + SIDE['mum1'], (MUMK[0], TOP + 1.7, MUMK[2]), 'r')], nocap=True)
PHOTO = None
def photo_img():
    global PHOTO
    if PHOTO is None:
        from PIL import Image, ImageDraw
        p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gp_photo.png')
        src = Image.open(p).convert('RGB') if os.path.exists(p) else Image.new('RGB', (540, 720), (180, 150, 110))
        src = src.resize((540, 720)); a = np.asarray(src).astype(np.float32)
        g_ = a.mean(-1, keepdims=True); a = np.clip(g_ * np.array([1.08, .95, .75]) * .95 + 10, 0, 255).astype(np.uint8)   # sepia, old
        im = Image.new('RGBA', (600, 800), (238, 228, 205, 255)); im.paste(Image.fromarray(a), (30, 30)); d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 599, 799], outline=(180, 165, 135, 255), width=6)
        PHOTO = story.pil2np(im)
    return PHOTO
@shot('v1', at('mum held up') - .06)
def v1(T_, u, d):
    b = B(); k = pop(T_, at('mum held up') + .15, .25); visit(b, T_, photo=1., mum_head=(0, -.1, 0))
    c = (MUMK[0] - .12, TOP + 1.42, MUMK[2] - .55); w_, h_ = .42 * k, .56 * k
    cam = dict(eye=(.05, KP[1] + 1.75, KP[2] + .75 + .2 * u / d), tgt=c, fov=44)
    ax = np.array((1., 0, -.15)); ax /= np.linalg.norm(ax)
    corners = (tuple(np.array(c) - ax * w_ / 2 + (0, h_ / 2, 0)), tuple(np.array(c) + ax * w_ / 2 + (0, h_ / 2, 0)), tuple(np.array(c) + ax * w_ / 2 - (0, h_ / 2, 0)), tuple(np.array(c) - ax * w_ / 2 - (0, h_ / 2, 0)))
    o = NP(dict(dyn=b, cam=cam, env=lant_env()), punch=(at('grandpa', 0), 1.1, (560, 820)))
    if k > .05: o['decals'] = [(photo_img(), corners)]
    if T_ >= at('grandpa', 0): o['label'] = ('GRANDPA', at('grandpa', 0) + .05)
    return o
@shot('v2', at('we were always') - .06)
def v2(T_, u, d):
    b = B(); visit(b, T_, mum_head=(.2, .05, 0))
    return NP(dict(dyn=b, cam=mum_close(u / max(d, 1)), env=lant_env()))
@shot('v3', SIDE_T['mum2'] - .3)
def v3(T_, u, d):
    t0 = SIDE_T['mum2']; b = B(); visit(b, T_, mum_talk=(t0, t0 + SIDE['mum2']), mum_head=(0, .3, 0), khead=(.5, .2, 0))
    return NP(dict(dyn=b, cam=vis_two(u / max(d, 1)), env=lant_env()), bubbles=[("He didn't leave us,\nsweetheart.", t0, t0 + 1.55, (MUMK[0], TOP + 1.7, MUMK[2]), 'r'),
                                                                   ("He sat right where\nyou're sitting.", t0 + 1.6, t0 + SIDE['mum2'], (MUMK[0], TOP + 1.7, MUMK[2]), 'r')], nocap=True)
@shot('v4', at('then she opened') - .06)
def v4(T_, u, d):
    b = B(); visit(b, T_, photo=1., mum_head=(0, -.2, 0)); pk = pop(T_, at('a broken') - .1, .25)
    hp = (MUMK[0] - .12, TOP + 1.42, MUMK[2] - .58)
    if pk > 0: mask_piece(b, hp, math.pi + .25, .8 * pk); burst(b, hp, T_, at('a broken') - .1, '#CFE0FF', 10, .6, .06)
    cam = dict(eye=(.0, KP[1] + 1.7, KP[2] + .85 + .15 * u / max(d, 1)), tgt=hp, fov=40)
    o = NP(dict(dyn=b, cam=cam, env=lant_env(extra=[((hp[0] - .4, hp[1] + .7, hp[2] + .6), 2.5, (.9, .8, .7))])), punch=(at('steel') , 1.08, (540, 960)))
    return o
@shot('v5', SIDE_T['mum3'] - .3)
def v5(T_, u, d):
    t0 = SIDE_T['mum3']; b = B(); visit(b, T_, mum_talk=(t0, t0 + SIDE['mum3']), mum_head=(0, .3, 0), ktears=clamp((T_ - t0 - 3.5) / .8))
    cam = mum_close(u / max(d, 1)) if T_ < t0 + 3.1 else vis_two(.5)
    return NP(dict(dyn=b, cam=cam, env=lant_env()), bubbles=[('Grandpa broke his mask\nto set the city free.', t0, t0 + 2.95, (MUMK[0], TOP + 1.7, MUMK[2]), 'r'),
                                                       ('And his light... went\nto the lands between.', t0 + 3.1, t0 + SIDE['mum3'], (MUMK[0], TOP + 1.7, MUMK[2]), 'r')], nocap=True)
# ================================================================ flashback: young Grandpa (sepia)
T_GBR = at('his mask', 0) + .1; T_DUST = at('golden dust', 1) - .2
def young_gp(b, T_, mask=1., grip=0., k=1., chest_=.9, expr='neutral'):
    return K.king(b, KP, 0., T_, mask=mask, grip=grip, face=GP_FACE, expr=expr, chest=chest_, k=k)
@shot('f1', at('and i saw') - .06)
def f1(T_, u, d):
    b = B(); day_top(b, T_, 1.); whole_thrones(b, gods=False); young_gp(b, T_)
    cam = dict(eye=(KP[0] - 3.5 + u * .3, KP[1] + 1.6, KP[2] + 5.2), tgt=(KP[0], KP[1] + 1.3, KP[2]), fov=46)
    return P(dict(dyn=b, cam=cam, env=EF()), fx='sepia')
@shot('f2', at('young grandpa') - .06)
def f2(T_, u, d):
    b = B(); day_top(b, T_, 1.); g = ease(clamp((T_ - at('young grandpa')) / .5))
    young_gp(b, T_, mask=0. if T_ >= T_GBR else 1., grip=g * (T_ < T_GBR + .4), expr='happy')
    if T_ >= T_GBR:
        for i in range(6):   # mask shards flying
            a = i * 1.05 + .3; f = eo(clamp((T_ - T_GBR) / .6))
            b.add((KHEAD[0] + math.cos(a) * 1.4 * f, KHEAD[1] - .4 + math.sin(a) * .8 * f - f * f * 1.2, KHEAD[2] + .4 + .6 * f), (.18, .14, .06), '#61718C', R=rotZ(a * 3 + f * 6), mesh=RBOX)
    burst(b, KHEAD, T_, T_GBR, '#FFFFFF', 18, 1.6, .16)
    o = P(dict(dyn=b, cam=face_cam(0., dx=.6, fov=42), env=EF()), fx='sepia', shake=(T_GBR, .35, 14), punch=(T_GBR, 1.1, (540, 800)))
    if T_ >= T_GBR: o['flash'] = T_GBR
    return o
@shot('f3', at('the city was free') - .06)
def f3(T_, u, d):
    b = B(); cam = aerial(u, -1.); t0 = at('free') - .2
    crowd2(b, T_, stand=True, cheer=T_ > t0, threads=0, chests=1.3, cull=(cam['eye'], 3.)); day_top(b, T_, .4); young_gp(b, T_, mask=0., expr='happy')
    for i in range(4): burst(b, (-10 + i * 7, 6, -6 + i * 2), T_, t0 + i * .15, GOLDL, 14, 2.5, .3)
    return P(dict(dyn=b, cam=cam, env=EF((0, 0, -10))), fx='sepia')
@shot('f4', at('his light faded') - .06)
def f4(T_, u, d):
    b = B(); day_top(b, T_, .4); f = clamp((T_ - T_DUST) / 1.4)
    young_gp(b, T_, mask=0., expr='smile', chest_=.9 * (1 - clamp((T_ - at('his light faded')) / .9)), k=1. - .9 * ease(f))
    dust(b, (KP[0], KP[1] + 1.0, KP[2] + .3), T_, T_DUST, 40, 4.5, .6, dur=2.)
    cam = dict(eye=(KP[0] + 1.4, KP[1] + 1.9, KP[2] + 4.3 - u * .3), tgt=(KP[0], KP[1] + 1.4, KP[2]), fov=44)
    return P(dict(dyn=b, cam=cam, env=EF()), fx='sepia', bloom=.25)
@shot('f5', at('and far away') - .06)
def f5(T_, u, d):
    b = B(); lb = ease(clamp((T_ - at('looked back') + .3) / .7)); lands_between(b, T_, 1., lb)
    cam = dict(eye=(TREE[0] + 6.5 - u * .5, 3.0, TREE[2] + 22. - u * 1.2), tgt=(TREE[0] + .8, 3.6, TREE[2] + 1.), fov=42)
    return P(dict(dyn=b, cam=cam, env=dict(LBE, shc=TREE)), bloom=.25)
# ================================================================ the twist
T_UND = at("that's when") - .06
@shot('w1', T_UND)
def w1(T_, u, d):
    b = B(); visit(b, T_, ktears=0., khead=(0, 0, 0))
    o = NP(dict(dyn=b, cam=kcam(dz=-1.0 - .6 * u), env=lant_env()), punch=(T_UND + .1, 1.12, (540, 820)), shake=(T_UND + .1, .3, 12))
    o['flash'] = T_UND + .05
    return o
def replay(name, uu, extra=None, fx='blue'):
    def f(T_, u, d):
        s = [x for x in SH if x['name'] == name][0]; T2 = s['t0'] + uu + u * .5
        o = dict(FN[name](T2, T2 - s['t0'], s['t1'] - s['t0'])); o['fx'] = fx
        for k_ in ('bubbles', 'label', 'clue', 'punch', 'shake', 'flash', 'title', 'puffs', 'decals'): o.pop(k_, None)
        o['nocap'] = False
        if extra: o.update(extra(T_, u, d))
        return o
    return f
shot('w2', at('the six were') - .06)(replay('r3', .5))
@shot('w3', at('the throne is') - .06)
def w3(T_, u, d):
    b = B(); t0 = at('the throne is') + .45; night_top(b, T_, 1.2); throne7(b, T_, 1.4, eye=pop(T_, t0, .25))
    king7(b, T_, glow=.6)
    e = (SEVEN[0], SEVEN[1] + .6 + .62 * 5.7, SEVEN[2])
    cam = dict(eye=(1.0, e[1] + .3, SEVEN[2] + 4.5 - u * .5), tgt=(0, e[1] - .6, SEVEN[2]), fov=44)
    o = NP(dict(dyn=b, cam=cam, env=lant_env()), shake=(t0, .35, 14), punch=(t0, 1.12, (540, 700)))
    if T_ >= t0: o['flash'] = t0
    return o
shot('w4', at('it wears') - .06)(replay('c3', .2))
shot('w5', at('it holds') - .06)(replay('k3b', 1.6))
shot('w6', at('and it only') - .06)(replay('f2', .6))
shot('w7', at('and pay with') - .06)(replay('f4', 1.6))
# ================================================================ the choice: two futures
T_FUT = at('two futures') + .3
def visions(b, T_, k=1., side=0):
    """two glowing visions beside the throne: left = dark (keep it), right = gold (break it)"""
    for sx, c1, c2 in ((-1, '#3A1A4A', '#B03A5A'), (1, '#FFF2C0', '#FFD45A')):
        kk = pop(T_, T_FUT + (sx > 0) * .2, .3) * k
        if kk <= 0: continue
        c = (KP[0] + sx * 2.6, KP[1] + 1.6, KP[2] + .4)
        b.add(c, (1.5 * kk, 2.0 * kk, .1), c1, mesh=SPH, emis=.7 if sx > 0 else .35, fog=.2); b.add(c, (1.1 * kk, 1.6 * kk, .12), c2, mesh=SPH, emis=.8, fog=.2)
        sparkles(b, c, T_ * (1 if sx > 0 else -1), 8, 1.0 * kk, c2)
@shot('x1', at('two futures') - .06)
def x1(T_, u, d):
    b = B(); visit(b, T_, emma_cry=.6, khead=(0, .05, 0)); visions(b, T_)
    for sx in (-1, 1): burst(b, (KP[0] + sx * 2.6, KP[1] + 1.6, KP[2] + .4), T_, T_FUT + (sx > 0) * .2, '#B03A5A' if sx < 0 else GOLDL, 14, 1.6, .16)
    cam = dict(eye=(.4, TOP + 2.6, KP[2] + 8.5 - u * .4), tgt=(.4, TOP + 1.6, KP[2]), fov=52)
    return NP(dict(dyn=b, cam=cam, env=lant_env()), shake=(T_FUT, .2, 8))
DARKR = '#1C1824'
COLD = dict(night_env([((0, TOP + 9, -30), 26., (.35, .4, .8)), ((KP[0], KP[1] + 2, KP[2] + 2), 6., (.7, .2, .3))], .32), fog=(.1, .1, .14))
@shot('x2', at('keep the mask') - .06)
def x2(T_, u, d):
    b = B(); night_top(b, T_, 1.); dk = ease(clamp((T_ - at('turns dark') + .1) / .5))
    rb = '#%02X%02X%02X' % tuple(int(a + (c - a) * dk) for a, c in zip((252, 252, 250), (28, 24, 36)))
    king7(b, T_, robe=rb if dk > 0 else None, trim='#7A2A3A' if dk > .5 else None, glow=1. + 1.5 * dk, hand=.6 * dk)
    for i in range(10):   # grey-red threads pouring into him
        a = i * .63; p = (KP[0] + math.cos(a) * 7, TOP - 3, KP[2] + 6 + math.sin(a) * 3); beam(b, p, KCH, .05, '#8A3A4A', .6 * dk)
    o = NP(dict(dyn=b, cam=kcam(dx=-.4, dz=-.5 * u), env=dict(COLD, shc=SEVEN)), tone='cold', punch=(at('turns dark'), 1.08, (540, 820)))
    return o
@shot('x3', at('the city crumbles') - .06)
def x3(T_, u, d):
    b = B(); t0 = at('crumbles') - .1; cr = clamp((T_ - t0) / 1.2)
    for i in range(3): rebuild_house(b, i, T_, None, broken=clamp(cr * 1.3 - i * .15))
    fountain(b, T_, 0.)
    cam = dict(eye=(9.5 - u * .3, 4.2, 6.5), tgt=(21, 3.2, -8.5), fov=55)
    crowd2(b, T_, w=.8, tired=1., grey=1., col='#9AA0B0', cull=(cam['eye'], 3.), pulses=False)
    L_ = [((17, 5, -8), 18., (.7, .8, 1.4)), ((14, 4, 2), 16., (.6, .65, 1.1)), ((6, 3, -4), 12., (.9, .55, .45))]
    return P(dict(dyn=b, cam=cam, env=dict(COLD, shc=(10, 0, -5), lights=L_, amb=.45)), tone='cold', shake=(t0, 1.0, 10), puffs=[((RH[i][0] - 3, .3, RH[i][2]), t0 + .2 + i * .2, .7) for i in range(3)])
def danger(b, T_, k):
    """Mum's and Emma's chest lights pulled toward the dark king on threads, fading (danger only)"""
    for p in (MUMK, EMMS):
        c = (p[0] - .05, p[1] + (.65 if p is MUMK else 1.15), p[2] - .25)
        q = lerp(c, KCH, .35 * k); beam(b, c, KCH, .04, '#B03A5A', .8 * k)
        orb(b, q, .14 * (1 - .5 * k), '#FFF6D0', '#FFD45A', 1.2)
@shot('x4', at("mum and emma's") - .06)
def x4(T_, u, d):
    b = B(); k = clamp((T_ - at("emma's lights") + .2) / 1.2)
    ko, mo, eo_ = visit(b, T_, mum_expr='shock', emma_reach=0., emma_cry=0., mum_head=(0, .35, 0))
    king7(b, T_, robe=DARKR, trim='#7A2A3A', glow=2.)   # drawn over: the dark version (same place)
    danger(b, T_, k)
    return NP(dict(dyn=b, cam=VIS_WIDE, env=dict(COLD, shc=SEVEN, lights=COLD['lights'] + [((LANT[0], LANT[1] + .3, LANT[2] + .2), 4., (1.0, .7, .4))])), tone='cold', shake=(at('pulled') , .4, 6))
@shot('x5', at('break it', 0) - .06)
def x5(T_, u, d):
    b = B(); cam = dict(eye=(-5.5 + u * .5, 4.8, 21.5), tgt=(0, 2.2, 9.5), fov=50); crowd2(b, T_, stand=True, cheer=True, threads=0, chests=1.2, cull=(cam['eye'], 3.)); fountain(b, T_)
    for i in range(3): food_stall(b, i, T_)
    return P(dict(dyn=b, cam=cam, env=dict(LBE, shc=(0, 0, -10), fogd=260.)), bloom=.25)
@shot('x6', at('but i fade') - .06)
def x6(T_, u, d):
    b = B(); day_top(b, T_, .5); t0 = at('i fade') - .1; f = clamp((T_ - t0) / 1.6)
    king7(b, T_, mask=0., expr='sad', robe=None, chest=.8 * (1 - f), k=1. - .5 * ease(f), crack=0.)
    dust(b, (KP[0], KP[1] + 1.0, KP[2] + .3), T_, t0, 40, 4.5, .6, dur=2.)
    cam = dict(eye=(KP[0] + 1.4, KP[1] + 1.9, KP[2] + 4.3 - u * .3), tgt=(KP[0], KP[1] + 1.4, KP[2]), fov=44)
    return P(dict(dyn=b, cam=cam, env=dict(EF(), fog=(.9, .78, .55))), bloom=.25)
@shot('x7', at('i tried to tell') - .06)
def x7(T_, u, d):
    b = B(); visit(b, T_, mum_head=(0, .35, 0), khead=(.45, .15, 0), emma_cry=1.)
    return NP(dict(dyn=b, cam=vis_two(u / max(d, 1)), env=lant_env()))
@shot('x8', at('i tried to say') - .06)
def x8(T_, u, d):
    b = B(); visit(b, T_, khead=(.3, .1, 0), ktears=.4, kgrip=0.)
    king7(b, T_, head=(.3, .1, 0), tug=.8, tears=.4) if False else None
    return NP(dict(dyn=b, cam=face_cam(.3 * u, dx=.8), env=lant_env()))
T_SORRY = at("i'm sorry") - .02
@shot('x9', at('but the mask') - .06)
def x9(T_, u, d):
    b = B(); visit(b, T_, khead=(.2, .05, 0), ktears=.6)
    return NP(dict(dyn=b, cam=face_cam(.4 * u, dx=.5), env=lant_env()), punch=(at('spoke') , 1.05, (540, 800)))
@shot('x10', T_SORRY - .35)
def x10(T_, u, d):
    b = B(); visit(b, T_, khead=(.25, .05, 0), ktears=1.)
    cam = face_cam(.2 + .3 * u / max(d, 1), dx=.6, fov=42)
    return NP(dict(dyn=b, cam=cam, env=lant_env()), bubbles=[("I'm sorry.", T_SORRY, at("that's all") - .1, (KP[0] + .05, KP[1] + 2.2, KP[2] + .3), 'r')], nocap=True)
@shot('x11', at("that's all") - .06)
def x11(T_, u, d):
    b = B(); r = ease(clamp((T_ - at("that's all") - .2) / 1.6)); visit(b, T_, emma_reach=r, khead=(.5, .1, 0), ktears=1.)
    return NP(dict(dyn=b, cam=vis_two(.3 + .4 * u / max(d, 1)), env=lant_env()))
@shot('x12', SIDE_T['emma1'] - .25)
def x12(T_, u, d):
    t0 = SIDE_T['emma1']; b = B(); ko, mo, eo_ = visit(b, T_, emma_reach=1., khead=(.5, .1, 0), ktears=1.)
    ep = lerp(EMMS, (1.35, TOP + .6, KP[2] + 1.35), 1.)
    cam = dict(eye=(-1.0, KP[1] + 2.25, KP[2] + .3 + .15 * u), tgt=(EREACH[0], TOP + 1.65, EREACH[2]), fov=46)
    return NP(dict(dyn=b, cam=cam, env=lant_env()), bubbles=[('Jake... please.', t0, t0 + SIDE['emma1'], (ep[0], ep[1] + 2.05, ep[2]), 'r')], nocap=True)
# ================================================================ the sting
def sting_face(b, T_, g=1.):
    night_top(b, T_, .8); return king7(b, T_, grip=g, tears=1., glow=1.4, tug=.25)
@shot('y1', at('if i keep') - .06)
def y1(T_, u, d):
    b = B(); sting_face(b, T_, ease(clamp((T_ - at('if i keep')) / .5)))
    return NP(dict(dyn=b, cam=face_cam(.15 + .4 * u / max(d, 1), dx=-.3), env=lant_env()))
shot('y2', at('i destroy') - .06)(replay('x3', .6, fx=None))
shot('y3', at('and mum and emma are') - .06)(replay('x4', .8, fx=None))
@shot('y4', at('if i break') - .06)
def y4(T_, u, d):
    b = B(); sting_face(b, T_)
    return NP(dict(dyn=b, cam=face_cam(.3 + .2 * u, dx=.4), env=lant_env()), punch=(at('break it', 1), 1.06, (540, 800)))
@shot('y5', at('i go to the lands') - .06)
def y5(T_, u, d):
    b = B(); lands_between(b, T_, 1., 1.)
    cam = dict(eye=(TREE[0] + 5.5 - u * .3, 3.0, TREE[2] + 20. - u * .8), tgt=(TREE[0] + .8, 3.6, TREE[2] + 1.), fov=42)
    return P(dict(dyn=b, cam=cam, env=dict(LBE, shc=TREE)), bloom=.25)
@shot('y6', at('should i') - .06)
def y6(T_, u, d):
    b = B(); sting_face(b, T_)
    return NP(dict(dyn=b, cam=face_cam(.2 + .25 * u / max(d, 1), dx=.3), env=lant_env()), vote=('BREAK THE\nMASK?', at('should i') + .05))
@shot('outro', VEND + .25 + REACT)
def outro(T_, u, d): return outro_shot(T_, u, d, dark=True)
finish(TOTAL)
if __name__ == '__main__': run(sys.argv[1], sys.argv[2:])
