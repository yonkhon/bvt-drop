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
HL = {'nora', 'looked', 'always', 'noticed', 'gave', 'are', 'head', 'baby', 'food', 'guy', 'mira', 'friend', 'changes', 'never', 'harder', 'night', 'coat', 'nine', 'days', 'changed', 'good', 'happy', 'new', 'hi', "that's", 'all', 'everything', 'mirror', 'me', 'one', 'whole', 'time', 'turn', 'around', 'raining', 'umbrella', 'again'}
WHOC = dict(jake=(255, 255, 255), mira=(255, 170, 200), hi=(255, 120, 140), n1=(255, 226, 120), n2=(255, 226, 120), n3=(255, 226, 120))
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
def words3(a, T, p):
    for l in p.get('labels', ()) if p.get('shot') != 's32' else ():
        full = p.get('full', l['t']); sz = l['h'] * H; f = ImageFont.truetype(FONT, 100); wd = lambda t: f.getlength(t) / 100 * 1.06; mx = (W - 150) / wd(full); sz = min(sz, mx); q = max(12, int(round(sz / 2) * 2)); bob = 5 * math.sin(T * 2.2)
        A, Gl = label(l['t'], l['kind'], q); z = l['k']; hw = wd(full) * q / 2; cx = min(max(l['x'] * W, hw + 30), W - hw - 30); cx -= (wd(full) - wd(l['t'])) * q / 2; cy = max(l['y'] * H + bob, 330 if p.get('title') and T < 1.75 else 150)
        if abs(z - 1) > .012 or abs(l['rot']) > .005: M = cv2.getRotationMatrix2D((A.shape[1] / 2, A.shape[0] / 2), math.degrees(l['rot']), z); n = max(1., z); w2, h2 = int(A.shape[1] * n), int(A.shape[0] * n); M[0, 2] += (w2 - A.shape[1]) / 2; M[1, 2] += (h2 - A.shape[0]) / 2; A = cv2.warpAffine(A, M, (w2, h2)); Gl = cv2.warpAffine(Gl, M, (w2, h2))
        add(a, Gl, cx, cy, l['a'] * (1.7 if l['kind'] in ('every', 'q') else 1.) * (.95 + .12 * math.sin(T * 5))); blit(a, A, cx, cy, 1., l['a'])
def letters(a, T, p):
    words3(a, T, p)
    if p.get('title') and T < 1.75: z = 1 + .25 * math.exp(-T * 9) * (T > 0); [blit(a, text(t, 100, col, 13), 540, y, z if T > .02 else 1., clamp((1.75 - T) / .12)) for t, y, col in (('WHAT AM I', 150, (255, 255, 255)), ('TO HER?', 258, (255, 214, 64)))]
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
    weather(a, p, p['f'])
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
    gy = a.mean(-1, keepdims=True); sat = 1.18 if p.get('day') else 1.10; a = gy + (a - gy) * (p.get('sat') or sat); a = (a - 118) * 1.06 + 124
    if p.get('warm'): a *= 1 + (np.array([.93, 1.0, 1.05], np.float32) - 1) * p['warm']
    if p.get('cold'): a *= np.array([1.06, 1., .93], np.float32)
    if p.get('gold'): a *= np.array([.88, 1.0, 1.07], np.float32)
    a *= VIG
    if p.get('hit'): a *= 1 - .30 * p['hit'] * (1 - VIG) / .3
    if p.get('flash'): fc = dict(p=(214, 170, 255), w=(255, 255, 255)).get(p.get('fcol'), (255, 252, 244)); a += (np.array(fc, np.float32) - a) * .92 * p['flash'] ** .7
    letters(a, T, p); return np.clip(a, 0, 255).astype(np.uint8)
RU = {int(k): v for k, v in json.load(open(HERE + '/reuse.json')).items()} if os.path.exists(HERE + '/reuse.json') else {}
MAP = {int(k): v for k, v in json.load(open(HERE + '/map.json')).items()} if os.path.exists(HERE + '/map.json') else {}; OLDF = sorted(int(os.path.basename(f)[:4]) for f in glob.glob(HERE + '/../friend/fr/[0-9]*.png'))
import bisect
@lru_cache(maxsize=3)
def raw(d, s): return cv2.imread(f'{d}/{s:04d}.png'), json.load(open(f'{d}/{s:04d}.json'))
def src(f, F):
    """the picture shown at film frame f: from the first version (MAP) or drawn for this one"""
    if f in MAP: s = OLDF[bisect.bisect_right(OLDF, MAP[f]) - 1]; return (*raw(HERE + '/../friend/fr', s), s)
    s = F[bisect.bisect_right(F, f) - 1]; return (*raw(HERE + '/fr', s), s)
def frame(f, F):
    if f in RU and RU[f][1] == -1:
        g, _, q = RU[f]; im, p, s = src(g, F); h, w = im.shape[:2]; rg = np.random.default_rng(f); im = im.copy(); y = 0
        while y < h: n = int(rg.integers(24, 130)); im[y:y + n] = np.roll(im[y:y + n], int(rg.normal(0, 7)), 1); y += n
        by = int((f * 53) % h); im[by:by + 26] = np.clip(np.roll(im[by:by + 26], 46, 1).astype(int) + 60, 0, 255).astype(np.uint8); p = dict(p, sat=.55, gold=0, title=0, sub=0, hit=.4, flash=.55 if q == 0 else 0, fcol='w', cold=1, labels=[dict(l, k=1., a=.55) for l in p.get('labels', ())]); o = finish(im, dict(p, f=f), s, f / FPS)
        o[::6] = (o[::6] * .72).astype(np.uint8); x0, y0 = 110, 250; [cv2.fillConvexPoly(o, np.int32([(x0 + d + 74, y0 - 52), (x0 + d, y0), (x0 + d + 74, y0 + 52)]), (255, 255, 255), cv2.LINE_AA) for d in (0, 78)]; return o
    if f in RU: g, i, q = RU[f]; im, p, s = src(g, F); p = dict(p, flash=[.75, .3, 0][min(q, 2)], fcol='w', sat=.45, gold=0, title=0, sub=0, hit=.6); z = 1.05 + .012 * q; h, w = im.shape[:2]; M = cv2.getRotationMatrix2D((w / 2, h * .42), [-2, 2, -1.5, 1.5, -2, 2][i % 6], z + .06); im = cv2.warpAffine(im, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); c = lambda l: dict(l, x=(M @ np.array([l['x'] * w, l['y'] * h, 1]))[0] / w, y=(M @ np.array([l['x'] * w, l['y'] * h, 1]))[1] / h, h=l['h'] * z, k=1., a=1.); p['labels'] = [c(l) for l in p.get('labels', ())]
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
