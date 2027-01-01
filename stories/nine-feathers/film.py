"""NINE FEATHERS (30 Dec 2026): a devil, an angel, one feather a day."""
from stage import *
import places
from places import *
FY = person('faye', '#1FA8A2', '#EE7F30', hair='bun', hcol='#33211A', skin='#B27448', shoe='#F6F1E8'); wings(FY, 1.22); horns(J); coatwear(FY)
for k_, m_ in (('r', mat('sockr', '#F2BE14', .85, bump=.4, bscale=70.)), ('l', mat('sockl', '#F4EFE6', .85, stripes=('#D8484A', 9., .1, .5), bump=.4, bscale=70.))): FY.leg[k_][1].children[0].data.materials[0] = m_
_w, _o, _q = WINGS['faye']; _nine = [3, 5, 7, 9, 38, 40, 42, 44, 6]; WINGS['faye'] = (_w, _o, np.array(_nine + [i for i in _q if i not in _nine]))      # the last nine are big ones
AN = person('ana', '#F2A8BC', '#F4EFE6', 'long', '#E0AE52', shoe='#FFFFFF'); wings(AN, 1.15); DV = person('dev', '#5A8A4A', '#3A3440', 'messy', '#1E1A20', skin='#C98A5E'); horns(DV)
NINE = 9 / 70; WF = 1.05
SITF = dict(z=-.55, rl=(1.50, .10, .12), ll=(1.50, .10, .12), ln=.10)                                             # sitting on the floor, legs out
def fsign(n, av=None, k=1., p=None, h=.30, up=.74, o=(0, 0)): p = Vector(p) if p is not None else headp(av, up=up) + Vector((o[0], 0, o[1])); k > .02 and LB.append(dict(t=str(n), p=p, kind='fnum', k=k, a=1., h=h, rot=0.))
def hornone(av, l, r): [setattr(o, 'hide_render', not (l if i < 4 else r)) for i, o in enumerate(HORNS[av.who])]
def hornp(av, s): M = av.root.matrix_basis @ av.hips.matrix_basis @ av.tor.matrix_basis @ av.head.matrix_basis; return M @ Vector((s * .18, -.09, .52))
def smoke(T, x, y, z, s=1.):
    m = soft(mat('smk', '#F2E6E6', 1.), .30)
    for i in range(5): v = (T * .22 + i / 5) % 1; fx(sph('sm', (.10 + .26 * v) * s, m, None, (x + .5 * v * v + .08 * math.sin(T + i), y, z + 1.5 * v), (1, 1, .8)))
def rooftop(sky, T, **k): droof(sky, T=T, **k); smoke(T, DX - 3.7, 1.5, 2.8); smoke(T + 2, DX + 3.9, 1.0, 2.3, .8)
def dusty(c, u, n=16, seed=0, r=1.4, life=.8, z=.34):
    if not (0 <= u < life): return
    rg = np.random.default_rng(seed); m = soft(mat('dst', '#F0DEC4', 1.), .16 * (1 - u / life) + .02)
    for i in range(n): a = i / n * 6.28 + rg.uniform(-.2, .2); k = 1 - (1 - u / life) ** 3; q = r * k * rg.uniform(.4, 1.1); fx(sph('ds', z * rg.uniform(.6, 1.2) * (.5 + .7 * k), m, None, (c[0] + q * math.cos(a), c[1] + q * math.sin(a) * .6, c[2] + .12 + .25 * k * rg.uniform(.3, 1.)), (1, 1, .7)))
def drift(p, t, v, seed=0, s=1.): t > 0 and feath3([(Vector(p) + Vector(v) * t + Vector((.10 * math.sin(t * 5 + seed), 0, .10 * math.sin(t * 4 + seed * 2))), t * 2.6 + seed, t * 3.1 + seed * 2, seed + t, s)])
# ---------------------------------------------------------------- the picture the film starts and ends on
JX, JY = -.68, -1.30
def tcam(z=0., q=0.): cam((DX + .05, -6.45 + .10 * q, 1.84 + z), (DX + .05, 0, 2.0 + z), 46, key=.62, rim=.8)
@shot('s01', 0., two=False)
def s01(T, u, d):
    rooftop('gold', T, washing=False); sn = EZ['back'](ramp(u, -.12, .22)); sb = .03 * math.sin(u * 15) * ramp(u, .2, .5)
    stt(J, DX + JX, JY, .50, hy=.12, hp=-.03 - .12 * ease(ramp(u, .9, 1.4)), cr=.01 + br(T), ra=(-.10, .06, .15, 0), la=(-.10, .06, .15, 0), face='sad' if u < 1.1 else 'upsad' if u < 0 else 'down'); hornset(J)
    stt(FY, DX + .78, -1.12, -.42, hy=-.12, hp=.02 - .10 * ramp(u, 1.2, 1.6), ln=.10 + sb, cr=.01, ra=mix((.2, .2, .5, 0), (-.25, .30, .55, 0), sn), la=mix((.2, .2, .5, 0), (-.25, .30, .55, 0), sn), face=tk(T, .10, 1.55, 'tear', 'crytalk') if u < 1.55 else 'cry'); wingset(FY, .42, mix(.10, WF, sn) + .06 * math.sin(u * 9), mix(.35, .80, sn)); coaton(FY, False)
    for i, (a, b, s_, t0) in enumerate((((.55, -1.5, 2.55), (-.62, -5.0, 2.62), 1, .16), ((1.55, -1.3, 2.2), (.95, -5.1, 2.35), 2, .10), ((.1, -1.4, 2.2), (-.15, -4.9, 1.45), 3, .02))): v = ramp(u + t0 + .10, 0, 1.55); p = Vector(a).lerp(Vector(b), v ** 1.35) + Vector((DX + .1 * math.sin(u * 4 + i), 0, .10 * math.sin(u * 5 + i))); v < 1 and feath3([(p, u * 3 + i, .8 + u * 2.4 + i, i * 1.3 + u, 1.)])
    tcam(0., u); return dict(day=1, warm=.1, title=1)
@shot('s02', at('that was faye') - .08)
def s02(T, u, d):                                   # who she is
    rooftop('gold', T, washing=False); stt(FY, DX + .30, -1.2, -.28 + .20 * ease(ramp(u, 1.3, 2.)), hy=-.10, hp=mix(-.10, .04, ease(ramp(u, .8, 1.2))), cr=br(T), face='cry' if u < 1.05 else 'tear', ra=(.05, .16, .3, 0), la=(.05, .16, .3, 0)); wingset(FY, .42, .90 + .05 * math.sin(u * 3), .80); coaton(FY, False); drift((DX - .85, -1.5, 2.8), u + .2, (.03, -.1, -.42), 2); cam((DX + .02, -4.75 + .2 * u, 1.85), (DX + .26, 0, 2.02), 42, key=.7, rim=.8); return dict(day=1, warm=.1)
@shot('s03', at("i'm a devil") - .10)
def s03(T, u, d):
    rooftop('gold', T, washing=False); stt(J, DX - .20, -1.2, .20, hy=.06, hp=mix(.02, -.10, ease(ramp(u, .55, .9))), cr=br(T), face='upsad' if u < .5 else 'sadsmile'); hornset(J); cam((DX + .0, -4.7 + .2 * u, 1.90), (DX - .18, 0, 1.78), 41, key=.7, rim=.9); return dict(day=1, warm=.1)
# ---------------------------------------------------------------- the rule
@shot('s04', at('in this town') - .10, two=False)
def s04(T, u, d):                                   # born with wings: a little one learning to fly on the porch
    porch('day', T); h = abs(math.sin(u * 3.6)) * .55; f = .35 + .45 * math.sin(u * 22); stt(AN, QX + .15 + .25 * math.sin(u * 1.8), -1.5, -.45 + .2 * math.sin(u * 2), z=h, ra=(.2, 1.1 + .25 * math.sin(u * 22), .3, 0), la=(.2, 1.1 + .25 * math.sin(u * 22), .3, 0), rl=(.25, .1, .5), ll=(-.05, .1, .7), hr=.08 * math.sin(u * 5), face='grin'); wingset(AN, 1., f, .9); cam((QX - 3.5 + .2 * u, -6.6, 1.9), (QX + 1.05, 0, 2.05), 48, key=.55, rim=.5); return dict(day=1)
