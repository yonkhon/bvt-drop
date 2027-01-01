"""FAST KIT: `from kit import *` in film.py gives you everything.  A shot:
    @shot('a1', 0.)                                   # name, film time it starts (at('words'), ate('words'), MK['h1'][0] ..)
    def a1(T_, u, d):                                 # film time, seconds into the shot, its length
        sky('day'); F = street(30 + 6 * u); J.pose(F, **run(T_ * 13), face='yell'); return hill() + draw(J) + streaks(F, T_), lead(F, .4, 4.5, sk=shk(u, .3))
returns (list of things, camera[, dict(flash=.5 at the first picture)]).  sky() or inside() in EVERY shot.  Add lamp(p, energy, colour, reach) for light, word(text, av or point, ..) for writing over something."""
import sys, json, time, traceback, cv2
from people import *; from moves import *; from fx import *; from cams import *; from fast import Eng, project; import town, places, props, fx, words as WD
from town import street, hill; from places import *; from props import *; from words import at, ate, MK
FPS = 30; TOTAL = WD.TOTAL; SH = []; BYN = {}; ST = {}; I4 = np.eye(4); GEO = {}; DYN = {}
SKY = dict(
    day=dict(sun='#FFF1D6', si=2.9, sky='#CFE6FF', gnd='#B59C7E', hi=1.85, fog='#D6EEFA', fn=70, ff=620, s0='#E4F6FF', s1='#8ED2FA', s2='#2F8FE6', L=(.52, -.38, .76), rim='#FFE9C8', ri=.55, ex=1.06, dc='#FFF6DC', dr=.035),
    golden=dict(sun='#FFC98A', si=3.1, sky='#FFE0C0', gnd='#A87E66', hi=1.45, fog='#FFDDB0', fn=60, ff=520, s0='#FFE9BE', s1='#FFC98C', s2='#6FA8D8', L=(.80, -.36, .34), rim='#FFD9A0', ri=.8, ex=1.05, dc='#FFF0C0', dr=.05),
    sunset=dict(sun='#FF9A5C', si=2.6, sky='#F2B0C0', gnd='#7E5A72', hi=1.35, fog='#F7A98C', fn=50, ff=460, s0='#FFB27A', s1='#EE7E8E', s2='#5A4E96', L=(.74, -.52, .22), rim='#FFB080', ri=.9, ex=1.08, lit=.8, dc='#FFE0A0', dr=.06),
    dusk=dict(sun='#8E9CE8', si=1.1, sky='#8A90D0', gnd='#4A4468', hi=1.35, fog='#8C86BC', fn=40, ff=380, s0='#F2A88E', s1='#8A7AB8', s2='#2B2F6E', L=(-.5, -.45, .6), rim='#FFC890', ri=.6, ex=1.12, lit=1., stars=.35, dc='#000000'),
    night=dict(sun='#A9BEFF', si=1.35, sky='#4C62AC', gnd='#2A2846', hi=1.30, fog='#27336C', fn=30, ff=330, s0='#4A5AA0', s1='#26327A', s2='#0B1238', L=(-.46, -.50, .72), rim='#9CC0FF', ri=.75, ex=1.18, lit=1., stars=1., dc='#F4F0DC', dr=.055, disc=(-.35, -.80, .38)),
    dawn=dict(sun='#FFC2A0', si=2.1, sky='#CDBBE0', gnd='#7F7186', hi=1.45, fog='#F2CFC6', fn=45, ff=430, s0='#FFD9B4', s1='#E9A9B8', s2='#7C8CC8', L=(-.72, -.40, .30), rim='#FFD0B0', ri=.7, ex=1.06, lit=.35, dc='#FFEBC8', dr=.05),
    grey=dict(sun='#C8D4E8', si=.9, sky='#A9B7CC', gnd='#6A6A74', hi=1.65, fog='#A8B4C6', fn=26, ff=240, s0='#B8C4D4', s1='#8E9CB2', s2='#66748C', L=(.3, -.4, .86), rim='#DCE6F4', ri=.5, ex=1.0, lit=.55),
    storm=dict(sun='#8FA2D0', si=.8, sky='#5E6C92', gnd='#3A3A4C', hi=1.35, fog='#3E4A6C', fn=20, ff=200, s0='#56648A', s1='#343E62', s2='#1A2040', L=(.3, -.4, .86), rim='#B8CCFF', ri=.8, ex=1.10, lit=1.),
    snow=dict(sun='#E8F0FF', si=1.7, sky='#DCE8FA', gnd='#AEB8CC', hi=1.75, fog='#DFE8F4', fn=30, ff=280, s0='#EAF1FA', s1='#C4D4EA', s2='#8FA8CC', L=(.4, -.4, .8), rim='#FFFFFF', ri=.5, ex=1.0, lit=.3))
