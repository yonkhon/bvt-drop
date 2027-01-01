"""'In this town, there are five crazy rules.' (24 Dec 2026, ordered by the owner: crazy rules + cliffhanger).  python3 film_rl.py lint|sheet|still s05:1.0|render s01,..."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from story import *
import story
import words_rl as WT
from words_rl import *
from props_rl import *
init(WT, hl={'crazy', 'gone', 'last', 'rocket', 'dummy', 'jake', 'nothing', 'humming', "don't", 'eleven', 'outside', 'locks', 'moon', 'hides', 'forget', 'tower', 'five', 'boarded', 'rico', 'me', 'empty', 'taking', 'catch', 'midnight', 'ripped', 'behind', 'turned'})
story.STATIC = rstatic
_c0 = story.cine
def _cine(img, dep, cam, o):
    o.setdefault('dof', 0.); o.setdefault('ao', .5)
    if 'e_board' not in o and o.get('board', 1) and cam and cam['eye'][2] > BZ and abs(cam['eye'][0] - BXC) < 12 and -8 < cam['eye'][2] < 30: o['decals'] = [board_decal(o.get('bst', 0)), clock(o.get('mins', 600))] + list(o.get('decals', ()))
    elif cam and abs(cam['eye'][0] - BKX) < 20 and cam['eye'][2] < 30: o['decals'] = [shop_sign()] + list(o.get('decals', ()))
    return _c0(img, dep, cam, o)
story.cine = _cine
SUNA = PI - .70                        # where shadows fall by day
def flat_run(T_, seed=0, amp=.4): w = T_ * 24 + seed; return {'l': (-2.5 + amp * math.sin(w), .5), 'r': (-2.6 - amp * math.sin(w), .5)}
def cone_arm(): return {'r': (-1.35, -.12), 'l': (0., .05)}
def off(phr, n=0, T_=0., u=0.): return at(phr, n) - (T_ - u)

# ------------------------------------------------------------------ hook
@shot('s01', 0.)                      # frame 0: everybody runs, the last one is being swallowed by a shadow. Jake strolls far behind.
def s01(T_, u, d):
    b = B(); planks(b); vp = (.55, 0, 2.3); k = clamp((u + .12) / 1.75); y = -.35 - 1.95 * k ** 1.7; r = 1.0 * (1 - ease((u - 1.8) / .35)); puddle(b, vp, r)
    if u < 1.72: char(b, (vp[0] + .05 * math.sin(T_ * 31), y, vp[2]), .1, 'leo', expr='shock', arms={'l': (-2.75 + .5 * math.sin(T_ * 21), .45), 'r': (-2.75 - .5 * math.sin(T_ * 21), .45)}, head=(.2 * math.sin(T_ * 13), -.18, 0), mouth=.8)
    pts = [(-.98, 0, 3.3), (2.1, 0, 2.9), (-1.75, 0, 4.7), (-1.95, 0, 2.5), (1.9, 0, 4.9)]
    mob(b, T_, [(x * (1 + .10 * u), 0, z + 4.6 * u) for x, z in ((p[0], p[2]) for p in pts)], 0., 'shock', seed=2)
    jz = -8.2 + .9 * u; jk = jake(b, (1.7, 0, jz), -.05, walk=T_ * 4, swing=.5, expr='smile', arms=cone_arm()); icecream(b, hand(jk))
    ps = u - 1.75
    if ps > 0: h_ = max(0., 1.5 * ps - 4.2 * ps * ps) * 1.6; shoes(b, (vp[0], .06 + h_, vp[2]), .2, '#FFFFFF', 1.25)
    dark_puffs(b, vp, u - 1.6, seed=4)
    cam = dict(eye=lerp((.15, 1.85, 8.9), (.35, 1.55, 6.4), ease(u / 2.4)), tgt=lerp((-.12, 1.25, -1.), (.45, .95, 1.), ease(u / 2.4)), fov=50)
    ang = math.atan2(vp[0] - 1.7, vp[2] - jz); L_ = math.hypot(vp[0] - 1.7, vp[2] - jz)
    return dict(dyn=b, cam=cam, env=at_env(DAY, (0, 0, 2.)), tone='pop', decals=[ground_img(arm_img(), (1.7, 0, jz + .15), ang, (L_ - .75) * (1 - .55 * ease((u - 1.75) / .6)), 1.7, tol=1.6)], title=('5 CRAZY\nRULES', .0, 2.45), shake=(0., .5, 8))
@shot('s02', at('break one') - .04)
def s02(T_, u, d):
    b = B(); planks(b); cam = dict(eye=lerp((-2.9, 2.75, 6.3), (-2.95, 2.75, 5.4), ease(u / d)), tgt=(-3., 2.72, -1.), fov=50)
    return dict(dyn=b, cam=cam, env=at_env(DAY, (-3, 0, 0)), tone='pop', nocap=True, punch=(T_ - u + .1, 1.05, (540, 900)))
@shot('s03', at('and by morning') - .04)
def s03(T_, u, d):
    b = B(); bx = (.75, 0, 2.2); b.add((bx[0], .55, bx[2]), (1.5, 1.1, 1.1), '#2F8F5B', mesh=RBOX); b.add((bx[0], 1.1, bx[2]), (1.62, .12, 1.22), '#23714A', mesh=RBOX); rg = np.random.default_rng(5); cols = ['#FFFFFF', '#E5484D', '#FFC04D', '#64B5F6', '#F0709A', '#2E3448', '#9575CD']
    for i in range(15): lv = 0 if i < 8 else 1 if i < 13 else 2; shoes(b, (bx[0] + rg.uniform(-.5 + .14 * lv, .5 - .14 * lv), 1.12 + .2 * lv + rg.uniform(0, .05), bx[2] + rg.uniform(-.3, .3)), rg.uniform(0, 6), cols[i % 7], .85, tip=rg.uniform(-.5, .5))
    c = off('gone', T_=T_, u=u) - .22; k = clamp((u - c + .42) / .42); w = char(b, (-.72, 0, 2.1), .62, 'swp', expr='neutral', arms={'r': (-1.1 - 1.2 * math.sin(k * PI * .7), .0), 'l': (-1.0 - 1.1 * math.sin(k * PI * .7), -.1)}, head=(.1, .1, 0), blink=blink(T_ + .5, 2))
    p0, p1 = (-.3, 1.35, 2.75), (bx[0], 1.62, bx[2]); p = lerp(p0, p1, k); shoes(b, (p[0], p[1] + 1.0 * math.sin(k * PI) * (k < 1), p[2]), .4 + k * 6, '#FFFFFF', 1.)
    cam = dict(eye=lerp((.45, 2.1, 8.0), (.4, 2.0, 7.4), ease(u / d)), tgt=(.3, 1.2, 1.5), fov=46)
    return dict(dyn=b, cam=cam, env=at_env(MORN, (0, 0, 2.)), tone='pop', mins=425, decals=[wall_img(plate_img('LOST SHOES'), bx[0], .58, 1.25, bx[2] + .57)], puffs=[(p1, T_ - u + c, .4)])
# ------------------------------------------------------------------ rule 1
QX = [(2.05, -1.9), (1.95, -.95), (1.8, .0), (1.6, .95), (1.35, 1.9)]
@shot('s04', at('rule one') - .05)
def s04(T_, u, d):                    # the last in the queue notices he is last
    b = B(); door_shop(b, 0.); lk = ['c1', 'c4', 'c9', 'c0', 'c5']; t1, t2 = .95, 1.75
    for i, (x, z) in enumerate(QX):
        tt = {4: t1, 3: t2}.get(i, 9.); turn = ease((u - tt) / .14); go = clamp((u - tt - .42) / .55)
        if go >= 1: continue
        p = (BKX + x + (1.05 * math.sin(go * PI * .5) if go else 0), 0, z - 5.5 * go); yw = PI if go > 0 else PI - (PI - .15) * turn
        char(b, p, yw, lk[i], walk=T_ * 26 * (go > 0), swing=1.3, expr='shock' if turn > .3 else 'neutral', arms=flat_run(T_) if go > 0 else {'l': (-2.0, -.25), 'r': (-2.0, -.25)} if turn > .5 else None, head=(.0, -.05, 0), jump=.18 * math.sin(clamp((u - tt) / .22) * PI))
    cam = dict(eye=(BKX + .75, 2.15, 5.7), tgt=(BKX + 1.62, 1.55, -1.), fov=50)
    return dict(dyn=b, cam=cam, env=at_env(dict(DAY, L=(-.35, .55, .8)), (BKX, 0, 0)), tone='pop', decals=[hud(1, 'NEVER BE LAST', u, 2.35)])
@shot('s05', at('so everybody') - .04)
def s05(T_, u, d):
    b = B(); planks(b); rg = np.random.default_rng(8); pts = [(rg.uniform(-2.6, 2.6), 0, -9.5 + i * .95 + 7.5 * u) for i in range(15)]; mob(b, T_, [p for p in pts if p[2] < 6.2], 0., 'shock', seed=1)
    cam = dict(eye=(.2, .75, 7.6), tgt=(0, 1.75, -4.), fov=58)
    return dict(dyn=b, cam=cam, env=at_env(DAY, (0, 0, 0)), tone='pop', shake=(T_ - u, d + .4, 9), lines=(T_ - u, T_ - u + d))
@shot('s06', at('everywhere') - .04)
def s06(T_, u, d):                    # a couple having dinner at full speed
    b = B(); z = -1.0 + 3.4 * u; w = T_ * 24; y = .07 * abs(math.sin(w)); b.add((0, .86 + y, z), (1.5, .1, 1.0), '#FFFFFF', mesh=RBOX); b.add((0, .72 + y, z), (1.6, .2, 1.1), '#E5484D', mesh=RBOX)
    for sx in (-.42, .42): b.add((sx, .94 + y, z), (.46, .04, .46), '#BFE3F7', mesh=CYL); b.add((sx, 1.0 + y, z), (.32, .14, .32), '#F2B63C', mesh=SPH); b.add((sx, 1.08 + y, z), (.14, .1, .14), '#C0392B', mesh=SPH)
    b.add((0, 1.08 + y, z - .1), (.09, .32, .09), '#FFF6E2', mesh=CYL); b.add((0, 1.3 + y, z - .1), (.08, .14, .08), '#FFC23F', mesh=SPH, emis=1.4)
    for i, (sx, lk) in enumerate(((-1.0, 'c8'), (1.0, 'c1'))): char(b, (sx, 0, z), 0., lk, walk=w + i * PI, swing=1.3, expr='worried' if i else 'happy', lean=.1, jump=y, arms={('r' if sx < 0 else 'l'): (-1.55 - .35 * math.sin(T_ * 14 + i), -.55), ('l' if sx < 0 else 'r'): (-.9, .1)}, head=(-.45 * (1 if sx > 0 else -1), .1, 0))
    mob(b, T_, [(-2.0, 0, z - 2.4), (.4, 0, z - 3.2), (2.2, 0, z - 2.0), (-.9, 0, z - 4.4)], 0., 'shock', seed=6)
    cam = dict(eye=(.5, 2.2, z + 5.7), tgt=(0, 1.3, z), fov=50)
    return dict(dyn=b, cam=cam, env=at_env(DAY, (0, 0, z)), tone='pop', shake=(T_ - u, d + .4, 6))
@shot('s07', at('grandma') - .04)
def s07(T_, u, d):
    b = B(); z = -9. + 6.6 * u; whe = -.22 - .05 * math.sin(T_ * 9); y = .1 * abs(math.sin(T_ * 8)); M = scooter(b, (0, .04 + y, z), .0, T_, whe); s_ = M @ np.array([0, .02, -.32, 1], np.float32)
    char(b, (float(s_[0]), float(s_[1]) - .02, float(s_[2])), 0., 'gran', sit=1., lean=whe, expr='happy', arms={'l': (-1.35, -.12), 'r': (-1.35, -.12)} if u < 1.0 else {'l': (-1.35, -.12), 'r': (-2.8 + .3 * math.sin(T_ * 16), .3)}, mouth=.7)
    for sx in (-.34, .34): p = M @ np.array([sx, .72, -1.95, 1], np.float32); flame(b, tuple(map(float, p[:3])), T_ + sx, -1., 1.25)
    mob(b, T_, [(-2.3, 0, z + 1.2), (-1.9, 0, z - .6), (-2.6, 0, z - 2.4)], 0., 'shock', seed=3)
    cam = dict(eye=(3.9, 1.45, z + 3.7), tgt=(-.05, 1.2, z - .75), fov=54)
    return dict(dyn=b, cam=cam, env=at_env(DAY, (0, 0, z), [((0, 1., z - 2.6), 7., (1.4, .8, .3))]), tone='pop', bloom=.3, shake=(T_ - u, d + .8, 7), lines=(T_ - u, T_ - u + .5))
@shot('s08', at('the mailman') - .04)
def s08(T_, u, d):
    b = B(); D = (math.sin(.62), math.cos(.62)); s_ = -3.5 + 3.4 * u; P = lambda q, x=0.: (D[0] * (s_ + q) + D[1] * x, 0, D[1] * (s_ + q) - D[0] * x); w = T_ * 23
    m = char(b, P(1.1), .62, 'post', walk=w, swing=1.35, lean=.2, expr='smile', arms={'r': (.75, .1), 'l': (-1.0 + .7 * math.sin(w), .1)}, head=(-.25, 0, 0), jump=.08 * abs(math.sin(w))); hp = hand(m, 'r')
    dp = P(-1.75); o = char(b, (dp[0], .30 + .10 * abs(math.sin(T_ * 11)), dp[2]), .62 + .12 * math.sin(T_ * 9), 'dummy', lean=.95 + .06 * math.sin(T_ * 11), expr='smile', arms={'l': (-2.9, .15), 'r': (-2.9, .15)}, head=(0, -.75, .1 * math.sin(T_ * 11)))
    q = hand(o, 'r'); q2 = hand(o, 'l'); mid = tuple((a + c) / 2 for a, c in zip(q, q2)); beam(b, hp, mid, .07, '#8A5A30', emis=0.); 
    for i in range(5): f = (T_ * 3 + i / 5) % 1.; b.add((dp[0] - D[0] * f * 1.6 + .3 * math.sin(i * 5), .15 + .5 * f, dp[2] - D[1] * f * 1.6), (.4 * (1 - f) + .05,) * 3, '#F0DDC0', mesh=SPH)
    c = P(0); cam = dict(eye=(c[0] + 4.4, 1.7, c[2] + 2.0), tgt=(c[0] + D[0] * .45, 1.15, c[2] + D[1] * .45), fov=56)
    return dict(dyn=b, cam=cam, env=at_env(DAY, (c[0], 0, c[2])), tone='pop', decals=[tag(over(o, .8), 'LAST', RED, .42, pop(u, .5, .2), hi=130)])
@shot('s09', at('me', 0) - .04)
def s09(T_, u, d):
    b = B(); jp = (0, 0, 1.); o = jake(b, jp, .0, expr='smile', arms={'r': (-1.75, -.18), 'l': (-.2, .1)}, head=(.08 * math.sin(T_ * 3), .03, 0), blink=blink(T_, 3)); icecream(b, hand(o, 'r', (0, .06, .05)))
    for i in range(5): dr = 1 if i % 2 else -1; x = ((T_ * 6.5 + i * 2.2) % 11. - 5.5) * dr; char(b, (x, .12 * abs(math.sin(T_ * 12 + i)), -1.1 - .55 * i), dr * HPI, CROWD_L[(i * 5 + 2) % 12], walk=T_ * 22 + i, swing=1.3, expr='shock', arms=flat_run(T_, i), lean=.2)
    return dict(dyn=b, cam=cam_on(jp, 0., 'medium', side=12), env=at_env(DAY, jp), tone='pop', label=('JAKE', at('me', 0)))
@shot('s10', at("i'm so slow") - .04)
def s10(T_, u, d):                    # a snail overtakes him
    b = B(); z = 1.2 + .28 * u; o = jake(b, (-.35, 0, z), .05, walk=T_ * 3.2, swing=.45, expr='neutral', arms=cone_arm(), head=(.35 * ease((u - .7) / .4), .1, 0)); icecream(b, hand(o)); snail(b, (.75, .05, z - 1.1 + 1.25 * u), .05, T_)
    cam = dict(eye=(.95, 1.35, z + 4.9), tgt=(.12, 1.12, z), fov=48)
    return dict(dyn=b, cam=cam, env=at_env(DAY, (0, 0, z)), tone='pop', decals=[tag(over(o, 1.0), 'LAST', RED, .5, pop(u, off('last', 1, T_, u) - .05, .2), hi=170)])
@shot('s11', at('but nothing') - .04)
def s11(T_, u, d):                    # ... but look at his shadow
    b = B(); jp = (-.95, 0, 1.6); sh = math.sin(clamp(u / .4) * PI / 2); o = jake(b, jp, .1, expr='smile', arms={'r': (-.75, .75), 'l': (-.75, .75)}, head=(.05, -.18, .12 * math.sin(T_ * 4)), jump=.03 * sh); icecream(b, hand(o, 'l'))
    k = ease((u - .25) / .45) * (1 - ease((u - d + .22) / .2)); e = ease((u - .6) / .18) * (1 - ease((u - d + .3) / .12))
    cam = dict(eye=(-.1, 4.5, 6.6), tgt=(.12, .55, .3), fov=50)
    return dict(dyn=b, cam=cam, env=at_env(dict(DAY, shs=.35), jp), tone='pop', decals=[floor_shadow((jp[0] + .1, 0, jp[2] - .1), SUNA - .1, .7 * k, e, .9 * e, .95 - .13 * k, .82, 205)])
# ------------------------------------------------------------------ rule 2
@shot('s12', at('rule two') - .05)
def s12(T_, u, d):
    b = B(); c = off('humming', 0, T_, u); fz = u > c - .05; uu = min(u, c - .05); w = (T_ - u + uu) * 8; planks(b)
    ps = [((-.05, 0, .9 + .9 * uu), 'c3'), ((-1.55, 0, -1.2 + .8 * uu), 'c9'), ((1.6, 0, -2.4 + .8 * uu), 'c6')]; os_ = []
    for i, (p, lk) in enumerate(ps): tr = .012 * math.sin(T_ * 50 + i) if fz else 0; os_.append(char(b, (p[0] + tr, 0, p[2]), 0., lk, walk=w + i, swing=.8, expr='shock' if fz else 'smile', head=(0, -.02, 0), arms={'l': (-.0, .0), 'r': (-.0, .0)} if fz else None, jump=.14 * math.sin(clamp((u - c + .05) / .2) * PI)))
    p = ps[0][0]; cam = dict(eye=lerp((.55, 1.75, 6.2), (.45, 1.8, 5.5), ease(u / d)), tgt=(.02, 1.2, 1.2), fov=48)
    return dict(dyn=b, cam=cam, env=at_env(DAY, (0, 0, 1)), tone='pop', decals=[hud(2, 'HEAR HUMMING?', u, 2.3)] + notes(None, (-2.1, 1.3, p[2] - .6), T_, 5, 1., 1.2, (255, 206, 48), .5, 2.6, k=pop(u, c - .35, .2)), sweat=(swt(os_[0]), T_ - u + c + .1))
@shot('s13', at("don't turn") - .04)
def s13(T_, u, d):
    b = B(); p = (0, 0, 1.6); j = .008 * math.sin(T_ * 55); s_ = math.sin(T_ * 5); o = char(b, (j, 0, 1.6), 0., 'c3', expr='worried', head=(.0 + j, .0, 0), eyes=.8 * s_, arms={'l': (0, 0), 'r': (0, 0)}); char(b, (-1.35, 0, .1), 0., 'c9', expr='shock', head=(j, 0, 0)); char(b, (1.35, 0, -.5), 0., 'c6', expr='shock', head=(j, 0, 0))
    cam = dict(eye=lerp((.25, 1.8, 4.6), (.15, 1.8, 4.0), ease(u / d)), tgt=(.0, 1.62, 1.6), fov=42)
    return dict(dyn=b, cam=cam, env=at_env(dict(DAY, amb=.5), p), tone='pop', decals=notes(None, (-1.6, 1.9, .7), T_, 4, 1., .9, (255, 206, 48), .34, 2.6), sweat=(swt(o), T_ - u + .1))
@shot('s14', at('i hum') - .04)
def s14(T_, u, d):
    b = B(); w = T_ * 7.5; z = .2 + 1.4 * u; o = jake(b, (0, 0, z), .12 * math.sin(w * .5), walk=w, swing=1.1, expr='happy', arms={'l': (-.7 * math.sin(w), .45), 'r': (-1.35, .12)}, jump=.26 * abs(math.sin(w)), head=(0, -.08, .16 * math.sin(w * .5)), mouth=.35 + .3 * math.sin(T_ * 14)); icecream(b, hand(o))
    cam = dict(eye=(.7, 1.6, z + 4.2), tgt=(.05, 1.32, z), fov=48)
    return dict(dyn=b, cam=cam, env=at_env(DAY, (0, 0, z)), tone='pop', decals=notes(None, (.3, 2.1, z), T_, 5, 1., 1.6, (255, 206, 48), .42, 1.3) + notes(None, (-.3, 2.0, z), T_ + .2, 4, -1., 1.6, (255, 140, 190), .38, 1.2))
@shot('s15', at('nobody ever') - .04)
def s15(T_, u, d):
    b = B(); j = .01 * math.sin(T_ * 50); X = ((-1.3, 2.3, 'c4'), (-.42, 2.75, 'c0'), (.5, 2.7, 'c5'), (1.35, 2.3, 'c10')); c = off('say hi', 0, T_, u)
    for i, (x, z, lk) in enumerate(X): char(b, (x + j * (1 if i % 2 else -1), 0, z), 0., lk, expr='shock' if i % 2 else 'worried', arms={'l': (0, 0), 'r': (0, 0)}, eyes=.7 * math.sin(T_ * 4 + i), head=(0, .0, 0))
    sad = u > c + .15; o = jake(b, (.05, .0, .55), 0., expr='sad' if sad else 'happy', arms={'r': (-.1, .05), 'l': (0, .05)} if sad else {'r': (-2.85, .35 + .35 * math.sin(T_ * 14)), 'l': (0, .05)}, head=(0, .22 if sad else -.05, .0), jump=0 if sad else .5 * abs(math.sin(T_ * 6.5)))
    cam = dict(eye=(.15, 2.65, 6.9), tgt=(.02, 1.62, 1.4), fov=46)
    return dict(dyn=b, cam=cam, env=at_env(DAY, (0, 0, 1.5)), tone='pop', bubbles=[('HI!', T_ - u + .12, T_ - u + c, over(o, .7), 'r')] if not sad else [], sweat=((-.1, 1.95, 2.95), T_ - u + .4))
# ------------------------------------------------------------------ rule 3
@shot('s16', at('rule three') - .05)
def s16(T_, u, d):
    b = B(); c = off("nine", 0, T_, u) + .1; mn = 540 if u > c else 539; cam = dict(eye=lerp((1.6, 5.6, -17.5), (1.2, 6.6, -19.), ease(u / d)), tgt=(0, 10.5, -30.), fov=46)
    return dict(dyn=b, cam=cam, env=at_env(DUSKY, (0, 0, -28.), [((0, 9.5, -25.), 9., (.7, .5, .25))]), tone='pop', board=0, decals=[clock(mn), hud(3, '9 PM: LOCK THE DOOR', u, 2.0, 340)], shake=(T_ - u + c, .35, 14), punch=(T_ - u + c, 1.06, (540, 900)))
@shot('s17', at('lock the door') - .04)
def s17(T_, u, d):
    b = B(); c = .42; door_shop(b, 1.45 * (1 - ease((u - c + .16) / .16)) if u < c else .0)
    for i, (t_, lk) in enumerate(((0., 'c4'), (.16, 'c9'))):
        k = clamp((u - t_ + .12) / .34)
        if k < 1: char(b, (BKX + 2.1 - .3 * (1 - k) * (1 if i else -1), 0, .6 - 4.3 * k), PI, lk, walk=T_ * 26, swing=1.3, expr='shock', arms=flat_run(T_), lean=.2)
    if u > c:
        for i, (dx, y) in enumerate(((.0, 1.3), (-.42, 2.05), (.42, 1.95), (-.4, .7))): padlock(b, (BKX + 2.1 + dx, y, -2.92), 1.5, k=pop(u, c + .08 + i * .1, .13))
    cam = dict(eye=(BKX + 1.75, 1.9, 2.9), tgt=(BKX + 2.05, 1.42, -3.), fov=46)
    return dict(dyn=b, cam=cam, env=at_env(DUSKY, (BKX + 2, 0, 0)), tone='pop', shake=(T_ - u + c, .3, 16), puffs=[((BKX + 2.1, .3, -2.7), T_ - u + c, .8)])
LK0 = at('mine has') - .1
@shot('s18', at('mine has') - .04)
def s18(T_, u, d):
    b = B(); t0s = [LK0 + .1 + i * .115 for i in range(11)]; n = sum(T_ > t for t in t0s); lt = max([t for t in t0s if t < T_] or [0]); locks(b, T_, t0s, shake=math.exp(-(T_ - lt) * 14))
    k = pop(T_, lt, .12); em = emma(b, (HLX + 1.3, 0, .95), PI + .8, expr='worried', arms={'r': (-1.5 - .3 * math.sin(T_ * 27), .1), 'l': (-1.4 + .3 * math.sin(T_ * 27), .1)}, head=(.1, -.05, 0))
    cam = dict(eye=(HLX - .25, 1.75, 4.0), tgt=(HLX + .08, 1.6, 0.), fov=46)
    return dict(dyn=b, cam=cam, env=HALLE, tone='pop', decals=[('tag', ((HLX + .05, 3.06, .1), tag_img(f'{n} LOCKS' if n != 1 else '1 LOCK', YEL), .62, .9 + .1 * k, 60, 170))], shake=(lt, .1, 7))
@shot('s19', at('all on the') - .04)
def s19(T_, u, d):
    b = B(); locks(b, T_, [0.] * 11); em = emma(b, (HLX + 1.12, 0, 1.0), .1, expr='worried', arms={'l': (-1.1, -.35), 'r': (-.9, .1)}, head=(-.2, .05, 0)); hp = hand(em, 'l', (0, .05, .12))
    for i in range(6): a = i / 6 * 2 * PI; b.add((hp[0] + .1 * math.cos(a), hp[1] - .14 + .1 * math.sin(a), hp[2]), (.05, .2, .03), '#FFC83D', mesh=RBOX)
    b.addM(T((HLX - .85, .5, .75)) @ Rm(rotX(-.35)) @ Sc((.6, .1, .6)), '#8C5229', mesh=RBOX); b.addM(T((HLX - .85, .95, .42)) @ Rm(rotX(-.35)) @ Sc((.6, 1.0, .08)), '#8C5229', mesh=RBOX)
    cam = dict(eye=lerp((HLX - .1, 1.75, 4.0), (HLX + .45, 1.95, 6.6), ease(u / .6)), tgt=lerp((HLX, 1.65, 0), (HLX + .34, 1.72, 0), ease(u / .6)), fov=46)
    return dict(dyn=b, cam=cam, env=HALLE, tone='pop', decals=[wall_img(plate_img("JAKE'S ROOM", (229, 72, 77), (255, 255, 255), 900, 200), HLX, 3.18, 1.9, -.02)])
@shot('s20', at('my sister') - .04)
def s20(T_, u, d):
    b = B(); c = .95; hit = math.exp(-max(0, u - c) * 7) * (u > c); locks(b, T_, [0.] * 11, shake=3 * hit); p = (HLX + .12, 0, 1.05 + .22 * hit); o = emma(b, p, 0., expr='smile' if u < c else 'shock', arms={'r': (-1.9, .1), 'l': (.0, .1)} if u < c else {'l': (-.4, .9), 'r': (-.4, .9)}, head=(0, 0, .04 * math.sin(T_ * 5)), mouth=talk(T_, T_ - u, T_ - u + .7) * .8)
    cam = cam_on((HLX + .12, 0, 1.05), 0., 'medium', side=-9)
    return dict(dyn=b, cam=cam, env=HALLE, tone='pop', sweat=(swt(o), T_ - u + .1), shake=(T_ - u + c, .35, 18), bubbles=[('NIGHT, JAKE!', T_ - u + .05, T_ - u + c, over(o, .7), 'l')], decals=[wall_img(plate_img("JAKE'S ROOM", (229, 72, 77), (255, 255, 255), 900, 200), HLX, 3.18, 1.9, -.02)])
# ------------------------------------------------------------------ rule 4
MOON = (7.5, 33., -95.)
NLAMP = [((-6.6, 4., 4.2), 9., (1.2, .85, .45)), ((4.6, 4., -4.), 9., (1.2, .85, .45)), ((4.6, 4., 7.), 9., (1.2, .85, .45))]
@shot('s21', at('rule four') - .05)
def s21(T_, u, d):                    # everybody jumps down the hatch
    b = B(); moon(b, MOON, 12.); hp = (.0, 0, 2.2); hatch(b, hp, 1.); planks(b); rg = np.random.default_rng(3)
    for i in range(13):
        a = rg.uniform(-.95, .95) + PI; t0 = .05 + i * .18; r0 = 6.8; q = u - t0 + .95; r_ = r0 - 5.6 * q
        if q < 0 or r_ < -.4: continue
        fall = clamp((.75 - r_) / .9); y = .55 * math.sin(clamp((1.7 - r_) / 1.4) * PI) - 2.4 * fall ** 2 if r_ < 1.7 else 0.; p = (hp[0] + math.sin(a) * max(r_, 0), y, hp[2] + math.cos(a) * max(r_, 0) * .95)
        char(b, p, a + PI, CROWD_L[(i * 5 + 3) % 12], walk=T_ * 24 + i, swing=1.35, expr='shock', arms=flat_run(T_, i) if r_ < 2 or i % 2 else None, lean=.18)
    cam = dict(eye=(-.3, 1.75, 9.3), tgt=(.25, 3.0, -4.), fov=56)
    return dict(dyn=b, cam=cam, env=at_env(NITE, (0, 0, 1.), NLAMP + [((.3, 3.2, 5.4), 9., (.75, .72, .8))]), tone='pop', bloom=.35, mins=1260, decals=[hud(4, 'FULL MOON: HIDE', u, 2.0, 330)])
@shot('s22', at('hides in') - .04)
def s22(T_, u, d):
    b = B(); sw = math.sin(T_ * 3) * .25; b.add((BNX + sw * .4, 3.0, BNZ + .4), (.24, .3, .24), '#FFE9A8', mesh=SPH, emis=1.5); b.add((BNX + sw * .2, 3.4, BNZ + .4), (.03, .8, .03), '#20222C'); rg = np.random.default_rng(2); n = 0
    for r_, (z, k) in enumerate(((-1.9, 5), (-1.0, 4), (-.1, 5), (.9, 3))):
        for i in range(k): x = (i - (k - 1) / 2) * .86 + rg.uniform(-.08, .08); j = .014 * math.sin(T_ * 47 + n); n += 1; char(b, (BNX + x + j, 0, BNZ + z), rg.uniform(-.3, .3), CROWD_L[(n * 5) % 12] if n != 7 else 'gran', expr='shock' if n % 2 else 'worried', head=(rg.uniform(-.25, .25), -.28 if n % 3 else .0, 0), arms={'l': (-1.9, -.3), 'r': (-1.9, -.3)} if n % 3 == 0 else None)
    cam = dict(eye=(BNX + .2, 2.55, BNZ + 5.1), tgt=(BNX, 1.55, BNZ - .6), fov=50)
    return dict(dyn=b, cam=cam, env=dict(BUNK, amb=.62, lights=[((BNX + sw * .4, 2.9, BNZ + 1.2), 9., (1.5, 1.15, .7))]), tone='pop', bloom=.3, decals=[wall_img(plate_img('BUNKER', (224, 169, 46), (22, 18, 34), 900, 240), BNX - .1, 3.05, 2.5, BNZ - 2.88)], bubbles=[('SHHH!', T_ - u + .12, T_ - u + d, (BNX + .86, 2.3, BNZ + .9), 'r')])
@shot('s23', at('they always') - .04)
def s23(T_, u, d):                    # Jake alone in the moonlight, with a pizza for everybody
    b = B(); moon(b, (4.5, 30., -95.), 12.); hp = (.05, 0, 2.0); hatch(b, hp, 0.); o = jake(b, (hp[0], .16, hp[2]), .0, expr='sad', arms={'l': (-1.3, -.3), 'r': (-1.3, -.3)}, head=(.35 * math.sin(T_ * 2.2), .08, 0)); y = 1.42
    b.add((hp[0], y, hp[2] + .62), (.95, .1, .8), '#F4E3C2', mesh=RBOX); b.add((hp[0], y + .06, hp[2] + .62), (.74, .06, .74), '#E9A23B', mesh=CYL); [b.add((hp[0] + .2 * math.cos(q * 1.26), y + .1, hp[2] + .62 + .2 * math.sin(q * 1.26)), (.13, .04, .13), '#C0392B', mesh=CYL) for q in range(5)]
    cam = dict(eye=lerp((.55, 1.7, 7.0), (.4, 1.6, 6.3), ease(u / d)), tgt=(.12, 1.85, 0.), fov=52)
    return dict(dyn=b, cam=cam, env=at_env(NITE, (0, 0, 2.), NLAMP), tone='pop', bloom=.35, mins=1290, bubbles=[('GUYS?', T_ - u + .15, T_ - u + d + .2, over(o, .65), 'l')], decals=[floor_shadow((hp[0], 0, hp[2]), PI + .45, .15, 0, 0, .9, .8, 150)])
@shot('s24', at('so i go') - .04)
def s24(T_, u, d):                    # asleep. his shadow is not
    b = B(); br = .02 * math.sin(T_ * 2.4); jake(b, (HLX + .78, .98, RMZ - .9), HPI, lean=-HPI, blink=1., expr='smile', arms={'l': (-.1, .1), 'r': (-.1, .1)}, head=(0, .1, 0)); b.add((HLX + .42, 1.02 + br, RMZ - .9), (1.85, .5, 1.5), '#E5484D', mesh=RBOX); b.add((HLX - .48, 1.13 + br, RMZ - .9), (.24, .36, 1.52), '#FFFFFF', mesh=RBOX)
    k = ease((u - .5) / 1.0); cam = dict(eye=lerp((HLX - .2, 2.0, RMZ + 4.4), (HLX - .25, 2.05, RMZ + 3.9), ease(u / d)), tgt=(HLX - .32, 1.95, RMZ - 1.4), fov=50)
    z_ = [('tag', ((HLX - .75 + .35 * q, 1.65 + 1.0 * q, RMZ - .6), tag_img('Z', (190, 220, 255)), .2 + .2 * q, min(1, q * 5) * min(1, (1 - q) * 4), 20, 90)) for q in [((T_ * .6 + i / 3) % 1.) for i in range(3)]]
    return dict(dyn=b, cam=cam, env=BEDN, tone='pop', bloom=.25, decals=[wall_shadow(HLX - .3, RMZ - 1.98, k, ease((u - 1.0) / .25), ease((u - 1.2) / .3), .62, 1, 1.0 - .5 * (1 - k), 200)] + z_)
@shot('s25', at('and wake up') - .04)
def s25(T_, u, d):
    b = B(); y = TOPY + .2; c = .28; st = u > c; p = (0, y, TZ_ - .3); o = jake(b, p, PI, sit=1. if not st else 0., expr='neutral' if not st else 'shock', blink=1. if u < .14 else 0., arms={'l': (-.4, .3), 'r': (-.4, .3)} if not st else flat_run(T_), jump=.55 * math.sin(clamp((u - c) / .35) * PI) - (.54 if not st else 0), mouth=.8 if st else 0., head=(.4 * math.sin(T_ * 7) * st, .1, 0))
    cam = dict(eye=lerp((.95, y + 2.5, TZ_ - 4.5), (1.3, y + 3.5, TZ_ - 6.2), ease(u / d)), tgt=(.02, y + .85, TZ_ + 1.), fov=54)
    return dict(dyn=b, cam=cam, env=at_env(dict(MORN, L=(.5, .55, -.55)), (0, 0, TZ_)), tone='pop', board=0, bubbles=[('AGAIN?!', T_ - u + .75, T_ - u + d + .2, over(o, .7), 'l')], shake=(T_ - u + c, .3, 10))
@shot('s26', at('every time') - .04)
def s26(T_, u, d):                    # hanging from the clock hand
    b = B(); a = .30 * math.sin(T_ * 4.6); gx, gy = .74, 9.32; o = jake(b, (gx + .1, gy - 2.02 - .02, TZ_ + 2.62), .0, expr='shock', arms={'l': (-3.05, .12), 'r': (-3.05, .12)}, walk=T_ * 13, swing=.8, lean=.05, head=(.3 * math.sin(T_ * 6), .22, 0), mouth=.6)
    cam = dict(eye=lerp((1.0, 7.2, -19.6), (.8, 7.6, -20.4), ease(u / d)), tgt=(.12, 9.35, -28.), fov=42)
    return dict(dyn=b, cam=cam, env=at_env(MORN, (0, 0, -28.)), tone='pop', board=0, decals=[clock(420 + 20)], shake=(T_ - u, .25, 12))
# ------------------------------------------------------------------ rule 5
@shot('s27', at('and rule five') - .05)
def s27(T_, u, d):
    b = B(); planks(b); cam = dict(eye=lerp((-2.7, 2.0, 6.4), (-2.95, 1.75, 5.3), ease(u / d)), tgt=lerp((-3, 2.35, -1), (-3, 2.1, -1), ease(u / d)), fov=48)
    return dict(dyn=b, cam=cam, env=at_env(DAY, (-3, 0, 0)), tone='pop', decals=[hud(5, '? ? ?', u, d + .3, 330)])
@shot('s28', at('and nobody') - .04)
def s28(T_, u, d):
    b = B(); jp = (-.75, 0, 1.5); o = jake(b, jp, .55, expr='worried', arms={'r': (-1.45, .1), 'l': (-.5, .6)}, head=(.35 * math.sin(T_ * 3.4), 0, 0), mouth=talk(T_, T_ - u, T_ - u + .8))
    for i, (x, z, lk, yw, t_) in enumerate(((.72, 2.0, 'c5', HPI * .9, .35), (.5, .3, 'post', HPI * 1.25, .85), (1.45, .9, 'c0', HPI * .7, 1.3))):
        q = max(0, u - t_); tr = ease(q / .15); yy = (-.9 + (yw + .9) * tr); char(b, (x + math.sin(yw) * 3.4 * q, 0, z + math.cos(yw) * 3.4 * q), yy, lk, walk=T_ * 22 * (q > .1), swing=1.2, expr='shock' if q < .1 else 'worried', lean=.2 * tr, arms=None)
    cam = dict(eye=(.6, 1.9, 7.0), tgt=(.0, 1.28, 1.2), fov=48)
    return dict(dyn=b, cam=cam, env=at_env(DAY, (0, 0, 1.)), tone='pop', bubbles=[("WHAT'S RULE 5?", T_ - u + .02, T_ - u + 1.15, over(o, .7), 'r')])
LZ = .9
def queue_dusk(b, T_, look_=0.):
    for i, x in enumerate((2.7, 1.55)): char(b, (BKX + x, 0, LZ - .1 * i), HPI, ('c9', 'c0')[i], expr='worried', head=(.0, 0, 0))
@shot('s29', at('then last night') - .04)
def s29(T_, u, d):
    b = B(); queue_dusk(b, T_); c = off('last in', 1, T_, u); r = char(b, (BKX + .35, 0, LZ), HPI - .25, 'rico', expr='worried' if u < c else 'shock', arms={'l': (-1.2, -.3), 'r': (-1.2, -.3)}, head=(-.35 * (u > .4), .0, 0)); hp = hand(r, 'r', (.1, .05, .1)); b.add((hp[0], hp[1] - .05, hp[2] - .1), (.5, .3, .6), '#B87A48', mesh=RBOX); [loaf(b, (hp[0] + .1 * i - .1, hp[1] + .18, hp[2] - .1 + .16 * i - .16), HPI + .3, .8) for i in range(3)]
    k = ease(u / 1.5); j = jake(b, (BKX - 2.6 + 1.25 * k, 0, LZ - .15), HPI, walk=T_ * 5 * (k < 1), swing=.5, expr='smile', arms=cone_arm()); icecream(b, hand(j))
    cam = dict(eye=lerp((BKX + 2.6, 2.0, 6.0), (BKX + 1.6, 1.9, 5.2), ease(u / d)), tgt=(BKX - .28, 1.35, LZ - .4), fov=52)
    return dict(dyn=b, cam=cam, env=at_env(DUSKY, (BKX, 0, 1.)), tone='pop', label=('RICO', at('rico') - .05), decals=[tag(over(r, 1.0), 'LAST', RED, .5, pop(u, c, .2), hi=150)])
@shot('s30', at('right in front') - .04)
def s30(T_, u, d):
    b = B(); r = char(b, (BKX + .32, 0, 1.55), .05, 'rico', expr='shock', head=(.02 * math.sin(T_ * 40), .0, 0), eyes=-.8, arms={'l': (-1.2, -.3), 'r': (-1.2, -.3)}); j = jake(b, (BKX - .62, 0, .35), .12, expr='happy', arms={'r': (-2.75, .25 + .3 * math.sin(T_ * 13)), 'l': (0, .05)}, head=(.15, 0, 0))
    b.add((BKX - .3, 3., -1.75), (9., 6.2, .2), '#D98A5C', pat='brick', col2='#C2744A'); k = ease((u + .1) / .7)
    cam = dict(eye=(BKX + .1, 2.15, 5.4), tgt=(BKX - .12, 2.0, .6), fov=50)
    return dict(dyn=b, cam=cam, env=at_env(DUSKY, (BKX, 0, 1.)), tone='pop', board=0, decals=[wall_shadow(BKX - .75, -1.63, k, ease((u - .3) / .2), ease((u - .4) / .25), .84, 1, .0, 205)], sweat=(swt(r), T_ - u))
@shot('s31', at('this morning') - .04)
def s31(T_, u, d):
    b = B(); door_shop(b, 1.15 + .3 * math.sin(T_ * 2.6)); shoes(b, (BKX + 1.95, .06, -.9), .3, '#E5484D', 1.3); rg = np.random.default_rng(4)
    for i in range(5): loaf(b, (BKX + .5 + rg.uniform(0, 2.4), .2, -1.9 + rg.uniform(0, 2.2)), rg.uniform(0, 3), 1.1)
    b.add((BKX + 2.95, .28, -.6), (.62, .4, .7), '#B87A48', mesh=RBOX, R=rotZ(1.2)); q = clamp((u - .1) / .5); jake(b, (BKX + .2 + .45 * q, 0, .1), PI - .7, expr='shock', arms={'l': (-2.0, -.25), 'r': (-2.0, -.25)}, head=(.1, .15, 0))
    cam = dict(eye=lerp((BKX + 1.7, 2.3, 5.4), (BKX + 1.75, 2.1, 4.4), ease(u / d)), tgt=lerp((BKX + 1.7, 1.35, -2.4), (BKX + 1.75, .95, -1.8), ease(u / d)), fov=50)
    return dict(dyn=b, cam=cam, env=at_env(MORN, (BKX + 1.5, 0, 0)), tone='pop')
@shot('s32', at("that's it") - .04)
def s32(T_, u, d):
    b = B(); jp = (0, 0, 1.); h = .22; k = ease((u - h + .12) / .1); jake(b, jp, 0., expr='angry', arms={'r': (-1.35, -.75 + .35 * (1 - k)), 'l': (-1.15, -.55)}, head=(0, .05, 0), mouth=.4)
    return dict(dyn=b, cam=cam_on(jp, 0., 'medium', side=-10, dist=2.75), env=at_env(MORN, jp), tone='pop', punch=(T_ - u + h, 1.1, (540, 760)), shake=(T_ - u + h, .25, 14), lines=(T_ - u + h, T_ - u + d))
PST = [('TOM', (240, 200, 160), (90, 60, 40), (78, 141, 245)), ('LILY', (246, 210, 174), (233, 194, 74), (240, 106, 166)), ('GUS', (201, 143, 98), (26, 18, 18), (77, 195, 107)), ('MIA', (141, 90, 58), (26, 26, 30), (255, 159, 67)), ('SAM', (246, 210, 174), (216, 98, 42), (142, 107, 232)), ('RICO', (217, 162, 126), (250, 250, 250), (229, 72, 77))]
@shot('s33', at('something was') - .04)
def s33(T_, u, d):
    b = B(); x0 = 40.; z0 = 60.; b.add((x0, 1.7, z0), (12., 3.4, .16), '#B87A48', pat='planks', col2='#8C5229'); b.add((x0, 3.45, z0), (12.2, .16, .3), '#8C5229'); dc = []; c = d - .75
    for i, (n, sk, hr, tp) in enumerate(PST):
        x = x0 - 1.12 + (i % 3) * 1.12; y = 2.68 - 1.42 * (i // 3); k = 1. if i < 5 else pop(u, c, .16)
        if k > .05: w_ = .98 * k; dc.append(wall_img(poster_img(i, n, sk, hr, tp), x, y - .02, w_, z0 + .1))
    b.add((x0, .02, z0 + 3.), (14., .06, 5.6), '#E2A96B', pat='tiles', col2='#CC8F52'); j = jake(b, (x0 - .95, 0, z0 + 1.5), PI - .35, expr='angry', head=(.35 * math.sin(T_ * 3), -.02, 0)); cam = dict(eye=lerp((x0 + .2, 2.0, z0 + 7.2), (x0 + .3, 1.95, z0 + 6.6), ease(u / d)), tgt=(x0 + .03, 1.72, z0), fov=48)
    return dict(dyn=b, cam=cam, env=at_env(MORN, (x0, 0, z0 + 1)), tone='pop', board=0, decals=dc, shake=(T_ - u + c, .2, 12))
@shot('s34', at('and i was') - .04)
def s34(T_, u, d):
    b = B(); jp = (0, 0, 1.); k = pop(u, 0., .2); o = jake(b, jp, .0, expr='angry', arms={'r': (-1.5, .75), 'l': (-1.45, .1)}, head=(0, -.08, 0)); h = hand(o, 'r'); net(b, (h[0], h[1] - .1, h[2] + .12), -.02 + .03 * math.sin(T_ * 3), .72 + .18 * k); hl = hand(o, 'l'); b.add((hl[0], hl[1], hl[2] + .14), (.17, .17, .42), '#E5283C', mesh=RBOX); b.add((hl[0], hl[1], hl[2] + .38), (.25, .25, .1), '#FFF6D0', mesh=SPH, emis=1.6)
    cam = dict(eye=lerp((-.35, .62, 5.6), (-.25, .62, 5.0), ease(u / d)), tgt=(.2, 1.85, 1.), fov=56)
    return dict(dyn=b, cam=cam, env=at_env(dict(DUSKY, L=(-.4, .6, .6)), jp), tone='pop', bloom=.3, lines=(T_ - u, T_ - u + .45), decals=[('glow', ((hl[0], hl[1], hl[2] + .45), .55, (255, 240, 180), .9))], shake=(T_ - u, .2, 10))
# ------------------------------------------------------------------ midnight
WX, WZ_ = 40., 100.
@shot('s35', at('so at midnight') - .04)
def s35(T_, u, d):
    b = B(); moon(b, (WX - 16, 40., WZ_ - 90.), 11.); b.add((WX, 3.6, WZ_ - 1.), (9., 7.2, 2.), '#4DB6AC'); b.add((WX, 7.4, WZ_ - 1.), (9.6, .5, 2.6), '#2F7A5B'); b.add((WX + .1, 4.5, WZ_ + .02), (1.9, 1.9, .1), '#FFFFFF'); b.add((WX + .1, 4.5, WZ_ + .06), (1.55, 1.55, .06), '#141a3a'); b.add((WX - 1.2, 4.5, WZ_ + .35), (.08, 1.6, .75), '#BFE3F7', emis=.2); b.add((WX + .1, 3.5, WZ_ + .15), (2.1, .14, .3), '#FFFFFF')
    k = ease(u / (d - .1)); y = 2.75 - 2.2 * k; sw = .06 * math.sin(T_ * 6)
    for i in range(9): yy = 4.3 - i * .48; b.addM(T((WX + .1 + sw * i / 6, yy, WZ_ + .42)) @ Rm(rotY(i * .8)) @ Sc((.24, .5, .16)), ['#FFFFFF', '#E5484D', '#FFC04D'][i % 3], mesh=RBOX)
    jake(b, (WX + .1 + sw, y, WZ_ + .85), PI, expr='neutral', arms={'l': (-2.7 + .3 * math.sin(T_ * 9), -.35), 'r': (-2.7 - .3 * math.sin(T_ * 9), -.35)}, walk=T_ * 9, swing=.7, head=(1.9, 0, 0) if u > .55 else (0, -.2, 0))
    cam = dict(eye=(WX + 1.4, 1.5, WZ_ + 7.4), tgt=(WX - .05, 2.75, WZ_), fov=50)
    return dict(dyn=b, cam=cam, env=at_env(NITE, (WX, 0, WZ_ + 1), [((WX + 2.5, 3., WZ_ + 4.), 9., (.5, .5, .62))]), tone='pop', bloom=.3, board=0, decals=[wall_shadow(WX - 1.35, WZ_ + .02, .55 * ease((u - .3) / .7), ease((u - .8) / .3), 0., .78, 1, .2 + 1.2 * (1 - k), 190)])
JB = (-2.95, 0, 1.95)                    # where he stands in front of the board
def night_wall(b): b.add((-3., 5., 8.3), (24., 10.4, .4), '#7C86C8', pat='brick', col2='#6872B4'); b.add((-3., .35, 8.05), (24., .7, .1), '#4A529C'); b.add((-3, 10.3, 8.2), (24.6, .5, .8), '#4A529C')
TOR = lambda p, k=1.: [((p[0] + .12, 1.0, p[2] - 1.05), 3.6, (.62 * k, .55 * k, .42 * k)), ((-3., 3.2, 5.2), 8.5, (.55 * k, .55 * k, .85 * k))]
@shot('s36', at('and ripped') - .04)
def s36(T_, u, d):
    b = B(); c = off('ripped', 0, T_, u) + .06; planks(b, u - c, (0., .2, .42)); k = ease((u - c + .12) / .12) - .6 * ease((u - c - .15) / .3); p = (-2.98, 0, .55); jake(b, p, PI - .15, expr='angry', lean=.1 - .4 * k, arms={'l': (-1.35 - .5 * k, -.05), 'r': (-1.35 - .5 * k, -.05)}, head=(.0, .05, 0))
    cam = dict(eye=lerp((-3.5, 1.75, 5.2), (-3.4, 1.7, 4.6), ease(u / d)), tgt=(-3., 1.75, -1.), fov=50); hz = 0
    return dict(dyn=b, cam=cam, env=at_env(NITE, (-3, 0, 0), [((-3.2, 1.9, 1.9), 5., (.5, .45, .36))]), tone='pop', bloom=.3, mins=720, bst=3 if u > c + .3 else 0, shake=(T_ - u + c, .7, 15), lines=(T_ - u + c, T_ - u + c + .35))
@shot('s37', WT.MK['read'][0] + .12)
def s37(T_, u, d):
    b = B(); night_wall(b); k = ease(u / .9); p = (JB[0], 0, JB[2]); lean = .16 * k; o = jake(b, p, PI, expr='neutral' if u < .9 else 'worried', lean=lean, arms={'r': (-1.25, -.2), 'l': (-.1, .05)}, head=(0, .12, 0), eyes=.5 * math.sin(T_ * 3.), blink=1. if .3 < u < .38 else 0.); h = hand(o, 'r'); b.add((h[0], h[1], h[2] - .12), (.15, .15, .4), '#E5283C', mesh=RBOX)
    cam = dict(eye=lerp((-2.75, 1.75, -.78), (-2.85, 1.78, -.5), ease(u / d)), tgt=(-2.98, 1.72, 2.), fov=48)
    return dict(dyn=b, cam=cam, env=at_env(NITE, (-3, 0, 1.), TOR(p)), tone='pop', bloom=.3, board=0, decals=[wall_shadow(-3., 8.08, 0., 0, 0, 1.55, -1, .0, 190)])
RX = BXC - BW / 2 + 258 / PXM            # left edge of the rule text on the board
def row_cam(x, y, w, k=0.): D = w * (1 - .05 * k) / (2 * math.tan(math.radians(20)) * W / H); return dict(eye=(x + .05, y + .05, BZ + D), tgt=(x, y, BZ), fov=40)
def night_board(T_, u, cam, tp, r, bst=3, dk=.07, **kw): return dict(dyn=B(), cam=cam, bst=bst, env=at_env(dict(NITE, amb=.9, sun=(.7, .7, .8)), (-3, 0, 0), [((tp[0], tp[1], BZ + 2.2), 5., (.9, .8, .6))]), tone='pop', nocap=True, mins=720, decals=[('torch', (tp, r, dk))], **kw)
@shot('s38', at('never', 1) - .06)
def s38(T_, u, d): x = RX + .42 + .06 * u; return night_board(T_, u, row_cam(x, R5 + .1, 1.35, u / d), (x + .03 * math.sin(T_ * 3), R5 + .11, BZ + .08), .56, 1)
@shot('s38b', at('let jake') - .06)
def s38b(T_, u, d): x = RX + 1.52 + .05 * u; return night_board(T_, u, row_cam(x, R5 + .1, 1.55, u / d), (x + .03 * math.sin(T_ * 3), R5 + .11, BZ + .08), .66, 2)
@shot('s38c', at('find out') - .06)
def s38c(T_, u, d):
    k = ease((u - .3) / .22); x = lerp((RX + .62,), (BXC,), k)[0]; return night_board(T_, u, row_cam(x, lerp((R5 - .1,), (R5 + .12,), k)[0], 1.5 + 1.75 * k), (lerp((RX + .62,), (BXC + .1,), k)[0], R5 - .1 * (1 - k), BZ + .08), .6 + .95 * k, 3, .07 + .1 * k, shake=(T_ - u + .3, .5, 14))
# ------------------------------------------------------------------ the whole town knew
SIL = WT.MK['silence'][0]
@shot('s39', SIL - .1)
def s39(T_, u, d):                    # faces in every window. then the lights go out
    b = B(); x0, z0 = 80., 60.; wn = [(-1.02, 4.35, 'gran', .52), (1.02, 4.35, 'c0', .66), (-1.02, 1.55, 'post', .8), (1.02, 1.55, 'sis', .92)]; col, lights = '#9575CD', []
    for x, w_ in ((-2.6, 1.6), (0, .62), (2.6, 1.6)): b.add((x0 + x, 3., z0), (w_, 6.4, .3), col)
    for y, h_ in ((.2, .9), (2.98, 1.05), (6.0, 1.5)): b.add((x0, y, z0 + .01), (6.6, h_, .32), col)
    for i, (x, y, lk, t_) in enumerate(wn):
        on = u < t_; b.add((x0 + x, y + .1, z0 - .95), (1.6, 1.9, .05), '#F2B45A' if on else '#10142E', emis=.75 if on else .1); b.add((x0 + x, y - .82, z0 + .2), (1.6, .12, .25), '#FFFFFF')
        for sx in (-1, 1): b.add((x0 + x + sx * .75, y + .05, z0 + .18), (.1, 1.75, .1), '#FFFFFF')
        b.add((x0 + x, y + .92, z0 + .18), (1.6, .1, .1), '#FFFFFF')
        if on: char(b, (x0 + x, y - 1.72, z0 - .5), 0., lk, expr='shock', arms={'l': (-1.95, -.25), 'r': (-1.95, -.25)}, head=(-x * .12, .12, 0)); lights.append(((x0 + x, y + .3, z0 + .5), 2.4, (.34, .26, .14)))
    cam = dict(eye=lerp((x0 + .1, 2.2, z0 + 8.2), (x0, 2.4, z0 + 7.5), ease(u / d)), tgt=(x0, 2.95, z0), fov=46)
    return dict(dyn=b, cam=cam, env=at_env(NITE, (x0, 0, z0 + 1), lights), tone='pop', bloom=.2, board=0, nocap=True)
def facing(b, T_, expr='shock', yaw=PI, **kw):
    night_wall(b); o = jake(b, JB, yaw, expr=expr, **kw); h = hand(o, 'r'); b.add((h[0], h[1], h[2] - .12), (.15, .15, .4), '#E5283C', mesh=RBOX); return o
def wcam(k=0., z=0.): return dict(eye=(-2.72 - .1 * k, 1.62, -.78 + .3 * k + z), tgt=(-2.98, 2.42 + .1 * k, 8.), fov=56)
@shot('s40', at('then right') - .06)
def s40(T_, u, d):
    b = B(); c = off('behind', 2, T_, u); k = .35 * ease((u - c) / .8); facing(b, T_, 'worried', arms={'r': (-1.1, -.15), 'l': (-.1, .05)}, head=(0, .0, 0), eyes=0.)
    return dict(dyn=b, cam=wcam(0.), env=at_env(NITE, (-3, 0, 1.), TOR(JB)), tone='pop', bloom=.3, board=0, decals=[wall_shadow(-3. + .05 * math.sin(T_ * 2), 8.08, k, 0, 0, 1.3 + .1 * k, -1, .0, 205)])
@shot('s41', at('something started') - .05)
def s41(T_, u, d):
    b = B(); k = .35 + .65 * ease(u / 1.3); e = ease((u - .95) / .3); g_ = ease((u - 1.5) / .5); hm = WT.MK['hum'][0]; sw = .16 * math.sin((T_ - hm) * 3.4) * (T_ > hm); j = .01 * math.sin(T_ * 52)
    o = facing(b, T_, 'shock', arms={'r': (-1.1, -.15), 'l': (-.1, .05)}, head=(j, 0, 0), eyes=(.9 if u > 1.2 else 0.) * math.sin(T_ * 2.2)); hd = over(o, .5)
    return dict(dyn=b, cam=wcam(ease(u / d)), env=at_env(NITE, (-3, 0, 1.), TOR(JB, .95)), tone='pop', bloom=.35, board=0, decals=[wall_shadow(-3. + sw, 8.08, k, e, g_, 1.34 + .1 * ease(u / d), -1, -.13 * ease(u / d), 218)] + (notes(None, (-3.6, 5.6, 7.6), T_, 6, -1., 1.8, (190, 130, 255), .8, 2.4, k=pop(T_, hm - .1, .3)) if T_ > hm - .1 else []) + (notes(None, (-2.4, 5.6, 7.6), T_ + .3, 5, 1., 1.8, (190, 130, 255), .75, 2.2, k=pop(T_, hm - .1, .3)) if T_ > hm - .1 else []), sweat=(swt(o, -1, -.2), T_ - u + 1.3))
@shot('s42', at('rule two', 1) - .06)
def s42(T_, u, d):
    y = row_y(1); k = ease((u - off("don't turn", 1, T_, u) + .1) / .25); x = BXC + .1; f = 1. if (int(T_ * 30) * 7919) % 11 > 2 else .55
    return night_board(T_, u, row_cam(lerp((BXC + .05,), (RX + 1.15,), k)[0], y - .12 * k, 3.15 - .75 * k), (x + .1 * k, y - .1 * k, BZ + .08), (1.15 - .38 * k) * (.96 + .04 * f), 3, .1, shake=(T_ - u, d, 3))
TURN = at('i turned') if K.count('turned') == 1 else at('i turned', 0)
@shot('s43', WT.MK['turn'][0] - .1)
def s43(T_, u, d):
    c = TURN - (T_ - u); e_ = ate('i turned around') - (T_ - u); b = B(); q = ease((u - c - .25) / .75); lg = clamp((u - e_ - .05) / .42) ** 1.6; sw = .12 * math.sin(T_ * 3.4) * (1 - lg); j = .012 * math.sin(T_ * 52)
    facing(b, T_, 'shock', yaw=PI + 2.75 * q, arms={'r': (-1.1 + .9 * q, -.1), 'l': (-.1, .05 + .3 * q)}, head=(j + .25 * math.sin(q * PI), -.12 * q, 0), eyes=(-.9 * ease((u - .1) / .35)) * (1 - q))
    cam = wcam(1.); cam['eye'] = (cam['eye'][0], cam['eye'][1], cam['eye'][2] + .12 * ease(u / d)); s_ = 1.44 + 1.9 * lg; y0_ = 5.55 - 1.2 * lg - 3.95 * s_
    dk = [('dark', (0.,))] if u > e_ + .5 else []
    return dict(dyn=b, cam=cam, env=at_env(NITE, (-3, 0, 1.), TOR(JB, .95 - .3 * lg)), tone='pop', bloom=.4, board=0, nocap=u > e_ + .1, decals=[wall_shadow(-3. + sw, 8.08, 1., 1., 1., s_, -1, y0_, 225)] + notes(None, (-3.6, 5.6, 7.6), T_, 5, -1., 1.8, (190, 130, 255), .8, 2.4, k=1 - lg) + dk, shake=(T_ - u + e_ + .05, .5, 26))
finish(WT.CUT)
if __name__ == '__main__': run(sys.argv[1], sys.argv[2:])