@shot('s05', at("or you're born") - .10)
def s05(T, u, d):                                   # born with horns: down in the coloured town
    rooftop('day', T); t = ease(ramp(u, .15, .5)); stt(DV, DX + .15, -1.3, -.12, hr=.10 * math.sin(u * 5), hp=.02, cr=.02 * abs(math.sin(u * 6)), ra=mix((.1, .1, .3, 0), (2.75, .28, 1.35, 0), t), la=mix((.1, .1, .3, 0), (2.75, .28, 1.35, 0), t), face='smile' if u < .4 else 'grin'); hornset(DV); cam((DX - .5 + .12 * u, -5.2, 1.75), (DX + .1, 0, 2.05), 44, key=.55, rim=.6); return dict(day=1)
def pair(T, u, k, i, sky, **a):
    porch(sky, T); A_ = -1.0; ca, sa = math.cos(A_), math.sin(A_); stt(AN, QX - .72 * ca, -1.3 - .72 * sa, .42 + A_, la=(.30, .22, .30, 0), ra=(.05, .10, .2, 0), hy=a.get('hy', .35), hr=.06, cr=.01 + br(T), face=a.get('fa', 'smile')); wingset(AN, k, .95, .80); stt(DV, QX + .72 * ca, -1.3 + .72 * sa, -.42 + A_, ra=(.30, .22, .30, 0), hy=a.get('dy', -.35), hr=-.05, cr=.01 + br(T + 1), face=a.get('fd', 'smile')); hornset(DV); cam((QX - 5.5 * .841, -1.3 - 5.5 * .540, 1.80), (QX, -1.3, 1.98), 48, key=.6, rim=.6)
@shot('s06', at('and when an angel') - .10)
def s06(T, u, d): pair(T, u, 1., 0, 'day'); return dict(day=1)
@shot('s07', at('she loses one') - .10)
def s07(T, u, d):                                   # one feather, every day, day after day
    E = [0., at('one feather') - (T - u) - .04, at('feather every') - (T - u) - .04, at('every day') - (T - u) - .04, at('day they') - (T - u) - .04]; i = max(j for j in range(5) if u >= E[j]); k = (1., .72, .42, .18, .04)[i]; n = (100, 73, 41, 17, 3)[i]; sk = ('day', 'sunset', 'snight', 'dawn', 'day')[i]; v = u - E[i]
    pair(T, u, k, i, sk, fa=('smile', 'soft', 'sad', 'sad', 'tear')[i], hy=(.35, .35, .1, -.1, -.45)[i], fd=('smile', 'smile', 'blank', 'wide', 'sad')[i]); fsign(n, AN, pop(u, .05) * (1 + .35 * math.exp(-v * 10) * (i > 0)), h=.34, up=.86)
    for q in range(3): v2 = v + .12 * q; drift((QX - .39 + (-.62, .30, -.35)[q], -.69 + (.9, -.5, .55)[q], 2.75), v2, (.05 * (q - 1), -.05, -.75), q + i * 3, 1.05)
    return dict(day=float(sk in ('day', 'sunset')), hit=.25 * math.exp(-v * 12) * (i > 0))
@shot('s08', at('they say our horns') - .10)
def s08(T, u, d):                                   # the old saying, on the wall
    attic('day', hole=0, lamp=.9); put('mural', TR(AX - .15, 1.6, 1.78)); lamp_at((AX - .2, -.6, 2.7), 60, '#FFE2B8', .3); stt(J, AX + .95, -.55, PI - .75, hy=-.10, cr=br(T)); hornset(J); cam((AX + .35 - .12 * u, -4.0 + .30 * u, 1.75), (AX + .16 - .06 * u, 1.6, 1.72), 46, key=.55, rim=.3); return dict(day=1)
@shot('s08b', at('if we ever do') - .06)
def s08b(T, u, d):                                  # his horns lie in the grass
    attic('day', hole=0, lamp=.9); put('mural', TR(AX - .15, 1.6, 1.78)); lamp_at((AX - .4, -.2, 2.3), 45, '#FFE2B8', .3); e = ease(ramp(u, .3, 1.7)); cam((AX + mix(-.35, -.62, e), -1.05 + .45 * e, mix(1.55, 1.42, e)), (AX + mix(-.42, -.70, e), 1.6, mix(1.50, 1.26, e)), 40, key=.55, rim=.2); return dict(day=1)
@shot('s09', at("nobody's ever seen") - .10)
def s09(T, u, d):                                   # they do not come off
    attic('day', hole=0, lamp=.9); g = ease(ramp(u, .05, .35)); w = .05 * math.sin(u * 26) * ramp(u, .4, .5) * (1 - ramp(u, .95, 1.05)); stt(J, AX - .1, -.6, .10, hr=.08 * g + w, ra=mix((.1, .1, .3, 0), (2.62, -.06, .72, 0), g), la=mix((.1, .1, .3, 0), (2.62, -.06, .72, 0), g), cr=.02 * g + br(T), face='grit' if .3 < u < 1.02 else 'calm' if u < .3 else 'blank'); hornset(J); cam((AX - .3, -4.25 + .1 * u, 1.75), (AX - .1, 0, 1.98), 42, key=.7, rim=.5); return dict(day=1)
@shot('s10', at('so i stayed away') - .10, two=False)
def s10(T, u, d):                                   # an angel flies past; he does not even look
    attic('day', hole=0, lamp=.8); x = mix(-2.2, 2.6, u / d); stt(AN, AX + x, 4.6, 1.35, z=1.05 + .18 * math.sin(u * 7), size=.62, flip=.55, rl=(-.2, .05, .3), ll=(-.1, .05, .4), ra=(.4, .5, .3, 0), la=(.4, .5, .3, 0), face='smile'); wingset(AN, 1., .30 + .5 * math.sin(u * 18), .95); lk = ease(ramp(u, .55, .9))
    stt(J, AX - .72, -.5, mix(.35, .75, ease(ramp(u, .2, .6))), hy=mix(.05, -.55, lk), hp=mix(.0, -.10, lk), ra=(.62, -.62, 1.55, 0), la=(.62, -.62, 1.55, 0), cr=br(T), face='side' if u < .5 else 'calm' if u < .9 else 'sleep'); hornset(J); cam((AX + .10, -4.9 + .1 * u, 1.72), (AX - .12, 0, 1.85), 46, key=.6, rim=.5); return dict(day=1)
HO = (AX + 1.25, -.35)
def planks(u, n=17, seed=4):
    if u < 0: return
    rg = np.random.default_rng(seed); m = [mat('apk%d' % i) if False else MATS['apk%d' % i] for i in range(3)]
    for i in range(n):
        a = rg.uniform(0, 6.28); v = rg.uniform(.4, 1.9); z = 2.65 + rg.uniform(-.2, .3) - rg.uniform(1.2, 2.6) * u - 4.9 * u * u; z = max(z, .05 + .03 * (i % 3)); q = min(u, .55); fx(box('pk', (rg.uniform(.22, .55), .13, .05), m[i % 3], None, (HO[0] + v * math.cos(a) * q, HO[1] + v * math.sin(a) * q * .8 - .1, z), .008, RZ(rg.uniform(0, 3) + q * 4) @ RY((rg.uniform(-9, 9) * q) if z > .16 else rg.uniform(-.2, .2)), 2))
