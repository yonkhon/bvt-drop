"""'Five crazy rules' (24 Dec 2026): a bright town with a rule board, a bakery, a clock tower, Jake's door with eleven locks, a bunker,
and the thing his shadow turns into. Everyone is a Roblox avatar (printed clothes, one-piece hair)."""
from common_ml import *
import common_ml as CM, story
from pophelp import beam, pop, burst
PI = math.pi; HPI = PI / 2
# ================================================================== places
BZ, BXC = -1.0, -3.0                    # the rule board (faces +z)
BW, BH, BY = 3.0, 3.9, 2.75             # its panel
TZ_, TOPY = -30., 13.                   # clock tower
BKX = 300.                              # bakery street (facade faces +z)
HLX = -300.                             # hallway with Jake's door (z 0) / bedroom (z 40)
RMZ = 40.
BNX, BNZ = 300., 60.                    # bunker
HC = ['#FF8A65', '#4DB6AC', '#FFC04D', '#9575CD', '#64B5F6', '#F0709A', '#81C784', '#E57373']
RC = ['#A63A3A', '#3F5E8C', '#6A3F8C', '#2F7A5B', '#8C4A2A']
def quad(cx, cy, w, h, z, face=1):
    """TL TR BR BL as the viewer sees it; face +1: seen from +z, -1: seen from -z"""
    s = face; return [(cx - s * w / 2, cy + h / 2, z), (cx + s * w / 2, cy + h / 2, z), (cx + s * w / 2, cy - h / 2, z), (cx - s * w / 2, cy - h / 2, z)]
def wall_img(img, cx, cy, w, z, face=1, h=None): return ('sign', (img, quad(cx, cy, w, h or w * img.shape[0] / img.shape[1], z, face)))
def ground_img(img, foot, ang, L, w, y=.09, tol=.3):
    """image lying on the ground: its bottom edge at foot, stretching L metres in direction ang (0 = +z)"""
    dx, dz = math.sin(ang), math.cos(ang); rx, rz = -dz, dx      # right-hand side when looking along the direction from the feet
    p = lambda a, s_: (foot[0] + dx * L * a + rx * s_ * w / 2, y, foot[2] + dz * L * a + rz * s_ * w / 2)
    return ('gsign', (img, [p(1, -1), p(1, 1), p(0, 1), p(0, -1)], tol))

def town_static(b):
    r = np.random.default_rng(11)
    b.add((0, -.5, -20), (500, 1, 500), '#5DBB46'); b.add((0, .01, -25), (9, .04, 110), '#5A6173')
    for z in np.arange(-80, -6, 4.): b.add((0, .04, z), (.2, .02, 2.), '#FFD23F')
    b.add((0, .03, 4.), (22, .06, 21.), '#E2A96B', pat='tiles', col2='#CC8F52')
    for s in (-1, 1): b.add((s * 6., .08, -45), (3., .16, 76), '#E9DCC4'); b.add((s * 4.6, .1, -45), (.2, .2, 76), '#C9B99C')
    for s in (-1, 1):
        z = -78.; k = 0
        while z < 30:
            w = float(r.uniform(8, 10)); house(b, s * 14.4, z + w / 2, face=-s, w=w - 1.2, d=7., h=float(r.uniform(4.8, 6.2)), col=HC[(k * 3 + (s > 0) * 4) % 8], roof=RC[(k + (s > 0)) % 5], door=['#E23B3B', '#2F6FDF', '#F2C94C', '#2FAF6F'][k % 4], seed=k)
            if r.random() < .55 and abs(z + w / 2) > 9: tree(b, s * 8.9, z + w / 2 + w * .35, h=float(r.uniform(4, 5.5)), seed=k + 40)
            z += w; k += 1
    for i in range(9): cloud(b, r.uniform(-80, 80), r.uniform(34, 58), r.uniform(-200, -120), s=r.uniform(1.2, 2.), seed=i)
    for i in range(6): cloud(b, r.uniform(-80, 80), r.uniform(34, 58), r.uniform(120, 200), s=r.uniform(1.2, 2.), seed=i + 20)
    for i in range(14): x = r.uniform(-160, 160); b.add((x, -4, r.uniform(-260, -200)), (r.uniform(60, 110), r.uniform(30, 50), 40), ['#4FA84A', '#5DB85C', '#6FC76B'][i % 3], mesh=SPH, fog=1.)
    for i in range(14): x = r.uniform(-160, 160); b.add((x, -4, r.uniform(200, 260)), (r.uniform(60, 110), r.uniform(30, 50), 40), ['#4FA84A', '#5DB85C', '#6FC76B'][i % 3], mesh=SPH, fog=1.)
    # the clock tower at the end of the street
    b.add((0, TOPY / 2, TZ_), (4.4, TOPY, 4.4), '#F0B35A', pat='brick', col2='#D9963C')
    for sx in (-1, 1):
        for sz in (-1, 1): b.add((sx * 2.1, TOPY / 2, TZ_ + sz * 2.1), (.5, TOPY + .1, .5), '#FFF1D6')
    b.add((0, TOPY - .1, TZ_), (5.2, .5, 5.2), '#FFF1D6'); b.add((0, TOPY + .17, TZ_), (4.9, .06, 4.9), '#C0504D')
    for i in range(5):
        for s in (-1, 1): b.add((-2.2 + i * 1.1, TOPY + .42, TZ_ + s * 2.35), (.5, .5, .3), '#FFF1D6'); b.add((s * 2.35, TOPY + .42, TZ_ - 2.2 + i * 1.1), (.3, .5, .5), '#FFF1D6')
    b.add((0, 10., TZ_ + 2.23), (3.5, 3.5, .1), '#8C4A2A', mesh=RBOX); b.add((0, 1.4, TZ_ + 2.25), (1.4, 2.8, .1), '#7A3B2A')
    # lamp posts round the square
    for x, z in ((4.6, -4.), (-6.6, 4.), (4.6, 7.)): b.add((x, 2.1, z), (.14, 4.2, .14), '#2B2F48', mesh=CYL); b.add((x, 4.25, z), (.46, .46, .46), '#FFE9A8', mesh=SPH, emis=.7, fog=.3); b.add((x, .15, z), (.4, .3, .4), '#2B2F48', mesh=CYL)
    # the rule board: posts, frame, little roof
    for sx in (-1, 1): b.add((BXC + sx * (BW / 2 + .12), 2.5, BZ), (.24, 5., .24), '#7A4A26'); b.add((BXC + sx * (BW / 2 + .12), .2, BZ), (.5, .4, .5), '#B9B2A6')
    b.add((BXC, BY, BZ - .02), (BW + .1, BH + .1, .14), '#8A5730'); b.add((BXC, BY + BH / 2 + .1, BZ + .02), (BW + .3, .2, .26), '#6A3F20'); b.add((BXC, BY - BH / 2 - .1, BZ + .02), (BW + .3, .2, .26), '#6A3F20')
    b.addM(T((BXC, BY + BH / 2 + .62, BZ)) @ Sc((BW + 1.0, .75, 1.0)), '#C0392B', mesh=WEDGE)

