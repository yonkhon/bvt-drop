"""'Saving a life pays one million dollars' (test Short, 23 Dec 2026): bright subway station, the express train, a sunny pier,
money tags / quest marker / coins, and the cast (Jake, Emma, Victor in gold, the rescued guy, a colourful crowd). Everyone is a Roblox avatar."""
import math, numpy as np, cv2
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
import story
from story import *
import robloxfit as RF
from pophelp import pop, popout, squash
from eng2 import CUBE, CYL, SPH, WEDGE, RBOX, T, Sc, Rm, rotX, rotY, rotZ

# ================================================================== layout
PLAT_Y = 1.05; EDGE_Z = .35                     # platform top and edge
RAIL_Z = (-.5, -2.5); TZ = -1.5                 # rails and the middle of the gap
GAP_W, GAP_D = 1.6, .55                         # the gap between the rails
CAR_L, CAR_W, CAR_H, CAR_GAP = 14., 2.9, 3.0, .8
FLOOR_Y = .62; UNDER_Y = .44                    # car body floor / lowest under-floor boxes
PX, PZ = 0., 300.                               # the pier set
def plat(x, z): return (x, PLAT_Y, z)
TEAL, TEAL2, CREAM = '#16B3A6', '#0E8F86', '#FFF6E2'

def station_static(b):
    # track bed, the gap, rails, sleepers
    for zz, ww in ((-.175, 1.05), (-3.22, 1.86)): b.add((0, -.3, zz), (110, .6, ww), '#6B645C', tex=.5, texres=2.)
    b.add((0, -GAP_D - .02, TZ), (110, .04, GAP_W), '#3C3A40', tex=.3, texres=2.)
    for s in (-1, 1): b.add((0, -GAP_D / 2, TZ + s * (GAP_W / 2 + .03)), (110, GAP_D, .06), '#57524E')
    for z in RAIL_Z:
        b.add((0, .06, z), (110, .12, .16), '#8D8F98'); b.add((0, .13, z), (110, .03, .1), '#E3E6EE')
    for k in range(-60, 61):
        for z in RAIL_Z: b.add((k * .9, -.0, z), (.3, .08, .62), '#8A5A34')
    # platform: warm light tiles, yellow strip, red lip
    b.add((0, PLAT_Y / 2 - .02, 3.45), (110, PLAT_Y - .04, 6.2), '#C9BBA6'); b.add((0, PLAT_Y - .02, 3.45), (110, .04, 6.2), '#F7EEDD', pat='tiles', col2='#E4D7C0')
    b.add((0, PLAT_Y + .006, EDGE_Z + .3), (110, .02, .52), '#FFC81E')
    b.add((0, PLAT_Y - .06, EDGE_Z - .01), (110, .16, .06), '#E5484D')
    # back wall: white tiles, teal band, coloured panels
    b.add((0, 5.0, 6.62), (110, 10.2, .3), '#FDFBF4', pat='tiles', col2='#DDE6E4')
    b.add((0, 1.55, 6.45), (110, 1.0, .06), TEAL, pat='tiles', col2=TEAL2)
    b.add((0, 2.1, 6.44), (110, .1, .08), '#FFC81E'); b.add((0, 5.4, 6.44), (110, .22, .08), TEAL); b.add((0, 8.9, 6.44), (110, .5, .08), TEAL)
    # far wall
    b.add((0, 5.0, -4.3), (110, 10.4, .3), '#CFE3E6', pat='tiles', col2='#B4CDD2'); b.add((0, 8.9, -4.12), (110, .5, .08), TEAL)
    b.add((0, 1.7, -4.13), (110, .5, .06), '#F2747A'); b.add((0, 2.0, -4.12), (110, .08, .07), '#FFC81E')
    # columns away from the action, ceiling with bright strips
    for x in (-44, -36, -28, -20, -12, 12, 20, 28, 36, 44):
        for z in (2.3,):
            b.add((x, 5.0, z), (.5, 10, .5), TEAL, mesh=CUBE); b.add((x, PLAT_Y + .3, z), (.66, .6, .66), TEAL2); b.add((x, 5.4, z), (.66, .3, .66), '#FFC81E')
    b.add((0, 9.9, 1.2), (110, .3, 11.4), '#EAF3F2')
    for x in range(-50, 51, 5):
        b.add((x, 9.7, 3.4), (3.4, .1, .34), '#FFFFFF', emis=1., fog=.2); b.add((x, 9.7, -1.5), (3.4, .1, .34), '#FFFFFF', emis=1., fog=.2)
        b.add((x + 2.5, 9.6, 1.0), (.2, .3, 11), '#CFE0DF')
        b.add((x, 6.6, 1.2), (2.6, .12, .3), '#FFFFFF', emis=1., fog=.2) if abs(x) > 6 else None; b.add((x, 8.2, 1.2), (.05, 3.1, .05), '#9DB4B6') if abs(x) > 6 else None
    # tunnel mouths at both ends
    for sx in (-1, 1):
        b.add((sx * 40, 3.4, -1.9), (.6, 7.4, 4.4), '#8FA7AB') if False else None
        b.add((sx * 41, 7.0, -1.9), (2., 6.2, 4.6), '#DCE8E8', pat='tiles', col2='#BFD2D3')
        b.add((sx * 40.0, 3.95, -1.9), (.3, .35, 4.6), '#FFC81E')
    b.add((-60, 2.4, -1.9), (.4, 6, 5), '#0A0C14')
    for sx in (-1, 1): b.add((sx * 53, 5., 3.4), (.4, 10.2, 6.5), '#FDFBF4', pat='tiles', col2='#DDE6E4'); b.add((sx * 52.7, 1.55, 3.4), (.1, 1., 6.4), TEAL)
    b.add((60, 2.4, -1.9), (.4, 6, 5), '#0A0C14')
    # benches, a drinks machine, plants
    for x in (-7.5, 7.2):
        b.add((x, PLAT_Y + .46, 5.9), (2.4, .12, .6), '#FF9F43', mesh=RBOX); b.add((x, PLAT_Y + .85, 6.2), (2.4, .5, .1), '#FF9F43', mesh=RBOX)
        for sx in (-.95, .95): b.add((x + sx, PLAT_Y + .22, 5.9), (.12, .44, .5), '#4A4F5C')
    b.add((4.3, PLAT_Y + 1.05, 6.05), (1.1, 2.1, .75), '#E5484D', mesh=RBOX); b.add((4.2, PLAT_Y + 1.25, 5.67), (.7, 1.3, .04), '#BDEBFF', emis=.55)
    for i in range(3):
        for j in range(3): b.add((3.97 + i * .22, PLAT_Y + .8 + j * .42, 5.63), (.12, .26, .06), ['#FFC81E', '#4DC36B', '#4E8DF5'][(i + j) % 3], mesh=CYL)
    for x in (-4.6,):
        b.add((x, PLAT_Y + .3, 6.0), (.62, .6, .62), '#C9713C', mesh=CYL)
        for k in range(7):
            a = k * .9; b.addM(T((x + math.sin(a) * .2, PLAT_Y + .95, 6.0 + math.cos(a) * .2)) @ Rm(rotZ(-math.sin(a) * .5)) @ Rm(rotX(math.cos(a) * .5)) @ Sc((.16, .8, .16)), '#3FAE5A', mesh=SPH)

