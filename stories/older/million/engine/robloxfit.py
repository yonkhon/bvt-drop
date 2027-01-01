"""Roblox-avatar style cast (Dec 2026): classic R6 body (head, torso, 2 arms, 2 legs) with the shirt and pants PRINTED on
the parts from a texture atlas (no extra blocks), hair as one sculpted piece. char_rbx() has the same joints, arguments
and returned keys as kit2.char. Outfits: OUTFITS['me'] (Jake), OUTFITS['sis'] (Emma)."""
import os, math, subprocess, sys, numpy as np, cv2
try: import cairocffi as cairo
except ImportError:
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '--break-system-packages', 'cairocffi'], check=False); import cairocffi as cairo
import eng2
from eng2 import *
from kit2 import LOOKS, EXPR
import hairmesh   # registers the sculpted hair meshes before the engine starts
PPU = 900                       # pixels per metre when painting
ATL, G = 6144, 6                # atlas size, tiles per row (tiles 0-9 bespoke cast, 10+ generic tinted templates)
TILE = ATL // G; CW, CH = TILE // 3, TILE // 2
FACES = ['front', 'back', 'top', 'left', 'right', 'bottom']   # cell order: row0 front back top, row1 left(-x) right(+x) bottom
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
def _noise(w, h, amp, seed, sx=1, sy=1):
    r = np.random.default_rng(seed); n = r.random((max(2, h // sy), max(2, w // sx))).astype(np.float32)
    return cv2.resize(n, (w, h), interpolation=cv2.INTER_LINEAR) * amp - amp / 2
class Face:
    """one face of a part: cairo context in metres, origin bottom-left, y up"""
    def __init__(s, wm, hm):
        s.wm, s.hm = wm, hm; s.W, s.H = max(8, int(wm * PPU)), max(8, int(hm * PPU))
        s.surf = cairo.ImageSurface(cairo.FORMAT_RGB24, s.W, s.H); s.c = cairo.Context(s.surf)
        s.c.translate(0, s.H); s.c.scale(PPU, -PPU)
    def fill(s, col): s.c.set_source_rgb(*rgb(col)); s.c.paint()
    def rect(s, x, y, w, h, col, a=1.): s.c.set_source_rgba(*rgb(col), a); s.c.rectangle(x, y, w, h); s.c.fill()
    def line(s, pts, col, w, a=1., dash=None):
        c = s.c; c.set_source_rgba(*rgb(col), a); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_dash(dash or []); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke(); c.set_dash([])
    def circle(s, x, y, r, col, a=1.): s.c.set_source_rgba(*rgb(col), a); s.c.arc(x, y, r, 0, 2 * math.pi); s.c.fill()
    def img(s):
        a = np.frombuffer(s.surf.get_data(), np.uint8).reshape(s.H, s.surf.get_stride() // 4, 4)[:, :s.W, :3][..., ::-1]   # BGRX -> RGB
        return np.ascontiguousarray(a)
def _finish(img, knit=0., denim=0., edge=.10, seed=0):
    f = img.astype(np.float32); h, w = f.shape[:2]
    if knit: f += _noise(w, h, 22 * knit, seed, 3, 3)[..., None]; f *= (1 - knit * .07 * (np.arange(w) % 14 < 4))[None, :, None]
    if denim:
        yy, xx = np.mgrid[0:h, 0:w]; tw = ((xx + yy) % 9 < 3).astype(np.float32); f *= (1 - denim * .08 * tw)[..., None]; f += _noise(w, h, 26 * denim, seed + 5, 2, 6)[..., None]
    if edge:   # baked soft shading toward the face edges (fabric wraps around)
        ex = np.minimum(np.arange(w), np.arange(w)[::-1]) / max(1, w * .18); ey = np.minimum(np.arange(h), np.arange(h)[::-1]) / max(1, h * .1)
        k = 1 - edge * (1 - np.clip(np.minimum(ex[None, :], ey[:, None]), 0, 1)) ** 2; f *= k[..., None]
    return np.clip(f, 0, 255).astype(np.uint8)
# ------------------------------------------------------------------ outfits: painters per part
def knit_stripes(fc, base, stripe, period=.13, width=.05, y0=0.):
    fc.fill(base); y = y0 + .02
    while y < fc.hm + period: fc.rect(0, y, fc.wm, width, stripe); y += period
def rib_band(fc, y, h, col, step=.012):
    fc.rect(0, y, fc.wm, h, col); x = 0.
    while x < fc.wm: fc.line([(x, y), (x, y + h)], '#000000', .003, .18); x += step
def sneaker(fc, face, shoe, sole, lace='#F4F4F0', h=.12):
    fc.rect(0, 0, fc.wm, h, shoe); fc.rect(0, 0, fc.wm, .028, sole); fc.line([(0, .028), (fc.wm, .028)], '#000000', .003, .25)
    if face == 'front':
        w = fc.wm; fc.rect(w * .12, .03, w * .76, .035, sole, .9)     # toe cap
        for i in range(3):
            yy = .075 + i * .016; fc.line([(w * .3, yy), (w * .7, yy + .01)], lace, .006); fc.line([(w * .3, yy + .01), (w * .7, yy)], lace, .006)
    if face == 'bottom': fc.fill(sole)
def jake_torso(face, wm, hm):
    fc = Face(wm, hm); base, st = '#E9E4DC', '#3B3F4A'
    if face in ('top', 'bottom'):
        fc.fill(base); 
        if face == 'top': fc.c.set_source_rgb(*rgb('#D8D2C8')); fc.c.set_line_width(.03); fc.c.arc(wm / 2, hm / 2, .12, 0, 2 * math.pi); fc.c.stroke()
        return _finish(fc.img(), knit=1, seed=1)
    knit_stripes(fc, base, st)
    rib_band(fc, 0, .06, '#D6CFC4')                                   # hem
    if face == 'front':
        c = fc.c; c.set_source_rgb(*rgb('#D8D2C8')); c.set_line_width(.032); c.save(); c.translate(wm / 2, hm); c.scale(1, .55); c.arc(0, 0, .15, math.pi, 2 * math.pi); c.restore(); c.stroke()
        for sx in (-1, 1): fc.line([(wm / 2 + sx * .22, .12), (wm / 2 + sx * .3, .42)], '#000000', .012, .07)   # soft folds
    if face == 'back':
        c = fc.c; c.set_source_rgb(*rgb('#D8D2C8')); c.set_line_width(.03); c.save(); c.translate(wm / 2, hm); c.scale(1, .25); c.arc(0, 0, .14, math.pi, 2 * math.pi); c.restore(); c.stroke()
    return _finish(fc.img(), knit=1, seed=2)
def jake_arm(face, wm, hm, skin='#F2C9A0'):
    fc = Face(wm, hm)
    if face == 'top': fc.fill('#E9E4DC'); return _finish(fc.img(), knit=1, seed=3)
    if face == 'bottom': fc.fill(skin); return _finish(fc.img(), edge=.2)
    knit_stripes(fc, '#E9E4DC', '#3B3F4A', y0=.06)
    fc.rect(0, 0, wm, .12, skin)                                      # hand
    rib_band(fc, .12, .05, '#D6CFC4')                                 # cuff
    if face == 'front': fc.line([(wm * .3, .03), (wm * .3, .1)], '#000000', .005, .12); fc.line([(wm * .55, .03), (wm * .55, .1)], '#000000', .005, .12)   # fingers hint
    return _finish(fc.img(), knit=1, seed=4)
def jake_leg(face, wm, hm, side):
    fc = Face(wm, hm); base = '#2E3A5C'
    if face == 'top': fc.fill(base); return _finish(fc.img(), denim=1, seed=5)
    if face == 'bottom': fc.fill('#F2F0EA'); return fc.img()
    fc.fill(base)
    fc.rect(0, hm - .05, wm, .05, '#243050')                          # waistband
    if face == 'front':
        x0 = wm if side < 0 else 0; d = -1 if side < 0 else 1          # pocket curve toward the outside
        fc.line([(x0 + d * .0, hm - .05), (x0 + d * .03, hm - .16), (x0 + d * .1, hm - .19)], '#C9A45C', .004, .8, dash=[.008, .006])
        fc.line([(x0 + d * (wm - .01), hm - .05), (x0 + d * (wm - .01), .14)], '#C9A45C', .004, .45, dash=[.008, .006]) if False else None
        fc.rect(wm * .2, .32, wm * .6, .05, '#FFFFFF', .05)            # knee highlight
    if face in ('left', 'right'): fc.line([(wm / 2, .12), (wm / 2, hm - .05)], '#C9A45C', .004, .55, dash=[.008, .006])   # side seam
    fc.rect(0, .12, wm, .035, '#263152')                              # rolled hem
    sneaker(fc, face, '#30323A', '#F2F0EA')
    return _finish(fc.img(), denim=1, seed=6 + side)
def plaid(fc, a, b_, light='#6F8FD8', sq=.09):
    fc.fill(a); x = 0.
    while x < fc.wm + sq: fc.rect(x, 0, sq * .45, fc.hm, b_, .55); fc.line([(x + sq * .75, 0), (x + sq * .75, fc.hm)], light, .006, .6); x += sq
    y = 0.
    while y < fc.hm + sq: fc.rect(0, y, fc.wm, sq * .45, b_, .55); fc.line([(0, y + sq * .75), (fc.wm, y + sq * .75)], light, .006, .6); y += sq
def emma_torso(face, wm, hm):
    fc = Face(wm, hm)
    plaid(fc, '#2E57B8', '#0F1E44')
    if face == 'front':
        c = fc.c; cx = wm / 2
        c.set_source_rgb(*rgb('#F4F2EE')); c.move_to(cx - .09, hm); c.line_to(cx, hm - .12); c.line_to(cx + .09, hm); c.close_path(); c.fill()   # white tee V
        for sx in (-1, 1):                                             # collar flaps
            c.set_source_rgb(*rgb('#24469A')); c.move_to(cx + sx * .09, hm); c.line_to(cx + sx * .2, hm); c.line_to(cx + sx * .06, hm - .13); c.close_path(); c.fill()
            fc.line([(cx + sx * .09, hm), (cx + sx * .04, hm - .11)], '#0F1E44', .005, .7)
        fc.rect(cx - .018, 0, .036, hm - .12, '#24469A'); fc.line([(cx, 0), (cx, hm - .12)], '#0F1E44', .003, .5)   # placket
        for i in range(4): fc.circle(cx, .1 + i * .13, .011, '#F0EEE8')
        for sx in (-1, 1):                                             # chest pockets
            px = cx + sx * .18 - .07; fc.rect(px, .4, .14, .13, '#2B52B0'); fc.rect(px, .5, .14, .035, '#1E3E8C'); fc.line([(px, .4), (px + .14, .4)], '#0F1E44', .004, .6)
    if face == 'back': fc.rect(0, hm - .05, wm, .05, '#24469A')
    fc.rect(0, 0, wm, .04, '#24469A')
    return _finish(fc.img(), knit=.35, seed=11)
def emma_arm(face, wm, hm, skin='#F2C9A0'):
    fc = Face(wm, hm)
    if face == 'bottom': fc.fill(skin); return _finish(fc.img(), edge=.2)
    plaid(fc, '#2E57B8', '#0F1E44')
    if face == 'top': return _finish(fc.img(), knit=.35, seed=12)
    fc.rect(0, 0, wm, .12, skin); fc.rect(0, .12, wm, .08, '#3B66C8'); fc.line([(0, .2), (wm, .2)], '#0F1E44', .004, .6)   # hand + rolled cuff
    return _finish(fc.img(), knit=.35, seed=13)
def emma_leg(face, wm, hm, side):
    fc = Face(wm, hm); base = '#1F1F25'
    if face == 'top': fc.fill(base); return _finish(fc.img(), denim=.8, seed=14)
    if face == 'bottom': fc.fill('#F4F4F0'); return fc.img()
    fc.fill(base); fc.rect(0, hm - .05, wm, .05, '#18181D')
    if face in ('left', 'right'): fc.line([(wm / 2, .12), (wm / 2, hm - .05)], '#8C8C96', .004, .5, dash=[.008, .006])
    if face == 'front':
        x0 = wm if side < 0 else 0; d = -1 if side < 0 else 1
        fc.line([(x0, hm - .05), (x0 + d * .03, hm - .16), (x0 + d * .1, hm - .19)], '#8C8C96', .004, .7, dash=[.008, .006])
    sneaker(fc, face, '#F4F4F0', '#DADAD4', lace='#C8C8C8')
    fc.line([(0, .028), (fc.wm, .028)], '#9A9AA0', .004, .6)
    return _finish(fc.img(), denim=.8, seed=15 + side)

# ------------------------------------------------------------------ generic tinted templates (every other character)
# channels: R = shade (230 = neutral), G = mask A (-> colour A), B = mask B (-> colour B); base colour = instance colour
class MFace:
    def __init__(s, wm, hm): s.sh = Face(wm, hm); s.ma = Face(wm, hm); s.sh.fill('#E6E6E6'); s.ma.fill('#000000'); s.wm, s.hm = wm, hm
    def A(s, x, y, w, h, a=1.): s.ma.c.set_operator(cairo.OPERATOR_OVER); s.ma.c.set_source_rgba(0, 1, 0, a); s.ma.c.rectangle(x, y, w, h); s.ma.c.fill()
    def Bm(s, x, y, w, h, a=1.): s.ma.c.set_source_rgba(0, 0, 1, a); s.ma.c.rectangle(x, y, w, h); s.ma.c.fill()
    def out(s, knit=0., denim=0., seed=0):
        sh = _finish(s.sh.img(), knit=knit, denim=denim, seed=seed)[..., 0]; ma = s.ma.img()
        m = ma.copy(); m[..., 0] = sh; return m
def _stripesB(m, y0, A=False, period=.13, width=.05):
    y = y0 + .02
    while y < m.hm + period: (m.A if A else m.Bm)(0, y, m.wm, width); y += period
def _plaidM(m, A=True, sq=.09, y0=0.):
    f = m.A if A else m.Bm; x = 0.
    while x < m.wm + sq: f(x, y0, sq * .45, m.hm, .55); x += sq
    y = y0
    while y < m.hm + sq: f(0, y, m.wm, sq * .45, .55); y += sq
def g_torso(style):
    def paint(face, wm, hm):
        m = MFace(wm, hm); sh = m.sh
        if face in ('top', 'bottom'): return m.out(knit=.4 if style == 'knit' else 0, seed=31)
        if style == 'stripes': _stripesB(m, 0, A=True)
        if style == 'plaid': _plaidM(m, A=True)
        if style == 'jacket' and face == 'front': m.A(wm / 2 - .13, 0, .26, hm)                       # inner shirt between open panels
        sh.line([(0, .05), (wm, .05)], '#000000', .006, .25)                                            # hem
        if face == 'front':
            c = sh.c
            if style in ('tee', 'stripes', 'knit'):
                c.set_source_rgba(0, 0, 0, .35); c.set_line_width(.025); c.save(); c.translate(wm / 2, hm); c.scale(1, .55); c.arc(0, 0, .15, math.pi, 2 * math.pi); c.restore(); c.stroke()
            if style == 'plaid':
                cx = wm / 2
                for sx in (-1, 1): c.set_source_rgba(0, 0, 0, .25); c.move_to(cx + sx * .09, hm); c.line_to(cx + sx * .2, hm); c.line_to(cx + sx * .06, hm - .13); c.close_path(); c.fill()
                sh.line([(cx, 0), (cx, hm - .12)], '#000000', .004, .4)
                for i in range(4): sh.circle(cx, .1 + i * .13, .011, '#FFFFFF', .8)
            if style == 'jacket':
                for sx in (-1, 1):
                    sh.line([(wm / 2 + sx * .13, 0), (wm / 2 + sx * .13, hm - .14), (wm / 2 + sx * .2, hm)], '#000000', .008, .45)
                    sh.rect(wm / 2 + sx * .24 - .06, .12, .12, .012, '#000000', .3)                     # pocket slits
            for sx in (-1, 1): sh.line([(wm / 2 + sx * .22, .12), (wm / 2 + sx * .3, .42)], '#000000', .012, .06)
        if face == 'back': c = sh.c; c.set_source_rgba(0, 0, 0, .3); c.set_line_width(.022); c.save(); c.translate(wm / 2, hm); c.scale(1, .25); c.arc(0, 0, .14, math.pi, 2 * math.pi); c.restore(); c.stroke()
        if style == 'knit': rib_band(sh, 0, .06, '#D2D2D2')
        return m.out(knit=.8 if style == 'knit' else .15, seed=32)
    return paint
def g_arm(sleeve, pat=None):
    def paint(face, wm, hm):
        m = MFace(wm, hm); sh = m.sh; cut = .12 if sleeve == 'long' else .4
        if face == 'bottom': m.A(0, 0, wm, hm); return m.out()
        if face == 'top':
            if pat == 'plaid': _plaidM(m, A=False)
            return m.out(seed=33)
        if pat == 'stripes': _stripesB(m, cut + .02)
        if pat == 'plaid': _plaidM(m, A=False, y0=cut)
        m.ma.rect(0, 0, wm, cut, '#00FF00')                                                              # skin (hand / forearm)
        sh.rect(0, 0, wm, cut, '#E6E6E6'); sh.line([(0, cut + .004), (wm, cut + .004)], '#000000', .008, .3)
        if sleeve == 'long': sh.rect(0, cut, wm, .045, '#000000', .1)                                     # cuff
        return m.out(knit=.15, seed=34)
    return paint
def g_leg(style):
    def paint(face, wm, hm):
        m = MFace(wm, hm); sh = m.sh
        if face == 'top': return m.out(denim=.6, seed=35)
        if face == 'bottom': m.Bm(0, 0, wm, hm); return m.out()
        sh.rect(0, hm - .05, wm, .05, '#000000', .18)
        if face in ('left', 'right'): sh.line([(wm / 2, .12), (wm / 2, hm - .05)], '#000000', .004, .3)
        if face == 'front': sh.rect(wm * .2, .32, wm * .6, .05, '#FFFFFF', .2)
        if style == 'joggers': rib_band(sh, .12, .05, '#C8C8C8')
        m.ma.rect(0, 0, wm, .12, '#00FF00'); m.ma.rect(0, 0, wm, .028, '#0000FF')                         # shoe + sole
        if face == 'front':
            m.ma.rect(wm * .12, .03, wm * .76, .03, '#0000FF')
            for i in range(3): sh.line([(wm * .3, .075 + i * .016), (wm * .7, .085 + i * .016)], '#FFFFFF', .006, .7)
        sh.line([(0, .028), (wm, .028)], '#000000', .003, .3)
        return m.out(denim=.7 if style == 'trousers' else 0, knit=.4 if style == 'joggers' else 0, seed=36)
    return paint
GENERIC = {('torso', st): g_torso(st) for st in ('tee', 'stripes', 'plaid', 'knit', 'jacket')}
GENERIC.update({('arm', sl, pt_): g_arm(sl, pt_) for sl in ('long', 'short') for pt_ in (None, 'stripes', 'plaid')})
GENERIC.update({('leg', st): g_leg(st) for st in ('trousers', 'joggers')})
# part sizes (metres): front width, height, depth
SIZES = dict(torso=(.72, .72, .36), arm=(.355, .72, .355), leg=(.355, .72, .355))
def _faces(part, painter):
    w, h, d = SIZES[part]
    dims = dict(front=(w, h), back=(w, h), top=(w, d), left=(d, h), right=(d, h), bottom=(w, d))
    return {f: painter(f, *dims[f]) for f in FACES}
OUTFITS = {
    'me': dict(skin='#F2C9A0', parts=dict(torso=lambda f, w, h: jake_torso(f, w, h), armL=lambda f, w, h: jake_arm(f, w, h), armR=lambda f, w, h: jake_arm(f, w, h),
                                          legL=lambda f, w, h: jake_leg(f, w, h, -1), legR=lambda f, w, h: jake_leg(f, w, h, 1))),
    'sis': dict(skin='#F2C9A0', parts=dict(torso=emma_torso, armL=emma_arm, armR=emma_arm, legL=lambda f, w, h: emma_leg(f, w, h, -1), legR=lambda f, w, h: emma_leg(f, w, h, 1))),
}
TILES = {}
def build_atlas(path):
    atl = np.zeros((ATL, ATL, 3), np.uint8); idx = 0
    for name, o in OUTFITS.items():
        for pk, painter in o['parts'].items():
            part = 'torso' if pk == 'torso' else ('arm' if pk.startswith('arm') else 'leg')
            fs = _faces(part, painter); tx, ty = idx % G, idx // G
            for i, f in enumerate(FACES):
                cx, cy = i % 3, i // 3; pad = 6
                im = cv2.resize(fs[f], (CW - 2 * pad, CH - 2 * pad), interpolation=cv2.INTER_AREA); im = cv2.copyMakeBorder(im, pad, pad, pad, pad, cv2.BORDER_REPLICATE)
                x0, y0 = tx * TILE + cx * CW, ty * TILE + cy * CH; atl[y0:y0 + CH, x0:x0 + CW] = im
            TILES[(name, pk)] = idx; idx += 1
    idx = max(idx, 10)
    for key, painter in GENERIC.items():
        fs = _faces(key[0], painter); tx, ty = idx % G, idx // G
        for i, f in enumerate(FACES):
            cx, cy = i % 3, i // 3; pad = 6
            im = cv2.resize(fs[f], (CW - 2 * pad, CH - 2 * pad), interpolation=cv2.INTER_AREA); im = cv2.copyMakeBorder(im, pad, pad, pad, pad, cv2.BORDER_REPLICATE)
            x0, y0 = tx * TILE + cx * CW, ty * TILE + cy * CH; atl[y0:y0 + CH, x0:x0 + CW] = im
        TILES[key] = idx; idx += 1
    cv2.imwrite(path, cv2.cvtColor(atl, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 94, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
_HERE = os.path.dirname(os.path.abspath(__file__)); ATLAS_FILE = os.path.join(_HERE, 'cast_atlas.jpg')
import hashlib, json as _json
_SIG = hashlib.md5(open(__file__, 'rb').read()).hexdigest()[:12]; _SIGF = ATLAS_FILE + '.sig'
if os.path.exists(ATLAS_FILE) and os.path.exists(_SIGF) and open(_SIGF).read().split('|')[0] == _SIG:
    TILES.update({tuple(None if x == 'None' else x for x in k.split('/')): v for k, v in _json.loads(open(_SIGF).read().split('|', 1)[1]).items()})
else:
    build_atlas(ATLAS_FILE); open(_SIGF, 'w').write(_SIG + '|' + _json.dumps({'/'.join(str(x) for x in k): v for k, v in TILES.items()}))
eng2.ATLAS[0] = ATLAS_FILE
def _tex(name, pk): return dict(face=(-9., float(TILES[(name, pk)]), 0., 0.))
def char_rbx(b, pos, yaw=0., look='me', walk=0., swing=1., arms=None, head=(0., 0., 0.), lean=0., expr='neutral', mouth=0., eyes=0., blink=0., hold=None, jump=0., sit=0.):
    name = look if isinstance(look, str) and look in OUTFITS else None
    if name is None: return char_any(b, pos, yaw, look, walk, swing, arms, head, lean, expr, mouth, eyes, blink, hold, jump, sit)
    L = LOOKS[name]; A = arms or {}; W_ = '#FFFFFF'
    root = T((pos[0], pos[1] + jump, pos[2])) @ Rm(rotY(yaw)) @ Rm(rotX(lean))
    lp = math.sin(walk) * .7 * swing; ap = -math.sin(walk) * .6 * swing
    for side, a in ((-1, lp), (1, -lp)):
        hip = root @ T((side * .18, .72, 0)) @ Rm(rotX(a * (1 - sit) - sit * 1.5708))
        b.addM(hip @ T((0, -.36, 0)) @ Sc((.355, .72, .355)), W_, mesh=RBOX, **_tex(name, 'legL' if side < 0 else 'legR'))
    torso = root @ T((0, .72, 0))
    b.addM(torso @ T((0, .36, 0)) @ Sc((.72, .72, .36)), W_, mesh=RBOX, **_tex(name, 'torso'))
    out = {}
    for side, a0 in ((-1, ap), (1, -ap)):
        k = 'l' if side < 0 else 'r'; ax, az = A.get(k, (a0, 0.))
        sh = torso @ T((side * .54, .6, 0)) @ Rm(rotX(ax)) @ Rm(rotZ(side * az))
        b.addM(sh @ T((0, -.22, 0)) @ Sc((.355, .72, .355)), W_, mesh=RBOX, **_tex(name, 'armL' if side < 0 else 'armR'))
        out[k] = sh @ T((0, -.6, .0))
    hy, hp, hr = head
    hd = torso @ T((0, .74, 0)) @ Rm(rotY(hy)) @ Rm(rotX(hp)) @ Rm(rotZ(hr))
    b.addM(hd @ T((0, .22, 0)) @ Sc((.47, .44, .47)), L['skin'], mesh=CYL, face=(EXPR.get(expr, 2), mouth, eyes, blink))
    hairmesh.hair(b, hd, 'classic' if L['hs'] == 'messy' else L['hs'], L['hair'], L.get('tie', '#F2C94C'))
    out['head'] = hd; out['root'] = root; return out

def _pk(h):
    c = (np.clip(hexc(h), 0, 1) * 255 + .5).astype(int); return float(c[0] * 65536 + c[1] * 256 + c[2])
def _g(key, a='#000000', b_='#000000'): return dict(face=(-10., float(TILES[key]), _pk(a), _pk(b_)))
TSTYLE = dict(stripes='stripes', knitstripes='stripes', plaid='plaid', knit='knit', diag='tee')
PROPS = dict(kid=dict(leg=.72, legw=.355, tw=.72, th=.72, td=.36, shx=.54, shy=.6, armoff=-.22, arml=.72, armw=.355, hand=-.6, neck=.74, hs=1.),
             small=dict(leg=.46, legw=.3, tw=.58, th=.52, td=.3, shx=.44, shy=.42, armoff=-.16, arml=.52, armw=.28, hand=-.43, neck=.54, hs=.86),
             adult=dict(leg=.98, legw=.34, tw=.74, th=.86, td=.38, shx=.55, shy=.74, armoff=-.3, arml=.86, armw=.3, hand=-.72, neck=.88, hs=.9))
def char_any(b, pos, yaw=0., look='me', walk=0., swing=1., arms=None, head=(0., 0., 0.), lean=0., expr='neutral', mouth=0., eyes=0., blink=0., hold=None, jump=0., sit=0., prop='kid'):
    """every non-cast character, Roblox-avatar style: generic printed clothes tinted with the look's colours + one-piece hair.
    prop='adult' keeps the adult skeleton (longer legs/torso, smaller head) so existing adult blocking still lines up."""
    L = LOOKS[look] if isinstance(look, str) else look; A = arms or {}; Q = PROPS[prop]
    coat = L.get('coat'); top = L['top']; top2 = L.get('top2', '#000000'); skin = L['skin']
    tst = 'jacket' if coat else TSTYLE.get(L.get('tpat'), 'tee'); base = coat or top
    apat = None if coat else ('stripes' if tst == 'stripes' else ('plaid' if tst == 'plaid' else None))
    sleeve = 'long' if coat else ('short' if L.get('sleeves') == 'short' else 'long')
    lst = 'joggers' if L.get('ppat') == 'knit' else 'trousers'
    root = T((pos[0], pos[1] + jump, pos[2])) @ Rm(rotY(yaw)) @ Rm(rotX(lean))
    lp = math.sin(walk) * .7 * swing; ap = -math.sin(walk) * .6 * swing
    for side, a in ((-1, lp), (1, -lp)):
        hip = root @ T((side * .18, Q['leg'], 0)) @ Rm(rotX(a * (1 - sit) - sit * 1.5708))
        b.addM(hip @ T((0, -Q['leg'] / 2, 0)) @ Sc((Q['legw'], Q['leg'], Q['legw'])), L['pants'], mesh=RBOX, **_g(('leg', lst), L.get('shoe', '#2C2C32'), L.get('sole', '#F2F0EA')))
    torso = root @ T((0, Q['leg'], 0))
    b.addM(torso @ T((0, Q['th'] / 2, 0)) @ Sc((Q['tw'], Q['th'], Q['td'])), base, mesh=RBOX, **_g(('torso', tst), top if coat else top2))
    out = {}
    for side, a0 in ((-1, ap), (1, -ap)):
        k = 'l' if side < 0 else 'r'; ax, az = A.get(k, (a0, 0.))
        sh = torso @ T((side * Q['shx'], Q['shy'], 0)) @ Rm(rotX(ax)) @ Rm(rotZ(side * az))
        b.addM(sh @ T((0, Q['armoff'], 0)) @ Sc((Q['armw'], Q['arml'], Q['armw'])), base, mesh=RBOX, **_g(('arm', sleeve, apat), skin, top2))
        out[k] = sh @ T((0, Q['hand'], .0))
    hy, hp, hr = head
    hd = torso @ T((0, Q['neck'], 0)) @ Rm(rotY(hy)) @ Rm(rotX(hp)) @ Rm(rotZ(hr)) @ Sc((Q['hs'],) * 3)
    b.addM(hd @ T((0, .22, 0)) @ Sc((.47, .44, .47)), skin, mesh=CYL, face=(EXPR.get(expr, 2), mouth, eyes, blink))
    hs = L.get('hs', 'short'); hs = 'classic' if hs == 'messy' else hs
    hairmesh.hair(b, hd, hs, L['hair'], L.get('tie', '#F2C94C'), cap=L.get('cap') if hs in ('cap', 'capmesh') else None, lod=L.get('lod', 'lo'))
    if L.get('beanie'): b.addM(hd, L['beanie'], mesh=hairmesh.HAIR['beanie'] if L.get('lod') == 'hi' else hairmesh.HAIR_LO['beanie'])
    out['head'] = hd; out['root'] = root; return out
# ------------------------------------------------------------------ route EVERY character through the Roblox-avatar bodies
import kit2 as _K2
for _l in _K2.LOOKS.values():
    if _l.get('hs') == 'cap': _l['hs'] = 'capmesh'          # the old cap wrapper added blocks; the cap is now a sculpted mesh
_K2._char = char_rbx
def _route_module(mod):
    if getattr(mod, '_rbx_routed', False): return
    mod._rbx_routed = True
def route_adult():
    """adult bodies (adult._adult, used by adult.person and every wrapper around it) -> the same avatar bodies on the adult
    skeleton; coats become printed jackets; added blocks (coats, raincoats, bob hair, glasses, kade's hair slab) are switched off"""
    import sys
    A_ = sys.modules.get('adult')
    if A_ and not getattr(A_, '_rbx', False):
        A_._rbx = True
        COAT = dict(jake='#3E4A3A', emma='#B98A55', mira='#3A3A44', man='#141418', ivy='#F5C518', jake2='#16171C', kade='#D9A93A')
        def _coat_of(L):
            for k, v in A_.LOOKS.items():
                if v is L: return COAT.get(k)
            return L.get('coat')
        def _adult(b, pos, yaw=0., look='me', **kw):
            L = A_.LOOKS[look] if isinstance(look, str) else look
            c = _coat_of(L)
            if c and not L.get('coat'): L = dict(L, coat=c)
            return char_any(b, pos, yaw, L, prop='adult', **kw)
        A_._adult = _adult; A_._coat = lambda *a, **k: None; A_.raincoat = lambda *a, **k: None; A_.bob_hair = lambda *a, **k: None
        def person(b, pos, yaw, who, **kw):
            try:
                import story; story.CHAR_LOG.append((tuple(map(float, pos)), who, float(kw.get('sit', 0.)), float(kw.get('jump', 0.))))
            except Exception: pass
            return _adult(b, pos, yaw, who, **kw)
        A_.person = person
    R_ = sys.modules.get('props_rz')
    if R_ and not getattr(R_, '_rbx', False):
        R_._rbx = True; R_.glasses = lambda *a, **k: None
        def kade(b, p, yaw, **kw): return A_.person(b, p, yaw, 'kade', **kw)
        R_.kade = kade
