"""'In this town, saving a life pays one million dollars.' Test Short (23 Dec 2026).  python3 film_ml.py lint|sheet|still s05:1.0|render s01,..."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from story import *
import story
import words_ml as WT
from words_ml import *
from props_ml import *
init(WT, hl={'million', 'dollars', 'fell', 'zero', 'early', 'jumped', 'gap', 'top', 'over', 'inch', 'crazy', 'shaking', 'hand', 'hole', 'push', 'save', 'paid', 'ninety', 'free', 'you'})
story.STATIC = mstatic
_c0 = story.cine
def _cine(img, dep, cam, o):
    o.setdefault('dof', 0.); o.setdefault('ao', .5)
    if o['env'].get('_st'): o['decals'] = posters() + list(o.get('decals', ()))
    return _c0(img, dep, cam, o)
story.cine = _cine
PI = math.pi; HPI = math.pi / 2
# ------------------------------------------------------------------ who stands where
FALL = (-.1, .95)                                     # x, z on the platform where the guy goes over the edge
VIC_P = plat(-.35, 1.15)                              # Victor, right behind him
JAKE_P = plat(1.75, 1.35); EMMA_P = plat(2.65, 1.9)
def leo_sit(b, T_, x=-.1, z=-1.15, yaw=HPI - .35, look=0., arms=None, expr='shock', y_=0., **kw):
    """the guy sitting on the track bed, legs forward"""
    return leo(b, (x, -.42 + y_, z), yaw, sit=1., arms=arms or {'l': (-1.0, .5), 'r': (-2.5, .25)}, head=(look, -.12, 0), expr=expr, **kw)
def leo_flat(b, T_, x=-1.2, dy=0., expr='shock', **kw):
    """on his back in the gap, head toward +x (toward the camera)"""
    return leo(b, (x, -GAP_D + .19 + dy, TZ), -HPI, lean=-HPI, arms={'l': (-.05, .05), 'r': (-.05, .05)}, head=(0, .25, 0), expr=expr, **kw)
def jake_flat(b, T_, x=-1.05, dy=0., up=-.75, expr='angry', **kw):
    """face down on top of him, chin up, head toward +x"""
    return jake(b, (x, .02 + dy, TZ), HPI, lean=HPI, arms={'l': (-2.75, .0), 'r': (-2.75, .0)}, head=(0, up, 0), expr=expr, **kw)
AV = ((FALL[0], FALL[1], .9), (VIC_P[0], VIC_P[2], 1.05), (JAKE_P[0], JAKE_P[2], .95), (EMMA_P[0], EMMA_P[2], .85))
MAIN = spots(15, -6.5, 6.5, 1.2, 5.6, seed=4, avoid=AV, gap=1.05)
def board(txts, x=-5.2, y=4.55, z=-1.2, w=3.0):
    im = board_img(txts[0], txts[1]); hh = w * im.shape[0] / im.shape[1]
    return ('sign', (im, [(x + .13, y + hh / 2, z + w / 2), (x + .13, y + hh / 2, z - w / 2), (x + .13, y - hh / 2, z - w / 2), (x + .13, y - hh / 2, z + w / 2)]))
def board_box(b, x=-5.2, y=4.55, z=-1.2, w=3.0):
    b.add((x, y, z), (.2, w / 3 + .16, w + .16), '#2A2E3C', mesh=RBOX)
    for dz in (-1.1, 1.1): b.add((x, y + 2.8, z + dz), (.07, 4.6, .07), '#9DB4B6')

# ================================================================== the film
def pop_flash(u, t, amt=120):
    k = u - t; return [('flash', (amt * (1 - k / .13),))] if 0 <= k < .13 else []
def tracks_cam(k=0., pan=0.):
    """low on the tracks: the person in danger, the train right behind his head, the platform on the left. pan 1 = follow the fall"""
    return dict(eye=(4.75 - .55 * k, 1.5, -1.2), tgt=(-5.2, 1.5, -.42 + 1.15 * pan), fov=56)
def danger(b, T_, u, xf, price='$1,000,000', col=GREEN, k=1., pop0=.02, who='leo', arms=None):
    """the shared first / last picture: someone on the tracks, the train's lights in the tunnel, the quest marker"""
    train(b, xf, 2)
S01_LAND = .42
@shot('s01', 0.)                      # frame 0: he is falling, the lights are coming, saving him = $1,000,000
def s01(T_, u, d):
    b = B(); xf = -33 + 4.2 * u; train(b, xf, 2); land = S01_LAND
    if u < land:
        k = u / land; p = (lerp((FALL[0] + .1, 0, .28), (-.1, 0, -1.15), k)[0], 1.25 + .35 * k * (1 - k) * 4 * .3 - 1.55 * k * k, .28 - 1.43 * k); w = T_ * 26
        o = leo(b, p, HPI - .5, lean=-.75 - .5 * k, arms={'l': (-2.3 + .5 * math.sin(w), .9), 'r': (-2.6 - .5 * math.sin(w), .9)}, head=(.1, -.1, 0), expr='shock', walk=1.2 + u * 9)
    else:
        lk = -.9 * ease((u - .75) / .3) * (1 - ease((u - 1.7) / .3)); o = leo_sit(b, T_, look=lk, arms={'l': (-1.0, .5), 'r': (-2.6 + .25 * math.sin(T_ * 13), .3)})
    # Victor right behind him: both hands still out at frame 0 (nobody notices the first time)
    h = clamp((u - .16) / .3); vic(b, VIC_P, PI - .15, arms={'l': (-1.5 + 1.3 * h, .05), 'r': (-1.5 + 1.3 * h, .05)} if h < 1 else {'l': (-2.05, -.28), 'r': (-2.05, -.28)}, expr='shock', head=(0, .25, 0))
    tops = crowd(b, T_, [p for p in MAIN if p[0] < 2.2], (0, 0, -1.2), 'shock', arms='mouth')
    hp = over(o, 1.5); q = pop(u + .12, 0., .2) * (1 + .03 * math.sin(T_ * 9))
    return dict(dyn=b, cam=tracks_cam(ease(u / d), 1 - ease((u - .12) / .42)), env=st_env(.86, [headlight(xf, .9), ((1.6, 2.2, -2.2), 6., (.32, .3, .27))]), tone='pop', bloom=.45,
                decals=lamps(xf, 1.1) + [quest((hp[0], max(hp[1], 2.1), hp[2]), k=q)], puffs=[((-.1, .1, -1.1), land, 1.0)], shake=(land, .35, 14))
@shot('s02', at('so when a guy') - .04)
def s02(T_, u, d):
    b = B(); leo_sit(b, T_, look=.6 * math.sin(T_ * 3)); v = vic(b, VIC_P, PI, arms={'l': (-2.05, -.28), 'r': (-2.05, -.28)}, expr='shock', head=(0, .3, 0))
    j = jake(b, JAKE_P, PI + .5, expr='shock', arms={'l': (-.5, .4), 'r': (-.5, .4)}, head=(0, .25, 0)); emma(b, EMMA_P, PI + .55, expr='shock', arms={'l': (-2.05, -.28), 'r': (-2.05, -.28)})
    tops = crowd(b, T_, MAIN, (0, 0, -1.2), 'shock', arms='mouth', jump=0.); k = ease(u / d)
    cam = dict(eye=lerp((2.6, 6.6, 6.1), (1.9, 5.7, 5.7), k), tgt=(-.05, .7, -.55), fov=52)
    return dict(dyn=b, cam=cam, env=st_env(.95), tone='pop', decals=crowd_tags(tops, cam, h=.4) + [tag(over(v), '$90,000,000', GOLD, .5), tag(over(j), '$0', RED, .55)])
@shot('s03', at('everyone looked') - .04)
def s03(T_, u, d):
    b = B(); k = clamp(u / .35); v = vic(b, VIC_P, PI, arms={'r': (-.35, .55), 'l': (-.35, .55)}, expr='smile' if u > .5 else 'neutral', head=(0, .02, 0))
    A = [plat(-1.75, 1.5), plat(1.15, 1.5), plat(-1.35, 2.7), plat(.75, 2.8), plat(-2.6, 2.2), plat(2.1, 2.3), plat(-.2, 3.4)]
    for i, p in enumerate(A):
        tgt_ = to_yaw(p, VIC_P); y0 = PI + .1 * i; dy = (tgt_ - y0 + PI) % (2 * PI) - PI
        char(b, p, y0 + dy * .35 * ease(k), CROWD_L[(i * 5) % 12], expr='shock', head=(clamp(dy * .65, -1.2, 1.2) * ease((u - .05 * i) / .3), .05, 0))
    cam = dict(eye=lerp((.55, 2.7, -3.6), (.15, 2.75, -2.7), ease(u / d)), tgt=(-.3, 2.5, 1.2), fov=46)
    return dict(dyn=b, cam=cam, env=st_env(1.), tone='pop', decals=[tag(over(v, 1.0), '$90,000,000', GOLD, .42)])
