"""The 10 s fight.  python3 fight.py anim|still t,t,..|render a b   (24 fps, frame numbers a..b-1)"""
import sys, os, json, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scene import *
FPS = 24; CUTS = [('A', 0.), ('B', 1.6), ('C', 2.5), ('D', 4.5), ('E', 5.62), ('F', 6.75), ('G', 7.5)]; END = 10.
EZ = dict(io=ease, lin=lambda x: x, out=lambda x: 1 - (1 - clamp(x)) ** 3, inn=lambda x: x ** 3, inq=lambda x: x * x, back=lambda x: 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2, hold=lambda x: 0.)
def mix(a, b, k): return tuple(p + (q - p) * k for p, q in zip(a, b)) if isinstance(a, tuple) else (a if k < .5 else b) if isinstance(a, str) else a + (b - a) * k
def keys(u, K):
    """K = [(time, pose dict, ease into it)]; a pose keeps what it does not mention"""
    cur = {}; full = []
    for t, d, *e in K: cur = dict(cur, **d); full.append((t, cur, e[0] if e else 'io'))
    if u <= full[0][0]: return dict(full[0][1])
    for (t0, a, _), (t1, b, e) in zip(full[:-1], full[1:]):
        if u < t1: k = EZ[e]((u - t0) / (t1 - t0)); return {q: mix(a.get(q, b[q]), b[q], k) for q in b}
    return dict(full[-1][1])
J = Jake(); W = Warden()
STAND = dict(ra=(.35, .22, .5, .35), la=(.15, .22, .45, 0), rl=(-.25, .12, .25), ll=(.28, .12, .2), cr=.03, ln=.08, tw=0., sd=0., hy=0., hp=0., hr=0., roll=0., flip=0.)
GUARD = dict(ra=(.95, -.25, .75, .35), la=(1.0, -.35, .7, 0), rl=(-.5, .18, .55), ll=(.6, .15, .7), cr=.12, ln=.22, tw=-.25)
W0 = dict(ra=(.55, .12, 1.0), la=(.95, .02, .55), rl=(-.22, .08, .12), ll=(.24, .08, .2), ln=.10, cr=.04, tw=0., sd=0., hy=0., hp=0., hr=0., fire=1.)
HX = -1.0
WY = 2.6
def shake(t, t0, amp=.12, dec=5.5):
    u = t - t0; return (0, 0, 0) if u < 0 else tuple(amp * math.exp(-u * dec) * math.sin(u * w + p) for w, p in ((71, .3), (83, 1.9), (97, .8)))
def cam(eye, tgt, fov, sh=(0, 0, 0), **kw): camera(tuple(a + b for a, b in zip(eye, sh)), tuple(a + b * .5 for a, b in zip(tgt, sh)), fov, **kw)
def L3(a, b, k): return tuple(p + (q - p) * k for p, q in zip(a, b))
def trail(f, u, n=9, dt=.011, a=.55, b=1.66, m=CYT):
    """ribbon through the last blade positions; f(u) poses Jake"""
    A, B = [], []
    for i in range(n, -1, -1): J.pose(f(u - i * dt)); p, q = J.tip(a + .0 * i, b); w = 1 - (i / n) ** 1.4; mid = q; A.append(mid + (p - mid) * w); B.append(q)
    ribbon(A, B, m)
