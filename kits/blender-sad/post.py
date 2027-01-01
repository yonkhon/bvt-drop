"""'FRIEND': raw Blender frames -> finished picture (1080x1920, 24 fps): blade fire, bloom, impact frames, flashes, speed lines, grade, captions.
python post.py              all of fr/ -> joined.mp4 (runs in PARTS processes)     python post.py still name,name  st/name.png -> pf_name.jpg"""
import cv2, json, glob, os, sys, subprocess, math, re, numpy as np
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import words as WD
from words import at, ate
W, H = 1080, 1920; FPS = 24; CY = np.array([255, 150, 20], np.float32)   # BGR
FFM = os.environ.get('FFMPEG', 'ffmpeg'); FONT = next(p for p in (HERE + '/InterDisplay-Black.otf', '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf') if os.path.exists(p))
yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32); vig = 1 - .30 * np.clip(((xx / (W / 4) - .5) / .62) ** 2 + ((yy / (H / 4) - .5) / .62) ** 2, 0, 1) ** 1.4; VIG = cv2.resize(vig, (W, H))[..., None]
def blur(a, s): q = cv2.resize(a, (W // 4, H // 4), interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(q, (0, 0), s / 4), (W, H), interpolation=cv2.INTER_LINEAR)
def clamp(x, a=0., b=1.): return max(a, min(b, x))
# ---------------------------------------------------------------- lettering
import cfg
HL = cfg.HL
WHOC = dict(jake=(255, 255, 255), **cfg.VOICE)
@lru_cache(maxsize=512)
def text(t, sz, col, sw):
    f = ImageFont.truetype(FONT, sz); pad = sw + 14; b = f.getbbox(t, stroke_width=sw); im = Image.new('RGBA', (b[2] - b[0] + 2 * pad, b[3] - b[1] + 2 * pad + 9), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.text((pad - b[0], pad - b[1] + 8), t, font=f, fill=(0, 0, 0, 170), stroke_width=sw, stroke_fill=(0, 0, 0, 170)); d.text((pad - b[0], pad - b[1]), t, font=f, fill=col + (255,), stroke_width=sw, stroke_fill=(0, 0, 0, 255))
    a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return a[..., [2, 1, 0, 3]]
def blit(d, s, cx, cy, z=1., op=1.):
    if abs(z - 1) > .01: s = cv2.resize(s, None, fx=z, fy=z, interpolation=cv2.INTER_LINEAR)
    h, w = s.shape[:2]; x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2)); X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x0 + w, W), min(y0 + h, H)
    if X1 <= X0 or Y1 <= Y0: return
    q = s[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0] * op; d[Y0:Y1, X0:X1] = d[Y0:Y1, X0:X1] * (1 - q[..., 3:] / 255) + q[..., :3]
CW = [dict(t=re.sub(r'[.…,]+$', '', w).strip('"“”'), s=a, e=b, who=q) for (w, a, b), q in zip(WD.N, WD.WHO)]
for i, c in enumerate(CW): c['e2'] = min(CW[i + 1]['s'] if i + 1 < len(CW) else 1e9, c['e'] + .35)
LC = dict(q=((255, 232, 150), (255, 176, 30)), friend=((214, 230, 255), (70, 130, 255)), love=((255, 74, 122), (255, 40, 100)), every=((255, 224, 110), (255, 176, 30)), baby=((255, 172, 206), (255, 90, 150)), food=((255, 188, 96), (255, 140, 30)), plain=((244, 248, 255), (120, 150, 220)), none=((186, 198, 222), (70, 90, 150)))
@lru_cache(maxsize=160)
def label(t, kind, sz):
    """a glowing word: (letters premultiplied BGRA, glow BGR)"""
    c, g = LC[kind]; sw = max(4, int(sz * .13)); f = ImageFont.truetype(FONT, sz); b = f.getbbox(t, stroke_width=sw); pad = int(sz * .75); w, h = b[2] - b[0] + 2 * pad, b[3] - b[1] + 2 * pad; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); o = (pad - b[0], pad - b[1]); dk = tuple(int(v * .16) for v in g)
    d.text((o[0], o[1] + int(sz * .07)), t, font=f, fill=dk + (255,), stroke_width=sw, stroke_fill=dk + (255,)); d.text(o, t, font=f, fill=c + (255,), stroke_width=sw, stroke_fill=dk + (255,)); d.text(o, t, font=f, fill=c + (255,))
    a = np.array(im).astype(np.float32); m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).text(o, t, font=f, fill=255, stroke_width=sw); m = np.array(m).astype(np.float32) / 255; sh = np.linspace(1.08, .80, h, dtype=np.float32)[:, None, None]; a[..., :3] = np.clip(a[..., :3] * sh, 0, 255); a[..., :3] *= a[..., 3:] / 255
    gl = cv2.GaussianBlur(m, (0, 0), sz * .20) * .75 + cv2.GaussianBlur(m, (0, 0), sz * .07) * .35; return a[..., [2, 1, 0, 3]], gl[..., None] * np.array(g[::-1], np.float32)