@shot('s04', at('ninety lives') - .04)
def s04(T_, u, d):
    b = B(); c = at('ninety million') - (T_ - u); vp = plat(-.3, 1.5); v = vic(b, vp, PI + .12, arms={'r': (-2.75, .25), 'l': (-.6, .75)} if u > c else {'l': (-.6, .75), 'r': (-.6, .75)}, expr='happy', head=(.1 * math.sin(T_ * 2), -.12, 0), blink=blink(T_, 1))
    cash_rain(b, (-.3, 4.0, 3.2), T_, n=34, w=6., h=7., d=2.2); 
    if u > c: cash_burst(b, (-.3, 3.0, 2.4), T_, T_ - u + c, n=44, v=6.5, seed=5)
    val = 90e6 * ease(clamp((u - c + .1) / .35)) if u < c + .3 else 90e6; txt = money(round(val / 1e6) * 1e6) if u > c - .1 else '90 LIVES SAVED'
    a = PI + .12 + lerp((-.5,), (.35,), ease(u / d))[0]; cam = dict(eye=(vp[0] + math.sin(a) * 3.5, 1.45, vp[2] + math.cos(a) * 3.5), tgt=(vp[0], 2.75, vp[2]), fov=52)
    return dict(dyn=b, cam=cam, env=st_env(1.), tone='pop', bloom=.25, decals=[tag(over(v, 1.05), txt, GOLD, .62, 1 + .12 * math.exp(-max(0, u - c) * 9) * (u > c), hi=150)] + pop_flash(u, c),
                punch=(T_ - u + c, 1.1, (540, 820)))
@shot('s05', at('me zero') - .04)
def s05(T_, u, d):
    b = B(); jp = plat(1.4, 1.5); o = jake(b, jp, PI - .06, expr='neutral', head=(-.0, .03, 0), blink=1. if .55 < u < .65 else 0.)
    kid = RF.char_any(b, plat(.12, 1.35), PI - .75, L['c7'], prop='small', expr='smile', head=(-.55, -.32, 0), arms={'l': (-.4, .75), 'r': (-.4, .75)}); s2 = char(b, plat(2.55, 2.5), PI + .3, 'c3', expr='smile', head=(.6, .05, 0)); char(b, plat(-.9, 2.8), PI - .3, 'c8', expr='smile', head=(-.6, .05, 0))
    ps = (float(kid['head'][0, 3]) - .02, float(kid['head'][1, 3]) + .8, float(kid['head'][2, 3]))
    cam = dict(eye=(1.0, 2.55, -2.75), tgt=(.86, 2.3, 1.5), fov=52)
    return dict(dyn=b, cam=cam, env=st_env(.95), tone='pop', decals=[tag(ps, '$1,000,000', GREEN, .27), tag(over(o, .98), '$0', RED, .75, 1 + .25 * math.exp(-u * 8) * math.cos(u * 20))])
def s05(T_, u, d):
    b = B(); jp = plat(1.6, 1.5); o = jake(b, jp, PI, expr='neutral', head=(0, .03, 0), eyes=0., blink=1. if .55 < u < .65 else 0.)
    kid = RF.char_any(b, plat(.62, 1.55), PI - .5, L['c7'], prop='small', expr='smile', head=(-.55, -.35, 0)); s2 = char(b, plat(2.75, 2.1), PI + .3, 'c3', expr='neutral', head=(.7, .05, 0))
    ps = (float(kid['head'][0, 3]), float(kid['head'][1, 3]) + .82, float(kid['head'][2, 3]))
    cam = dict(eye=(1.45, 2.65, -2.35), tgt=(1.35, 2.42, 1.5), fov=44)
    return dict(dyn=b, cam=cam, env=st_env(.95), tone='pop', decals=[tag(ps, '$1,000,000', GREEN, .3), tag(over(s2), '$3,000,000', GREEN, .3), tag(over(o, .98), '$0', RED, .75, 1 + .25 * math.exp(-u * 8) * math.cos(u * 20))])
@shot('s06', at('but today') - .04)
def s06(T_, u, d):
    b = B(); c = at('early') - (T_ - u) - .08; v = clamp((u - c + .25) / .9); xf = -58 + 26 * v * v + 6 * max(0, u - c); train(b, xf, 3); board_box(b); fl = u > c
    crowd(b, T_, [p for p in MAIN if p[0] < -1.5], (-20, 0, -1.5) if fl else (0, 0, -1), 'shock' if fl else 'worried', arms='mouth' if fl else None)
    cam = dict(eye=lerp((2.4, 2.75, -1.1), (1.7, 2.75, -1.15), ease(u / d)), tgt=(-9., 3.05, -1.2), fov=50)
    tx = ('TRAIN', 'HERE NOW!') if fl else ('NEXT TRAIN', '5 MIN'); bl = 1. if not fl or int(u * 12) % 2 == 0 else .55
    return dict(dyn=b, cam=cam, env=st_env(.8 - .25 * v, [headlight(xf, 1.3 * v)]), tone='pop', bloom=.5, decals=lamps(xf, 1.5 * v) + [board((tx, (255, 70, 60) if fl else (120, 235, 130)))],
                shake=(T_ - u + c, max(.1, d - c), 9), punch=(T_ - u + c, 1.09, (540, 760)))
@shot('s07', at('and victor took') - .04)
def s07(T_, u, d):
    b = B(); c = at('took') - (T_ - u); k = ease((u - c) / .55); vp = plat(-.3, 1.15 + 1.05 * k); v = vic(b, vp, PI, walk=-u * 9 * (0 < u - c < .6), swing=.6, expr='smile' if u < c - .12 else 'worried', arms={'l': (-1.1 * k, .15), 'r': (-1.1 * k, .15)}, head=(-.55 * clamp(u / .25) * (1 - .4 * k), .02, 0))
    for i, p in enumerate((plat(-1.6, 1.5), plat(1.05, 1.45), plat(1.7, 2.6), plat(-2.2, 2.8))): char(b, p, PI + .1, CROWD_L[(i * 5 + 3) % 12], expr='shock', head=((.75 if p[0] < 0 else -.75), .05, 0))
    fl = .55 + .45 * math.sin(T_ * 17); cam = dict(eye=(-.05, 2.7, -2.15), tgt=(-.3, 2.42, 1.4), fov=46)
    return dict(dyn=b, cam=cam, env=st_env(.72, [((-3.2, 2.6, -1.2), 9., (1.5 * fl, 1.3 * fl, .8 * fl))]), tone='pop', decals=[tag(over(v, .98), '$90,000,000', GOLD, .36)], sweat=((v['head'][0, 3] - .42, float(v['head'][1, 3]) + .5, float(v['head'][2, 3])), T_ - u + c + .15), shake=(T_ - u, d, 4))
@shot('s08', at('so i jumped') - .04)
def s08(T_, u, d):
    b = B(); k = clamp((u - .14) / (d - .14)); xf = -24 + 9 * u; train(b, xf, 2)
    p = (1.35 - .5 * k, PLAT_Y + math.sin(k * PI * .8) * .75 - .75 * k, .7 - 1.75 * k) if u > .14 else (1.35, PLAT_Y - .12, .7)
    o = jake(b, p, PI - .3, expr='angry', lean=.18, arms={'l': (-2.35, .5), 'r': (.95, .4)}, walk=1.2 if u > .14 else 0., swing=1.5, head=(.1, .12, 0))
    em = emma(b, plat(2.15, 1.5), PI - .15, expr='shock', arms={'l': (-1.5, .1), 'r': (-1.6, .1)}, lean=.12); leo_sit(b, T_, x=-1.3, look=.35)
    crowd(b, T_, [q for q in MAIN if q[2] > 1.9], (.6, 0, -1), 'shock', arms='mouth')
    cam = dict(eye=(1.55, .4, -3.85), tgt=(1.2, 2.3, .1), fov=62)
    return dict(dyn=b, cam=cam, env=st_env(.85, [headlight(xf, .8), ((1.2, 1.6, -3.), 6., (.4, .38, .34))]), tone='pop', decals=[rule_sign(.4, 6.6, 5.4), tag(over(o, .98), '$0', RED, .5)], lines=(T_ - u + .1, T_ - u + d), bubbles=[('JAKE, NO!', T_ - u + .02, T_ - u + d, over(em, .75), 'l')])