TC = ate('through my roof') - .30
@shot('s11', at('then one fell') - .10, two=False)
def s11(T, u, d):                                   # the ceiling, and then her
    v = T - TC; hit = v - .30; attic('day', hole=int(v >= 0), rubble=v > .6, lamp=.8); sh = shake(max(0, v), 0, .10, 6) if v >= 0 else (0, 0, 0); sh2 = shake(hit, 0, .09, 5) if hit >= 0 else (0, 0, 0)
    stt(J, AX - .95, -.75, .55 + .2 * ramp(v, -.6, -.2), hy=.25, hp=mix(.02, .30, ease(ramp(v, -.8, -.45))) * (1 - ease(ramp(hit, 0, .15))), ln=mix(.02, -.16, ease(ramp(v, 0, .15))), ra=mix((.1, .1, .3, 0), (1.5, .3, 1.5, 0), ease(ramp(v, 0, .15))), la=mix((.1, .1, .3, 0), (1.5, .3, 1.5, 0), ease(ramp(v, 0, .15))), cr=.03 * ramp(v, 0, .1) + br(T), face='calm' if v < -.75 else 'up' if v < 0 else 'scream' if v < .55 else 'wide'); hornset(J)
    if v >= 0:
        zf = max(-.55, 2.6 - 3.0 * v - 14 * v * v); on = zf <= -.55; a = math.sin(u * 40); FY.pose(dict(STAND, x=HO[0] + .02, y=HO[1] - .15, z=zf + (.05 * math.exp(-hit * 9) * math.sin(hit * 30) if on else 0), yaw=-.35, rl=(1.5, .2, .2) if on else (1.1 + .4 * a, .3, .6), ll=(1.5, .2, .2) if on else (1.1 - .4 * a, .3, .6), ra=(1.2, .7, .4, 0) if on else (.9 + .4 * a, .25, .4, 0), la=(1.2, .7, .4, 0) if on else (.9 - .4 * a, .25, .4, 0), hr=.15 * on, face='scream' if v < .42 else 'sleep' if v < .75 else 'wide')); wingset(FY, 1., .7 if not on else .25, .9); coaton(FY, False); planks(v); dusty((HO[0], HO[1] - .3, 0), hit, 18, 2, 1.6)
        for i in range(8): drift((HO[0] - .5 + .15 * i, HO[1] - .5, 2.4 - .12 * i), v - .05 * i, (.25 * math.sin(i * 2), -.2, -.9), i, .9)
    elif v > -.75:
        for i in range(9): z = 2.75 - 2.8 * ((v * 1.7 + i * .37) % 1.) ** 1.5; fx(box('du', (.05, .05, .03), MATS['apk1'], None, (HO[0] - .4 + .1 * i, HO[1] - .3 + .1 * math.sin(i * 5), z), .005))
    e_ = .28 * ease(ramp(v, 0, .5)); cam((AX - .25 + e_, -6.0 + .1 * u, 1.45), (AX + .18 + e_, 0, 1.98 - .12 * ramp(v, 0, .5)), 53, tuple(p + q for p, q in zip(sh, sh2)), key=.6, rim=.5); return dict(day=1, hit=.5 * math.exp(-max(0, hit) * 7) * (hit > 0))
@shot('s12', MK['f2'][0] - .08)
def s12(T, u, d):                                   # "Sorry! Sorry. Is this your ceiling?"
    attic('day', hole=1, rubble=True, lamp=.8); a, b = MK['f2']; c0 = at('is this your') - (T - u); up = ease(ramp(u, c0 - .1, c0 + .25)); stt(FY, HO[0] - .05, -.95, -.42, **SITF, ra=mix((.85, .15, 1.25, 0), (.5, .3, .5, 0), up), la=mix((.85, .15, 1.25, 0), (2.75, .25, .15, 0), up), hy=-.12 + .25 * up, hp=.04 + .10 * up, hr=.10, face=tk(T, a, b, 'plead' if False else 'sad' if u < .8 else 'soft')); FY.pose(dict(STAND) | SITF | dict(x=HO[0] - .12, y=-.95, yaw=-.42, ra=mix((.85, .15, 1.25, 0), (2.85, .12, .10, 0), up), la=(.85, .15, 1.25, 0), hy=-.12, hp=.04 + .14 * up, hr=.10, tw=.02 * math.sin(u * 9), face=tk(T, a, a + .75, 'wide') if u < .9 else tk(T, a + 1.0, b, 'sadsmile') if u < b - (T - u) else 'sadsmile')); wingset(FY, .98, .30 + .10 * math.sin(u * 5), .85); coaton(FY, False)
    stt(J, AX - .88, -.75, .72, ln=-.06, cr=.01 + br(T), ra=(1.05, -.25, 1.6, 0), la=(1.05, -.25, 1.6, 0), hy=.15, hp=.02 + .22 * up * (1 - ramp(u, c0 + .9, c0 + 1.1)), face='wide' if u < c0 + 1.0 else 'blank'); hornset(J); fsign(100, FY, pop(u, .25), h=.32, up=.80); fall((AX + .55, -1.3, 2.6), u + .2, 2.6, 3); fall((AX + 1.6, -.9, 2.2), u - .3, 2.2, 5)
    cam((AX - .02, -6.0 + .1 * u, 1.35), (AX + .28, 0, 1.68), 52, key=.65, rim=.5); return dict(day=1)
# ---------------------------------------------------------------- the good time
@shot('s13', at('worst flyer') - .10, two=False)
def s13(T, u, d):                                   # a loop, a wobble, the chimney
    rooftop('day', T); k = ramp(u, 0, 1.02); x = mix(-2.4, 3.05, k); z = 1.75 + .55 * math.sin(k * 9) - .5 * k; hit = u - 1.02; f = .3 + .8 * math.sin(u * 30)
    if hit < 0: FY.pose(dict(STAND, x=DX + x, y=.1, z=z, yaw=1.45, flip=1.15 + .5 * math.sin(u * 8), roll=1.1 * math.sin(u * 6.5), ra=(2.4, .5 + .3 * math.sin(u * 30), .2, 0), la=(2.4, .5 - .3 * math.sin(u * 30), .2, 0), rl=(-.4 + .4 * math.sin(u * 22), .1, .5), ll=(-.4 - .4 * math.sin(u * 22), .1, .5), face='scream')); wingset(FY, .92, f, .95)
    else: s_ = 1.35 * ramp(hit, .35, .85) ** 2; FY.pose(dict(STAND, x=DX + 3.12, y=.15, z=1.05 - s_ + .02 * math.sin(hit * 50) * math.exp(-hit * 5), yaw=1.57, flip=.05, ra=(1.5, .9, .1, 0), la=(1.5, .9, .1, 0), rl=(.1, .5, .1), ll=(.1, .5, .1), face='sleep')); wingset(FY, .92, .7 - .5 * ramp(hit, .3, .7), .95)
    coaton(FY, False); stt(J, DX + 1.0, -1.3, .15, hy=mix(-.95, .85, ease(k)), hp=.16 * (1 - ramp(hit, .3, .8)), ra=mix((.1, .1, .3, 0), (1.75, .15, 1.75, 0), ease(ramp(hit, 0, .18))), la=mix((.1, .1, .3, 0), (1.75, .15, 1.75, 0), ease(ramp(hit, 0, .18))), cr=br(T), face='upsmile' if u < .5 else 'up' if hit < 0 else 'grit'); hornset(J); drift((DX + x - .4, -.1, z + .8), u - .2, (.4, -.2, -.6), 1); [drift((DX + 3.0, -.2, 2.3), hit - .04 * i, (.5 * math.cos(i * 1.7), -.35, .3 - .75 * hit), i) for i in range(5)] if hit > 0 else None
    cx = mix(.2, 2.15, ease(ramp(u, .1, 1.05))); cam((DX + cx, -7.3, 1.9), (DX + cx, 0, 2.15), 52, shake(u, 1.02, .10, 7) if hit > 0 else (0, 0, 0), key=.5, rim=.6); return dict(day=1, hit=.3 * math.exp(-max(0, hit) * 8) * (hit > 0))