CZ = 600.
def cut_static(b):
    """the same tracks with the near side sliced away, so we look straight into the gap"""
    z = CZ + TZ
    b.add((0, -.3, z - GAP_W / 2 - 1.0), (60, .6, 2.0), '#6B645C', tex=.4, texres=2.); b.add((0, -GAP_D - .25, z), (60, .5, GAP_W + .4), '#4A4650', tex=.3, texres=2.)
    b.add((0, -GAP_D / 2, z - GAP_W / 2 - .03), (60, GAP_D, .06), '#57524E')
    b.add((0, .06, z - 1.), (60, .12, .16), '#8D8F98'); b.add((0, .13, z - 1.), (60, .03, .1), '#E3E6EE')
    for k in range(-33, 34): b.add((k * .9, 0, z - 1.), (.3, .08, .62), '#8A5A34')
    b.add((0, 3.4, z - 3.), (60, 8, .3), '#8FB3B8', pat='tiles', col2='#7499A0'); b.add((0, -1.6, z), (60, 2.2, 4.), '#3A3238', tex=.4, texres=1.5)
def pier_static(b):
    x, z = PX, PZ
    b.add((x, -1.15, z + 40), (260, .1, 260), '#2FA9E8'); b.add((x, -1.1, z + 9), (260, .06, 60), '#49BDF2')
    for k in range(26):                                                     # small wave crests
        rg = np.random.default_rng(k); b.add((x + rg.uniform(-16, 16), -1.05, z + rg.uniform(-14, 26)), (rg.uniform(.8, 2.6), .04, .12), '#C9F0FF', mesh=RBOX)
    for k in range(20): b.add((x - 9.5 + k, 0 - .08, z + 3.2), (.94, .16, 5.6), '#D79A5B' if k % 2 else '#C98C4D')
    b.add((x, -.2, z + .42), (20.4, .3, .16), '#8F5E30')
    for px_ in (-8, -4, 4, 8):
        b.add((x + px_, -.6, z + .5), (.34, 2.4, .34), '#7A4E28', mesh=CYL); b.add((x + px_, .66, z + .5), (.4, .12, .4), '#FFFFFF', mesh=CYL)
    # little beach huts and palms behind
    for i, (hx, c1, c2) in enumerate(((-7., '#FF7F66', '#FFF6E2'), (-2.4, '#FFD23F', '#FFFFFF'), (2.6, '#55C7A5', '#FFF6E2'), (7.4, '#6C8CFF', '#FFFFFF'))):
        b.add((x + hx, 1.6, z + 8.4), (3.2, 3.2, 2.6), c1); [b.add((x + hx + q, 1.6, z + 7.08), (.34, 3.2, .05), c2) for q in (-1.3, -.65, .65, 1.3)]; b.addM(T((x + hx, 3.75, z + 8.4)) @ Sc((3.8, 1.3, 3.1)), c2, mesh=WEDGE)
        b.add((x + hx, 1.0, z + 7.07), (1.0, 2.0, .06), '#7A4E28')
    b.add((x, -.3, z + 10), (80, .5, 12), '#F6DFA4')
    # a red-white lifebuoy on a post
    b.add((x - 3.0, .8, z + 5.6), (.14, 1.6, .14), '#FFFFFF')
def mstatic():
    b = B(); station_static(b); cut_static(b); pier_static(b); return b