def s08(T_, u, d):
    b = B(); k = clamp((u - .16) / (d - .16)); xf = -24 + 9 * u; train(b, xf, 2)
    p = (1.5 - .55 * k, PLAT_Y + math.sin(k * PI * .75) * .95 - .55 * k, .75 - 1.75 * k) if u > .16 else (1.5, PLAT_Y - .1, .75)
    o = jake(b, p, PI - .55, expr='angry', lean=.28, arms={'l': (-2.2, .55), 'r': (.9, .35)}, walk=1.15 if u > .16 else 0., swing=1.5, head=(.35, .1, 0))
    em = emma(b, plat(2.35, 1.35), PI - .3, expr='shock', arms={'l': (-1.5, .1), 'r': (-1.6, .1)}, lean=.12); leo_sit(b, T_, x=-1.15, look=.35)
    tops = crowd(b, T_, [q for q in MAIN if q[2] > 1.7], (.6, 0, -1), 'shock', arms='mouth')
    cam = dict(eye=(1.9, .42, -3.55), tgt=(1.05, 1.95, .1), fov=60)
    return dict(dyn=b, cam=cam, env=st_env(.85, [headlight(xf, .8), ((1.2, 1.6, -3.), 6., (.5, .47, .42))]), tone='pop', decals=[rule_sign(1.0, 6.0, 5.4), tag(over(o, .98), '$0', RED, .55)], lines=(T_ - u + .1, T_ - u + d), bubbles=[('JAKE, NO!', T_ - u + .02, T_ - u + d, over(em, .75), 'r')])
@shot('s09', at('there was no time') - .04)
def s09(T_, u, d):
    b = B(); c = at('time') - (T_ - u); xf = -20 + 5.6 * u; train(b, xf, 2); pull = .5 + .5 * math.sin(T_ * 10); q = ease((u - c + .05) / .16) * (1 - ease((u - c - .55) / .2))
    leo_sit(b, T_, x=.25, z=-1.62, y_=.08 * pull, yaw=HPI, arms={'l': (-1.75 - .2 * pull, .35), 'r': (-1.75 - .2 * pull, .35)}, look=-.15, expr='shock')
    jake(b, (-.62 - .1 * pull, .08, -1.36), HPI + .1, lean=.26 - .26 * pull, arms={'l': (-1.2, -.18), 'r': (-1.2, -.18)}, expr='angry' if u < c - .05 else 'shock', head=(1.5 * q, .12, 0))
    crowd(b, T_, [p for p in MAIN if p[0] < .6], (0, 0, -1), 'shock', arms='mouth')
    cam = dict(eye=(3.75, 1.5, -1.62), tgt=(-1.6, 1.24, -1.12), fov=52)
    return dict(dyn=b, cam=cam, env=st_env(.76, [headlight(xf, .8), ((2.6, 1.9, -2.2), 6., (.36, .34, .3))]), tone='pop', bloom=.45, decals=lamps(xf, 1.3), shake=(T_ - u, d + .5, 6))
def s09(T_, u, d):
    b = B(); c = at('time') - (T_ - u); xf = -21 + 5.2 * u; train(b, xf, 2); pull = .5 + .5 * math.sin(T_ * 10); q = ease((u - c + .05) / .18)
    leo_sit(b, T_, x=.1 , z=-1.5 + .07 * pull, yaw=HPI, arms={'l': (-.25, 1.5), 'r': (-1.0, .3)}, look=-.2 * (1 - q), expr='shock')
    jake(b, (.12, .12, -.02 + .1 * pull), PI - .5, lean=-.16 - .12 * pull, arms={'l': (-1.45, -.1), 'r': (-1.45, -.1)}, expr='angry' if u < c else 'shock', head=(.25 - 1.55 * q * 0 + .9 * q * 0 - 1.15 * q, .1, 0))
    crowd(b, T_, [p for p in MAIN if p[0] < -.8], (0, 0, -1), 'shock', arms='mouth')
    cam = dict(eye=(4.3, 1.55, -1.75), tgt=(-1.4, 1.2, -.98), fov=50)
    return dict(dyn=b, cam=cam, env=st_env(.72, [headlight(xf, .9), ((2.8, 1.9, -2.4), 6., (.38, .36, .32))]), tone='pop', bloom=.45, decals=lamps(xf, 1.3), shake=(T_ - u, d + .5, 6))
def s09(T_, u, d):
    b = B(); xf = -21 + 5.2 * u; train(b, xf, 2); pull = .5 + .5 * math.sin(T_ * 9); lk = 1. if u > at('time') - (T_ - u) else 0.
    leo_sit(b, T_, x=.2, z=-1.55, yaw=HPI - .12, arms={'l': (-1.9 - .25 * pull, -.1), 'r': (-1.9 - .25 * pull, -.1)}, look=-.25)
    j = jake(b, (-.72 - .12 * pull, .06, -1.5), HPI, lean=.32 - .22 * pull, arms={'l': (-1.35, -.12), 'r': (-1.35, -.12)}, expr='angry' if not lk else 'shock', head=(-2.0 * lk if False else -1.1 * ease((u - .9) / .2) * lk, .15, 0))
    crowd(b, T_, [q for q in MAIN if q[0] < 1.0], (0, 0, -1), 'shock', arms='mouth')
    cam = dict(eye=(4.0, 1.25, -2.05), tgt=(-1.4, 1.12, -1.35), fov=50)
    return dict(dyn=b, cam=cam, env=st_env(.68, [headlight(xf, 1.2), ((2.6, 1.8, -2.6), 6., (.45, .42, .38))]), tone='pop', bloom=.5, decals=lamps(xf, 1.5) + [tag(over(j, .98), '$0', RED, .4)], shake=(T_ - u, d, 5))
@shot('s10', at('so i shoved him') - .04)
def s10(T_, u, d):
    b = B(); c = at('into the gap') - (T_ - u); k = ease((u - c + .15) / .5); xf = -15 + 3.2 * u; train(b, xf, 2)
    if k < 1: leo(b, (lerp((.35,), (-1.2,), k)[0], lerp((-.42,), (-.36,), k)[0], TZ), -HPI, sit=1 - k, lean=-HPI * k, arms={'l': (-1.4 * (1 - k), .3), 'r': (-1.4 * (1 - k), .3)}, expr='shock')
    else: leo_flat(b, T_)
    push_ = math.sin(clamp((u - c + .15) / .5) * PI)
    jake(b, (-.35, .08, -2.75), .35, lean=.42 + .25 * k, arms={'l': (-1.25 - .2 * push_, .1), 'r': (-1.25 - .2 * push_, .1)}, expr='angry', head=(.25, .22, 0))
    cam = dict(eye=lerp((2.9, 3.6, .15), (2.35, 3.2, -.1), ease(u / d)), tgt=(-.2, -.22, -1.72), fov=49)
    return dict(dyn=b, cam=cam, env=st_env(.74, [headlight(xf, .55), ((1.6, 2.6, -1.0), 6., (.35, .33, .3))]), tone='pop', bloom=.35, decals=lamps(xf, 1.1), puffs=[((-.6, -.2, TZ), T_ - u + c + .3, .8)], shake=(T_ - u + c + .28, .3, 12))
@shot('s11', at('and lay on top') - .04)
def s11(T_, u, d):
    b = B(); k = ease(u / .4); xf = -12.5 + 4.6 * u + 1.6 * u * u; train(b, xf, 2); leo_flat(b, T_); jake_flat(b, T_, dy=1.0 * (1 - k), up=-1.25, expr='angry')
    cam = dict(eye=lerp((4.1, 1.0, -1.45), (3.45, .82, -1.45), ease(u / d)), tgt=(-1.6, .85, -1.5), fov=46)
    return dict(dyn=b, cam=cam, env=st_env(.66, [headlight(xf, .8), ((2.9, 1.1, -1.2), 5., (.5, .46, .4))]), tone='pop', bloom=.5, decals=lamps(xf, 1.35), puffs=[((.3, .1, TZ), T_ - u + .34, .8)], shake=(T_ - u + .3, d, 9))