def state(t):
    """poses everything for time t, returns what the post pass needs"""
    clear_fx(); nm, t0 = [c for c in CUTS if c[1] <= t + 1e-6][-1]; u = t - t0; post = dict(shot=nm, u=round(u, 4)); hideR = nm == 'C'
    for o in SIDE[1]: o.hide_render = hideR
    MOON.scale = (1.75,) * 3 if nm == 'E' else (1.,) * 3
    for o in W.parts: o.hide_render = nm in 'BE'
    W.li.hide_render = nm in 'BE'; W.eyes[0].hide_render = nm in 'BE'
    if nm == 'A':
        w = keys(u, [(0, dict(W0, y=WY + .7, fire=.06, hp=-.55, ln=.2)), (.35, dict(fire=.06)), (.42, dict(fire=1.9), 'out'), (.62, dict(fire=1.05, hp=.02, ln=.08)), (.78, dict(y=WY + .55, ll=(.75, .08, .9), rl=(-.1, .08, .1), sd=.05)), (.98, dict(y=WY, ll=(.3, .08, .25), rl=(-.35, .08, .3), sd=0., cr=.12, ln=.18), 'inn'), (1.25, dict(cr=.05, ln=.10))]); W.pose(dict(w, x=.45, fire=w['fire'] * (1 + .06 * math.sin(t * 31))))
        J.pose(keys(u, [(0, dict(STAND, x=HX, y=-2.3, yaw=PI - .12, face='calm', glow=0.)), (.98, dict(z=0.)), (1.04, dict(z=.07)), (1.12, dict(z=0.)), (1.14, dict(glow=0.)), (1.2, dict(glow=1.7), 'out'), (1.42, dict(GUARD, glow=1., ra=(.55, .55, .5, .55), yaw=PI - .3))]))
        st = WY - .35; puffs((.85, st, 0), u - .98, 11, 2, 1.5); debris((.85, st, .05), u - .98, 12, 3, 3.4, s=.6); cracks((.85, st), clamp((u - .98) / .08), 2, 1.1)
        cam(L3((-.35, -6.9, 1.15), (-.25, -6.3, 1.0), ease(u / 1.6)), (.02, .6, 2.2), 52, shake(u, .98, .10)); post['glow'] = .8
    if nm == 'B':
        k = ease(u / .45); J.pose(keys(u, [(0, dict(STAND, x=HX, y=-2.3, yaw=PI, face='calm', glow=1., ra=(.5, -.1, .7, .4), hp=-.12, ln=.10)), (.36, dict(ra=(.98, -.52, .62, .14), hp=.0, face='angry'), 'back'), (.9, dict(ra=(1.0, -.52, .62, .12), hp=-.05))])); p = dict(J=1)
        cam(L3((HX + .42, .35, 1.62), (HX + .30, .05, 1.62), ease(u / .9)), (HX - .02, -2.3, 1.63), 34, key=.8, rim=1.3, keyside=-1.4)
    if nm == 'C':
        w = keys(u, [(0, dict(W0, y=WY, ra=(1.0, -.32, .7), la=(1.0, -.32, .7), pd=.9)), (.62, dict(ra=(2.75, -.30, .75), la=(2.75, -.30, .75), pd=2.75, ln=-.30, cr=.0, hp=.1, rl=(-.35, .1, .25), ll=(.5, .1, .4)), 'io'), (.88, dict(pd=2.95, ln=-.38, fire=1.35)), (1.05, dict(ra=(.95, -.36, .15), la=(.95, -.36, .15), pd=-.36, ln=.52, cr=.22, hp=-.1, rl=(-.55, .1, .5), ll=(.7, .1, .9), fire=1.6), 'inn'), (1.16, dict(ln=.58, cr=.26)), (2., dict(ln=.52, cr=.22, fire=1.1))]); W.pose(w)
        J.pose(keys(u, [(0, dict(GUARD, x=0., y=-1.35, z=0., yaw=PI, face='angry', glow=1.)), (.78, dict(cr=.16)), (.92, dict(cr=.34, ln=.45, rl=(-.2, .2, 1.1), ll=(.9, .2, 1.3), la=(-.7, .5, .3, 0)), 'io'), (1.02, dict(z=1.0, y=-1.25, cr=.0, ln=.0, rl=(-.2, .1, .3), ll=(.1, .1, .2), la=(1.6, .7, .4, 0), ra=(.4, .9, .5, .5)), 'out'), (1.34, dict(z=2.55, y=-.95, rl=(1.6, .2, 1.7), ll=(1.2, .2, 1.9), ln=.35, flip=0.), 'out'), (1.72, dict(z=.62, y=-.42, rl=(.9, .2, 1.2), ll=(-.1, .2, 1.1), cr=.28, ln=.45, la=(-.9, .6, .3, 0), face='grit'), 'inq'), (1.84, dict(z=.60, cr=.38)), (2., dict(z=.64, cr=.24, y=-.35))]))
        c = (0., -1.75, .15); puffs(c, u - 1.05, 16, 5, 2.4, .9, 1.35); debris(c, u - 1.05, 30, 6, 7.2, s=1.15); cracks((c[0], c[1]), clamp((u - 1.05) / .06), 7, 2.0); sparks(c, u - 1.05, 20, 8, 9., mat('emb', '#FFB347', emis=7., ecol='#FF8A24'))
        cam(L3((10.8, -1.7, 1.35), (10.2, -1.5, 1.25), ease(u / 2.)), (0, .92, 2.3), 53, shake(u, 1.05, .42, 5.)); post['lines'] = 0
    if nm == 'D':
        w = dict(W0, y=WY, ra=(.95, -.36, .15), la=(.95, -.36, .15), pd=-.36, ln=.50, cr=.22, rl=(-.55, .1, .5), ll=(.7, .1, .9)); w = keys(u, [(0, dict(w, hp=-.1, fire=1.)), (.35, dict(hp=.18, fire=1.5)), (.75, dict(hp=.42, ln=.42)), (1.12, dict(hp=.62, ln=.30))]); W.pose(w); mid, d = W.pd
        r = clamp(u / .62); run = 11.5 * u; sw = math.sin(run * 1.55); P = mid + d * (2.35 - 2.35 * r); up = clamp((u - .62) / .5)
        base = dict(x=P.x, y=P.y, z=P.z + .10, yaw=PI, face='shout', glow=1., ln=.55, cr=.06, ra=(-.9, .55, .3, .2), la=(1.0 * sw, .2, 1.1, 0), rl=(1.1 * sw + .25, .05, .9 - .7 * sw), ll=(-1.1 * sw + .25, .05, .9 + .7 * sw), tw=.2 * sw)
        if u > .62: q = EZ['out'](up); base = dict(base, y=P.y - .55 * q, z=P.z + .1 + 3.4 * q, ln=.55 - .75 * ease(up * 1.6), rl=mix((1.3, .1, 1.9), (-.35, .1, .5), ease(up * 1.4)), ll=mix((-.8, .1, .2), (.3, .1, .8), ease(up * 1.4)), ra=mix((-.9, .55, .3, .2), (2.7, .2, .5, .2), ease(up * 1.5)), la=mix((.6, .2, 1., 0), (2.6, .2, .5, 0), ease(up * 1.5)), tw=0.)
        J.pose(base); hz = base['z']; eye = L3((2.75, -4.1, 1.0), (2.35, -3.6, .75), ease(u / 1.1)); cam(eye, (.0, .1 + .5 * r, max(1.55, hz * .62 + .75)), 54, shake(u, .62, .08), keyside=.6)
        [puffs(tuple(mid + d * (2.35 - 2.35 * clamp(s_ / .62)) + Vector((0, 0, .1))), u - s_, 5, int(s_ * 90), .5, .3, .4) for s_ in (.02, .22, .42, .62)]; post['lines'] = .8 if u < .62 else .4
        cracks((0, -1.75), 1., 7, 2.0)
    if nm == 'E':
        k = u / 1.13; z = 5.35 + .55 * math.sin(k * PI * .72); p = keys(u, [(0, dict(STAND, x=0., y=.6, yaw=-.55, face='angry', glow=.8, ra=(2.3, .5, .25, -.85), la=(1.0, .7, .6, 0), rl=(1.25, .12, 1.7), ll=(.25, .1, 1.2), ln=-.12, roll=.10)), (.62, dict(yaw=-.18, glow=1., rl=(1.45, .15, 1.95), ll=(.35, .1, 1.5), ln=-.32, ra=(2.75, .42, .2, -1.3), la=(1.25, .55, .8, 0), roll=-.04), 'out'), (.9, dict(yaw=-.10, glow=2.2, face='shout', ln=-.40), 'inq'), (1.13, dict(ln=-.2, glow=2.0, ra=(2.9, .25, .3, -1.5)))]); J.pose(dict(p, z=z))
        d_ = Vector((18, 94.4, 56.6)).normalized(); q = Vector((0, .6, z + .95)) - d_ * (5.7 - .6 * ease(k)); cam(tuple(q), (-.16, .6, z + 1.25), 46, key=1.1, rim=1.4); post['glow'] = 1.2
    if nm == 'F':
        T0 = .125; HOLD = 4 / 24; v = u if u < T0 else T0 + max(0, u - T0 - HOLD); hit = T0 <= u < T0 + HOLD + 1e-6
        fj = lambda s_: keys(s_, [(0, dict(STAND, x=.1, y=.45, z=3.6, yaw=PI, face='shout', glow=1.6, ra=(3.0, -.28, .3, .1), la=(2.9, -.36, .3, 0), rl=(.9, .15, 1.5), ll=(.2, .1, 1.2), ln=-.25)), (T0, dict(z=2.05, ln=.35, ra=(1.7, -.30, .12, -.12), la=(1.7, -.36, .2, 0)), 'lin'), (T0 + .13, dict(z=.0, y=.15, ln=.95, cr=.26, ra=(.35, -.2, .1, -.25), la=(.35, -.3, .2, 0), rl=(1.0, .25, 1.5), ll=(-.3, .25, 1.0), glow=1.2), 'lin'), (.5, dict(cr=.30, ln=.98))])
        W.pose(keys(v, [(0, dict(W0, y=WY - .3, ra=(1.2, .5, .6), la=(1.3, .5, .5), pd=.15, ln=.0, hp=.5, fire=1.5)), (T0, dict(hp=.2, ln=-.02)), (T0 + .1, dict(ln=-.28, hp=.45, fire=2.4, cr=.1), 'out'), (.5, dict(ln=-.2, fire=.8))])); trail(fj, v, 11, .012); J.pose(fj(v)); c = (.1, WY - 1.05, 2.4)
        if u >= T0: sparks(c, v - T0 + .02, 44, 12, 11., life=.55)
        puffs((.1, .1, 0), v - T0 - .13, 13, 9, 1.8, .7); post['impact'] = int(round((u - T0) * 24)) if hit else -1; post['glow'] = 1.3
        cam((-3.9, -4.6, 1.25), (-.05, 1.35, 2.4), 54, shake(v, T0, .34, 6.) if not hit else (0, 0, 0), keyside=.5); post['c'] = 1
    if nm == 'G':
        TB = .92; jy = -1.5 - 1.25 * EZ['out'](u / .55)
        J.pose(keys(u, [(0, dict(STAND, x=.12, y=0., yaw=.22, face='calm', glow=1.1, cr=.29, ln=.62, ra=(-.5, 1.15, .15, .2), la=(.9, .25, .5, 0), rl=(1.35, .28, 1.75), ll=(-.35, .3, 1.15), hp=-.35)), (.55, dict(cr=.31, ln=.66)), (TB, dict(cr=.29, glow=1.)), (TB + .10, dict(ln=.60, face='calm')), (1.62, dict(cr=.02, ln=.03, ra=(.25, .42, .3, .1), la=(.05, .14, .2, 0), rl=(-.12, .1, .1), ll=(.16, .1, .12), hp=.0, yaw=.16)), (1.80, dict(face='smirk', hr=.08, glow=1.)), (1.95, dict(glow=1.)), (2.06, dict(glow=0.)), (2.5, dict(hp=.03))]) | dict(y=jy))
        w = dict(W0, y=WY - .2, ra=(.5, .45, .4), la=(.6, .45, .3), pd=-.1, ln=-.10, hp=.18, fire=.8 + .5 * (math.sin(u * 67) > .2)); W.pose(w); c = (0, WY - .2, 1.9)
        if u < TB:                                                    # a thin line of light, top to bottom
            k = ease(u / .5); [fx(box('slit', (.05 + .03 * math.sin(u * 40), .05, h * k), CYW, None, (-.02, y, z), 0)) for h, y, z in ((1.25, WY - .72, 2.15), (.8, WY - .68, 3.2), (.8, WY - .62, 1.05))]
        else:
            v = u - TB; bpy.context.view_layer.update(); rg = np.random.default_rng(21); MW = [(o, o.matrix_world.copy()) for o in W.parts]; HC = W.head.matrix_world.copy()
            for o, M in MW:
                p = M.translation; hd = o.parent is W.head; r1, r2, r3 = rg.uniform(-1, 1, 3); sx = 1 if p.x > 0 else -1
                if hd: continue
                y = Vector((sx * (1.2 + abs(r1)) * 1.5 * v, (1.0 + r2) * .9 * v, (2.6 + 1.5 * r3) * v - 6.8 * v * v)); q = p + y; fl = .18; sp = 1.
                if q.z < fl: q.z = fl; sp = .35
                o.matrix_world = TR(q) @ Matrix.Rotation((v if sp == 1. else min(v, .75)) * (2.5 + 2 * r1), 4, Vector((r2, r3, .4)).normalized()) @ TR(-p) @ M if False else TR(q) @ Matrix.Rotation(min(v, .8) * (2.5 + 2 * r1), 4, Vector((r2 + .01, r3, .4)).normalized()) @ M.to_3x3().to_4x4()
            # the lantern head drops, bounces and rolls up behind him
            h0 = HC.translation; T1 = .62; y0, z0 = h0.y, h0.z
            if v < T1: hp_ = Vector((.55 * v / T1, y0 - 1.9 * v / T1, z0 + 1.6 * v - (z0 + 1.6 * T1 - .45) * (v / T1) ** 2)); a = v * 5
            else: s_ = v - T1; q = 1 - math.exp(-s_ * 2.6); hp_ = Vector((  .55 + .85 * q, y0 - 1.9 - 1.55 * q, .45 + max(0, .55 * math.sin(clamp(s_ / .34) * PI)))); a = T1 * 5 + 3.4 * q
            Q = TR(hp_) @ RX(a) @ RZ(.4 * min(v, 1.2)) @ TR(0, 0, -.6); I = HC.inverted()
            for o, M in MW:
                if o.parent is W.head: o.matrix_world = Q @ (I @ M)
            f_ = clamp(1.15 - v * .9) * (.55 + .45 * (math.sin(v * 61) > -.1)) if v < 1.15 else 0.; setem(MATS['fire'], 6.5 * f_ + .02); W.li.matrix_world = TR(hp_ + Vector((0, -.7, .3))); W.li.data.energy = 240 * f_
            sparks(c, v, 60, 31, 10., life=.7); puffs((0, WY - .2, 0), v - .45, 15, 12, 2.6, .9, 1.4); debris(c, v, 20, 33, 6.5, m=MATS['arm2'], s=.8)
            if v < .16: post['flash'] = 1 - v / .16
        cracks((0, -1.75 + 3.2), 1., 7, 1.6); puffs((.12, -2.2, 0), u - .02, 10, 4, 1.3, .55, .8)
        cam(L3((.75, -7.4, .85), (.45, -7.0, 1.2), ease((u - .9) / 1.5)), L3((.10, -.6, 1.85), (.22, -1.4, 1.62), ease((u - .9) / 1.5)), 50, tuple(a + b for a, b in zip(shake(u, 0., .10), shake(u, TB, .26, 5.))), key=1.0); post['glow'] = 1.
    if nm != 'G' or u < .92: pass
    return post