def bakery_static(b):
    x = BKX; b.add((x, -.5, 0), (120, 1, 80), '#5DBB46'); b.add((x, .02, 3.), (60, .06, 12.), '#E2A96B', pat='tiles', col2='#CC8F52'); b.add((x, .03, 13), (60, .05, 8.), '#5A6173')
    b.add((x, 3., -6.2), (10., 6., 6.), '#F58FA8'); b.add((x, 6.1, -6.1), (10.6, .4, 6.6), '#A63A3A'); b.add((x, 4.75, -3.12), (6.4, 1.15, .12), '#7A3B2A', mesh=RBOX)
    for i in range(9): b.addM(T((x - 4. + i, 3.72, -2.55)) @ Rm(rotX(.55)) @ Sc((1., .08, 1.5)), '#E5484D' if i % 2 == 0 else '#FFF6E2')
    b.add((x - 2.2, 1.95, -3.17), (4.2, 2.0, .1), '#FFFFFF', mesh=RBOX); b.add((x - 2.2, 1.95, -3.1), (3.9, 1.7, .06), '#8A5A3A', emis=.1)
    for i in range(5):
        for j in range(2): b.add((x - 3.7 + i * .75, 1.42 + j * .72, -3.0), (.56, .28, .3), ['#D98E3F', '#C97A2E', '#E9B060'][(i + j) % 3], mesh=SPH); b.add((x - 2.2, 1.24 + j * .72, -3.0), (3.8, .06, .3), '#F0D9B0') if i == 0 else None
    b.add((x + 2.1, 1.3, -3.17), (1.7, 2.7, .1), '#FFFFFF', mesh=RBOX)
    for sx, c, c2 in ((-1, '#4DB6AC', '#2F7A5B'), (1, '#9575CD', '#6A3F8C')):
        b.add((x + sx * 10.2, 2.7, -6.2), (9.6, 5.4, 6.), c); b.add((x + sx * 10.2, 5.5, -6.1), (10., .35, 6.5), c2)
        for q in (-2.4, 0, 2.4): b.add((x + sx * 10.2 + q, 3.9, -3.15), (1.3, 1.3, .1), '#FFFFFF'); b.add((x + sx * 10.2 + q, 3.9, -3.1), (1.05, 1.05, .08), '#BFE3F7', emis=.25); b.add((x + sx * 10.2 + q, 1.6, -3.15), (1.3, 1.6, .1), '#FFFFFF'); b.add((x + sx * 10.2 + q, 1.6, -3.1), (1.05, 1.35, .08), '#7FB4D9', emis=.2)
    for i in range(6): cloud(b, x + (i - 2.5) * 22, 26 + (i % 3) * 7, -90 - (i % 2) * 20, s=1.4, seed=i)
    for i in range(6): tree(b, x - 26 + i * 10.4, -13., h=6.5, seed=i)
    b.add((x + 4.1, 2.1, -1.6), (.14, 4.2, .14), '#2B2F48', mesh=CYL); b.add((x + 4.1, 4.25, -1.6), (.46, .46, .46), '#FFE9A8', mesh=SPH, emis=.7, fog=.3)

def hall_static(b):
    x = HLX; b.add((x, -.06, 2.5), (9, .12, 9), '#A8683C', pat='planks', col2='#8C5229'); b.add((x, 2.2, -.2), (9, 4.4, .2), '#3E9C93'); b.add((x, .55, -.08), (9, 1.1, .06), '#F4E3C2'); b.add((x, 1.13, -.06), (9, .1, .1), '#FFF6E2')
    for sx in (-1, 1): b.add((x + sx * 3.4, 2.2, 2.5), (.2, 4.4, 6.), '#38908A'); b.add((x + sx * 3.28, .55, 2.5), (.06, 1.1, 6.), '#F4E3C2')
    b.add((x, 4.45, 2.5), (9, .1, 9), '#F4E9D2'); b.add((x, 1.36, -.06), (1.72, 2.86, .1), '#FFF6E2'); b.add((x, 1.3, -.0), (1.46, 2.62, .1), '#B5562E')
    for dx in (-.34, .34):
        for dy, hh in ((.62, .9), (1.85, 1.1)): b.add((x + dx, dy, .06), (.5, hh, .03), '#9C4522')
    for sx in (-1, 1): b.add((x + sx * 1.7, 2.55, -.02), (.16, .3, .16), '#C99A2E'); b.add((x + sx * 1.7, 2.8, .06), (.32, .36, .3), '#FFE1A0', mesh=SPH, emis=1.)
    b.add((x, .02, 1.7), (2.6, .03, 1.6), '#C0392B')
def bedroom_static(b):
    x, z = HLX, RMZ; b.add((x, -.06, z + 2.), (8, .12, 9), '#8C5E3C', pat='planks', col2='#734A2C'); b.add((x, 3.4, z - 2.1), (8, 6.8, .2), '#4A63A8'); b.add((x - 3.3, 2.2, z + 2.), (.2, 4.4, 8.4), '#425A9C'); b.add((x + 3.3, 2.2, z + 2.), (.2, 4.4, 8.4), '#425A9C'); b.add((x, .16, z - 1.96), (8, .3, .06), '#F4E9D2')
    b.add((x, .34, z - .9), (2.9, .5, 1.6), '#8C5229', mesh=RBOX); b.add((x, .66, z - .9), (2.7, .3, 1.45), '#FFF6E2', mesh=RBOX); b.add((x - 1.42, .95, z - .9), (.14, 1.3, 1.7), '#6A3F20', mesh=RBOX); b.add((x - 1.02, .9, z - .9), (.55, .24, 1.05), '#FFFFFF', mesh=RBOX)
    b.add((x + 2.1, 2.5, z - 1.98), (1.3, 1.6, .08), '#FFFFFF'); b.add((x + 2.1, 2.5, z - 1.93), (1.1, 1.4, .06), '#1E2A5C', emis=.5); b.add((x + 2.2, 2.75, z - 1.88), (.5, .5, .04), '#FFF6D0', mesh=SPH, emis=1.2); b.add((x + 2.1, 2.5, z - 1.87), (.06, 1.4, .04), '#FFFFFF'); b.add((x + 2.1, 2.5, z - 1.87), (1.1, .06, .04), '#FFFFFF')
    b.add((x, .02, z + .9), (2.4, .03, 1.5), '#E5484D')