IN = dict(day=dict(sun='#FFF1D6', si=2.3, sky='#FFF4E2', gnd='#C9A27A', hi=1.75, fog='#F3E4CC', fn=40, ff=200, s0='#E4F6FF', s1='#8ED2FA', s2='#2F8FE6', L=(-.62, -.45, .64), rim='#FFE9C8', ri=.55, ex=1.0, lit=0.), evening=dict(sun='#FFB070', si=1.5, sky='#FFD8B0', gnd='#8A5E4A', hi=1.15, fog='#C08A70', fn=40, ff=200, s0='#FFB27A', s1='#EE7E8E', s2='#5A4E96', L=(-.7, -.4, .5), rim='#FFC890', ri=.7, ex=1.06, lit=.7), night=dict(sun='#8FA8FF', si=.55, sky='#5A6AA8', gnd='#3A2E44', hi=.85, fog='#2A3058', fn=40, ff=200, s0='#4A5AA0', s1='#26327A', s2='#0B1238', L=(-.6, -.45, .6), rim='#A8C0FF', ri=.6, ex=1.14, lit=1.), dark=dict(sun='#6A7CC0', si=.25, sky='#3A4470', gnd='#221E30', hi=.55, fog='#141830', fn=12, ff=60, s0='#141830', s1='#0E1230', s2='#080A1C', L=(-.4, -.5, .7), rim='#8AA0E8', ri=.7, ex=1.15, lit=1.))
def _blend(A, B, k):
    h = lambda c: [int(c[i:i + 2], 16) for i in (1, 3, 5)]; return {q: ('#%02X%02X%02X' % tuple(int(round(x + (y - x) * k)) for x, y in zip(h(A[q]), h(B.get(q, A[q])))) if isinstance(A[q], str) else tuple(x + (y - x) * k for x, y in zip(A[q], B.get(q, A[q]))) if isinstance(A[q], tuple) else A[q] + (B.get(q, A[q]) - A[q]) * k) for q in A}
def sky(a, b=None, k=0., **o): """outdoors: day golden sunset dusk night dawn grey storm snow; sky('day', 'night', k) fades between two; anything can be overridden (lit=1. windows on)"""; ST['env'] = {**({**SKY[a]} if b is None else _blend({**dict(lit=0., stars=0.), **SKY[a]}, SKY[b], k)), **o}
def inside(a='day', **o): """indoors: day evening night dark"""; ST['env'] = {**IN[a], **o}
def lamp(p, e=14., col='#FFC070', reach=9.): """a lamp without shadow, at most 6 per shot"""; ST['pl'].append((*[float(v) for v in p], col, e, reach))
def word(t, on, k=1., size=.42, col='#FFFFFF', up=.75, a=1., rot=0.): """writing over somebody (a Person) or at a point; size in metres; k = pop(u, .3)"""; k > 0 and ST['lb'].append(dict(t=str(t), p=[float(v) for v in (on.at('head', 0, 0, .3) + (0, 0, up) if isinstance(on, Person) else on)], k=float(k), s=size, c=col, a=float(a), rot=float(rot)))
def pop(u, u0, d=.2): x = (u - u0) / d; return 0. if x < 0 else max(.03, EZ['back'](x)) if x < 1 else 1.
def slam(u, u0, d=.16): x = (u - u0) / d; return 0. if x < 0 else 1 + 1.8 * (1 - EZ['out'](x)) if x < 1 else 1.
def dyn(name, buf): """geometry that changes every picture (cloth, water, a rope): returns its thing"""; DYN[name] = buf; return (name, I4)
def geometry(name, buf): """once, at the top of film.py: a new prop or place under this name"""; GEO[name] = buf; return name
def shot(name, t0):
    def d(f): SH.append(dict(name=name, t0=round(t0 * FPS) / FPS, f=f)); return f
    return d
def close_():
    for a, b in zip(SH, SH[1:] + [dict(t0=TOTAL)]): a['t1'] = b['t0']; assert a['t1'] > a['t0'], (a['name'], 'starts after the next shot')
    BYN.update({s['name']: s for s in SH})
def state(T_):
    s = [x for x in SH if x['t0'] <= T_ + 1e-6][-1]; ST.update(env=SKY['day'], pl=[], lb=[]); DYN.clear(); r = s['f'](T_, T_ - s['t0'], s['t1'] - s['t0']); th = [x for x in r[0] if x]; cam = r[1]; p = dict(r[2]) if len(r) > 2 else {}; L = []
    for l in ST['lb']: x, y, z = project(cam, l['p']); z > 0 and L.append({**l, 'x': x, 'y': y, 'h': l['s'] / (z * 2 * math.tan(math.radians(cam['fov']) / 2))})
    return s, th, cam, dict(p, labels=L, u=round(T_ - s['t0'], 4), shot=s['name'])