def reset_parts():
    for o, M in REST: o.matrix_basis = M
REST = [(o, o.matrix_basis.copy()) for o in W.parts]; LI0 = W.li.matrix_basis.copy()
from bpy_extras.object_utils import world_to_camera_view as w2c
def scr(v): q = w2c(SC, CAM, Vector(v)); return [round(q.x, 4), round(1 - q.y, 4), round(q.z, 2)]
def shoot(t, path):
    reset_parts(); W.li.matrix_basis = LI0; p = state(t); bpy.context.view_layer.update(); M = J.sw.matrix_world; g_ = J.li.data.energy / 260; p['blade'] = [scr(M @ Vector((0, -.22, 0))), scr(M @ Vector((0, -1.66, 0))), round(g_, 2)]; p['bw'] = round(abs(scr(M @ Vector((0, -.9, .095)))[0] - scr(M @ Vector((0, -.9, -.095)))[0]) + abs(scr(M @ Vector((0, -.9, .095)))[1] - scr(M @ Vector((0, -.9, -.095)))[1]) * 1.78, 4)
    p['trail'] = [scr(v.co) for o in FX if o.name.startswith('rb') for v in o.data.vertices]
    SC.render.filepath = path; bpy.ops.render.render(write_still=True); return p
if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'still':
        w_, s_ = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 3 else (270, 6); setup(w_, w_ * 16 // 9, s_)
        for q in sys.argv[2].split(','): t = time.time(); shoot(float(q), f'st/{float(q):05.2f}.png'); print(q, round(time.time() - t, 1), flush=True)
    if mode == 'render':
        W_, spp, a, b, stp, mod = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]); setup(W_, W_ * 16 // 9, spp); SC.render.threads = int(sys.argv[8]) if len(sys.argv) > 8 else 2; os.makedirs('fr', exist_ok=True)
        TW = {'A', 'B', 'E'}
        for f in range(a, b):
            t = f / FPS; nm = [c for c in CUTS if c[1] <= t + 1e-6][-1]; g = round((t - nm[1]) * FPS)
            if (nm[0] in TW and g % 2) or (nm[0] == 'G' and t - nm[1] > 1.75 and g % 2): continue
            if stp and (f // stp) % 2 != mod: continue
            fn = f'fr/{f:04d}.png'
            if os.path.exists(fn): continue
            t1 = time.time(); p = shoot(t, 'fr/_%d.png' % mod); os.replace('fr/_%d.png' % mod, fn); json.dump(p, open(f'fr/{f:04d}.json', 'w')); print(f, nm[0], round(time.time() - t1, 1), flush=True)