def bunker_static(b):
    x, z = BNX, BNZ; b.add((x, -.06, z + 1.), (9, .12, 10), '#7A7F8A'); b.add((x, 1.9, z - 3.), (9, 3.8, .2), '#9AA3AD', pat='brick', col2='#828B96')
    for sx in (-1, 1): b.add((x + sx * 3.3, 1.9, z + 1.), (.2, 3.8, 9.), '#8D96A1', pat='brick', col2='#76808C')
    b.add((x, 3.8, z + 1.), (9, .15, 10), '#6C7480'); b.add((x, 3.55, z - .2), (9, .22, .22), '#C98F2A', mesh=CUBE); b.add((x - 2.2, 3.4, z + .5), (.18, .18, 8.), '#B9473A')
    for j in range(3):
        b.add((x + 2.2, .9 + j * .75, z - 2.7), (1.9, .07, .5), '#8A5730')
        for i in range(6): b.add((x + 1.45 + i * .3, 1.1 + j * .75, z - 2.7), (.22, .32, .22), ['#E5484D', '#FFC04D', '#64B5F6'][(i + j) % 3], mesh=CYL)
def rstatic():
    b = B(); town_static(b); bakery_static(b); hall_static(b); bedroom_static(b); bunker_static(b); return b

# ================================================================== light
DAY = dict(SUNNY, sc=(0, 0, 0), L=(-.42, .8, .5), sun=(1.02, .95, .82), amb=.62, sp=(.78, .88), sr=.05, shr=15., spec=.26, fogd=300.)
MORN = dict(DAY, L=(.6, .5, .5), sun=(1.05, .86, .62), top=(.36, .56, .93), mid=(.72, .78, .96), hor=(1., .86, .72))
DUSKY = dict(DAY, L=(.5, .42, .45), sun=(1.0, .7, .52), amb=.6, sky=(.55, .5, .75), gnd=(.36, .3, .34), fog=(.62, .45, .55), top=(.24, .2, .5), mid=(.72, .4, .55), hor=(1., .62, .4), sc=(0, 0, 0))
NITE = dict(NIGHT_EXT, L=(-.3, .75, .5), sun=(.42, .52, .92), amb=.62, sky=(.36, .44, .8), gnd=(.2, .2, .32), fog=(.12, .15, .32), fogd=120., top=(.03, .04, .14), mid=(.08, .11, .3), hor=(.18, .22, .46), sp=(.5, .8), sc=(0, 0, 0), sr=.05, rim=(.2, .28, .6), shs=.7, shr=15.)
def at_env(env, foc, lights=(), **kw): return dict(env, shc=foc, lights=list(env.get('lights', ())) + list(lights), **kw)
HALLE = dict(SUNNY_IN, L=(.2, .8, .6), sun=(.42, .36, .28), amb=.62, sky=(.8, .74, .66), gnd=(.5, .4, .32), shs=.4, shc=(HLX, 0, 1.), shr=5., lights=[((HLX - 1.7, 2.8, .7), 4.5, (.75, .55, .3)), ((HLX + 1.7, 2.8, .7), 4.5, (.75, .55, .3))])
BEDN = dict(SUNNY_IN, L=(.6, .7, .3), sun=(.12, .14, .3), amb=.55, sky=(.4, .46, .85), gnd=(.24, .22, .34), shs=.3, shc=(HLX, 0, RMZ), shr=5., lights=[((HLX + 1.7, 2.7, RMZ - .9), 5., (.42, .5, .9))])
BUNK = dict(SUNNY_IN, L=(.2, .9, .4), sun=(.2, .17, .12), amb=.42, sky=(.5, .46, .42), gnd=(.3, .26, .24), shs=.3, shc=(BNX, 0, BNZ), shr=6., lights=[((BNX, 3.1, BNZ + .3), 7., (1.2, .85, .45))])

# ================================================================== signs
YEL, INK = (255, 206, 48), (22, 18, 34)
def _fit(d, txt, sz, w):
    f = ImageFont.truetype(FB, sz)
    while f.getlength(txt) > w: f = ImageFont.truetype(FB, f.size - 3)
    return f
ROWS = (('1', 'NEVER BE LAST', 'IN LINE'), ('2', 'HEAR HUMMING?', "DON'T TURN AROUND"), ('3', "9 O'CLOCK:", 'LOCK THE DOOR'), ('4', 'FULL MOON:', 'HIDE IN THE BUNKER'), ('5', 'NEVER LET JAKE', 'FIND OUT'))
PXM = 400                                   # board pixels per metre
@lru_cache(maxsize=4)
def board_art(state=0):
    w, h = int(BW * PXM), int(BH * PXM); im = Image.new('RGBA', (w, h), (246, 226, 184, 255)); d = ImageDraw.Draw(im); rg = np.random.default_rng(3)
    for i in range(26): y = int(rg.uniform(0, h)); d.line([0, y, w, y + int(rg.uniform(-8, 8))], fill=(232, 206, 158, 255), width=int(rg.uniform(3, 9)))
    d.rectangle([0, 0, w, 270], fill=(196, 40, 44, 255)); d.text((w / 2, 140), 'TOWN RULES', font=_fit(d, 'TOWN RULES', 190, w - 110), fill=(255, 255, 255, 255), anchor='mm', stroke_width=5, stroke_fill=(90, 12, 20, 255))
    rh = (h - 270) / 5
    for i, (n, a, b_) in enumerate(ROWS):
        y0 = 270 + rh * i
        if i: d.line([40, y0, w - 40, y0], fill=(150, 108, 62, 255), width=8)
        cy = y0 + rh / 2; d.ellipse([46, cy - 86, 218, cy + 86], fill=(196, 40, 44, 255) if i < 4 else (22, 18, 34, 255)); d.text((132, cy), n, font=ImageFont.truetype(FB, 140), fill=(255, 255, 255, 255), anchor='mm')
        for t, yy, c in ((a, cy - 54, (22, 18, 34, 255)), (b_, cy + 54, (196, 40, 44, 255))):
            f_ = _fit(d, t, 118, w - 300)
            if i == 4 and (state == 0 or (state < 3 and t == b_)): continue
            d.text((258, yy), 'NEVER' if i == 4 and state == 1 else t, font=f_, fill=c, anchor='lm')
    return pil2np(im)
