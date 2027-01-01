"""PLACES besides the town.  town.py has: street(s, x) 0-257 m downhill along -y (market 121-139, harbour at the end), town.PLAZA (square with the fountain), town.LOOK (bench over the sea), town.PIER, town.roof_frame() (flat roof), town.SCH (school quay): each is a frame, draw them all with hill().
Rooms: X_ROOM is the frame (origin = middle of the floor, x right, -y = towards the camera side, z up); draw with room_x(); cameras stand inside.  Every new film adds a place of its own: write a builder like these, put it in geos(), give it a frame far away (1000 = the henhouse, see extra1.py; next free x: 1100, 1200 ..).
From I GOT A STRING (from balloons import *): JT = T(-62, COAST - 2, 5.06) = the stone jetty at the harbour, draw ('jetty', JT), 46 m along -y; the big wave stands at JT @ T(0, -90 to -110, -5.2), see balloons.wavebuf(); TW = P @ T(-7, 26, 0) = the clock tower ('ctower', TW) behind the square; the empty sea: ('seabed', T(0, COAST - 1.6, .25))."""
from geo import *; import props
from town import tree, fishm
CLASS = T(400, 0, 0); BEDROOM = T(500, 0, 0); KITCHEN = T(600, 0, 0); FOREST = T(700, 0, 0); CAVE = T(800, 0, 0); HALL = T(900, 0, 0)
BED = BEDROOM @ T(1.75, 1.55, .60)                                     # asleep: J.pose(BED, **LIE) with room_bed(cover=True)
from places_shell import shell, WOOD
def bedroom():
    """bed on the right (asleep: see BED), desk left, window left, door in the back wall at x -1"""
    b = Buf(); shell(b, 6., 6.4, 3.3, '#8FB6D8', low='#F2E6CC', win=((-1, (.4,)), (2, (1.6,))), door=-1.0); p = props; W = '#F6F1E6'
    M = T(1.75, 1.35, 0); b.rbox((1.7, 2.9, .34), M @ T(0, 0, .28), '#A8703E', .05); b.rbox((1.62, 2.8, .30), M @ T(0, 0, .52), W, .12); b.rbox((1.72, 1.9, .20), M @ T(0, -.48, .64), '#E8694A', .09, pt=(8, 2.2, 0, 0), c2='#F6C24E'); b.rbox((1.1, .5, .22), M @ T(0, 1.05, .76), '#FFFFFF', .10); b.rbox((1.8, .12, 1.2), M @ T(0, 1.5, .62), '#8A5A34', .05)
    b.rbox((1.5, .7, .07), T(-2.05, 2.2, .82), '#D9A05E', .02); [b.box((.07, .07, .8), T(x, y, .4), '#8A5A34') for x in (-2.7, -1.4) for y in (1.95, 2.5)]; b.cyl(.10, .03, T(-2.4, 2.35, .87), '#2C3444'); b.cyl(.02, .4, T(-2.4, 2.35, 1.05), '#2C3444'); b.cone(.17, .2, T(-2.4, 2.35, 1.2), '#F2C24E', em=.5); [b.box((.07, .24, .30 + .05 * (i % 3)), T(-1.9 + .085 * i, 2.4, 1.02), ['#C8453A', '#3E8AC8', '#6FBF4A', '#F2B23E'][i % 4]) for i in range(5)]
    b.cyl(1.25, .03, T(-.5, -.5, .015), '#F2D8A0'); b.cyl(1.0, .034, T(-.5, -.5, .016), '#5DB6C9'); b.cyl(.6, .038, T(-.5, -.5, .017), '#F6F1E4'); [b.box((.9, .03, .6), T(2.96 - .0, y, 1.9 + .2 * (i % 2)) @ RZ(PI / 2) @ RY(.05), c) for i, (y, c) in enumerate(((-1.6, '#F2B23E'), (-.4, '#EE8FA4')))]
    b.rbox((.9, .5, 2.0), T(2.4, -1.9, 1.0) @ RZ(0), '#C69A62', .03); b.box((.02, .52, 1.9), T(2.4, -1.91, 1.0), '#7A5236'); return b