def s11(T_, u, d):
    b = B(); k = ease(u / .45); xf = -11.5 + 4.6 * u + 1.6 * u * u; train(b, xf, 2); leo_flat(b, T_); jake_flat(b, T_, dy=.9 * (1 - k), expr='angry')
    cam = dict(eye=lerp((3.7, .95, -1.5), (3.1, .72, -1.5), ease(u / d)), tgt=(-1.6, .75, -1.5), fov=48)
    return dict(dyn=b, cam=cam, env=st_env(.6, [headlight(xf, 1.7), ((2.4, 1.2, -1.5), 5., (.6, .55, .48))]), tone='pop', bloom=.6, decals=lamps(xf, 2.), shake=(T_ - u, d, 8))
HIT = .24
@shot('s12', at('the train went') - .04)
def s12(T_, u, d):               # it hits the spot where they lie
    b = B(); xf = -2.7 + 15.5 * u; train(b, xf, 3); leo_flat(b, T_); q = ease((u - .1) / .1); jake_flat(b, T_, expr='shock', up=-1.25 + .95 * q)
    cam = dict(eye=(2.95, .3, -1.42), tgt=(-1.9, .68, -1.5), fov=56)
    return dict(dyn=b, cam=cam, env=st_env(.62, [headlight(xf, .8), ((2.2, .5, -1.3), 3.6, (.6, .54, .44))]), tone='pop', bloom=.5, decals=lamps(xf, 1.2) if xf < 1.2 else [], shake=(T_ - u + .1, d + .3, 20), lines=(T_ - u, T_ - u + d))
@shot('s12b', at('the train went') - .04 + .56)
def s12b(T_, u, d):              # seen from the platform: a wall of red metal where they were, nobody can look
    b = B(); xf = 7. + 17. * u; train(b, xf, 4); wd = -.13 - .05 * math.sin(T_ * 21)
    em = emma(b, plat(.15, 1.35), PI - .55, expr='shock', arms={'l': (-1.6, .5), 'r': (-1.6, .5)}, lean=wd, mouth=.9)
    for i, (x, z) in enumerate(((-1.3, 1.3), (-2.5, 1.4), (-.9, 2.5), (-3.7, 1.35), (-2.3, 2.7), (-4.9, 1.7), (-3.8, 3.0), (-6.2, 1.6))): char(b, plat(x, z), PI - .3, CROWD_L[(i * 5 + 1) % 12], expr='shock', lean=wd, arms={'l': (-2.05, -.28), 'r': (-2.05, -.28)} if i % 2 else {'l': (-2.6, .3), 'r': (-1.0, .3)})
    cam = dict(eye=(4.3, 2.75, .72), tgt=(-2.2, 2.15, .92), fov=52)
    return dict(dyn=b, cam=cam, env=st_env(.8, [((.8, 2.6, -.1), 7., (.7, .5, .4))]), tone='pop', shake=(T_ - u, d + .7, 16), lines=(T_ - u, T_ - u + d), bubbles=[('JAAAKE!!', T_ - u + .06, T_ - u + d + .2, over(em, .72), 'l')])
def s12(T_, u, d):
    b = B(); xf = -4.4 + 15.5 * u; train(b, xf, 3); leo_flat(b, T_); jake_flat(b, T_, expr='shock' if u < .35 else 'sad', up=-.55 if u < .35 else -.2)
    cam = dict(eye=(2.75, .12, -1.28), tgt=(-1.9, .5, -1.52), fov=58); hit = .32
    return dict(dyn=b, cam=cam, env=st_env(.5, [headlight(xf, 1.6), ((1.7, .32, -1.5), 3.4, (1.0, .85, .6)), ((-2., .3, -1.5), 3., (.9, .5, .25))]), tone='pop', bloom=.6, decals=lamps(xf, 2.2) if xf < 2. else [], flash=T_ - u + hit, shake=(T_ - u + .1, d + .3, 20), lines=(T_ - u, T_ - u + d))
@shot('s13', at('one inch above') - .04)
def s13(T_, u, d):               # sliced side view: the train's belly slides just over his hair
    b = B(); xf = 13. + 15.5 * u; train(b, xf, 3, dz0=CZ, near=False); sh = math.sin(T_ * 61) * .006
    leo(b, (-1.12, -GAP_D + .19, TZ + CZ), -HPI, lean=-HPI, arms={'l': (.0, .02), 'r': (.0, .02)}, head=(1.25, .0, 0), expr='shock')
    jake(b, (-.98, .02 + sh, TZ + CZ), HPI, lean=HPI, arms={'l': (-.05, .0), 'r': (-.05, .0)}, head=(-1.4, .0, 0), expr='worried', blink=1.)
    for i in range(5): sparks(b, (-.5 + i * .42, .43, TZ + CZ + .35), T_ + i * .3, n=9, seed=i, r=1.2, up=.5)
    st_ = .75 + .25 * math.sin(T_ * 40); cam = dict(eye=(.42, .2, CZ + 1.3), tgt=(.5, -.2, CZ + TZ), fov=44)
    return dict(dyn=b, cam=cam, env=dict(st_env(.8, [((.9, .1, CZ - .1), 3.4, (.7 * st_, .52 * st_, .36 * st_)), ((-1., .2, CZ - .6), 2.6, (.7 * st_, .38 * st_, .16))], foc=(0, 0, CZ)), _st=0), tone='pop', bloom=.35, shake=(T_ - u, d + .8, 11))
def s13(T_, u, d):               # sliced side view: the train's belly slides just over his hair
    b = B(); xf = 13. + 15.5 * u; train(b, xf, 3, dz0=CZ, near=False); sh = math.sin(T_ * 61) * .006
    leo(b, (-1.2, -GAP_D + .19, TZ + CZ), -HPI, lean=-HPI, arms={'l': (-.05, .05), 'r': (-.05, .05)}, head=(1.12, .0, 0), expr='shock')
    jake(b, (-1.02, .02 + sh, TZ + CZ), HPI, lean=HPI, arms={'l': (-2.6, .0), 'r': (-2.6, .0)}, head=(-1.25, .0, 0), expr='worried', blink=1.)
    for i in range(4): sparks(b, (-.3 + i * .45, .43, TZ + CZ + .3), T_ + i * .3, n=8, seed=i, r=1.2, up=.5)
    st_ = .75 + .25 * math.sin(T_ * 40); cam = dict(eye=(.32, .3, CZ + 1.25), tgt=(.42, .16, CZ + TZ), fov=44)
    return dict(dyn=b, cam=cam, env=dict(st_env(.7, [((.9, .1, CZ - .2), 3.4, (.85 * st_, .62 * st_, .4 * st_)), ((-1., .2, CZ - .6), 2.6, (.8 * st_, .42 * st_, .16))], foc=(0, 0, CZ)), _st=0), tone='pop', bloom=.4, shake=(T_ - u, d + .8, 12))
def s13(T_, u, d):
    b = B(); xf = 16. + 15.5 * u; train(b, xf, 3); leo_flat(b, T_); jake_flat(b, T_, up=-.25, expr='sad', blink=1.)
    for i in range(3): sparks(b, (.4 + i * .5, .44, -1.35), T_ + i * .3, n=9, seed=i, r=1.1)
    st_ = .75 + .25 * math.sin(T_ * 40); cam = dict(eye=(1.55, .36, .16), tgt=(.62, .19, -1.5), fov=46)
    return dict(dyn=b, cam=cam, env=st_env(.55, [((1.0, .3, -.6), 3.2, (1.5 * st_, 1.05 * st_, .55 * st_)), ((-.6, .2, -1.2), 2.4, (1.2 * st_, .6 * st_, .2))]), tone='pop', bloom=.5, shake=(T_ - u, d + .6, 12))