def add(d, s, cx, cy, op):
    h, w = s.shape[:2]; x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2)); X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x0 + w, W), min(y0 + h, H)
    if X1 > X0 and Y1 > Y0: d[Y0:Y1, X0:X1] += s[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0] * op
@lru_cache(maxsize=64)
def fnum(t, sz):
    """NINE FEATHERS: a small white feather and how many she has left (kind 'fnum': word('64', av, 'fnum', light=0))"""
    S = 3; n = sz * S; low = int(t) <= 9; f = ImageFont.truetype(FONT, int(n * .92)); sw = int(n * .11); b = f.getbbox(t, stroke_width=sw); w = int(n * .95) + b[2] - b[0] + 4 * S; h = int(n * 1.5); im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cx, cy = n * .45, h / 2; L = n * 1.12; a = .42; ca, sa = math.cos(a), math.sin(a)
    P = lambda u, v: (cx + u * ca + v * sa, cy - v * ca + u * sa); prof = [(-.5, .02), (-.40, .13), (-.2, .22), (.05, .25), (.28, .19), (.43, .10), (.5, .0)]; pts = [P(q * L, v * L) for v, q in prof] + [P(-q * L * .8, v * L) for v, q in prof[::-1]]; dk = (24, 26, 48, 255)
    d.line(pts + pts[:2], fill=dk, width=int(n * .17), joint='curve'); d.line([P(0, -.66 * L), P(0, -.3 * L)], fill=dk, width=int(n * .16)); d.polygon(pts, fill=(255, 250, 238, 255)); d.polygon([P(.17 * L, .30 * L), P(.10 * L, .43 * L), P(0, .5 * L), P(-.08 * L, .43 * L), P(-.14 * L, .30 * L)], fill=(178, 128, 84, 255)); d.line([P(0, -.64 * L), P(0, .42 * L)], fill=(214, 196, 168, 255), width=int(n * .045)); [d.line([P(s * .12 * L, (y + .10) * L), P(0, y * L)], fill=(214, 196, 168, 255), width=int(n * .03)) for y in (-.25, -.08, .09) for s in (-1, .8)]
    d.text((n * .95 - b[0], h / 2 - (b[3] + b[1]) / 2), t, font=f, fill=(255, 92, 84, 255) if low else (255, 255, 255, 255), stroke_width=sw, stroke_fill=dk); im = im.resize((w // S, h // S), Image.LANCZOS); a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return a[..., [2, 1, 0, 3]]
def words3(a, T, p):
    for l in p.get('labels', ()) :
        if l['kind'] == 'fnum': q = fnum(l['t'], max(12, int(l['h'] * H / 2) * 2)); hw = q.shape[1] / 2 * l['k']; blit(a, q, min(max(l['x'] * W, hw + 20), W - hw - 20), max(l['y'] * H + 4 * math.sin(T * 2.2), 330 if p.get('title') and T < cfg.TITLE_OUT else 130), l['k'], l['a']); continue
        full = p.get('full', l['t']); sz = l['h'] * H; f = ImageFont.truetype(FONT, 100); wd = lambda t: f.getlength(t) / 100 * 1.06; mx = (W - 150) / wd(full); sz = min(sz, mx); q = max(12, int(round(sz / 2) * 2)); bob = 5 * math.sin(T * 2.2)
        A, Gl = label(l['t'], l['kind'], q); z = l['k']; hw = wd(full) * q / 2; cx = min(max(l['x'] * W, hw + 30), W - hw - 30); cx -= (wd(full) - wd(l['t'])) * q / 2; cy = max(l['y'] * H + bob, 330 if p.get('title') and cfg.TITLE and T < cfg.TITLE_OUT else 150)
        if abs(z - 1) > .012 or abs(l['rot']) > .005: M = cv2.getRotationMatrix2D((A.shape[1] / 2, A.shape[0] / 2), math.degrees(l['rot']), z); n = max(1., z); w2, h2 = int(A.shape[1] * n), int(A.shape[0] * n); M[0, 2] += (w2 - A.shape[1]) / 2; M[1, 2] += (h2 - A.shape[0]) / 2; A = cv2.warpAffine(A, M, (w2, h2)); Gl = cv2.warpAffine(Gl, M, (w2, h2))
        add(a, Gl, cx, cy, l['a'] * (1.7 if l['kind'] in ('every', 'q') else 1.) * (.95 + .12 * math.sin(T * 5))); blit(a, A, cx, cy, 1., l['a'])
def _icon(k):
    S = 4; n = 200 * S; c = n / 2; m = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(m); P2 = lambda r, a: (c + r * S * math.cos(a), c + r * S * math.sin(a)); circ = lambda x, y, r, f: d.ellipse([x - r * S, y - r * S, x + r * S, y + r * S], fill=f)
    if k == 0:
        for g, f in ((8, (110, 24, 62, 255)), (0, (255, 170, 200, 255))):
            for i in range(5): x, y = P2(42, -PI2 / 4 + i * PI2 / 5); circ(x, y, 30 + g, f)
            circ(c, c, 26 + g, f)
        for i in range(5): x0, y0 = P2(18, -PI2 / 4 + i * PI2 / 5); x1, y1 = P2(44, -PI2 / 4 + i * PI2 / 5); d.line([x0, y0, x1, y1], fill=(240, 110, 160, 255), width=6 * S)
        circ(c, c, 14, (255, 224, 110, 255))
    if k == 1:
        for g, f in ((8, (120, 62, 0, 255)), (0, (255, 206, 60, 255))):
            for i in range(8): t = i * PI2 / 8; d.polygon([P2(80 + g, t), P2(46, t - .30 - g * .012), P2(46, t + .30 + g * .012)], fill=f)
            circ(c, c, 44 + g, f)
        circ(c, c, 32, (255, 232, 130, 255))
    if k == 2:
        L = [(0, -78), (16, -46), (44, -56), (38, -26), (74, -18), (48, 8), (56, 34), (18, 30), (6, 40), (6, 78), (-6, 78), (-6, 40), (-18, 30), (-56, 34), (-48, 8), (-74, -18), (-38, -26), (-44, -56), (-16, -46)]; q = [(c + x * S, c + y * S) for x, y in L]
        d.line(q + q[:2], fill=(110, 34, 0, 255), width=18 * S, joint='curve'); d.polygon(q, fill=(255, 134, 44, 255)); [d.line([c, c + 40 * S, c + x * S, c + y * S], fill=(196, 74, 14, 255), width=5 * S) for x, y in ((0, -52), (34, -34), (-34, -34), (46, -8), (-46, -8))]
    if k == 3:
        for w, f in ((26, (20, 52, 110, 255)), (12, (196, 232, 255, 255))):
            for i in range(6):
                t = i * PI2 / 6 + PI2 / 4; d.line([(c, c), P2(74, t)], fill=f, width=w * S); circ(*P2(74, t), w / 2, f)
                for s_ in (-1, 1): p0 = P2(44, t); p1 = (p0[0] + 24 * S * math.cos(t + s_ * .9), p0[1] + 24 * S * math.sin(t + s_ * .9)); d.line([p0, p1], fill=f, width=int(w * .85) * S); circ(*p1, w * .42, f)
    return np.array(m.resize((200, 200), Image.LANCZOS)).astype(np.float32)
PI2 = 2 * math.pi; ICO = [_icon(k) for k in range(4)]; ICG = [(200, 120, 255), (60, 190, 255), (40, 130, 255), (255, 200, 120)]          # glow, BGR
def icons(a, T, p):
    """the four seasons over a couple: lit = still theirs, dark = already gone"""
    for ic in p.get('icons', ()):
        sz = ic['h'] * H; gap = sz * 1.04; cx0 = min(max(ic['x'] * W, 2 * gap + 16), W - 2 * gap - 16)
        for i in range(4):
            v, k = ic['lit'][i], ic['k'][i]
            if k < .03 or ic['a'] < .02: continue
            n = max(8, int(sz * k * (1 + .05 * v * math.sin(T * 4 + i)))); q = ICO[i]; al = q[..., 3:] / 255; col = q[..., [2, 1, 0]]; g = col.mean(-1, keepdims=True); dim = g * .20 + np.array([62, 44, 38], np.float32); c = dim + (col - dim) * v; sp = cv2.resize(np.concatenate([c * al, al * 255 * (.80 + .20 * v)], -1), (n, n), interpolation=cv2.INTER_AREA)
            x = cx0 + (i - 1.5) * gap; y = max(110, ic['y'] * H + 5 * math.sin(T * 2.2 + i * .7))
            if v > .03: m = cv2.GaussianBlur(cv2.copyMakeBorder(cv2.resize(al, (n, n)), n // 2, n // 2, n // 2, n // 2, cv2.BORDER_CONSTANT), (0, 0), n * .16); add(a, m[..., None] * np.array(ICG[i], np.float32) * .55, x, y, v * ic['a'])
            blit(a, sp, x, y, 1., ic['a'])
RP = np.random.default_rng(cfg.SEED); FALL = {k: [(RP.uniform(-150, W + 150), RP.uniform(), int(RP.integers(5, 10)) + (li == 2) * 5, RP.uniform(.75, 1.25) * z, RP.uniform(0, 6.28), int(RP.integers(6, 16)), int(RP.integers(3, 8)), li) for li, (n, z) in enumerate(((60, 9), (34, 17), (7, 42))) for _ in range(n)] for k in ('petal', 'leaf')}; FC = dict(petal=((214, 186, 255), (190, 150, 250), (232, 214, 255)), leaf=((40, 128, 246), (50, 176, 250), (30, 70, 214)))
def falling(a, p, f):
    for kind in ('petal', 'leaf'):
        k = p.get(kind, 0.)
        if k < .03: continue
        for li in (0, 1, 2):
            L = [q for q in FALL[kind] if q[7] == li]; m = np.zeros((H, W, 3), np.uint8); al = np.zeros((H, W), np.uint8)
            for i, (x, y, wr, z, ph, sp, sw, _) in enumerate(L):
                if i >= len(L) * min(1., k): break
                t = f / NF; yy = ((y + wr * max(1, round(max(1., k))) * t) % 1.) * (H + 260) - 130; xx = (x + 90 * math.sin(6.283 * (sw * t + y)) + (0 if k <= 1 else 900 * (yy / H - .5) * (k - 1))) ; r = ph + 6.283 * sp * t; w2 = abs(math.cos(6.283 * sp * t * 1. + ph)) * .75 + .25; c = FC[kind][i % 3]
                e = ((int(xx * 8), int(yy * 8)), (int(z * 8), int(z * .55 * w2 * 8)), math.degrees(r)); cv2.ellipse(m, e[0], e[1], e[2], 0, 360, c, -1, cv2.LINE_AA, 3); cv2.ellipse(al, e[0], e[1], e[2], 0, 360, 255, -1, cv2.LINE_AA, 3)
            if li == 2: m, al = cv2.GaussianBlur(m, (0, 0), 7), cv2.GaussianBlur(al, (0, 0), 7)
            w_ = al.astype(np.float32)[..., None] / 255 * (.95, .95, .6)[li]; a *= 1 - w_; a += m.astype(np.float32) * w_ * (1.15 if li < 2 else .75)
    if p.get('fly'):
        rg = np.random.default_rng(3); g = np.zeros((H // 4, W // 4), np.float32)
        for i in range(26): x, y, q = rg.uniform(0, W), rg.uniform(H * .15, H * .9), rg.uniform(0, 6.28); t = f / 24; x += 60 * math.sin(t * .8 + q); y += 40 * math.sin(t * 1.1 + q * 2); v = max(0., math.sin(t * 2.2 + q * 3)); cv2.circle(g, (int(x / 4), int(y / 4)), 2, float(v), -1, cv2.LINE_AA)
        g = cv2.resize(g + 5 * cv2.GaussianBlur(g, (0, 0), 5), (W, H)); a += g[..., None] * np.array([90, 225, 255], np.float32) * p['fly']
def count(a, t, u): blit(a, text(t, 128, (255, 255, 255), 15), 540, 300, 1 + .16 * math.exp(-((u * 7.2) % 1) * 4))
def letters(a, T, p):
    icons(a, T, p); words3(a, T, p); p.get('count') and count(a, p['count'], p['u'])
    if p.get('title') and cfg.TITLE and T < cfg.TITLE_OUT: z = 1 + .25 * math.exp(-T * 9) * (T > 0); [blit(a, text(t, 100, col, 13), 540, y, z if T > .02 else 1., clamp((cfg.TITLE_OUT - T) / .12)) for t, y, col in zip(cfg.TITLE, (150, 258), ((255, 255, 255), (255, 214, 64)))]
    for c in CW:
        if c['s'] - .02 <= T < c['e2']: k = WD.key(c['t']) in HL; blit(a, text(c['t'], 100, WHOC[c['who']] if c['who'] != 'jake' else (255, 214, 64) if k else (255, 255, 255), 12), 540, 1400, 1 + .18 * math.exp(-max(0, T - c['s']) * 26)); break
    if p.get('sub') and .3 < p['u'] and T < WD.TOTAL - .12: blit(a, text('SUB FOR MORE', 58, (255, 255, 255), 9), 540, 1545, 1 + .2 * math.exp(-(p['u'] - .3) * 14))
NF = int(round(WD.TOTAL * FPS)); RG = np.random.default_rng(12)
def layer(n, wraps, L, w, sl): return [(RG.uniform(-200, W + 200), RG.uniform(0, 1), wraps + int(RG.integers(-6, 7)), L * RG.uniform(.7, 1.3), w, sl) for _ in range(n)]
RL = [(layer(130, 120, 46, 1, .10), .16, 0), (layer(70, 165, 105, 2, .12), .22, 1.0), (layer(16, 235, 230, 5, .14), .20, 3.2)]; SL = [(layer(110, 7, 0, 3, 0), .55, .8), (layer(46, 11, 0, 6, 0), .75, 1.4), (layer(12, 17, 0, 15, 0), .5, 5.)]
def weather(a, p, f):
    """rain and snow fall on every one of the 24 pictures and close the loop exactly"""
    for kind, LL in (('rain', RL), ('snow', SL)):
        k = p.get(kind, 0.)
        if k < .03: continue
        for li, (P_, op, bl) in enumerate(LL):
            m = np.zeros((H // 2, W // 2), np.uint8)
            for i, (x, y, wr, L, w, sl) in enumerate(P_):
                if i > len(P_) * k: break
                yy_ = ((y + wr * f / NF) % 1.) * (H + 300) - 150
                if kind == 'rain': cv2.line(m, (int((x - sl * yy_ + 110) * 8), int(yy_ * 8)), (int((x - sl * (yy_ + L) + 110) * 8), int((yy_ + L) * 8)), 255, max(1, w // 2 + (li > 0)), cv2.LINE_AA, 4)
                else: cv2.circle(m, (int((x + 40 * math.sin(6.283 * (3 * f / NF + y))) * 8), int(yy_ * 8)), int(w * 8), 255, -1, cv2.LINE_AA, 4)
            if bl: m = cv2.GaussianBlur(m, (0, 0), bl * .5)
            m = cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR); a += (m.astype(np.float32) * (op / 255))[..., None] * (np.array([255, 236, 214], np.float32) - a * .35)
# ---------------------------------------------------------------- one frame
def finish(im, p, f, T):
    im = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4) if im.shape[1] != W else im; a = im.astype(np.float32); P = lambda q: np.array([q[0] * W, q[1] * H]); add_ = None
    if 'blade' in p and p['blade'][2] > .03 and p['blade'][0][2] > .2 and p['blade'][1][2] > .2:
        b0, b1, g = p['blade']; m = np.zeros((H, W), np.uint8); q0, q1 = P(b0), P(b1); w = max(4., p['bw'] * W * .62); d = q1 - q0; n = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-6) * w; cv2.fillConvexPoly(m, np.int32([q0 + n, q1 + n * .9, q1 - n * .9, q0 - n]), 255, cv2.LINE_AA); vis = ((im.min(-1) > 96) & (im[..., 0].astype(int) >= im[..., 2].astype(int) - 14)).astype(np.float32); vis = cv2.GaussianBlur(vis, (0, 0), 1.2); M = m.astype(np.float32) / 255 * vis; edge = np.clip(M - cv2.erode(M, np.ones((3, 3), np.uint8), iterations=max(1, int(min(w, 34.) * .24))), 0, 1); edge = cv2.GaussianBlur(edge, (0, 0), max(1.2, min(w, 34.) * .10)); inn = np.clip(M - edge, 0, 1); a = a * (1 - inn[..., None] * .62) + np.array([214, 184, 158], np.float32) * inn[..., None] * .62; a = a * (1 - edge[..., None] * .72) + np.array([255, 132, 22], np.float32) * edge[..., None] * .72
        rg = np.random.default_rng(f * 7); fl = np.zeros((H, W), np.float32); L_ = np.linalg.norm(d) + 1e-6; dr = d / L_; nn = n / (np.linalg.norm(n) + 1e-6); wf = min(w, 20.)
        for q in range(26): t = rg.uniform(.04, 1.); sd = 1 if rg.random() < .5 else -1; b = q0 + d * t + nn * sd * w * .8; ln = wf * rg.uniform(.9, 2.6); wd = wf * rg.uniform(.25, .5); up = np.array([rg.uniform(-.35, .35), -1.]) * .75 + nn * sd * .55 + dr * .25; tip = b + up * ln; cv2.fillConvexPoly(fl, np.int32([b - dr * wd, tip, b + dr * wd]), 1., cv2.LINE_AA)
        fl = cv2.GaussianBlur(fl * (blur(vis, 6) > .02), (0, 0), max(1.5, wf * .14)) * min(1., g); a = a * (1 - fl[..., None] * .7) + CY * np.array([1., 1.15, 1.6]) * fl[..., None] * .7; add = M * min(1.2, g) * .16 + fl * .42
    if p.get('trail'):
        TT = [P(q) for q in p['trail']]; m = np.zeros((H, W), np.float32); N = len(TT) // 2 - 1
        for i in range(N): cv2.fillConvexPoly(m, np.int32([TT[2 * i], TT[2 * i + 1], TT[2 * i + 3], TT[2 * i + 2]]), float(.25 + .75 * (i + 1) / N))
        m *= (im[..., 0] > 120) & (im[..., 0].astype(int) > im[..., 2].astype(int) + 6); m = cv2.GaussianBlur(m, (0, 0), 1.5); hot = np.clip(m * 1.5 - .75, 0, 1)[..., None]; a = a * (1 - m[..., None] * .9) + (CY + (np.array([255, 246, 215], np.float32) - CY) * hot) * m[..., None] * .9; add = m if add_ is None else add + m
    G = p.get('glow', .7); sm = cv2.resize(a, (W // 4, H // 4), interpolation=cv2.INTER_AREA);
    if 'blade' in p and p['blade'][2] > .03 and add is not None and not p.get('trail'): sm *= (1 - .8 * cv2.resize(np.clip(M, 0, 1), (W // 4, H // 4), interpolation=cv2.INTER_AREA))[..., None]
    l = sm.max(-1); sat = (l - sm.min(-1)) / (l + 1); br = sm * (np.clip((l - 206) / 40, 0, 1) * (.35 + .95 * sat))[..., None]; up4 = lambda q: cv2.resize(q, (W, H), interpolation=cv2.INTER_LINEAR); a += up4(cv2.GaussianBlur(br, (0, 0), 2.6) * .16 * G + cv2.GaussianBlur(br, (0, 0), 15) * .34 * G)
    if add_ is not None: a += (blur(add, 16)[..., None] * .8 + blur(add, 70)[..., None] * 1.3) * CY * np.array([1., .92, 1.2], np.float32)
    weather(a, p, p['f']); falling(a, p, p['f'])
    if p.get('lines'):
        rg = np.random.default_rng(f); ov = np.zeros((H, W), np.uint8); c = (W * .5, H * .46)
        for i in range(60): t = rg.uniform(0, 6.283); r0 = rg.uniform(640, 880); r1 = r0 + rg.uniform(300, 900); cv2.line(ov, (int(c[0] + np.cos(t) * r0), int(c[1] + np.sin(t) * r0 * 1.35)), (int(c[0] + np.cos(t) * r1), int(c[1] + np.sin(t) * r1 * 1.35)), 255, int(rg.uniform(2, 8)), cv2.LINE_AA)
        a += ov[..., None].astype(np.float32) * .40 * p['lines']
    k = p.get('impact', -1)
    if k in (0, 1):
        g_ = cv2.GaussianBlur(im, (0, 0), 2.2).astype(np.float32).mean(-1); e = np.abs(cv2.Laplacian(cv2.GaussianBlur(g_, (0, 0), 2.), cv2.CV_32F, ksize=5)); t = np.clip((g_ - 62) * 5, 0, 255); t = 255 - t if k == 0 else t; t = np.clip(t + (1 if k == 1 else -1) * np.clip(e * 2.2, 0, 200), 0, 255); lo, hi = (np.array([60, 10, 5], np.float32), np.array([255, 255, 250], np.float32)) if k == 0 else (np.array([40, 6, 2], np.float32), np.array([255, 214, 90], np.float32)); a = lo + (hi - lo) * (t / 255)[..., None]
        rg = np.random.default_rng(k + 5); c = (W * .56, H * .42); a = np.ascontiguousarray(a.astype(np.float32))
        for i in range(34): t_ = rg.uniform(0, 6.283); w_ = rg.uniform(.01, .035); r0 = rg.uniform(260, 520); q = np.int32([[c[0] + np.cos(t_) * r0, c[1] + np.sin(t_) * r0], [c[0] + np.cos(t_ - w_) * 2400, c[1] + np.sin(t_ - w_) * 2400], [c[0] + np.cos(t_ + w_) * 2400, c[1] + np.sin(t_ + w_) * 2400]]); cv2.fillConvexPoly(a, q, tuple(float(v) for v in (lo if k == 0 else hi)), cv2.LINE_AA)
        return np.clip(a, 0, 255).astype(np.uint8)
    gy = a.mean(-1, keepdims=True); sat = 1.24 if p.get('day') else 1.10; a = gy + (a - gy) * (p.get('sat') or sat); a = (a - 118) * 1.06 + 124
    if p.get('warm'): a *= 1 + (np.array([.93, 1.0, 1.05], np.float32) - 1) * p['warm']
    if p.get('cold'): a *= np.array([1.06, 1., .93], np.float32)
    if p.get('gold'): a *= np.array([.88, 1.0, 1.07], np.float32)
    a *= VIG
    if p.get('hit'): a *= 1 - .30 * p['hit'] * (1 - VIG) / .3
    if p.get('flash'): fc = dict(p=(214, 170, 255), w=(255, 255, 255)).get(p.get('fcol'), (255, 252, 244)); a += (np.array(fc, np.float32) - a) * .92 * p['flash'] ** .7
    letters(a, T, p); return np.clip(a, 0, 255).astype(np.uint8)
RU = {int(k): v for k, v in json.load(open(HERE + '/reuse.json')).items()} if os.path.exists(HERE + '/reuse.json') else {}
import bisect
@lru_cache(maxsize=3)
def raw(s): return cv2.imread(f'{HERE}/fr/{s:04d}.png'), json.load(open(f'{HERE}/fr/{s:04d}.json'))
def src(f, F): s = F[bisect.bisect_right(F, f) - 1]; return (*raw(s), s)
def frame(f, F):
    if f in RU: g, i, q = RU[f][:3]; im, p, s = src(g, F); p = dict(p, flash=[.5, .2, 0][min(q, 2)], fcol='w', sat=RU[f][3] if len(RU[f]) > 3 else 1.1, title=0, sub=0, hit=.3); z = 1.05 + .012 * q; h, w = im.shape[:2]; M = cv2.getRotationMatrix2D((w / 2, h * .42), [-2, 2, -1.5, 1.5, -2, 2][i % 6], z + .06); im = cv2.warpAffine(im, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); c = lambda l: dict(l, x=(M @ np.array([l['x'] * w, l['y'] * h, 1]))[0] / w, y=(M @ np.array([l['x'] * w, l['y'] * h, 1]))[1] / h, h=l['h'] * z, k=1., a=1.); mp = lambda l: dict(l, x=(M @ np.array([l['x'] * w, l['y'] * h, 1]))[0] / w, y=(M @ np.array([l['x'] * w, l['y'] * h, 1]))[1] / h); p['labels'] = [mp(l) for l in p.get('labels', ())]; p['icons'] = [dict(l, x=(M @ np.array([l['x'] * w, l['y'] * h, 1]))[0] / w, y=(M @ np.array([l['x'] * w, l['y'] * h, 1]))[1] / h) for l in p.get('icons', ())]
    else: im, p, s = src(f, F)
    return finish(im, dict(p, f=f), s, f / FPS)
def seg(part, parts):
    N = int(round(WD.TOTAL * FPS)); a, b = N * part // parts, N * (part + 1) // parts; F = sorted(int(os.path.basename(f)[:4]) for f in glob.glob(HERE + '/fr/[0-9]*.png')); o = f'{HERE}/seg{part}.tmp.mp4'
    q = subprocess.Popen([FFM, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '24', '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', o], stdin=subprocess.PIPE)
    for f in range(a, b):
        q.stdin.write(frame(f, F).tobytes())
        if (f - a) % 100 == 0: print(part, f - a, b - a, flush=True)
    q.stdin.close(); assert q.wait() == 0; os.replace(o, f'{HERE}/seg{part}.mp4')
if __name__ == '__main__':
    os.makedirs('pf', exist_ok=True)
    if len(sys.argv) > 2 and sys.argv[1] == 'still':
        for q in sys.argv[2].split(','): n = q.replace(':', '_'); p = json.load(open(f'st/{n}.json')); cv2.imwrite(f'pf/{n}.jpg', finish(cv2.imread(f'st/{n}.png'), dict(p, f=int(round(p['T'] * FPS))), 7, p['T']), [1, 90])
    elif len(sys.argv) > 2 and sys.argv[1] == 'part': seg(int(sys.argv[2]), int(sys.argv[3]))
    else:
        n = int(os.environ.get('PARTS', str(max(2, (os.cpu_count() or 2) // 2)))); PS = [subprocess.Popen([sys.executable, os.path.abspath(__file__), 'part', str(i), str(n)]) for i in range(n)]; rc = [x.wait() for x in PS]; assert not any(rc), rc
        open(HERE + '/segs.txt', 'w').write(''.join(f"file 'seg{i}.mp4'\n" for i in range(n))); subprocess.run([FFM, '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', HERE + '/segs.txt', '-c', 'copy', HERE + '/joined.mp4'], check=True); print('joined.mp4 done')