def row_y(i): rh = (BH * PXM - 270) / 5; return BY + BH / 2 - (270 + rh * (i + .5)) / PXM
def board_decal(state=0): return wall_img(board_art(state), BXC, BY, BW, BZ + .07, h=BH)
R5 = row_y(4)
def planks(b, u=-1., t0s=(0., .16, .34)):
    """the three boards nailed over rule 5; u = seconds since the ripping starts (they fly at the viewer)"""
    for i, (dy, a, w) in enumerate(((.2, .045, 3.35), (-.0, -.06, 3.4), (-.22, .04, 3.3))):
        q = max(0., u - t0s[i]) if u >= 0 else 0.
        M = T((BXC + (.4 if i % 2 else -.5) * q * 2.2, R5 + dy + 3.2 * q - 4.6 * q * q, BZ + .30 + i * .035 + 6.5 * q)) @ Rm(rotX(q * 9)) @ Rm(rotZ(a + q * 3 * (1 if i % 2 else -1)))
        b.addM(M @ Sc((w, .245, .06)), ['#A8683C', '#8C5229', '#B87A48'][i], mesh=RBOX)
        for sx in (-1.32, -1.16, 1.16, 1.32): b.addM(M @ T((sx, .0, .04)) @ Sc((.06, .06, .05)), '#3A3F4C', mesh=SPH)
