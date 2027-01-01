"""16:9 YouTube thumbnails: render a 3D scene wide (2560x1440, then 1920x1080) and add a bold overlay.

Usage (from bve/<slug>/):
    import sys; sys.path.insert(0, '../engine')
    from thumb16 import *            # also gives kit5 (sets, props, char, ...)
    e = WideEngine(sets_holiday()[0])
    dy = B(); char(dy, ...)          # characters + props for the key moment
    img = e.render(dy.arr(), dict(eye=..., tgt=..., fov=45), env); e.close()
    overlay(img, 'WHO IS', 'KNOCKING?', 'thumb.png', accent='KNOCKING?', circle=(x, y, r), arrow=((x0, y0), (x1, y1)),
            sfx=[('KNOCK!', x, y, angle)], badge='FULL STORY')
Coordinates for circle/arrow/sfx are in the final 1920x1080 image.
Rules: Jake and Emma big in the foreground with readable reactions (shock / worried / smirk), the story's mystery object or
character in the background, lit so both read at phone size; text never covers faces; 2-4 words per line, max 2 lines.
"""
import sys, os, math, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eng2
eng2.W, eng2.H = 2560, 1440
from kit5 import *
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
BLK = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
BLD = '/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
YEL = (255, 214, 64); WHITE = (255, 255, 255); RED = (235, 52, 52); INK = (22, 24, 58)