@shot('s14', at('she toasted') - .10)
def s14(T, u, d):                                   # marshmallows on his horns
    attic('snight', hole=2, lamp=.9); r = ease(ramp(u, .75, 1.05)); b = ease(ramp(u, 1.10, 1.40)); J.pose(dict(STAND) | SITF | dict(x=AX - .62, y=-1.0, yaw=.32, ra=(.5, .0, .7, 0), la=(.5, .0, .7, 0), hy=.10, hp=.02, cr=br(T), face='calm' if u < .8 else 'side' if u < 1.3 else 'smile')); hornset(J); setem(HORN, 1.5 + .4 * math.sin(T * 9), '#FF5A2A')
    ra = mix(mix((.9, .0, .7, 0), (1.72, .52, .10, 0), r), (1.35, -.30, 1.70, 0), b); FY.pose(dict(STAND) | SITF | dict(x=AX + .86, y=-1.05, yaw=-.45, ra=ra, la=(.5, .1, .7, 0), hy=-.10 + .15 * b, hr=.06, ln=.12 + .05 * r * (1 - b), cr=br(T + 1), sd=-.12 * r * (1 - b), face='smile' if u < 1.05 else 'talk' if u < 1.5 and int(u * 10) % 2 else 'grin')); wingset(FY, .82, .25, .75); coaton(FY, False)
    P = [hornp(J, -1) + Vector((-.05, 0, .13)), hornp(J, 1) + Vector((.05, 0, .10))]; put('mallow', TR(P[0])); h_ = hold(FY, 'r') + Vector((-.02, -.10, .10))
    if u < 1.0 or True: q = P[1] if u < .98 else h_; o = cyl('m2', .095, .15, MATS['mmw'], None, tuple(q + Vector((0, 0, .05))), .04); fx(o); o = cyl('m3', .088, .05, MATS['mmt'], None, tuple(q + Vector((0, 0, .115))), .022); fx(o)
    lamp_at((AX - .6, -1.7, 1.95), 16, '#FF7A3A', .15); lamp_at((AX + .5, -2.6, 2.0), 22, '#FFC890', .4); fall((AX + 1.62, -.7, 1.75), u - .2, 1.7, 2); fsign(82, FY, pop(u, .15), h=.26, up=.72); cam((AX + .02, -5.35 + .12 * u, 1.35), (AX + .06, 0, 1.42), 48, key=.75, rim=.5); return dict(glow=.8, warm=.15)
def fly2(u, x, z, base, fj, ff, sway=1.):
    """she carries him by both hands"""
    b = .10 * math.sin(u * 8) * sway; FY.pose(dict(STAND, x=base + x, y=-.55, z=z + 1.18 + b, yaw=.10, flip=.55, ra=(1.35, .10, .10, 0), la=(1.35, .10, .10, 0), rl=(-.35 + .15 * math.sin(u * 9), .06, .55), ll=(-.35 - .15 * math.sin(u * 9), .06, .55), hp=.20, face=ff)); wingset(FY, .66, .30 + .75 * math.sin(u * 26), 1.0); coaton(FY, True)
    J.pose(dict(STAND, x=base + x + .02, y=-1.12, z=z + b * .7, yaw=.05, ra=(3.02, .10, .05, 0), la=(3.02, .10, .05, 0), rl=(.35 * math.sin(u * 13), .10, .5), ll=(-.35 * math.sin(u * 13), .10, .5), sd=.06 * math.sin(u * 6), hp=.03, face=fj)); hornset(J)
@shot('s15', at('she took me') - .10, two=False)
def s15(T, u, d):                                   # up
    rooftop('sunset', T); z = .05 + .85 * ease(ramp(u, .1, 1.2)); fly2(T, .0 + .15 * math.sin(u * 5), z, DX, 'wide', 'grin'); fall((DX + .9, -1.2, 2.6), u, 2.4, 4); cam((DX - .3, -7.5, 1.6 + .2 * u), (DX, 0, 2.35 + .25 * u), 53, key=.6, rim=.8); return dict(day=1, warm=.2)
@shot('s16', MK['f3'][0] - .06, two=False)
def s16(T, u, d):                                   # "I've totally got this!"
    mood('sunset'); inside(1.15); SUN.data.energy = 3.6; town2(DX, .75, .16, '#FFB9A0', (-1.6 * u + 1.2, -2.0, -.4 - .5 * math.sin(u * 3))); put('droof', TR(DX + 5 - 7 * u, 2., -5.2)); z = 1.4; fly2(T, .22 * math.sin(u * 4), z, DX, 'wide' if u < .6 else 'scream', 'grin'); FY.pose(dict(STAND, x=DX + .22 * math.sin(u * 4), y=-.55, z=z + 1.18 + .1 * math.sin(T * 8), yaw=.10, flip=.50, ra=(1.35, .10, .10, 0), la=(1.35, .10, .10, 0), rl=(-.35, .06, .55), ll=(-.35, .06, .55), hp=.30, face=tk(T, *MK['f3'], 'grin', 'talk'))); [drift((DX - .9 + .7 * i, .2, 4.0), u * 1.3 - .1 * i, (-1.6, -.3, -.3 - .2 * i), i + 3) for i in range(3)]
    fsign(61, FY, pop(u, .05), h=.30, up=.50, o=(.0, .10)); cam((DX + .15 + .06 * math.sin(T * 7), -6.2, 2.35), (DX + .05, 0, 3.02 + .05 * math.sin(T * 9)), 49, key=.65, rim=.7); return dict(day=1, warm=.15)
def swing(T, k): sheets(T, 1. + k)
@shot('s17', MK['f3'][1] + .10, two=False)
def s17(T, u, d):                                   # the washing line
    v = u - .34; rooftop('sunset', T, wind=1.); v > 0 and swing(T, 1.6 * math.exp(-v * 4)); q = ramp(u, -.15, .34); fly2(T, mix(3.4, .15, q), mix(1.55, .10, q), DX, 'scream', 'scream', .5)
    for a in (FY, J): a.root.matrix_basis = TR(0, mix(-.4, 1.42, q) if v < 0 else 1.42 + .3 * min(v, .3), 0) @ a.root.matrix_basis
    v > .02 and [drift((DX + .2, .2, 2.6), v - .02 * i, (1.3 * math.cos(i * 1.3), -.8, 1.0 + .6 * math.sin(i * 2) - 1.6 * v), i) for i in range(8)]; cam((DX + .3, -6.3, 1.8), (DX + .15, 0, 2.15), 49, shake(u, .34, .14, 7) if v > 0 else (0, 0, 0), key=.6, rim=.7); return dict(day=1, warm=.2, hit=.4 * math.exp(-max(0, v) * 8) * (v > 0))
@shot('s18', at('and we hit') - .04)
def s18(T, u, d):                                   # hanging there, side by side, in the laundry
    rooftop('sunset', T, washing=False); put('dsheets', TR(DX, 0, 0)); sheets(T, .5); w = .05 * math.sin(u * 4) * math.exp(-u * .6)
    for a, x, y, r, f in ((J, -.72, .62, w, 'blank'), (FY, .78, .62, -w, 'sadsmile' if u < .55 else 'grin' if u < 2 else 'blink')): a.pose(dict(STAND, x=DX + x, y=y, z=.62 + .03 * math.sin(u * 3 + x), yaw=-.25 * (1 if x > 0 else -1), roll=r * 2, ra=(2.9, .35, .55, 0), la=(2.9, .35, .55, 0), rl=(.2 + .15 * math.sin(u * 5 + x), .05, .4), ll=(.0 - .15 * math.sin(u * 5 + x), .05, .5), hy=(.50 if x < 0 else -.50) * ease(ramp(u, .45, .75)), hr=.1 * (1 if x > 0 else -1), face=f if a is FY or u < .9 else 'sadsmile'))
    hornset(J); wingset(FY, .60, .2, .6); coaton(FY, True); m = MATS['sh0']; h = headp(J, up=.0); o = tube('sr', [(DX - 1.35, .22, 1.88), (DX - .95, .28, 1.98), (DX - .72, .30, 1.94), (DX - .3, .26, 1.86), (DX + .1, .22, 1.72)], [.10, .13, .14, .12, .08], m, 10); fx(o); fall((DX + .15, -.6, 3.0), u, 2.9, 1); fall((DX + 1.6, -.4, 2.8), u - .5, 2.7, 6)
    cam((DX + .05, -5.4 + .12 * u, 1.75), (DX + .05, 0, 2.05), 47, key=.65, rim=.7); return dict(day=1, warm=.2)