# ================================================================== light presets
ST = dict(SUNNY_IN, L=(.26, .74, -.62), sun=(.44, .41, .35), amb=.8, sky=(.95, .97, 1.), gnd=(.66, .6, .54), fog=(.72, .84, .88), fogd=95., spec=.34, shs=.55, rim=(.1, .12, .16), sc=(0, 0, 0), shr=13., shn=113.5)
def st_env(k=1., extra=(), c=(1., 1., 1.), foc=(0., 0., 1.)):
    """station light: k 1 = bright day station, .45 = scary; c tints it"""
    m = lambda v, q=1.: tuple(a * k * q * t for a, t in zip(v, c))
    return dict(ST, _st=1, amb=.8 * (.35 + .65 * k), sun=m((.44, .41, .35)), sky=tuple(a * (.55 + .45 * k) * t for a, t in zip((.95, .97, 1.), c)), gnd=tuple(a * (.5 + .5 * k) * t for a, t in zip((.66, .6, .54), c)),
                fog=tuple(a * (.12 + .88 * k) * t for a, t in zip((.72, .84, .88), c)), lights=list(extra), shc=foc)
PIER = dict(SUNNY, L=(-.35, .8, -.5), amb=.8, shc=(PX, 0., PZ + 2.), shr=12., sp=(.78, .88), fogd=300.)

# ================================================================== the train
def car(b, x0, k=0, front=False, t=0., dz0=0., near=True):
    """one car, its FRONT end at x0, running toward +x. White and red, dark windows, busy underside."""
    cx = x0 - CAR_L / 2; y0 = FLOOR_Y; zc = TZ + dz0
    b.add((cx, y0 + 1.0, zc), (CAR_L, 2.0, CAR_W), '#E63B3B'); b.add((cx, y0 + 2.35, zc), (CAR_L, .72, CAR_W), '#FFFFFF')
    b.add((cx, y0 + 2.82, zc), (CAR_L - .1, .3, CAR_W - .3), '#C9D2D8', mesh=CUBE)
    for s in (-1, 1):
        zz = zc + s * (CAR_W / 2 + .012)
        b.add((cx, y0 + .34, zz), (CAR_L, .16, .02), '#FFC81E')
        for i in range(5):
            wx = cx - CAR_L / 2 + 1.5 + i * 2.75; b.add((wx, y0 + 1.62, zz), (1.7, .95, .03), '#23344A', emis=.12); b.add((wx - .35, y0 + 1.78, zz + s * .012), (.5, .5, .02), '#7FA9C9', emis=.25)
        for i in (0, 1): dx = cx - 3.6 + i * 7.2; b.add((dx, y0 + 1.15, zz), (1.35, 2.1, .035), '#B92B2B')
    # underside: floor, long boxes, axles, wheels
    b.add((cx, y0 - .03, zc), (CAR_L, .08, CAR_W - .1), '#2A2C34')
    for i in range(7):
        ux = cx - CAR_L / 2 + 1.1 + i * 2.; b.add((ux, UNDER_Y + .07, zc + (.35 if i % 2 else -.35)), (1.05, .16, .8), ['#4A4E5A', '#343843', '#5A4A3A'][i % 3])
    b.add((cx, UNDER_Y + .1, zc + .82), (CAR_L - 1., .1, .1), '#C98F2A'); b.add((cx, UNDER_Y + .1, zc - .82), (CAR_L - 1., .1, .1), '#6E7685')
    for wx in (cx - CAR_L / 2 + 1.6, cx - CAR_L / 2 + 3., cx + CAR_L / 2 - 3., cx + CAR_L / 2 - 1.6):
        b.add((wx, .5, zc), (.14, .14, 2.1), '#7A8090')
        for wz in [r + dz0 for r in RAIL_Z if near or r < TZ]:
            b.addM(T((wx, .5, wz)) @ Rm(rotX(math.pi / 2)) @ Sc((.74, .16, .74)), '#5B6070', mesh=CYL); b.addM(T((wx, .5, wz)) @ Rm(rotX(math.pi / 2)) @ Sc((.3, .2, .3)), '#FFC81E', mesh=CYL)
            b.addM(T((wx, .5, wz)) @ Rm(rotY(0)) @ Rm(rotZ(-(x0 * 2.7))) @ Sc((.6, .08, .19)), '#3A3E4A')
    if front:
        b.addM(T((x0 + .02, y0 + 1.36, zc)) @ Sc((1.1, 2.72, CAR_W)), '#E63B3B', mesh=RBOX)
        b.addM(T((x0 + .5, y0 + 1.85, zc)) @ Sc((.2, .95, CAR_W - .5)), '#1B2A3C', mesh=RBOX); b.addM(T((x0 + .585, y0 + 2.02, zc + .5)) @ Rm(rotX(.5)) @ Sc((.05, .6, .16)), '#8FC1E6', emis=.4)
        b.addM(T((x0 + .52, y0 + 2.5, zc)) @ Sc((.12, .3, 1.5)), '#FFB52B', mesh=RBOX, emis=.9)
        b.addM(T((x0 + .5, y0 + 1.12, zc)) @ Sc((.2, .22, CAR_W - .1)), '#FFFFFF', mesh=RBOX)
        for dz in (-.88, .88):
            b.addM(T((x0 + .55, y0 + .62, zc + dz)) @ Rm(rotZ(math.pi / 2)) @ Sc((.62, .16, .62)), '#3A2A2A', mesh=CYL)
            b.addM(T((x0 + .6, y0 + .62, zc + dz)) @ Rm(rotZ(math.pi / 2)) @ Sc((.48, .16, .48)), '#FFF8D8', mesh=CYL, emis=1.6, fog=.05)
        b.addM(T((x0 + .35, y0 - .0, zc)) @ Sc((.7, .34, CAR_W - .3)), '#3C414D', mesh=RBOX)