S0 = WT.gap('silence')[0]
@shot('s14', S0)                       # the train is gone. nobody moves. a hand comes out of the gap
def s14(T_, u, d):
    b = B(); leo_flat(b, T_, x=-3.1); r = ease((u - .3) / .3); jake(b, (.15, -1.72 + .95 * r, TZ), HPI - .45, expr='shock', arms={'l': (-3.0, .1), 'r': (.0, .1)}, head=(0, -.1, 0))
    crowd(b, T_, MAIN, (0, 0, -1.4), 'shock', arms='mouth')
    cam = dict(eye=(3.9, 2.05, -3.3), tgt=(-.1, 1.12, -1.0), fov=50)
    return dict(dyn=b, cam=cam, env=st_env(.8), tone='pop', puffs=[((.1, .1, TZ), T_ - u, 1.2)])
def s14(T_, u, d):
    b = B(); leo_flat(b, T_); r = ease((u - .22) / .3); jake(b, (.1, -1.75 + .95 * r, TZ), HPI - .5, expr='shock', arms={'l': (-2.9, .2), 'r': (.0, .1)}, head=(0, -.1, 0))
    tops = crowd(b, T_, MAIN, (0, 0, -1.4), 'shock', arms='mouth')
    cam = dict(eye=(3.6, 2.0, -3.4), tgt=(-.35, 1.15, .1), fov=52)
    return dict(dyn=b, cam=cam, env=st_env(.8), tone='pop', puffs=[((.1, .1, TZ), T_ - u, 1.2)])
@shot('s15', at('then my zero') - .04)
def s15(T_, u, d):
    b = B(); c = at('one million', 1) - (T_ - u); r = ease(u / .3); jp = (.1, -GAP_D, TZ); leo_sit(b, T_, x=-1.75, z=TZ - .42, y_=-.3, yaw=HPI - .2, look=.25, arms={'l': (-.5, .3), 'r': (-.5, .3)})
    o = jake(b, (jp[0], jp[1] - .25 * (1 - r), jp[2]), HPI - .35, expr='shock' if u < c + .25 else 'happy', head=(0, -.42 if u > .5 else 0, 0), arms={'l': (-.3, .25), 'r': (-.3, .25)} if u < c else {'l': (-2.5, .5), 'r': (-2.5, .5)}, jump=.0)
    for i in range(1): cash_burst(b, (.1, 2.6, TZ), T_, T_ - u + c, n=60, v=7.5, seed=2, dur=1.7)
    tops = crowd(b, T_, [q for q in MAIN if q[0] < 1.6], (0, 0, -1.4), 'shock' if u < c + .3 else 'happy', arms='mouth' if u < c + .3 else 'up', jump=.0 if u < c + .3 else .35)
    if u < c - .75: txt, col = '$0', RED
    elif u < c + .12: rg = np.random.default_rng(int(T_ * 30)); txt, col = money(min(999999, 990000 * clamp((u - c + .75) / .84) ** 2.4 + rg.integers(100, 999))), GREEN
    else: txt, col = '$1,000,000', GOLD
    kk = 1 + .35 * math.exp(-max(0, u - c - .12) * 7) * (u > c + .12)
    cam = dict(eye=lerp((3.75, 1.6, -2.55), (3.35, 1.5, -2.45), ease(u / d)), tgt=(-.2, 1.2, -1.32), fov=54)
    return dict(dyn=b, cam=cam, env=st_env(.95, [((1.6, 1.8, -2.4), 5., (.5, .46, .36))]), tone='pop', bloom=.3, decals=[tag(over(o, 1.0), txt, col, .62, kk, hi=140)] + pop_flash(u, c + .12, 140), shake=(T_ - u + c + .12, .4, 12), punch=(T_ - u + c + .12, 1.08, (540, 900)))
@shot('s16', at('the whole station') - .04)
def s16(T_, u, d):
    b = B(); hp = plat(.1, 1.5); j = jake(b, (hp[0], hp[1] + .25 + .22 * abs(math.sin(T_ * 7)), hp[2]), PI, expr='happy', arms={'l': (-2.7, .4), 'r': (-2.7, .4)}, head=(0, -.1, 0)); emma(b, plat(.95, 1.35), PI - .4, expr='happy', arms={'l': (-2.6, .3), 'r': (-1.7, -.3)}, jump=abs(math.sin(T_ * 8)) * .2)
    pts = spots(17, -4.6, 4.6, 1.5, 5.8, seed=9, avoid=((.1, 1.5, 1.0), (.95, 1.35, .8))); tops = crowd(b, T_, pts, (0, 0, -3), 'happy', arms='up', jump=.45, mix=.0)
    confetti(b, (0, 3.6, 1.4), T_, n=80, w=9, h=7, d=5); cash_rain(b, (0, 3.6, .6), T_, n=26, w=7, h=7, d=3.4)
    cam = dict(eye=lerp((.9, 2.2, -4.0), (.3, 2.7, -3.9), ease(u / d)), tgt=(0., 2.5, 2.), fov=62)
    return dict(dyn=b, cam=cam, env=st_env(1.05), tone='pop', decals=[rule_sign(0., 7.3, 6.), tag(over(j, 1.0), '$1,000,000', GOLD, .55)])
LEO_P = plat(-1.2, 1.25)
@shot('s17', at('but the guy') - .04)
def s17(T_, u, d):
    b = B(); j = math.sin(T_ * 46) * .018; o = leo(b, (LEO_P[0] + j, LEO_P[1], LEO_P[2]), PI - .25, expr='worried', arms={'l': (-1.15, -.42), 'r': (-1.15, -.42)}, head=(j * 2, .18, j))
    crowd(b, T_, [plat(x, z) for x, z in ((-2.9, 3.6), (-1.6, 4.4), (.1, 3.8), (1.2, 4.6), (-3.6, 4.9), (2.2, 3.6))], (0, 0, -3), 'happy', arms='up', jump=.4, mix=0.)
    confetti(b, (-1.0, 3.2, 3.6), T_, n=40, w=6, h=5, d=2.)
    cam = dict(eye=lerp((-1.0, 2.6, -2.25), (-1.05, 2.58, -1.75), ease(u / d)), tgt=(-1.2, 2.36, 1.3), fov=44)
    return dict(dyn=b, cam=cam, env=st_env(.85), tone='pop', sweat=((float(o['head'][0, 3]) + .42, float(o['head'][1, 3]) + .5, float(o['head'][2, 3])), T_ - u + .2))
VG = plat(1.75, 4.2)                    # Victor in the crowd when he is pointed at
@shot('s18', at('he pointed') - .04)
def s18(T_, u, d):
    b = B(); c = at('pointed') - (T_ - u); k = ease((u - c) / .22); lp = plat(-.9, 1.5); o = leo(b, lp, to_yaw(lp, VG), expr='angry', arms={'r': (-1.55 * k, .0), 'l': (-.1, .1)})
    clp = math.sin(T_ * 16) * .16 * (1 - k); v = vic(b, VG, to_yaw(VG, lp), expr='smile' if u < c + .3 else 'worried', arms={'l': (-1.25, -.38 - clp), 'r': (-1.25, -.38 - clp)})
    ps = [plat(.55, 4.7), plat(2.9, 4.6), plat(1.0, 5.6), plat(2.4, 5.7), plat(-.5, 5.3)]
    for i, p in enumerate(ps): char(b, p, to_yaw(p, lp) if u < c + .25 else to_yaw(p, VG), CROWD_L[(i * 5 + 1) % 12], expr='happy' if u < c + .25 else 'shock', arms=None)
    cam = dict(eye=(-2.5, 2.95, -2.1), tgt=(.12, 2.42, 2.6), fov=46)
    return dict(dyn=b, cam=cam, env=st_env(.88), tone='pop', punch=(T_ - u + c + .16, 1.1, (430, 860)))
SA = WT.SIDE_AT; SM = WT.SM
@shot('s19', SA - .06)
def s19(T_, u, d):
    b = B(); j = math.sin(T_ * 44) * .012; lp = plat(-.6 + j, 1.6); o = leo(b, lp, PI - .1, expr='worried', mouth=talk(T_, SA, SM - .1) * .9, arms={'l': (-1.0, -.4), 'r': (-1.0, -.4)}, head=(.05, .05, 0))
    crowd(b, T_, [plat(x, z) for x, z in ((-2.2, 3.5), (-1.0, 4.2), (.6, 3.6), (1.6, 4.4))], (-.6, 0, 1.6), 'neutral')
    cam = dict(eye=(-.35, 2.68, -1.75), tgt=(-.55, 2.55, 1.6), fov=46)
    return dict(dyn=b, cam=cam, env=st_env(.8), tone='pop', nocap=True, bubbles=[("I DIDN'T FALL.", SA - .02, T_ - u + d + .2, over(o, .72), 'r')])