@shot('s19', at('nobody ever held') - .12)
def s19(T, u, d):                                   # on the wall, over the whole town
    rooftop('sunset', T, washing=False); s_ = ease(ramp(u, .35, .8)); SW = dict(z=.36, rl=(1.45, .08, 1.35), ll=(1.45, .08, 1.35), ln=.04)
    FY.pose(dict(STAND) | SW | dict(x=DX + .80, y=2.05, yaw=PI - .05, ra=(.1, .2, .4, 0), la=mix((.35, .1, .5, 0), (.12, .32, .10, 0), s_), hy=.25 * s_, hr=-.05, cr=br(T), face='smile')); wingset(FY, .46, .12, .55); coaton(FY, True); J.pose(dict(STAND) | SW | dict(x=DX - .80, y=2.05, yaw=PI + .05, ra=mix((.35, .1, .5, 0), (.12, .32, .10, 0), s_), la=(.2, .1, .4, 0), hy=-.30 * ease(ramp(u, .8, 1.1)), hr=.04, cr=br(T + 1), face='wide')); hornset(J)
    fall((DX + 1.75, 1.5, 1.95), u - .5, 1.6, 3); fsign(38, FY, pop(u, .1), h=.32, up=.74); cam((DX + .02, -3.6 + .15 * u, 2.35), (DX, 4, 2.55), 47, key=.55, rim=.6); return dict(day=1, warm=.2)
@shot('s20', at('she never let go') - .10)
def s20(T, u, d):                                   # his hand in hers
    rooftop('sunset', T, washing=False); stt(FY, DX + .78, -1.15, -.55, ra=(.42, .18, .35, 0), la=(.1, .1, .3, 0), hy=-.18, hr=.08, cr=br(T), face='smile' if u < .7 else 'blink'); wingset(FY, .44, .22, .75); coaton(FY, True); stt(J, DX - .72, -1.15, .55, la=(.42, .18, .35, 0), ra=(.1, .1, .3, 0), hy=.10, hp=-.10 * (1 - ease(ramp(u, .3, .6))), cr=br(T + 1), face='down' if u < .4 else 'shy'); hornset(J); fall((DX + 1.62, -.6, 2.35), u - .1, 2.2, 1); cam((DX + .03, -5.5 + .15 * u, 1.72), (DX + .02, 0, 1.92), 45, key=.65, rim=.8); return dict(day=1, warm=.25)
@shot('s21', ate('she never let go') + .16)
def s21(T, u, d):                                   # asleep back to back, one wing over him
    attic('snight', hole=2, lamp=.35); J.pose(dict(STAND) | SITF | dict(x=AX - .52, y=-1.1, yaw=-.85, ln=-.04, hp=-.20, hr=.10, cr=.5 * br(T * .6), ra=(.45, .0, .5, 0), la=(.45, .0, .5, 0), face='sleep')); hornset(J); FY.pose(dict(STAND) | SITF | dict(x=AX + .56, y=-1.02, yaw=.85, ln=-.04, hp=-.16, hr=-.10, cr=.5 * br(T * .6 + 1), ra=(.45, .0, .5, 0), la=(.45, .0, .5, 0), face='sleep')); wingset(FY, .34, .55, 1.0); coaton(FY, True); lamp_at((AX - .2, -3.4, 2.2), 70, '#FFC890', .4); fall((AX + .1, -1.6, 1.75), u + .3, 1.6, 2); fsign(20, FY, pop(u, .02), h=.26, up=.66); cam((AX, -5.2 + .2 * u, 1.45), (AX, 0, 1.30), 44, key=.6, rim=.6); return dict(glow=.6)
# ---------------------------------------------------------------- the coat
HK = Vector((AX - 1.0, -.95, 2.02))
@shot('s22', at('then i hung') - .12)
def s22(T, u, d):                                   # he only wanted to hang it up
    attic('dawn', hole=2, lamp=.7); g = ease(ramp(u, .15, .8)); stt(J, AX - .30, -.75, -.42, ra=mix((1.15, .05, .5, 0), (2.05, .02, .10, 0), g), la=mix((1.15, -.25, .6, 0), (.45, .02, .6, 0), g), hy=-.10, hp=.10 * g, cr=br(T), face='soft'); hornset(J); p = hold(J, 'r') + fwd(J, .16); put('coat', TR(p + Vector((0, 0, .04))) @ RZ(-.42) @ RY(.05 * math.sin(u * 6))); lamp_at((AX - .4, -3.0, 2.2), 40, '#FFD0A0', .4); u > .9 and drift(p + Vector((-.15, -.2, -.75)), u - .9, (-.1, -.05, -.65), 1); cam((AX - .55, -5.4 + .15 * u, 1.55), (AX - .66, 0, 1.62), 47, key=.7, rim=.5); return dict(glow=.5)
@shot('s23', at('the pockets were') - .10, two=False)
def s23(T, u, d):                                   # like a torn pillow
    attic('dawn', hole=2, lamp=.7); p = Vector((AX - .2, -1.2, 2.05)); stt(J, AX + .42, -.62, -.30, ra=(1.72, -.10, .20, 0), la=(1.0, -.20, 1.2, 0), hy=-.12, hp=mix(-.05, -.24, ease(ramp(u, .2, .5))), cr=br(T), face='wide' if u > .15 else 'soft'); hornset(J); p = hold(J, 'r') + fwd(J, .16); q = -.5 * math.exp(-u * 1.6) * math.sin(u * 9) * .3; put('coat', TR(p + Vector((0, 0, .04))) @ RZ(-.30) @ RY(q)); rg = np.random.default_rng(5); L = []
    for i in range(46):
        t = u - .10 - .028 * i
        if t < 0: continue
        s_ = -1 if i % 2 else 1; x = p.x + s_ * .19 * .95 + rg.uniform(-.06, .06); vx = rg.uniform(-.35, .35); z = p.z - .66 - .55 * t - 1.5 * t * t * rg.uniform(.6, 1.1); zz = max(z, .04 + .006 * i); k = min(t, .85); L.append((Vector((x + vx * k + .06 * math.sin(k * 9 + i), p.y - .18 - rg.uniform(0, .45) * k, zz)), 1.5 if z < zz else 2.2 * k + i, (0 if z < zz else 1.5 * math.sin(k * 5 + i)), i * 1.7, .92))
    feath3(L); lamp_at((AX - .3, -3.2, 2.2), 44, '#FFD0A0', .4); cam((AX - .32, -5.0 + .25 * u, 1.55), (AX - .06, 0, 1.12), 47, key=.7, rim=.5); return dict(glow=.5)
def floorf(n, cx, cy, r, seed=1):
    rg = np.random.default_rng(seed); feath3([(Vector((cx + r * rg.normal() * .55, cy + r * rg.normal() * .35, .035 + .004 * i)), 1.5, 0, rg.uniform(0, 6.28), .95) for i in range(n)])