def train(b, xf, n=3, t=0., dz0=0., near=True):
    for k in range(n): car(b, xf - k * (CAR_L + CAR_GAP), k, front=(k == 0), t=t, dz0=dz0, near=near)
def train_len(n=3): return n * CAR_L + (n - 1) * CAR_GAP
def headlight(xf, k=1.): return ((xf + 5.5, FLOOR_Y + 1.1, TZ), 16., (1.5 * k, 1.35 * k, .95 * k))
def lamps(xf, k=1.):
    """2D glow sprites for the two headlights"""
    return [('glow', ((xf + .75, FLOOR_Y + .62, TZ + dz), .95, (255, 238, 180), k)) for dz in (-.88, .88)]

# ================================================================== 2D layer: fast tags, glow sprites, wall signs hidden by whoever stands in front
FB = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
GOLD, GREEN, RED, WHITE = (255, 206, 48), (96, 226, 112), (255, 74, 66), (240, 248, 255)
@lru_cache(maxsize=400)
def tag_img(txt, col, sz=150, sw=14):
    f = ImageFont.truetype(FB, sz); bb = f.getbbox(txt, stroke_width=sw); w, h = bb[2] - bb[0] + 40, bb[3] - bb[1] + 48
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((20 - bb[0], 20 - bb[1] + 9), txt, font=f, fill=(0, 0, 0, 150), stroke_width=sw, stroke_fill=(0, 0, 0, 150))
    d.text((20 - bb[0], 20 - bb[1]), txt, font=f, fill=col + (255,), stroke_width=sw, stroke_fill=(18, 16, 30, 255)); return pil2np(im)
@lru_cache(maxsize=16)
def quest_img(top, price, col=GREEN):
    """game quest marker over someone in danger: SAVE HIM / $1,000,000 with an arrow pointing down"""
    f1, f2 = ImageFont.truetype(FB, 78), ImageFont.truetype(FB, 132); w = int(max(f1.getlength(top), f2.getlength(price))) + 110; h = 292
    im = Image.new('RGBA', (w + 30, h + 90), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cx = w / 2 + 12
    d.rounded_rectangle([12, 24, w + 12, h + 24], 54, fill=(0, 0, 0, 120))
    d.polygon([(cx - 58, h - 4), (cx + 58, h - 4), (cx, h + 76)], fill=(18, 16, 30, 255))
    d.rounded_rectangle([12, 10, w + 12, h + 8], 54, fill=(255, 255, 255, 255), outline=(18, 16, 30, 255), width=11)
    d.polygon([(cx - 42, h - 8), (cx + 42, h - 8), (cx, h + 52)], fill=(255, 255, 255, 255))
    d.text((cx, 78), top, font=f1, fill=(230, 52, 56, 255), anchor='mm')
    dk = tuple(int(c * .45) for c in col); d.text((cx, 198), price, font=f2, fill=(30, 168, 74, 255) if col == GREEN else col + (255,), anchor='mm', stroke_width=5, stroke_fill=dk + (255,)); return pil2np(im)
@lru_cache(maxsize=4)
def _glow(n=256):
    y, x = np.mgrid[0:n, 0:n].astype(np.float32); r = np.hypot(x - n / 2, y - n / 2) / (n / 2); g = np.clip(1 - r, 0, 1)
    return (g ** 2.6 * .75 + np.clip(1 - r * 4.2, 0, 1) ** 1.2 * .9)
def _cam(cam):
    e, t = np.array(cam['eye'], np.float64), np.array(cam['tgt'], np.float64); f = t - e; f /= np.linalg.norm(f)
    r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); return e, f, r, np.cross(r, f), math.tan(math.radians(cam.get('fov', 50)) / 2)
def _depth(cam, p): e, f, r, u, th = _cam(cam); return float((np.array(p) - e) @ f)
def _ppm(cam, p): e, f, r, u, th = _cam(cam); z = max(.05, float((np.array(p) - e) @ f)); return H / 2 / th / z      # pixels per metre at p
def _hidden(p, cam, tol=.35):
    """is a 3D point behind something? (uses the last depth buffer)"""
    if story._E is None or getattr(story._E, '_last_dep', None) is None: return False
    x, y = project(cam, p); dep = story._E._last_dep; xi, yi = int(x / W * 270), int(y / H * 480)
    if not (0 <= xi < 270 and 0 <= yi < 480): return False
    return dep[max(0, yi - 1):yi + 2, max(0, xi - 1):xi + 2].max() < np.linalg.norm(np.subtract(p, cam['eye'])) - tol