@shot('s20', SM)
def s20(T_, u, d):
    b = B(); vp = plat(.75, 3.3); lp = plat(-1.15, 1.25); leo(b, lp, to_yaw(lp, vp), expr='angry', arms={'r': (-1.55, .0), 'l': (-.2, .1)})
    v = vic(b, vp, to_yaw(vp, (-.6, 0, -2.5)), expr='shock', arms={'l': (-1.0, .25), 'r': (-1.0, .25)}, head=(0, .02, 0), lean=-.08)
    for i, p in enumerate((plat(-.6, 4.3), plat(2.1, 4.0), plat(.5, 5.1), plat(1.8, 5.4), plat(-1.5, 5.2))): char(b, p, to_yaw(p, vp), CROWD_L[(i * 5 + 1) % 12], expr='shock')
    cam = dict(eye=(-.95, 2.95, -3.2), tgt=(.36, 2.5, 3.0), fov=33)
    return dict(dyn=b, cam=cam, env=st_env(.78), tone='pop', nocap=True, decals=[tag(over(v, .94), '$90,000,000', GOLD, .3)], bubbles=[('HE PUSHED ME!', SM - .0, T_ - u + d + .2, (lp[0] + .37, 3.36, lp[2]), 'r')], punch=(SM + .05, 1.12, (600, 860)), shake=(SM + .02, .35, 12),
                sweat=((float(v['head'][0, 3]) + .44, float(v['head'][1, 3]) + .5, float(v['head'][2, 3])), SM + .25))
def s20(T_, u, d):
    b = B(); vp = plat(.55, 3.2); lp = plat(-.75, 1.0); leo(b, lp, to_yaw(lp, vp), expr='angry', arms={'r': (-1.55, .0), 'l': (-.2, .1)}, mouth=talk(T_, SM, SA + WT.SIDE_LEN) * .9)
    v = vic(b, vp, to_yaw(vp, (-.4, 0, -1.6)), expr='shock', arms={'l': (-1.2, .1), 'r': (-1.2, .1)}, head=(0, .02, 0), lean=-.08)
    for i, p in enumerate((plat(-.9, 4.2), plat(1.9, 3.9), plat(.3, 5.0), plat(1.6, 5.4), plat(-1.8, 5.2))): char(b, p, to_yaw(p, vp), CROWD_L[(i * 5 + 1) % 12], expr='shock')
    cam = dict(eye=(-.95, 2.95, -1.35), tgt=(.42, 2.42, 3.0), fov=44)
    return dict(dyn=b, cam=cam, env=st_env(.72), tone='pop', nocap=True, decals=[tag(over(v, .98), '$90,000,000', GOLD, .4)], bubbles=[('HE PUSHED ME!', SM - .0, T_ - u + d + .2, (lp[0] + .3, 3.35, lp[2]), 'r')], punch=(SM + .05, 1.14, (600, 860)), shake=(SM + .02, .35, 12),
                sweat=((float(v['head'][0, 3]) - .4, float(v['head'][1, 3]) + .5, float(v['head'][2, 3])), SM + .25))
@shot('s21', at('and suddenly') - .04)
def s21(T_, u, d):
    b = B(); ps = [plat(-1.5, 1.5), plat(-.35, 2.0), plat(.85, 1.55), plat(-2.0, 2.9), plat(-.9, 3.3), plat(.35, 3.3), plat(1.5, 2.9), plat(-1.5, 4.5), plat(.0, 4.7), plat(1.3, 4.5)]; c = at('ninety people') - (T_ - u); dc = []
    for i, p in enumerate(ps):
        t_ = c - .1 + .13 * ((i * 7) % 10); on = u > t_; hh = 0 if not on else -.0
        o = char(b, p, PI + (.12 * math.sin(i * 2.)), CROWD_L[(i * 5 + 2) % 12], expr='shock' if on else 'neutral', head=(0, .0 if on else .1, 0), blink=0. if on else blink(T_, i), arms={'r': (-1.9, -.3)} if on and i % 3 == 0 else None)
        if on: dc.append(tag(over(o, .85), '!', RED, .5, pop(u, t_, .18), hi=120))
    cam = dict(eye=lerp((.05, 2.95, -3.3), (-.1, 2.8, -2.2), ease(u / d)), tgt=(-.2, 2.35, 2.4), fov=50); q = clamp((u - c) / 1.)
    return dict(dyn=b, cam=cam, env=st_env(.95 - .4 * q, c=(1 - .12 * q, 1., 1 + .1 * q)), tone='pop', decals=dc)
S22_C = min(at('on their') - at('a hand') + .04, .75)
@shot('s22', at('a hand') - .04)
def s22(T_, u, d):               # flashback: a gold sleeve, a hand lands on somebody's back
    b = B(); c = S22_C; k = ease((u - .08) / max(.25, c - .1)); on = clamp((u - c) / .12); vp = plat(0., 1.3); char(b, vp, PI, 'c0', expr='neutral', arms={'l': (-.05, .06), 'r': (-.05, .06)}, head=(0, -.12 * on, 0), lean=.05 * on)
    vic(b, plat(.6, 2.62 - .42 * k), PI, arms={'l': (-.1, .05), 'r': (-.15 - 1.33 * k, .02)})
    crowd(b, T_, [plat(-1.9, .95), plat(1.95, .9), plat(-3., 1.1)], (0, 0, -3), 'neutral')
    cam = dict(eye=lerp((-1.75, 2.85, 5.1), (-1.5, 2.75, 4.7), ease(u / d)), tgt=(.16, 2.2, 1.5), fov=40)
    return dict(dyn=b, cam=cam, env=st_env(.62, [((.9, 2.9, 3.4), 3.6, (.75, .6, .32))], c=(.62, .82, 1.2)), tone='pop', punch=(T_ - u + c, 1.28, (560, 860)), shake=(T_ - u + c, .25, 7))
def s22(T_, u, d):               # flashback: a gold sleeve, a hand on somebody's back
    b = B(); c = at('on their') - (T_ - u); k = ease((u - .1) / max(.35, c - .05)); vp = plat(0., 1.3); char(b, vp, PI, 'c6', expr='neutral', arms={'l': (-.05, .06), 'r': (-.05, .06)}, head=(.1 * math.sin(T_ * 2), 0, 0), lean=.05 * clamp((u - c) / .3))
    gp = (1.62 - .5 * k, PLAT_Y, 2.62 - .42 * k); vic(b, gp, to_yaw(gp, (.12, 0, 1.4)), arms={'l': (-.1, .05), 'r': (-1.4 * k - .1 * (1 - k), .16)})
    crowd(b, T_, [plat(-1.7, 1.0), plat(1.75, .9), plat(-2.7, 1.2)], (0, 0, -3), 'neutral')
    cam = dict(eye=lerp((-1.25, 2.75, 5.0), (-1.05, 2.68, 4.6), ease(u / d)), tgt=(.12, 2.12, 1.3), fov=40)
    return dict(dyn=b, cam=cam, env=st_env(.8), tone='pop', fx='blue')
def s22(T_, u, d):
    b = B(); c = at('on their') - (T_ - u); k = ease((u - .12) / max(.3, c - .1)); pu = clamp((u - ate('back', 1) + (T_ - u)) / .2) if False else 0.
    vp = plat(0., 1.25); char(b, vp, PI, 'c6', expr='neutral', arms={'l': (-.05, .06), 'r': (-.05, .06)})
    z = 3.0 - .62 * k; vic(b, plat(.42, z), PI, arms={'l': (-1.38, .02), 'r': (-1.38, .02)} if False else {'l': (-1.42, -.04), 'r': (-.1, .05)})
    crowd(b, T_, [plat(-1.6, 1.0), plat(1.9, .95), plat(-2.6, 1.2)], (0, 0, -3), 'neutral')
    cam = dict(eye=(-1.25, 2.55, 3.25), tgt=(.16, 2.02, 1.5), fov=44)
    return dict(dyn=b, cam=cam, env=st_env(.8), tone='pop', fx='blue')