@lru_cache(maxsize=24)
def hud_img(n, txt):
    f1 = ImageFont.truetype(FB, 150); f2 = ImageFont.truetype(FB, 74); a = f'RULE {n}'; w = int(max(f1.getlength(a), f2.getlength(txt))) + 130
    im = Image.new('RGBA', (w, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([14, 18, w - 8, 318], 44, fill=(0, 0, 0, 120)); d.rounded_rectangle([8, 8, w - 14, 306], 44, fill=(196, 40, 44, 255), outline=(255, 255, 255, 255), width=10)
    d.text((w / 2 - 3, 100), a, font=f1, fill=(255, 214, 64, 255), anchor='mm', stroke_width=7, stroke_fill=(60, 8, 16, 255)); d.text((w / 2 - 3, 236), txt, font=f2, fill=(255, 255, 255, 255), anchor='mm', stroke_width=4, stroke_fill=(60, 8, 16, 255)); return pil2np(im)
def hud2d(fr, cam, n, txt, u, dur, cy=330):
    if not (0 <= u < dur): return
    s = pop(u, 0., .2) * (1 + .012 * math.sin(u * 7)); im = hud_img(n, txt); s *= min(1., 960 / im.shape[1]); k = clamp((dur - u) / .14); s *= k
    if s > .05: blit(fr, cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_LINEAR), 540, cy)
_d0 = story.draw_decal
def _dec(fr, cam, img, cs):
    if isinstance(img, str) and img == 'gsign':
        o_ = story._E._last_dep; story._E._last_dep = o_ + (cs[2] - .14); CM.sign2d(fr, cam, cs[0], cs[1]); story._E._last_dep = o_; return
    if isinstance(img, str) and img == 'hud': return hud2d(fr, cam, *cs)
    if isinstance(img, str) and img == 'dark': fr[:] = (fr.astype(np.float32) * cs[0]).astype(np.uint8); return
    if isinstance(img, str) and img == 'torch': return torch2d(fr, cam, *cs)
    return _d0(fr, cam, img, cs)
story.draw_decal = _dec
def hud(n, txt, u, dur=2.0, cy=330): return ('hud', (n, txt, u, dur, cy))
def torch2d(fr, cam, p, r, dark=.16, tint=(1.08, 1.02, .86)):
    """a torch beam: everything outside a soft circle round 3D point p goes dark"""
    x, y = project(cam, p); R = CM._ppm(cam, p) * r; yy, xx = np.mgrid[0:H:8, 0:W:8].astype(np.float32); q = np.hypot(xx - x, yy - y) / R; m = np.clip(1.25 - q, 0, 1) ** .8; m = cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    f = fr.astype(np.float32); fr[:] = np.clip(f * dark * np.array([.7, .8, 1.25], np.float32) * (1 - m) + f * m * np.array(tint, np.float32), 0, 255).astype(np.uint8)
@lru_cache(maxsize=64)
def clock_img(mins):
    n = 700; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = n / 2; d.ellipse([8, 8, n - 8, n - 8], fill=(255, 250, 232, 255), outline=(60, 34, 20, 255), width=34)
    for k in range(12): a = k / 12 * 2 * PI; f = ImageFont.truetype(FB, 80); d.text((c + math.sin(a) * 252, c - math.cos(a) * 252), str(k or 12), font=f, fill=(30, 24, 40, 255), anchor='mm')
    for a, L_, w_, col in ((mins / 720 * 2 * PI, 150, 34, (30, 24, 40, 255)), (mins / 60 * 2 * PI, 225, 22, (196, 40, 44, 255))): d.line([c - math.sin(a) * 40, c + math.cos(a) * 40, c + math.sin(a) * L_, c - math.cos(a) * L_], fill=col, width=w_)
    d.ellipse([c - 30, c - 30, c + 30, c + 30], fill=(30, 24, 40, 255)); return pil2np(im)
def clock(mins=600): return wall_img(clock_img(int(mins)), 0, 10., 3.1, TZ_ + 2.32)
@lru_cache(maxsize=16)
def plate_img(txt, bg=(255, 206, 48), fg=(22, 18, 34), w=900, h=260, rim=(255, 255, 255)):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([6, 6, w - 6, h - 6], 40, fill=bg + (255,), outline=rim + (255,), width=14); L_ = txt.split('\n')
    for i, l in enumerate(L_): d.text((w / 2, h * (i + .5) / len(L_)), l, font=_fit(d, l, int(h / len(L_) * .72), w - 90), fill=fg + (255,), anchor='mm')
    return pil2np(im)
def shop_sign(): return wall_img(plate_img("RICO'S BAKERY", (122, 59, 42), (255, 230, 170), 1240, 220, (255, 206, 48)), BKX, 4.75, 6.2, -3.04)
@lru_cache(maxsize=16)
def poster_img(i, name, skin, hair, top):
    w, h = 520, 720; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rectangle([4, 4, w - 4, h - 4], fill=(255, 250, 236, 255), outline=(60, 50, 60, 255), width=8); d.rectangle([12, 12, w - 12, 150], fill=(196, 40, 44, 255)); d.text((w / 2, 82), 'MISSING', font=_fit(d, 'MISSING', 104, w - 60), fill=(255, 255, 255, 255), anchor='mm')
    d.rectangle([60, 180, w - 60, 560], fill=(150, 200, 235, 255)); cx = w / 2; d.rounded_rectangle([cx - 130, 440, cx + 130, 580], 20, fill=top + (255,)); d.rectangle([60, 560, w - 60, 600], fill=(255, 250, 236, 255)); d.rounded_rectangle([cx - 90, 270, cx + 90, 440], 34, fill=skin + (255,)); d.pieslice([cx - 108, 205, cx + 108, 385], 180, 360, fill=hair + (255,)); d.rectangle([cx - 108, 290, cx - 84, 350], fill=hair + (255,)); d.rectangle([cx + 84, 290, cx + 108, 350], fill=hair + (255,))
    for s in (-1, 1): d.ellipse([cx + s * 38 - 12, 336, cx + s * 38 + 12, 368], fill=(24, 20, 30, 255))
    d.arc([cx - 40, 360, cx + 40, 412], 20, 160, fill=(24, 20, 30, 255), width=9); d.text((w / 2, 650), name, font=_fit(d, name, 84, w - 60), fill=(22, 18, 34, 255), anchor='mm'); return pil2np(im)
@lru_cache(maxsize=4)
def note_img(col=(255, 255, 255)):
    im = Image.new('RGBA', (220, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for o_, c, w_ in ((0, (22, 18, 34, 255), 22), (0, col + (255,), 0)): g = w_ / 2; d.ellipse([28 - g, 168 - g, 98 + g, 224 + g], fill=c); d.rectangle([80 - g, 44 - g, 98 + g, 200], fill=c); d.polygon([(80 - g, 34 - g), (180 + g, 64), (180 + g, 118 + g), (80 - g, 84 + g)], fill=c)
    return pil2np(im)
def notes(cam, p, T_, n=4, dirx=1., rise=1.3, col=(255, 255, 255), h=.42, span=1.6, seed=0., k=1.):
    """music notes drifting away from p"""
    out = []
    for i in range(n):
        q = (T_ * .75 + i / n + seed) % 1.; out.append(('tag', ((p[0] + dirx * span * q, p[1] + rise * q * .55 + .22 * math.sin(q * 9 + i), p[2]), note_img(col), h, k * min(1., q * 6) * min(1., (1 - q) * 4), 20, 150, 14 * math.sin(T_ * 5 + i))))
    return out

# ================================================================== his shadow
SHW, SHH = 6.4, 5.6; SPX = 170
@lru_cache(maxsize=40)
def shadow_img(k8, e8, g8, al=215):
    """k 0..8: Jake's own shape -> the thing;  e 0..8 eyes open;  g 0..8 grin.  The feet stand on the bottom edge."""
    k, e, g_ = k8 / 30, e8 / 10, g8 / 10; w, h = int(SHW * SPX), int(SHH * SPX); S_ = 2; im = Image.new('L', (w * S_, h * S_), 0); d = ImageDraw.Draw(im); L_ = lambda a, b_: a + (b_ - a) * k
    P = lambda x, y: ((SHW / 2 + x) * SPX * S_, (SHH - y) * SPX * S_)
    H0 = L_(1.44, 2.55); sw = L_(.36, .8); fw = L_(.36, .5)          # Jake, stretched: long neck, two pairs of spider arms, the same haircut
    d.polygon([P(-fw, 0), P(-.03, 0), P(-.03, H0 * .45), P(.03, H0 * .45), P(.03, 0), P(fw, 0), P(L_(.36, .5), H0 * .5), P(sw, H0), P(-sw, H0), P(-L_(.36, .5), H0 * .5)], fill=255)
    nk = L_(.12, .2); d.polygon([P(-nk * 1.5, H0 - .05), P(-nk, H0 + .3 * k), P(-nk, H0 + 1.1 * k + .1), P(nk, H0 + 1.1 * k + .1), P(nk, H0 + .3 * k), P(nk * 1.5, H0 - .05)], fill=255)
    for s in (-1, 1):
        for sh_, el_, hd_ in (((.4, H0 - .2), (1.7, H0 + 1.05), (2.45, H0 + .05)), ((.38, H0 - .78), (1.62, H0 - .3), (2.15, H0 - 1.35))):
            sx, sy = s * L_(.54, sh_[0]), L_(1.32, sh_[1]); ex, ey = s * L_(.54, el_[0]), L_(.95, el_[1]); hx, hy = s * L_(.54, hd_[0]), L_(.72, hd_[1]); w1, w2 = L_(.178, .2), L_(.178, .12)
            for (ax, ay, aw), (bx, by, bw) in (((sx, sy, w1), (ex, ey, w2)), ((ex, ey, w2), (hx, hy, L_(.178, .13)))):
                dx, dy = bx - ax, by - ay; n = math.hypot(dx, dy) or 1; nx, ny = -dy / n, dx / n; d.polygon([P(ax + nx * aw, ay + ny * aw), P(bx + nx * bw, by + ny * bw), P(bx - nx * bw, by - ny * bw), P(ax - nx * aw, ay - ny * aw)], fill=255)
                r = bw * SPX * S_; cx, cy = P(bx, by); d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=255) if k > .05 else None
            if k > .1:
                for q in range(4): a = -1.5 + q * .5; cl = .62 * k; d.polygon([P(hx + s * .1 * math.cos(a) - .055, hy + .08 * math.sin(a)), P(hx + s * .1 * math.cos(a) + .055, hy + .08 * math.sin(a)), P(hx + s * (math.cos(a) * .55) * cl, hy + math.sin(a) * cl - .12 * k)], fill=255)
    hw, hh = L_(.27, .72), L_(.5, 1.1); y0 = H0 + L_(.02, .85); cx, cy = P(0, y0 + hh / 2)
    d.rounded_rectangle([cx - hw * SPX * S_, cy - hh / 2 * SPX * S_, cx + hw * SPX * S_, cy + hh / 2 * SPX * S_], int(L_(.1, .3) * SPX * S_), fill=255)
    # it keeps Jake's own haircut (a round bowl with two side locks)
    r = hw * 1.16 * SPX * S_; hx_, hy_ = P(0, y0 + hh * .72); rh = hh * .52 * SPX * S_; d.pieslice([hx_ - r, hy_ - rh, hx_ + r, hy_ + rh], 180, 360, fill=255)
    for s in (-1, 1): x0_, y0_ = P(s * hw * 1.0, y0 + hh * .74); d.rounded_rectangle([x0_ - hw * .17 * SPX * S_, y0_, x0_ + hw * .17 * SPX * S_, y0_ + hh * .34 * SPX * S_], int(.05 * SPX * S_), fill=255)
    a = np.array(im.resize((w, h), Image.LANCZOS), np.float32) / 255 * al; out = np.zeros((h, w, 4), np.float32); out[..., :3] = np.array([20, 12, 36], np.float32); out[..., 3] = a
    ov = Image.new('RGBA', (w * S_, h * S_), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); ec = y0 + hh * .6
    if e > .02:                               # round glowing eyes, the lids cut them at an angry slant
        for s in (-1, 1):
            x_ = s * hw * .46; rr = hw * .3; px_, py_ = P(x_, ec - .02); R_ = rr * SPX * S_; d.ellipse([px_ - R_, py_ - R_ * 1.15, px_ + R_, py_ + R_ * 1.15], fill=(255, 240, 150, 255))
            lid = 1.25 - .75 * e; d.polygon([P(x_ - s * rr * 1.3, ec + rr * (1.3 - 2 * lid + .25) ), P(x_ + s * rr * 1.3, ec + rr * (1.3 - 2 * lid + 1.05)), P(x_ + s * rr * 1.3, ec + rr * 1.6), P(x_ - s * rr * 1.3, ec + rr * 1.6)], fill=(0, 0, 0, 0))
    if g_ > .02:
        mw = hw * .84 * (.45 + .55 * g_); n = 24; yc = y0 + hh * .18; up = [P(-mw + 2 * mw * i / n, yc + hh * .2 * ((-1 + 2 * i / n) ** 2)) for i in range(n + 1)]; lo = [P(-mw + 2 * mw * i / n, yc + hh * .2 * ((-1 + 2 * i / n) ** 2) - .15 * g_ * (1 - (-1 + 2 * i / n) ** 2) ** .8) for i in range(n + 1)]
        d.polygon(up + lo[::-1], fill=(255, 240, 150, 255))               # a thin, far too wide smile
    ov = np.array(ov.resize((w, h), Image.LANCZOS), np.float32); gl = cv2.GaussianBlur(ov[..., 3], (0, 0), 9) * .55; A = ov[..., 3:] / 255
    rgb_ = out[..., :3] * (1 - A) + ov[..., :3] * A; ga = np.clip(gl / 255, 0, 1)[..., None] * (1 - A); rgb_ = rgb_ * (1 - ga) + np.array([255, 150, 60], np.float32) * ga; al_ = np.maximum(out[..., 3:], np.maximum(ov[..., 3:], gl[..., None]))
    return np.concatenate([rgb_ * (al_ / 255), al_], -1).clip(0, 255).astype(np.uint8)      # premultiplied, like pil2np
def shad(k, e=0., g_=0., al=215): return shadow_img(int(round(clamp(k) * 30)), int(round(clamp(e) * 10)), int(round(clamp(g_) * 10)), al)
def wall_shadow(cx, z, k, e=0., g_=0., s=1., face=-1, y0=.05, al=215): return ('sign', (shad(k, e, g_, al), quad(cx, y0 + SHH * s / 2, SHW * s, SHH * s, z, face)))
def floor_shadow(foot, ang, k, e=0., g_=0., s=1., L=1., al=170): return ground_img(shad(k, e, g_, al), foot, ang, SHH * s * L, SHW * s)
def puddle(b, p, r, y=.1):
    """the dark pool that swallows people"""
    if r <= .02: return
    b.add((p[0], y, p[2]), (2 * r, .02, 2 * r * .9), '#150C26', mesh=CYL, emis=.0, fog=.2); b.add((p[0], y - .006, p[2]), (2.25 * r, .02, 2.05 * r), '#4B2A8C', mesh=CYL, emis=.5, fog=.2)
def dark_puffs(b, p, u, n=14, seed=0, s=1.):
    if not (0 <= u < .8): return
    rg = np.random.default_rng(seed)
    for i in range(n):
        a = rg.uniform(0, 2 * PI); v = rg.uniform(.6, 1.5) * s; r_ = (.34 * (1 - u / .8) + .02) * rg.uniform(.6, 1.2) * s; b.add((p[0] + math.sin(a) * v * eo(u / .6), p[1] + .25 + rg.uniform(.3, 1.6) * s * eo(u / .7), p[2] + math.cos(a) * v * eo(u / .6)), (r_, r_, r_), '#4B2A8C' if i % 3 else '#1C1236', mesh=SPH, emis=.25)

# ================================================================== props
def shoes(b, p, yaw, col='#FFFFFF', s=1., tip=0.):
    for sx in (-1, 1):
        M = T((p[0], p[1], p[2])) @ Rm(rotY(yaw + sx * .22)) @ T((sx * .17 * s, .1 * s, 0)) @ Rm(rotZ(sx * tip)); b.addM(M @ Sc((.26 * s, .2 * s, .42 * s)), col, mesh=RBOX); b.addM(M @ T((0, -.08 * s, .02)) @ Sc((.3 * s, .06 * s, .48 * s)), '#2E3448', mesh=RBOX); b.addM(M @ T((0, .11 * s, -.06 * s)) @ Sc((.16 * s, .03, .2 * s)), '#1A1A26')
def hand(o, s='r', off=(0, 0, 0)): M = o[s]; return (float(M[0, 3]) + off[0], float(M[1, 3]) + off[1], float(M[2, 3]) + off[2])
def icecream(b, p, s=.7):
    for i in range(4): r_ = (.04 + .035 * i) * s; b.add((p[0], p[1] + (.02 + .07 * i) * s, p[2]), (2 * r_, .08 * s, 2 * r_), '#E0A050', mesh=CYL)
    b.add((p[0], p[1] + .38 * s, p[2]), (.34 * s, .32 * s, .34 * s), '#FF7FB0', mesh=SPH); b.add((p[0], p[1] + .56 * s, p[2]), (.27 * s, .25 * s, .27 * s), '#FFF1C2', mesh=SPH); b.add((p[0], p[1] + .71 * s, p[2]), (.1 * s, .1 * s, .1 * s), '#E5283C', mesh=SPH)
def flame(b, p, t, dirz=-1., s=1., n=9):
    for i in range(n):
        q = (t * 5 + i / n) % 1.; r_ = (.42 * (1 - q) + .05) * s; b.add((p[0] + .1 * math.sin(i * 7 + t * 30) * q, p[1] + .1 * math.cos(i * 5 + t * 25) * q, p[2] + dirz * q * 1.7 * s), (r_, r_, r_ * 1.4), ['#FFE36B', '#FFA51F', '#F2501A'][min(2, int(q * 3))], mesh=SPH, emis=.75, fog=.1)
def scooter(b, p, yaw, t, pitch=0.):
    """grandma's scooter with a rocket; returns the seat matrix"""
    M = T(p) @ Rm(rotY(yaw)) @ Rm(rotX(pitch)); A = lambda q, s, c, **k: b.addM(M @ T(q) @ Sc(s), c, **k)
    A((0, .28, 0), (.72, .16, 1.7), '#E5283C', mesh=RBOX); A((0, .62, -.35), (.66, .12, .6), '#2E3448', mesh=RBOX); A((0, .98, -.68), (.66, .7, .12), '#2E3448', mesh=RBOX); A((0, .75, .72), (.1, 1.0, .1), '#C9D2D8', mesh=CYL); A((0, 1.24, .66), (.8, .08, .08), '#2E3448'); A((0, .85, .84), (.4, .34, .3), '#FFFFFF', mesh=RBOX); A((0, .5, .9), (.3, .3, .12), '#FFF3B0', mesh=SPH, emis=1.)
    for x_, z_ in ((-.4, .6), (.4, .6), (-.4, -.6), (.4, -.6)): b.addM(M @ T((x_, .2, z_)) @ Rm(rotZ(HPI)) @ Sc((.44, .16, .44)), '#20222C', mesh=CYL); b.addM(M @ T((x_ * 1.02, .2, z_)) @ Rm(rotZ(HPI)) @ Sc((.2, .18, .2)), '#FFD23F', mesh=CYL)
    for sx in (-.34, .34): b.addM(M @ T((sx, .72, -1.15)) @ Rm(rotX(HPI)) @ Sc((.42, 1.3, .42)), '#F4F6FA', mesh=CYL); b.addM(M @ T((sx, .72, -.48)) @ Sc((.42, .42, .5)), '#E5283C', mesh=SPH); b.addM(M @ T((sx, .72, -1.82)) @ Rm(rotX(HPI)) @ Sc((.5, .2, .5)), '#3A3F4C', mesh=CYL)
    return M
def snail(b, p, yaw, t):
    M = T(p) @ Rm(rotY(yaw)); w = .06 * math.sin(t * 5); b.addM(M @ T((0, .09, .02)) @ Sc((.26, .18, .95 + w)), '#F2C27A', mesh=RBOX); b.addM(M @ T((0, .36, -.12)) @ Sc((.34, .62, .62)), '#8E5BD0', mesh=SPH); b.addM(M @ T((0, .38, -.12)) @ Sc((.38, .34, .34)), '#F0709A', mesh=SPH); b.addM(M @ T((0, .22, .42)) @ Sc((.24, .28, .26)), '#F2C27A', mesh=SPH)
    for sx in (-.08, .08): b.addM(M @ T((sx, .44, .46)) @ Sc((.04, .26, .04)), '#F2C27A', mesh=CYL); b.addM(M @ T((sx, .6, .47)) @ Sc((.14, .14, .14)), '#FFFFFF', mesh=SPH); b.addM(M @ T((sx, .6, .54)) @ Sc((.06, .07, .04)), '#1A1A26', mesh=SPH)
def padlock(b, p, s=1., col='#FFC83D', k=1.):
    s *= k
    if s <= .03: return
    x, y, z = p; b.add((x, y, z), (.3 * s, .26 * s, .14 * s), col, mesh=RBOX); b.add((x, y - .02 * s, z + .075 * s), (.07 * s, .1 * s, .02), '#3A2A10')
    for sx in (-1, 1): b.add((x + sx * .09 * s, y + .19 * s, z), (.05 * s, .16 * s, .05 * s), '#D5DCE4', mesh=CYL)
    b.add((x, y + .27 * s, z), (.23 * s, .05 * s, .06 * s), '#D5DCE4', mesh=RBOX)
LOCKS = [(-.42, 2.36), (.38, 2.3), (0., 2.08), (-.45, 1.82), (.44, 1.78), (.02, 1.6), (-.4, 1.34), (.42, 1.26), (0., 1.08), (-.42, .8), (.4, .74)]
def locks(b, T_, t0s, shake=0., bar=True):
    """the eleven locks on Jake's door, each popping on at its time"""
    x = HLX; q = lambda i: math.sin(T_ * 60 + i * 2) * .02 * shake
    if bar:
        for y0, a in ((2.36, -.62), (.74, .62)):       # two chains crossed over the door
            for i in range(13): f = i / 12 * 2 - 1; b.addM(T((x + f * .8, 1.55 + f * .8 * math.tan(a) + q(i), .1)) @ Rm(rotZ(a + (0 if i % 2 else HPI * .0))) @ Sc((.15, .07 if i % 2 else .1, .06)), '#C3CBD6' if i % 2 else '#8D97A8', mesh=RBOX)
    for i, (dx, y) in enumerate(LOCKS): padlock(b, (x + dx + q(i), y + q(i + 3), .17), 1.05, ['#FFC83D', '#F2A62B', '#D5DCE4', '#E5785A'][i % 4], pop(T_, t0s[i], .14))
def hatch(b, p, open_=0.):
    b.add((p[0], .1, p[2]), (2.3, .12, 2.3), '#6C7480', mesh=CYL); b.add((p[0], .13, p[2]), (1.9, .1, 1.9), '#12141C' if open_ > .02 else '#8D97A8', mesh=CYL)
    M = T((p[0], .2, p[2] - .95)) @ Rm(rotX(-open_ * 1.9)) @ T((0, 0, .95)); b.addM(M @ Sc((1.95, .14, 1.95)), '#E0A92E', mesh=CYL); b.addM(M @ T((0, .1, 0)) @ Sc((.7, .1, .7)), '#C0392B', mesh=CYL); b.addM(M @ T((0, .14, 0)) @ Sc((1.1, .07, .12)), '#3A3F4C', mesh=RBOX); b.addM(M @ T((0, .14, 0)) @ Sc((.12, .07, 1.1)), '#3A3F4C', mesh=RBOX)
def moon(b, p, r): b.add(p, (2 * r, 2 * r, 2 * r), '#FFF4C8', mesh=SPH, emis=1.15, fog=0.); [b.add((p[0] + dx * r, p[1] + dy * r, p[2] + r * .9 * (1 if p[2] < 0 else -1)), (r * s_, r * s_, r * .15), '#EBD98F', mesh=SPH, emis=.9, fog=0.) for dx, dy, s_ in ((-.35, .25, .4), (.3, -.2, .3), (.05, .5, .2), (-.1, -.45, .26))]
def net(b, p, a=0., s=1.):
    """butterfly net, pole through p, leaning a"""
    M = T(p) @ Rm(rotZ(a)); b.addM(M @ T((0, .5, 0)) @ Sc((.07, 2.1, .07)), '#B87A48', mesh=CYL)
    for i in range(18): q = i / 18 * 2 * PI; b.addM(M @ T((math.cos(q) * .42, 1.95 + math.sin(q) * .42, 0)) @ Rm(rotZ(q)) @ Sc((.07, .17, .07)), '#E5283C')
    for i in range(-3, 4): L_ = 2 * math.sqrt(max(0, .42 ** 2 - (i * .12) ** 2)); b.addM(M @ T((i * .12, 1.95, -.05)) @ Sc((.02, L_, .02)), '#FFFFFF', emis=.2); b.addM(M @ T((0, 1.95 + i * .12, -.05)) @ Sc((L_, .02, .02)), '#FFFFFF', emis=.2)
def torch(b, p, dirv=(0, 0, -1), on=1.): b.add(p, (.13, .13, .4), '#E5283C', mesh=RBOX); b.add((p[0], p[1], p[2] - .22), (.2, .2, .1), '#FFF6D0', mesh=SPH, emis=1.4 * on)
def broom_(b, p, a): M = T(p) @ Rm(rotX(a)); b.addM(M @ Sc((.06, 2.0, .06)), '#B87A48', mesh=CYL); b.addM(M @ T((0, -1.0, 0)) @ Sc((.6, .34, .2)), '#F2C94C', mesh=RBOX)
def loaf(b, p, yaw=0., s=1.): b.addM(T(p) @ Rm(rotY(yaw)) @ Sc((.62 * s, .26 * s, .28 * s)), '#D98E3F', mesh=SPH); [b.addM(T(p) @ Rm(rotY(yaw)) @ T((q * s, .1 * s, 0)) @ Rm(rotY(.5)) @ Sc((.05 * s, .06 * s, .22 * s)), '#F0C080', mesh=RBOX) for q in (-.14, .02, .18)]
def door_shop(b, open_=0.):
    M = T((BKX + 1.3, 1.3, -3.08)) @ Rm(rotY(-open_)) @ T((.8, 0, 0)); b.add((BKX + 2.1, 1.3, -3.12), (1.6, 2.6, .06), '#2A1A14'); b.addM(M @ Sc((1.6, 2.6, .1)), '#C0392B', mesh=RBOX); b.addM(M @ T((0, .45, .06)) @ Sc((1.1, 1.2, .04)), '#BFE3F7', emis=.2); b.addM(M @ T((.62, -.2, .1)) @ Sc((.12, .12, .1)), '#FFD23F', mesh=SPH)

# ================================================================== cast
L['rico'] = dict(skin='#D9A27E', hair='#FFFFFF', hs='beanie', top='#FFFFFF', top2='#E5484D', tpat=None, pants='#FFFFFF', shoe='#E5484D', sole='#FFFFFF', lod='hi')
L['gran'] = dict(skin='#F0CDA8', hair='#D8D8E4', hs='bun', top='#B45BC8', top2='#FFFFFF', tpat='knit', pants='#5A3B8C', shoe='#F4F4F0', sole='#D8D8D8', lod='hi')
L['post'] = dict(skin='#C98F62', hair='#2A1A12', hs='capmesh', cap='#1F4FA8', top='#2F6FDF', top2='#FFD23F', tpat=None, pants='#1F3A78', shoe='#30323A', sole='#F2F0EA', lod='hi')
L['dummy'] = dict(skin='#EBCB8E', hair='#C9A066', hs='bald', top='#C99A58', top2='#8C6430', tpat='knit', pants='#A87B40', shoe='#8C6430', sole='#6A4A22')
L['swp'] = dict(skin='#F2C9A0', hair='#6B4A2E', hs='short', top='#FF9F1A', top2='#FFFFFF', tpat='stripes', pants='#3D5A2E', shoe='#30323A', sole='#F2F0EA')
def mob(b, T_, pts, yaw, expr='shock', seed=0, run=11., arms=None, looks=None, lean=.16):
    """people running: pts = feet positions; yaw a number or list"""
    out = []
    for i, p in enumerate(pts):
        y_ = yaw[i] if isinstance(yaw, (list, tuple)) else yaw; w = T_ * run + i * 1.9; lk = (looks or CROWD_L)[(i * 5 + seed) % len(looks or CROWD_L)]
        a = {'l': (-2.6 + .4 * math.sin(w), .35), 'r': (-2.6 - .4 * math.sin(w), .35)} if arms == 'up' or (arms is None and i % 3 == 0) else None
        out.append(char(b, p, y_, lk, walk=w, swing=1.35, expr=expr, arms=a, lean=lean, jump=abs(math.sin(w)) * .14, head=(.12 * math.sin(w * .5), 0, 0)))
    return out

@lru_cache(maxsize=2)
def arm_img(al=170):
    """his shadow's long arm on the ground: thin at his feet (bottom), a clawed hand at the far end (top)"""
    w, h = 420, 1500; S_ = 2; im = Image.new('L', (w * S_, h * S_), 0); d = ImageDraw.Draw(im); P = lambda x, y: (x * S_, y * S_); cx = w / 2
    d.polygon([P(cx - 46, h), P(cx + 46, h), P(cx + 30, h * .6), P(cx + 52, 330), P(cx - 52, 330), P(cx - 30, h * .6)], fill=255); d.ellipse([*P(cx - 92, 240), *P(cx + 92, 400)], fill=255)
    for a in (-.95, -.42, .1, .6, 1.1): bx, by = cx + 74 * math.sin(a), 315 - 70 * math.cos(a); ex, ey = cx + 235 * math.sin(a * .92), 300 - 285 * math.cos(a * .8); nx = 26; d.polygon([P(bx - nx, by + 8), P(bx + nx, by + 8), P(ex, ey)], fill=255)
    a_ = np.array(im.resize((w, h), Image.LANCZOS), np.float32) / 255 * al; o = np.zeros((h, w, 4), np.float32); o[..., :3] = np.array([26, 14, 48], np.float32) * (a_ / 255)[..., None]; o[..., 3] = a_; return o.clip(0, 255).astype(np.uint8)
def swt(o, side=1, z=.2): return (float(o['head'][0, 3]) + side * .33, float(o['head'][1, 3]) + .42, float(o['head'][2, 3]) + z)
