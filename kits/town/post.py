"""captions, title lines, writing in the world and hit flashes on top of fr/*.jpg.  PARTS=2 python3 post.py -> joined.mp4 (no sound)"""
import cv2, json, numpy as np, subprocess, sys, math, os
from PIL import Image, ImageDraw, ImageFont
import cfg, words as WD
FPS = 30; HERE = os.path.dirname(os.path.abspath(__file__)); FT = HERE + '/InterDisplay-Black.otf'; W, H = 1080, 1920; HL = {w.lower() for w in cfg.HL}
_y, _x = np.mgrid[0:H, 0:W].astype(np.float32); VG = (1 - .18 * np.clip((((_x - W / 2) / (W * .75)) ** 2 + ((_y - H / 2) / (H * .72)) ** 2), 0, 1) ** 1.6)[..., None]; CACHE = {}
def text(t, size, col, st=12):
    k = (t, size, col, st)
    if k not in CACHE: f = ImageFont.truetype(FT, size); b = f.getbbox(t, stroke_width=st); im = Image.new('RGBA', (b[2] - b[0] + 40, b[3] - b[1] + 40)); ImageDraw.Draw(im).text((20 - b[0], 20 - b[1]), t, font=f, fill=tuple(col), stroke_width=st, stroke_fill=(18, 16, 26)); CACHE[k] = np.asarray(im).astype(np.float32)
    return CACHE[k]
def blit(a, im, cx, cy, s=1., rot=0., al=1.):
    if s <= .01 or al <= 0: return
    h, w = im.shape[:2]; hw, hh = int(w * s / 2 + 30), int(h * s / 2 + 40 + abs(rot) * w * s / 110); M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, s); M[0, 2] += hw - w / 2; M[1, 2] += hh - h / 2; p = im.copy(); p[..., :3] *= p[..., 3:] / 255; q = cv2.warpAffine(p, M, (2 * hw, 2 * hh), flags=cv2.INTER_LINEAR) * al; x0, y0 = int(cx - hw), int(cy - hh); x1, y1 = max(0, x0), max(0, y0); x2, y2 = min(W, x0 + 2 * hw), min(H, y0 + 2 * hh)
    if x2 <= x1 or y2 <= y1: return
    q = q[y1 - y0:y2 - y0, x1 - x0:x2 - x0]; r = a[y1:y2, x1:x2]; r[:] = r * (1 - q[..., 3:] / 255) + q[..., 2::-1]
_h = lambda c: tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
def finish(im, T_, p):
    a = im.astype(np.float32); g = a.mean(2, keepdims=True); a = g + (a - g) * 1.06; a = 255 * (np.clip(a / 255, 0, 1) ** .95) * VG
    if p.get('flash') and p['u'] < .10: a = a + (255 - a) * p['flash'] * (1 - p['u'] / .10)
    if p.get('dark'): a = a * (1 - p['dark'])
    for l in p.get('labels', ()):                                             # signs stay readable: never wider than the picture, never half out of the top
        im2 = text(l['t'], 150, _h(l['c']), 16); q = min(l['h'] * H / 150, 860 / im2.shape[1], 1.7); hw = im2.shape[1] * q / 2; x, y = l['x'] * W, l['y'] * H
        if -.25 < l['x'] < 1.25 and l['y'] < 1.1: blit(a, im2, min(max(x, hw + 20), W - hw - 20) if 0 < l['x'] < 1 else x, max(y, im2.shape[0] * q / 2 + 60) if l['y'] > -.35 else y, l['k'] * q, l['rot'], l['a'])
    if cfg.TITLE and T_ < cfg.TITLE_OUT + .15:
        k = min(1, max(0, 1 - (T_ - cfg.TITLE_OUT) / .15)); [blit(a, text(t, min(124, int(124 * 13 / max(13, len(t)))), (255, 255, 255) if i == 0 else (255, 214, 64), 16), W / 2, 215 + 128 * i, 1 + .25 * math.exp(-T_ * 14), 0, k) for i, t in enumerate(cfg.TITLE)]
    R = WD.RAW
    for i, (w, s, e) in enumerate(R):
        e2 = min(R[i + 1][1] if i + 1 < len(R) else 9e9, e + .22)
        if s - .02 <= T_ < e2:
            sh = len(w) > 3 and w.isupper(); q = 1 + .28 * math.exp(-max(0, T_ - s) * 24); k = WD.K[i] in HL; im2 = text(w, 146 if sh else 104, (255, 214, 64) if k or sh else tuple(cfg.VOICE.get(WD.WHO[i], (255, 255, 255))) if WD.WHO[i] != 'jake' else (255, 255, 255)); j = (math.sin(T_ * 60) * 7, math.cos(T_ * 71) * 7) if sh else (0, 0); blit(a, im2, W / 2 + j[0], 1400 + j[1], min(q, 990 / im2.shape[1]), 2.2 * math.sin(i * 2.1) if sh else 0); break
    if p.get('sub'): blit(a, text(p['sub'], 58, (255, 255, 255), 9), W / 2, 1560)
    return np.clip(a, 0, 255).astype(np.uint8)
def part(k, n):
    N = int(round(WD.TOTAL * FPS)); f0, f1 = N * k // n, N * (k + 1) // n; p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', f'{HERE}/part{k}.mp4'], stdin=subprocess.PIPE)
    for f in range(f0, f1): p.stdin.write(finish(cv2.imread(f'{HERE}/fr/{f:05d}.jpg'), f / FPS, json.load(open(f'{HERE}/fr/{f:05d}.json'))).tobytes())
    p.stdin.close(); assert p.wait() == 0
if __name__ == '__main__':
    if len(sys.argv) > 2: part(int(sys.argv[1]), int(sys.argv[2])); sys.exit()
    n = int(os.environ.get('PARTS', 2)); miss = [f for f in range(int(round(WD.TOTAL * FPS))) if not os.path.exists(f'{HERE}/fr/{f:05d}.jpg')]; assert not miss, f'{len(miss)} pictures are missing, first {miss[:5]}: run ./run.sh again'
    P = [subprocess.Popen([sys.executable, __file__, str(k), str(n)]) for k in range(n)]; assert all(p.wait() == 0 for p in P); open(HERE + '/list.txt', 'w').write(''.join(f"file '{HERE}/part{k}.mp4'\n" for k in range(n))); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', HERE + '/list.txt', '-c', 'copy', HERE + '/joined.mp4'], check=True); print('joined.mp4')