@shot('s24', at("she'd been hiding") - .08)
def s24(T, u, d):                                   # so many
    attic('dawn', hole=2, lamp=.7); g = ease(ramp(u, .75, 1.05)); J.pose(dict(STAND, x=AX - .15, y=-1.05, z=-.34, yaw=.12 + .3 * g, rl=(1.35, .12, 2.55), ll=(1.35, .12, 2.55), ln=.10, ra=(.95, -.50, .95, 0), la=(.95, -.50, .95, 0), hy=.35 * g, hp=mix(-.28, .06, g), cr=br(T), face='down' if u < .8 else 'plead')); hornset(J); floorf(38, AX - .1, -1.75, 1.0); p = (hold(J, 'l') + hold(J, 'r')) / 2 + fwd(J, .06); feath3([(p + Vector((.10 * math.cos(i * 2.2), .05 * math.sin(i * 2.2) - .03, .06 + .02 * i)), 1.3 + .2 * math.sin(i), .4 * math.sin(i * 3), i * 1.3, .9) for i in range(6)]); lamp_at((AX - .2, -3.0, 2.0), 40, '#FFD0A0', .4); cam((AX - .2, -4.9 + .15 * u, 1.65), (AX - .08, 0, .98), 45, key=.7, rim=.6); return dict(glow=.5)
def asleep(T, k): FY.pose(dict(STAND) | SITF | dict(x=AX + .98, y=.10, yaw=PI - .42, ln=.20, sd=.06, hy=-.25, hp=-.30, hr=-.22, cr=.7 * br(T * .6), ra=(1.10, .10, .5, 0), la=(1.35, .25, .4, 0), face='sleep')); wingset(FY, k, .34 + .03 * math.sin(T * 1.6), .62); coaton(FY, False)
@shot('s25', at('she had nine') - .10)
def s25(T, u, d):                                   # he counts
    attic('dawn', hole=2, lamp=.45); asleep(T, NINE); b0 = at('nine left') - (T - u); fsign(9, None, pop(u, b0 - .05, .25), Vector((AX + .55, .1, 2.32)), h=.40); lamp_at((AX + .5, -2.6, 2.4), 90, '#FFD8B8', .4); cam((AX + .50 + .08 * u, -3.9 + .25 * u, 1.85), (AX + .70, .2, 1.22), 47, key=.8, rim=.5); return dict(glow=.4)
@shot('s26', at('after that') - .10)
def s26(T, u, d):                                   # and then never again
    attic('dawn', hole=2, lamp=.45); k = ease(ramp(u, .1, .5)); J.pose(dict(STAND, x=AX + .75, y=-.30, z=-.30, yaw=.35, rl=(1.35, .12, 2.55), ll=(1.35, .12, 2.55), ln=.05, ra=(.95, -.50, 1.15, 0), la=(.95, -.50, 1.15, 0), hy=mix(.55, -.05, ease(ramp(u, .9, 1.4))), hp=mix(-.04, -.14, ease(ramp(u, .9, 1.4))), cr=br(T), face='wide' if u < .9 else 'sad' if u < 1.5 else 'tear')); hornset(J); p = (hold(J, 'l') + hold(J, 'r')) / 2 + fwd(J, .10); feath3([(p + Vector((0, 0, -.02)), .35, .5, .2, 1.)]); lamp_at((AX + .2, -3.0, 2.2), 40, '#FFD0B0', .4); cam((AX + .40, -3.55 + .13 * u, 1.55), (AX + .80, 0, 1.42), 41, key=.75, rim=.7); return dict(glow=.4, cold=.1)
# ---------------------------------------------------------------- the lie.  the light of the first picture
BK = lambda T, a=1.: (-.62 + .03 * a * math.sin(T * 41), -.42, .55 + .04 * a * math.sin(T * 47), 0)
@shot('s27', at('so i told her') - .12)
def s27(T, u, d):
    rooftop('gold', T, washing=False); stt(J, DX + JX, JY, .62, hy=.08 - .5 * ease(ramp(u, 1.3, 1.6)), hp=.05, ra=BK(T), la=BK(T + 1), cr=br(T), face=tk(T, at('so i told her'), ate('all a joke'), 'angry', 'shout') if u < 1.72 else 'angry'); hornset(J); s_ = ease(ramp(u, .75, 1.2)); stt(FY, DX + .80, -1.12, -.48, hy=-.10, hr=.08 * (1 - s_), hp=.02 - .04 * s_, ra=mix((.62, -.42, 1.55, 0), (.05, .12, .25, 0), s_), la=mix((.62, -.42, 1.55, 0), (.05, .12, .25, 0), s_), cr=.01 + br(T + 1), face='smile' if u < .65 else 'soft' if u < 1.0 else 'plead' if False else 'blank'); wingset(FY, NINE, mix(.85, .15, s_), .85); coaton(FY, False); tcam(0., 0.); return dict(day=1, warm=.1)
@shot('s28', at('that i never even') - .08)
def s28(T, u, d):                                   # only we see his hands
    rooftop('gold', T, washing=False); stt(J, DX - .50, -2.0, PI - .35, ra=BK(T, 1.8), la=BK(T + 1, 1.8), hy=.05, cr=br(T)); hornset(J); stt(FY, DX + .62, .15, -.30, hy=-.02, hp=-.02, ra=(.05, .12, .25, 0), la=(.05, .12, .25, 0), cr=br(T + 1), face='blank' if u < .5 else 'sad' if u < 1.0 else 'tear'); wingset(FY, NINE, .15, .9); coaton(FY, False); cam((DX - .30, -5.8 + .1 * u, 1.62), (DX + .02, 0, 1.76), 45, key=.65, rim=.6); return dict(day=1, warm=.1)
@shot('s29', at('she believed me') - .12)
def s29(T, u, d):
    rooftop('gold', T, washing=False); stt(FY, DX + .20, -1.2, -.20, hy=.05 + .3 * ease(ramp(u, .8, 1.3)), hp=mix(.0, -.16, ease(ramp(u, .7, 1.2))), cr=.02 * ramp(u, .3, 1.) + br(T), ra=(.05, .10, .2, 0), la=(.05, .10, .2, 0), face='tear' if u < .8 else 'cry'); wingset(FY, NINE, mix(.75, .05, ease(ramp(u, .2, 1.))), .85); coaton(FY, False); cam((DX + .0, -4.7 + .22 * u, 1.90), (DX + .18, 0, 1.74), 41, key=.75, rim=.8); return dict(day=1, warm=.05)
@shot('s30', at('she flew home') - .10, two=False)
def s30(T, u, d):                                   # home is up there
    rooftop('gold', T, washing=False); k = ramp(u, 0, d); e = k ** 1.2; FY.pose(dict(STAND, x=DX + mix(.55, 1.75, e), y=mix(1.0, 21., e), z=mix(1.0, 7.6, e) + .16 * math.sin(u * 9), yaw=PI - .15, flip=.35, roll=.10 * math.sin(u * 7), ra=(-.2, .3, .2, 0), la=(-.2, .3, .2, 0), rl=(-.2, .05, .4), ll=(-.3, .05, .5), hp=-.15)); wingset(FY, NINE, .55 + .7 * math.sin(u * 27), 1.0); coaton(FY, False); stt(J, DX - .45, -1.7, PI - .10, hp=.10 + .10 * k, cr=br(T), ra=(BK(T, 1.2)), la=BK(T + 1, 1.2)); hornset(J); fall((DX + .9, -.4, 3.3), u - .35, 3.2, 2, .8); cam((DX - .15, -5.6, 1.9), (DX + .12, 2, 2.72), 49, key=.55, rim=.6); return dict(day=1, warm=.05)
# ---------------------------------------------------------------- silence
H1, H2 = ate('she flew home') + 1.38, ate('she flew home') + 1.86
def hfall(av, s, v, floor=.09):
    p = hornp(av, s); q = max(floor, p.z - 4.9 * v * v); x = p.x + s * .55 * min(v, .60); b = .16 * abs(math.sin((v - .60) * 11)) * math.exp(-(v - .60) * 7) if q <= floor else 0; put('horn1' if s < 0 else 'horn2', TR(x + s * .15 * ramp(v, .6, .9), p.y - .30 * min(v, .60), q + b) @ RY(s * min(v, .8) * 4.6) @ RX(1.0 * min(v, .8)))
