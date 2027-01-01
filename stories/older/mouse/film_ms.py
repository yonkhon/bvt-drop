"""'Mouse' (25 Dec 2026): one rule, loud footsteps, loops into its own first line.  python3 film_ms.py lint|sheet|still s05:1.0|render s01,..."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from story import *
import story
import words_ms as WT
from words_ms import *
from props_ms import *
init(WT, hl={'nobody', 'bell', 'under', 'hear', 'louder', 'stronger', 'cracks', 'windows', 'nothing', 'mouse', 'scare', 'accident', 'froze', 'phone', 'ringing', 'opened', 'boom', 'bad', 'claws', 'teeth', 'ear', "didn't", 'tail', 'ding', 'itself', 'lessons', 'me'})
story.STATIC = mstatic
_c0 = story.cine
def _cine(img, dep, cam, o):
    o.setdefault('dof', 0.); o.setdefault('ao', .5)
    if cam and abs(cam['eye'][0]) < 12 and cam['eye'][2] < 40 and cam['tgt'][2] < cam['eye'][2]: o['decals'] = [tower_sign()] + list(o.get('decals', ()))
    return _c0(img, dep, cam, o)
story.cine = _cine
def off(phr, n=0, T_=0., u=0.): return at(phr, n) - (T_ - u)
def flat_run(T_, seed=0, amp=.4): w = T_ * 24 + seed; return {'l': (-2.5 + amp * math.sin(w), .5), 'r': (-2.6 - amp * math.sin(w), .5)}
CONE = {'r': (-1.35, -.12), 'l': (0., .05)}
TIP = lambda w: {'l': (-1.25 + .1 * math.sin(w), .22), 'r': (-1.25 - .1 * math.sin(w), .22)}      # tiptoe hands
def tremble(T_, i=0, a=.012): return a * math.sin(T_ * 50 + i * 1.7)

# ------------------------------------------------------------------ the picture the video opens AND closes on
CAST0 = [(-1.95, 1.7, .35, 'c1', 'shock', 'run'), (-1.02, 3.7, .1, 'post', 'shock', 'mouth'), (1.78, 3.2, -.3, 'c4', 'worried', 'run2'), (-.75, .9, .1, 'gran', 'shock', 'up'), (.75, 1.1, .0, 'c9', 'worried', 'mouth')]
UP0 = 1.22
HB = (-.1, 0, -4.4)
def tableau(b, tq, k=1., up=UP0, wk=0.):
    """tq: seconds from the loop point.  k 0..1: walking -> frozen.  up: the beast"""
    for i, (x, z, yw, lk, ex, ps) in enumerate(CAST0):
        w = wk * 7 + i; fz = k >= 1; j = tremble(tq, i) * k
        arm = {'run': {'l': (-1.5, .3), 'r': (.9, .25)}, 'run2': {'l': (1.0, .3), 'r': (-1.6, .3)}, 'mouth': {'l': (-2.0, -.26), 'r': (-2.0, -.26)}, 'up': {'l': (-2.3, .5), 'r': (-2.3, .5)}}[ps] if fz else TIP(w)
        char(b, (x + j, 0, z), yw if fz else yw * .3, lk, walk={'run': 1.2, 'run2': -1.2}.get(ps, 0.) if fz else w, swing=1.1 if fz else .55, arms=arm, expr=ex if fz else 'happy', head=(-x * .1 * fz, -.05, 0), jump=0. if fz else .05 * abs(math.sin(w)))
    r = rico(b, (2.25 + tremble(tq, 9) * k, 0, -.6), -.25, expr='shock' if k >= 1 else 'happy', arms={'l': (-2.0, -.2), 'r': (-2.0, -.2)} if k >= 1 else TIP(wk * 7 + 3), walk=0. if k >= 1 else wk * 7 + 3, swing=.5)
    jk = jake(b, (.42, 0, 3.55), .0, expr='smile', arms=CONE, head=(.05 * math.sin(tq * 2.), .02, 0), blink=0.); icecream(b, hand(jk, 'r', (0, .06, .05)))
    if up > .02:
        beast(b, HB, tq, up, yaw=.10 * math.sin(tq * 1.7), pitch=.16, jaw=.28 + .05 * math.sin(tq * 3), ears=((.25 * math.sin(tq * 6), .32), (-.25 * math.sin(tq * 6 + 1), .32)), paw_x=2.75, paw_z=2.3)
        tail(b, [(-2.6, .3, -6.), (-4.4, .8, -2.6), (-4.0, 1.0, .4), (-2.7, 3.1 * min(up, 1.1) + .4, -.9)], 1. * clamp(up * 2), tq, swing=.35 * math.sin(tq * 9) * (1 if tq < 0 else math.exp(-tq * 2)))
    return jk
def cam0(k=0.): return dict(eye=lerp((.35, 2.2, 10.4), (.25, 2.15, 9.5), k), tgt=(-.02, 2.95, -2.), fov=50)
@shot('s01', 0.)
def s01(T_, u, d):
    b = B(); tableau(b, T_); return dict(dyn=b, cam=cam0(ease(u / d)), env=at_env(DAY, (0, 0, 1.)), tone='pop', title=("DON'T\nMOVE!", -.12, 1.7), shake=(0., .35, 9))
@shot('s02', at('nobody') - .04)
def s02(T_, u, d):                    # one leg up, a bird lands on his head
    b = B(); p = (0, 0, 2.); w = .05 * math.sin(T_ * 7); o = char(b, p, .0, 'leo', expr='shock', walk=1.4, swing=1.5, lean=w * .6, arms={'l': (.0, 1.25 + w * 3), 'r': (.0, 1.25 - w * 3)}, head=(0, -.05, w), eyes=.0); hx = (float(o['head'][0, 3]), float(o['head'][1, 3]), float(o['head'][2, 3])); q = ease(u / .32)
    bird(b, (hx[0] + 1.2 * (1 - q), hx[1] + .47 + 1.1 * (1 - q), hx[2] - .02), T_, 1.15); char(b, (-1.5, 0, .2), .2, 'c0', expr='shock', arms={'l': (-2., -.25), 'r': (-2., -.25)}); char(b, (1.7, 0, -.4), -.2, 'c5', expr='worried', arms={'l': (-1.4, .3), 'r': (.9, .2)}, walk=1.2)
    return dict(dyn=b, cam=dict(eye=(.25, 1.85, 6.1), tgt=(0, 1.62, 2.), fov=46), env=at_env(DAY, p), tone='pop', sweat=(swt(o), T_ - u + .3))
@shot('s03', at('because') - .04)
def s03(T_, u, d):                    # something travels along under the road
    b = B(); q = clamp(u / d); z = -16. + 18.8 * q ** 1.35; hump(b, z, T_, 1.0 + .75 * q, 11); [rubble(b, (sx * 1.1, .9, z + 1.2), (u * 3.1 + sx * .2) % .7, 7, int(u * 3.1 + sx * .2) * 2 + (sx > 0), 3.6 + 2 * q, .9) for sx in (-1, 1)]
    for i, (x, zz, lk) in enumerate(((-2.15, 2.2, 'c2'), (2.2, 1.6, 'c8'), (-2.75, -2.4, 'c7'), (2.75, -3.0, 'c3'))): char(b, (x + tremble(T_, i, .02), 0, zz), (.35 if x < 0 else -.35), lk, expr='shock' if i % 2 else 'worried', arms={'l': (-1.9, -.25), 'r': (-1.9, -.25)} if i < 2 else None, head=(.7 * (1 if x < 0 else -1), 0, 0))
    return dict(dyn=b, cam=dict(eye=(.45, 1.95, 8.6), tgt=(0, 1.15, -3.), fov=52), env=at_env(DAY, (0, 0, -1.)), tone='pop', shake=(T_ - u, d + 9., 7 + 14 * clamp(u / d)))
@shot('s04', at('can hear') - .04)
def s04(T_, u, d):                    # an ear, right behind a man holding one foot in the air
    b = B(); q = ease(u / .3); hp = (.95, 0, .2); hole(b, hp, .46, 3); ear_(b, T((hp[0], -2.7 + 2.75 * q, hp[2])) @ Rm(rotY(-.45 + .4 * math.sin(u * 8))) @ Rm(rotZ(.10)), .98); rubble(b, hp, u, 10, 4, 3.4, .8)
    p = (-.75, 0, 1.75); lift_ = .5 + .5 * math.cos(clamp((u - .55) / .3) * PI) if u > .55 else 1.; o = char(b, (p[0] + tremble(T_), 0, p[2]), .35, 'c10', expr='shock', walk=-1.45, swing=1.35 * lift_ + .05, arms={'l': (-.4, .9), 'r': (-.4, .9)}, head=(.35, 0, 0), eyes=.9)
    return dict(dyn=b, cam=dict(eye=(.15, 1.45, 6.6), tgt=(.12, 1.42, .6), fov=50), env=at_env(DAY, p), tone='pop', decals=rings((p[0], 0, p[2]), u - .82, 3.2, .5), sweat=(swt(o, -1), T_ - u + .15))
# ------------------------------------------------------------------ strong = loud
@shot('s05', at('and here') - .04)
def s05(T_, u, d):
    b = B(); p = (0, 0, 1.2); k = pop(u, .25, .25); o = rico(b, p, .0, expr='smile', arms={'r': (-3.0, .12), 'l': (-3.0, .12)}, head=(0, -.06, 0)); h = (0., hand(o, 'r')[1], hand(o, 'r')[2]); y = h[1] + .1 + .06 * math.sin(T_ * 9); b.add((h[0], y, h[2]), (3.1, .12, .12), '#C9D2D8', mesh=RBOX)
    for sx in (-1, 1):
        for q, r_ in ((1.25, 1.15), (1.5, .9)): b.addM(T((h[0] + sx * q * 1.0, y, h[2])) @ Rm(rotZ(HPI)) @ Sc((r_, .2, r_)), '#2E3448' if r_ > 1 else '#E5283C', mesh=CYL)
    for i, (x, z, lk) in enumerate(((-1.75, -.6, 'c1'), (1.8, -.9, 'c6'), (-1.5, -2.2, 'c3'), (1.5, -2.4, 'c7'))): char(b, (x, 0, z), -x * .15, lk, expr='happy', arms={'l': (-2.6 + .3 * math.sin(T_ * 11 + i), .3), 'r': (-2.6 - .3 * math.sin(T_ * 11 + i), .3)}, jump=.12 * abs(math.sin(T_ * 8 + i)))
    return dict(dyn=b, cam=dict(eye=lerp((-.5, 1.3, 7.0), (-.3, 1.3, 6.4), ease(u / d)), tgt=(.0, 2.25, .6), fov=54), env=at_env(DAY, p), tone='pop', label=('RICO', T_ - u + .1), decals=[tag((0., 3.15, 1.9), 'LOUD 100', YEL, .5, k, hi=135)] if 0 else [])
@shot('s06', at('the louder') - .04)
def s06(T_, u, d):                    # the boot comes down
    b = B(); c = .42; p = (0, 0, 1.); q = clamp((u - c + .16) / .16); L_ = 1.55 * (1 - q ** 2) if u < c else 0.; o = rico(b, p, .12, walk=-1.57 if L_ else 0., swing=L_, expr='angry', arms={'l': (-1.0 - .8 * (1 - q), .5), 'r': (-1.0 - .8 * (1 - q), .5)}, jump=.10 * (L_ > 0)); st = u - c; hit = math.exp(-max(st, 0) * 6) * (st > 0)
    crack(b, (.2, 0, 1.9), 2, eo(st / .15) if st > 0 else 0., 2.4); rubble(b, (.2, 0, 1.8), st, 18, 2, 5., 1.)
    for i, (x, z, lk) in enumerate(((-1.9, -.4, 'c4'), (1.95, -.7, 'c9'), (-1.4, -2.6, 'c2'))): char(b, (x, 0, z), -x * .1, lk, expr='shock', jump=1.1 * math.sin(clamp(st / .5) * PI) if st > 0 else 0, arms=flat_run(T_, i) if st > 0 else None)
    return dict(dyn=b, cam=dict(eye=(.7, .75, 6.6), tgt=(.05, 1.55, .6), fov=54), env=at_env(DAY, p), tone='pop', decals=rings((.2, 0, 1.8), st, 6., .5, (255, 214, 64), 3) + ([word((.1, 3.0, 1.8), 'BOOM!', st, YEL, 1.3, 270, -7)] if st > 0 else []), shake=(T_ - u + c, .5, 26), punch=(T_ - u + c, 1.05, (540, 1200)))
@shot('s07', at('rico cracks') - .04)
def s07(T_, u, d):
    b = B(); st = .33; n = int(u / st); f = (u % st) / st; z = -6.8 + 5.2 * u; w = (u / st) * PI + HPI; o = rico(b, (0, 0, z), 0., walk=w, swing=1.05, expr='happy', arms={'l': (-.9 * math.sin(w), .35), 'r': (.9 * math.sin(w), .35)}); hit = math.exp(-f * 5)
    for i in range(n + 1): zz = -6.8 + 5.2 * i * st + .6; x = .4 if i % 2 else -.4; crack(b, (x, 0, zz), i, min(1., (u - i * st) / .08), 2.1); rubble(b, (x, 0, zz), u - i * st, 9, i, 3.8, .85)
    for i, (x, zz, lk) in enumerate(((-3.0, -1.6, 'c0'), (3.0, -.6, 'c5'), (-3.1, 1.6, 'c8'), (2.9, 2.2, 'c10'))): char(b, (x, .0, zz), (.7 if x < 0 else -.7), lk, expr='shock', jump=.75 * math.sin(f * PI), arms=flat_run(T_, i))
    i = n; return dict(dyn=b, cam=dict(eye=(.6, 2.9, 7.8), tgt=(0, 1.3, -2.4), fov=52), env=at_env(DAY, (0, 0, -1)), tone='pop', decals=rings((.4 if i % 2 else -.4, 0, -6.2 + 5.2 * i * st), f * st, 3.6, .33, (255, 214, 64), 1) + [word(over(o, 1.6), 'BOOM!', f * st + .02, YEL, .75, 190, (-1) ** n * 9)], shake=(T_ - f * st, .3, 14 * hit + 2))
@shot('s08', at('grandma breaks') - .04)
def s08(T_, u, d):
    b = B(); st = .3; n = int(u / st); f = u % st; x = GX - 2.1 + 2.7 * u; w = (u / st) * PI + HPI; char(b, (x, 0.1, GZ + 2.0), HPI * .62, 'gran', walk=w, swing=.9, expr='smile', arms={'l': (-.6, .15), 'r': (-1.2, -.1)}, jump=.05 * abs(math.sin(w)))
    for i in range(4):
        for r_ in range(2):
            wx, wy = GX - 2.4 + i * 1.65, 1.95 + r_ * 2.35; t0 = .1 + st * (i * .9) + r_ * .07; br = u - t0; b.add((wx, wy, GZ + .02), (1.35, 1.7, .1), '#FFFFFF'); b.add((wx, wy, GZ + .06), (1.1, 1.45, .06), '#1D2440' if br > 0 else '#BFE3F7', emis=.0 if br > 0 else .3)
            if br > 0:
                for q in range(5): a = q / 5 * 2 * PI + i; b.addM(T((wx + .46 * math.cos(a), wy + .6 * math.sin(a), GZ + .11)) @ Rm(rotZ(a)) @ Sc((.26, .22, .02)), '#DDF3FF', emis=.35)
                shards(b, (wx, wy, GZ + .15), br, i * 3 + r_)
            else: b.add((wx, wy, GZ + .1), (.07, 1.45, .04), '#FFFFFF')
    return dict(dyn=b, cam=dict(eye=(GX + .4, 2.05, GZ + 9.6), tgt=(GX + .15, 2.35, GZ), fov=52), env=at_env(DAY, (GX, 0, GZ + 1)), tone='pop', decals=rings((x, 0, GZ + 2.), f, 2.8, .3, (255, 214, 64), 1), shake=(T_ - f, .28, 13))
# ------------------------------------------------------------------ Jake: nothing
CATP = (.95, 0, 2.1)
def zz(p, T_, k=1.): return [('tag', ((p[0] + .3 * q, p[1] + .5 + .9 * q, p[2]), tag_img('Z', (190, 225, 255)), .2 + .16 * q, k * min(1, q * 5) * min(1, (1 - q) * 4), 20, 84)) for q in [((T_ * .55 + i / 3) % 1.) for i in range(3)]]
STP = WT.MK['stomp'][0]
@shot('s09', at('me', 0) - .06)
def s09(T_, u, d):
    b = B(); p = (-.1, 0, 1.); o = jake(b, p, .0, expr='smile', arms={'r': (-1.9, -.32), 'l': (-.1, .1)}, head=(.05 * math.sin(T_ * 3), -.03, 0), blink=blink(T_, 3)); return dict(dyn=b, cam=cam_on(p, 0., 'medium', side=10), env=at_env(DAY, p), tone='pop', label=('JAKE', at('me', 0)))
@shot('s10', STP + .02)
def s10(T_, u, d):                    # the biggest stomp of his life. nothing.
    b = B(); c = .62; q = clamp(u / c); h = 2.1 * 4 * q * (1 - q) * .55; st = u - c; o = jake(b, (-.6, 0, 1.6), .1, expr='angry' if st < .25 else 'smile', jump=h, walk=0, arms={'l': (-2.7, .3), 'r': (-2.7, .3)} if st < 0 else {'l': (-.6 * max(0, 1 - st * 4), .25 + .5 * max(0, 1 - st * 3)), 'r': (-.6 * max(0, 1 - st * 4), .25 + .5 * max(0, 1 - st * 3))}, lean=.0, head=(-.45 * ease((st - .3) / .2), 0, 0)); cat(b, CATP, -.35, T_, 1.)
    ex = [tag(over(o, .95), 'LOUD 0', RED, .46, pop(st, .32, .2), hi=140)] if st > .3 else []
    return dict(dyn=b, cam=dict(eye=(.5, 1.75, 7.1), tgt=(.2, 1.55, 1.4), fov=50), env=at_env(DAY, (0, 0, 1.6)), tone='pop', decals=zz((CATP[0] + .3, .5, CATP[2]), T_) + ex)
@shot('s11', at('not one') - .04)
def s11(T_, u, d):                    # tap dancing round a sleeping cat
    b = B(); a = u * 3.6 - .6; p = (math.sin(a) * 1.05, 0, 1.6 + math.cos(a) * .75); w = T_ * 26; o = jake(b, p, a + HPI, walk=w, swing=1.1, expr='happy', arms={'l': (-2.5 + .4 * math.sin(T_ * 15), .5), 'r': (-2.5 - .4 * math.sin(T_ * 15), .5)}, jump=.28 * abs(math.sin(T_ * 13))); cat(b, (0, 0, 1.6), .1, T_, 1.15)
    return dict(dyn=b, cam=dict(eye=(.3, 2.2, 6.3), tgt=(.0, 1.2, 1.5), fov=50), env=at_env(DAY, (0, 0, 1.6)), tone='pop', decals=zz((.3, .5, 1.7), T_))
@shot('s12', at('they call') - .04)
def s12(T_, u, d):
    b = B(); p = (0, 0, 2.2); c = .28; o = jake(b, p, 0., expr='sad' if u > c else 'neutral', head=(0, .12 * (u > c), 0), arms={'l': (0, .04), 'r': (0, .04)})
    if u > c: ears_on(b, o['head'])
    r = rico(b, (.75, 0, .55), -.12, expr='happy', arms={'r': (-1.75 + .5 * ease((u - c) / .2), .25), 'l': (-1.6, -.5)}, head=(.0, .25, 0), mouth=.6)
    for i, (x, z, lk) in enumerate(((-1.25, .8, 'c3'), (-1.95, -.4, 'c1'), (1.95, -.9, 'c6'), (-.7, -1.2, 'c5'))): char(b, (x, 0, z), -x * .2, lk, expr='happy', mouth=.4 + .3 * math.sin(T_ * 20 + i), arms={'r': (-1.5, -.1), 'l': (-.9, -.5)} if i % 2 == 0 else {'l': (-1.0, -.5), 'r': (-1.0, -.5)}, lean=.12 * abs(math.sin(T_ * 9 + i)))
    return dict(dyn=b, cam=dict(eye=(-.25, 1.9, 6.4), tgt=(.0, 1.72, 1.2), fov=48), env=at_env(DAY, p), tone='pop', puffs=[((p[0], 2.1, 2.3), T_ - u + c, .4)], bubbles=[('SQUEAK SQUEAK!', T_ - u + c + .1, T_ - u + d + .2, (.75, 2.55, .7), 'l')])
@shot('s13', at('i scare') - .04)
def s13(T_, u, d):
    b = B(); c = .5; st = u - c; q = clamp(st / .55); m = char(b, (.45, 0, 2.2), -.15, 'post', expr='neutral' if st < 0 else 'shock', arms={'l': (-1.25, -.3), 'r': (-1.25, -.3)} if st < 0 else flat_run(T_), jump=1.8 * eo(q) if st > 0 else 0, walk=T_ * 26 if st > 0 else 0, mouth=.8 * (st > 0)); k = ease((u - .08) / .2); jake(b, (-1.35 + .55 * k, 0, 1.25), .35, expr='happy', arms={'r': (-2.75, .25 + .3 * math.sin(T_ * 15)), 'l': (0, .05)}, mouth=.5)
    for i in range(9):
        a = i * .7; r_ = .25 + 2.2 * max(st, 0); y = 1.05 if st < 0 else 1.2 + (2.6 + .3 * (i % 3)) * st - 3.2 * st * st
        if st >= 0 or i < 2: b.addM(T((.45 + (.75 + math.sin(a)) * r_ * .62 * (st > 0), y, 2.75 + math.cos(a) * r_ * .4 * (st > 0))) @ Rm(rotY(a)) @ Rm(rotX(.9 + max(st, 0) * 6)) @ Sc((.42, .03, .28)), '#FFFFFF' if i % 2 else '#FFE9A8')
    return dict(dyn=b, cam=dict(eye=(.2, 1.9, 7.2), tgt=(-.05, 1.85, 1.6), fov=50), env=at_env(DAY, (0, 0, 1.8)), tone='pop', bubbles=[('HI!', T_ - u + c - .08, T_ - u + d + .2, (-.85, 2.2, 1.3), 'l')], lines=(T_ - u + c, T_ - u + c + .3), shake=(T_ - u + c, .2, 10))
@shot('s14', at('by accident') - .06)
def s14(T_, u, d):                    # she leaves her shoes behind
    b = B(); c = .24; st = u - c; y = 9. * st - 2. * st * st if st > 0 else 0
    b.add((.55, .55, 1.1), (2.6, .14, .7), '#B87A48', mesh=RBOX); b.add((.55, 1.05, .78), (2.6, .55, .1), '#B87A48', mesh=RBOX); [b.add((.55 + sx, .27, 1.1), (.14, .54, .6), '#4A4F5C') for sx in (-1., 1.)]
    char(b, (1.05, -.1 + y, 1.15), -.1, 'gran', sit=1. if st < 0 else 0., expr='smile' if st < 0 else 'shock', arms=None if st < 0 else flat_run(T_), mouth=.8 * (st > 0)); shoes(b, (1.05, .06, 1.75), .0, '#F4F4F0', 1.0) if st > 0 else None
    o = jake(b, (.05, -.1, 1.15), .25 + .5 * (st > .3), sit=1., expr='happy' if st < .3 else 'neutral', arms={'l': (-1.4, -.5), 'r': (-.3, .1)} if st < .3 else {'l': (-.3, .1), 'r': (-.3, .1)}, head=(.2, -.45 * ease((st - .25) / .25), 0))
    return dict(dyn=b, cam=dict(eye=(.3, 1.6, 6.8), tgt=(.4, 1.75, 1.), fov=50), env=at_env(DAY, (.5, 0, 1.2)), tone='pop', puffs=[((1.05, .3, 1.6), T_ - u + c, .7)], lines=(T_ - u + c, T_ - u + c + .25))
@shot('s15', at('every day') - .04)
def s15(T_, u, d):                    # everybody is up the lamp post
    b = B(); lp = (.35, 0, .9); lamp(b, lp, 5.3)
    for i, (lk, y, a) in enumerate((('post', 3.35, .5), ('c7', 2.45, -.7), ('c3', 1.55, .75), ('c10', 3.9, -.4))): s_ = 1 if a > 0 else -1; char(b, (lp[0] + s_ * .42, y - .6, lp[2] + .12), -s_ * HPI * .82, lk, expr='shock', arms={'l': (-1.5, -.25), 'r': (-1.5, -.25)}, walk=1.2, swing=.7, head=(s_ * .75, .12, 0), jump=.02 * math.sin(T_ * 40 + i))
    o = jake(b, (-1.15, 0, 1.9), .45, expr='happy', arms={'l': (-2.75, .25 + .35 * math.sin(T_ * 13)), 'r': (0, .05)}, head=(.1, -.3, 0)); return dict(dyn=b, cam=dict(eye=(-.1, 1.5, 9.4), tgt=(-.05, 2.75, .9), fov=48), env=at_env(DAY, (0, 0, 1.)), tone='pop', bubbles=[('MORNING!', T_ - u + .1, T_ - u + d + .2, over(o, .7), 'l')])
# ------------------------------------------------------------------ last night
@shot('s16', at('then last') - .04)
def s16(T_, u, d):
    b = B(); moon(b, (-26., 34., -95.), 9.); c = off('the bell rang', 0, T_, u) - .1; st = max(0, u - c); sw = .5 * math.sin(st * 8.5) * min(1, st * 6) * math.exp(-st * .3); town_bell(b, sw); b.add((BAX + .75, 2.2, BAZ + .35), (.05, 3.2, .05), '#F4E3C2'); char(b, (BAX + 1.0, .16, BAZ + .9), PI + .6, 'post', expr='shock', arms={'l': (-2.6 + .5 * math.sin(st * 8.5) * (st > 0), -.1), 'r': (-2.4 + .5 * math.sin(st * 8.5) * (st > 0), -.1)}, head=(.5, 0, 0))
    return dict(dyn=b, cam=dict(eye=lerp((BAX + 1.6, 1.5, BAZ + 6.4), (BAX + 1.1, 1.6, BAZ + 5.4), ease(u / d)), tgt=(BAX + .1, 2.75, BAZ), fov=50), env=at_env(NITE2, (BAX, 0, BAZ), NL + [((BAX + 1.4, 3.2, BAZ + 2.4), 6., (.95, .7, .36))]), tone='pop', bloom=.35, decals=[word((BAX + 1.5, 4.3, BAZ + .5), 'DING!', st, YEL, .8, 210, -10)] if st > 0 else [], shake=(T_ - u + c, .4, 8))
BL = WT.MK['bell'][0]
NC = [(-1.9, 3.2, 'c1'), (1.75, 2.6, 'c4'), (-.75, .8, 'c9'), (2.4, -.4, 'c0'), (-2.6, -1.2, 'c7'), (.7, -2.6, 'c3'), (-1.2, -4.0, 'c8'), (2.2, -4.6, 'c5')]
@shot('s17', BL + .02)
def s17(T_, u, d):                    # everyone dances home. freeze.
    b = B(); moon(b, (22., 40., -110.), 8.); c = off('everybody froze') - (T_ - u) + 0 if 0 else at('everybody froze') - (T_ - u) + .05; fz = u > c; tt_ = min(u, c); w = tt_ * 15
    for i, (x, z, lk) in enumerate(NC): sd = 1 if i % 2 else -1; char(b, (x + sd * 1.5 * (tt_ - c) + tremble(T_, i) * fz, 0, z), sd * .9, lk, walk=w + i if not fz else (1.3 if i % 2 else -1.3), swing=1.2, expr='happy' if not fz else 'shock', arms={'l': (-1.8 + .9 * math.sin(w + i), .3), 'r': (-1.8 - .9 * math.sin(w + i), .3)}, jump=.15 * abs(math.sin(w + i)) if not fz else 0, head=(0, 0, 0))
    e = emma(b, (.35, 0, 3.7), -.1, expr='smile' if not fz else 'shock', walk=w * .8 if not fz else 1.2, swing=.9, arms=None if not fz else {'l': (-.5, .5), 'r': (-.5, .5)})
    return dict(dyn=b, cam=dict(eye=(.1, 2.3, 9.2), tgt=(0, 1.5, 0.), fov=52), env=at_env(NITE2, (0, 0, 1.), NL), tone='pop', bloom=.35, shake=(T_ - u + c, .15, 6))
EP = (0, 0, 2.)
@shot('s18', WT.MK['still'][0] + .04)
def s18(T_, u, d):
    b = B(); c = off('phone', 0, T_, u); gl = .5 + .5 * math.sin(T_ * 26); on = u > c - .05; e = emma(b, (tremble(T_) * 1.2, 0, EP[2]), 0., expr='worried' if not on else 'shock', walk=1.1, swing=.7, arms={'l': (-.4, .45), 'r': (-.4, .45)}, eyes=.0, head=(0, .0 if not on else .22, 0)); hp = (.42 + .02 * math.sin(T_ * 90) * on, .86, EP[2] + .22)
    b.add(hp, (.2, .34, .08), '#FF8FB0' if not on else '#FF6F9E', mesh=RBOX, emis=.08 + .3 * gl * on); [char(b, (x, 0, z), 0., lk, expr='shock', arms={'l': (-2., -.25), 'r': (-2., -.25)}, head=(-x * .2, 0, 0)) for x, z, lk in ((-1.6, .1, 'c4'), (1.7, -.3, 'c9'))]
    return dict(dyn=b, cam=dict(eye=lerp((.3, 1.75, 6.0), (.3, 1.6, 5.1), ease(u / d)), tgt=(.08, 1.45, 2.), fov=48), env=at_env(NITE2, EP, NL + [((.2, 2.2, 4.6), 5., (.55, .5, .5))] + ([((.5, .9, 2.9), 2.6, (.35 * gl, .2 * gl, .3 * gl))] if on else [])), tone='pop', bloom=.35, label=('EMMA', T_ - u + .1), sweat=(swt(e), T_ - u + .2), decals=notes(None, (.75, 1.1, 2.4), T_, 4, 1., 1.0, (255, 143, 176), .3, 1.0, k=pop(u, c, .2)) if on else [])
@shot('s19', at('started ringing') - .04)
def s19(T_, u, d):
    b = B(); x = 80.; z = 60.; sh = .035 * math.sin(T_ * 85); r_ = .05 * math.sin(T_ * 60); W2 = 1.5; H2 = W2 * 1180 / 620; cs = [(-W2 / 2, H2 / 2), (W2 / 2, H2 / 2), (W2 / 2, -H2 / 2), (-W2 / 2, -H2 / 2)]; q = [(x + sh + a * math.cos(r_) - c_ * math.sin(r_), 2.2 + a * math.sin(r_) + c_ * math.cos(r_), z) for a, c_ in cs]
    b.add((x, 3, z - 6), (40, 30, .2), '#2A2F66'); b.add((x, -.02, z), (40, .1, 14), '#2A2F66'); b.add((x, 3, z - 5.5), (.1, .1, .1), '#2A2F66')
    cam = dict(eye=(x + .1, 2.2, z + lerp((5.6,), (4.9,), ease(u / d))[0]), tgt=(x, 2.05, z), fov=46); pu = (T_ * 2.2) % 1.
    return dict(dyn=b, cam=cam, env=dict(SUNNY_IN, amb=.7, shc=(x, 0, z)), tone='pop', bloom=.2, decals=[('tag', ((x, 2.2, z - .2), ring_img((255, 143, 176), int(10 * (1 - q_)) or 1), 1.6 + 4.2 * q_, 1., 40, 1700)) for q_ in (pu, (pu + .5) % 1.)] + [('sign', (phone_img(int(T_ * 8) % 2), q))] + notes(None, (x + .7, 2.6, z), T_, 4, 1., 1.0, (255, 214, 64), .34, .9) + notes(None, (x - .7, 2.6, z), T_ + .3, 4, -1., 1.0, (255, 143, 176), .34, .9))
RG = WT.MK['ring'][0]
@shot('s19b', RG + .02)
def s19b(T_, u, d):                    # every head turns
    b = B(); k = ease((u - .06) / .14); e = emma(b, (tremble(T_) * 1.5, 0, 3.0), 0., expr='worried', arms={'l': (-1.9, -.3), 'r': (-1.9, -.3)}, walk=0)
    for i, (x, z, lk) in enumerate(((-1.25, 1.5, 'c1'), (1.3, 1.3, 'c4'), (-1.9, -.4, 'c9'), (1.95, -.6, 'post'), (-.75, -1.3, 'c0'), (.85, -1.5, 'c7'))): yt = math.atan2(-x, 3.0 - z); char(b, (x, 0, z), .9 * (1 if x < 0 else -1) * (1 - k) * -1 + yt * k, lk, expr='shock', arms={'r': (-1.5, .0)} if k > .8 and i % 2 == 0 else {'l': (-2., -.25), 'r': (-2., -.25)})
    return dict(dyn=b, cam=dict(eye=(.1, 2.3, 7.7), tgt=(0, 1.65, .8), fov=50), env=at_env(NITE2, (0, 0, 1.5), NL + [((.2, 2.6, 5.6), 6., (.5, .46, .5))]), tone='pop', bloom=.35, shake=(T_ - u + .25, d, 9))
HN = (0, 0, -3.6)
@shot('s20', at('the whole') - .06)
def s20(T_, u, d):
    b = B(); moon(b, (24., 44., -110.), 8.); up = ease((u - .12) / .5) * 1.25; beast(b, HN, T_, up, pitch=-.25 * (1 - ease((u - .5) / .4)) + .08, jaw=.15 + .65 * ease((u - .45) / .25), ears=((.2 * math.sin(T_ * 9), .3), (-.2 * math.sin(T_ * 9), .3)))
    for i in range(4): rubble(b, (HN[0] + (i - 1.5) * 1.6, 0, HN[2] + 1.2), u - .12 - i * .05, 13, i, 8.5, 1.5)
    emma(b, (-.95 + tremble(T_) * 2, 0, 3.6), PI - .2, expr='shock', arms={'l': (-2.6, .5), 'r': (-2.6, .5)})
    for i, (x, z, lk) in enumerate(((-2.5, 1.6, 'c1'), (2.3, 2.0, 'c4'))): char(b, (x, 0, z), PI + x * .1, lk, expr='shock', arms={'l': (-2.4, .5), 'r': (-2.4, .5)}, jump=.5 * math.sin(clamp((u - .1) / .4) * PI))
    return dict(dyn=b, cam=dict(eye=lerp((.4, 1.5, 9.8), (.3, 1.3, 9.2), ease(u / d)), tgt=(0, 3.1, -3.), fov=54), env=at_env(NITE2, (0, 0, 0.), NL + [((0, 2.2, .8), 9., (.75, .55, .5))]), tone='pop', bloom=.35, shake=(T_ - u + .1, 1.3, 26))
@shot('s21', at('rico ran') - .04)
def s21(T_, u, d):
    b = B(); st = .27; n = int(u / st); f = u % st; z = -9.5 + 6.6 * u; w = u / st * PI + HPI; o = rico(b, (0, 0, z), 0., walk=w, swing=1.25, expr='angry', lean=.14, arms={'l': (-1.3 * math.sin(w) - .4, .2), 'r': (1.3 * math.sin(w) - .4, .2)})
    for i in range(n + 1): zz_ = -9.5 + 6.6 * i * st + .7; crack(b, (.4 if i % 2 else -.4, 0, zz_), i, 1., 2.); rubble(b, (.4 if i % 2 else -.4, 0, zz_), u - i * st, 9, i, 4., .9)
    return dict(dyn=b, cam=dict(eye=(-1.1, .95, 5.0), tgt=(.1, 1.75, -4.), fov=54), env=at_env(NITE2, (0, 0, z), NL + [((0., 2.4, z + 3.4), 6., (.7, .55, .45))]), tone='pop', bloom=.3, decals=rings((.4 if n % 2 else -.4, 0, -8.8 + 6.6 * n * st), f, 3.4, .27, (255, 214, 64), 1), shake=(T_ - f, .25, 16), lines=(T_ - u, T_ - u + d))
@shot('s22', at('boom', 0) - .05)
def s22(T_, u, d):
    b = B(); st = u - .05; rico(b, (0, 0, .8), .1, walk=1.57, swing=.5 * math.exp(-max(st, 0) * 9), expr='angry', arms={'l': (-1.1, .4), 'r': (-1.1, .4)}); crack(b, (-.2, 0, 1.7), 5, 1., 2.6); rubble(b, (-.2, 0, 1.6), st, 18, 7, 5.4, 1.1)
    return dict(dyn=b, cam=dict(eye=(-.7, .6, 5.9), tgt=(.0, 1.5, .5), fov=54), env=at_env(NITE2, (0, 0, 1.), NL + [((0, 2.2, 4.), 6., (.7, .55, .4))]), tone='pop', bloom=.3, decals=rings((-.2, 0, 1.6), st, 6.5, .5, (255, 214, 64), 3) + [word((0, 3.05, 1.4), 'BOOM!', st, YEL, 1.3, 270, 6)], shake=(T_ - st, .45, 26), nocap=True)
@shot('s23', at('boom', 1) - .05)
def s23(T_, u, d):                    # the head whips round
    b = B(); k = ease(u / .16); HM = beast(b, (0, 0, 0), T_, 1., yaw=-.9 * (1 - k), pitch=.05, jaw=.1 + .2 * k, ears=((.7 * (1 - k), .12 + .3 * (1 - k)), (-.7 * (1 - k), .12 + .3 * (1 - k))), paws=False)
    return dict(dyn=b, cam=dict(eye=(.3, 3.0, 10.2), tgt=(0, 3.35, 0.), fov=48), env=at_env(NITE2, (0, 0, 1.), NL + [((0., 4.2, 5.2), 9., (.95, .8, .75))]), tone='pop', bloom=.3, decals=[word((1.7, 2.0, 2.6), 'BOOM!', u - .02, YEL, .9, 215, -9)], shake=(T_ - u, .3, 16), nocap=True)
@shot('s24', at('boom', 2) - .05)
def s24(T_, u, d):                    # he notices what is standing behind him
    b = B(); st = u - .05; k = ease((u - .42) / .2); o = rico(b, (.0, 0, 3.3), .0, walk=1.57 * (st < .3), swing=.45 * math.exp(-max(st, 0) * 8), expr='angry' if k < .5 else 'shock', arms={'l': (-.9 * (1 - k), .3), 'r': (-.9 * (1 - k), .3)}, head=(.0, -.2 * k, 0)); crack(b, (0, 0, 4.1), 6, 1., 2.4); rubble(b, (0, 0, 4.), st, 16, 9, 5., 1.)
    beast(b, (0, 0, -2.4), T_, .7 + .75 * ease(u / .5), pitch=.34, jaw=.15 + .35 * k, ears=((.15 * math.sin(T_ * 12), .3), (-.15 * math.sin(T_ * 12), .3)), paw_x=3.2)
    return dict(dyn=b, cam=dict(eye=(.2, 1.7, 9.8), tgt=(0, 3.35, 0.), fov=54), env=at_env(NITE2, (0, 0, 2.), NL + [((0., 3.6, 5.8), 9., (.85, .68, .62))]), tone='pop', bloom=.3, decals=rings((0, 0, 4.), st, 6.5, .5, (255, 214, 64), 3) + ([word((-1.3, 1.1, 5.), 'BOOM!', st, YEL, .9, 235, 7, .55)] if st < .55 else []), shake=(T_ - st, .45, 26), nocap=True, sweat=((.55, 2.75, 3.6), T_ - u + .5))
FK = WT.MK['flick'][0]
@shot('s25', FK + .1)
def s25(T_, u, d):                    # flick. ting.
    b = B(); moon(b, (-14., 46., -95.), 9.); c = .12; st = u - c; HM = beast(b, (-.6, 0, -2.2), T_, 1., yaw=.25, pitch=.05 - .25 * ease(st / .2), jaw=.2, ears=((0, .3), (0, .3)), lift=(0, 2.2 * math.sin(clamp((u + .02) / .3) * PI) if u < .3 else 0.), paw_x=2.7)
    q = clamp(st / .75); p = (1.4 + 1.8 * q, .4 + 21. * q, 1.2 - 34. * q); s_ = 1.
    if 0 <= st < .75 or st < 0: big(b, p if st >= 0 else (1.4, 0, 1.2), RS, .3 + max(st, 0) * 9, 'rico2', expr='shock', arms=flat_run(T_), lean=max(0, st) * 8)
    sk = pop(st, .75, .1) * clamp((1.25 - st) / .3)
    return dict(dyn=b, cam=dict(eye=(.6, 1.7, 10.2), tgt=lerp((.0, 2.6, 0.), (.2, 5.2, -4.), ease((st) / .5)), fov=56), env=at_env(NITE2, (0, 0, 0.), NL + [((0., 3.4, 4.8), 9., (.85, .7, .65))]), tone='pop', bloom=.35, decals=[('star', ((3.2, 21.4, -32.8), 120, sk))] if st > .7 else [], shake=(T_ - st, .35, 20), puffs=[((1.4, 1.6, 1.2), T_ - st, 1.1)], lines=(T_ - st, T_ - st + .3))
# ------------------------------------------------------------------ the quiet one
HS = WT.MK['hush'][0]
@shot('s26', HS + .06)
def s26(T_, u, d):
    b = B(); z = 1.3 + 1.0 * u; w = u * 6.; o = jake(b, (0, 0, z), 0., walk=w, swing=.75, expr='neutral', arms={'l': (.5 * math.sin(w), .06), 'r': (-.5 * math.sin(w), .06)}, head=(0, .02, 0), blink=blink(T_, 1))
    for i, (x, zz_, lk) in enumerate(((-1.45, .9, 'c1'), (1.5, .6, 'c4'), (-2.0, -1.2, 'c9'), (2.0, -1.5, 'post'))): char(b, (x + tremble(T_, i), 0, zz_), -x * .3, lk, expr='shock', arms={'l': (-2., -.25), 'r': (-2., -.25)}, head=(0, 0, 0), eyes=(-1 if x > 0 else 1) * .8)
    return dict(dyn=b, cam=dict(eye=(.35, 1.35, z + 4.9), tgt=(.05, 1.4, z), fov=48), env=at_env(NITE2, (0, 0, z), NL + [((.8, 2.6, z + 3.), 6., (.7, .66, .72))]), tone='pop', bloom=.35)
@shot('s27', at('past its claws') - .05)
def s27(T_, u, d):                    # between the claws
    b = B(); w = u * 8.; x = -1.9 + 2.1 * u; tap = .10 * abs(math.sin(T_ * 5)); beast(b, (0, 0, -3.4), T_, 1.45, pitch=.16, jaw=.2, ears=((.2 * math.sin(T_ * 5), .3), (-.2 * math.sin(T_ * 5), .3)), paws=False); [paw(b, (sx * 1.45 + .05, tap * (sx > 0), .9), -sx * .12, frm=(sx * 1.75, 3.2, -3.3), s=1.35) for sx in (-1, 1)]; o = jake(b, (x, 0, 3.15), HPI * .85, walk=w, swing=.6, expr='worried', arms=TIP(w), head=(-.25, -.2, 0))
    return dict(dyn=b, cam=dict(eye=(.1, 1.3, 9.2), tgt=(.0, 2.35, .6), fov=52), env=at_env(NITE2, (0, 0, 2.4), NL + [((0, 2.8, 5.6), 7., (.8, .74, .8))]), tone='pop', bloom=.35)
@shot('s28', at('past its teeth') - .05)
def s28(T_, u, d):                    # past an open mouth
    b = B(); w = u * 8.; x = -1.5 + 1.9 * u; HM = beast(b, (0, 0, -.6), T_, 1.08, pitch=.02, jaw=.66 + .05 * math.sin(T_ * 3), ears=((.2 * math.sin(T_ * 5), .4), (-.2 * math.sin(T_ * 5), .4)), paws=False, breath=.4); o = jake(b, (x, 0, 2.6), HPI * .8, walk=w, swing=.6, expr='worried', arms=TIP(w), head=(-.55, -.1, 0), eyes=-.6)
    dr = (T_ * .9) % 1.; b.add((-1.05, 1.9 - 1.8 * dr, 1.3), (.13, .3, .13), '#BFE9F7', mesh=SPH, emis=.3)
    return dict(dyn=b, cam=dict(eye=(.15, 1.5, 8.2), tgt=(0, 2.25, 0.), fov=50), env=at_env(NITE2, (0, 0, 1.6), NL + [((0, 2.6, 5.), 7., (.85, .74, .78))]), tone='pop', bloom=.35)
@shot('s29', at('right up') - .05)
def s29(T_, u, d):                    # shhh
    b = B(); k = ease((u - .75) / .25); M = T((1.15, .15, .1)) @ Rm(rotY(-.35 + .06 * math.sin(T_ * 7))) @ Rm(rotZ(.04 * math.sin(T_ * 5))); ear_(b, M, 1.32); b.add((1.5, .1, -1.5), (4.2, 1.6, 2.6), ASP, mesh=RBOX); b.add((1.5, .95, -1.5), (4.3, .3, 2.7), ROAD, mesh=RBOX); b.add((1.5, 1.12, -1.4), (.3, .03, .8), YL); hole(b, (1.4, 0, -.9), 1.0, 2)
    p = (-1.05 + .35 * ease(u / .6), 0, 1.75); jake(b, p, .62 * (1 - k) + .08, expr='smile' if k > .5 else 'neutral', arms={'r': (-2.05, -.38), 'l': (0, .05)} if k > .3 else TIP(0.), head=(0, 0, .08 * k), lean=.0, walk=u * 7 if u < .6 else 0, swing=.5)
    return dict(dyn=b, cam=dict(eye=(-.1, 1.75, 7.2), tgt=(.12, 1.78, .8), fov=48), env=at_env(NITE2, (0, 0, 1.2), NL + [((-.4, 2.8, 5.), 7., (.85, .78, .8))]), tone='pop', bloom=.35, bubbles=[('SHHH!', T_ - u + .85, T_ - u + d + .2, (p[0], 2.3, 1.75), 'l')])
@shot('s30', at("it didn't") - .05)
def s30(T_, u, d):                    # dancing on its head
    b = B(); yw = .28 * math.sin(T_ * 2.6); HM = beast(b, (0, 0, 0), T_, .62, yaw=yw, pitch=.0, jaw=.12, ears=((.5 * math.sin(T_ * 7), .55), (-.5 * math.sin(T_ * 7), .55)), paws=False, lamp=False); q = HM @ np.array([0, 1.38, .5, 1.], np.float32); w = T_ * 14
    o = jake(b, (float(q[0]), float(q[1]), float(q[2])), yw + .5 * math.sin(T_ * 7), expr='happy', walk=w, swing=.9, arms={'l': (-2.4 + .7 * math.sin(w), .5), 'r': (-2.4 - .7 * math.sin(w), .5)}, jump=.22 * abs(math.sin(w)), head=(0, 0, .2 * math.sin(w * .5)), mouth=.5)
    return dict(dyn=b, cam=dict(eye=(.3, 2.3, 9.6), tgt=(0, 2.55, 0.), fov=48), env=at_env(NITE2, (0, 0, 1.), NL + [((0, 4.4, 5.), 9., (.9, .82, .85))]), tone='pop', bloom=.35)
# ------------------------------------------------------------------ belling it
@shot('s31', at('so i grabbed') - .04)
def s31(T_, u, d):
    b = B(); k = ease((u - .1) / .22); y = 2.95 - 1.55 * k; bell3(b, (BAX + .1, y, BAZ + 1.25 * k), 1., .05 * math.sin(T_ * 18)); o = jake(b, (BAX + .1, .16, BAZ + .45 + .95 * k - .55), .0, expr='angry' if u < .5 else 'happy', arms={'l': (-1.35, .32), 'r': (-1.35, .32)}, lean=-.08 * k, head=(0, -.05, 0))
    return dict(dyn=b, cam=dict(eye=(BAX + .75, 1.75, BAZ + 6.6), tgt=(BAX + .1, 1.75, BAZ), fov=48), env=at_env(NITE2, (BAX, 0, BAZ + 1.), NL + [((BAX + .9, 3., BAZ + 4.4), 7., (.55, .47, .36))]), tone='pop', bloom=.3, decals=[('glow', ((BAX + .5, y - .45, BAZ + 1.25 * k + .6), .5, (255, 240, 190), .5))], shake=(T_ - u + .1, .25, 10))
@shot('s32', at('and tied') - .04)
def s32(T_, u, d):
    b = B(); c = off('tail', 0, T_, u); k = pop(u, c - .02, .2); wag = .10 * math.sin(T_ * 3); tail(b, [(3.4, .2, -4.2), (2.4, .4, -1.6), (.1, .7, -.6), (.45 + wag, 2.75, .9)], 1.15 * (.0 if u < .12 else 1. if u < c else .9 + .1 * k), T_, w0=1.25, w1=.5, swing=.12 * math.sin(T_ * 9)); o = jake(b, (-.95, 0, 1.45), HPI * .62, expr='happy' if u > c else 'neutral', arms={'l': (-1.75 + (.25 * math.sin(T_ * 22) if u < c else -.9), -.1), 'r': (-1.7 - (.25 * math.sin(T_ * 22) if u < c else .9), -.1)}, head=(0, -.05, 0), jump=.25 * math.sin(clamp((u - c) / .3) * PI) if u > c else 0)
    beast(b, (2.4, 0, -6.4), T_, .8, yaw=PI - .5, jaw=.1, ears=((.3 * math.sin(T_ * 6), .35), (-.3 * math.sin(T_ * 6), .35)), paws=False)
    return dict(dyn=b, cam=dict(eye=(-.1, 1.65, 7.6), tgt=(.02, 1.95, .4), fov=50), env=at_env(NITE2, (0, 0, .8), NL + [((-.2, 3., 4.4), 7., (.95, .82, .72))]), tone='pop', bloom=.4, puffs=[((.45, 2.1, 1.2), T_ - u + c, .6)], punch=(T_ - u + c, 1.08, (560, 900)))
@shot('s33', at('now every') - .04)
def s33(T_, u, d):
    b = B(); c = off('moves', 0, T_, u); k = ease((u - c) / .22); HM = beast(b, (-.75, 0, -2.6), T_, 1.12, yaw=-.25 + .5 * k, pitch=.05, jaw=.12, ears=((.2 * math.sin(T_ * 5), .35), (-.2 * math.sin(T_ * 5), .35)), paw_x=2.6); tail(b, [(1.6, .2, -4.6), (4.6, .6, -2.2), (2.3, .8, 1.0), (1.95 - .35 * k, 3.4, .6)], 1.1, T_, swing=.7 * k)
    return dict(dyn=b, cam=dict(eye=(.3, 1.9, 9.9), tgt=(.1, 2.95, -1.), fov=52), env=at_env(NITE2, (0, 0, 0.), NL + [((0., 3.6, 5.), 9., (.9, .76, .7))]), tone='pop', bloom=.35)
@shot('s34', at('ding') - .05)
def s34(T_, u, d):
    b = B(); st = u - .05; k = pop(st, .06, .16); j = 1.1 * math.sin(clamp((st - .08) / .42) * PI); HM = beast(b, (-.75, 0, -2.6), T_, 1.12 + .16 * max(0, j), yaw=.25 - .05 * k, pitch=-.12 * k, jaw=.12 + .75 * k, ears=((0, .35 - .33 * k), (0, .35 - .33 * k)), lift=(1.6 * max(0, j), 1.6 * max(0, j)), paw_x=2.6); tail(b, [(1.6, .2, -4.6), (4.6, .6, -2.2), (2.3, .8, 1.0), (1.6 + .5 * math.sin(st * 13) * math.exp(-st * 1.5), 3.4, .6)], 1.1, T_, swing=.8 * math.cos(st * 13) * math.exp(-st))
    return dict(dyn=b, cam=dict(eye=(.3, 1.9, 9.6), tgt=(.1, 3.0, -1.), fov=52), env=at_env(NITE2, (0, 0, 0.), NL + [((0., 3.6, 5.), 9., (.95, .8, .7))]), tone='pop', bloom=.35, decals=[word((.9, 5.0, 1.2), 'DING!', st, YEL, 1.2, 270, -8)], shake=(T_ - st, .5, 16), nocap=True, lines=(T_ - st + .06, T_ - st + .4))
@shot('s35', at('it scares') - .04)
def s35(T_, u, d):                    # it runs away from its own tail
    b = B(); moon(b, (20., 42., -110.), 8.); z = -2.0 - 13. * (u / d) ** 1.15; bo = abs(math.sin(u * 13)); hump(b, z + 3.4, T_, 1.25); beast(b, (.5 * math.sin(u * 6), 0, z), T_, .72 + .25 * bo, yaw=PI + .3 * math.sin(u * 9), pitch=.2, jaw=.5, ears=((0, 1.0 - .4 * bo), (0, 1.0 - .4 * bo)), paws=False, hole_=False); tail(b, [(0, .3, z + 1.8), (.2, 1.6, z + 3.2), (.9 * math.sin(u * 12), 1.0, z + 4.4), (1.1 * math.sin(u * 12), 2.0 + .7 * bo, z + 5.6)], 1.1, T_, swing=.9 * math.sin(u * 26)); [rubble(b, (0, .3, z + 3.6 + i), (u * 2.6 + i * .3) % .8, 8, int(u * 2.6 + i * .3) + i * 7, 4., 1.) for i in range(2)]
    o = jake(b, (-.75, 0, 4.4), PI - .15, expr='happy', arms={'r': (-2.8, .25 + .35 * math.sin(T_ * 13)), 'l': (0, .05)}); emma(b, (.55, 0, 4.5), PI + .1, expr='happy', arms={'l': (-2.7 + .3 * math.sin(T_ * 14), .3), 'r': (-2.7 - .3 * math.sin(T_ * 14), .3)}, jump=.25 * abs(math.sin(T_ * 9)))
    for i, (x, zz_, lk) in enumerate(((-2.6, 1.9, 'c1'), (2.6, 2.2, 'c4'), (-3.0, -.9, 'c9'), (3.0, -1.2, 'c7'))): char(b, (x, 0, zz_), PI - x * .1, lk, expr='happy', arms={'l': (-2.6 + .3 * math.sin(T_ * 12 + i), .3), 'r': (-2.6 - .3 * math.sin(T_ * 12 + i), .3)}, jump=.2 * abs(math.sin(T_ * 9 + i)))
    n = int(u / .24); f = u - n * .24; tp = (1.2 * (1 if n % 2 else -1), 3.6, z + 5.6); return dict(dyn=b, cam=dict(eye=(.1, 2.7, 10.2), tgt=(0, 1.9, -4.), fov=50), env=at_env(NITE2, (0, 0, 1.), NL + [((0, 3., 7.), 7., (.6, .55, .55)), ((0, 3.4, z + 6.), 9., (.8, .7, .5))]), tone='pop', bloom=.35, decals=[word(tp, 'DING!', f, YEL, .8, 180, (-1) ** n * 10, .24)], shake=(T_ - u, d + .4, 9))
# ------------------------------------------------------------------ walking lessons
def plaster(b, o, s=RS):
    M = o['head']; b.addM(M @ T((0, .36, .0)) @ Sc((.52, .12, .52)), '#FFFFFF', mesh=CYL); b.addM(M @ T((.13, .16, .235)) @ Rm(rotZ(.6)) @ Sc((.2, .06, .03)), '#F2C9A0', mesh=RBOX); b.addM(M @ T((.13, .16, .236)) @ Rm(rotZ(-.6)) @ Sc((.2, .06, .03)), '#F2C9A0', mesh=RBOX)
@shot('s36', at('and rico') - .04)
def s36(T_, u, d):
    b = B(); w = u * 6.; o = big(b, (0, 0, .6 + .5 * u), RS, .15, 'ricos', walk=w, swing=.45, expr='worried', arms=TIP(w), jump=.1, head=(.06 * math.sin(T_ * 4), .1, 0)); plaster(b, o)
    return dict(dyn=b, cam=dict(eye=(.45, 1.7, 6.9), tgt=(.03, 1.7, .6), fov=50), env=at_env(MORN, (0, 0, 1.)), tone='pop', sweat=((.6, 2.85, 1.0), T_ - u + .1))
def board_(b, x, z, y=3.45): [b.add((x + sx, y / 2, z), (.14, y, .14), '#8D97A8') for sx in (-1.55, 1.55)]; b.add((x, y, z), (3.4, 2.55, .1), '#FFFFFF', mesh=RBOX)
@shot('s37', at("he's taking") - .04)
def s37(T_, u, d):
    b = B(); board_(b, .15, -1.6); w = T_ * 6.; b.add((-1.6, .25, .5), (.95, .5, .8), '#B87A48', mesh=RBOX); j = jake(b, (-1.6, .5, .5), .45, expr='happy', arms={'l': (-1.75 + .1 * math.sin(T_ * 6), .5), 'r': (0, .1)}, head=(.1, 0, 0)); h = hand(j, 'l'); beam(b, h, (h[0] + .55, h[1] + .75, h[2] - .5), .05, '#8A5A30', emis=0.)
    xs = 2.75 - 1.0 * u; o = big(b, (xs - .9, 0, 1.35), RS, -HPI * .72, 'ricos', walk=w, swing=.45, expr='worried', arms=TIP(w), jump=.08); plaster(b, o)
    for i, lk in enumerate(('gran', 'post')): char(b, (xs + .9 + i * 1.1, .06 * abs(math.sin(w + i)), 1.5), -HPI * .8, lk, walk=w + i + 1, swing=.5, expr='happy', arms=TIP(w + i))
    return dict(dyn=b, cam=dict(eye=(.2, 2.0, 9.4), tgt=(.08, 2.45, 0.), fov=50), env=at_env(MORN, (0, 0, 1.)), tone='pop', decals=[wall_img(lesson_img(), .15, 3.45, 3.2, -1.53)])
@shot('s38', at('from me') - .04)
def s38(T_, u, d):
    b = B(); p = (0, 0, 1.4); k = ease((u - .05) / .12); o = jake(b, p, 0., expr='happy', arms={'r': (-1.8, -.32 * k), 'l': (-.75, .7)}, head=(0, -.08, .06 * math.sin(T_ * 6)), jump=.10 * math.sin(clamp(u / .25) * PI)); board_(b, .05, -3.2, 3.0)
    return dict(dyn=b, cam=cam_on(p, 0., 'medium', side=-9, dist=3.3), env=at_env(MORN, p), tone='pop', punch=(T_ - u + .08, 1.07, (540, 760)), decals=[wall_img(lesson_img(), .05, 3.0, 3.2, -3.13)])
LP = WT.CUT
@shot('s39', at("and that's") - .04)
def s39(T_, u, d):                    # ends exactly on frame 0
    b = B(); tq = T_ - LP; c = -.62; fz = 1. if tq > c else 0.; up = UP0 * ease((tq + .62) / .52); tableau(b, tq, fz, up, wk=u)
    if tq > c: [rubble(b, (HB[0] + (i - 1) * 1.8, 0, HB[2] + 1.), tq - c, 10, i + 20, 7., 1.3) for i in range(3)]
    dg = [word((-2.0, 3.55, 1.0), 'DING!', tq - c + .05, YEL, .85, 200, 8, .5)] if tq > c - .05 else []
    return dict(dyn=b, cam=cam0(0.), env=at_env(DAY, (0, 0, 1.)), tone='pop', decals=[('sub', (u - .05, d - .72))] + dg, shake=(LP + c, .6, 12))
finish(WT.CUT)
if __name__ == '__main__': run(sys.argv[1], sys.argv[2:])