def load(w):
    E = Eng(w); [E.geo(n, b) for n, b in {**fx.geos(), **props.geos(), **places.geos(), **GEO}.items()]; E.geo('town', town.build()); [a.load(E) for a in PEOPLE]; return E
def picture(E, T_): s, th, cam, p = state(T_); [E.geo(n, b) for n, b in DYN.items()]; return E.frame(th, cam, ST['env'], T_, ST['pl']), p
def main():
    """list | dry | still name:seconds,.. out.jpg [columns] | render part parts | cover out.png"""
    close_(); A = sys.argv[1:]; H = HERE
    if A[0] in ('list', 'dry'): open(H + '/shots.txt', 'w').write(''.join('%s %.3f %.3f\n' % (s['name'], s['t0'], s['t1'] - s['t0']) for s in SH)); print(len(SH), 'shots', round(TOTAL, 2), 's, average', round(TOTAL / len(SH), 2), 's; longest', sorted(((round(s['t1'] - s['t0'], 2), s['name']) for s in SH), reverse=True)[:6])
    if A[0] == 'dry':
        have = {*fx.geos(), *props.geos(), *places.geos(), *GEO, 'town', *[f'{a.who}.{k}' for a in PEOPLE for k in a.B], *[a.who + '.skirt' for a in PEOPLE], *[n for a in PEOPLE for n, _, _ in a.extra]}; bad = 0
        for s in SH:
            for k in (0, .2, .45, .7, .97):
                try:
                    _, th, cam, p = state(min(s['t0'] + (s['t1'] - s['t0']) * k, s['t1'] - .001)); miss = {x[0] for x in th} - have - set(DYN); tx = {x[2] for x in th if len(x) > 2 and x[2] and not os.path.exists(f'{H}/f_{x[2]}.png')}; assert not miss, f'no geometry {miss}'; assert not tx, f'no face {tx}'; assert all(np.isfinite(cam['eye'])) and np.linalg.norm(np.array(cam['eye']) - cam['tgt']) > .05, 'camera'
                except Exception as e: bad += 1; tb = traceback.extract_tb(e.__traceback__); print('BAD', s['name'], k, repr(e)[:200], ' at', ' < '.join(f'{os.path.basename(q.filename)}:{q.lineno} {q.name}' for q in tb[:-4:-1])); break
        print('bad', bad)
    if A[0] == 'still':
        import post; E = load(540); im = []
        for q in A[1].split(','):
            n, u = q.split(':'); s = BYN[n]; T_ = min(s['t0'] + float(u), s['t1'] - .01)
            try: f, p = picture(E, T_); f = post.finish(cv2.resize(f, (1080, 1920), interpolation=cv2.INTER_LINEAR), T_, p)
            except Exception as e: tb = traceback.extract_tb(e.__traceback__)[-1]; print('BAD', q, repr(e)[:200], os.path.basename(tb.filename), tb.lineno); f = np.zeros((1920, 1080, 3), np.uint8)
            f = cv2.resize(f, (324, 576), interpolation=cv2.INTER_AREA); cv2.putText(f, q, (6, 20), 0, .6, (0, 0, 0), 4); cv2.putText(f, q, (6, 20), 0, .6, (255, 255, 255), 2); im.append(f)
        k = int(A[3]) if len(A) > 3 else 6; im += [np.zeros_like(im[0])] * (-len(im) % k); cv2.imwrite(A[2], np.vstack([np.hstack(im[i:i + k]) for i in range(0, len(im), k)]), [1, 88]); print(A[2], E.msgs[:3]); E.close()
    if A[0] == 'render':
        part, parts = int(A[1]), int(A[2]); os.makedirs(H + '/fr', exist_ok=True); E = load(1080); n = int(round(TOTAL * FPS)); t = time.time(); k = 0
        for i in range(n):
            fn = f'{H}/fr/{i:05d}.jpg'
            if (i // 15) % parts != part or os.path.exists(fn): continue
            f, p = picture(E, i / FPS); json.dump(p, open(fn[:-4] + '.json', 'w')); cv2.imwrite(f'{H}/fr/_{part}.jpg', f, [1, 96]); os.replace(f'{H}/fr/_{part}.jpg', fn); k += 1; k % 30 == 0 and print(i, 'of', n, round((time.time() - t) / k, 2), 's each', flush=True)
            if k % 1200 == 0: E.close(); E = load(1080)                                                     # a fresh browser now and then
        print('done', part); E.close()
    if A[0] == 'cover':
        import __main__; E = load(1080); ST.update(env=SKY['day'], pl=[], lb=[]); DYN.clear(); r = __main__.cover(); [E.geo(n, b) for n, b in DYN.items()]; cv2.imwrite(A[1], E.frame([x for x in r[0] if x], r[1], ST['env'], 0., ST['pl'])); E.close()