@shot('s31', ate('she flew home') + .62, two=False)
def s31(T, u, d):
    rooftop('gold', T, washing=False); t = ease(ramp(T, H2 + .55, H2 + .85)); a = ramp(T, H1 - .12, H1); stt(J, DX, -1.35, .02, hp=mix(-.16, -.05, t) - .03 * a, hr=-.05 * a * (1 - ramp(T, H2 - .1, H2)), cr=br(T), ra=mix((.05, .08, .2, 0), (2.55, -.10, .85, 0), t), la=(.05, .08, .2, 0), face='tear' if T < H1 + .10 else 'side' if T < H2 + .15 else 'wide'); hornone(J, T < H1, T < H2)
    if T >= H1: hfall(J, -1, T - H1)
    if T >= H2: hfall(J, 1, T - H2)
    cam((DX, -6.4 + .12 * u, 1.55), (DX, 0, 1.72), 46, key=.65, rim=.8); return dict(day=1, cold=.1)
@shot('s32', at('and my horns fell') - .10)
def s32(T, u, d):                                   # there they are
    rooftop('gold', T, washing=False); k = ease(ramp(u, .3, .95)); put('horn1', TR(DX - .34, -2.75, .07) @ RY(-1.45) @ RZ(.5)); put('horn2', TR(DX + .28, -2.62, .07) @ RY(1.35) @ RZ(-.3)); J.pose(dict(STAND, x=DX, y=-1.35, z=mix(0, -.36, k), yaw=.0, rl=mix((-.04, .06, .05), (1.30, .14, 2.45), k), ll=mix((.06, .06, .05), (1.30, .14, 2.45), k), ln=mix(.05, .30, k), hp=-.10, ra=mix((.1, .1, .3, 0), (.85, -.02, .25, 0), k), la=(.3, .05, .5, 0), cr=br(T), face='down')); hornset(J, False); cam((DX + .05, -5.6 + .1 * u, .85), (DX, 0, 1.05), 44, key=.7, rim=.7); return dict(day=1, cold=.1)
@shot('s33', ate('my horns fell off') + .02)
def s33(T, u, d):                                   # too far away to see it
    rooftop('gold', T, washing=False); stt(J, DX, -.6, PI - .05, hp=.22, ra=(.05, .10, .2, 0), la=(.05, .10, .2, 0), cr=br(T)); hornset(J, False); put('horn1', TR(DX - .85, -.95, .08) @ RY(-1.45) @ RZ(.5)); put('horn2', TR(DX + .80, -.85, .08) @ RY(1.35) @ RZ(-.3)); [drift((DX - 2.4 + 1.2 * i, 1.0, 1.6 + .5 * i), u + .3 * i, (.55, -.3, .12), i) for i in range(4)]; cam((DX - .1, -6.0 - 1.1 * u, 1.75 + .25 * u), (DX, 2, 2.85 + .25 * u), 52, key=.5, rim=.8); return dict(day=1, warm=.1, hit=.4 * math.exp(-u * 5))
# ---------------------------------------------------------------- every morning
@shot('s34', at('but now every') - .06)
def s34(T, u, d):                                   # he wakes up without horns, and there is something at the window
    attic('dawn', hole=2, lamp=.12); w = ease(ramp(u, .45, .85)); J.pose(dict(STAND) | SITF | dict(x=AX + 1.05, y=-.35, yaw=mix(-.35, -1.15, w), ln=.05, ra=(.5, .0, .6, 0), la=(.5, .0, .6, 0), hy=mix(0, -.45, w), hp=mix(-.16, .10, w), cr=br(T), face='sad' if u < .4 else 'wide')); hornset(J, False); feath3([(Vector((AX + .10 + .16 * math.sin(u * 3.6), 1.55, max(1.05, 2.30 - .80 * u))), .25, .9 + .6 * math.cos(u * 3.6), .1, 1.25)]); lamp_at((AX + .3, -2.9, 2.2), 85, '#FFD6C0', .4); cam((AX + .55, -5.2 + .2 * u, 1.55), (AX + .55, 0, 1.50), 49, key=.65, rim=.6); return dict(glow=.5)
def sill(T, n, falling=None, sky='dawn', z=0., k=0.):
    attic(sky, hole=2, lamp=.10); L = [(AX - .72 + .18 * i, 1.90 + .03 * math.sin(i * 5), .985, .35 * math.sin(i * 7) + .3) for i in range(n)]; feathers(L); lamp_at((AX + .5, .4, 2.0), 20, '#FFD8C0', .4)
@shot('s35', at('white feather on') - .10)
def s35(T, u, d):                                   # eight, seven, six ..: one for each day
    N = 6; i = min(N - 1, int(u / d * N)); v = u - i * d / N; sky = ('dawn', 'day', 'gold', 'dawn', 'day', 'gold')[i]; n = 1 + i; sill(T, n); attic(sky, hole=2, lamp=.10) if sky != 'dawn' else None; p = Vector((AX - .72 + .18 * n, 1.88, 1.30)); f = ramp(v, 0, .22); feath3([(Vector((p.x + .10 * (1 - f), p.y, mix(1.38, .99, f))), mix(.6, 1.5, f), .8 * (1 - f), .3, 1.)]); fsign(8 - i, None, 1 + .35 * math.exp(-v * 10), Vector((AX, 1.9, 2.20)), h=.26); cam((AX + .02, -1.20 + .05 * i, 1.72), (AX - .02, 2., 1.36), 47, key=.6, rim=.4); return dict(day=float(sky != 'dawn'), glow=.4, hit=.2 * math.exp(-v * 14))
@shot('s36', at('she never stopped') - .12)
def s36(T, u, d):                                   # and he understands
    attic('gold', hole=2, lamp=.10); k = ease(ramp(u, .3, 1.0)); stt(J, AX + .02, .55, .08, hp=mix(-.20, .04, k), ra=(.95, -.55, 1.40, 0), la=(.95, -.55, 1.40, 0), cr=br(T) - .015 * math.sin(PI * ramp(u, .8, 1.3)), face='down' if u < .55 else 'tear' if u < 1.35 else 'tearsmile'); hornset(J, False); p = (hold(J, 'l') + hold(J, 'r')) / 2 + fwd(J, .10); feath3([(p + Vector((0, 0, .02)), PI, .25, .1, 1.05)]); sillf = [(AX - .72 + .18 * i, 1.90, .985, .35 * math.sin(i * 7) + .3) for i in range(8)]; feathers(sillf); lamp_at((AX + .3, -1.8, 2.3), 75, '#FFE6D4', .4); cam((AX - .05, -2.75 + .16 * u, 1.92), (AX + .02, 0, 1.86), 42, key=.75, rim=.9); return dict(day=1, glow=.4, warm=.1)
@shot('s37', at('today was number') - .12)
def s37(T, u, d):                                   # the last one
    attic('sunset', hole=2, lamp=.10); feathers([(AX - .72 + .18 * i, 1.90 + .03 * math.sin(i * 5), .985, .35 * math.sin(i * 7) + .3) for i in range(9) if i != 4]); lamp_at((AX + .5, .4, 2.0), 26, '#FFD8C0', .4); f = EZ['io'](ramp(u, .0, .95)); x = AX; feath3([(Vector((x + .22 * math.sin(u * 5) * (1 - f), 1.80, mix(2.0, .99, f))), mix(.4, 1.5, f), .9 * math.cos(u * 5) * (1 - f), .3, 1.15)]); n = 1 if u < 1.0 else 0; fsign(n, None, 1 + .45 * math.exp(-max(0, u - 1.) * 9) * (u >= 1.), Vector((AX, 1.9, 1.98)), h=.26); cam((AX + .02, -.85 + .14 * u, 2.05), (AX + .02, 2., 1.18), 44, key=.55, rim=.4); return dict(glow=.4, warm=.1)
