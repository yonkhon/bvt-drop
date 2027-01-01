"""fr/*.png + json -> fight_v.mp4 (1080x1920, 24 fps): blade glow, trail colour, bloom, impact frames, speed lines, grade.  python3 post.py [frame,frame -> pf_*.jpg]"""
import cv2, json, glob, os, sys, subprocess, numpy as np
W, H = 1080, 1920; F = sorted(int(os.path.basename(f)[:4]) for f in glob.glob('fr/[0-9]*.png')); CY = np.array([255, 150, 20], np.float32)   # BGR
yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32); vig = 1 - .34 * np.clip(((xx / (W / 4) - .5) / .62) ** 2 + ((yy / (H / 4) - .5) / .62) ** 2, 0, 1) ** 1.4; VIG = cv2.resize(vig, (W, H))[..., None]
def blur(a, s): q = cv2.resize(a, (W // 4, H // 4), interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(q, (0, 0), s / 4), (W, H), interpolation=cv2.INTER_LINEAR)
def frame(f):
    s = max(k for k in F if k <= f); im = cv2.resize(cv2.imread(f'fr/{s:04d}.png'), (W, H), interpolation=cv2.INTER_LANCZOS4); p = json.load(open(f'fr/{s:04d}.json')); a = im.astype(np.float32); P = lambda q: np.array([q[0] * W, q[1] * H]); add = np.zeros((H, W), np.float32)
    (b0, b1, g) = p['blade']
    if g > .03 and b0[2] > .2 and b1[2] > .2:
        m = np.zeros((H, W), np.uint8); q0, q1 = P(b0), P(b1); w = max(4., p['bw'] * W * .62); d = q1 - q0; n = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-6) * w; cv2.fillConvexPoly(m, np.int32([q0 + n, q1 + n * .9, q1 - n * .9, q0 - n]), 255, cv2.LINE_AA); vis = ((im.min(-1) > 96) & (im[..., 0].astype(int) >= im[..., 2].astype(int) - 14)).astype(np.float32); vis = cv2.GaussianBlur(vis, (0, 0), 1.2); M = m.astype(np.float32) / 255 * vis; edge = np.clip(M - cv2.erode(M, np.ones((3, 3), np.uint8), iterations=max(1, int(min(w, 34.) * .42))), 0, 1); edge = cv2.GaussianBlur(edge, (0, 0), max(1.2, min(w, 34.) * .10)); inn = np.clip(M - edge, 0, 1); a = a * (1 - inn[..., None] * .45) + np.array([236, 206, 168], np.float32) * inn[..., None] * .45; a = a * (1 - edge[..., None] * .9) + CY * edge[..., None] * .9
        # blue fire licking off the blade
        rg = np.random.default_rng(f * 7); fl = np.zeros((H, W), np.float32); L_ = np.linalg.norm(d) + 1e-6; dr = d / L_; nn = n / (np.linalg.norm(n) + 1e-6)
        wf = min(w, 20.)
        for q in range(26):
            t = rg.uniform(.04, 1.); sd = 1 if rg.random() < .5 else -1; b = q0 + d * t + nn * sd * w * .8; ln = wf * rg.uniform(.9, 2.6); wd = wf * rg.uniform(.25, .5); up = np.array([rg.uniform(-.35, .35), -1.]) * .75 + nn * sd * .55 + dr * .25; tip = b + up * ln; cv2.fillConvexPoly(fl, np.int32([b - dr * wd, tip, b + dr * wd]), 1., cv2.LINE_AA)
        fl = cv2.GaussianBlur(fl * (cv2.GaussianBlur(vis, (0, 0), 6) > .02), (0, 0), max(1.5, wf * .14)) * min(1., g); a = a * (1 - fl[..., None] * .7) + CY * np.array([1., 1.15, 1.6]) * fl[..., None] * .7; add += M * min(1.4, g) * .55 + fl * .5
    if p['trail']:
        T = [P(q) for q in p['trail']]; m = np.zeros((H, W), np.float32); N = len(T) // 2 - 1
        for i in range(N): cv2.fillConvexPoly(m, np.int32([T[2 * i], T[2 * i + 1], T[2 * i + 3], T[2 * i + 2]]), float(.25 + .75 * (i + 1) / N))
        m *= (im[..., 0] > 120) & (im[..., 0].astype(int) > im[..., 2].astype(int) + 6); m = cv2.GaussianBlur(m, (0, 0), 1.5); hot = np.clip(m * 1.5 - .75, 0, 1)[..., None]; a = a * (1 - m[..., None] * .9) + (CY + (np.array([255, 246, 215], np.float32) - CY) * hot) * m[..., None] * .9; add += m * 1.0
    G = p.get('glow', .7); l = a.max(-1); br = a * np.clip((l - 214) / 40, 0, 1)[..., None]; a = a + blur(br, 9) * .10 * G + blur(br, 60) * .24 * G
    if add.any(): a = a + (blur(add, 16)[..., None] * 1.0 + blur(add, 70)[..., None] * 1.5) * CY * np.array([1., 1., 1.5])
    if p.get('lines'):
        rg = np.random.default_rng(f); ov = np.zeros((H, W), np.uint8); c = (W * .5, H * .48)
        for i in range(60): t = rg.uniform(0, 6.283); r0 = rg.uniform(620, 860); r1 = r0 + rg.uniform(300, 900); cv2.line(ov, (int(c[0] + np.cos(t) * r0), int(c[1] + np.sin(t) * r0 * 1.35)), (int(c[0] + np.cos(t) * r1), int(c[1] + np.sin(t) * r1 * 1.35)), 255, int(rg.uniform(2, 8)), cv2.LINE_AA)
        a += ov[..., None].astype(np.float32) * .42 * p['lines']
    k = p.get('impact', -1)
    if k in (0, 1):                                                   # two drawn impact frames
        g_ = cv2.GaussianBlur(im, (0, 0), 2.2).astype(np.float32).mean(-1); e = np.abs(cv2.Laplacian(cv2.GaussianBlur(g_, (0, 0), 2.), cv2.CV_32F, ksize=5)); t = np.clip((g_ - 62) * 5, 0, 255); t = 255 - t if k == 0 else t; t = np.clip(t + (1 if k == 1 else -1) * np.clip(e * 2.2, 0, 200), 0, 255); lo, hi = (np.array([60, 10, 5], np.float32), np.array([255, 255, 250], np.float32)) if k == 0 else (np.array([40, 6, 2], np.float32), np.array([255, 214, 90], np.float32)); a = lo + (hi - lo) * (t / 255)[..., None]
        rg = np.random.default_rng(k + 5); c = (W * .56, H * .42)
        for i in range(34): t_ = rg.uniform(0, 6.283); w_ = rg.uniform(.01, .035); r0 = rg.uniform(260, 520); q = np.int32([[c[0] + np.cos(t_) * r0, c[1] + np.sin(t_) * r0], [c[0] + np.cos(t_ - w_) * 2400, c[1] + np.sin(t_ - w_) * 2400], [c[0] + np.cos(t_ + w_) * 2400, c[1] + np.sin(t_ + w_) * 2400]]); cv2.fillConvexPoly(a, q, tuple(float(v) for v in (lo if k == 0 else hi)), cv2.LINE_AA)
        return np.clip(a, 0, 255).astype(np.uint8)
    gy = a.mean(-1, keepdims=True); a = gy + (a - gy) * 1.14; a = (a - 118) * 1.06 + 122; a *= VIG
    if p.get('flash'): a = a + (np.array([255, 252, 244], np.float32) - a) * .92 * p['flash'] ** .7
    return np.clip(a, 0, 255).astype(np.uint8)
if len(sys.argv) > 1:
    for q in sys.argv[1].split(','): cv2.imwrite(f'pf_{int(q):04d}.jpg', frame(int(q)))
else:
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '24', '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', 'fight_v.mp4'], stdin=subprocess.PIPE)
    for f in range(240): p.stdin.write(frame(f).tobytes())
    p.stdin.close(); print('rc', p.wait())
