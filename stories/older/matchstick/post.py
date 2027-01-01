"""raw Blender frames -> finished picture (1080x1920, 24 fps): blade fire, bloom, impact frames, flashes, speed lines, grade, captions.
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
HL = {'comes', 'fire', 'stronger', 'sun', 'two', 'tiny', 'blue', 'spark', 'matchstick', 'died', 'warden', 'eats', 'gulp', 'bigger', 'tripped', 'laughed', 'bite', 'screamed', 'hottest', 'turn', 'out', 'burns', 'me'}
@lru_cache(maxsize=512)
def text(t, sz, col, sw):
    f = ImageFont.truetype(FONT, sz); pad = sw + 14; b = f.getbbox(t, stroke_width=sw); im = Image.new('RGBA', (b[2] - b[0] + 2 * pad, b[3] - b[1] + 2 * pad + 9), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.text((pad - b[0], pad - b[1] + 8), t, font=f, fill=(0, 0, 0, 170), stroke_width=sw, stroke_fill=(0, 0, 0, 170)); d.text((pad - b[0], pad - b[1]), t, font=f, fill=col + (255,), stroke_width=sw, stroke_fill=(0, 0, 0, 255))
    a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return a[..., [2, 1, 0, 3]]
def blit(d, s, cx, cy, z=1., op=1.):
    if abs(z - 1) > .01: s = cv2.resize(s, None, fx=z, fy=z, interpolation=cv2.INTER_LINEAR)
    h, w = s.shape[:2]; x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2)); X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x0 + w, W), min(y0 + h, H)
    if X1 <= X0 or Y1 <= Y0: return
    q = s[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0] * op; d[Y0:Y1, X0:X1] = d[Y0:Y1, X0:X1] * (1 - q[..., 3:] / 255) + q[..., :3]
CW = [dict(t=re.sub(r'[.…,]+$', '', w).strip('"“”'), s=a, e=b) for w, a, b in WD.N]
for i, c in enumerate(CW): c['e2'] = min(CW[i + 1]['s'] if i + 1 < len(CW) else 1e9, c['e'] + .35)
def letters(a, T, p):
    if p.get('title') and T < 1.75: z = 1 + .25 * math.exp(-T * 9) * (T > 0); [blit(a, text(t, 118, col, 14), 540, y, z if T > .02 else 1., clamp((1.75 - T) / .12)) for t, y, col in (("DON'T LET IT", 176, (255, 255, 255)), ('GO OUT!', 300, (255, 214, 64)))]
    for c in CW:
        if c['s'] - .02 <= T < c['e2']: k = WD.key(c['t']) in HL; blit(a, text(c['t'], 104, (255, 214, 64) if k else (255, 255, 255), 12), 540, 1480 if p.get('shot') == 's01' else 1340, 1 + .18 * math.exp(-max(0, T - c['s']) * 26)); break
    if p.get('sub') and p['u'] > .12: blit(a, text('SUB FOR MORE', 62, (255, 255, 255), 9), 540, 1500, 1 + .2 * math.exp(-(p['u'] - .12) * 14))
# ---------------------------------------------------------------- one frame
def finish(im, p, f, T):
    im = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4) if im.shape[1] != W else im; a = im.astype(np.float32); P = lambda q: np.array([q[0] * W, q[1] * H]); add = None
    if 'blade' in p and p['blade'][2] > .03 and p['blade'][0][2] > .2 and p['blade'][1][2] > .2:
        b0, b1, g = p['blade']; m = np.zeros((H, W), np.uint8); q0, q1 = P(b0), P(b1); w = max(4., p['bw'] * W * .62); d = q1 - q0; n = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-6) * w; cv2.fillConvexPoly(m, np.int32([q0 + n, q1 + n * .9, q1 - n * .9, q0 - n]), 255, cv2.LINE_AA); vis = ((im.min(-1) > 96) & (im[..., 0].astype(int) >= im[..., 2].astype(int) - 14)).astype(np.float32); vis = cv2.GaussianBlur(vis, (0, 0), 1.2); M = m.astype(np.float32) / 255 * vis; edge = np.clip(M - cv2.erode(M, np.ones((3, 3), np.uint8), iterations=max(1, int(min(w, 34.) * .24))), 0, 1); edge = cv2.GaussianBlur(edge, (0, 0), max(1.2, min(w, 34.) * .10)); inn = np.clip(M - edge, 0, 1); a = a * (1 - inn[..., None] * .62) + np.array([214, 184, 158], np.float32) * inn[..., None] * .62; a = a * (1 - edge[..., None] * .72) + np.array([255, 132, 22], np.float32) * edge[..., None] * .72
        rg = np.random.default_rng(f * 7); fl = np.zeros((H, W), np.float32); L_ = np.linalg.norm(d) + 1e-6; dr = d / L_; nn = n / (np.linalg.norm(n) + 1e-6); wf = min(w, 20.)
        for q in range(26): t = rg.uniform(.04, 1.); sd = 1 if rg.random() < .5 else -1; b = q0 + d * t + nn * sd * w * .8; ln = wf * rg.uniform(.9, 2.6); wd = wf * rg.uniform(.25, .5); up = np.array([rg.uniform(-.35, .35), -1.]) * .75 + nn * sd * .55 + dr * .25; tip = b + up * ln; cv2.fillConvexPoly(fl, np.int32([b - dr * wd, tip, b + dr * wd]), 1., cv2.LINE_AA)
        fl = cv2.GaussianBlur(fl * (blur(vis, 6) > .02), (0, 0), max(1.5, wf * .14)) * min(1., g); a = a * (1 - fl[..., None] * .7) + CY * np.array([1., 1.15, 1.6]) * fl[..., None] * .7; add = M * min(1.2, g) * .16 + fl * .42
    if p.get('trail'):
        TT = [P(q) for q in p['trail']]; m = np.zeros((H, W), np.float32); N = len(TT) // 2 - 1
        for i in range(N): cv2.fillConvexPoly(m, np.int32([TT[2 * i], TT[2 * i + 1], TT[2 * i + 3], TT[2 * i + 2]]), float(.25 + .75 * (i + 1) / N))
        m *= (im[..., 0] > 120) & (im[..., 0].astype(int) > im[..., 2].astype(int) + 6); m = cv2.GaussianBlur(m, (0, 0), 1.5); hot = np.clip(m * 1.5 - .75, 0, 1)[..., None]; a = a * (1 - m[..., None] * .9) + (CY + (np.array([255, 246, 215], np.float32) - CY) * hot) * m[..., None] * .9; add = m if add is None else add + m
    G = p.get('glow', .7); sm = cv2.resize(a, (W // 4, H // 4), interpolation=cv2.INTER_AREA);
    if 'blade' in p and p['blade'][2] > .03 and add is not None and not p.get('trail'): sm *= (1 - .8 * cv2.resize(np.clip(M, 0, 1), (W // 4, H // 4), interpolation=cv2.INTER_AREA))[..., None]
    l = sm.max(-1); sat = (l - sm.min(-1)) / (l + 1); br = sm * (np.clip((l - 206) / 40, 0, 1) * (.35 + .95 * sat))[..., None]; up4 = lambda q: cv2.resize(q, (W, H), interpolation=cv2.INTER_LINEAR); a += up4(cv2.GaussianBlur(br, (0, 0), 2.6) * .16 * G + cv2.GaussianBlur(br, (0, 0), 15) * .34 * G)
    if add is not None: a += (blur(add, 16)[..., None] * .8 + blur(add, 70)[..., None] * 1.3) * CY * np.array([1., .92, 1.2], np.float32)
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
    gy = a.mean(-1, keepdims=True); a = gy + (a - gy) * 1.16; a = (a - 118) * 1.06 + 124; a *= VIG
    if p.get('flash'): fc = dict(o=(150, 214, 255), b=(255, 226, 170)).get(p.get('fcol'), (255, 252, 244)); a += (np.array(fc, np.float32) - a) * .92 * p['flash'] ** .7
    letters(a, T, p); return np.clip(a, 0, 255).astype(np.uint8)
def seg(part, parts):
    N = int(round(WD.TOTAL * FPS)); a, b = N * part // parts, N * (part + 1) // parts; F = sorted(int(os.path.basename(f)[:4]) for f in glob.glob(HERE + '/fr/[0-9]*.png')); o = f'{HERE}/seg{part}.tmp.mp4'
    q = subprocess.Popen([FFM, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '24', '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', o], stdin=subprocess.PIPE); last = None
    for f in range(a, b):
        s = max(k for k in F if k <= f)
        if s != last: raw = cv2.imread(f'{HERE}/fr/{s:04d}.png'); p = json.load(open(f'{HERE}/fr/{s:04d}.json')); last = s
        q.stdin.write(finish(raw, p, s, f / FPS).tobytes())
        if (f - a) % 100 == 0: print(part, f - a, b - a, flush=True)
    q.stdin.close(); assert q.wait() == 0; os.replace(o, f'{HERE}/seg{part}.mp4')
if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'still':
        for q in sys.argv[2].split(','): n = q.replace(':', '_'); p = json.load(open(f'st/{n}.json')); cv2.imwrite(f'pf_{n}.jpg', finish(cv2.imread(f'st/{n}.png'), p, 7, p['T']), [1, 90])
    elif len(sys.argv) > 2 and sys.argv[1] == 'part': seg(int(sys.argv[2]), int(sys.argv[3]))
    else:
        n = int(os.environ.get('PARTS', str(max(2, (os.cpu_count() or 2) // 2)))); PS = [subprocess.Popen([sys.executable, os.path.abspath(__file__), 'part', str(i), str(n)]) for i in range(n)]; rc = [x.wait() for x in PS]; assert not any(rc), rc
        open(HERE + '/segs.txt', 'w').write(''.join(f"file 'seg{i}.mp4'\n" for i in range(n))); subprocess.run([FFM, '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', HERE + '/segs.txt', '-c', 'copy', HERE + '/joined.mp4'], check=True); print('joined.mp4 done')