@shot('s23', at('that was the hole') - .04)
def s23(T_, u, d):
    b = B(); k = ease(u / .8); v = vic(b, plat(0, 3.2), PI + .4 * math.sin(T_ * 2.2), expr='worried', head=(.6 * math.sin(T_ * 4), .0, 0), arms={'l': (-.9, .35), 'r': (-.9, .35)})
    for r, n, off in ((1.05, 9, 0.), (1.85, 13, .2), (2.65, 15, .1)):
        for i in range(n):
            a = i / n * 2 * PI + off; rr = r + (1.15 - .12 * r) * k; p = (math.sin(a) * rr, PLAT_Y, 3.2 + math.cos(a) * rr)
            if not (.65 < p[2] < 6.2): continue
            char(b, p, to_yaw(p, (0, 0, 3.2)), CROWD_L[(i * 5 + int(r * 3)) % 12], expr='angry' if i % 3 else 'shock', walk=-u * 9 if k < 1 else 0., swing=.6, arms={'r': (-1.5, 0)} if i % 4 == 0 and k > .8 else None)
    cam = dict(eye=lerp((.9, 6.8, -.6), (.5, 8.6, .5), ease(u / d)), tgt=(0., 1.6, 3.15), fov=50)
    return dict(dyn=b, cam=cam, env=st_env(.9), tone='pop', decals=[tag(over(v, .98), '$90,000,000', GOLD, .55)])
# ------------------------------------------------------------------ the loophole, shown on a sunny pier: push, save, get paid
def pier_cam(dx=0., dy=0., f=46): return dict(eye=(PX + 1.9 + dx, 1.75 + dy, PZ - 4.6), tgt=(PX + .05, 1.0 + dy * .5, PZ + 1.0), fov=f)
VICTIMS = ['c0', 'c3', 'c1', 'c6', 'c9', 'c5', 'c10', 'c2', 'c8', 'c4', 'c7', 'c11']
def splash(b, c, T_, t0, n=26, s=1.):
    u = T_ - t0
    if not (0 <= u < .7): return
    rg = np.random.default_rng(3)
    for i in range(n):
        a = rg.uniform(0, 2 * PI); v = rg.uniform(1.2, 2.6) * s; up = rg.uniform(2.4, 5.) * s; q = .2 * (1 - u / .7) * s
        b.add((c[0] + math.sin(a) * v * u, c[1] + up * u - 7 * u * u, c[2] + math.cos(a) * v * u), (q, q, q), '#E9FBFF' if i % 2 else '#8FDBFF', mesh=SPH, emis=.5)
def pushed(b, T_, k, look, v=1.):
    """k 0..1: victim leaves the edge toward the camera and drops"""
    p = (PX - .1 + .25 * k, .0 + .55 * math.sin(k * PI * .8) - 1.3 * k * k, PZ + .75 - 2.1 * k); w = T_ * 24
    return char(b, p, PI, look, lean=.55 * k, expr='shock', arms={'l': (-2.4 + .5 * math.sin(w), .7), 'r': (-2.4 - .5 * math.sin(w), .7)}, walk=k * 6)
@shot('s24', at('push someone') - .04)
def s24(T_, u, d):
    b = B(); h = .16; k = clamp((u - h) / .5)
    if k < 1: pushed(b, T_, k, 'c3') if u > h else char(b, (PX - .1, 0, PZ + .75), PI, 'c3', expr='happy', arms={'l': (-.1, .1), 'r': (-2.6, .3)})
    th = clamp((u - h + .08) / .1) * (1 - .5 * clamp((u - h - .25) / .3)); vic(b, (PX + .0, 0, PZ + 1.75 - .28 * th), PI, lean=.22 * th, expr='smile', arms={'l': (-1.52 * max(th, .35), -.06), 'r': (-1.52 * max(th, .35), -.06)})
    splash(b, (PX + .15, -1.0, PZ - 1.5), T_, T_ - u + h + .5)
    return dict(dyn=b, cam=pier_cam(), env=PIER, tone='pop', lines=(T_ - u + h, T_ - u + h + .3), shake=(T_ - u + h, .25, 10))
@shot('s25', at('save them') - .04)
def s25(T_, u, d):
    b = B(); k = ease(u / .32); vic(b, (PX + .35, 0, PZ + 1.0), PI - .15, lean=.3 * (1 - k), expr='happy', arms={'l': (-.9 - .3 * k, -.15), 'r': (-2.75 * k, .3)}, head=(0, -.05, 0))
    char(b, (PX - .75, -1.25 + 1.25 * k, PZ + .55 + .25 * k), PI + .1, 'c3', expr='shock' if k < .8 else 'happy', arms={'l': (-2.6 + 1.5 * k, .3), 'r': (-2.6 + .6 * k, -.1)})
    for i in range(6): q = (T_ * 2.4 + i * .17) % 1.; b.add((PX - .75 + .28 * math.sin(i * 2.4), 1.5 - 1.5 * q, PZ + .62), (.07, .13, .07), '#8FDBFF', mesh=SPH, emis=.5)
    splash(b, (PX - .75, -.9, PZ - .1), T_, T_ - u - .05, n=20, s=.8)
    return dict(dyn=b, cam=pier_cam(-.4), env=PIER, tone='pop')
@shot('s26', at('get paid') - .04)
def s26(T_, u, d):
    b = B(); v = vic(b, (PX + .1, 0, PZ + 1.2), PI + .1, expr='happy', arms={'l': (-2.5, .45), 'r': (-2.5, .45)}, head=(0, -.1, 0), blink=.0); cash_burst(b, (PX + .1, 1.9, PZ + .9), T_, T_ - u + .02, n=54, v=6.5, seed=8, dur=1.5)
    return dict(dyn=b, cam=dict(eye=(PX + 1.1, 1.5, PZ - 2.5), tgt=(PX + .1, 1.75, PZ + 1.2), fov=50), env=PIER, tone='pop', decals=[tag(over(v, 1.0), '+$1,000,000', GREEN, .5, pop(u, .02, .16), hi=130)] + pop_flash(u, 0., 90))
@shot('s27', at('ninety times') - .04)
def s27(T_, u, d):
    b = B(); per = .155; n = int(u / per); f = (u - n * per) / per
    for q in range(2): k = clamp((f + q) / 2.); pushed(b, T_, k, VICTIMS[(n - q) % 12])
    th = 1 - abs(f - .35) * 1.2; v = vic(b, (PX, 0, PZ + 1.75 - .2 * th), PI, lean=.18 * th, expr='smile', arms={'l': (-1.52, -.06), 'r': (-1.52, -.06)}); splash(b, (PX + .15, -1., PZ - 1.5), T_, T_ - f * per, n=18)
    val = 1e6 + 89e6 * ease(u / max(.2, d - .2)); cash_rain(b, (PX, 2.6, PZ + .6), T_ * 1.8, n=26, w=5, h=6, d=2)
    return dict(dyn=b, cam=pier_cam(-.1, .25, 50), env=PIER, tone='pop', decals=[tag(over(v, 1.05), money(round(val / 1e6) * 1e6), GOLD, .62, 1 + .05 * math.sin(T_ * 40), hi=150)], shake=(T_ - u, d + .2, 7))
# ------------------------------------------------------------------ justice
@shot('s28', at('so the town took') - .04)
def s28(T_, u, d):
    b = B(); c = at('took', 1) - (T_ - u); k = clamp((u - c) / (d - c - .25)); g_ = ease(k * 1.15); vp = plat(0, 2.2)
    v = vic(b, (vp[0], vp[1] - .3 * ease((k - .75) / .2), vp[2]), PI, grey=g_, expr='shock' if k < .7 else 'sad', arms={'l': (-2.6 + 1.9 * ease((k - .6) / .3), .4 - .35 * ease((k - .6) / .3)), 'r': (-2.6 + 1.9 * ease((k - .6) / .3), .4 - .35 * ease((k - .6) / .3))}, sit=0., head=(0, -.3 + .65 * ease((k - .6) / .3), 0))
    rg = np.random.default_rng(6)
    for i in range(46):                       # his money flies off him, out over the crowd
        ph = rg.uniform(0, 1); w = ((u - c) * 1.5 - ph)
        if 0 < w < 1 and k < .97 + ph * .1: a = rg.uniform(0, 2 * PI); r = w * rg.uniform(2.2, 4.); y = 2.2 + 2.6 * w * (1 - w) * 2 + rg.uniform(-.4, .6) * w; (coin3 if i % 2 else (lambda b_, p_, a_, c_, s_: bill(b_, p_, a_, c_, .55)))(b, (vp[0] + math.sin(a) * r, y, vp[2] + math.cos(a) * r * .7), a + T_ * 9, T_ * 6 + i, .32)
    crowd(b, T_, [plat(x, z) for x, z in ((-2.3, 2.6), (2.3, 2.6), (-1.5, 3.8), (1.4, 3.9), (0., 4.4), (-2.9, 4.4), (2.9, 4.3), (-.9, 5.3), (1.0, 5.4))], vp, 'angry', arms='point', mix=0.)
    val = 90e6 * (1 - ease(k)); txt = money(val if k < 1 else 0)
    cam = dict(eye=lerp((.5, 2.5, -2.6), (.25, 2.35, -1.9), ease(u / d)), tgt=(0, 2.42 - .1 * k, 2.2), fov=50)
    return dict(dyn=b, cam=cam, env=st_env(.95 - .12 * k), tone='pop', decals=[tag(over(v, 1.0), txt, GOLD if k < .98 else RED, .5, hi=130)])