# ---------------------------------------------------------------- tonight
@shot('s38', at('and i know faye') - .10, two=False)
def s38(T, u, d):                                   # not one feather left, one umbrella
    porch('snight', T); a0 = at("she'll try") - (T - u); o = ease(ramp(u, .15, .45)); hop = ramp(u, a0 + .55, a0 + 1.75); jy = -1.2 - 1.5 * ease(ramp(u, a0, a0 + .5)); wk = walk(u * 11, .42) if a0 < u < a0 + .5 else {}
    stt(FY, QX + .35, jy, -.10, **(wk | dict(ra=mix((1.0, .02, 1.2, 0), (1.05, -.02, 1.45, 0), o), la=mix((.2, .1, .4, 0), (.7, -.2, 1.5, 0), o), z=.10 * math.sin(PI * ramp(u, a0 + .55, a0 + .8)) + .55 * ease(ramp(u, a0 + .8, d)))), hy=-.04, hp=-.03, hr=.05, face='sadsmile' if u < .3 else 'soft' if u < a0 else 'grin'); wingset(FY, 0., -.75 + .15 * math.sin(u * 24) * (u > a0), .2); coaton(FY, True); p = hold(FY, 'r'); umb('umr', p, up=(.05 * math.sin(u * 5), 0, 1), sc=mix(.35, 1., o)); q = hold(FY, 'l') + fwd(FY, .12); put('lantern', TR(q + Vector((0, 0, -.02)))); lamp_at(q + Vector((0, -.15, .1)), 26, '#FFC070', .15); cam((QX - 2.5 + .25 * u, -7.5, 1.50), (QX + .95 + .12 * u, 0, 2.30), 52, key=.7, rim=.8); return dict(glow=.9)
@shot('s39', at('so i put every') - .10, two=False)
def s39(T, u, d):                                   # one more
    rooftop('snight', T, matts=True, fairy=.9, washing=False); f = ramp(u, .50, .85); th = ease(ramp(u, .38, .56)); w = walk(u * 11, .45 * (1 - ramp(u, .3, .45)), False); x = mix(-1.75, -.62, ease(ramp(u, 0, .45))); stt(J, DX + x, -.9, 1.15, **w, ra=mix((2.75, .10, .35, 0), (1.45, .05, .1, 0), th), la=mix((2.75, .10, .35, 0), (1.45, .05, .1, 0), th), ln=.05 + .2 * th * (1 - ramp(u, .8, 1.1)), face='grit'); hornset(J, False); J.root.matrix_basis = TR(0, 0, .60) @ J.root.matrix_basis; hp_ = headp(J, up=.55); p0 = Vector((hp_.x + .25, -.9, hp_.z)); p1 = Vector((DX + 1.05, -1.0, .78)); p = p0.lerp(p1, f); p.z += .5 * math.sin(PI * f); b = .10 * math.exp(-max(0, u - .85) * 9) * math.sin((u - .85) * 30) * (u > .85); put('matt', TR(p.x, p.y, p.z + b) @ RY(.55 * math.sin(PI * f))); dusty((DX + 1.0, -1.2, .70), u - .85, 12, 3, 1.1, .6, .2); cam((DX + .1, -7.0, 1.95), (DX + .05, 0, 1.95), 48, shake(u, .85, .05, 8) if u > .85 else (0, 0, 0), key=.65, rim=.7); return dict(glow=.7)
@shot('s40', at('on my roof', 0) - .06)
def s40(T, u, d):                                   # every mattress in town
    rooftop('snight', T, matts=True, fairy=1., washing=False); put('matt', TR(DX + 1.0, -1.0, .76) @ RZ(.12)); stt(J, DX - .35, -1.1, .15, z=.60, hp=.12, ra=(-.35, .55, 1.6, 0), la=(-.35, .55, 1.6, 0), cr=br(T), face='upsmile'); hornset(J, False); cam((DX + .2 - .1 * u, -7.9 + .3 * u, 2.9), (DX, 0, 2.0), 50, key=.6, rim=.7); return dict(glow=.8)
def far(T, x, z, s, y=9.):                           # her, a long way up, under the umbrella, with the lantern
    FY.pose(dict(STAND, x=DX + x, y=y, z=z, yaw=-.1 + .15 * math.sin(T), size=s, ra=(1.05, -.02, 1.45, 0), la=(.7, -.2, 1.5, 0), rl=(.25 * math.sin(T * 5), .08, .4), ll=(-.25 * math.sin(T * 5), .08, .4), face='grin')); wingset(FY, 0., -.75, .2); coaton(FY, True); umb('umr', (0, 0, 0)); G['umr'][0].matrix_basis = TR(hold(FY, 'r')) @ RY(.10 * math.sin(T * 1.6)) @ Matrix.Scale(s, 4) @ TR(0, 0, 1.22); q = hold(FY, 'l') + fwd(FY, .14 * s); fx(sph('lu', .15 * s, MATS['lang'], None, tuple(q))); lamp_at(q + Vector((0, -.4, .1)), 130 * s, '#FFC070', .2)
@shot('s41', at('this time') - .12)
def s41(T, u, d):                                   # a small warm light comes down through the clouds
    rooftop('snight', T, matts=True, fairy=1., washing=False); k = ease(ramp(u, .1, .7)); far(T, 1.25 + .15 * math.sin(T * 1.2), 6.55 - .42 * u, 1.0, 7.); stt(J, DX - .35, -1.6, .10, z=.60, hp=.30, hy=.06, ra=mix((.1, .1, .3, 0), (2.25, .55, .25, 0), k), la=mix((.1, .1, .3, 0), (2.25, .55, .25, 0), k), cr=br(T), face='upsad' if u < .6 else 'upsmile'); hornset(J, False); cam((DX - .1, -7.6 + .1 * u, 1.45), (DX + .05, 0, 3.05), 55, key=.65, rim=.8); return dict(glow=.9)
@shot('s42', at("and i'll tell her", 0) - .30)
def s42(T, u, d):                                   # the same spot, the same camera
    rooftop('snight', T, matts=True, fairy=1., washing=False); q = T - TOTAL; stt(J, DX + JX, JY, mix(.20, .50, ease(ramp(u, .2, .9))), z=.60, hy=.12, hp=mix(.22, -.03, ease(ramp(u, .9, 1.7))), ra=mix((.62, -.42, 1.55, 0), (-.10, .06, .15, 0), ease(ramp(q, -.9, -.1))), la=mix((.62, -.42, 1.55, 0), (-.10, .06, .15, 0), ease(ramp(q, -.9, -.1))), cr=.01 + br(T), face='upsmile' if u < 1.0 else 'sadsmile' if q < -.45 else 'sad'); hornset(J, False); p = Vector((DX + 1.0 - .1 * u, 6.0, 5.55 - .22 * u)); lamp_at((DX + 1.2, -.9, 3.6), 24 + 22 * u / d, '#FFC070', .3); tcam(.60, 0.); drift((DX + .9, -1.5, 3.9), u, (-.12, -.05, -.62), 3); return dict(glow=.8, warm=.1)
def cover():                                         # her thin wings, his horns
    rooftop('gold', 3.1, washing=False); stt(FY, DX + .80, -1.75, PI - .30, hy=.45, hp=-.04, face='sad', ra=(.05, .12, .25, 0), la=(.05, .12, .25, 0)); wingset(FY, NINE, .92, .62); coaton(FY, False); stt(J, DX - .70, -1.05, .40, hy=.12, hp=-.02, face='tear'); hornset(J); drift((DX + .02, -2.0, 1.75), .5, (0, 0, -.3), 4, 1.1); cam((DX + .04, -6.6, 1.80), (DX + .04, 0, 2.0), 45, key=.7, rim=.8); return dict(day=1, warm=.1)
if __name__ == '__main__': main()