class WideEngine(eng2.Engine):
    def __init__(s, static=None):
        s.pw = sync_playwright().start()
        s.b = s.pw.chromium.launch(args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        s.p = s.b.new_page(viewport={'width': 2560, 'height': 1440})
        s.p.goto('file://' + os.path.join(HERE, 'engine_wide.html')); s.p.wait_for_function('window.ready===true', timeout=20000)
        if static is not None: s.static(static.arr())

    def render(s, dyn, cam, env, q=.95):
        try:
            img, _ = super().render(dyn, cam, env, q)
        except ValueError:
            u, dp = s.p.evaluate('q=>grab(q)', q); a = np.frombuffer(eng2.base64.b64decode(u.split(',', 1)[1]), np.uint8)
            img = cv2.cvtColor(cv2.imdecode(a, cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB)
        return cv2.resize(img, (1920, 1080), interpolation=cv2.INTER_AREA)


def grade(img, sat=1.3, contrast=1.12, warm=(1.04, 1., .95), lift=0.):
    f = img.astype(np.float32) / 255
    g = f.mean(-1, keepdims=True); f = g + (f - g) * sat
    f = (f - .5) * contrast + .5 + lift
    f = np.clip(f * np.array(warm), 0, 1)
    h, w = f.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]
    v = 1 - .38 * (((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    return (np.clip(f * np.clip(v, .45, 1)[..., None], 0, 1) * 255).astype(np.uint8)


def glow(img, x, y, r, col=(255, 200, 110), a=.8):
    """soft additive light bloom at (x, y) in the 1920x1080 image"""
    h, w = img.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]
    m = np.exp(-(((xx - x) ** 2 + (yy - y) ** 2) / (2 * r * r)))[..., None] * a
    f = img.astype(np.float32); lum = (f.mean(-1, keepdims=True) / 255) ** 1.4   # keep silhouettes and shadows dark
    return np.clip(f + m * lum * np.array(col, np.float32), 0, 255).astype(np.uint8)


def _font(p, s): return ImageFont.truetype(p, s)


def overlay(img, line1, line2, out, accent='', pos='bl', circle=None, arrow=None, sfx=(), badge='FULL STORY', tag='BLOCKVILLE TALES'):
    """img: 1920x1080 RGB array. pos: where the two text lines sit: 'bl', 'bc', 'br' (bottom) or 'tl', 'tc', 'tr' (top)."""
    W_, H_ = 1920, 1080
    im = Image.fromarray(grade(img)).convert('RGBA')
    ov = Image.new('RGBA', (W_, H_), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    sh = Image.new('RGBA', (W_, H_), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    # red circle + arrow, with a dark outline so they read on any background
    if circle:
        cx, cy, r = circle
        for wdt, col in ((34, INK + (255,)), (20, RED + (255,))):
            d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=wdt)
    if arrow:
        (x0, y0), (x1, y1) = arrow
        ang = math.atan2(y1 - y0, x1 - x0); L = math.hypot(x1 - x0, y1 - y0)
        def poly(sc, ext):
            hw, hl, sw = 62 * sc, 92 * sc, 24 * sc
            pts = [(-ext, -sw), (L - hl, -sw), (L - hl, -hw), (L + ext, 0), (L - hl, hw), (L - hl, sw), (-ext, sw)]
            return [(x0 + px * math.cos(ang) - py * math.sin(ang), y0 + px * math.sin(ang) + py * math.cos(ang)) for px, py in pts]
        sd.polygon([(x + 8, y + 12) for x, y in poly(1.18, 10)], fill=(0, 0, 0, 150))
        d.polygon(poly(1.18, 10), fill=INK + (255,)); d.polygon(poly(1., 0), fill=RED + (255,))
    # comic sound effects
    for txt, x, y, a in sfx:
        ft = _font(BLK, 78); tw = int(d.textlength(txt, font=ft)) + 60
        L_ = Image.new('RGBA', (tw, 170), (0, 0, 0, 0)); ld = ImageDraw.Draw(L_)
        ld.text((tw / 2, 85), txt, font=ft, fill=YEL + (255,), anchor='mm', stroke_width=12, stroke_fill=INK + (255,))
        L_ = L_.rotate(a, resample=Image.BICUBIC, expand=True)
        ov.alpha_composite(L_, (int(x - L_.width / 2), int(y - L_.height / 2)))
    # two big lines
    sz = 138; ft = _font(BLK, sz)
    while max(d.textlength(line1, font=ft), d.textlength(line2, font=ft)) > (1500 if pos[1] == 'c' else 1080) and sz > 90: sz -= 6; ft = _font(BLK, sz)
    left = pos[1] == 'l'; top = pos[0] == 't'
    y1_ = 210 if top else H_ - 70 - sz * 1.9; y2_ = y1_ + sz * 1.02
    for txt, yy, col in ((line1, y1_, WHITE), (line2, y2_, YEL)):
        tw = d.textlength(txt, font=ft); x = 64 if left else ((W_ - tw) / 2 if pos[1] == 'c' else W_ - 64 - tw)
        for wd in txt.split():
            c = RED if accent and wd.strip('?!.,') == accent.strip('?!.,') else col
            sd.text((x + 10, yy + 14), wd, font=ft, fill=(0, 0, 0, 190), anchor='lt')
            d.text((x, yy), wd, font=ft, fill=c + (255,), anchor='lt', stroke_width=18, stroke_fill=INK + (255,))
            x += d.textlength(wd + ' ', font=ft)
    # badge + tag (top corners)
    if badge:
        fb = _font(BLK, 54); bw = d.textlength(badge, font=fb) + 76
        d.rounded_rectangle([46, 42, 46 + bw, 42 + 96], 48, fill=RED + (255,), outline=INK + (255,), width=6)
        d.text((46 + bw / 2, 91), badge, font=fb, fill=WHITE + (255,), anchor='mm')
    if tag:
        ft2 = _font(BLD, 40); tw = d.textlength(tag, font=ft2) + 56
        d.rounded_rectangle([W_ - 46 - tw, 58, W_ - 46, 58 + 66], 33, fill=INK + (235,)); d.text((W_ - 46 - tw / 2, 92), tag, font=ft2, fill=WHITE + (255,), anchor='mm')
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7))); im.alpha_composite(ov)
    im = im.convert('RGB'); im.save(out)
    return out


def door_scene(dy, shadow='hat', lantern=True, lit=1.6, wreath=False):
    """front door for thumbnails (use with static_sets(), which leaves the set's own door out): big frosted
    window with a silhouette ('hat', 'plain' or None), warm light under the door"""
    st = dy
    st.add((FD_X, 1.08, FD_Z + .02), (1.18, 2.22, .1), '#EDE3D3'); st.add((FD_X, 1.03, FD_Z + .06), (.98, 2.06, .06), '#6E1F1F')
    for dx, dy_ in ((-.22, -.15), (.22, -.15)): st.add((FD_X + dx, 1.03 + dy_, FD_Z + .095), (.36, .5, .02), '#5A1818')
    st.add((FD_X + .36, 1.0, FD_Z + .11), (.07, .07, .07), '#E0B84C', mesh=SPH)
    if wreath:
        for k in range(16):
            a = k / 16 * 2 * math.pi; st.add((FD_X + math.sin(a) * .22, 1.72 + math.cos(a) * .22, FD_Z + .12), (.09, .09, .06), '#2E7D32', mesh=SPH)
    wz = FD_Z + .1
    st.add((FD_X, 1.58, wz - .005), (.64, .66, .02), '#3A1414'); st.add((FD_X, 1.58, wz), (.56, .58, .02), '#DDEBF7', emis=lit)
    c = '#0C080F'
    if shadow:
        st.add((FD_X + .02, 1.64, wz + .012), (.17, .19, .004), c, mesh=SPH); st.add((FD_X + .02, 1.41, wz + .012), (.46, .26, .004), c, mesh=SPH)
        if shadow == 'hat':
            st.add((FD_X + .02, 1.74, wz + .013), (.3, .035, .004), c); st.add((FD_X + .02, 1.82, wz + .013), (.17, .15, .004), c)
    if lantern: st.add((FD_X + .19, 1.33, wz + .014), (.1, .1, .004), '#FF8A1E', mesh=SPH, emis=.9)
    st.add((FD_X, .015, FD_Z + .2), (.95, .01, .3), '#E8A050', emis=1.2)


def static_sets():
    """holiday sets with the plain door left out (draw it with door_scene)"""
    st, CH = sets_xmas(); calendar(st); notice_board(st); return st
