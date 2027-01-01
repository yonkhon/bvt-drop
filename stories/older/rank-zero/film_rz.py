"""The Rank Zero (v2, engine look of The Six / Ring of Light).  python3 film_rz.py lint | sheet | still s05:1.0 | render s01,s02"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from story import *
import story
from props_rz import *
import pophelp as P
from pophelp import pop, popout
import words_rz as WT
from words_rz import *
init(WT, hl={'tower', 'nothing', 'zero', 'zeros', 'dark', 'kade', 'ninety-nine', 'emma', 'flickered', 'statue', 'lantern', 'trial', 'gold', 'lightning',
             'glow', 'eyes', 'exploded', 'gone', 'took', 'drank', 'power', 'hungry', 'red', 'dim', 'crown', 'laughed', 'fire'})
story.STATIC = sets_rz
story.HEAD_Y = HEADY
story.SHOT_EYES.update(wide=.34, full=.40, medium=.45, close=.47)
_cine0 = story.cine
def _cine(img, dep, cam, o): o.setdefault('dof', 0.); return _cine0(img, dep, cam, o)
story.cine = _cine
_fx0 = story.apply_fx
def _fx(fr, kind): return _fx0((fr.astype(np.float32) * .62).astype(np.uint8) if kind == 'blue' else fr, kind)
story.apply_fx = _fx

# ---------------------------------------------------------------- lighting
DAY = dict(SUNNY, shc=Q, amb=.8)
MORN = dict(SUNNY, L=(.55, .45, .55), sun=(1.2, 1.0, .8), shc=Q, amb=.8)
SUNSET = dict(DUSK, L=(-.55, .32, -.75), sun=(1.35, .8, .46), amb=.66, sky=(.66, .52, .5), gnd=(.32, .25, .22), fog=(.72, .46, .36), fogd=190.,
              top=(.2, .17, .4), mid=(.85, .5, .42), hor=(1.0, .68, .33), sp=(.3, .5), sc=(1., .62, .3), shc=Q, spec=.3, shs=.8)
STREET = dict(SUNNY, L=(.55, .6, .55), sun=(1.15, 1.0, .82), shc=(0, 0, -10), amb=.8)
def dq_env(b, k=1., extra=()):
    return dict(NIGHT_INT, amb=.5, sun=(.2, .22, .32), shc=DQ, lights=dq_lamps(b, k) + list(extra))
def cave_env(extra=(), k=1.):
    x, y, z = CAVE
    return dict(NIGHT_INT, amb=.42, sun=(.12, .1, .16), lights=[((x, 6, z + 4), 12., (.9 * k, .25 * k, .2 * k)), ((x - 6, 3, z + 2), 9., (.25, .3, .7)), ((x + 6, 3, z + 2), 9., (.4, .25, .6))] + list(extra))

# ---------------------------------------------------------------- places
JT = qp(0, DAIS_H, 2.4)                      # Jake touching the tower (faces -z)
JD = qp(-2.0, DAIS_H, 2.7)                   # duel: Jake (faces +x)
KD = qp(2.1, DAIS_H, 2.7)                    # duel: Kade (faces -x)
YJ, YK = math.pi / 2, -math.pi / 2
KL = qp(3.4, 0, 7.6)                         # Kade laughing at the touch ceremony (beside the dais)
STAND_W = stand_spots(-1, n=7, seed=1); STAND_E = stand_spots(1, n=7, seed=2)
ROPE_W = floor_spots(9, -7.2, -2.4, 6.5, 17., seed=3, avoid=((VIP[0], VIP[2], 2.2), (NOTICE[0], NOTICE[2], 1.2)))
ROPE_E = floor_spots(10, 2.4, 7.2, 6.5, 17., seed=4)
SOUTH = floor_spots(14, -6, 6, 17.5, 23., seed=5)
ALL = ROPE_W + ROPE_E + SOUTH
def crowd_all(b, T_, cam, react='happy', laugh=0., jump=0., look=None, stands=True, scared=0.):
    lk = look or qp(0, 1.5, 1)
    crowd(b, ROPE_W, T_, lk, react, laugh, jump, seed=3, cam=cam, scared=scared); crowd(b, ROPE_E, T_, lk, react, laugh, jump, seed=4, cam=cam, scared=scared)
    crowd(b, SOUTH, T_, lk, react, laugh, jump, seed=5, cam=cam, scared=scared)
    if stands:
        crowd(b, STAND_W, T_, lk, react, laugh, jump, seed=1, cam=cam, sit=1., scared=scared); crowd(b, STAND_E, T_, lk, react, laugh, jump, seed=2, cam=cam, sit=1., scared=scared)
def ctags(cam, k=1., stands=False):
    L = tags_for(cam, ROPE_W + ROPE_E + SOUTH, k, seed=1)
    if stands: L += tags_for(cam, STAND_W + STAND_E, k, seed=2)
    return L
def htag(cam, o, txt, col=GOLD, h=.5, k=1., up=.8): return tag(cam, head_top(o, up), txt, col, h, k)
def kz(L): return [d for d in L if d]
def mv(cam, a, b_, u, d, f=ease):
    """dolly the camera eye from a to b over the shot"""
    return dict(cam, eye=lerp(a, b_, f(u / d)))

# =============================================================== 1. the world (0 - 24.5)
@shot('s01', 0.)
def s01(T_, u, d):
    b = B(); crown_tower(b, T_); stones(b, T_, '#9FE6FF', .5)
    cam = dict(eye=lerp(qp(16, 16, 46), qp(11, 9, 31), eo(u / d)), tgt=qp(0, 14, -2), fov=62)
    crowd_all(b, T_, cam, 'happy', look=qp(0, 6, -1))
    return dict(dyn=b, cam=cam, env=DAY, tone='pop', bloom=.22, decals=ctags(cam, stands=True), title=('THE RANK\nZERO', .1, 3.9, 330))
@shot('s02', at('it said'))
def s02(T_, u, d):
    b = B(); crown_tower(b, T_); o = jake(b, JT, 0., expr='sad', head=(0, .08, 0), blink=blink(T_))
    cam = cam_on(JT, 0., 'medium', side=18); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .15), u, d)
    crowd(b, SOUTH[:6], T_, JT, 'happy', laugh=.4, seed=5, cam=cam)
    k = pop(T_, wt('nothing') - .05)
    return dict(dyn=b, cam=cam, env=DAY, tone='day', decals=kz([htag(cam, o, '0', ZERO, .55, k)]), punch=(wt('nothing'), 1.06, (540, 700)))
@shot('s03', at('every morning'))
def s03(T_, u, d):
    b = B(); crown_tower(b, T_, 1.)
    a = .5 + .25 * u / d; R = 52
    cam = dict(eye=qp(math.sin(a) * R, 22 + 4 * u / d, math.cos(a) * R), tgt=qp(0, 16, -2), fov=60)
    return dict(dyn=b, cam=cam, env=MORN, tone='morning', bloom=.3)
@shot('s04', at('rank numbers'))
def s04(T_, u, d):
    b = B(); cam = dict(eye=lerp(qp(-3, 2.6, 23), qp(-2.4, 2.5, 21), ease(u / d)), tgt=qp(1, 2.0, 11), fov=52)
    crowd(b, ROPE_W + ROPE_E + SOUTH, T_, qp(0, 4, 0), 'happy', seed=6, cam=cam, cull=5.)
    L = []
    for i, p in enumerate(ROPE_W + ROPE_E + SOUTH):
        dd = math.dist(p, cam['eye'])
        if dd < 4.5 or dd > 22: continue
        n, c = rank_of(i, 1); t_ = tag(cam, (p[0], p[1] + 2.4, p[2]), n, c, .5, pop(T_, wt('floated') - .4 + (i % 9) * .09))
        if t_: L.append(t_)
    return dict(dyn=b, cam=cam, env=DAY, tone='pop', decals=L)
def rich(b, p, yaw, T_, k=1.):
    o = char(b, p, yaw, 'prest', expr='happy', head=bob(T_), blink=blink(T_)); glow_aura(b, o, T_, .8 * k); return o
@shot('s05', at('the higher'))
def s05(T_, u, d):
    b = B(); p1 = qp(-1.2, 0, 12.); p2 = qp(1.3, 0, 12.6)
    o1 = rich(b, p1, .25, T_); o2 = char(b, p2, -.2, 'n1', expr='sad', head=(0, .15, 0), blink=blink(T_, 2), arms={'l': (-.1, .05), 'r': (-.1, .05)})
    cam = cam_two(p1, p2, 'full', side=0.); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .12), u, d)
    k1 = pop(T_, wt('higher') + .05); k2 = pop(T_, wt('brighter') - .1)
    env = dict(DAY, lights=[((p1[0], 2.2, p1[2] + .8), 5., (1.2 * k2, 1.0 * k2, .4 * k2))])
    return dict(dyn=b, cam=cam, env=env, tone='pop', decals=kz([htag(cam, o1, '92', GOLD, .45, k1), htag(cam, o2, '4', RED, .45, k1)]))
@shot('s06', at('gold ranks'))
def s06(T_, u, d):
    b = B(); crown_tower(b, T_)
    cam = dict(eye=qp(-4, 2.0, 22), tgt=lerp(qp(-14, 16, -40), qp(-18, 34, -46), ease(u / d)), fov=64)
    sp = [qp(-6 + i * 1.3, 0, 15 + (i % 2) * .8) for i in range(6)]
    crowd(b, sp, T_, qp(-14, 30, -40), 'happy', seed=8, cam=cam)
    return dict(dyn=b, cam=cam, env=DAY, tone='pop', bloom=.2)
@shot('s07', at('red ranks'))
def s07(T_, u, d):
    b = B(); L = []
    cam = dict(eye=lerp((2.2, 2.3, 8.), (1.6, 2.1, 6.), ease(u / d)), tgt=(-4, 1.2, -6), fov=52)
    for i, (x, z) in enumerate(((-5.4, 1.), (-5.0, -3.5), (-5.6, -8.), (4.8, -5.))):
        o = char(b, (x, .16, z), (.4 if x < 0 else -.6) + .3 * math.sin(T_ * 3 + i), ['k3', 'n2', 'mail', 'k2'][i], expr='sad', head=(0, .2, 0),
                 arms={'r': (-.7 + .25 * math.sin(T_ * 6 + i), .1), 'l': (-.6 + .25 * math.sin(T_ * 6 + i), -.1)}, blink=blink(T_, i))
        broom(b, o, 'r', T_ + i); n = str(3 + i * 4); t_ = htag(cam, o, n, RED, .4, pop(T_, T_ - u + .1 + i * .1), .8)
        if t_: L.append(t_)
    return dict(dyn=b, cam=cam, env=STREET, tone='day', decals=L)
@shot('s08', at('and zeros'))
def s08(T_, u, d):
    b = B(); env = dq_env(b); x, y, z = DQ
    cam = dict(eye=lerp((x + .8, 2.6, z + 12), (x + .5, 2.2, z + 7), ease(u / d)), tgt=(x - .3, 1.8, z - 8), fov=54)
    L = []
    for i, (px, pz, yw) in enumerate(((-1.6, 1.5, .5), (1.8, -2., -.8), (-2.0, -6., 1.), (1.2, -9., -.3))):
        o = char(b, (x + px, 0, z + pz), yw, ['old', 'k1', 'gran', 'n1'][i], expr='sad', head=(0, .2, 0), blink=blink(T_, i)); t_ = htag(cam, o, '0', ZERO, .38, pop(T_, wt('zeros') + i * .1), .8)
        if t_: L.append(t_)
    return dict(dyn=b, cam=cam, env=env, tone='night', bloom=.35, decals=L)

# =============================================================== 2. the touch (24.5 - 41.4)
@shot('s09', at('on my nineteenth'))
def s09(T_, u, d):
    b = B(); crown_tower(b, T_)
    k = ease(u / 2.6); p = lerp(qp(0, 0, 9.5), qp(0, DAIS_H, 4.0), k)
    o = jake(b, p, math.pi, walk=wp(u) if k < 1 else 0., expr='worried', blink=blink(T_))
    cam = dict(eye=lerp(qp(3.4, 2.4, 14.5), qp(2.6, 2.2, 10.5), ease(u / d)), tgt=(p[0], 2.6, p[2] - 2), fov=56)
    crowd_all(b, T_, cam, 'neutral', look=p, stands=True)
    return dict(dyn=b, cam=cam, env=DAY, tone='day', label=('JAKE', T_ - u + .1), decals=kz([htag(cam, o, '?', WHITE, .45, 1.)]))
@shot('s10', at('the whole city'))
def s10(T_, u, d):
    b = B(); crown_tower(b, T_, 1. + .4 * ease((T_ - wt('watched')) / .5))
    o = jake(b, JT, math.pi, arms={'r': (-1.45, -.05)}, expr='worried', blink=blink(T_))
    cam = dict(eye=lerp(qp(-5.5, 3.2, 17), qp(-4.6, 3.0, 14.5), ease(u / d)), tgt=qp(0, 3.4, 0), fov=58)
    crowd_all(b, T_, cam, 'shock', look=JT, stands=True)
    hp = pt(o['r']); P.burst(b, hp, T_, T_ - u + .3, '#BFF2FF', n=10, r=1.0)
    return dict(dyn=b, cam=cam, env=DAY, tone='day', bloom=.25)
@shot('s11', at('it went'))
def s11(T_, u, d):
    b = B(); dk = ease((T_ - wt('dark')) / .25); crown_tower(b, T_, 1., dark=dk)
    o = jake(b, JT, math.pi, arms={'r': (-1.45, -.05)}, expr='shock', blink=0.)
    cam = dict(eye=qp(2.8, 1.2, 7.6), tgt=qp(0, 9, -1), fov=66)
    env = dict(DAY, amb=.8 - .3 * dk, sun=tuple(v * (1 - .45 * dk) for v in DAY['sun']))
    return dict(dyn=b, cam=cam, env=env, tone='day', flash=wt('dark'), shake=(wt('dark'), .4, 7))
@shot('s12', at('zero'))
def s12(T_, u, d):
    b = B(); crown_tower(b, T_, 1., dark=1.); o = jake(b, JT, 0., expr='shock', blink=0., head=(0, -.05, 0))
    cam = cam_on(JT, 0., 'medium', side=-10); k = pop(T_, wt('zero') - .02, .3)
    return dict(dyn=b, cam=cam, env=dict(DAY, amb=.55), tone='day', decals=kz([htag(cam, o, '0', ZERO, .9, k, 1.15)]), punch=(wt('zero'), 1.1, (540, 640)), shake=(wt('zero'), .35, 10),
                nocap=True)
@shot('s13', at('kade laughed'))
def s13(T_, u, d):
    b = B(); crown_tower(b, T_, 1., dark=1.)
    o = kade(b, KL, to_yaw(KL, JT), expr='happy', mouth=.5 + .35 * math.sin(T_ * 13), head=(0, -.12 * abs(math.sin(T_ * 9)), 0), arms={'r': (-1.5, .1)}, blink=blink(T_))
    glow_aura(b, o, T_, .9)
    cam = cam_on(KL, to_yaw(KL, JT), 'medium', side=-28)
    return dict(dyn=b, cam=cam, env=DAY, tone='pop', label=('KADE', T_ - u + .1, 250), decals=kz([htag(cam, o, '99', GOLD, .5, 1.)]))
@shot('s14', SIDE[0]['at'] - .1)
def s14(T_, u, d):
    b = B(); crown_tower(b, T_, 1., dark=1.)
    o = kade(b, KL, to_yaw(KL, JT), expr='happy', arms={'r': (-1.55, .1)}, mouth=talk(T_, T_ - u + .1, T_ - u + 3.1), blink=blink(T_))
    jo = jake(b, JT, to_yaw(JT, KL), expr='sad', head=(0, .12, 0), blink=blink(T_, 1)); glow_aura(b, o, T_, .9)
    cam = cam_on(KL, to_yaw(KL, JT), 'medium', side=-40)
    return dict(dyn=b, cam=cam, env=DAY, tone='pop', nocap=True, bubbles=[('A ZERO? GO BACK TO\nTHE DARK, RAT.', T_ - u + .12, T_ - u + 3.3, head_top(o, .6), 'r')],
                decals=kz([htag(cam, o, '99', GOLD, .45, 1.)]))
@shot('s15', at('rank ninety-nine'))
def s15(T_, u, d):
    b = B(); crown_tower(b, T_, 1., dark=1.)
    o = kade(b, KL, to_yaw(KL, JT) + .4, expr='happy', arms={'l': (-.4, .5), 'r': (-.4, -.5)}, head=(0, -.15, 0), blink=blink(T_)); glow_aura(b, o, T_, 1.3)
    sparks(b, KL, T_, '#FFD54A', 16, 1.4, 3.)
    cam = cam_on(KL, to_yaw(KL, JT) + .4, 'low', side=10); cam['eye'] = lerp(cam['eye'], (cam['eye'][0], cam['eye'][1] - .1, cam['eye'][2]), u / d)
    k = pop(T_, wt('ninety-nine') - .05, .3)
    return dict(dyn=b, cam=cam, env=DAY, tone='pop', bloom=.25, decals=kz([htag(cam, o, '99', GOLD, .8, k, 1.0)]))
@shot('s16', at('then everyone'))
def s16(T_, u, d):
    b = B(); crown_tower(b, T_, 1., dark=1.); o = jake(b, JT, 0., expr='sad', head=(0, .2, 0), blink=blink(T_))
    cam = dict(eye=lerp(qp(5.5, 3.4, 21), qp(4.6, 3.0, 18.5), ease(u / d)), tgt=qp(0, 1.4, 3.5), fov=58)
    crowd_all(b, T_, cam, 'happy', laugh=1., look=JT, stands=True)
    return dict(dyn=b, cam=cam, env=DAY, tone='day', shake=(wt('laughed', 1), .5, 5), decals=kz([htag(cam, o, '0', ZERO, .55, 1.)]))

# =============================================================== 3. night in the Dim Quarter (41.4 - 59.2)
DJ = (DQ[0] - .6, 0, DQ[2] + 1.0); DE = (DQ[0] + .9, 0, DQ[2] + 1.6)
@shot('s17', at('that night'))
def s17(T_, u, d):
    b = B(); env = dq_env(b)
    jo = jake(b, DJ, to_yaw(DJ, DE) - .3, expr='sad', head=(0, .18, 0), blink=blink(T_)); eo_ = emma(b, DE, to_yaw(DE, DJ), expr='worried', mouth=talk(T_, wt('emma'), ate('forget it')), blink=blink(T_, 3))
    cam = cam_two(DJ, DE, 'medium', side=-10.)
    return dict(dyn=b, cam=cam, env=env, tone='night', label=('EMMA', wt('emma') - .1), decals=kz([htag(cam, jo, '0', ZERO, .35, 1.), htag(cam, eo_, '41', RED, .35, 1.)]))
@shot('s18', at("but i couldn't"))
def s18(T_, u, d):
    b = B(); k = 1. if T_ < wt('angry') else .65 + .35 * math.sin(T_ * 40) ** 2; env = dq_env(b, k)
    jo = jake(b, DJ, .2, expr='angry', arms={'l': (-.25, .15), 'r': (-.25, -.15)}, head=(0, .05, 0), blink=0.)
    cam = cam_on(DJ, .2, 'medium', side=12); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .1), u, d)
    return dict(dyn=b, cam=cam, env=env, tone='night', shake=(wt('angry'), .3, 3))
@shot('s19', at('every light'))
def s19(T_, u, d):
    b = B(); x, y, z = DQ
    on = T_ < wt('flickered') - .2 or (math.sin(T_ * 37) > .1 and math.sin(T_ * 11) > -.3); k = 1. if on else .08
    env = dq_env(b, k); jake(b, DJ, math.pi, expr='angry', blink=0.)
    cam = dict(eye=(x - .2, 3.4, z + 9.5), tgt=(x - .5, 1.6, z - 8), fov=58)
    return dict(dyn=b, cam=cam, env=dict(env, amb=.5 if on else .3), tone='night', bloom=.4)
@shot('s20', at('and it got'))
def s20(T_, u, d):
    b = B(); env = dq_env(b); sx, _, sz = STAT
    jp = (sx + 2.2, 0, sz + 4.2); jo = jake(b, jp, to_yaw(jp, STAT), expr='worried', blink=blink(T_))
    tu = ease((T_ - wt('turned')) / 1.0); ey = statue(b, T_, .5 + -.95 * tu, eyes=ease((T_ - wt('look')) / .3))
    if T_ < wt('statue'):
        cam = dict(eye=(jp[0] + 1.4, 2.4, jp[2] + 3.4), tgt=(sx, 2.6, sz), fov=52)
    else:
        cam = dict(eye=lerp((sx + 1.4, 3.2, sz + 5.0), (sx + 1.0, 3.4, sz + 3.6), ease((T_ - wt('statue')) / 2.5)), tgt=(sx, 3.4, sz), fov=50)
    env['lights'] = env['lights'] + [(ey, 4., (.4 * tu, 1.2 * tu, 1.4 * tu))]
    return dict(dyn=b, cam=cam, env=env, tone='night', bloom=.4, punch=(wt('look') + .05, 1.06, (540, 800)))
SIDE21 = 180.
@shot('s21', at('a dead lantern'))
def s21(T_, u, d):
    b = B(); env = dq_env(b); lx, _, lz = LANT; jp = (lx - .9, 0, lz + .9)
    on = ease((T_ - wt('lit')) / .25)
    jo = jake(b, jp, to_yaw(jp, LANT), arms={'l': (-2.1 * ease(u / .8), .05)}, expr='shock' if on > .5 else 'worried', blink=blink(T_))
    c = lantern(b, on)
    if on > 0: env['lights'] = env['lights'] + [(c, 7., (.5 * on, 1.4 * on, 1.8 * on))]; P.burst(b, c, T_, wt('lit'), '#BFF2FF', n=10, r=1.2)
    cam = cam_two(jp, (LANT[0], 0, LANT[2]), 'medium', side=SIDE21)
    return dict(dyn=b, cam=cam, env=env, tone='night', bloom=.4)
@shot('s22', at('nobody else'))
def s22(T_, u, d):
    b = B(); env = dq_env(b); lx, _, lz = LANT; c = lantern(b, 1.); env['lights'] = env['lights'] + [(c, 7., (.5, 1.4, 1.8))]
    ep = (lx + .3, 0, lz + 2.4); eo_ = emma(b, ep, to_yaw(ep, (lx - .9, 0, lz + .9)), expr='shock', blink=0.)
    jake(b, (lx - .9, 0, lz + .9), to_yaw((lx - .9, 0, lz + .9), ep), expr='worried')
    cam = cam_on(ep, to_yaw(ep, (lx - .9, 0, lz + .9)), 'medium', side=-35)
    return dict(dyn=b, cam=cam, env=env, tone='night', bloom=.4)

# =============================================================== 4. the Tower Trial (59.2 - 85.7)
@shot('s23', at('then came'))
def s23(T_, u, d):
    b = B(); crown_tower(b, T_, 1., dark=0.)
    cam = dict(eye=lerp(qp(9, 10, 30), qp(6, 7, 24), ease(u / d)), tgt=qp(0, 4, 0), fov=60)
    crowd_all(b, T_, cam, 'happy', jump=.6, look=qp(0, 1.5, 2), stands=True)
    return dict(dyn=b, cam=cam, env=SUNSET, tone='eve', bloom=.25, label=('THE TOWER TRIAL', wt('trial') - .2))
@shot('s24', at('anyone can'))
def s24(T_, u, d):
    b = B(); crown_tower(b, T_)
    cam = dict(eye=lerp(qp(-6.5, 2.3, 9.5), qp(-6., 2.6, 7.5), ease(u / d)), tgt=qp(12, 2.2, 2.5), fov=58)
    crowd(b, STAND_E, T_, qp(0, 1.5, 2), 'happy', 0., .8, seed=2, cam=cam, sit=1.)
    o = rich(b, qp(3.6, DAIS_H, 2.5), -math.pi / 2, T_)
    return dict(dyn=b, cam=cam, env=SUNSET, tone='eve', decals=tags_for(cam, STAND_E, seed=2) + kz([htag(cam, o, '87', GOLD, .45, pop(T_, wt('gold', 1) - .1))]))
@shot('s25', at('i signed'))
def s25(T_, u, d):
    b = B(); crown_tower(b, T_)
    k = ease(u / 1.2); jp = lerp(qp(-2.0, 0, 7.), JD, k)
    jo = jake(b, jp, YJ if k > .9 else to_yaw(jp, JD), walk=wp(u) if k < 1 else 0., expr='angry', blink=blink(T_))
    ko = kade(b, KD, YK, expr='happy' if T_ < wt('kade', 1) else 'smile', blink=blink(T_, 2)); glow_aura(b, ko, T_, .9)
    cam = cam_two(JD, KD, 'full', side=0.); cam = dict(cam, eye=(cam['eye'][0], cam['eye'][1] + .2, cam['eye'][2]))
    crowd(b, SOUTH, T_, qp(0, 1.5, 2), 'shock', seed=5, cam=cam)
    return dict(dyn=b, cam=cam, env=SUNSET, tone='eve', decals=kz([htag(cam, jo, '0', ZERO, .4, 1.), htag(cam, ko, '99', GOLD, .4, 1.)]), punch=(wt('kade', 1), 1.06, (540, 760)))
@shot('s26', SIDE[1]['at'] - .1)
def s26(T_, u, d):
    b = B(); crown_tower(b, T_)
    ko = kade(b, KD, YK, expr='smile', arms={'r': (-1.2 - .5 * ease(u / 1.5), -.1)}, mouth=talk(T_, T_ - u + .1, T_ - u + 2.5), blink=blink(T_)); glow_aura(b, ko, T_, 1.)
    P.orb(b, pt(ko['r']), .18 + .12 * ease(u / 2), '#FFF4C4', '#FFC23A')
    jake(b, JD, YJ, expr='angry')
    cam = cam_on(KD, YK, 'medium', side=-30)
    return dict(dyn=b, cam=cam, env=SUNSET, tone='eve', nocap=True, bloom=.3, bubbles=[("LET'S SEE WHAT\nNOTHING CAN DO.", T_ - u + .12, T_ - u + 2.6, head_top(ko, .6), 'l')],
                decals=kz([htag(cam, ko, '99', GOLD, .4, 1.)]))
def fire_at(b, a, c, T_, t0, dur=.45, col='#FFB43A'):
    """fireball travelling from a to c starting at t0; returns 1 once it hits"""
    u = (T_ - t0) / dur
    if u < 0: return 0.
    if u <= 1:
        p = lerp(a, c, u); s = .45
        b.add(p, (s, s, s), '#FF8A1E', mesh=SPH, emis=.9, fog=.2); b.add(p, (s * .6,) * 3, '#FFE08A', mesh=SPH, emis=1., fog=.1)
        for k in range(5): q = lerp(a, c, max(0., u - .05 * (k + 1))); b.add(q, (s * (.8 - k * .13),) * 3, col, mesh=SPH, emis=.8, fog=.2)
        return 0.
    return 1.
@shot('s27', at('he hit'))
def s27(T_, u, d):
    b = B(); crown_tower(b, T_)
    ko = kade(b, KD, YK, expr='angry', arms={'r': (-1.6, -.1), 'l': (-1.6, .1)}, lean=-.1, blink=0.); glow_aura(b, ko, T_, 1.)
    jo = jake(b, JD, YJ, expr='angry', arms={'l': (-.4, .3), 'r': (-.4, -.3)})
    hit = fire_at(b, pt(ko['r']), pt(jo['root'], (0, 1.5, 0)), T_, wt('hit') + .05)
    cam = dict(eye=qp(5.0, 2.5, 5.6), tgt=qp(-1.2, 1.9, 2.4), fov=54)
    crowd(b, ROPE_W, T_, qp(0, 1.5, 2), 'shock', seed=3, cam=cam, scared=1.)
    return dict(dyn=b, cam=cam, env=SUNSET, tone='eve', bloom=.3, decals=kz([htag(cam, ko, '99', GOLD, .4, 1.)]))
@shot('s28', at('gold fire'))
def s28(T_, u, d):
    b = B(); crown_tower(b, T_)
    ko = kade(b, KD, YK, expr='angry', arms={'r': (-1.6, -.1), 'l': (-1.6, .1)}, blink=0.); glow_aura(b, ko, T_, 1.)
    jo = jake(b, JD, YJ, expr='angry', arms={'l': (-.5, .3), 'r': (-.5, -.3)}, lean=.06)
    tgt = pt(jo['root'], (0, 1.5, 0)); t0 = T_ - u
    for i in range(3):
        if fire_at(b, pt(ko['r' if i % 2 else 'l']), tgt, T_, t0 + .05 + i * .3, .3): P.burst(b, tgt, T_, t0 + .35 + i * .3, '#FFB43A', n=12, r=1.6)
    cam = cam_on(JD, YJ, 'full', side=-40); cam['tgt'] = lerp(cam['tgt'], qp(0, 1.8, 2.7), .35)
    return dict(dyn=b, cam=cam, env=dict(SUNSET, lights=[(tgt, 6., (2., 1.1, .3))]), tone='eve', bloom=.35, shake=(t0 + .35, .9, 9), lines=(t0, t0 + 1.))
@shot('s29', at('lightning'))
def s29(T_, u, d):
    b = B(); crown_tower(b, T_)
    ko = kade(b, KD, YK, expr='angry', arms={'r': (-2.4, -.1), 'l': (-1.6, .1)}, blink=0.); glow_aura(b, ko, T_, 1.)
    jo = jake(b, JD, YJ, expr='angry', arms={'l': (-.5, .3), 'r': (-.5, -.3)})
    tgt = pt(jo['root'], (0, 1.5, 0)); a = pt(ko['l']); fl = int(T_ * 15) % 2
    if T_ > wt('lightning') + .05:
        rg = np.random.default_rng(int(T_ * 15)); pts = [a]
        for k in range(1, 6): pts.append(tuple(np.array(lerp(a, tgt, k / 6)) + rg.uniform(-.35, .35, 3)))
        pts.append(tgt)
        for p_, q_ in zip(pts, pts[1:]): P.beam(b, p_, q_, .07, '#DDF4FF')
    cam = dict(eye=qp(-.2, 3.0, 11.5), tgt=qp(0, 1.9, 2.4), fov=56)
    crowd(b, SOUTH + ROPE_E, T_, qp(0, 1.5, 2), 'shock', seed=5, cam=cam, scared=1., jump=.3)
    return dict(dyn=b, cam=cam, env=dict(SUNSET, lights=[(tgt, 8., (1. + fl, 1.2 + fl, 1.6 + fl))]), tone='eve', bloom=.4, flash=wt('lightning') + .05, shake=(wt('screamed'), .6, 6))
@shot('s30', at('but the light'))
def s30(T_, u, d):
    b = B(); crown_tower(b, T_)
    k = ease((T_ - wt('into')) / .8)
    jo = jake(b, JD, YJ, expr='worried' if T_ < wt('into') else 'shock', arms={'l': (-.3 - .4 * k, .5), 'r': (-.3 - .4 * k, -.5)}, blink=blink(T_))
    c = pt(jo['root'], (0, 1.35, 0))
    for i in range(10):   # light spiralling into him
        a = T_ * 3 + i * .628; r = 1.6 - 1.2 * ((T_ * .9 + i * .1) % 1.)
        b.add((c[0] + math.sin(a) * r, c[1] + math.cos(a * 1.3) * .6, c[2] + math.cos(a) * r), (.16,) * 3, '#FFD54A' if i % 2 else '#BFF2FF', mesh=SPH, emis=1., fog=.2)
    aura(b, jo, T_, .5 + .5 * k, '#BFF2FF')
    cam = cam_on(JD, YJ, 'medium', side=25); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .2), u, d)
    return dict(dyn=b, cam=cam, env=dict(SUNSET, lights=[(c, 5., (.8 + k, 1. + k, 1.3 + k))]), tone='eve', bloom=.35)
@shot('s31', at('my hand'))
def s31(T_, u, d):
    b = B(); crown_tower(b, T_)
    jo = jake(b, JD, YJ, expr='neutral', arms={'r': (-1.5, .25)}, head=(.25, .1, 0), blink=0.)
    hand_glow(b, jo, 'r', T_, ease((T_ - wt('glow')) / .4) + .3 * ease((T_ - wt('hand')) / .5)); aura(b, jo, T_, .8, '#BFF2FF')
    ek = ease((T_ - wt('eyes')) / .25); glow_eyes(b, jo, ek)
    if T_ < wt('then', 2) - .05:
        cam = cam_on(JD, YJ, 'close', side=-30); cam['tgt'] = lerp(cam['tgt'], pt(jo['r']), .45)
    else:
        cam = cam_on(JD, YJ, 'close', side=0.)
    hp = pt(jo['r'])
    return dict(dyn=b, cam=cam, env=dict(SUNSET, lights=[(hp, 4., (.6, 1.3, 1.6))]), tone='eve', bloom=.45, punch=(wt('eyes') + .05, 1.08, (540, 760)))
@shot('s32', SIDE[2]['at'] - .15)
def s32(T_, u, d):
    b = B(); crown_tower(b, T_)
    ep = qp(-4.6, 0, 8.0); eo_ = emma(b, ep, to_yaw(ep, JD), expr='shock', arms={'l': (-1.4, .3)}, mouth=talk(T_, T_ - u + .2, T_ - u + 2.5), blink=0.)
    jo = jake(b, JD, YJ, expr='neutral'); glow_eyes(b, jo, 1.); aura(b, jo, T_, .8, '#BFF2FF')
    cam = cam_on(ep, to_yaw(ep, JD), 'medium', side=-30)
    crowd(b, ROPE_W, T_, JD, 'shock', seed=3, cam=cam, cull=3.5)
    return dict(dyn=b, cam=cam, env=SUNSET, tone='eve', nocap=True, bubbles=[('JAKE... YOUR EYES.', T_ - u + .15, T_ - u + 2.55, head_top(eo_, .6), 'r')])
@shot('s33', at('then the ground'))
def s33(T_, u, d):
    b = B(); crown_tower(b, T_)
    jo = jake(b, JD, YJ, expr='angry', arms={'l': (-.2, .6), 'r': (-.2, -.6)}, blink=0.); glow_eyes(b, jo, 1.); aura(b, jo, T_, 1.2, '#BFF2FF', 1.)
    k = ease((T_ - wt('ground')) / .5); rg = np.random.default_rng(2)
    for i in range(int(18 * k)):
        a = rg.uniform(0, 2 * math.pi); L_ = rg.uniform(1.5, 4.5)
        b.addM(T(lerp(JD, (JD[0] + math.sin(a) * L_ / 2, JD[1], JD[2] + math.cos(a) * L_ / 2), 1.)) @ Rm(rotY(a)) @ Sc((.08, .03, L_)), '#BFF2FF', emis=1., fog=.2)
    cam = cam_on(JD, YJ, 'low', side=20); cam['tgt'] = (cam['tgt'][0], cam['tgt'][1] + .2, cam['tgt'][2])
    return dict(dyn=b, cam=cam, env=dict(SUNSET, lights=[((JD[0], JD[1] + .3, JD[2]), 6., (.5 * k, 1.2 * k, 1.6 * k))]), tone='eve', bloom=.45, shake=(wt('ground'), 1.2, 8))

# =============================================================== 5. the tower breaks (85.7 - 95.4)
@shot('s34', at('the crown tower cracked'))
def s34(T_, u, d):
    b = B(); tx = wt('exploded'); cr = ease((T_ - wt('cracked')) / .6); sh = clamp((T_ - tx) / 2.2)
    crown_tower(b, T_, 1., crack=cr, shards=sh * 1.0 if T_ > tx else 0.)
    cam = dict(eye=lerp(qp(6, 2.0, 22), qp(8, 2.2, 26), ease((T_ - tx) / 2.)), tgt=qp(0, 13, -1), fov=66)
    jake(b, JD, YJ + .4, expr='neutral'); crowd_all(b, T_, cam, 'shock', look=qp(0, 8, 0), stands=False, scared=1.)
    return dict(dyn=b, cam=cam, env=dict(SUNSET, lights=[(qp(0, 10, -1), 25., (2. * sh, 2.2 * sh, 2.5 * sh))]), tone='eve', bloom=.5, flash=tx + .05,
                shake=(tx, 1.4, 12), lines=(tx, tx + 1.2))
@shot('s35', at('every rank'))
def s35(T_, u, d):
    b = B(); crown_tower(b, T_, shards=1.)
    rg = np.random.default_rng(int(T_ * 6))
    for i in range(30):   # light raining down
        x = rg.uniform(-10, 10); z = rg.uniform(-2, 20); y = (12 - (T_ * 6 + i * 1.7) % 12)
        b.add(qp(x, y, z), (.12, .5, .12), '#BFF2FF' if i % 2 else '#FFE08A', emis=1., fog=.2)
    cam = dict(eye=lerp(qp(-3, 3.0, 24), qp(-2.4, 2.7, 21.5), ease(u / d)), tgt=qp(1, 1.9, 11), fov=54)
    crowd(b, ROPE_W + ROPE_E + SOUTH, T_, qp(0, 4, 0), 'shock', seed=6, cam=cam, scared=1.)
    L = []
    for i, p in enumerate(ROPE_W + ROPE_E + SOUTH):
        dd = math.dist(p, cam['eye'])
        if dd < 4.5 or dd > 22: continue
        n, c = rank_of(i, 1); kk = 1. - clamp((T_ - wt('dark', 1) + .5 - (i % 9) * .06) / .12)
        t_ = tag(cam, (p[0], p[1] + 2.4, p[2]), n, c, .5, kk)
        if t_: L.append(t_)
    return dict(dyn=b, cam=cam, env=SUNSET, tone='eve', decals=L)
@shot('s36', at("kade's"))
def s36(T_, u, d):
    b = B(); crown_tower(b, T_, shards=1.)
    ko = kade(b, KD, YK + .3, expr='shock', arms={'l': (-.4, .4), 'r': (-.4, -.4)}, head=(0, .1, 0), blink=0.)
    glow_aura(b, ko, T_, 1. - clamp((T_ - wt('gone')) / .3))
    cam = cam_on(KD, YK + .3, 'medium', side=15)
    k = 1. if T_ < wt('gone') else (0. if T_ > wt('gone') + .3 else (1. if int(T_ * 30) % 2 else .0))
    L = kz([htag(cam, ko, '99', GOLD, .55, k)])
    return dict(dyn=b, cam=cam, env=SUNSET, tone='eve', decals=L, glitch=(wt('gone'), .3), punch=(wt('gone'), 1.06, (540, 700)))

# =============================================================== 6. the truth (95.4 - 111.6)
@shot('s37', at("that's when"))
def s37(T_, u, d):
    b = B(); jo = jake(b, JD, YJ + .6, expr='neutral', arms={'r': (-1.3, .25)}, head=(.3, .25, 0), blink=blink(T_)); glow_eyes(b, jo, .6); aura(b, jo, T_, .8, '#BFF2FF')
    hand_glow(b, jo, 'r', T_, .7)
    cam = cam_on(JD, YJ + .6, 'medium', side=-25); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .15), u, d)
    return dict(dyn=b, cam=cam, env=dict(SUNSET, lights=[(pt(jo['r']), 4., (.5, 1.2, 1.5))]), tone='eve', bloom=.35)
def drink_scene(b, T_, cam, k=1.):
    crown_tower(b, T_, 1.)
    crowd(b, ROPE_W + ROPE_E + SOUTH, T_, qp(0, 6, 0), 'sad', seed=6, cam=cam)
    tp = qp(0, 20, -1.5)
    for i, p in enumerate(ROPE_W + ROPE_E + SOUTH):
        if math.dist(p, cam['eye']) < 3: continue
        thread(b, (p[0], p[1] + 1.4, p[2]), tp, T_, '#FFE08A', .04, ph=i * .13)
@shot('s38', at('the tower never'))
def s38(T_, u, d):
    b = B(); cam = dict(eye=lerp(qp(10, 5, 26), qp(8, 6.5, 22), ease(u / d)), tgt=qp(0, 8, 0), fov=62); drink_scene(b, T_, cam)
    return dict(dyn=b, cam=cam, env=dict(MORN, amb=.5, sun=(.75, .7, .62)), tone='eve', fx='blue', bloom=.3)
@shot('s39', at('every morning', 1))
def s39(T_, u, d):
    b = B(); cam = dict(eye=lerp(qp(-3, 2.2, 15), qp(-2.4, 2.4, 13.5), ease(u / d)), tgt=qp(2, 3.6, 6), fov=56); drink_scene(b, T_, cam)
    return dict(dyn=b, cam=cam, env=dict(MORN, amb=.5, sun=(.75, .7, .62)), tone='eve', fx='blue', bloom=.3)
@shot('s40', at('i was a zero'))
def s40(T_, u, d):
    b = B(); H_ = wt('only') - .1; k = ease((T_ - H_) / .6)
    jo = jake(b, JD, .35, expr='smile' if T_ > H_ else 'neutral', arms={'l': (-.3 - .4 * k, .5), 'r': (-.3 - .4 * k, -.5)}, blink=blink(T_))
    glow_eyes(b, jo, .7 + .3 * k); aura(b, jo, T_, .9 + .5 * k, '#BFF2FF', 1.1); wings(b, jo, T_, k, T_ * 2)
    sparks(b, JD, T_, '#BFF2FF', 20, 2., 5.)
    if T_ < H_: cam = cam_on(JD, .35, 'medium', side=10)
    else: cam = cam_on(JD, .35, 'low', side=-5, dist=5.); cam['fov'] = 58; cam['tgt'] = (cam['tgt'][0], cam['tgt'][1] + .5, cam['tgt'][2])
    crowd(b, SOUTH, T_, JD, 'shock', seed=5, cam=cam, cull=4.)
    return dict(dyn=b, cam=cam, env=dict(SUNSET, lights=[(pt(jo['root'], (0, 1.4, .6)), 6., (.6 + k, 1.1 + k, 1.4 + k))]), tone='eve', bloom=.4,
                decals=kz([htag(cam, jo, '0', ZERO, .5, 1. - k), htag(cam, jo, '∞' if False else 'MAX', (150, 240, 255), .5, pop(T_, H_ + .2))]), flash=H_)

# =============================================================== 7. the thing under the city (111.6 - 125.2)
@shot('s41', at('but the tower'))
def s41(T_, u, d):
    b = B(); jo = jake(b, JD, 0., expr='worried', head=(0, .45, 0), blink=blink(T_)); aura(b, jo, T_, .4, '#BFF2FF')
    rg = np.random.default_rng(7)
    for i in range(12):
        a = rg.uniform(0, 2 * math.pi); L_ = rg.uniform(1, 3.5)
        b.addM(T((JD[0] + 1.2 + math.sin(a) * L_ / 2, JD[1] + .01, JD[2] - 1 + math.cos(a) * L_ / 2)) @ Rm(rotY(a)) @ Sc((.1, .03, L_)), '#FF3A1A', emis=.8 * ease(u / d), fog=.2)
    cam = dict(eye=lerp((JD[0] + 1.5, JD[1] + 6.5, JD[2] + 3.5), (JD[0] + 1.2, JD[1] + 7.5, JD[2] + 2.5), ease(u / d)), tgt=(JD[0] + .6, JD[1], JD[2] - .5), fov=56)
    dk = ease(u / d)
    return dict(dyn=b, cam=cam, env=dict(DUSK, amb=.55 - .2 * dk, shc=Q), tone='dusk', bloom=.35)
@shot('s42', at('under the city', 1))
def s42(T_, u, d):
    b = B(); x, y, z = CAVE; abyss_dragon(b, T_, 0., 0., .2, 1.)
    for i in range(14):   # the city's stolen light, flowing down
        a = i * .45; thread(b, (x + math.sin(a) * 6, 14, z - 2 + math.cos(a) * 3), (x, 3.6, z - 1.5), T_, '#FFE08A', .05, i * .17)
    cam = dict(eye=lerp((x + 2, 12, z + 16), (x + 1, 6.5, z + 11), ease(u / d)), tgt=(x, 3.2, z - 3), fov=56)
    return dict(dyn=b, cam=cam, env=cave_env(k=.6), tone='ember', bloom=.4, label=('500 YEARS', wt('five') - .1))
@shot('s43', at('and with'))
def s43(T_, u, d):
    b = B(); x, y, z = CAVE; m = abyss_dragon(b, T_, 0., .25 + .25 * math.sin(T_ * 1.5), .8, 1.)
    cam = dict(eye=lerp((x + 3.5, 4.5, z + 9.5), (x + 2.2, 4.0, z + 7.5), ease(u / d)), tgt=(x, 3.8, z - 2), fov=54)
    return dict(dyn=b, cam=cam, env=cave_env([(m, 4., (1.2, .3, .1))]), tone='ember', bloom=.4, shake=(wt('hungry'), .8, 5))
@shot('s44', at('it opened'))
def s44(T_, u, d):
    b = B(); x, y, z = CAVE; ko = ease((T_ - wt('opened')) / .5); m = abyss_dragon(b, T_, ko, .1, 1., .3)
    cam = dict(eye=lerp((x, 4.6, z + 9.5), (x, 4.5, z + 8.0), ease(u / d)), tgt=(x, 3.9, z - 2), fov=50)
    return dict(dyn=b, cam=cam, env=cave_env([((x, 4, z + 1), 6., (1.5 * ko, .3 * ko, .2 * ko))]), tone='ember', bloom=.5, shake=(wt('opened') + .3, .6, 9),
                punch=(wt('opened') + .4, 1.12, (540, 900)))
@shot('s45', CUT)
def s45(T_, u, d):
    return dict(flat=lambda T_, u, d: np.zeros((H, W, 3), np.uint8), tone='night', nocap=True)
finish(TOTAL)
if __name__ == '__main__': run(sys.argv[1], sys.argv[2:])
