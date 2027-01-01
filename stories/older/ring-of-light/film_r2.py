"""The Ring of Light Part 2: Revenge.  python3 film_r2.py lint | sheet | still s05:1.0 | render s01,s02"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from story import *
import story
from props_ring import *
import words_r2 as WT
from words_r2 import *
init(WT, hl={'nothing', 'revenge', 'dragon', 'lion', 'preston', 'wrong', 'one', 'two', 'three', 'four', 'glow', 'amulet', 'dex', 'torn', 'scroll',
             'sun-stone', 'fake', 'trial', 'crack', 'kitten', 'sneezed', 'zero', 'twist', 'never', 'rigged', 'red', 'eye', 'chose', 'save', 'sunset', 'blaze', 'laughed'})
story.STATIC = sets_ring
_fx0 = story.apply_fx
def _fx(fr, kind): return _fx0((fr.astype(np.float32) * .8).astype(np.uint8) if kind == 'blue' else fr, kind)
story.apply_fx = _fx

KS = [key(w[0]) for w in N]
def _hit(phrase, n):
    ws = [key(w) for w in phrase.split()]; hits = [i for i in range(len(KS)) if KS[i:i + len(ws)] == ws]; return hits[n], len(ws)
def at(phrase, n=0): i, _ = _hit(phrase, n); return g(N[i][1])
def at_end(phrase, n=0): i, L = _hit(phrase, n); return g(N[i + L - 1][2])

# ---------------------------------------------------------------- lighting
DAY = dict(SUNNY, shc=Q, amb=.8)
MORN = dict(SUNNY, L=(.55, .6, .55), sun=(1.15, 1.0, .82), shc=Q, amb=.8)
STREET_AM = dict(SUNNY, L=(.55, .6, .55), sun=(1.15, 1.0, .82), shc=(-4, 0, -14), amb=.8)
SUNSET = dict(DUSK, L=(-.55, .32, -.75), sun=(1.35, .8, .46), amb=.66, sky=(.66, .52, .5), gnd=(.32, .25, .22), fog=(.72, .46, .36), fogd=190.,
              top=(.2, .17, .4), mid=(.85, .5, .42), hor=(1.0, .68, .33), sp=(.3, .5), sc=(1., .62, .3), shc=Q, spec=.3, shs=.8)
LAMPS_SQ = [qp(-6.5, 0, 14.5), qp(6.5, 0, 14.5), qp(-6.5, 0, -8), qp(6.5, 0, -8)]
def lamp_heads(b, col=(1., .8, .5)):
    L = []
    for p in LAMPS_SQ:
        b.add((p[0], 4.15, p[2]), (.32, .26, .32), col, emis=1., fog=.3); L.append(((p[0], 4.0, p[2]), 9., (1.9 * col[0], 1.9 * col[1], 1.9 * col[2])))
    return L
def night_sq(b, extra=()):
    return dict(NIGHT_EXT, shc=Q, amb=.5, lights=lamp_heads(b) + list(extra))
def sunset_env(b, extra=()):
    L = []
    for p in LAMPS_SQ[:2]: b.add((p[0], 4.15, p[2]), (.32, .26, .32), (1., .82, .55), emis=1., fog=.3); L.append(((p[0], 4.0, p[2]), 7., (1.2, .9, .6)))
    return dict(SUNSET, lights=L + list(extra))

# ---------------------------------------------------------------- places (world points)
JD = qp(0, DAIS_H, .4)          # Jake on the dais (trial), faces +z
PT = qp(0, 0, 12.5)             # Preston on the carpet (trial), faces -z
MV = qp(VIP[0] + .2, VIP_H, VIP[2] - .3)    # mayor in the VIP box
KP = qp(4.9, 0, 5.4)       # Keeper on the dais edge
def yaw_to(p, q): return to_yaw(p, q)
STAND_W = stand_spots(-1, n=7, seed=1); STAND_E = stand_spots(1, n=7, seed=2)
ROPE_W = floor_spots(9, -7.2, -2.4, 5.5, 17., seed=3, avoid=((VIP[0], VIP[2], 2.2), (NOTICE[0], NOTICE[2], 1.2)))
ROPE_E = floor_spots(10, 2.4, 7.2, 5.5, 17., seed=4)
SOUTH = floor_spots(14, -6, 6, 17.5, 23., seed=5)
def stands_crowd(b, T_, cam, react='happy', laugh=0., jump=0., look=None, rows=None):
    lk = look or qp(0, 1.5, 4)
    crowd(b, STAND_W, T_, lk, react, laugh, jump, seed=1, cam=cam, sit=1.)
    crowd(b, STAND_E, T_, lk, react, laugh, jump, seed=2, cam=cam, sit=1.)
def rope_crowd(b, T_, cam, react='happy', laugh=0., jump=0., look=None, south=True):
    lk = look or qp(0, 1.5, 4)
    crowd(b, ROPE_W, T_, lk, react, laugh, jump, seed=3, cam=cam); crowd(b, ROPE_E, T_, lk, react, laugh, jump, seed=4, cam=cam)
    if south: crowd(b, SOUTH, T_, lk, react, laugh, jump, seed=5, cam=cam)

def lion_trial(b, T_, z=8.5, s=1.2, run=0., roar=0., bow=0., lit=1., sneeze=0.):
    return fire_lion(b, qp(0, 0, z), math.pi, T_, s=s, run=run, roar=roar, bow=bow, lit=lit, sneeze=sneeze)
def keeper(b, p, yaw, T_, raise_=0., staff=True, **kw):
    arms = kw.pop('arms', {'r': (-.4 - 2.3 * raise_, .1)}); o = char(b, p, yaw, 'keeper', arms=arms, head=kw.pop('head', bob(T_, 2)), blink=blink(T_, 4), **kw)
    if staff:
        hp = pt(o['r']); b.add((hp[0], hp[1] + .35, hp[2]), (.08, 2.3, .08), '#6E4426', mesh=CYL); b.add((hp[0], hp[1] + 1.55, hp[2]), (.26, .26, .26), '#7FB8E8', mesh=SPH, emis=.35 + .4 * raise_)
    return o
def fireball(b, o, side, k=1., t=0.):
    if k <= 0: return
    hp = pt(o[side]); s = .32 * k * (1 + .1 * math.sin(t * 20))
    b.add((hp[0], hp[1] + .25, hp[2]), (s, s * 1.3, s), '#FF8A1E', mesh=SPH, emis=.8); b.add((hp[0], hp[1] + .32, hp[2]), (s * .5, s * .8, s * .5), '#FFE08A', mesh=SPH, emis=1.)
def dragon_trial(b, T_, jaw=0., lit=1., head_drop=0.):
    return dragon(b, qp(0, 0, -1.5), 0., T_, rise=1., jaw=jaw, lit=lit, neck_h=9.5, head_fwd=1.8, head_drop=head_drop)
SKY_MID = qp(0, 0, 0)

# =============================================================== 0. cold open on the dragon (sunset)
def dragon_open(b, T_, jaw):
    return dragon(b, qp(0, 0, 0), 0., T_, rise=1., jaw=jaw, neck_h=12., head_fwd=5.)
@shot('s01', 0.)
def s01(T_, u, d):
    b = B(); stones(b, T_, '#FFE08A', .7); jaw = .5 + .4 * math.sin(T_ * 2.2)
    h = dragon_open(b, T_, jaw); tp = h['top']
    char(b, tp, .25, 'me', expr='smile', arms={'l': (-2.5 + .2 * math.sin(T_ * 3), .45)}, head=bob(T_), mouth=talk(T_, wt('last'), we('nothing')) * .7, blink=blink(T_))
    sparks(b, (tp[0], tp[1] - 2, tp[2]), T_, '#FFE08A', 18, 2.5, 5., 1, .1)
    cam = dict(eye=lerp((tp[0] + 2.7, tp[1] + .6, tp[2] + 5.9), (tp[0] + 2.4, tp[1] + .6, tp[2] + 5.3), ease(u / d)), tgt=(tp[0] + .25, tp[1] + .95, tp[2] + .9), fov=54)
    return dict(dyn=b, cam=cam, env=sunset_env(b, [((tp[0], tp[1] + 1, tp[2] + 3), 8., (.9, .8, .6))]), tone='eve', bloom=.22, dof=.15,
                title=('THE RING\nOF LIGHT:\nPART 2', .1, 2.6, 330))
@shot('s02', at('you told me') - .05)
def s02(T_, u, d):
    b = B(); stones(b, T_, '#FFE08A', .7); h = dragon_open(b, T_, .3 + .5 * ease((T_ - wt('revenge')) / .3)); tp = h['top']
    char(b, tp, .25, 'me', expr='smile', arms={'l': (-2.5, .45)}, blink=blink(T_))
    cam = dict(eye=lerp(qp(3.2, 1.4, 17.5), qp(3.0, 1.3, 16.8), ease(u / d)), tgt=(tp[0], tp[1] - 2.0, tp[2]), fov=62)
    crowd(b, SOUTH + ROPE_E, T_, (tp[0], tp[1] + 6, tp[2]), react=['shock', 'happy', 'shock', 'worried'], cam=cam, seed=6)
    return dict(dyn=b, cam=cam, env=sunset_env(b), tone='eve', bloom=.22, shake=(wt('revenge') + .1, .5, 8))
@shot('s03', at('so i did') - .1)
def s03(T_, u, d):
    b = B(); stones(b, T_, '#FFE08A', .7); h = dragon_open(b, T_, .2); tp = h['top']
    char(b, tp, .25, 'me', expr='smile', head=(0, -.05, 0), arms={'l': (-.3, .15), 'r': (-.3, .15)}, mouth=talk(T_, wt('so'), we('did')) * .7, blink=0.)
    cam = cam_on(tp, .25, 'medium', side=-12, lift=.25); cam['eye'] = lerp(cam['eye'], lerp(cam['eye'], cam['tgt'], .18), eo(u / d))
    return dict(dyn=b, cam=cam, env=sunset_env(b, [((tp[0], tp[1] + 1, tp[2] + 3), 8., (.9, .8, .6))]), tone='eve', bloom=.2)

# =============================================================== 1. recap (bright day, quick cuts)
@shot('s04', at('quick recap') - .05)
def s04(T_, u, d):
    b = B(); stones(b, T_); j = qp(0, DAIS_H, 1.)
    char(b, j, 0., 'me', expr='worried', head=(0, .1, 0), blink=blink(T_), arms={'l': (-.2, .1), 'r': (-.2, .1)})
    cam = cam_on(j, 0., 'full', side=0, lift=.3); cam['eye'] = lerp(cam['eye'], lerp(cam['eye'], cam['tgt'], .15), ease(u / d))
    rope_crowd(b, T_, cam, react='neutral', look=(j[0], 1.5, j[2]))
    return dict(dyn=b, cam=cam, env=DAY, tone='day', flash=T_ - u, label=('PREVIOUSLY...', T_ - u + .05))
@shot('s05', at('everyone laughed') - .05)
def s05(T_, u, d):
    b = B(); stones(b, T_); pp = qp(-2.6, 0, 9.5)
    o = char(b, pp, yaw_to(pp, qp(0, 0, 1)), 'prest', expr='happy', arms={'r': (-1.6, -.1)}, mouth=.5 + .3 * math.sin(T_ * 12), head=(0, -.1 * abs(math.sin(T_ * 9)), 0))
    char(b, qp(-3.6, 0, 10.4), yaw_to(qp(-3.6, 0, 10.4), qp(0, 0, 1)), 'dex', expr='happy', mouth=.5 + .3 * math.cos(T_ * 12))
    cam = dict(eye=qp(-5.5, 1.75, 14.5), tgt=qp(-1.2, 1.4, 6.), fov=52)
    rope_crowd(b, T_, cam, react='happy', laugh=1., look=qp(0, 1.5, 1), south=False); stands_crowd(b, T_, cam, 'happy', 1.)
    return dict(dyn=b, cam=cam, env=DAY, tone='day', shake=(T_ - u + .05, .35, 6))
@shot('s06', at('then a dragon') - .05)
def s06(T_, u, d):
    b = B(); k = ease((T_ - wt('woke')) / .5); c = big_eye(b, k, '#FFB43A', look=.2 * math.sin(T_)); x, y, z = CAVE
    cam = dict(eye=lerp((x + .8, 3.4, z + 6.5), (x + .4, 3.5, z + 4.6), eo(u / d)), tgt=(x, 3.5, z - 6), fov=55)
    env = dict(NIGHT_INT, amb=.75, sun=(.3, .3, .45), lights=[((x, 4.5, z - 2), 10., (1.4 * (.4 + k), .9 * (.4 + k), .4)), ((x - 6, 3, z + 2), 9., (.45, .6, 1.2)), ((x + 6, 3, z + 2), 9., (.6, .45, 1.1))])
    return dict(dyn=b, cam=cam, env=env, tone='ember', bloom=.25, punch=(wt('woke') + .1, 1.08, (540, 900)), shake=(wt('woke'), .5, 8))
@shot('s07', at("and preston's lion") - .05)
def s07(T_, u, d):
    b = B(); stones(b, T_, '#FFF6D0', .8); j = qp(0, DAIS_H, 1.2)
    char(b, j, 0., 'me', expr='shock', blink=blink(T_))
    bw = ease((T_ - wt('bowed')) / .45); fire_lion(b, qp(0, 0, 6.6), math.pi, T_, s=1.0, bow=bw)
    pillar(b, qp(0, 0, -1.5), '#FFF1B0', .6)
    cam = dict(eye=qp(5.6, 2.0, 11.0), tgt=qp(0, 1.3, 4.6), fov=50)
    return dict(dyn=b, cam=cam, env=dict(DAY, sun=(1.25, 1.1, .8)), tone='morning', bloom=.2)

# =============================================================== 2. next morning (town street, then the square)
SX = -6.0
def street_people(b, T_, run=1., cam=None):
    for i, (x, z, lk, ph) in enumerate(((-5.4, -4., 'n1', 0), (-6.6, -2.2, 'n2', 1), (-3.8, -6., 'k4', 2), (-6.2, .5, 'mail', 3), (-2.2, -1.5, 'k6', 4), (5.6, -3., 'bell', 5), (6.1, -8., 'mum2', 6))):
        p = (x + (.0 if i < 5 else 0), .16 if abs(x) > 4.5 else .04, z + T_ * 2.6 * run)
        char(b, p, 0., lk, walk=T_ * 11 * run + ph, swing=1.2, expr='shock', head=(math.pi * .7 if i % 2 else -math.pi * .6, 0, 0), arms={'l': (-2.5, .3), 'r': (-2.5, .3)} if i % 3 == 0 else None)
@shot('s08', at('the next morning') - .05)
def s08(T_, u, d):
    b = B(); jz = -16 + u * .9; j = (SX, .16, jz)
    char(b, j, 0., 'me', walk=u * 6, swing=.7, expr='neutral', head=bob(T_), blink=blink(T_))
    street_people(b, u)
    cam = dict(eye=lerp((-2.2, 2.4, -24.5), (-2.4, 2.3, -23.2), ease(u / d)), tgt=(-4.2, 1.2, -9.), fov=55)
    return dict(dyn=b, cam=cam, env=STREET_AM, tone='morning', label=('NEXT MORNING', T_ - u + .1))
@shot('s09', at('kids hid') - .05)
def s09(T_, u, d):
    b = B(); m = (-7.2, .16, -9.)
    char(b, m, -.6, 'mum2', expr='worried', arms={'l': (-.9, .5), 'r': (-.9, .5)}, blink=blink(T_))
    char(b, (-7.0, .16, -9.75), -.4, 'k5', expr='shock', head=(-.3, 0, 0), eyes=-.6, blink=blink(T_, 2))
    char(b, (-7.75, .16, -9.6), -.5, 'k7', expr='worried', head=(-.2, 0, 0), eyes=-.5)
    char(b, (-8.2, .16, -8.3), -.7, 'dad2', expr='worried'); char(b, (-8.3, .16, -9.1), -.7, 'kid', expr='shock', head=(-.3, 0, 0))
    cam = cam_on(m, -.6, 'full', side=-30); cam['eye'] = lerp(cam['eye'], lerp(cam['eye'], cam['tgt'], .1), ease(u / d))
    return dict(dyn=b, cam=cam, env=STREET_AM, tone='morning')
PSM = (SX, .16, -11.2); JSM = (SX, .16, -13.4)
@shot('s10', at('everyone except preston') - .05)
def s10(T_, u, d):
    b = B(); k = ease(u / .4)
    char(b, JSM, 0., 'me', expr='neutral', head=bob(T_), blink=blink(T_))
    o = char(b, (PSM[0] + 1.2 * (1 - k), PSM[1], PSM[2]), math.pi, 'prest', walk=(1 - k) * 6, expr='smile', arms={'l': (-.9, .9), 'r': (-.9, .9)}, head=bob(T_, 1), blink=blink(T_, 2))
    glow_aura(b, o, T_, .6)
    cam = cam_ots(JSM, PSM)
    return dict(dyn=b, cam=cam, env=STREET_AM, tone='morning', label=('PRESTON VALE', at('preston') + .05))
@shot('s11', SIDE_T['prest1'] - .15)
def s11(T_, u, d):
    b = B(); t0 = SIDE_T['prest1']; t1 = t0 + SIDE['prest1']
    char(b, JSM, 0., 'me', expr='angry', blink=blink(T_))
    o = char(b, PSM, math.pi, 'prest', expr='smile', arms={'l': (-.9, .9), 'r': (-.9, .9)}, head=bob(T_, 1), mouth=talk(T_, t0, t1), blink=blink(T_, 2)); glow_aura(b, o, T_, .6)
    cam = cam_two(JSM, PSM, 'medium', side=-70)
    return dict(dyn=b, cam=cam, env=STREET_AM, tone='morning', nocap=True, bubbles=[('Your lizard got lucky.', t0, t1 + .2, (PSM[0], 2.2, PSM[2]), 'r')])

# square, morning: mayor in the VIP box announces the Trial
MCROWD = floor_spots(16, -9, 3, 14.5, 21., seed=8, avoid=((NOTICE[0], NOTICE[2], 1.4),))
def morning_crowd(b, T_, cam, react='worried'):
    crowd(b, MCROWD, T_, (MV[0], 2.4, MV[2]), react=react, seed=8, cam=cam, cull=3.6)
M_T = SIDE_T['mayor']; MW = [(0., 2.4), (2.55, 4.45), (4.5, 6.1), (6.15, 9.45)]
def mayor_b(i, txt): return (txt, M_T + MW[i][0], M_T + MW[i][1], (MV[0], MV[1] + 2.3, MV[2]), 'r')
@shot('s12', at('then his dad') - .05)
def s12(T_, u, d):
    b = B(); stones(b, T_)
    mayor(b, MV, yaw_to(MV, qp(-3, 0, 19)), glow=.2, expr='smile', arms={'r': (-2.6, .3)}, head=bob(T_), blink=blink(T_))
    char(b, qp(-5.4, VIP_H, 10.4), .6, 'prest', expr='smile', head=bob(T_, 1))
    cam = dict(eye=lerp(qp(-1.2, 2.6, 18.6), qp(-1.5, 2.5, 17.9), ease(u / d)), tgt=qp(-5.8, 1.9, 11.), fov=52)
    morning_crowd(b, T_, cam, 'neutral')
    return dict(dyn=b, cam=cam, env=MORN, tone='morning', label=('MAYOR VALE', at('mayor') + .05))
@shot('s13', M_T - .1)
def s13(T_, u, d):
    b = B(); yw = yaw_to(MV, qp(-3, 0, 19))
    mayor(b, MV, yw, glow=.2, expr='angry', arms={'r': (-1.6, -.2)}, head=bob(T_), mouth=talk(T_, M_T, M_T + MW[0][1]), blink=blink(T_))
    cam = cam_on(MV, yw, 'medium', side=-25)
    morning_crowd(b, T_, cam)
    return dict(dyn=b, cam=cam, env=MORN, tone='morning', nocap=True, bubbles=[mayor_b(0, 'That dragon is a danger to this town!')])
@shot('s14', M_T + 2.5)
def s14(T_, u, d):
    b = B(); yw = yaw_to(MV, qp(-8.7, 1.7, 13.6)) + .6
    mayor(b, MV, yw, glow=.2, expr='smile', arms={'l': (-1.5, .3)}, head=(.3, 0, 0), mouth=talk(T_, M_T + MW[1][0], M_T + MW[1][1]), blink=blink(T_))
    dx = qp(-9.9, 0, 14.8); char(b, dx, yaw_to(dx, qp(*NOTICE)), 'dex', expr='smile', arms={'l': (-1.7, .1), 'r': (-1.7, -.1)})
    cam = dict(eye=lerp(qp(-4.4, 2.0, 21.4), qp(-4.7, 2.0, 20.8), ease(u / d)), tgt=qp(-7.6, 1.8, 12.9), fov=52)
    k = ease((T_ - (M_T + 2.8)) / .2); qd = notice_quad(); z = lambda p: (p[0], p[1], p[2] + .01)
    dec = [(text_card('TRIAL AT\nSUNSET', (178, 30, 30)), [z(p) for p in qd])] if k > .5 else []
    return dict(dyn=b, cam=cam, env=MORN, tone='morning', nocap=True, decals=dec, bubbles=[mayor_b(1, 'Tonight at sunset, a Trial.')], punch=(M_T + 2.85, 1.1, (540, 900)))
@shot('s15', M_T + 4.45)
def s15(T_, u, d):
    b = B(); j = qp(-4.2, 0, 15.4); p = qp(-2.9, 0, 15.2)
    char(b, j, yaw_to(j, p) + .3, 'me', expr='worried', head=(-.3, 0, 0), blink=blink(T_))
    o = char(b, p, yaw_to(p, j) - .3, 'prest', expr='smile', blink=blink(T_, 2)); glow_aura(b, o, T_, .7)
    mayor(b, MV, yaw_to(MV, qp(-3.5, 0, 15.3)), glow=.6, expr='angry', arms={'r': (-1.5, -.4)}, mouth=talk(T_, M_T + MW[2][0], M_T + MW[2][1]))
    cam = dict(eye=lerp(qp(-2.0, 1.9, 21.), qp(-2.2, 1.85, 20.2), ease(u / d)), tgt=qp(-4.4, 1.85, 12.6), fov=50)
    return dict(dyn=b, cam=cam, env=MORN, tone='morning', nocap=True, bubbles=[mayor_b(2, 'Jake against my son.')])
@shot('s16', M_T + 6.1)
def s16(T_, u, d):
    b = B(); stones(b, T_); yw = yaw_to(MV, qp(-3, 0, 19))
    mayor(b, MV, yw, glow=.3, expr='angry', arms={'r': (-2.2, -.2)}, head=bob(T_), mouth=talk(T_, M_T + MW[3][0], M_T + MW[3][1]), blink=blink(T_))
    cam = cam_on(MV, yw, 'low', side=-35); cam['eye'] = lerp(cam['eye'], lerp(cam['eye'], cam['tgt'], .12), ease(u / d))
    return dict(dyn=b, cam=cam, env=MORN, tone='morning', nocap=True, bubbles=[mayor_b(3, "The loser's light gets sealed under the stones... forever.")],
                punch=(M_T + 8.7, 1.1, (540, 820)))

# =============================================================== 3. the clue checklist (day)
DADP = qp(-1.5, 0, 16.5)
@shot('s17', at('but something about') - .05)
def s17(T_, u, d):
    b = B(); j = qp(4.2, 0, 21.0)
    char(b, j, yaw_to(j, DADP), 'me', expr='worried', head=bob(T_), eyes=-.4, blink=blink(T_))
    mayor(b, DADP, .4, glow=.4, expr='smile'); o = char(b, qp(-.3, 0, 17.2), -.4, 'prest', expr='smile', head=bob(T_, 1)); glow_aura(b, o, T_, 1.)
    cam = cam_ots(j, DADP, right=False); cam['fov'] = 50
    return dict(dyn=b, cam=cam, env=MORN, tone='day')
@shot('s18', at('clue one') - .05)
def s18(T_, u, d):
    b = B(); w = ease((T_ - wt('walked')) / 1.4); pp = qp(-.3 + 3.8 * w, 0, 17.2 - 1.5 * w)
    mayor(b, DADP, .7, glow=.5 * (1 - w), expr='smile', blink=blink(T_))
    fl = 1. if w < .05 else (.25 + .6 * (int(T_ * 14) % 3 == 0)) * (1 - .6 * w)
    o = char(b, pp, 2.0 if w > .02 else -.4, 'prest', walk=w * 9, swing=.6, expr='neutral' if w > .3 else 'smile', head=bob(T_, 1), blink=blink(T_, 2)); glow_aura(b, o, T_, fl)
    cam = dict(eye=lerp(qp(2.0, 1.9, 24.0), qp(2.4, 1.85, 23.2), ease(u / d)), tgt=qp(1.1, 1.3, 16.8), fov=50)
    return dict(dyn=b, cam=cam, env=MORN, tone='day', clue=("Preston's glow fades\naway from his dad", wt('one') + .3, at('clue two') - .1, 1))
@shot('s19', at('clue two') - .05)
def s19(T_, u, d):
    b = B(); k = ease((T_ - wt('used')) / .25); pp = qp(1.4, 0, 16.6)
    o = char(b, pp, yaw_to(pp, qp(3, 0, 19)) - .6, 'prest', expr='smile', arms={'r': (-1.5 * k - .1, -.15)}, head=bob(T_, 1), blink=blink(T_, 2)); glow_aura(b, o, T_, .8); fireball(b, o, 'r', k, T_)
    mayor(b, DADP, .5, glow=k, expr='smile', blink=blink(T_))
    cam = dict(eye=lerp(qp(1.8, 1.8, 22.2), qp(1.6, 1.75, 21.4), ease(u / d)), tgt=qp(0, 1.4, 16.6), fov=48)
    return dict(dyn=b, cam=cam, env=MORN, tone='day', clue=('When Preston uses Blaze,\nthe amulet glows', wt('blaze') + .1, at('clue three') - .1, 2))
S20T = at("the mayor's gold amulet") - .05
@shot('s20', at("the mayor's gold amulet") - .05)
def s20(T_, u, d):
    b = B(); k = .5 + .5 * math.sin(T_ * 9); o = mayor(b, DADP, .5, glow=k, expr='smile', head=(0, .25, 0), blink=blink(T_))
    a = o['amulet']; f = (math.sin(.5), 0, math.cos(.5))
    cam = dict(eye=lerp((a[0] + f[0] * 2.3 + .3, a[1] + .25, a[2] + f[2] * 2.3), (a[0] + f[0] * 1.8 + .25, a[1] + .2, a[2] + f[2] * 1.8), eo(u / d)), tgt=(a[0], a[1] + .15, a[2]), fov=40)
    return dict(dyn=b, cam=cam, env=MORN, tone='day', bloom=.3, clue=('When Preston uses Blaze,\nthe amulet glows', T_ - u - .3, at('clue three') - .1, 2))
@shot('s21', at('clue three') - .05)
def s21(T_, u, d):
    b = B(); dx = qp(2.6, 0, 18.6); a = mayor(b, DADP, .5, glow=.5, expr='smile')['amulet']
    char(b, dx, yaw_to(dx, a), 'dex', expr='worried', head=(0, .2, 0), eyes=.5 * math.sin(T_ * 2), blink=blink(T_, 3))
    o = char(b, qp(.6, 0, 17.7), -.6, 'prest', expr='smile'); glow_aura(b, o, T_, .8)
    cam = cam_on(dx, yaw_to(dx, a), 'medium', side=-35)
    return dict(dyn=b, cam=cam, env=MORN, tone='day', label=('DEX', wt('dex') + .02), clue=('Dex keeps staring\nat the amulet', wt('staring') + .1, at('clue four') - .1, 3))
@shot('s22', at('clue four') - .05)
def s22(T_, u, d):
    b = B(); stones(b, T_); kp = qp(2.8, DAIS_H, 3.6); yw = yaw_to(kp, qp(8, 0, 12))
    o = keeper(b, kp, yw, T_, staff=False, arms={'l': (-1.25, .15), 'r': (-1.25, -.15)}, expr='worried')
    hp = pt(o['root'] @ T((0, 1.15, .62))); M = T(hp) @ Rm(rotY(yw)) @ Rm(rotX(-.35)); scroll(b, M)
    qd = [pt(M, (-.44, .3, .01)), pt(M, (.44, .3, .01)), pt(M, (.44, -.3, .01)), pt(M, (-.44, -.3, .01))]
    cam = cam_on(kp, yw, 'medium', side=12); cam['eye'] = lerp(cam['eye'], lerp(cam['eye'], cam['tgt'], .2), ease(u / d))
    return dict(dyn=b, cam=cam, env=MORN, tone='day', decals=[(scroll_img(), qd)], label=('THE KEEPER', wt("keeper's") + .02),
                clue=("The Keeper's scroll\nhas a page torn out", wt('torn') - .1, at('that night') - .05, 4))

# =============================================================== 4. night: flight + Town Hall break-in
def flyers(b, T_, p, flap):
    e = char(b, p, 0., 'sis', expr='smile', arms={'l': (-2.9, .15), 'r': (-.3, .2)}, lean=.35, head=(0, -.25, 0), blink=blink(T_, 2)); wings(b, e, T_, 1., flap)
    hp = pt(e['l']); j = (hp[0] - .05, hp[1] - 2.55, hp[2] - .25)
    o = char(b, j, 0., 'me', expr='shock', arms={'r': (-3.0, .05), 'l': (-.6, .4)}, lean=.2, head=(0, .2, 0), blink=blink(T_), walk=T_ * 4, swing=.3)
    return e, o
def night_town(b, extra=()):
    L = []
    for z in (-30., -10., 10.): L.append(lamp_post(b, (-7.3, 0, z)))
    for side in (-1, 1):
        for z in np.arange(-40, 30, 9.):
            lit_window(b, (side * 10.86, 1.5, z + 2.0), (1.0, 1.2), 'x', col=(1., .78, .45) if int(z) % 2 == 0 else (.55, .7, 1.))
    return dict(NIGHT_EXT, shc=(0, 0, -10), amb=.55, lights=L + list(extra))
@shot('s23', at('that night') - .05)
def s23(T_, u, d):
    b = B(); p = (-1.5, 11.5 + .3 * math.sin(T_ * 2), -26 + u * 5.)
    e, o = flyers(b, T_, p, T_ * 9)
    cam = dict(eye=(p[0] + 7.5, 13.2, p[2] + 9.5), tgt=(p[0] - .5, 8.6, p[2] - 1.), fov=56)
    return dict(dyn=b, cam=cam, env=night_town(b, [((p[0], p[1], p[2] + 1), 7., (.4, .7, 1.1))]), tone='cold', bloom=.35, label=('THAT NIGHT', T_ - u + .1))
@shot('s24', SIDE_T['emma'] - .15)
def s24(T_, u, d):
    b = B(); p = (-1.5, 11.5 + .3 * math.sin(T_ * 2), -26 + (T_ - at('that night')) * 5.)
    e, o = flyers(b, T_, p, T_ * 9); t0 = SIDE_T['emma']
    cam = dict(eye=(p[0] + 2.2, p[1] + .2, p[2] + 5.4), tgt=(p[0], p[1] - .3, p[2]), fov=50)
    return dict(dyn=b, cam=cam, env=night_town(b, [((p[0] + 1, p[1], p[2] + 2.5), 6., (.4, .7, 1.1))]), tone='cold', bloom=.35, nocap=True,
                bubbles=[('Hold on tight, stone boy!', t0, t0 + SIDE['emma'] + .15, (p[0], p[1] + 2.15, p[2]), 'l')])
HALLDOOR = qp(0, .7, -14.0)
@shot('s25', at('straight into') - .05)
def s25(T_, u, d):
    b = B(); stones(b, T_); k = ease(u / d); p = (HALLDOOR[0] + 2.5 * (1 - k), HALLDOOR[1] + 3.5 * (1 - k), HALLDOOR[2] + 4 * (1 - k))
    e, o = flyers(b, T_, (p[0], p[1] + 2.6, p[2]), T_ * 9)
    for x in (-9, -3, 3, 9): lit_window(b, qp(x + 1.2, 5.0, HALL_Z + .08), (1.0, 1.8), 'z', col=(.35, .45, .8))
    cam = dict(eye=qp(5.5, 3.2, 2.5), tgt=qp(.6, 3.4, -14.), fov=55)
    return dict(dyn=b, cam=cam, env=night_sq(b, [((HALLDOOR[0], 3, HALLDOOR[2] + 2), 6., (.4, .6, 1.))]), tone='cold', bloom=.3)
OX, OY, OZ = OFFICE
OFF_ENV = lambda lit=0.: dict(NIGHT_INT, amb=.5 + .5 * lit, sun=(.15, .15, .25), lights=[((OX + 2.2, 2.0, OZ - 2.8), 6., (.35, .45, .9)), ((OX, 2.6, OZ), 7., (.2 + 1.1 * lit, .18 + 1. * lit, .15 + .8 * lit)),
                                                        ((OX + .55, 1.3, OZ - .6), 3., (.9, .75, .4))])
JO = (OX - .4, 0, OZ - .2); EO_ = (OX + 1.2, 0, OZ - .4)
@shot('s26', at("in the mayor's desk") - .05)
def s26(T_, u, d):
    b = B(); k = ease((T_ - wt('desk') + .2) / .5); office_drawer(b, k)
    char(b, JO, yaw_to(JO, (OX + .55, 0, OZ - 1.1)), 'me', expr='worried', arms={'r': (-1.0, -.2)}, head=(0, .35, 0), blink=blink(T_))
    o = char(b, EO_, yaw_to(EO_, (OX + .55, 0, OZ - 1.1)), 'sis', expr='smile', head=(0, .3, 0), blink=blink(T_, 2)); wings(b, o, T_, .35, 0.)
    cam = dict(eye=lerp((OX - 1.6, 2.5, OZ + 3.2), (OX - 1.3, 2.4, OZ + 2.8), ease(u / d)), tgt=(OX + .4, .9, OZ - 1.2), fov=55)
    return dict(dyn=b, cam=cam, env=OFF_ENV(), tone='cold')
@shot('s27', at('it said') - .05)
def s27(T_, u, d):
    b = B(); office_drawer(b, 1., page=False); c = (OX + .55, .8, OZ - .9)
    M = T(c) @ Rm(rotX(-math.pi / 2 + .35)) @ Rm(rotZ(.05))
    b.addM(M @ Sc((.52, .68, .01)), '#F3E6C4')
    qd = [pt(M, (-.26, .34, .008)), pt(M, (.26, .34, .008)), pt(M, (.26, -.34, .008)), pt(M, (-.26, -.34, .008))]
    cam = dict(eye=lerp((c[0] + .05, c[1] + 1.55, c[2] + .8), (c[0] + .03, c[1] + 1.4, c[2] + .7), eo(u / d)), tgt=(c[0], c[1] + .1, c[2] - .02), fov=34)
    return dict(dyn=b, cam=cam, env=OFF_ENV(.4), tone='lamp', decals=[(page_img(), qd)], punch=(wt('fake', 0), 1.08, (540, 800)))
@shot('s28', at("and the mayor's amulet") - .05)
def s28(T_, u, d):
    o = dict(FN['s20'](S20T + 1.0 + u * .4, 1.0 + u * .4, 2.)); o.pop('clue', None)
    o.update(punch=(wt('sun-stone', 1), 1.25, (540, 900)), flash=T_ - u + .02, bloom=.35); return o
DXD = (OX + 3.6, 0, OZ + 1.8)
@shot('s29', at('then the lights came on') - .05)
def s29(T_, u, d):
    b = B(); lit = 1. if T_ >= wt('lights') + .2 else 0.
    char(b, JO, yaw_to(JO, DXD), 'me', expr='shock', blink=0.); o = char(b, EO_, yaw_to(EO_, DXD), 'sis', expr='shock', arms={'l': (-1.4, .4)}); pass
    char(b, DXD, yaw_to(DXD, JO), 'dex', expr='neutral', arms={'r': (-1.3, -.4)} if lit else None)
    cam = cam_ots(JO, DXD); cam['fov'] = 52
    return dict(dyn=b, cam=cam, env=OFF_ENV(lit), tone='cold' if not lit else 'lamp', flash=wt('lights') + .2, punch=(wt('dex', 1), 1.15, (650, 860)), shake=(wt('dex', 1), .35, 8))
@shot('s30', SIDE_T['dex1'] - .15)
def s30(T_, u, d):
    b = B(); t0 = SIDE_T['dex1']
    char(b, JO, yaw_to(JO, DXD), 'me', expr='worried'); o = char(b, EO_, yaw_to(EO_, DXD), 'sis', expr='angry'); pass
    char(b, DXD, yaw_to(DXD, EO_), 'dex', expr='sad', arms={'l': (-.9, .5), 'r': (-.9, .5)}, head=bob(T_), mouth=talk(T_, t0, t0 + SIDE['dex1']), blink=blink(T_, 3))
    cam = cam_on(DXD, yaw_to(DXD, EO_), 'medium', side=25)
    return dict(dyn=b, cam=cam, env=OFF_ENV(1.), tone='lamp', nocap=True, bubbles=[('Relax. He makes me lie for him too.', t0, t0 + SIDE['dex1'] + .2, (DXD[0], 2.2, DXD[2]), 'l')])

# =============================================================== 5. the Trial at sunset
@shot('s31', at('sunset') - .05)
def s31(T_, u, d):
    b = B(); stones(b, T_, '#FFE08A', .25)
    char(b, JD, 0., 'me', expr='neutral', blink=blink(T_)); o = char(b, PT, math.pi, 'prest', expr='smile'); glow_aura(b, o, T_, 1.)
    mayor(b, MV, yaw_to(MV, qp(0, 0, 4)), glow=.5, expr='smile')
    cam = dict(eye=lerp(qp(9., 11.5, 30.), qp(8., 10.5, 27.5), ease(u / d)), tgt=qp(0, 1.5, 3), fov=56)
    stands_crowd(b, T_, cam, 'happy', 0., .6); rope_crowd(b, T_, cam, 'happy', 0., .5)
    return dict(dyn=b, cam=cam, env=sunset_env(b), tone='eve', label=('SUNSET: THE TRIAL', T_ - u + .1), bloom=.2)
@shot('s32', at('the keeper raised') - .05)
def s32(T_, u, d):
    b = B(); r = ease((T_ - wt('raised')) / .35); stones(b, T_, '#BFE6FF', .4 + .6 * r)
    o = keeper(b, KP, yaw_to(KP, qp(0, 0, 14)), T_, r, expr='smile')
    pillar(b, qp(0, 0, 0), '#BFE6FF', ease((T_ - wt('began')) / .3) * .7)
    cam = cam_on(KP, yaw_to(KP, qp(0, 0, 14)), 'low', side=-20)
    stands_crowd(b, T_, cam, 'happy', 0., .5 * r)
    return dict(dyn=b, cam=cam, env=sunset_env(b, [((KP[0], 4, KP[2]), 7., (.5, .7, 1.))]), tone='eve', bloom=.25, flash=wt('began'), shake=(wt('began'), .4, 6))
@shot('s33', at('preston called') - .05)
def s33(T_, u, d):
    b = B(); k = ease((T_ - wt('fire', 0)) / .7)
    o = char(b, PT, math.pi, 'prest', expr='smile', arms={'l': (-2.7, .5), 'r': (-2.7, .5)}, head=(0, -.2, 0), blink=blink(T_)); glow_aura(b, o, T_, 1.)
    if k > 0: lion_trial(b, T_, z=9.4, s=1.25 * k, roar=.3)
    sparks(b, qp(0, 0, 9.4), T_, '#FFB43A', 22, 2.2, 4., 3, .1)
    m = mayor(b, MV, yaw_to(MV, PT), glow=k, expr='happy')
    cam = dict(eye=lerp(qp(4.2, 1.7, 17.6), qp(3.9, 1.8, 17.), ease(u / d)), tgt=qp(-.6, 1.9, 10.5), fov=56)
    rope_crowd(b, T_, cam, 'shock', look=qp(0, 1.5, 9))
    return dict(dyn=b, cam=cam, env=sunset_env(b, [(qp(0, 2.5, 9.5), 9., (1.6 * k, .7 * k, .25 * k))]), tone='eve', bloom=.25, flash=wt('lion', 1) - .05)
@shot('s34', SIDE_T['prest2'] - .15)
def s34(T_, u, d):
    b = B(); t0 = SIDE_T['prest2']; rr = clamp((T_ - (t0 + SIDE['prest2'])) / .3)
    o = char(b, PT, math.pi, 'prest', expr='angry', arms={'r': (-1.6, -.1)}, mouth=talk(T_, t0, t0 + SIDE['prest2']), blink=blink(T_)); glow_aura(b, o, T_, 1.)
    lion_trial(b, T_, z=9.4, s=1.25, roar=rr)
    cam = dict(eye=qp(-1.4, 2.0, 16.6), tgt=qp(.2, 1.9, 10.6), fov=52)
    return dict(dyn=b, cam=cam, env=sunset_env(b, [(qp(0, 2.5, 9.5), 9., (1.6, .7, .25))]), tone='eve', bloom=.25, nocap=True,
                bubbles=[('Get him, lion!', t0, t0 + SIDE['prest2'] + .2, (PT[0], 2.25, PT[2]), 'l')], shake=(t0 + SIDE['prest2'] + .05, .6, 10))
@shot('s35', at('it roared') - .05)
def s35(T_, u, d):
    b = B(); stones(b, T_, '#FFE08A', .3); z = 9.4 - 2.2 * ease((T_ - wt('charged')) / 1.4)
    hd = lion_trial(b, T_, z=z, s=1.25, run=1. if T_ > wt('charged') else 0., roar=1. if T_ < wt('charged') else .3)
    cam = dict(eye=qp(.35, .8, 4.7), tgt=qp(0, 2.3, 9.), fov=60)
    return dict(dyn=b, cam=cam, env=sunset_env(b, [(qp(0, 2.5, z), 9., (1.6, .7, .25))]), tone='eve', bloom=.25, punch=(wt('roared'), 1.1, (540, 900)), shake=(wt('roared'), .7, 14),
                puffs=[(qp(0, .3, z), wt('charged') + .3, .6)])
@shot('s36', at("i didn't attack") - .05)
def s36(T_, u, d):
    b = B(); stones(b, T_, '#FFE08A', .4)
    char(b, JD, 0., 'me', expr='neutral', head=bob(T_), blink=blink(T_), arms={'l': (-.15, .1), 'r': (-.15, .1)})
    dragon_trial(b, T_, jaw=.1)
    cam = cam_on(JD, 0., 'full', side=0); cam['eye'] = (cam['eye'][0], cam['eye'][1] + .3, cam['eye'][2]); cam['tgt'] = (cam['tgt'][0], cam['tgt'][1] + 1.2, cam['tgt'][2])
    return dict(dyn=b, cam=cam, env=sunset_env(b), tone='eve', bloom=.22)
@shot('s37', at('my dragon breathed') - .05)
def s37(T_, u, d):
    b = B(); stones(b, T_, '#FFF6D0', .7); h = dragon_trial(b, T_, jaw=ease((T_ - wt('breathed')) / .3))
    char(b, JD, 0., 'me', expr='angry', blink=blink(T_)); ms = mayor(b, MV, yaw_to(MV, qp(0, 0, 3)), glow=.8, expr='shock')
    k = ease((T_ - wt('beam')) / .9); beam(b, h['mouth'], ms['amulet'], k)
    cam = dict(eye=lerp(qp(5.0, 2.8, 19.0), qp(5.4, 3.0, 19.8), ease(u / d)), tgt=qp(-2.2, 5.0, 7.0), fov=62)
    return dict(dyn=b, cam=cam, env=sunset_env(b, [((h['mouth'][0], h['mouth'][1] - 1, h['mouth'][2] + 1), 9., (1.1 * k + .2, 1.2 * k + .2, 1.4 * k + .2))]), tone='eve', bloom=.28)
@shot('s38', at("right at the mayor's") - .05)
def s38(T_, u, d):
    b = B(); h = dragon_trial(b, T_, jaw=1.); ms = mayor(b, MV, yaw_to(MV, qp(0, 6, 2)), glow=1., expr='shock', arms={'l': (-1.4, .3), 'r': (-1.4, .3)}, head=(0, -.2, 0))
    beam(b, h['mouth'], ms['amulet'], 1.)
    o = char(b, qp(VIP[0] + 1.2, VIP_H, VIP[2] + .8), -2.2, 'old', expr='shock')
    cam = cam_on(MV, yaw_to(MV, qp(0, 6, 2)), 'full', side=-65)
    return dict(dyn=b, cam=cam, env=sunset_env(b, [((ms['amulet'][0] + .5, ms['amulet'][1] + .5, ms['amulet'][2] + 1.5), 6., (1.3, 1.3, 1.5))]), tone='eve', bloom=.3)
@shot('s39', at('crack') - .12)
def s39(T_, u, d):
    b = B(); cr = ease((T_ - wt('crack')) / .25); ms = mayor(b, MV, .4, glow=1., crack=cr, expr='shock', head=(0, .25, 0))
    a = ms['amulet']; f = (math.sin(.4), 0, math.cos(.4))
    cam = dict(eye=(a[0] + f[0] * 1.9 + .2, a[1] + .2, a[2] + f[2] * 1.9), tgt=(a[0], a[1] + .1, a[2]), fov=42)
    return dict(dyn=b, cam=cam, env=sunset_env(b, [((a[0] + .6, a[1] + .4, a[2] + 1.4), 5., (1.1, 1.0, .9))]), tone='eve', bloom=.35, flash=wt('crack') + .02, shake=(wt('crack'), .6, 18),
                punch=(wt('crack') + .02, 1.12, (540, 930)))
@shot('s40', at("preston's gold faded") - .05)
def s40(T_, u, d):
    b = B(); f = 1 - ease((T_ - wt('faded')) / .6)
    o = char(b, PT, math.pi, 'prest', expr='shock' if f < .7 else 'angry', arms={'l': (-1.2 + .8 * (1 - f), .4), 'r': (-1.2 + .8 * (1 - f), .4)}, head=(0, .25 * (1 - f), 0), blink=0.)
    glow_aura(b, o, T_, f * (.4 + .6 * (int(T_ * 18) % 2)))
    cam = cam_on(PT, math.pi, 'medium', side=-20)
    return dict(dyn=b, cam=cam, env=sunset_env(b), tone='eve', bloom=.25, sweat=((PT[0] - .3, 2.1, PT[2] - .3), wt('faded') + .3))
@shot('s41', at('and his giant lion') - .05)
def s41(T_, u, d):
    b = B(); stones(b, T_, '#FFE08A', .3); k = ease((T_ - wt('shrank')) / .9); s = 1.25 * (1 - k) + .16 * k; z = 6.6
    lion_trial(b, T_, z=z, s=s, run=1. - k, lit=1. - .3 * k)
    char(b, JD, 0., 'me', expr='smile', blink=blink(T_))
    cam = dict(eye=lerp(qp(3.4, 2.3, 12.4), qp(1.4, 1.0, 9.6), ease((T_ - wt('kitten')) / .6)), tgt=lerp(qp(0, 1.8, 6.6), qp(0, .25, 6.6), ease((T_ - wt('shrank')) / .9)), fov=54)
    return dict(dyn=b, cam=cam, env=sunset_env(b, [(qp(0, 1.5, z), 7., (1.4 * (1 - k) + .3, .6 * (1 - k) + .2, .2))]), tone='eve', bloom=.25, puffs=[(qp(0, 1.5, z), wt('shrank') + .1, 1.)])
@shot('s42', at('it sneezed') - .05)
def s42(T_, u, d):
    b = B(); sn = clamp((T_ - wt('sneezed') - .1) / .35)
    nose = fire_lion(b, qp(0, 0, 6.6), math.pi, T_, s=.16, sneeze=sn, lit=.8)
    cam = dict(eye=qp(.9, .45, 4.8), tgt=qp(0, .25, 6.6), fov=44)
    return dict(dyn=b, cam=cam, env=sunset_env(b, [(qp(.3, 1., 5.5), 4., (.9, .7, .5))]), tone='eve', bloom=.2, puffs=[(nose, wt('sneezed') + .25, .45)], stars=(qp(0, .5, 6.6), wt('sneezed') + .4))
BIMG = {}
def bimg(s):
    if s not in BIMG: BIMG[s] = board_img(s)
    return BIMG[s]
@shot('s43', at('the rank board') - .05)
def s43(T_, u, d):
    b = B(); fl = ease((T_ - wt('flipped')) / .45); board_panel(b, fl)
    bx = qp(*BOARD_C); yaw = math.atan2(-BOARD_C[0], -BOARD_C[2])
    cam = dict(eye=lerp((bx[0] + math.sin(yaw) * 13.4, 3.3, bx[2] + math.cos(yaw) * 13.4), (bx[0] + math.sin(yaw) * 12.4, 3.3, bx[2] + math.cos(yaw) * 12.4), ease(u / d)), tgt=(bx[0], 3.2, bx[2]), fov=46)
    dec = [] if abs(fl - .5) < .12 else [(bimg('p1' if fl < .5 else 'fake'), board_quad(fl))]
    stands_crowd(b, T_, cam, 'shock')
    return dict(dyn=b, cam=cam, env=sunset_env(b, [((bx[0] + 1, 4, bx[2] + 3), 7., (.8, .7, .6))]), tone='eve', decals=dec, bloom=.15,
                punch=(wt('zero') - .02, 1.12, (540, 900)), shake=(wt('flipped') + .4, .3, 6))
@shot('s44', SIDE_T['dex2'] - .3)
def s44(T_, u, d):
    b = B(); t0 = SIDE_T['dex2']; dx = qp(4.0, 0, 13.6)
    char(b, dx, yaw_to(dx, PT), 'dex', expr='happy', arms={'r': (-1.6, .05)}, mouth=talk(T_, t0, t0 + SIDE['dex2']), head=bob(T_), blink=blink(T_))
    cam = cam_on(dx, yaw_to(dx, PT), 'medium', side=35)
    rope_crowd(b, T_, cam, 'happy', laugh=clamp((T_ - t0 - .5) / .3), look=PT, south=False)
    return dict(dyn=b, cam=cam, env=sunset_env(b), tone='eve', nocap=True, bubbles=[('RANK ZERO!', t0, t0 + SIDE['dex2'] + .3, (dx[0], 2.2, dx[2]), 'r')])
@shot('s45', at('and this time') - .05)
def s45(T_, u, d):
    b = B(); o = char(b, PT, math.pi + .3, 'prest', expr='sad', head=(0, .35, 0), arms={'l': (-.3, .1), 'r': (-.3, .1)}, blink=blink(T_))
    fire_lion(b, (PT[0] + .7, 0, PT[2] - .4), 2.6, T_, s=.16, lit=.7)
    cam = dict(eye=lerp(qp(2.5, 3.6, 7.0), qp(2.0, 3.3, 7.8), ease(u / d)), tgt=qp(-.3, 1.0, 13.5), fov=58)
    rope_crowd(b, T_, cam, 'happy', laugh=1., look=PT); stands_crowd(b, T_, cam, 'happy', 1., look=PT)
    return dict(dyn=b, cam=cam, env=sunset_env(b), tone='eve', shake=(T_ - u + .1, .3, 5))
@shot('s46', at('the keeper took') - .05)
def s46(T_, u, d):
    b = B(); k = ease((T_ - wt('took')) / .6); kp = (MV[0] + 1.25, VIP_H, MV[2] + .6)
    o = keeper(b, kp, yaw_to(kp, MV), T_, staff=False, arms={'r': (-1.4 + .3 * k, -.2)}, expr='angry')
    ms = mayor(b, MV, yaw_to(MV, kp), glow=0., crack=1., gone=k > .5, expr='shock' if k < .5 else 'sad', arms={'l': (-1.0 * (1 - k), .2)})
    if k > .5:
        hp = pt(o['r']); amulet(b, T((hp[0], hp[1] + .1, hp[2])) @ Rm(rotY(yaw_to(kp, MV) + math.pi)), 0., 1.)
    cam = cam_two(kp, MV, 'medium', side=25)
    return dict(dyn=b, cam=cam, env=sunset_env(b), tone='eve')
@shot('s47', SIDE_T['keeper'] - .15)
def s47(T_, u, d):
    b = B(); t0 = SIDE_T['keeper']; kp = (MV[0] + 1.25, VIP_H, MV[2] + .6); yw = yaw_to(kp, qp(0, 0, 14))
    o = keeper(b, kp, yw, T_, staff=False, arms={'r': (-2.4, .1)}, expr='angry', mouth=talk(T_, t0, t0 + SIDE['keeper']))
    hp = pt(o['r']); amulet(b, T((hp[0], hp[1] + .12, hp[2])) @ Rm(rotY(yw)), 0., 1.)
    cam = cam_on(kp, yw, 'medium', side=-30)
    return dict(dyn=b, cam=cam, env=sunset_env(b), tone='eve', nocap=True, bubbles=[('This ring was rigged. It ends today.', t0, t0 + SIDE['keeper'] + .2, (kp[0], kp[1] + 2.2, kp[2]), 'l')])

# =============================================================== 6. the twist: fast blue flashback through the clues
def replay(name, uu, **extra):
    s = [x for x in SH if x['name'] == name][0]; T0 = s['t0'] + uu
    o = dict(FN[name](T0, uu, s['t1'] - s['t0']))
    for k_ in ('label', 'bubbles', 'clue', 'title', 'punch', 'vote', 'nocap', 'flash', 'shake', 'sweat', 'stars', 'puffs'): o.pop(k_, None)
    o.update(fx='blue', tone='sad' if o.get('tone') in ('day', 'morning') else o.get('tone'), **extra); return o
@shot('s48', at("here's the twist") - .05)
def s48(T_, u, d):
    b = B(); stones(b, T_)
    o = char(b, PT, math.pi, 'prest', expr='sad', head=(0, .3, 0), blink=blink(T_)); fire_lion(b, (PT[0] + .7, 0, PT[2] - .4), 2.6, T_, s=.16, lit=.7)
    cam = cam_on(PT, math.pi, 'full', side=10); cam['eye'] = lerp(cam['eye'], lerp(cam['eye'], cam['tgt'], .2), ease(u / d))
    return dict(dyn=b, cam=cam, env=sunset_env(b), tone='eve', flash=T_ - u + .02, punch=(wt('never') + .05, 1.12, (540, 820)))
@shot('s49', at('his dad faked') - .05)
def s49(T_, u, d):
    o = replay('s19', 1.6 + u * .5); o['flash'] = T_ - u + .02; return o
@shot('s50', at("that's why his glow") - .05)
def s50(T_, u, d): o = replay('s18', 2.0 + u * 1.2); o['flash'] = T_ - u + .02; return o
@shot('s51', at('why the amulet glowed') - .05)
def s51(T_, u, d): o = replay('s20', .5 + u); o['flash'] = T_ - u + .02; return o
@shot('s52', at('why dex lied') - .05)
def s52(T_, u, d): o = replay('s30', .6 + u); o['flash'] = T_ - u + .02; return o
@shot('s53', at('why the page') - .05)
def s53(T_, u, d): o = replay('s22', 1.0 + u); o['flash'] = T_ - u + .02; return o
@shot('s54', at('they rigged') - .05)
def s54(T_, u, d):
    b = B(); stones(b, T_); j = qp(0, DAIS_H, 1.)
    char(b, j, 0., 'me', expr='sad', head=(0, .25, 0), blink=blink(T_))
    pp = qp(-1.9, 0, 6.4); o = char(b, pp, yaw_to(pp, j), 'prest', expr='happy', arms={'r': (-1.6, -.1)}, mouth=.5 + .3 * math.sin(T_ * 12)); glow_aura(b, o, T_, 1.)
    mp = qp(-3.1, 0, 7.4); mayor(b, mp, yaw_to(mp, pp), glow=1., expr='smile')
    cam = dict(eye=lerp(qp(.7, 2.1, 12.8), qp(.6, 2.0, 12.0), ease(u / d)), tgt=qp(-.5, 1.5, 4.5), fov=55)
    stands_crowd(b, T_, cam, 'happy', 1., look=j)
    return dict(dyn=b, cam=cam, env=DAY, tone='sad', fx='blue', flash=T_ - u + .02)

# =============================================================== 7. the sting: night, the red eye
PS = qp(.2, 0, 4.7)
def night_ring(b, T_, chip=0., eyes=0., pick=0.):
    stones(b, T_)
    o = char(b, (PS[0], DAIS_H - .74 + .18 + .02, PS[2]), 0., 'prest', sit=1., expr='sad', head=(0, .35 - .35 * pick, 0), arms={'r': (-.6 - .5 * pick, -.25)}, blink=blink(T_))
    cp = (PS[0] + .75 - .45 * pick, DAIS_H + .06 + .9 * pick, PS[2] + .25 + .2 * pick)
    if chip > 0: b.add(cp, (.14, .1, .12), '#FF3A2A', mesh=SPH, emis=chip, fog=.1)
    red_eyes(b, o, eyes)
    return o, cp
@shot('s55', at('that night', 1) - .05)
def s55(T_, u, d):
    b = B(); o, cp = night_ring(b, T_)
    cam = dict(eye=lerp(qp(4.5, 3.0, 15.5), qp(4.0, 2.7, 14.0), ease(u / d)), tgt=qp(0, 1.0, 3.5), fov=52)
    return dict(dyn=b, cam=cam, env=night_sq(b), tone='cold', bloom=.3)
@shot('s56', at('right where i sat') - .05)
def s56(T_, u, d):
    b = B(); o, cp = night_ring(b, T_)
    cam = cam_on((PS[0], DAIS_H - .54, PS[2]), 0., 'medium', side=-25)
    return dict(dyn=b, cam=cam, env=night_sq(b), tone='cold', bloom=.3)
@shot('s57', at('next to him') - .05)
def s57(T_, u, d):
    b = B(); ch = ease((T_ - wt('glowed', 1)) / .4) * (.7 + .3 * math.sin(T_ * 8)); pk = ease((T_ - wt('picked')) / .6)
    o, cp = night_ring(b, T_, ch, pick=pk)
    cam = dict(eye=lerp((cp[0] + 1.1, cp[1] + .6, cp[2] + 1.6), (cp[0] + .9, cp[1] + .7, cp[2] + 1.4), ease(u / d)), tgt=(PS[0] + .45, DAIS_H + .6, PS[2]), fov=50)
    return dict(dyn=b, cam=cam, env=night_sq(b, [((cp[0] + .2, cp[1] + .4, cp[2] + .3), 3., (1.4 * ch, .15, .1))]), tone='cold', bloom=.4)
@shot('s58', at('deep under') - .05)
def s58(T_, u, d):
    b = B(); k = ease((T_ - wt('opened')) / .7); c = big_eye(b, k, '#FF2A1A', pupil='#140404'); x, y, z = CAVE
    cam = dict(eye=lerp((x + .6, 3.4, z + 7.5), (x + .3, 3.5, z + 5.0), eo(u / d)), tgt=(x, 3.5, z - 6), fov=55)
    env = dict(NIGHT_INT, amb=.7, sun=(.25, .2, .3), lights=[((x, 4.5, z - 2), 11., (.6 + 1.6 * k, .2 + .2 * k, .15)), ((x - 6, 3, z + 2), 9., (.4, .45, .9)), ((x + 6, 3, z + 2), 9., (.5, .4, .9))])
    return dict(dyn=b, cam=cam, env=env, tone='thrill', bloom=.3, redpulse=(wt('opened') + .3, wt('opened') + 2.), shake=(wt('opened'), 1.2, 7))
@shot('s59', at("and preston's eyes") - .05)
def s59(T_, u, d):
    b = B(); e = ease((T_ - wt('flashed')) / .2); o, cp = night_ring(b, T_, 1., eyes=e, pick=1.)
    cam = cam_on((PS[0], DAIS_H - .54, PS[2]), 0., 'close', side=8)
    return dict(dyn=b, cam=cam, env=night_sq(b, [((PS[0], 1.6, PS[2] + 1.2), 3., (.4 + .9 * e, .2, .2))]), tone='cold', bloom=.35, punch=(wt('flashed'), 1.12, (540, 760)), shake=(wt('flashed'), .4, 8))
JN = qp(-2.5, 0, 13.0)
@shot('s60', at("the dragon wasn't") - .05)
def s60(T_, u, d):
    b = B(); o, cp = night_ring(b, T_, 1., eyes=1., pick=1.)
    char(b, JN, yaw_to(JN, PS), 'me', expr='worried', blink=blink(T_))
    cam = cam_ots(JN, (PS[0], DAIS_H - .4, PS[2]), right=True)
    return dict(dyn=b, cam=cam, env=night_sq(b, [((PS[0], 1.6, PS[2] + 1.2), 3.5, (1.0, .2, .2))]), tone='cold', bloom=.35)
@shot('s61', at('he laughed at me') - .05)
def s61(T_, u, d):
    b = B(); o, cp = night_ring(b, T_, 1., eyes=1., pick=1.); yw = yaw_to(JN, qp(-1, 0, 20))
    char(b, JN, yw, 'me', expr='worried', head=bob(T_), mouth=talk(T_, wt('he', 2), we('him', 4)) * .6, blink=blink(T_))
    cam = cam_on(JN, yw, 'medium', side=0)
    return dict(dyn=b, cam=cam, env=night_sq(b, [((JN[0], 2.5, JN[2] + 2), 5., (.5, .55, .8))]), tone='cold', bloom=.3,
                vote=('SAVE\nPRESTON?', wt('should') - .1), glitch=(VEND + .35, .3))
@shot('outro', VEND + .25 + REACT)
def outro(T_, u, d): return outro_shot(T_, u, d, dark=True)
finish(TOTAL)
if __name__ == '__main__': run(sys.argv[1], sys.argv[2:])
