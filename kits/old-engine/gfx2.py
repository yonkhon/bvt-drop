"""GFX v2 post (Dec 2026): filmic S-curve, clarity (local contrast), vibrance, light sharpen. uint8 in/out, OpenCV only."""
import cv2, numpy as np
_x = np.arange(256, dtype=np.float32) / 255.
def _filmic(x, c=1.18, toe=.06):
    y = x ** 1.0; y = 1 / (1 + np.exp(-c * 6 * (y - .5))); lo, hi = 1 / (1 + np.exp(c * 3)), 1 / (1 + np.exp(-c * 3))
    y = (y - lo) / (hi - lo); return np.clip(y * (1 - toe) + x * toe, 0, 1)
LUT = np.clip(_filmic(_x) * 255, 0, 255).astype(np.uint8)
def post(fr, clarity=.35, vib=.22, sharp=.35, curve=.55):
    f = fr
    if curve > 0: f = cv2.addWeighted(cv2.LUT(f, LUT), curve, f, 1 - curve, 0)
    if clarity > 0:
        sm = cv2.resize(f, (f.shape[1] // 4, f.shape[0] // 4), interpolation=cv2.INTER_AREA)
        bl = cv2.resize(cv2.GaussianBlur(sm, (0, 0), 6), (f.shape[1], f.shape[0]), interpolation=cv2.INTER_LINEAR)
        f = cv2.addWeighted(f, 1 + clarity, bl, -clarity, 0)
    if vib > 0:
        hsv = cv2.cvtColor(f, cv2.COLOR_RGB2HSV); s = hsv[..., 1].astype(np.float32)
        s = s + vib * (255 - s) * (s / 255.) * 1.6; hsv[..., 1] = np.clip(s, 0, 255).astype(np.uint8); f = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)
    if sharp > 0:
        bl = cv2.GaussianBlur(f, (0, 0), 1.2); f = cv2.addWeighted(f, 1 + sharp, bl, -sharp, 0)
    return f