@shot('s29', at('and split it') - .04)
def s29(T_, u, d):
    b = B(); ps = [plat(-1.15, 1.35), plat(.05, 1.75), plat(1.2, 1.35), plat(-1.95, 2.8), plat(-.65, 3.1), plat(.65, 3.15), plat(1.95, 2.8), plat(-1.4, 4.5), plat(.0, 4.6), plat(1.4, 4.5)]; dc = []; lk = ['c3', 'leo', 'c1', 'c0', 'c6', 'c9', 'c5', 'c10', 'c2', 'c4']
    for i, p in enumerate(ps):
        t_ = .12 + .12 * i; on = u > t_; o = char(b, p, PI, lk[i], expr='happy' if on else 'neutral', arms={'l': (-2.6 + .25 * math.sin(T_ * 12 + i), .35), 'r': (-2.6 - .25 * math.sin(T_ * 12 + i), .35)} if on else None, jump=abs(math.sin(T_ * 8 + i)) * .3 * on)
        if on and i < 7: dc.append(tag(over(o, 1.0), '$1,000,000', GREEN, .4, pop(u, t_, .18), hi=74))
        if on: cash_burst(b, (p[0], 3.1, p[2]), T_, T_ - u + t_, n=12, v=4., seed=i, dur=.9, s=.8, spread=.6)
    cam = dict(eye=lerp((.2, 5.4, -3.6), (0., 5.7, -3.9), ease(u / d)), tgt=(0, 2.15, 2.5), fov=50)
    return dict(dyn=b, cam=cam, env=st_env(1.05), tone='pop', decals=dc)
@shot('s30', at('and my million') - .04)
def s30(T_, u, d):
    b = B(); c = at('gave it') - (T_ - u); jp = plat(.2, 1.6); k = clamp((u - c) / .3); o = jake(b, jp, PI, expr='neutral' if u < c else 'happy', arms={'l': (-1.05 - 1.6 * ease(k), -.25 + .55 * k), 'r': (-1.05 - 1.6 * ease(k), -.25 + .55 * k)}, head=(0, .22 * (1 - k) - .15 * k, 0))
    if u < c + .06:
        for i in range(5): b.add((jp[0], 2.02 + i * .1, jp[2] - .5), (.62 - .02 * i, .09, .4), '#4CC46A' if i % 2 else '#3FAE5A', emis=.2); b.add((jp[0], 2.02 + i * .1, jp[2] - .5), (.14, .094, .41), '#FFFFFF')
    else: cash_burst(b, (jp[0], 2.9, jp[2] - .5), T_, T_ - u + c + .06, n=60, v=7.5, seed=12, dur=2.2)
    crowd(b, T_, [plat(x, z) for x, z in ((-1.5, 2.7), (1.9, 2.7), (-.7, 3.7), (1.0, 3.8), (-2.3, 4.0), (2.6, 4.2), (.2, 5.0))], (jp[0], 0, jp[2]) if u < c else (jp[0], 0, -2), 'neutral' if u < c else 'shock', mix=0.)
    em = emma(b, plat(1.25, 1.85), PI + .35, expr='happy' if u > c else 'neutral', head=(-.5, .0, 0))
    val = 1e6 * (1 - ease((u - c - .05) / .35)); z = u > c + .42
    cam = dict(eye=(-.25, 2.7, -2.7), tgt=(.3, 2.52, 1.6), fov=50)
    return dict(dyn=b, cam=cam, env=st_env(.98), tone='pop', decals=[tag(over(o, 1.0), '$0' if z else money(val), RED if z else GOLD, .55, 1 + .25 * math.exp(-max(0, u - c - .42) * 8) * z, hi=130)])
@shot('s31', at("because i would've") - .04)
def s31(T_, u, d):
    b = B(); c = at('free') - (T_ - u); jp = plat(.45, 1.7); lp = plat(-.75, 1.75); hug = ease(u / .4)
    o = jake(b, jp, PI + .35, expr='happy', arms={'r': (-1.35 * hug, -.35), 'l': (-.15, .1)}, head=(.25, .0, 0)); leo(b, lp, PI - .35, expr='happy', arms={'l': (-1.35 * hug, -.35), 'r': (-.15, .1)}, head=(-.25, 0, 0)); emma(b, plat(1.7, 2.3), PI + .35, expr='happy', arms={'l': (-1.3, -.4 - .15 * math.sin(T_ * 15)), 'r': (-1.3, -.4 - .15 * math.sin(T_ * 15))})
    ps = [plat(x, z) for x, z in ((-2.0, 2.6), (-1.2, 3.5), (.1, 3.2), (1.2, 3.7), (2.5, 3.4), (-2.4, 4.4), (-.5, 4.6), (.9, 5.0), (2.0, 4.9))]
    for i, p in enumerate(ps): w = .16 * math.sin(T_ * 15 + i); char(b, p, PI + .05, CROWD_L[(i * 5 + 4) % 12], expr='happy', arms={'l': (-1.3, -.4 - w), 'r': (-1.3, -.4 - w)}, jump=.12 * abs(math.sin(T_ * 6 + i)))
    fl = u > c + .05; txt = 'HERO' if fl else '$0'
    if fl: cash_burst(b, (jp[0], 3.4, jp[2]), T_, T_ - u + c + .05, n=0); confetti(b, (0, 3.4, 3.6), T_, n=60, w=8, h=6, d=2.4)
    cam = dict(eye=lerp((.1, 2.75, -3.2), (.05, 2.72, -2.6), ease(u / d)), tgt=(0., 2.42, 1.8), fov=50)
    return dict(dyn=b, cam=cam, env=st_env(1.05), tone='pop', bloom=.25, decals=[tag(over(o, 1.0), txt, GOLD if fl else RED, .62 if fl else .5, 1 + .4 * math.exp(-max(0, u - c - .05) * 7) * fl, hi=160)] + pop_flash(u, c + .05, 90))
S32_C = max(.3, F_[idx('would you') + 1][1] - at('would you') + .06 + .08)
@shot('s32', at('would you') - .06)     # the first picture again, but this time saving him pays $0
def s32(T_, u, d):
    b = B(); xf = -31 + 4.2 * u; train(b, xf, 2); o = leo_sit(b, T_, look=-.0, arms={'l': (-1.0, .5), 'r': (-2.35 + .12 * math.sin(T_ * 7), .12)}, expr='shock'); c = S32_C
    crowd(b, T_, [p for p in MAIN if p[0] < 2.2], (0, 0, -1.2), 'shock', arms='mouth'); hp = over(o, 1.5); k = clamp((u - c + .28) / .28); val = 1e6 * (1 - ease(k)); z = u >= c
    return dict(dyn=b, cam=tracks_cam(ease(u / d)), env=st_env(.86, [headlight(xf, .9), ((1.6, 2.2, -2.2), 6., (.32, .3, .27))]), tone='pop', bloom=.45,
                decals=lamps(xf, 1.15) + [quest((hp[0], max(hp[1], 2.1), hp[2]), price='$0' if z else money(round(val, -4)), col=RED if z else GREEN, k=1 + .22 * math.exp(-max(0, u - c) * 9) * z)], shake=(T_ - u + c, .3, 9))
finish(WT.CUT)
if __name__ == '__main__': run(sys.argv[1], sys.argv[2:])