def tag2d(fr, cam, p, img, h=.42, k=1., lo=34, hi=230, rot=0.):
    if k <= .02 or _depth(cam, p) < .4: return
    x, y = project(cam, p); hp = min(max(_ppm(cam, p) * h, lo), hi) * k; s = hp / img.shape[0]
    if hp < 4 or not (-400 < x < W + 400 and -300 < y < H + 300): return
    im = cv2.resize(img, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
    if rot: hh, ww = im.shape[:2]; d_ = int(math.hypot(hh, ww)) + 2; M = cv2.getRotationMatrix2D((ww / 2, hh / 2), rot, 1.); M[0, 2] += d_ / 2 - ww / 2; M[1, 2] += d_ / 2 - hh / 2; im = cv2.warpAffine(im, M, (d_, d_), flags=cv2.INTER_LINEAR)
    m = im.shape[1] / 2 + 16; x = min(max(x, m), W - m) if im.shape[1] < W - 40 and -60 < x < W + 60 else x      # keep a readable tag inside the frame
    blit(fr, im, x, y)
def glow2d(fr, cam, p, r, col, k=1.):
    if k <= .01 or _depth(cam, p) < .3 or _hidden(p, cam, .8): return
    x, y = project(cam, p); R = _ppm(cam, p) * r; R = min(max(R, 34), 900); n = int(R * 2)
    if n < 6: return
    x0, y0 = int(x - R), int(y - R); X0, Y0 = max(0, x0), max(0, y0); X1, Y1 = min(W, x0 + n), min(H, y0 + n)
    if X1 <= X0 or Y1 <= Y0: return
    g = cv2.resize(_glow(), (n, n), interpolation=cv2.INTER_LINEAR)[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0, None] * k
    add_ = (g * np.array(col, np.float32)); fr[Y0:Y1, X0:X1] = np.clip(fr[Y0:Y1, X0:X1].astype(np.float32) + add_, 0, 255).astype(np.uint8)
def sign2d(fr, cam, img, corners, op=1.):
    """image on a 3D quad (TL, TR, BR, BL), hidden by people standing in front of it"""
    zs = [_depth(cam, c) for c in corners]
    if min(zs) < .3: return
    dst = np.float32([project(cam, c) for c in corners]); x0, y0 = np.floor(dst.min(0)).astype(int); x1, y1 = np.ceil(dst.max(0)).astype(int)
    X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if X1 - X0 < 3 or Y1 - Y0 < 3: return
    h, w = img.shape[:2]; Mx = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), dst - np.float32([X0, Y0])); wp_ = cv2.warpPerspective(img, Mx, (X1 - X0, Y1 - Y0), flags=cv2.INTER_AREA)
    dep = getattr(story._E, '_last_dep', None)
    if dep is not None:
        e, f, r, u, th = _cam(cam); a, b_, c = (np.array(corners[i], np.float64) for i in (0, 1, 3)); n = np.cross(b_ - a, c - a); n /= np.linalg.norm(n); num = (a - e) @ n
        xs = (np.arange(270) + .5) / 270 * 2 - 1; ys = 1 - (np.arange(480) + .5) / 480 * 2; asp = W / H
        d = f[None, None] + xs[None, :, None] * th * asp * r[None, None] + ys[:, None, None] * th * u[None, None]; L = np.linalg.norm(d, axis=-1); den = (d @ n); rad = np.where(np.abs(den) > 1e-6, num / den, 1e6) * L
        ok = (dep > rad - .14).astype(np.float32); ok = cv2.resize(ok, (W, H), interpolation=cv2.INTER_LINEAR)[Y0:Y1, X0:X1, None]; wp_ = (wp_.astype(np.float32) * ok * op).astype(np.uint8)
    D = fr[Y0:Y1, X0:X1].astype(np.uint16); A = (255 - wp_[..., 3:]).astype(np.uint16); fr[Y0:Y1, X0:X1] = np.minimum(wp_[..., :3] + (D * A + 127) // 255, 255).astype(np.uint8)
def flash2d(fr, cam, amt): fr[:] = cv2.add(fr, np.full_like(fr, int(max(0, amt))))
_dd0 = story.draw_decal
def _decal(fr, cam, img, cs):
    if isinstance(img, str):
        return dict(glow=glow2d, tag=tag2d, sign=sign2d, flash=flash2d)[img](fr, cam, *cs)
    return _dd0(fr, cam, img, cs)
story.draw_decal = _decal
def money(v): return '$' + format(int(round(v)), ',')
def tag(p, txt, col=None, h=.42, k=1., **kw):
    """money tag over a head; p = head top point"""
    col = col or (RED if txt == '$0' else GREEN); return ('tag', (p, tag_img(txt, col), h, k)) if not kw else ('tag', (p, tag_img(txt, col), h, k, kw.get('lo', 34), kw.get('hi', 230), kw.get('rot', 0.)))
def quest(p, top='SAVE HIM', price='$1,000,000', col=GREEN, h=1.05, k=1., hi=330, lo=150): return ('tag', (p, quest_img(top, price, col), h, k, lo, hi))
def over(o, up=.95): return tuple((o['head'] @ np.array([0, up, 0, 1.], np.float32))[:3]) if False else (float(o['head'][0, 3]), float(o['head'][1, 3]) + up, float(o['head'][2, 3]))

@lru_cache(maxsize=16)
def board_img(lines, col=(255, 180, 50), w=900, h=300, bg=(24, 26, 38)):
    im = Image.new('RGBA', (w, h), bg + (255,)); d = ImageDraw.Draw(im); d.rounded_rectangle([6, 6, w - 6, h - 6], 24, outline=(70, 76, 96, 255), width=8); n = len(lines)
    for i, l in enumerate(lines):
        f = ImageFont.truetype(FB, int(min(h / n * .62, 150)))
        while f.getlength(l) > w * .88: f = ImageFont.truetype(FB, f.size - 4)
        d.text((w / 2, h * (i + .5) / n + (6 if i == 0 else -6)), l, font=f, fill=col + (255,), anchor='mm')
    return pil2np(im)
@lru_cache(maxsize=4)
def rule_sign_img(w=1500, h=560):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([4, 4, w - 4, h - 4], 50, fill=(255, 206, 48, 255), outline=(18, 16, 30, 255), width=14)
    d.rounded_rectangle([28, 28, w - 28, h - 28], 36, outline=(255, 255, 255, 255), width=8)
    d.text((w / 2, 168), 'SAVE A LIFE', font=ImageFont.truetype(FB, 170), fill=(18, 16, 30, 255), anchor='mm'); d.text((w / 2, 378), 'GET $1,000,000', font=ImageFont.truetype(FB, 172), fill=(214, 40, 48, 255), anchor='mm'); return pil2np(im)
WALL_Z = 6.40
def wall_sign(cx, cy, w, img, z=WALL_Z):
    """poster on the back wall (seen from the tracks, so its left edge is at +x)"""
    hh = w * img.shape[0] / img.shape[1]; return ('sign', (img, [(cx + w / 2, cy + hh / 2, z), (cx - w / 2, cy + hh / 2, z), (cx - w / 2, cy - hh / 2, z), (cx + w / 2, cy - hh / 2, z)]))
def rule_sign(cx=0., cy=3.55, w=5.0): return wall_sign(cx, cy, w, rule_sign_img())
@lru_cache(maxsize=2)
def push_sign(w=700, h=760):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([6, 6, w - 6, h - 6], 40, fill=(255, 255, 255, 255), outline=(214, 40, 48, 255), width=26)
    cx, cy = w / 2, 252; d.ellipse([cx - 165, cy - 165, cx + 165, cy + 165], outline=(214, 40, 48, 255), width=34)
    for px_, col in ((cx - 62, (30, 34, 48, 255)), (cx + 66, (30, 34, 48, 255))): d.ellipse([px_ - 26, cy - 92, px_ + 26, cy - 40], fill=col); d.rounded_rectangle([px_ - 27, cy - 32, px_ + 27, cy + 92], 12, fill=col)
    d.line([cx - 40, cy - 8, cx + 38, cy - 8], fill=(30, 34, 48, 255), width=20); d.line([cx - 112, cy + 112, cx + 112, cy - 112], fill=(214, 40, 48, 255), width=30)
    d.text((cx, 520), 'DO NOT', font=ImageFont.truetype(FB, 112), fill=(30, 34, 48, 255), anchor='mm'); d.text((cx, 640), 'PUSH', font=ImageFont.truetype(FB, 132), fill=(214, 40, 48, 255), anchor='mm'); return pil2np(im)
@lru_cache(maxsize=2)
def gap_sign(w=900, h=420):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([6, 6, w - 6, h - 6], 40, fill=(30, 74, 160, 255), outline=(255, 255, 255, 255), width=16)
    d.text((w / 2, 138), 'MIND', font=ImageFont.truetype(FB, 150), fill=(255, 255, 255, 255), anchor='mm'); d.text((w / 2, 290), 'THE GAP', font=ImageFont.truetype(FB, 150), fill=(255, 206, 48, 255), anchor='mm'); return pil2np(im)
@lru_cache(maxsize=2)
def hero_poster(w=640, h=960):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([4, 4, w - 4, h - 4], 34, fill=(255, 255, 255, 255), outline=(18, 16, 30, 255), width=12); ins = Image.new('RGBA', (w - 68, h - 68), (46, 140, 230, 255)); di = ImageDraw.Draw(ins); cx_, cy_ = w / 2 - 34, 436
    for k in range(18): a = k / 18 * 2 * math.pi; di.polygon([(cx_, cy_), (cx_ + 900 * math.cos(a), cy_ + 900 * math.sin(a)), (cx_ + 900 * math.cos(a + .17), cy_ + 900 * math.sin(a + .17))], fill=(86, 172, 246, 255))
    im.paste(ins, (34, 34)); d = ImageDraw.Draw(im)
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vic_bust.png')
    if os.path.exists(p): v = Image.open(p).convert('RGBA'); s_ = 560 / v.width; v = v.resize((560, int(v.height * s_)), Image.LANCZOS); im.paste(v, (int(w / 2 - 280), int(790 - v.height)), v); d = ImageDraw.Draw(im)
    d.rectangle([34, 770, w - 34, h - 34], fill=(255, 206, 48, 255)); d.rectangle([34, 34, w - 34, 190], fill=(214, 40, 48, 255))
    d.text((w / 2, 112), 'TOWN HERO', font=ImageFont.truetype(FB, 84), fill=(255, 255, 255, 255), anchor='mm'); d.text((w / 2, 832), 'VICTOR', font=ImageFont.truetype(FB, 104), fill=(18, 16, 30, 255), anchor='mm'); d.text((w / 2, 896), '90 LIVES SAVED', font=ImageFont.truetype(FB, 48), fill=(214, 40, 48, 255), anchor='mm')
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([4, 4, w - 4, h - 4], 34, fill=255); im.putalpha(Image.fromarray(np.minimum(np.array(im)[..., 3], np.array(m)))); return pil2np(im)
def posters():
    """what hangs on the back wall in every station shot"""
    return [wall_sign(-4.0, 4.0, 1.9, hero_poster()), wall_sign(3.25, 4.25, 1.5, push_sign()), wall_sign(6.4, 4.0, 2.3, gap_sign()), wall_sign(-8.2, 4.0, 2.3, gap_sign()), wall_sign(11.2, 4.0, 1.9, hero_poster())]

# ================================================================== money effects (3D)
def coin3(b, p, yaw, tilt, s=.34): b.addM(T(p) @ Rm(rotY(yaw)) @ Rm(rotX(math.pi / 2 + tilt)) @ Sc((s, s * .2, s)), '#FFCB2E', mesh=CYL, emis=.5, fog=.3); b.addM(T(p) @ Rm(rotY(yaw)) @ Rm(rotX(math.pi / 2 + tilt)) @ Sc((s * .62, s * .26, s * .62)), '#FFE58A', mesh=CYL, emis=.6, fog=.3)
def bill(b, p, a, c, s=.5): b.addM(T(p) @ Rm(rotY(a)) @ Rm(rotX(c)) @ Sc((s, .025, s * .46)), '#4CC46A', emis=.3, fog=.3); b.addM(T(p) @ Rm(rotY(a)) @ Rm(rotX(c)) @ Sc((s * .3, .035, s * .3)), '#C9F5CF', mesh=CYL, emis=.3, fog=.3)
def cash_burst(b, c, t, t0, n=36, v=6.5, seed=0, dur=1.5, s=1., spread=1.):
    """coins and bills exploding out of point c"""
    u = t - t0
    if not (0 <= u < dur): return
    rg = np.random.default_rng(seed)
    for i in range(n):
        a = rg.uniform(0, 2 * math.pi); up = rg.uniform(.45, 1.25) * v; hv = rg.uniform(.2, .75) * v * .55 * spread; dr = .9 if i % 3 else 1.6
        x = c[0] + math.sin(a) * hv * u; z = c[2] + math.cos(a) * hv * u; y = c[1] + up * u - 6.4 * u * u; k = min(1., u / .08) * clamp((dur - u) / .25) * s
        if k <= 0: continue
        if i % 3: coin3(b, (x, y, z), a + u * rg.uniform(4, 12), u * rg.uniform(-9, 9), .34 * k)
        else: bill(b, (x, y, z), a + u * 4, u * rg.uniform(-7, 7), .6 * k)
def cash_rain(b, c, t, n=26, w=5., h=5., d=3., seed=0, sp=2.2, s=1.):
    """bills and coins drifting down around c (centre of the volume)"""
    rg = np.random.default_rng(seed)
    for i in range(n):
        x0, z0, ph, v = rg.uniform(-w / 2, w / 2), rg.uniform(-d / 2, d / 2), rg.uniform(0, 1), rg.uniform(.75, 1.3) * sp; y = h / 2 - ((t * v / h + ph) % 1.) * h
        p = (c[0] + x0 + .25 * math.sin(t * 2 + i), c[1] + y, c[2] + z0)
        if i % 2: bill(b, p, t * 2.2 + i, math.sin(t * 5 + i) * .9, .5 * s)
        else: coin3(b, p, t * 5 + i, .3 * math.sin(t * 4 + i), .3 * s)
CONF = ['#FFD23F', '#FF5A5F', '#4E8DF5', '#4DC36B', '#F08CC0', '#FFFFFF']
def confetti(b, c, t, n=60, w=8., h=6., d=5., seed=1, sp=2.4):
    rg = np.random.default_rng(seed)
    for i in range(n):
        x0, z0, ph, v = rg.uniform(-w / 2, w / 2), rg.uniform(-d / 2, d / 2), rg.uniform(0, 1), rg.uniform(.7, 1.3) * sp; y = h / 2 - ((t * v / h + ph) % 1.) * h
        b.addM(T((c[0] + x0 + .3 * math.sin(t * 3 + i), c[1] + y, c[2] + z0)) @ Rm(rotY(t * 6 + i)) @ Rm(rotX(t * 8 + i)) @ Sc((.14, .02, .09)), CONF[i % 6], emis=.35, fog=.3)
def sparks(b, p, t, n=16, seed=0, r=1.4, up=1.4, col='#FFB347', dirx=1.):
    rg = np.random.default_rng(seed)
    for i in range(n):
        ph = rg.uniform(0, 1); u = (t * 3.2 + ph) % 1.; vx, vy, vz = rg.uniform(.3, 1.) * r * dirx, rg.uniform(.1, 1.) * up, rg.uniform(-.5, .5) * r
        b.add((p[0] + vx * u, p[1] + vy * u - 1.6 * u * u, p[2] + vz * u), (.075 * (1 - u) + .012, .016, .016), col if i % 3 else '#FFF0B0', emis=1.6, fog=.1)

# ================================================================== the cast
L = RF.LOOKS
L['vic'] = dict(skin='#F2C9A0', hair='#17171C', hs='short', top='#FFFFFF', top2='#000000', tpat=None, coat='#F7B916', pants='#F0AE10', shoe='#6B4310', sole='#FFE9A8', lod='hi')
L['vic0'] = dict(L['vic'], coat='#8C8C90', pants='#77777C', shoe='#3A3A3E', sole='#BDBDBD')            # after he loses everything
L['leo'] = dict(skin='#F6D2AE', hair='#E9C24A', hs='short', top='#FF7A1A', top2='#000000', tpat=None, pants='#2F56A8', shoe='#FFFFFF', sole='#D8D8D8', lod='hi')
_C = [('#8D5A3A', '#1A1A1E', 'short', '#4E8DF5', None, '#2B3550'), ('#F6D2AE', '#7A4A22', 'pony', '#F06AA6', None, '#4A4F78'), ('#C98F62', '#2A1A12', 'bun', '#55C7A5', None, '#5A3B6E'),
      ('#F2C9A0', '#D8622A', 'short', '#8E6BE8', 'stripes', '#33415E'), ('#6E4A33', '#151515', 'long', '#FFD23F', None, '#3D6AA8'), ('#F6D2AE', '#EFD07A', 'bob', '#E5484D', None, '#32405F'),
      ('#E3B083', '#3A2418', 'cap', '#3FAE5A', None, '#6B563C'), ('#8D5A3A', '#1A1A1E', 'pig', '#FF9F43', 'stripes', '#3B4A7A'), ('#F2C9A0', '#C9C9CE', 'short', '#6C7A93', None, '#3C3C46'),
      ('#C98F62', '#17171C', 'long2', '#E86FA8', None, '#2E3A5C'), ('#F6D2AE', '#5A3A1E', 'short', '#2FA8E0', 'plaid', '#4B3B2E'), ('#6E4A33', '#2A2A2E', 'short', '#F4F1E8', None, '#7A4E28')]
CROWD_L = []
for i, (sk, hr, hs, tp, pt_, pn) in enumerate(_C):
    n_ = 'c%d' % i; L[n_] = dict(skin=sk, hair=hr, hs='capmesh' if hs == 'cap' else hs, top=tp, top2='#FFFFFF' if pt_ == 'stripes' else '#1E2A44', tpat=pt_, pants=pn, shoe=['#F4F4F0', '#30323A', '#7A4A2A'][i % 3], sole='#F2F0EA', cap='#E5484D', tie='#FFD23F')
    CROWD_L.append(n_)
def jake(b, p, yaw, **kw): return char(b, p, yaw, 'me', **kw)
def emma(b, p, yaw, **kw): return char(b, p, yaw, 'sis', **kw)
def vic(b, p, yaw, grey=0., **kw):
    lk = 'vic'
    if grey > 0:
        mix = lambda a, c: '#%02X%02X%02X' % tuple(int(x * 255 + (y - x) * 255 * grey) for x, y in zip(hexc(a), hexc(c))); lk = dict(L['vic'], coat=mix(L['vic']['coat'], L['vic0']['coat']), pants=mix(L['vic']['pants'], L['vic0']['pants']), shoe=mix(L['vic']['shoe'], L['vic0']['shoe']))
    return char(b, p, yaw, lk, **kw)
def leo(b, p, yaw, **kw): return char(b, p, yaw, 'leo', **kw)
AMT = [0, 1e6, 2e6, 0, 1e6, 3e6, 0, 1e6, 0, 2e6, 1e6, 0]
def spots(n, x0, x1, z0, z1, seed=0, avoid=(), gap=.95):
    rg = np.random.default_rng(seed); out = []; k = 0
    while len(out) < n and k < 6000:
        k += 1; p = (float(rg.uniform(x0, x1)), PLAT_Y, float(rg.uniform(z0, z1)))
        if all((p[0] - a[0]) ** 2 + (p[2] - a[1]) ** 2 > a[2] ** 2 for a in avoid) and all((p[0] - q[0]) ** 2 + (p[2] - q[2]) ** 2 > gap * gap for q in out): out.append(p)
    return out
def crowd(b, T_, pts, look_at, expr='neutral', seed=0, arms=None, jump=0., mix=.15, base=PLAT_Y):
    """arms: None | 'up' (cheer) | 'mouth' (hands to the face) | 'point'. Returns the head-top points for tags."""
    rg = np.random.default_rng(seed + 11); tops = []
    for i, p in enumerate(pts):
        lk = CROWD_L[(i * 5 + seed) % len(CROWD_L)]; yaw = math.atan2(look_at[0] - p[0], look_at[2] - p[2]) + rg.uniform(-.2, .2); r1, r2 = rg.random(), rg.random()
        a = None
        if arms == 'up': w = math.sin(T_ * 11 + i * 1.7) * .3; a = {'l': (-2.7 + w, .3), 'r': (-2.7 - w, .3)}
        elif arms == 'mouth' and r1 < .7: a = {'l': (-2.05, -.28), 'r': (-2.05, -.28)}
        elif arms == 'point' and r1 < .75: a = {'r': (-1.5, .0)}
        j = abs(math.sin(T_ * 7 + i * 1.3)) * jump * (.6 + .8 * r2)
        o = char(b, p, yaw, lk, expr=expr if r2 > mix else ('shock' if expr in ('shock', 'worried') else 'happy' if expr == 'happy' else 'neutral'), arms=a, blink=blink(T_, i + seed), head=bob(T_, i * .7), jump=j)
        tops.append((o, AMT[(i * 7 + seed) % len(AMT)]))
    return tops
def crowd_tags(tops, cam, h=.34, k=1., near=3.2, far=16., limit=7):
    out = []
    for o, v in tops:
        p = over(o, .98); d = _depth(cam, p)
        if near < d < far: out.append((d, tag(p, money(v), h=h, k=k, lo=22, hi=80)))
    return [t for _, t in sorted(out, key=lambda x: -x[0])][-limit:]
