"""My Pet Tiger. python3 film_t.py render s01,s02 | sheet | still s05:1.0"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from story import *
from kit6 import *
import words_t as WT
from words_t import *
init(WT, hl={'tiger', 'rock', 'laughed', 'nothing', 'gasped', 'goldfish', 'begged', 'genius', 'biscuit', 'stripes', 'cage', 'danger', 'snoring',
             'lizard', 'again', 'snapped', 'ran', 'flew', 'smeared', 'screamed', 'hedge', 'early', 'swallow', 'monday', 'weird', 'best', 'million', 'chores', 'month', 'worth'})

S = SCHOOL_X; X = HOUSE_X; K = 11.
CLASS = dict(SUNNY_IN, amb=1.05, sun=(.66, .62, .56), lights=[((S, 3.2, 0), 9., (.5, .5, .46)), ((S, 3.2, -3.), 6., (.35, .33, .3))])
CLASS_AM = dict(CLASS, sun=(.75, .66, .52))
def ENV_IN(lights, amb=1., sun=(.5, .48, .44)): return dict(SUNNY_IN, L=(.3, .9, .2), amb=amb, sun=sun, sky=(.92, .93, 1.), gnd=(.6, .56, .5), spec=.3, lights=lights)
BED = ENV_IN([((X, 2.9, 0), 7., (.62, .55, .44)), ((X - 1., 2., -2.6), 4., (.5, .55, .6))], amb=.95)
HALL = ENV_IN([((X + 5, 2.9, 2.5), 5., (.62, .55, .44)), ((X + 5, 2.9, 5.5), 4., (.5, .46, .38))], amb=.9)
KITCHEN = ENV_IN([((X, 2.9, K), 7., (.6, .55, .45))], amb=1.)
LIVD = dict(LIVING, amb=.95, sun=(.4, .38, .34), lights=[((LX + .35, 1.5, LZ - 1.7), 5., (1., .78, .5)), ((LX, 2.5, LZ + 1.), 6., (.5, .5, .5))])
# Jake's house is the lilac one at (-14.4, -12.3): front wall x=-10.9, door at z=-12.3; Mr. Bell's (red door) is next door at z=-21
FRONT = -10.9; DOOR = (-10.75, 0., -12.3); YC = (-9.25, 0., -11.7)      # cage spot in the front yard
SIGNP = (-8.15, 0., -13.0); HEDGE = (-7.75, 0., -15.4)
YARD = dict(SUNNY, shc=(-8.5, 0, -12.5), amb=.72)
STREET = dict(SUNNY, shc=(-7., 0, -16.), amb=.72)


def kids_seated(dy, T_, skip=(), react='smile', look_at=None, laugh=0.):
    looks = ['k1', 'k2', 'pink', 'k3', 'kid', 'k4', 'k5', 'k6', 'k7']
    for i in range(9):
        c_, r_ = i % 3, i // 3
        if (c_, r_) in skip: continue
        x = S - 2.4 + c_ * 2.4; z = -1.2 + r_ * 2.0 + .75; p = (x, -.01, z)
        hy = 0.
        if look_at is not None: hy = (to_yaw(p, look_at) - math.pi + math.pi) % (2 * math.pi) - math.pi
        bounce = abs(math.sin(T_ * 9 + i)) * .05 * laugh
        char(dy, (x, -.01 + bounce, z), math.pi, looks[i], sit=1., head=(hy + .05 * math.sin(T_ * 1.3 + i), -.1 * laugh * abs(math.sin(T_ * 9 + i)), 0), expr=react if isinstance(react, str) else react[i % len(react)],
             blink=blink(T_, i), mouth=(.5 + .3 * math.sin(T_ * 12 + i)) * laugh)
ME_F = (S + .7, 0., -3.4)                    # show-and-tell spot, facing the class (+z)
CAM_FRONT = lambda u, d, z0=1.4: dict(eye=lerp((S + .9, 1.75, z0), (S + .85, 1.72, z0 - .5), ease(u / d)), tgt=(S + .6, 1.35, -3.6), fov=46)


# ---------------------------------------------------------------- 1. the lie
@shot('s01', 0.)
def s01(T_, u, d):
    dy = B(); kids_seated(dy, T_, react=['shock', 'happy', 'shock'], look_at=ME_F)
    char(dy, ME_F, 0., 'me', expr='happy', arms={'l': (-2.6, .5), 'r': (-2.6, .5)}, head=bob(T_), mouth=talk(T_, wt('i'), we('tiger')), blink=blink(T_))
    char(dy, (S - 2.3, 0., -3.85), .5, 'teacher', expr='smile', head=bob(T_, 1.), blink=blink(T_, 3))
    cam = dict(eye=lerp((S + 1.3, 1.85, 1.6), (S + 1.0, 1.7, .4), eo(u / d)), tgt=(S + .55, 1.45, -3.4), fov=50)
    return dict(dyn=dy, cam=cam, env=CLASS, tone='pop', title=('MY PET\nTIGER', .25, 2.6, 400))
CROWD_Y = [('k1', (-6.2, -16.4)), ('k2', (-5.6, -17.2)), ('pink', (-6.6, -17.6)), ('k3', (-5.9, -18.5)), ('k4', (-6.5, -19.2)), ('k5', (-5.5, -19.8)), ('k6', (-6.3, -20.6)), ('kid', (-5.7, -21.3))]
@shot('s02', wt('now') - .06)
def s02(T_, u, d):
    dy = B(); k = u * 1.2
    for i, (lk, (x, z)) in enumerate(CROWD_Y): char(dy, (x, .16, z + k), 0., lk, walk=wp(k) + i, swing=.8, expr='happy', head=bob(T_, i))
    cam = dict(eye=lerp((-9.7, 1.5, -9.4), (-9.75, 1.48, -9.8), ease(u / d)), tgt=(-7.4, 1.25, -16.5), fov=50)
    jp = (-9.05, 0., -11.6); char(dy, jp, to_yaw(jp, cam['eye']) - .5, 'me', expr='worried', head=(.5, 0, 0), eyes=.7, blink=blink(T_))
    return dict(dyn=dy, cam=cam, env=YARD, tone='pop', sweat=((-8.85, 2.05, -11.45), wt('coming')))
@shot('s03', wt('it', 1) - .06)
def s03(T_, u, d):
    dy = B(); kids_seated(dy, T_, look_at=(S - 2.2, 1.5, -3.8))
    char(dy, (S - 2.2, 0., -3.6), .2, 'teacher', expr='happy', arms={'l': (-2.3, .2)}, mouth=talk(T_, wt('show'), we('tell')) * .6, head=bob(T_))
    cam = dict(eye=lerp((S + 4.2, 2.3, -.4), (S + 4.0, 2.25, -.7), ease(u / d)), tgt=(S - 1.6, 1.3, -3.4), fov=56)
    return dict(dyn=dy, cam=cam, env=CLASS, tone='day', label=('SHOW AND TELL', wt('show') - .1))
@shot('s04', wt('noah') - .06)
def s04(T_, u, d):
    dy = B(); kids_seated(dy, T_, react='shock', look_at=(S + .7, 1.3, -3.4)); k = ease((T_ - wt('lizard')) / .3)
    o = char(dy, ME_F, 0., 'k1', expr='happy', arms={'r': (-1.5 * k - .2, -.1)}, head=bob(T_), blink=blink(T_, 2))
    lizard(dy, tuple(float(v) for v in (o['r'] @ np.array([0, -.08, .12, 1.]))[:3]), .3 + .3 * math.sin(T_ * 2), T_, s=1.2)
    return dict(dyn=dy, cam=CAM_FRONT(u, d), env=CLASS, tone='pop', label=('NOAH', wt('noah')), punch=(wt('lizard') + .05, 1.12, (560, 900)))
@shot('s05', wt('lily') - .06)
def s05(T_, u, d):
    dy = B(); kids_seated(dy, T_, react='happy', look_at=(S + .7, 2.2, -3.4)); tf = wt('flips')
    char(dy, ME_F, 0., 'lily', expr='happy', arms={'l': (-1.0, .1), 'r': (-1.0, -.1)}, head=(0, -.3, 0), blink=blink(T_, 4))
    fl = 2 * math.pi * ease((T_ - tf) / .5); hy = 2.25 + .12 * math.sin(T_ * 4) + hop(T_, tf, .4, .5)
    drone(dy, (S + .7, hy - .25, -3.0), T_, flip=fl)
    cam = dict(eye=lerp((S + .9, 1.85, .6), (S + .85, 1.82, .2), ease(u / d)), tgt=(S + .6, 1.75, -3.4), fov=48)
    return dict(dyn=dy, cam=cam, env=CLASS, tone='pop', label=('LILY', wt('lily')), puffs=[((S + .7, 2.05, -3.0), tf + .45, .45)])
@shot('s06', wt('and', 1) - .06)
def s06(T_, u, d):
    dy = B(); char(dy, ME_F, 0., 'me', expr='worried', head=(0, .05, 0), eyes=math.sin(T_ * 3) * .8, blink=blink(T_), arms={'l': (-.3, .1), 'r': (-.3, .1)})
    cam = dict(eye=lerp((S + .72, 1.72, -1.3), (S + .72, 1.72, -1.75), eo(u / d)), tgt=(S + .7, 1.65, -3.4), fov=40)
    return dict(dyn=dy, cam=cam, env=CLASS, tone='day', sweat=((S + .95, 2.05, -3.2), wt('me') + .1))
@shot('s07', wt('i', 2) - .06)
def s07(T_, u, d):
    dy = B(); k = ease((T_ - wt('rock')) / .25)
    o = char(dy, ME_F, 0., 'me', expr='smile' if T_ < wt('rock') + .3 else 'neutral', arms={'l': (-1.3 * k - .2, -.15), 'r': (-1.3 * k - .2, .15)}, blink=blink(T_))
    p = (S + .7, .9 + .3 * k, -2.85); rock(dy, p, .8)
    cam = dict(eye=(S + .7, 1.55, -1.3), tgt=(S + .7, 1.45, -3.3), fov=44)
    return dict(dyn=dy, cam=cam, env=CLASS, tone='pop', punch=(wt('rock') + .1, 1.25, (540, 1080)))
@shot('s08', wt('a', 4) - .06)
def s08(T_, u, d):
    dy = B(); kids_seated(dy, T_, react='neutral', look_at=ME_F)
    char(dy, ME_F, 0., 'me', expr='neutral', arms={'l': (-1.4, -.15), 'r': (-1.4, .15)}, blink=0.)
    rock(dy, (S + .7, 1.18, -2.85), .8)
    return dict(dyn=dy, cam=CAM_FRONT(u, d, 1.2), env=CLASS, tone='day')
@shot('s09', wt('everyone') - .06)
def s09(T_, u, d):
    dy = B(); kids_seated(dy, T_, react='happy', look_at=ME_F, laugh=1.)
    char(dy, ME_F, 0., 'me', expr='sad', arms={'l': (-.9, -.15), 'r': (-.9, .15)}); rock(dy, (S + .7, 1.05, -2.95), .8)
    cam = dict(eye=lerp((S - 1.4, 1.7, -3.9), (S - 1.2, 1.65, -3.6), ease(u / d)), tgt=(S + .4, 1.1, .6), fov=56)
    return dict(dyn=dy, cam=cam, env=CLASS, tone='pop', shake=(T_ - u, d, 6))
@shot('s10', wt('so') - .06)
def s10(T_, u, d):
    dy = B(); char(dy, ME_F, 0., 'me', expr='worried', eyes=(1 if int(T_ * 3) % 2 else -1) * .9, head=(.15 * math.sin(T_ * 5), 0, 0), blink=blink(T_))
    cam = dict(eye=lerp((S + .72, 1.72, -1.8), (S + .72, 1.72, -2.25), ease(u / d)), tgt=(S + .7, 1.68, -3.4), fov=38)
    return dict(dyn=dy, cam=cam, env=CLASS, tone='day', sweat=((S + .95, 2.05, -3.2), T_ - u + .2))
@shot('s11', wt("that's") - .1)
def s11(T_, u, d):
    dy = B(); k = eo(u / .25); kids_seated(dy, T_, skip=((0, 0), (1, 0), (2, 0)), react='neutral', look_at=ME_F)
    char(dy, ME_F, 0., 'me', expr='happy', arms={'l': (-2.7 * k, .55), 'r': (-2.7 * k, .55)}, lean=-.08 * k, mouth=talk(T_, wt("that's"), we('home')), jump=hop(T_, wt('tiger', 1) - .05, .25, .3))
    cam = dict(eye=lerp((S + .75, 1.45, -.6), (S + .75, 1.45, -1.0), ease(u / d)), tgt=(S + .7, 1.7, -3.4), fov=46)
    return dict(dyn=dy, cam=cam, env=CLASS, tone='pop', nocap=True, bubbles=[("That's nothing! I have a TIGER at home!", wt("that's"), we('home') + .25, (S + .7, 2.05, -3.4), 'r')],
                punch=(wt('tiger', 1), 1.15, (540, 760)))
@shot('s12', we('home') + .3)
def s12(T_, u, d):
    dy = B(); kids_seated(dy, T_, react='shock', look_at=ME_F)
    for i in range(9): pass
    cam = dict(eye=lerp((S + .6, 1.95, -3.7), (S + .6, 1.9, -3.2), eo(u / d)), tgt=(S, 1.0, 1.4), fov=60)
    return dict(dyn=dy, cam=cam, env=CLASS, tone='pop', shake=(T_ - u, .5, 10), lines=(T_ - u, T_ - u + .6))
@shot('s13', wt('and', 3) - .06)
def s13(T_, u, d):
    dy = B(); tc = wt('clapped'); clap = abs(math.sin((T_ - tc) * 14)) if tc <= T_ < tc + 1.1 else 0.
    m = talk(T_, TEACH_T, TEACH_T + TEACH_LEN)
    char(dy, (S - .6, 0., -3.5), .15, 'teacher', expr='happy', arms={'l': (-1.3, -.15 - .3 * clap), 'r': (-1.3, -.15 - .3 * clap)} if T_ < TEACH_T else {'l': (-2.4, .3)}, mouth=m, head=bob(T_), blink=blink(T_, 2))
    char(dy, ME_F, -.5, 'me', expr='shock' if T_ > TEACH_T + 1.6 else 'smile', head=(.3, 0, 0), blink=blink(T_))
    cam = dict(eye=lerp((S - .2, 1.75, -1.1), (S - .25, 1.72, -1.45), ease(u / d)), tgt=(S - .35, 1.75, -3.5), fov=52)
    return dict(dyn=dy, cam=cam, env=CLASS, tone='pop', label=('MISS PARK', wt('miss') - .05), nocap=T_ > TEACH_T - .1,
                bubbles=[("Wonderful, Jake! Then we'll all come and see him on Saturday!", TEACH_T, TEACH_T + TEACH_LEN, (S - .6, 2.05, -3.5), 'r')],
                sweat=((S + .95, 2.05, -3.3), TEACH_T + 2.0))


# ---------------------------------------------------------------- 2. home: no tiger
@shot('s14', wt('i', 5) - .06)
def s14(T_, u, d):
    dy = B(); x = X + .3 + .45 * math.sin(u * 2.6); char(dy, (x, 0., .0), math.pi / 2 * (1 if math.cos(u * 2.6) > 0 else -1), 'me', walk=u * 9, swing=.7, expr='worried', blink=blink(T_))
    cam = dict(eye=lerp((X + .3, 1.55, 2.75), (X + .3, 1.5, 2.55), ease(u / d)), tgt=(X + .3, 1.15, .0), fov=60)
    return dict(dyn=dy, cam=cam, env=BED, tone='day')
@shot('s15', wt('i', 6) - .06)
def s15(T_, u, d):
    dy = B(); fishbowl(dy, (X + 1.4, .79, -2.5))
    jp = (X + 2.15, 0., -1.95); char(dy, jp, to_yaw(jp, (X + 1.4, 0, -2.5)), 'me', expr='sad', lean=.25, head=(0, .3, 0), blink=blink(T_))
    cam = dict(eye=lerp((X + .5, 1.4, -1.6), (X + .6, 1.35, -1.8), ease(u / d)), tgt=(X + 1.5, 1.0, -2.45), fov=46)
    return dict(dyn=dy, cam=cam, env=BED, tone='day', punch=(wt('goldfish') + .05, 1.2, (540, 1050)))
@shot('s16', wt('so', 1) - .06)
def s16(T_, u, d):
    dy = B(); z = 5.6 - 2.6 * ease(u / d); char(dy, (X + 5., 0., z), math.pi, 'me', walk=wp(2.6 * ease(u / d)), swing=.8, expr='worried', blink=blink(T_))
    cam = dict(eye=(X + 5.6, 1.65, -.6), tgt=(X + 5., 1.3, z), fov=50)
    return dict(dyn=dy, cam=cam, env=HALL, tone='day')
EMMA_BED = (X - 1.55, .38, -1.2)
@shot('s17', wt('i', 8) - .06)
def s17(T_, u, d):
    dy = B(); k = ease(u / .4)
    char(dy, EMMA_BED, math.pi / 2, 'sis', sit=1., expr='neutral', arms={'l': (-1.2, .1)}, head=(.3 * ease((T_ - wt('emma')) / .3), -.2, 0), blink=blink(T_, 3))
    char(dy, (X + .35, 0., -.85), -math.pi / 2 - .5, 'me', expr='worried', lean=.3 * k, arms={'l': (-1.4 * k, -.35), 'r': (-1.4 * k, .35)}, jump=.05 * abs(math.sin(T_ * 8)), blink=blink(T_))
    cam = dict(eye=lerp((X - .6, 1.7, 2.7), (X - .6, 1.65, 2.4), ease(u / d)), tgt=(X - .85, 1.45, -1.0), fov=64)
    return dict(dyn=dy, cam=cam, env=BED, tone='pop', label=('EMMA', wt('emma') - .05))
@shot('s18', EMMA_T - .2)
def s18(T_, u, d):
    dy = B(); t1 = EMMA_T + EMMA_L1[1]
    char(dy, EMMA_BED, math.pi / 2 + .35, 'sis', sit=1., expr='happy', mouth=talk(T_, EMMA_T + .3, t1), head=(0, -.1 + .08 * math.sin(T_ * 14) * (T_ < EMMA_T + .5), .1), blink=blink(T_, 1),
         arms={'r': (-.9, .1)})
    cam = dict(eye=lerp((X - .1, 2.0, -.45), (X - .2, 1.98, -.6), ease(u / d)), tgt=(X - 1.55, 1.95, -1.2), fov=42)
    return dict(dyn=dy, cam=cam, env=BED, tone='pop', nocap=True, bubbles=[('You are SO dead.', EMMA_T + .1, t1 + .1, (X - 1.55, 2.45, -1.2), 'r')])
@shot('s19', EMMA_T + EMMA_L2[0] - .25)
def s19(T_, u, d):
    dy = B(); t0, t1 = EMMA_T + EMMA_L2[0], EMMA_T + EMMA_L2[1]
    char(dy, EMMA_BED, math.pi / 2 + .2, 'sis', sit=1., expr='smile', mouth=talk(T_, t0, t1), head=(-.1, 0, .12), eyes=.4, blink=blink(T_, 2), arms={'r': (-1.2, .1)})
    j = hop(T_, t1 + .05, .3, .35)
    char(dy, (X + .35, j, -.85), -math.pi / 2 - .5, 'me', expr='happy' if T_ > t0 + .4 else 'worried', arms={'l': (-2.7 * clamp((T_ - t1) / .15), .4), 'r': (-2.7 * clamp((T_ - t1) / .15), .4)}, blink=blink(T_))
    cam = dict(eye=lerp((X - .6, 1.75, 2.7), (X - .6, 1.7, 2.45), ease(u / d)), tgt=(X - .85, 1.6, -1.0), fov=64)
    return dict(dyn=dy, cam=cam, env=BED, tone='pop', nocap=True, bubbles=[("Fine. But you're doing my chores. For a month.", t0, t1 + .1, (X - 1.55, 2.45, -1.2), 'r')])
@shot('s20', wt("emma's") - .06)
def s20(T_, u, d):
    dy = B(); k = eob((T_ - wt('genius')) / .3)
    char(dy, (X - .7, 0., -.9), .9, 'sis', expr='happy', arms={'r': (-2.9 * clamp(k), .1)}, head=bob(T_), blink=blink(T_, 1))
    char(dy, (X + .5, 0., -.6), -1.2, 'me', expr='happy', blink=blink(T_))
    cam = dict(eye=lerp((X + .1, 1.5, 1.9), (X, 1.48, 1.5), ease(u / d)), tgt=(X - .2, 1.5, -.8), fov=50)
    return dict(dyn=dy, cam=cam, env=BED, tone='pop', stars=((X - .7, 2.4, -.9), wt('genius')))


# ---------------------------------------------------------------- 3. the plan
BELL_GATE = (-8.3, 0., -20.2)
@shot('s21', wt('our') - .06)
def s21(T_, u, d):
    dy = B()
    o = char(dy, (-6.9, .16, -19.4), .15, 'bell', expr='smile', arms={'l': (-1.3, -.2), 'r': (-1.3, .2)}, mouth=talk(T_, wt('asked'), we('weekend')) * .5, head=bob(T_), blink=blink(T_, 4))
    tiger_cat(dy, (-6.82, 1.12, -18.95), .15, T_, s=1.0, stripes=0., sleep=0.)
    char(dy, (-6.3, .16, -17.8), math.pi + .4, 'me', expr='happy', blink=blink(T_)); char(dy, (-7.5, .16, -17.9), math.pi - .3, 'sis', expr='smile', blink=blink(T_, 2))
    cam = dict(eye=lerp((-3.6, 1.75, -18.6), (-3.9, 1.7, -18.6), ease(u / d)), tgt=(-6.9, 1.35, -18.6), fov=62)
    return dict(dyn=dy, cam=cam, env=STREET, tone='pop', label=('MR. BELL', wt('mr') - .05))
@shot('s22', wt('biscuit') - .06)
def s22(T_, u, d):
    cam = dict(eye=lerp((-8.5, 1.15, -10.4), (-8.6, 1.1, -10.7), ease(u / d)), tgt=(-9.4, .6, -12.0), fov=42)
    dy = B(); tiger_cat(dy, (-9.4, 0., -12.0), to_yaw((-9.4, 0, -12.), cam['eye']) + .25, T_, s=1.6, stripes=0., sleep=blink(T_ + .5))
    return dict(dyn=dy, cam=cam, env=YARD, tone='pop', label=('BISCUIT', wt('biscuit') - .05))
CATL = (LX, 0., LZ - .1)
@shot('s23', wt('emma', 1) - .06)
def s23(T_, u, d):
    dy = B(); k = clamp((T_ - wt('painted')) / (we('paint') - wt('painted')))
    tiger_cat(dy, CATL, -math.pi / 2, T_, s=1.3, stripes=k, sleep=0.)
    o = char(dy, (LX + 1.05, 0., LZ - .1), -math.pi / 2, 'sis', expr='happy', lean=.35, arms={'r': (-1.25 + .25 * math.sin(T_ * 10), .1)}, blink=blink(T_, 2))
    brush(dy, o['r']); paint_pot(dy, (LX + .75, 0., LZ + .35))
    cam = dict(eye=lerp((LX - 1.6, 1.65, LZ + 2.0), (LX - 1.5, 1.6, LZ + 1.8), ease(u / d)), tgt=(LX + .45, .85, LZ - .1), fov=52)
    return dict(dyn=dy, cam=cam, env=LIVD, tone='pop')
@shot('s24', wt('we') - .06)
def s24(T_, u, d):
    dy = B(); k = ease((u - .15) / .9)
    tiger_cat(dy, CATL, -math.pi / 2 + .4, T_, s=1.3, stripes=1.)
    basket(dy, (CATL[0], 1.05 * (1 - k), CATL[2]), upside=True, sc=1.35)
    char(dy, (LX - .05, 0., LZ + .75), math.pi, 'me', expr='happy', lean=.2, arms={'l': (-1.6 + .6 * k, .3), 'r': (-1.6 + .6 * k, -.3)}, blink=blink(T_))
    cam = dict(eye=lerp((LX + 1.85, 1.5, LZ - 1.1), (LX + 1.7, 1.45, LZ - .95), ease(u / d)), tgt=(LX, .85, LZ + .3), fov=56)
    return dict(dyn=dy, cam=cam, env=LIVD, tone='pop', puffs=[((CATL[0], .1, CATL[2]), T_ - u + 1.05, .5)])
SIGN_TXT = text_card('DANGER!\nTIGER!\nDO NOT TOUCH', (205, 30, 30), 900, 640)
@shot('s25', wt('and', 4) - .06)
def s25(T_, u, d):
    dy = B(); cs = sign(dy, SIGNP, math.pi / 2, .95, .68, .95); hit = abs(math.sin(T_ * 10)) if T_ < wt('danger') - .1 else 0.
    char(dy, (SIGNP[0] - .2, 0., SIGNP[2] + .75), math.pi * .9, 'me', expr='happy', arms={'r': (-1.9 - .6 * hit, .2)}, blink=blink(T_))
    pts = [(wt('danger'), (-6.0, 1.35, -12.7), 44), (wt('tiger', 3), (-6.5, 1.32, -12.9), 40), (wt('do', 1), (-6.85, 1.3, -13.0), 38)]
    eye, fov = (-5.4, 1.45, -11.9), 50
    for t, e, f in pts:
        if T_ >= t - .04: eye, fov = e, f
    return dict(dyn=dy, cam=dict(eye=eye, tgt=(SIGNP[0], 1.25, SIGNP[2]), fov=fov), env=YARD, tone='pop', decals=[(SIGN_TXT, cs)], nocap=T_ >= wt('danger') - .05)


# ---------------------------------------------------------------- 4. Saturday
CROWD_S = [('k1', (-7.0, -11.0), 0), ('k2', (-6.6, -11.9), 1), ('pink', (-7.2, -12.8), 2), ('k3', (-6.5, -13.7), 3), ('k4', (-5.9, -10.6), 4), ('k5', (-5.7, -12.3), 5),
           ('k6', (-5.8, -13.4), 6), ('k7', (-6.2, -14.6), 7), ('kid', (-5.2, -11.4), 8), ('lily', (-7.4, -11.9), 9)]
TEACH_Y = (-6.9, .16, -15.0)
def crowd(dy, T_, expr='happy', lean=0., look=None, flee=0., skip=()):
    for lk, (x, z), i in CROWD_S:
        if lk in skip: continue
        p = (x, .16 if x > -7.5 else 0., z); yw = to_yaw(p, look or YC)
        if flee:
            a = i * 2.1; dxz = (math.sin(a) * 2.2 * flee, math.cos(a) * 2.2 * flee); p = (x + dxz[0], p[1], z + dxz[1]); yw = math.atan2(dxz[0], dxz[1])
            char(dy, p, yw, lk, walk=T_ * 14 + i, swing=1.2, expr='shock', arms={'l': (-2.8, .3), 'r': (-2.8, .3)}, mouth=.7)
        else:
            char(dy, p, yw, lk, expr=expr if isinstance(expr, str) else expr[i % len(expr)], lean=lean * (.6 + .4 * math.sin(i)), head=bob(T_, i), blink=blink(T_, i))
@shot('s26', wt('saturday') - .06)
def s26(T_, u, d):
    dy = B(); basket(dy, YC, sc=1.35); tiger_cat(dy, YC, math.pi / 2, T_, s=1.3, stripes=1., sleep=1.); cs = sign(dy, SIGNP, math.pi / 2, .95, .68, .95)
    cam = dict(eye=lerp((-1.5, 5.5, -2.), (-2.2, 4.2, -4.5), ease(u / d)), tgt=(-9.0, 1.2, -12.5), fov=50)
    return dict(dyn=dy, cam=cam, env=YARD, tone='pop', label=('SATURDAY', wt('saturday') - .05), decals=[(SIGN_TXT, cs)])
@shot('s27', wt('twenty') - .06)
def s27(T_, u, d):
    dy = B(); crowd(dy, T_); char(dy, TEACH_Y, to_yaw(TEACH_Y, YC), 'teacher', expr='happy', head=bob(T_, 2))
    basket(dy, YC, sc=1.35); tiger_cat(dy, YC, math.pi / 2, T_, s=1.3, stripes=1., sleep=1.); cs = sign(dy, SIGNP, math.pi / 2, .95, .68, .95); hedge(dy, HEDGE, 2.)
    char(dy, (-10.0, 0., -12.6), 1.2, 'me', expr='worried', blink=blink(T_)); char(dy, (-10.1, 0., -11.0), 1.9, 'sis', expr='smile', blink=blink(T_, 3))
    cam = dict(eye=lerp((-2.6, 3.6, -7.4), (-3.0, 3.4, -8.0), ease(u / d)), tgt=(-8.6, .9, -12.6), fov=50)
    return dict(dyn=dy, cam=cam, env=YARD, tone='pop', decals=[(SIGN_TXT, cs)])
ME_Y = (-10.0, 0., -12.4)
@shot('s28', wt("he's") - .1)
def s28(T_, u, d):
    dy = B(); char(dy, ME_Y, 1.3, 'me', expr='worried', arms={'r': (-2.2, -.45)}, head=(-.2, 0, 0), mouth=talk(T_, wt("he's"), we('sleeping')) * .5, blink=blink(T_))
    basket(dy, YC, sc=1.35); tiger_cat(dy, YC, math.pi / 2, T_, s=1.3, stripes=1., sleep=1.)
    cam = dict(eye=lerp((-8.0, 1.62, -11.1), (-8.2, 1.6, -11.3), ease(u / d)), tgt=(-10.0, 1.6, -12.4), fov=44)
    return dict(dyn=dy, cam=cam, env=YARD, tone='pop', nocap=True, bubbles=[("Shh... he's sleeping.", wt("he's"), we('said', 1), (-10.0, 2.0, -12.4), 'l')])
@shot('s29', wt('everyone', 1) - .06)
def s29(T_, u, d):
    dy = B(); k = ease(u / .7)
    for i, (lk, dx, dz) in enumerate((('k1', 1.0, .55), ('pink', 1.1, -.5), ('k4', .75, 1.05), ('k3', .8, -1.1), ('lily', 1.25, .05))):
        p = (YC[0] + dx, 0., YC[2] + dz); char(dy, p, to_yaw(p, YC), lk, lean=.5 * k, head=(0, .35 * k, 0), expr='shock' if i % 2 else 'smile', blink=blink(T_, i))
    cam = dict(eye=(YC[0] - .05, .35, YC[2] + .02), tgt=(YC[0] + .6, 1.9, YC[2]), fov=74)
    return dict(dyn=dy, cam=cam, env=YARD, tone='pop')
@shot('s30', wt('biscuit', 1) - .06)
def s30(T_, u, d):
    dy = B(); basket(dy, YC, sc=1.35); tiger_cat(dy, (YC[0], 0., YC[2] - .05), .25, T_, s=1.3, stripes=1., sleep=1.); zzz(dy, (YC[0] + .1, .8, YC[2] + .4), T_)
    cam = dict(eye=lerp((YC[0] + .4, .8, YC[2] + 2.1), (YC[0] + .35, .78, YC[2] + 1.9), ease(u / d)), tgt=(YC[0], .5, YC[2]), fov=30)
    return dict(dyn=dy, cam=cam, env=YARD, tone='pop')
LILY_Y = (-7.4, .16, -11.9)
@shot('s31', wt('lily', 1) - .06)
def s31(T_, u, d):
    dy = B(); t0 = wt("that's", 1)
    char(dy, LILY_Y, to_yaw(LILY_Y, YC), 'lily', expr='neutral', blink=.45 if T_ > wt('squinted') else blink(T_), head=(0, .2, .12), mouth=talk(T_, t0, we('cat', 1)) * .6)
    cam = dict(eye=lerp((-8.75, 1.95, -11.15), (-8.6, 1.95, -11.25), ease(u / d)), tgt=(-7.4, 1.95, -11.9), fov=42)
    return dict(dyn=dy, cam=cam, env=YARD, tone='pop', nocap=T_ >= t0 - .05, bubbles=[("That's a cat.", t0, we('cat', 1) + .2, (-7.4, 2.45, -11.9), 'l')])
@shot('s32', wt('a', 11) - .06)
def s32(T_, u, d):
    dy = B(); char(dy, ME_Y, 1.2, 'me', expr='happy', arms={'l': (-1.3, -.3), 'r': (-1.3, .3)}, mouth=talk(T_, wt('a', 11), we('tiger', 4)), head=(.1 * math.sin(T_ * 6), 0, 0), blink=blink(T_))
    cam = dict(eye=lerp((-8.2, 1.65, -11.6), (-8.5, 1.65, -11.8), ease(u / d)), tgt=(-10.0, 1.65, -12.4), fov=42)
    return dict(dyn=dy, cam=cam, env=YARD, tone='pop', nocap=True, bubbles=[('A BABY tiger!', wt('a', 11), we('tiger', 4) + .3, (-10.0, 2.0, -12.4), 'l')], sweat=((-9.8, 2.0, -12.15), wt('a', 11) + .3))


# ---------------------------------------------------------------- 5. chaos
NOAH_Y = (-7.0, .16, -11.0)
@shot('s33', wt('then', 1) - .06)
def s33(T_, u, d):
    dy = B(); k = ease((T_ - wt('opened')) / .5)
    o = char(dy, NOAH_Y, to_yaw(NOAH_Y, YC) + .6, 'k1', expr='smile', arms={'l': (-1.0, -.2), 'r': (-1.0 - .4 * k, .2)}, head=(-.3, .3, 0), blink=blink(T_, 2))
    backpack(dy, (-7.35, .16, -10.6), 2.6, open_=k)
    cam = dict(eye=lerp((-5.2, 2.1, -8.6), (-5.3, 2.05, -8.8), ease(u / d)), tgt=(-7.1, 1.4, -10.8), fov=56)
    return dict(dyn=dy, cam=cam, env=YARD, tone='pop')
@shot('s34', wt("he'd") - .06)
def s34(T_, u, d):
    dy = B(); k = eob((T_ - wt('lizard', 1)) / .3); backpack(dy, (-7.35, .16, -10.6), 2.6, open_=1.)
    cam = dict(eye=(-6.35, 1.35, -9.55), tgt=(-7.3, .75, -10.5), fov=44); lp = (-7.25, .72 + .14 * clamp(k), -10.45)
    lizard(dy, lp, to_yaw(lp, cam['eye']) + .3 * math.sin(T_ * 3), T_, s=1.4)
    return dict(dyn=dy, cam=cam, env=YARD, tone='pop', punch=(wt('again') + .05, 1.3, (540, 950)))
@shot('s35', wt("biscuit's") - .06)
def s35(T_, u, d):
    dy = B(); ts = wt('snapped'); tiger_cat(dy, YC, 0., T_, s=1.3, stripes=1., sleep=0. if T_ >= ts else 1.)
    cam = dict(eye=(YC[0] + .02, .72, YC[2] + 2.45), tgt=(YC[0], .63, YC[2] + .5), fov=34)
    return dict(dyn=dy, cam=cam, env=YARD, tone='pop', punch=(ts, 1.3, (540, 900)), flash=ts)
def lizard_path(t):
    t0 = wt('lizard', 2) - .1; u = clamp((t - t0) / 1.6); return (-7.35 - 2.4 * u, 0.02, -10.6 - 1.6 * u + .3 * math.sin(u * 9))
@shot('s36', wt('the', 4) - .06)
def s36(T_, u, d):
    dy = B(); p = lizard_path(T_); lizard(dy, p, -2.2, T_, run=1., s=1.6)
    cam = dict(eye=(p[0] + .9, .45, p[2] + .7), tgt=(p[0] - .2, .15, p[2] - .2), fov=50)
    return dict(dyn=dy, cam=cam, env=YARD, tone='pop', lines=(T_ - u, T_ - u + d))
@shot('s37', wt('biscuit', 2) - .06)
def s37(T_, u, d):
    dy = B(); tb = wt('biscuit', 2); k = clamp((T_ - tb) / .5)
    basket(dy, (YC[0], 1.6 * math.sin(math.pi * clamp(k * .8)) , YC[2] + .8 * k), tilt=(2.5 * k, .8 * k), sc=1.35)
    tiger_cat(dy, (YC[0] + 1.6 * k, 0., YC[2] + .2 * k), math.pi / 2 + .4, T_, s=1.3, stripes=1., run=1., lean=-.15)
    p = lizard_path(T_); lizard(dy, p, -2.2, T_, run=1., s=1.6)
    cam = dict(eye=(-6.4, 1.55, -9.2), tgt=(-9.0, .8, -11.7), fov=52)
    return dict(dyn=dy, cam=cam, env=YARD, tone='pop', puffs=[((YC[0], .2, YC[2]), tb + .05, .7)], shake=(tb, .4, 9))
@shot('s38', wt('the', 5) - .06)
def s38(T_, u, d):
    dy = B(); k = clamp(u / d)
    basket(dy, (YC[0] + 1.5 + 2.2 * k, 2.0 + 1.0 * math.sin(math.pi * k), YC[2] + 1.0 + .8 * k), tilt=(2.5 + 6 * k, .8 + 3 * k), sc=1.35)
    cam = dict(eye=(-5.6, 1.3, -9.0), tgt=(-7.0, 2.4, -10.6), fov=60)
    return dict(dyn=dy, cam=cam, env=YARD, tone='pop', shake=(T_ - u, d, 12), lines=(T_ - u, T_ - u + d))
@shot('s39', wt('the', 6) - .06)
def s39(T_, u, d):
    dy = B(); k = clamp(u / d); cp = (-7.6 + 1.2 * math.sin(k * 5), 0.16, -12.5 + 2.0 * k)
    crowd(dy, T_, flee=.35 + .4 * k, skip=('lily',))
    tiger_cat(dy, cp, 1.2 * math.cos(k * 5), T_, s=1.5, stripes=1., smear=1., run=1.)
    cam = dict(eye=(-4.2, 2.4, -9.0), tgt=(-7.0, .8, -12.4), fov=54)
    return dict(dyn=dy, cam=cam, env=YARD, tone='pop', puffs=[((cp[0], .2, cp[2]), T_ - u + .3, .5), ((cp[0], .2, cp[2]), T_ - u + .9, .5)])
@shot('s40', wt('twenty', 1) - .06)
def s40(T_, u, d):
    dy = B(); crowd(dy, T_, flee=.7 + .5 * clamp(u / d)); char(dy, TEACH_Y, -2.6, 'teacher', expr='shock', arms={'l': (-2.6, .3), 'r': (-2.6, .3)}, mouth=.6)
    cam = dict(eye=lerp((-2.4, 2.2, -12.4), (-2.7, 2.1, -12.5), ease(u / d)), tgt=(-7.2, 1.1, -12.8), fov=56)
    return dict(dyn=dy, cam=cam, env=YARD, tone='pop', lines=(T_ - u, T_ - u + d), shake=(T_ - u, d, 7))
@shot('s41', wt('and', 6) - .06)
def s41(T_, u, d):
    dy = B(); tf = wt('fell'); k = ease((T_ - tf) / .45); hedge(dy, HEDGE, 2.)
    p = (TEACH_Y[0] - .55 * k, .16 - .5 * k, TEACH_Y[2] - .25 * k)
    char(dy, p, -math.pi / 2 + .3, 'teacher', expr='shock', lean=-1.35 * k, arms={'l': (-2.6, .5 + .5 * k), 'r': (-2.6, .5 + .5 * k)}, mouth=.7, head=(0, -.3 * k, 0))
    cam = dict(eye=lerp((-2.9, 1.45, -16.0), (-3.1, 1.4, -16.0), ease(u / d)), tgt=(-7.6, .9, -15.3), fov=54)
    th = we('hedge') + .02
    return dict(dyn=dy, cam=cam, env=YARD, tone='pop', puffs=[((-7.75, .9, -15.3), th, 1.0), ((-7.75, .6, -15.0), th + .12, .7)], shake=(th, .45, 14), stars=((-7.6, 1.2, -15.3), th + .35))
@shot('s42', wt('and', 7) - .06)
def s42(T_, u, d):
    dy = B(); k = clamp(u / (d - .6)); z = -19.5 + 2.2 * k
    o = char(dy, (-6.0, .16, z), 0., 'bell', walk=wp(2.2 * k), swing=.7 * (k < 1), expr='smile' if k < .95 else 'shock', arms={'r': (-.4, .15)}, blink=blink(T_, 3))
    dy.addM(o['r'] @ T((0, -.15, 0)) @ Sc((.3, .34, .2)), '#C9A46A')
    cam = dict(eye=lerp((-5.2, 1.5, -14.0), (-5.3, 1.6, -14.4), ease(u / d)), tgt=(-6.0, 1.4, -18.0), fov=46)
    return dict(dyn=dy, cam=cam, env=STREET, tone='pop')
BELL_Y = (-6.5, .16, -15.6)
@shot('s43', BELL_T - .25)
def s43(T_, u, d):
    dy = B(); t1, t2 = BELL_T + .07, BELL_T + 1.4
    o = char(dy, BELL_Y, -math.pi / 2 - .3, 'bell', expr='shock', arms={'l': (-1.5, -.25), 'r': (-1.5, .25)}, mouth=max(talk(T_, t1, BELL_T + .7), talk(T_, t2, BELL_T + BELL_LEN)), head=bob(T_), blink=0.)
    tiger_cat(dy, (-7.0, 1.0, -15.75), -math.pi / 2 - .3, T_, s=1.15, stripes=1., smear=1.)
    cam = dict(eye=lerp((-8.6, 1.7, -15.1), (-8.4, 1.68, -15.2), ease(u / d)), tgt=(-6.6, 1.45, -15.6), fov=44)
    return dict(dyn=dy, cam=cam, env=YARD, tone='pop', nocap=True, punch=(BELL_T + 2.3, 1.18, (540, 820)),
                bubbles=[('BISCUIT?!', t1, BELL_T + 1.25, (-6.5, 2.05, -15.6), 'l'), ('Why is my cat STRIPY?!', t2, BELL_T + BELL_LEN + .15, (-6.5, 2.05, -15.6), 'l')])
@shot('s44', wt('everyone', 2) - .06)
def s44(T_, u, d):
    dy = B(); k = ease((T_ - wt('turned', 1)) / .5); cam_e = lerp((-9.6, 1.55, -12.2), (-9.4, 1.55, -12.2), ease(u / d))
    for lk, (x, z), i in CROWD_S:
        p = (x + .6, .16, z); yw = to_yaw(p, cam_e); char(dy, p, yw + (1 - k) * 2.5 * (1 if i % 2 else -1), lk, expr='neutral', head=(0, 0, 0), blink=0.)
    char(dy, (-6.6, .16, -15.4), to_yaw((-6.6, 0, -15.4), cam_e), 'bell', expr='angry'); char(dy, (-6.9, .16, -14.3), to_yaw((-6.9, 0, -14.3), cam_e), 'teacher', expr='neutral')
    return dict(dyn=dy, cam=dict(eye=cam_e, tgt=(-6.6, 1.3, -12.6), fov=56), env=YARD, tone='day')
@shot('s45', wt('i', 12) - .06)
def s45(T_, u, d):
    dy = B(); k = ease((T_ - wt('swallow')) / .8)
    char(dy, (ME_Y[0], -.9 * k, ME_Y[2]), 1.3, 'me', expr='sad', blink=blink(T_), head=(0, .15, 0))
    cam = dict(eye=lerp((-8.4, 1.5, -11.7), (-8.6, 1.4, -11.8), ease(u / d)), tgt=(-10.0, 1.2, -12.4), fov=44)
    return dict(dyn=dy, cam=cam, env=dict(YARD, amb=.55), tone='sad', puffs=[((ME_Y[0], .05, ME_Y[2]), wt('swallow') + .1, .5)])


# ---------------------------------------------------------------- 6. Monday + payoff
@shot('s46', wt('but') - .06)
def s46(T_, u, d):
    dy = B(); kids_seated(dy, T_, react='smile', look_at=(S + 3.5, 1.4, -2.0)); k = clamp(u / d)
    char(dy, (S + 4.0, 0., -3.6 + 1.6 * k), -.3, 'me', walk=wp(1.6 * k), swing=.6, expr='worried', blink=blink(T_))
    cam = dict(eye=lerp((S - 3.5, 2.3, 3.6), (S - 3.2, 2.2, 3.2), ease(u / d)), tgt=(S + 2.0, 1.1, -1.8), fov=58)
    return dict(dyn=dy, cam=cam, env=CLASS_AM, tone='morning', label=('MONDAY', wt('monday') - .05))
@shot('s47', wt('nobody') - .06)
def s47(T_, u, d):
    dy = B(); ME_C = (S + .7, 0., -1.6)
    char(dy, ME_C, math.pi * .1, 'me', expr='happy' if u > 1.2 else 'shock', blink=blink(T_), head=bob(T_))
    for i, (lk, a) in enumerate((('k1', .3), ('k2', 1.1), ('pink', 1.9), ('k3', 2.7), ('lily', 3.5), ('k4', 4.3), ('k5', 5.1))):
        p = (ME_C[0] + 1.15 * math.sin(a), 0., ME_C[2] + 1.15 * math.cos(a)); char(dy, p, to_yaw(p, ME_C), lk, expr='happy', jump=hop((T_ + i * .21) % .9, 0, .2, .4),
                                                                              arms={'l': (-2.6 * (i % 2), .3), 'r': (-2.4 * ((i + 1) % 2), .3)}, mouth=talk(T_, T_ - u, T_ - u + d) * .5)
    cam = dict(eye=lerp((S + .7, 3.6, 1.0), (S + .7, 3.3, .7), ease(u / d)), tgt=(S + .7, .9, -1.6), fov=58)
    return dict(dyn=dy, cam=cam, env=CLASS_AM, tone='pop')
@shot('s48', wt('and', 9) - .06)
def s48(T_, u, d):
    dy = B(); o = char(dy, (LX - .8, -.09, LZ - 1.35), 0., 'sis', sit=1., expr='smile', arms={'r': (-1.3, .1)}, head=(0, -.1, .1), eyes=.5, blink=blink(T_, 2))
    dy.addM(o['r'] @ T((0, -.3, .12)) @ Rm(rotX(-1.0)) @ Sc((.17, .3, .03)), '#1C1C22'); dy.addM(o['r'] @ T((0, -.3, .12)) @ Rm(rotX(-1.0)) @ T((0, 0, .016)) @ Sc((.15, .27, .005)), '#CFE8FF', emis=1.2)
    cam = dict(eye=lerp((LX - .7, 1.75, LZ + .6), (LX - .72, 1.7, LZ + .3), ease(u / d)), tgt=(LX - .8, 1.45, LZ - 1.35), fov=46)
    return dict(dyn=dy, cam=cam, env=LIVD, tone='pop')
THUMB = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'chaos_thumb.jpg')
@lru_cache(maxsize=1)
def thumb():
    if os.path.exists(THUMB): return cv2.cvtColor(cv2.imread(THUMB), cv2.COLOR_BGR2RGB)
    return np.full((H, W, 3), 90, np.uint8)
def views_screen(T_, u, d):
    im = Image.new('RGB', (780, 1460), (18, 18, 22)); dr = ImageDraw.Draw(im)
    th = cv2.resize(thumb(), (780, 1386))[300:740]; im.paste(Image.fromarray(th), (0, 170))
    dr.rectangle([0, 0, 780, 150], fill=(28, 28, 34)); dr.text((390, 92), 'TIGER CAT CHAOS', font=F(FD + 'InterDisplay-Black.otf', 56), fill=(255, 255, 255), anchor='mm')
    n = int(2_000_000 * eo((T_ - wt('two')) / 1.1)) if T_ > wt('two') - .3 else 412
    dr.text((390, 720), f'{n:,} views', font=F(FD + 'InterDisplay-Black.otf', 84), fill=(255, 214, 64), anchor='mm')
    dr.rounded_rectangle([70, 800, 710, 900], 50, fill=(229, 57, 53)); dr.text((390, 852), '♥ 184K', font=F(FD + 'InterDisplay-Black.otf', 56), fill=(255, 255, 255), anchor='mm')
    for k in range(4):
        y = 960 + k * 120; dr.ellipse([60, y, 140, y + 80], fill=[(242, 201, 76), (76, 175, 80), (66, 165, 245), (240, 140, 192)][k])
        dr.rounded_rectangle([170, y + 12, 170 + [420, 520, 360, 470][k], y + 34], 11, fill=(70, 70, 80)); dr.rounded_rectangle([170, y + 46, 170 + [260, 340, 300, 220][k], y + 66], 10, fill=(50, 50, 58))
    return in_phone(np.array(im))
@shot('s49', wt('it', 2) - .06)
def s49(T_, u, d): return dict(flat=views_screen, tone='pop', punch=(wt('million'), 1.1, (540, 900)))
@shot('s50', wt('now', 1) - .06)
def s50(T_, u, d):
    dy = B(); r = np.random.default_rng(3); looks = ['k1', 'k2', 'pink', 'k3', 'kid', 'k4', 'k5', 'k6', 'k7', 'lily']
    for i in range(26):
        x = r.uniform(-9.6, -4.6); z = r.uniform(-15.5, -9.0) + .6 * (T_ - wt('now', 1)); p = (x, .16 if x > -7.5 else 0., z)
        char(dy, p, to_yaw(p, DOOR), looks[i % 10], expr='happy', jump=hop((T_ + i * .37) % 1.1, 0, .18, .4), arms={'l': (-2.7 * (i % 3 == 0), .3)})
    char(dy, (DOOR[0] + .4, 0., DOOR[2]), math.pi / 2, 'me', expr='shock', blink=0.)
    cam = dict(eye=lerp((-3.6, 4.5, -6.5), (-4.0, 4.0, -7.4), ease(u / d)), tgt=(-9.2, .9, -12.0), fov=56)
    return dict(dyn=dy, cam=cam, env=YARD, tone='pop')
@shot('s51', wt('but', 1) - .06)
def s51(T_, u, d):
    dy = B(); sc = math.sin(T_ * 14)
    char(dy, (X - 1.62, 0., K - .3), -math.pi / 2, 'me', expr='sad', head=(-.7 * ease((T_ - wt('month')) / .3), 0, 0), arms={'l': (-1.2 + .1 * sc, -.1), 'r': (-1.2 - .1 * sc, .1)}, blink=blink(T_))
    for j in range(6): dy.add((X - 2.35 + .06 * math.sin(j * 2.3), 1.0 + .02 * j, K - .4 + .05 * math.cos(j * 1.7)), (.09, .09, .09), '#FFFFFF', mesh=SPH)
    for j in range(7): dy.add((X - 2.5, .99 + .025 * j, K + .55), (.34, .02, .34), '#FFFFFF', mesh=CYL)
    o = char(dy, (X + .6, .3, K + 1.75), math.pi, 'sis', sit=1., expr='happy', arms={'r': (-1.6 + .5 * abs(math.sin(T_ * 3)), .1)}, head=(-.4, 0, 0), blink=blink(T_, 3))
    dy.add((X + .3, .84, K + .8), (.3, .25, .3), '#E53935', mesh=CYL)
    for j in range(8): dy.add((X + .25 + .07 * math.sin(j * 2), .99 + .02 * (j % 3), K + .8 + .07 * math.cos(j * 2)), (.07, .07, .07), '#FFF6D0', mesh=SPH)
    cam = dict(eye=lerp((X - 2.0, 1.65, K - 2.45), (X - 1.95, 1.6, K - 2.25), ease(u / d)), tgt=(X - .2, 1.1, K + 1.4), fov=60)
    return dict(dyn=dy, cam=cam, env=KITCHEN, tone='pop')
@shot('s52', wt('so', 2) - .06)
def s52(T_, u, d):
    dy = B(); k = ease((T_ - wt('worth')) / .3)
    char(dy, (X + .2, 0., .3), 0., 'me', expr='smile', arms={'l': (-.6 * k, .9 * k), 'r': (-.6 * k, .9 * k)}, head=(.12 * k, 0, .15 * k), mouth=talk(T_, wt('so', 2), we('comments')) * .4, blink=blink(T_))
    cam = dict(eye=lerp((X + .2, 1.7, 2.5), (X + .2, 1.68, 1.9), ease(u / d)), tgt=(X + .2, 1.6, .3), fov=44)
    return dict(dyn=dy, cam=cam, env=BED, tone='pop')
@shot('s53', VEND + .25)
def s53(T_, u, d):
    cam = dict(eye=(X + .3, 1.6, -.2), tgt=(X - 1.55, 1.25, -1.4), fov=36)
    dy = B(); tiger_cat(dy, (X - 1.6, .92, -1.4), to_yaw((X - 1.6, 0, -1.4), cam['eye']), T_, s=1.3, stripes=1., smear=1., sleep=1. if (u > .55 and u < .75) else 0.)
    return dict(dyn=dy, cam=cam, env=BED, tone='pop')
@shot('outro', VEND + .25 + REACT)
def outro(T_, u, d): return outro_shot(T_, u, d)      # subscribe outro from story.py (Jake and Emma wave, button gets clicked)
finish(TOTAL)
if __name__ == '__main__': run(sys.argv[1], sys.argv[2:])