def kitchen():
    """table in the middle (T(0, -.2, 0), top .90), counter along the back wall, stove right, window over the sink, door at x 2"""
    b = Buf(); shell(b, 7., 6., 3.3, '#F4DFAE', low='#E88A6A', floor='#E8DCC4', win=((2, (-1.0,)), (-1, (0.,))), door=2.2); b.box((7, 6, .02), T(0, 0, .005), '#F6F1E4', pt=(8, 1.4, 0, 0), c2='#7FB6C9'); b.rbox((3.6, .8, .9), T(-1.5, 2.55, .45), '#3E8A8C', .03); b.box((3.7, .86, .07), T(-1.5, 2.53, .93), '#F6F1E4'); [b.box((.8, .03, .66), T(-2.85 + .9 * i, 2.13, .45), '#4FA0A2') for i in range(4)]; [b.sph(.035, T(-2.55 + .9 * i, 2.10, .60), '#F2C24E') for i in range(4)]; b.box((.8, .5, .04), T(-1.0, 2.5, .955), '#9AA8B4'); b.tube([(-1.0, 2.75, .95), (-1.0, 2.75, 1.35), (-1.0, 2.5, 1.38), (-1.0, 2.48, 1.28)], .025, '#C9D4DE')
    b.rbox((.95, .8, .95), T(.85, 2.55, .475), '#F6F1E4', .04); [b.cyl(.15, .03, T(.65 + .4 * (i % 2), 2.4 + .33 * (i // 2), .965), '#2C3444') for i in range(4)]; b.box((.7, .03, .45), T(.85, 2.14, .45), '#2C3444'); b.rev([(.01, 0), (.18, 0), (.20, .22), (.18, .22), (.01, .04)], T(.65, 2.4, .98), '#E84A3E'); b.rbox((1.0, .8, 2.1), T(-2.95 + 5.7 + .1, 1.2, 1.05), '#F6F1E4', .08); b.box((.03, .05, .5), T(2.36, .88, 1.2), '#9AA8B4')
    b.rbox((2.2, 1.15, .09), T(0, -.2, .86), '#B07A48', .03); [b.box((.10, .10, .84), T(x, y, .42), '#8A5A34') for x in (-1., 1.) for y in (-.65, .25)]; [b.box((1.2, .24, .05), T(-2.7 + 0, 2.85, 1.9 + .4 * i), '#A8703E') for i in range(2)]; [b.cyl(.08, .22, T(-3.15 + .26 * i, 2.84, 2.05 + .4 * (i % 2)), ['#F2B23E', '#E84A3E', '#6FBF4A', '#F6F1E4'][i % 4]) for i in range(5)]; b.cyl(.012, .9, T(0, -.2, 2.85), '#2C3444'); b.cone(.30, .24, T(0, -.2, 2.28), '#E84A3E'); b.sph(.09, T(0, -.2, 2.28), '#FFE9B0', em=1.); return b
def forest():
    """a clearing 14 m wide between giant trees; a path comes out of the dark at +y; mushrooms, stones, a fallen trunk at x -3.2 (sit on it)"""
    b = Buf(); rg = np.random.default_rng(5); n = 40; xs = np.linspace(-60, 60, n); G = np.array([[(x, y, .10 * math.sin(x * .8) * math.cos(y * .7) + max(0, math.hypot(x, y) - 14) * .06) for y in xs] for x in xs]); b.cloth(G, '#4F8A4A', pt=(6, 0, 0, 0), c2='#3A6E44'); b.strip([(-1.3 + .8 * math.sin(y * .3), y, .13 + max(0, abs(y) - 13) * .065) for y in np.linspace(-14, 34, 30)], [(1.3 + .8 * math.sin(y * .3), y, .13 + max(0, abs(y) - 13) * .065) for y in np.linspace(-14, 34, 30)], '#B89468', pt=(6, 0, 0, 0), c2='#9A7850')
    for i in range(90):
        a = rg.uniform(0, 2 * PI); r = 8.5 + 40 * rg.uniform() ** 1.3; x, y = r * math.cos(a), r * math.sin(a)
        if abs(x - .8 * math.sin(y * .3)) < 2.6: continue
        k = rg.uniform(.8, 1.5); z = max(0, r - 14) * .06; b.rev([(1.0 * k, -.3), (.55 * k, .8), (.42 * k, 4), (.34 * k, 12), (.2, 17 * k)], T(x, y, z) @ RY(rg.uniform(-.04, .04)), '#6B4A3A', n=10, low=.4)
        for j in range(4): q = j * 1.57 + rg.uniform(0, 1); b.sph((2.6 * k, 2.6 * k, 1.5 * k), T(x + 1.6 * k * math.cos(q), y + 1.6 * k * math.sin(q), z + (9 + 2.2 * j) * k), ['#3F7A46', '#4F8F4A', '#356B45'][j % 3], low=.4)
    M = T(-3.2, .8, .42) @ RZ(.5) @ RX(PI / 2); b.cyl(.46, 3.6, M, '#7A5642', low=.2); [b.cyl(.36, .02, M @ T(0, 0, z), '#D9B484') for z in (-1.81, 1.81)]
    for i in range(46): a = rg.uniform(0, 2 * PI); r = rg.uniform(2.4, 8.5); x, y = r * math.cos(a), r * math.sin(a); k = i % 3; (b.cyl(.05, .22, T(x, y, .2), '#F6F1E4'), b.sph((.16, .16, .10), T(x, y, .33), '#E0463A')) if k == 0 else b.rbox((.5, .4, .3), T(x, y, .12) @ RZ(a * 3), '#8F9A96', .10, low=.3) if k == 1 else [b.cone(.05, .55, T(x + .08 * j, y, .1) @ RY(.3 * (j - 1.5)), '#6FAE54') for j in range(4)]
    return b
def cave():
    """a wide cave with a flat floor (12 x 16 m), crystals that glow at the back, a hole with daylight above T(0, 2, 9)"""
    b = Buf(); rg = np.random.default_rng(9); n, m = 40, 22; G = np.zeros((n, m, 3))
    for i in range(n):
        for j in range(m): a = i / (n - 1) * 2 * PI; t = j / (m - 1) * .5 * PI; r = 8.5 + 1.1 * math.sin(a * 5 + j) + .7 * math.sin(a * 9 + j * 2); G[i, j] = (r * math.cos(a) * max(.16, math.cos(t)), r * 1.15 * math.sin(a) * max(.16, math.cos(t)), 9. * math.sin(t) + .4 * math.sin(a * 7 + j * 1.7))
    G[-1] = G[0]; b.cloth(G, '#6E6A86', low=.25); b.box((22, 24, .2), T(0, 0, -.12), '#7C7690', pt=(6, 0, 0, 0), c2='#5E5A74')
    for i in range(26): a = rg.uniform(0, 2 * PI); r = rg.uniform(5.6, 7.8); k = rg.uniform(.5, 1.3); b.cone(.5 * k, 2.2 * k, T(r * math.cos(a), r * 1.1 * math.sin(a), 0), '#6E6A86', low=.3); b.cone(.4 * k, 2.4 * k, T(r * .8 * math.cos(a + 1), r * .9 * math.sin(a + 1), 6.8 - .2 * r) @ RX(PI), '#5E5A74')
    for i in range(16): a = rg.uniform(.35, PI - .35); r = rg.uniform(5.2, 7.); k = rg.uniform(.5, 1.2); c = ['#5DD6E8', '#8A7AF0', '#5DD6E8', '#F08AC8'][i % 4]; [b.rev([(.01, 0), (.20 * k, 0), (.20 * k, 1.1 * k), (.01, 1.5 * k)], T(r * math.cos(a), r * math.sin(a), 0) @ RZ(j * 2.1) @ RX(.35 * (j - 1)), c, n=6, em=.75) for j in range(3)]
    return b
def hallway():
    """a long corridor (4.4 wide, 26 m along y) with doors on both sides every 4 m, lamps on the ceiling"""
    b = Buf(); b.box((4.4, 26, .2), T(0, 0, -.1), '#E8DCC4'); b.box((4.4, 26, .02), T(0, 0, .005), '#F6F1E4', pt=(8, 1.1, 0, 0), c2='#C9B79C'); b.box((4.4, 26, .1), T(0, 0, 3.35), '#FFF7E8')
    for sx in (-1, 1): b.box((.2, 26, 3.3), T(sx * 2.3, 0, 1.65), '#F2D49A'); b.box((.22, 26, 1.1), T(sx * 2.29, 0, .55), '#5D9EA6'); b.box((.26, 26, .08), T(sx * 2.28, 0, 1.12), '#FFF7E8'); [(b.box((.10, 1.3, 2.4), T(sx * 2.17, y, 1.2), '#FFF7E8'), b.box((.08, 1.1, 2.25), T(sx * 2.13, y, 1.12), '#B8653C', pt=(3, 4., 0, 0), c2='#7A3E24'), b.sph(.05, T(sx * 2.06, y + .4, 1.1), '#F2C24E')) for y in range(-10, 11, 4)]
    b.box((4.4, .2, 3.3), T(0, 13, 1.65), '#F2D49A'); b.box((1.7, .1, 1.9), T(0, 12.88, 1.9), '#BFE9FA', pt=(13, 0, 0, 0), c2='#25306A'); [b.box((.7, .7, .08), T(0, y, 3.27), '#FFF7E0', em=.9) for y in range(-10, 11, 4)]; return b
def _r(n, M): return [(n, M, None, 0)]
def room_class(): return _r('class', CLASS)
def room_bed(cover=False): return _r('bedroom', BEDROOM) + ([('cover', BEDROOM)] if cover else [])
def room_kitchen(): return _r('kitchen', KITCHEN)
def in_forest(): return [('forest', FOREST)]
def in_cave(): return _r('cave', CAVE)
def in_hall(): return _r('hallway', HALL)
def geos():
    c = Buf(); c.rbox((1.78, 1.86, .58), T(1.75, .84, .84), '#E8694A', .20, pt=(8, 2.2, 0, 0), c2='#F6C24E'); c.rbox((1.80, .30, .60), T(1.75, 1.72, .84), '#FFF7E8', .14)
    return dict(cover=c, bedroom=bedroom(), kitchen=kitchen(), forest=forest(), cave=cave(), hallway=hallway(), **{'class': props.classroom()})
