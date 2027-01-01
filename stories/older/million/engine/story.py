"""Story film framework (Dec 2026): shared machinery for Blockville Tales story videos (9:16, 1080x1920, 30 fps).

A story folder (bve/<slug>/) has words_<x>.py (timeline), film_<x>.py (shots) and score_<x>.py (sound).
film_<x>.py:
    import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
    from story import *
    import words_x as WT; from words_x import *
    init(WT, hl={'tiger', ...})          # words shown in red in the captions
    @shot('s01', 0.)
    def s01(T_, u, d): ... return dict(dyn=dy, cam=cam, env=ENV, tone='day', ...)
    ...
    finish(TOTAL)
    if __name__ == '__main__': run(sys.argv[1], sys.argv[2:])

Shot dict keys (all optional except dyn/cam/env for 3D shots):
  flat=callable(T_,u,d)->RGB frame      2D insert instead of a 3D render (e.g. phone_screen(...))
  card=('LINE', 'PILL', 'sub')          end card;   title=('MY PET TIGER', t0)  story title pop at the top
  tone='day'|'pop'|'eve'|'night'|'lamp'|'dusk'|'morning'|'sad'
        thriller tones: 'thrill' (dark, teal shadows, heavy vignette), 'cold' (blue moonlight), 'alarm' (red emergency light), 'ember' (firelight/torch)
  flicker=(t0, t1, amount)              lights flicker (brightness drops in random bursts), e.g. (0, 9, .55)
  ao=0..1.5 (default 1)                 contact shadows from depth;   dof=0..1.5 (default .25 subtle, 0 = off) focus blur around cam['tgt'] (focus=metres to override)
  bloom=amount                          glow around bright lights (default .5 in dark tones, .15 in day tones)
  vote=('IS GRANDPA\nA COPY?', t0[, 'YES', 'NO'])   built-in comment-bait card (hides captions);  clue=('Emma writes\nwith her RIGHT hand', t0, t1, n)  clue card
  glitch=(t0, dur)                      short digital glitch, final sting only. NEVER draw your own UI cards, buttons or full-frame filters.
Framing (Dec 2026): build cameras with cam_on(p, facing, 'wide'|'full'|'medium'|'close'|'low'|'high', side=deg), cam_two(p1, p2) and cam_ots(pa, pb);
  never hand-type eye/tgt for shots of people. Run `python3 film_x.py lint` and fix every warning before rendering.
Lighting presets: NIGHT_EXT, NIGHT_INT, STORM (dict(NIGHT_EXT, lights=[...]) to add lamps); lamp_post(b, p) returns a light; lit_window(b, p, size, face);
  lightning(T_, t0) brightness multiplier. Characters have rounded plastic bodies, big eyes with catchlights and brows (Dec 2026 look).
  redpulse=(t0, t1)                     red alarm light pulsing over the frame
  label=(text, t0)                      yellow name pill at the top (first time a character appears)
  bubbles=[(text, t0, t1, p3d, 'l'|'r')] comic speech bubbles pointing at a 3D point (a head top); pop in, pop SFX in the score
  nocap=True                            hide narration captions in this shot (e.g. while a bubble shows the same line)
  punch=(t0, zoom, (cx, cy))            snap zoom-in at t0 (comedic beat); cx, cy in frame pixels
  shake=(t0, dur, amp_px)               camera shake for impacts
  puffs=[(p3d, t0, scale)]              white dust puffs at a 3D point (landing, crash, pop)
  sweat=(p3d, t0)                       cartoon sweat drop next to a head
  stars=(p3d, t0)                       dizzy stars circling a head
  lines=(t0, t1)                        speed lines (zoom lines) for chaos moments
  slip=(text, t0, 'ink'|'red'[, cy, scale])  paper note insert
  flash=t0                              white flash frame
  fx='blue'|'sepia'                     flashback tints
  decals=[(rgba_array, (TL, TR, BR, BL))] text or images pasted onto a 3D quad (signs, boards, screens); text_card('DANGER!\\nTIGER') makes one
Character helpers: talk(T_, s, e) (2-frame mouth flap while a line plays), bob(T_, ph) (idle head bob), blink(T_, seed).
"""
import sys, os, re, math, subprocess, numpy as np, cv2
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit5 import *
# every char() call is logged so `lint` can check framing (patched into the kit modules so films that import kit6 later get it too)
CHAR_LOG = []
_char0 = char
def _char_logged(b, pos, yaw=0., look='me', **kw):
    CHAR_LOG.append((tuple(map(float, pos)), look if isinstance(look, str) else 'npc', float(kw.get('sit', 0.)), float(kw.get('jump', 0.))))
    return _char0(b, pos, yaw, look, **kw)
for _m in list(sys.modules.values()):
    if getattr(_m, 'char', None) is _char0: _m.char = _char_logged
char = _char_logged
FPS = 30; FD = '/usr/share/fonts/opentype/inter/'


def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def eob(x): x = clamp(x); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2   # ease out with overshoot
def lerp(a, b, u): return tuple(float(a_ + (b_ - a_) * u) for a_, b_ in zip(a, b))
def wp(d): return d / 1.2 * 2 * math.pi
def blink(t, seed=0.): return 1. if (t * .29 + seed * .413) % 1. < .04 else 0.
def talk(t, s, e): return (.62 if int(t * 12) % 2 == 0 else .12) if s <= t <= e else 0.
def bob(t, ph=0., a=.06): return (a * math.sin(t * 1.7 + ph), .03 * math.sin(t * 2.3 + ph * 1.3), .025 * math.sin(t * 1.1 + ph))
def to_yaw(p, q): return math.atan2(q[0] - p[0], q[2] - p[2])
def hop(t, t0, h=.35, d=.32): u = (t - t0) / d; return h * 4 * u * (1 - u) if 0 <= u <= 1 else 0.

SH = []; FN = {}
def shot(name, t0):
    def deco(f): SH.append(dict(name=name, t0=t0)); FN[name] = f; return f
    return deco
def finish(total):
    SH.sort(key=lambda s: s['t0'])
    for i, s in enumerate(SH): s['t1'] = SH[i + 1]['t0'] if i + 1 < len(SH) else total


# ------------------------------------------------------------------ 2D helpers
@lru_cache(maxsize=None)
def F(p, s): return ImageFont.truetype(p, s)
def pil2np(im):
    a = np.array(im.convert('RGBA')).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return np.clip(a, 0, 255).astype(np.uint8)
def blit(dst, s, cx, cy, op=1.):
    h, w = s.shape[:2]; x0 = int(round(cx - w / 2)); y0 = int(round(cy - h / 2)); X0, Y0 = max(x0, 0), max(y0, 0); X1, Y1 = min(x0 + w, dst.shape[1]), min(y0 + h, dst.shape[0])
    if X1 <= X0 or Y1 <= Y0 or op <= 0: return dst
    S = s[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]
    if op < 1: S = (S.astype(np.float32) * op).astype(np.uint8)
    D = dst[Y0:Y1, X0:X1]; ia = (255 - S[..., 3:]).astype(np.uint16); dst[Y0:Y1, X0:X1] = np.minimum(S[..., :3] + (D.astype(np.uint16) * ia + 127) // 255, 255).astype(np.uint8); return dst


def project(cam, p):
    """screen position (x, y) of a 3D point for this shot's camera (portrait 1080x1920, vertical fov)"""
    e, t = np.array(cam['eye'], np.float64), np.array(cam['tgt'], np.float64); f = t - e; f /= np.linalg.norm(f)
    r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f); v = np.array(p, np.float64) - e; z = v @ f
    th = math.tan(math.radians(cam.get('fov', 50)) / 2)
    return (W / 2 + (v @ r) / z / th / (W / H) * W / 2, H / 2 - (v @ u) / z / th * H / 2)


# captions (one word, pop-in, highlight words in red)
CW = []; HL = set(); KEY = None
def init(words_mod, hl=()):
    global CW, HL, KEY
    KEY = words_mod.key; HL = set(hl); g = words_mod.g
    CW = [dict(t=re.sub(r'^[.…]+', '', w).strip(',').strip('"“”'), s=g(s), e=g(e)) for w, s, e in words_mod.N]
    for i, c in enumerate(CW): c['e2'] = min(CW[i + 1]['s'] if i + 1 < len(CW) else 1e9, c['e'] + .35)
@lru_cache(maxsize=512)
def cap_img(word, hl):
    f = F(FD + 'InterDisplay-Black.otf', 96); sw = 11; pad = sw + 14; bb_ = f.getbbox(word, stroke_width=sw)
    im = Image.new('RGBA', (bb_[2] - bb_[0] + 2 * pad, bb_[3] - bb_[1] + 2 * pad + 9), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((pad - bb_[0], pad - bb_[1] + 8), word, font=f, fill=(0, 0, 0, 170), stroke_width=sw, stroke_fill=(0, 0, 0, 170))
    d.text((pad - bb_[0], pad - bb_[1]), word, font=f, fill=(255, 214, 64, 255) if hl else (255, 255, 255, 255), stroke_width=sw, stroke_fill=(0, 0, 0, 255)); return pil2np(im)
def captions(fr, T_):
    for c in CW:
        if c['s'] - .02 <= T_ < c['e2']:
            hl = KEY(c['t']) in HL; im = cap_img(c['t'], hl); z = 1 + .18 * math.exp(-(T_ - c['s']) * 26) if T_ >= c['s'] else 1.18
            if abs(z - 1) > .01: im = cv2.resize(im, None, fx=z, fy=z, interpolation=cv2.INTER_LINEAR)
            blit(fr, im, 540, 1330); return


@lru_cache(maxsize=16)
def label_img(txt):
    f = F(FD + 'InterDisplay-Black.otf', 74); w = int(f.getlength(txt)) + 90; im = Image.new('RGBA', (w + 20, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 10, w + 10, 130], 60, fill=(255, 214, 64, 245), outline=(22, 24, 58, 255), width=7); d.text((w / 2 + 10, 72), txt, font=f, fill=(22, 24, 58, 255), anchor='mm'); return pil2np(im)
def draw_label(fr, T_, txt, t0, cy=330):
    if T_ < t0 or T_ > t0 + 2.2: return
    u = T_ - t0; s_ = 1 + .3 * math.exp(-u * 10) * math.cos(u * 18); a_ = clamp(u / .1) * clamp((t0 + 2.2 - T_) / .25)
    blit(fr, cv2.resize(label_img(txt), None, fx=s_, fy=s_, interpolation=cv2.INTER_LINEAR), 540, cy, a_)


@lru_cache(maxsize=8)
def title_img(txt):
    f = F(FD + 'InterDisplay-Black.otf', 150); sw = 16; lines = txt.split('\n')
    w = max(int(f.getlength(l)) for l in lines) + 2 * sw + 60; h = len(lines) * 160 + 80
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        y = 40 + i * 160 + 75
        d.text((w / 2 + 8, y + 12), l, font=f, fill=(0, 0, 0, 160), anchor='mm', stroke_width=sw, stroke_fill=(0, 0, 0, 160))
        d.text((w / 2, y), l, font=f, fill=(255, 214, 64, 255) if i % 2 else (255, 255, 255, 255), anchor='mm', stroke_width=sw, stroke_fill=(22, 24, 58, 255))
    return pil2np(im)
def draw_title(fr, T_, txt, t0, t1, cy=380):
    if not (t0 <= T_ < t1): return
    u = T_ - t0; s_ = .5 + .5 * eob(u / .3); a_ = clamp(u / .08) * clamp((t1 - T_) / .2)
    blit(fr, cv2.resize(title_img(txt), None, fx=s_, fy=s_, interpolation=cv2.INTER_LINEAR), 540, cy + 6 * math.sin(T_ * 3), a_)


# comic speech bubbles
@lru_cache(maxsize=64)
def bubble_img(txt):
    f = F(FD + 'InterDisplay-Black.otf', 58); words = txt.split(); lines = []; cur = ''
    for wd in words:
        t = (cur + ' ' + wd).strip()
        if f.getlength(t) > 640 and cur: lines.append(cur); cur = wd
        else: cur = t
    lines.append(cur)
    w = max(int(f.getlength(l)) for l in lines) + 90; h = len(lines) * 70 + 64
    im = Image.new('RGBA', (w + 24, h + 24), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([14, 18, w + 14, h + 18], 44, fill=(0, 0, 0, 90))
    d.rounded_rectangle([6, 6, w + 6, h + 6], 44, fill=(255, 255, 255, 255), outline=(20, 20, 28, 255), width=7)
    for i, l in enumerate(lines): d.text((w / 2 + 6, 6 + 32 + 35 + i * 70), l, font=f, fill=(20, 20, 28, 255), anchor='mm')
    return pil2np(im)
def draw_bubble(fr, cam, T_, txt, t0, t1, p3d, side='r'):
    if not (t0 <= T_ < t1 + .12) or cam is None: return
    hx, hy = project(cam, p3d); im = bubble_img(txt); bh, bw = im.shape[:2]
    cx = hx + (bw * .5 - 60 if side == 'r' else -bw * .5 + 60); cy = hy - 120 - bh / 2
    cx = min(max(cx, bw / 2 + 30), W - bw / 2 - 30); cy = min(max(cy, bh / 2 + 120), 1150 - bh / 2)
    u = T_ - t0; s_ = (.4 + .6 * eob(u / .16)) * (1 - .25 * clamp((T_ - t1) / .12)); a_ = clamp(u / .05) * clamp((t1 + .12 - T_) / .12)
    # tail: triangle from the bubble's bottom edge to just above the head
    tail = np.zeros((H, W), np.uint8); bx = cx + (-60 if side == 'r' else 60) * s_; by = cy + bh / 2 * s_ - 10
    tx, ty = hx, max(hy - 20, by + 30); pts = np.array([[bx - 34, by], [bx + 34, by], [tx, ty]], np.int32)
    if a_ > 0 and s_ > .6:
        cv2.fillPoly(fr, [pts + np.array([0, 4])], (20, 20, 28)); cv2.fillPoly(fr, [np.array([[bx - 24, by - 2], [bx + 24, by - 2], [tx + (2 if side == 'r' else -2), ty - 10]], np.int32)], (255, 255, 255))
    blit(fr, cv2.resize(im, None, fx=s_, fy=s_, interpolation=cv2.INTER_LINEAR), cx, cy, a_)


# cartoon effects
def draw_puffs(fr, cam, T_, puffs):
    for p3d, t0, sc in puffs:
        u = T_ - t0
        if not (0 <= u < .6): continue
        x, y = project(cam, p3d); a_ = 1 - u / .6; ov = fr.copy()
        for k in range(9):
            ang = k / 9 * 2 * math.pi + .3; rr = (40 + 260 * eo(u / .45)) * sc
            px, py = int(x + math.cos(ang) * rr), int(y - abs(math.sin(ang)) * rr * .55 + 10)
            cv2.circle(ov, (px, py), int((55 - 35 * u / .6) * sc), (248, 248, 246), -1)
        cv2.addWeighted(ov, a_ * .9, fr, 1 - a_ * .9, 0, fr)
def draw_sweat(fr, cam, T_, p3d, t0):
    u = T_ - t0
    if not (0 <= u < 1.6): return
    x, y = project(cam, p3d); y += 40 * eo(u / 1.2) + 6 * math.sin(T_ * 9); x = int(x); y = int(y); a_ = clamp(u / .1) * clamp((1.6 - u) / .3)
    ov = fr.copy(); pts = np.array([[x, y - 46], [x - 24, y], [x + 24, y]], np.int32)
    cv2.circle(ov, (x, y + 4), 26, (120, 200, 255), -1); cv2.fillPoly(ov, [pts], (120, 200, 255)); cv2.circle(ov, (x - 8, y), 8, (235, 248, 255), -1)
    cv2.circle(ov, (x, y + 4), 26, (30, 60, 110), 4); cv2.addWeighted(ov, a_, fr, 1 - a_, 0, fr)
def draw_stars(fr, cam, T_, p3d, t0):
    u = T_ - t0
    if u < 0: return
    x, y = project(cam, p3d)
    for k in range(4):
        a = T_ * 5 + k * math.pi / 2; px, py = int(x + math.cos(a) * 120), int(y - 40 + math.sin(a) * 34)
        pts = np.array([[px + math.cos(j * math.pi / 5 - math.pi / 2) * (30 if j % 2 == 0 else 12), py + math.sin(j * math.pi / 5 - math.pi / 2) * (30 if j % 2 == 0 else 12)] for j in range(10)], np.int32)
        cv2.fillPoly(fr, [pts], (255, 214, 64)); cv2.polylines(fr, [pts], True, (60, 40, 0), 3)
def draw_lines(fr, T_, t0, t1):
    if not (t0 <= T_ < t1): return
    r = np.random.default_rng(int(T_ * 30)); ov = fr.copy()
    for k in range(46):
        a = r.uniform(0, 2 * math.pi); r0 = r.uniform(560, 700); r1 = r0 + r.uniform(260, 620)
        cv2.line(ov, (int(540 + math.cos(a) * r0), int(900 + math.sin(a) * r0 * 1.5)), (int(540 + math.cos(a) * r1), int(900 + math.sin(a) * r1 * 1.5)), (255, 255, 255), int(r.uniform(3, 9)))
    cv2.addWeighted(ov, .55, fr, .45, 0, fr)
def punch_zoom(fr, T_, t0, z, c):
    if T_ < t0: return fr
    k = z * (1 + .015 * (T_ - t0)) if T_ - t0 > .07 else 1 + (z - 1) * eo((T_ - t0) / .07)
    cx, cy = c; M = np.float32([[k, 0, cx - k * cx], [0, k, cy - k * cy]])
    return cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def shake_px(T_, t0, dur, amp):
    u = T_ - t0
    if not (0 <= u < dur): return 0, 0
    a = amp * (1 - u / dur); return int(a * math.sin(T_ * 97)), int(a * math.cos(T_ * 83))


@lru_cache(maxsize=32)
def text_card(txt, col=(200, 30, 30), w=900, h=600):
    """text for a 3D sign/board decal (lines separated by \\n), drawn on transparent"""
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); lines = txt.split('\n'); n = len(lines)
    sz = int(min(h / n * .78, 200))
    for i, l in enumerate(lines):
        f = F(FD + 'InterDisplay-Black.otf', sz)
        while f.getlength(l) > w * .9 and sz > 20: sz -= 4; f = F(FD + 'InterDisplay-Black.otf', sz)
        d.text((w / 2, h * (i + .5) / n), l, font=f, fill=col + (255,), anchor='mm')
    return np.array(im)
def draw_decal(fr, cam, img, corners):
    """paste an RGBA image onto a 3D quad (TL, TR, BR, BL) with perspective"""
    h, w = img.shape[:2]; dst = np.float32([project(cam, c) for c in corners]); src = np.float32([[0, 0], [w, 0], [w, h], [0, h]])
    Mx = cv2.getPerspectiveTransform(src, dst); warp = cv2.warpPerspective(img, Mx, (W, H), flags=cv2.INTER_LINEAR)
    a = warp[..., 3:].astype(np.float32) / 255; fr[:] = (fr.astype(np.float32) * (1 - a) + warp[..., :3].astype(np.float32) * a).astype(np.uint8)


LM = '/usr/share/texmf/fonts/opentype/public/lm/lmmono10-regular.otf'
@lru_cache(maxsize=32)
def slip_img(txt, style):
    f = F(LM if os.path.exists(LM) else FD + 'Inter-Medium.otf', 58); lines = txt.split('\n'); w = max(int(f.getlength(l)) for l in lines) + 110; h = len(lines) * 74 + 80
    im = Image.new('RGBA', (w + 30, h + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rectangle([22, 24, w + 22, h + 24], fill=(0, 0, 0, 80)); d.rectangle([8, 8, w + 8, h + 8], fill=(253, 250, 240, 255))
    ink = (200, 30, 30, 255) if style == 'red' else (40, 40, 52, 255)
    for i, l in enumerate(lines): d.text((8 + 55, 8 + 40 + i * 74), l, font=f, fill=ink)
    return pil2np(im.rotate(-2.5, expand=True, resample=Image.BICUBIC))
def draw_slip(fr, T_, txt, t0, style='ink', cy=760, sc=1.):
    if T_ < t0: return
    u = T_ - t0; s_ = (1. + .25 * math.exp(-u * 9) * math.cos(u * 16)) * sc
    blit(fr, cv2.resize(slip_img(txt, style), None, fx=s_, fy=s_, interpolation=cv2.INTER_LINEAR), 540, cy, clamp(u / .12))


# phone screen insert: draw(img PIL RGBA 780x1460, T_) paints the screen content
@lru_cache(maxsize=1)
def phone_parts():
    r = np.random.default_rng(5); desk = np.zeros((H, W, 3), np.float32) + np.array([92, 62, 40], np.float32)
    desk += cv2.resize(r.normal(0, 10, (H // 40, W // 4, 1)).astype(np.float32), (W, H))[..., None]; desk = np.clip(desk * .75, 0, 255).astype(np.uint8)
    body = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(body)
    d.rounded_rectangle([118, 150, 962, 1690], 78, fill=(0, 0, 0, 110)); d.rounded_rectangle([100, 130, 944, 1670], 78, fill=(24, 24, 30, 255))
    hole = Image.new('L', (W, H), 0); ImageDraw.Draw(hole).rounded_rectangle([132, 170, 912, 1630], 52, fill=255)
    a = np.array(body); a[..., 3] = np.where(np.array(hole) > 0, 0, a[..., 3]); body = Image.fromarray(a); ImageDraw.Draw(body).rounded_rectangle([450, 186, 594, 214], 14, fill=(10, 10, 14, 255))
    return desk, pil2np(body)
def in_phone(screen_rgb):
    desk, body = phone_parts(); out = desk.copy(); sw, sh = 780, 1460; k = max(sw / screen_rgb.shape[1], sh / screen_rgb.shape[0])
    sc = cv2.resize(screen_rgb, (int(screen_rgb.shape[1] * k) + 1, int(screen_rgb.shape[0] * k) + 1), interpolation=cv2.INTER_AREA)
    y0 = (sc.shape[0] - sh) // 2; x0 = (sc.shape[1] - sw) // 2; out[170:170 + sh, 132:132 + sw] = sc[y0:y0 + sh, x0:x0 + sw]; blit(out, body, 540, 960); return out


# end card: big line, yellow pill, optional sub line
@lru_cache(maxsize=None)
def card_img(txt, sz, col=(255, 255, 255)):
    f = F(FD + 'InterDisplay-Black.otf', sz); bb_ = f.getbbox(txt); im = Image.new('RGBA', (bb_[2] - bb_[0] + 40, bb_[3] - bb_[1] + 40), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((20 - bb_[0], 20 - bb_[1]), txt, font=f, fill=col + (255,)); return pil2np(im)
@lru_cache(maxsize=None)
def pill_img(txt):
    f = F(FD + 'InterDisplay-Black.otf', 50); w = int(f.getlength(txt)) + 90; im = Image.new('RGBA', (w + 10, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([5, 5, w + 5, 101], 48, fill=(255, 214, 64, 255)); d.text((w / 2 + 5, 54), txt, font=f, fill=(22, 24, 58, 255), anchor='mm'); return pil2np(im)
def end_card(T_, u, line, pill, sub=None):
    yy = np.linspace(0, 1, H)[:, None, None]; fr = ((np.array([13, 11, 31], np.float32) * (1 - yy) + np.array([30, 20, 52], np.float32) * yy) * np.ones((1, W, 1), np.float32)).astype(np.uint8).copy()
    r = np.random.default_rng(int(T_ * 30)); a = eo(u / .25); gl = u < .35 and r.random() < .5; dx = int(r.integers(-18, 18)) if gl else 0
    lines = line.split('\n'); y0 = 860 - (len(lines) - 1) * 95
    for i, l in enumerate(lines):
        im = card_img(l, 150 if len(l) > 9 else 190)
        if gl:
            for off, t in ((-14, (1, 0, 0)), (14, (0, 1, 1))):
                t_ = im.copy(); t_[..., :3] = (t_[..., :3] * np.array(t)).astype(np.uint8); blit(fr, t_, 540 + off + dx, y0 + i * 190, .7 * a)
        blit(fr, im, 540 + dx, y0 + i * 190, a)
    yb = y0 + (len(lines) - 1) * 190
    if sub: blit(fr, card_img(sub, 54, (255, 214, 64)), 540, yb + 150, clamp((u - .2) / .25))
    if u > .45: s_ = .6 + .4 * eob((u - .45) / .25); blit(fr, cv2.resize(pill_img(pill), None, fx=s_, fy=s_), 540, yb + (290 if sub else 190), clamp((u - .45) / .1))
    n = r.normal(0, 5, (H // 4, W // 4, 1)).astype(np.float32); return np.clip(fr.astype(np.float32) + cv2.resize(n, (W, H))[..., None], 0, 255).astype(np.uint8)


# ------------------------------------------------------------------ subscribe outro (every video ends with it)
# last shot of a film:   @shot('outro', VEND + .25 + REACT)\n def outro(T_, u, d): return outro_shot(T_, u, d)
# words_x.py: TOTAL = VEND + .25 + REACT + OUTRO_LEN.  score_x.py: outro_audio(place, sfx_bank, t0) adds the voices and SFX (see examples/tiger/score_t.py)
OUTRO_LEN = 3.9
OUTRO_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'outro')
OUTRO_VOICE = [('outro_jake.wav', .2, 'me'), ('outro_emma.wav', 1.95, 'sis')]   # file, start (s after outro start), who talks
OUTRO_CLICK = 1.45
def _voice_len(fn):
    try:
        import wave
        with wave.open(os.path.join(OUTRO_DIR, fn)) as w: return w.getnframes() / w.getframerate()
    except Exception: return 1.5
@lru_cache(maxsize=None)
def outro_word(txt, sz, col):
    f = F(FD + 'InterDisplay-Black.otf', sz); sw = max(10, sz // 9); bb_ = f.getbbox(txt, stroke_width=sw); pad = 30
    im = Image.new('RGBA', (bb_[2] - bb_[0] + 2 * pad, bb_[3] - bb_[1] + 2 * pad + 14), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((pad - bb_[0] + 10, pad - bb_[1] + 14), txt, font=f, fill=(0, 0, 0, 150), stroke_width=sw, stroke_fill=(0, 0, 0, 150))
    d.text((pad - bb_[0], pad - bb_[1]), txt, font=f, fill=col + (255,), stroke_width=sw, stroke_fill=(22, 24, 58, 255)); return pil2np(im)
@lru_cache(maxsize=4)
def sub_button(done):
    S4 = 3; w, h = 600, 150; im = Image.new('RGBA', ((w + 30) * S4, (h + 30) * S4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([14 * S4, 18 * S4, (w + 14) * S4, (h + 18) * S4], 75 * S4, fill=(0, 0, 0, 110))
    d.rounded_rectangle([4 * S4, 4 * S4, (w + 4) * S4, (h + 4) * S4], 75 * S4, fill=(96, 96, 104, 255) if done else (230, 33, 23, 255), outline=(255, 255, 255, 255), width=6 * S4)
    f = F(FD + 'InterDisplay-Black.otf', (58 if done else 70) * S4); txt = 'SUBSCRIBED' if done else 'SUBSCRIBE'
    cx = (w / 2 + 4 + (28 if done else 0)) * S4
    d.text((cx, (h / 2 + 4) * S4), txt, font=f, fill=(235, 235, 240, 255) if done else (255, 255, 255, 255), anchor='mm')
    if done:
        x0 = cx - f.getlength(txt) / 2 - 62 * S4; y0 = (h / 2 + 4) * S4
        d.line([(x0, y0), (x0 + 18 * S4, y0 + 18 * S4), (x0 + 50 * S4, y0 - 22 * S4)], fill=(235, 235, 240, 255), width=12 * S4, joint='curve')
    return pil2np(im.resize((w + 30, h + 30), Image.LANCZOS))
@lru_cache(maxsize=1)
def bell_icon():
    S4 = 3; s = 150; im = Image.new('RGBA', (s * S4, s * S4), (0, 0, 0, 0)); d = ImageDraw.Draw(im); k = S4
    d.ellipse([6 * k, 6 * k, 144 * k, 144 * k], fill=(255, 255, 255, 255), outline=(22, 24, 58, 255), width=6 * k)
    d.pieslice([40 * k, 34 * k, 110 * k, 110 * k], 180, 360, fill=(22, 24, 58, 255)); d.rectangle([40 * k, 71 * k, 110 * k, 98 * k], fill=(22, 24, 58, 255))
    d.polygon([(32 * k, 104 * k), (118 * k, 104 * k), (110 * k, 92 * k), (40 * k, 92 * k)], fill=(22, 24, 58, 255)); d.ellipse([64 * k, 102 * k, 86 * k, 120 * k], fill=(22, 24, 58, 255))
    d.ellipse([69 * k, 26 * k, 81 * k, 38 * k], fill=(22, 24, 58, 255)); return pil2np(im.resize((s, s), Image.LANCZOS))
@lru_cache(maxsize=1)
def hand_icon():
    """cartoon pointing glove (finger points up-left), tip at (18, 10)"""
    S4 = 3; w, h = 300, 290; im = Image.new('RGBA', (w * S4, h * S4), (0, 0, 0, 0)); d = ImageDraw.Draw(im); k = S4; ol = (22, 24, 58, 255); wh = (255, 255, 255, 255)
    def rr(b, r): d.rounded_rectangle([v * k for v in b], r * k, fill=wh, outline=ol, width=7 * k)
    rr((40, 92, 150, 200), 40); rr((30, 4, 74, 130), 22); rr((70, 80, 108, 130), 18); rr((100, 88, 138, 136), 18); rr((6, 120, 60, 170), 22)
    d.rounded_rectangle([46 * k, 160 * k, 146 * k, 214 * k], 16 * k, fill=(230, 33, 23, 255), outline=ol, width=7 * k)
    im = im.rotate(28, center=(52 * k, 10 * k), resample=Image.BICUBIC, expand=False)
    return pil2np(im.resize((w, h), Image.LANCZOS))
def outro_overlay(fr, u):
    """big SUBSCRIBE FOR MORE!, channel handle, red subscribe button that gets clicked, bell, confetti"""
    for txt, sz, col, t0, cy in (('SUBSCRIBE', 150, (255, 255, 255), .08, 300), ('FOR MORE!', 150, (255, 214, 64), .28, 470)):
        if u < t0: continue
        s_ = .45 + .55 * eob((u - t0) / .22); s_ *= 1 + .02 * math.sin(u * 6 + cy)
        blit(fr, cv2.resize(outro_word(txt, sz, col), None, fx=s_, fy=s_, interpolation=cv2.INTER_LINEAR), 540, cy, clamp((u - t0) / .06))
    if u > .6: blit(fr, outro_word('@BlockvilleTales.stories', 52, (255, 255, 255)), 540, 600, clamp((u - .6) / .15))
    bx, by = 470, 1585
    if u > .55:
        done = u >= OUTRO_CLICK; s_ = .5 + .5 * eob((u - .55) / .2)
        if OUTRO_CLICK <= u < OUTRO_CLICK + .18: s_ *= 1 - .1 * math.sin(math.pi * (u - OUTRO_CLICK) / .18)
        blit(fr, cv2.resize(sub_button(done), None, fx=s_, fy=s_, interpolation=cv2.INTER_LINEAR), bx, by, clamp((u - .55) / .06))
    if u > OUTRO_CLICK + .15:
        ub = u - OUTRO_CLICK - .15; s_ = .4 + .6 * eob(ub / .2); ang = 22 * math.sin(ub * 26) * math.exp(-ub * 2.2)
        M = cv2.getRotationMatrix2D((75, 20), ang, s_); ic = cv2.warpAffine(bell_icon(), M, (150, 150), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        blit(fr, ic, 880, by, clamp(ub / .06))
    if .75 < u < OUTRO_CLICK + .7:   # hand slides in, taps, leaves
        a = eo((u - .75) / .55); hx = 1180 + (bx + 60 - 1180) * a; hy = 2100 + (by + 20 - 2100) * a
        if u > OUTRO_CLICK + .3: b = ease((u - OUTRO_CLICK - .3) / .4); hx += 500 * b; hy += 300 * b
        pr = 1 - .12 * math.sin(math.pi * clamp((u - OUTRO_CLICK + .06) / .2))
        pr *= 1.45; ic = cv2.resize(hand_icon(), None, fx=pr, fy=pr, interpolation=cv2.INTER_LINEAR); blit(fr, ic, hx + ic.shape[1] / 2 - 18 * pr, hy + ic.shape[0] / 2 - 10 * pr)
    uc = u - OUTRO_CLICK
    if 0 <= uc < 1.6:   # confetti burst from the button
        r = np.random.default_rng(11); cols = [(255, 214, 64), (229, 57, 53), (66, 165, 245), (76, 175, 80), (240, 140, 192), (255, 255, 255)]
        for k in range(70):
            ang = r.uniform(-math.pi * .95, -math.pi * .05); sp = r.uniform(700, 1900); x = bx + math.cos(ang) * sp * uc; y = by + math.sin(ang) * sp * uc + 1500 * uc * uc
            rot = r.uniform(0, 6) + uc * r.uniform(5, 14); L = r.uniform(14, 26); c, s2 = math.cos(rot) * L, math.sin(rot) * L * .5
            pts = np.array([[x - c, y - s2], [x + c - 4, y + s2 - 4], [x + c, y + s2], [x - c + 4, y - s2 + 4]], np.int32)
            if 0 < x < W and 0 < y < H: cv2.fillPoly(fr, [pts], cols[k % 6])
def outro_scene(T_, u, d, dark=False):
    """Jake and Emma waving in their front yard (default town set). Returns a shot dict. dark=True: dusk light and the thriller grade."""
    # on the footpath outside Jake's lilac house (gate at z=-12.3, fence x=-7.7), camera in the street
    dy = B(); cam = dict(eye=lerp((.2, 1.75, -12.25), (-.3, 1.72, -12.25), ease(u / d)), tgt=(-6.6, 1.9, -12.25), fov=50)
    tj = [(a, b) for fn, a, who in OUTRO_VOICE if who == 'me' for b in [a + _voice_len(fn)]]; te = [(a, b) for fn, a, who in OUTRO_VOICE if who == 'sis' for b in [a + _voice_len(fn)]]
    wv = lambda ph: (-2.75 + .35 * math.sin(T_ * 9 + ph), .35 + .25 * math.sin(T_ * 9 + ph))
    for p, look, ph, tt_, sd in (((-6.6, .16, -11.6), 'me', 0., tj, 0), ((-6.6, .16, -12.9), 'sis', 1.3, te, 2)):
        talk_ = max([talk(u, a, b) for a, b in tt_] + [0.]); yaw = to_yaw(p, cam['eye'])
        char(dy, (p[0], p[1] + hop(u, .05 + .12 * sd, .22, .34) + hop(u, OUTRO_CLICK + .05 + .06 * sd, .28, .34), p[2]), yaw, look, expr='happy',
             arms={'l' if look == 'me' else 'r': wv(ph)}, head=bob(T_, ph), mouth=talk_ * .9, blink=blink(T_, sd))
    if dark: return dict(dyn=dy, cam=cam, env=dict(DUSK, L=(.75, .5, .25), sun=(1.05, .78, .7), shc=(-6.6, 0, -12.2), amb=.95), tone='thrill', nocap=True, outro=True)
    return dict(dyn=dy, cam=cam, env=dict(SUNNY, shc=(-6.6, 0, -12.2), amb=.74), tone='pop', nocap=True, outro=True)
def outro_shot(T_, u, d, dark=False): return outro_scene(T_, u, d, dark)


# colour grade: brighter and more saturated than the Christmas videos
yy_, xx_ = np.mgrid[0:H, 0:W]; VIG = (255 * (1 - .42 * np.clip(((xx_ - W / 2) / (W * .72)) ** 2 + ((yy_ - H / 2) / (H * .68)) ** 2, 0, 1) ** 1.3)).astype(np.uint16)[..., None]; del yy_, xx_
GR = [np.random.default_rng(k).normal(0, 2., (H, W, 1)).astype(np.int16) for k in range(4)]
TONE = dict(day=((1.02, 1., 1.), 1.12), pop=((1.03, 1., .98), 1.22), eve=((1.05, .98, .94), .98), night=((.9, .98, 1.1), .78), lamp=((1.06, .97, .86), .9),
            dusk=((1.03, .94, 1.04), 1.), morning=((1.06, 1.0, .9), 1.05), sad=((.94, .98, 1.06), .7),
            # thriller tones (Dec 2026): teal shadows / warm highlights, crushed blacks, heavy vignette, more grain
            thrill=((.96, 1., 1.04), .82), cold=((.82, .95, 1.18), .7), alarm=((1.25, .72, .7), .85), ember=((1.15, .92, .72), .95))
DARK_TONES = {'thrill': .92, 'cold': .85, 'alarm': .9, 'ember': .95}   # tone -> midtone gamma darkening
VIG2 = ((VIG.astype(np.uint32) * VIG) >> 8).astype(np.uint16)
def hgrade(fr, i, tone):
    tint, sat = TONE.get(tone, ((1, 1, 1), 1.)); f = fr.astype(np.float32); gy = f.mean(-1, keepdims=True); f = gy + (f - gy) * sat; f *= np.array(tint, np.float32)
    if tone in DARK_TONES:
        l_ = np.clip(f.mean(-1, keepdims=True) / 255., 0, 1)
        f = f * (1 - l_) * np.array([.84, 1.0, 1.1], np.float32) + f * l_ * np.array([1.08, 1.0, .9], np.float32)   # teal shadows, warm highlights
        sub = f[::8, ::8].mean(-1); l97 = float(np.percentile(sub, 97)); mu = float(sub.mean())
        if mu < 55 and l97 < 190: f *= min(1.7, 190 / max(l97, 1.), 70 / max(mu, 1.))   # auto exposure: lift frames that would be black mush, never blow out lit faces
        f = 255 * np.clip(f / 255., 0, 1) ** (1 / DARK_TONES[tone] + .08)
        f = (f - 128) * 1.1 + 124; f = f * .93 + np.array([16, 13, 24], np.float32)   # lifted, cool-purple blacks: dark but never crushed
        f = np.clip(f, 0, 255).astype(np.uint16); f = ((f * VIG2) >> 8).astype(np.int16) + GR[(i // 2) % 4] * 2; return np.clip(f, 0, 255).astype(np.uint8)
    f = (f - 128) * 1.04 + 130
    f = np.clip(f, 0, 255).astype(np.uint16); f = ((f * VIG) >> 8).astype(np.int16) + GR[(i // 2) % 4]; return np.clip(f, 0, 255).astype(np.uint8)
# ---------------------------------------------------------------- framing helpers (Dec 2026) -- use these instead of hand-typed eye/tgt
HEAD_Y = 1.70   # head centre above a standing character's feet (eyes ~1.72, hair top ~2.0)
SHOT_D = dict(wide=8.0, full=4.8, medium=3.1, close=1.9)     # camera distance in metres
SHOT_EYES = dict(wide=.30, full=.34, medium=.36, close=.40)   # where the eyes sit, as a fraction from the top of the frame
def cam_on(p, facing, kind='medium', side=20., height=0., fov=None, dist=None, lift=0.):
    """Camera framing a character standing at p (feet) who faces yaw `facing` (radians, as given to char()).
    kind: 'wide' | 'full' | 'medium' | 'close' | 'low' (low angle, looking up) | 'high' (looking down).
    side: degrees around the character (0 = straight in front, +-35 = three-quarter, 180 = from behind).
    height: extra height for seated/raised characters' heads (e.g. -0.45 seated on a chair). Returns a cam dict."""
    k = 'medium' if kind in ('low', 'high') else kind; D = dist or SHOT_D[k]; fv = fov or (40 if k == 'close' else 50)
    a = facing + math.radians(side); dx, dz = math.sin(a), math.cos(a)
    hy = p[1] + HEAD_Y + height; ey = hy + .02
    if kind == 'low': ey = p[1] + .55 + lift
    elif kind == 'high': ey = hy + 1.6 + lift
    else: ey += lift
    eye = (p[0] + dx * D, ey, p[2] + dz * D)
    th = math.tan(math.radians(fv) / 2); off = (1 - 2 * SHOT_EYES.get(k, .36)) * D * th
    tgt = (p[0], hy - off * (0 if kind in ('low', 'high') else 1) + (.25 if kind == 'low' else 0) - (.35 if kind == 'high' else 0), p[2])
    return dict(eye=eye, tgt=tgt, fov=fv)
def cam_two(p1, p2, kind='medium', side=0., height=0., fov=50):
    """Camera framing two characters together (both faces in frame), from the side given in degrees (0 = facing the pair's front, which is +z rotated by side)."""
    mx, mz = (p1[0] + p2[0]) / 2, (p1[2] + p2[2]) / 2; sep = math.hypot(p1[0] - p2[0], p1[2] - p2[2])
    nx, nz = -(p2[2] - p1[2]), (p2[0] - p1[0]); L = math.hypot(nx, nz) or 1; nx, nz = nx / L, nz / L
    a = math.radians(side); cx, cz = nx * math.cos(a) - nz * math.sin(a), nx * math.sin(a) + nz * math.cos(a)
    th = math.tan(math.radians(fov) / 2); D = max(SHOT_D.get(kind, 3.1), (sep / 2 + .9) / (th * W / H))
    hy = (p1[1] + p2[1]) / 2 + HEAD_Y + height; off = (1 - 2 * SHOT_EYES.get(kind, .36)) * D * th
    return dict(eye=(mx + cx * D, hy + .05, mz + cz * D), tgt=(mx, hy - off, mz), fov=fov)
def cam_ots(pa, pb, height_a=0., height_b=0., right=True):
    """Over-the-shoulder: behind character A's shoulder looking at character B's face."""
    ax, az = pa[0], pa[2]; bx, bz = pb[0], pb[2]; dx, dz = bx - ax, bz - az; L = math.hypot(dx, dz) or 1; dx, dz = dx / L, dz / L
    rx, rz = (dz, -dx) if right else (-dz, dx)
    eye = (ax - dx * .85 + rx * .55, pa[1] + HEAD_Y + height_a + .12, az - dz * .85 + rz * .55)
    return dict(eye=eye, tgt=(bx, pb[1] + HEAD_Y + height_b - .15, bz), fov=45)

# ---------------------------------------------------------------- lighting presets for dark stories (start from these)
NIGHT_EXT = dict(SUNNY, L=(-.35, .8, .45), sun=(.5, .56, .85), amb=.4, sky=(.22, .27, .46), gnd=(.1, .1, .14), fog=(.07, .08, .14), fogd=70., spec=.35, shs=1.,
                 top=(.01, .01, .04), mid=(.04, .05, .12), hor=(.1, .1, .2), hy=-.15, sp=(.72, .86), sc=(.85, .88, 1.), sr=.035, rim=(.16, .22, .48), wrap=.3)
NIGHT_INT = dict(NIGHT_EXT, L=(.3, .9, .2), sun=(.12, .13, .2), amb=.42, sky=(.25, .26, .36), gnd=(.16, .14, .14), fog=(.06, .06, .09), fogd=90., shs=.4, rim=(.14, .17, .34), sc=(0, 0, 0))
STORM = dict(NIGHT_EXT, sun=(.25, .3, .45), amb=.5, fog=(.1, .11, .15), fogd=38., sc=(0, 0, 0), rim=(.18, .22, .42))
def lamp_post(b, p, h=4.2, col=(1.0, .82, .55)):
    """street lamp at p (ground); returns the light tuple to add to env['lights']"""
    b.add((p[0], p[1] + h / 2, p[2]), (.14, h, .14), '#2B2F38', mesh=CYL); b.add((p[0], p[1] + h, p[2] + .35), (.12, .12, .8), '#2B2F38')
    b.add((p[0], p[1] + h - .12, p[2] + .7), (.42, .22, .42), col, mesh=SPH, emis=1., fog=.3)
    return ((p[0], p[1] + h - .4, p[2] + .7), 9., (2.1 * col[0], 2.1 * col[1], 2.1 * col[2]))
def lit_window(b, p, size=(1.2, 1.4), face='z', col=(1.0, .78, .45)):
    """glowing window pane (emissive) facing +z or +x; add a light in front of it for spill if needed"""
    sz = (size[0], size[1], .06) if face == 'z' else (.06, size[1], size[0]); b.add(p, sz, col, emis=1., fog=.5)
def lightning(T_, t0):
    """multiplier for env brightness during a lightning flash at t0 (use: env = dict(STORM, amb=STORM['amb'] * lightning(T_, 3.2)))"""
    u = T_ - t0; return 1. + (3.5 * math.exp(-u * 18) + 2. * math.exp(-max(u - .18, 0) * 14) * (u > .18) if u >= 0 else 0.)

# ---------------------------------------------------------------- built-in overlays (never draw your own UI or full-frame filters)
@lru_cache(maxsize=16)
def vote_img(q, a, b):
    S4 = 2; w, h = 960, 520; im = Image.new('RGBA', (w * S4, h * S4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([20 * S4, 30 * S4, (w - 20) * S4, (h - 10) * S4], 48 * S4, fill=(8, 10, 18, 205), outline=(255, 255, 255, 60), width=3 * S4)
    f = F(FD + 'InterDisplay-Black.otf', 74 * S4); lines = q.split('\n'); y = 80 * S4
    for ln in lines:
        while f.getlength(ln) > (w - 110) * S4: f = F(FD + 'InterDisplay-Black.otf', f.size - 4 * S4)
        d.text((w / 2 * S4, y), ln, font=f, fill=(255, 255, 255, 255), anchor='mt', stroke_width=3 * S4, stroke_fill=(0, 0, 0, 255)); y += 88 * S4
    by = (h - 170) * S4; fb = F(FD + 'InterDisplay-Black.otf', 64 * S4)
    for cx, txt, col in ((w * .29, a, (46, 170, 90)), (w * .71, b, (220, 54, 48))):
        x0, x1 = (cx - 175) * S4, (cx + 175) * S4
        d.rounded_rectangle([x0 + 8 * S4, by + 12 * S4, x1 + 8 * S4, by + 122 * S4], 55 * S4, fill=(0, 0, 0, 120))
        d.rounded_rectangle([x0, by, x1, by + 110 * S4], 55 * S4, fill=col + (255,), outline=(255, 255, 255, 255), width=5 * S4)
        d.text((cx * S4, by + 56 * S4), txt, font=fb, fill=(255, 255, 255, 255), anchor='mm')
    return pil2np(im.resize((w, h), Image.LANCZOS))
def draw_vote(fr, T_, q, t0, a='YES', b='NO', cy=1290):
    """comment-bait card: question + two buttons, pops in at t0, bouncing arrow under it"""
    if T_ < t0: return
    u = T_ - t0; s_ = .55 + .45 * eob(u / .3); im = vote_img(q, a, b); blit(fr, cv2.resize(im, None, fx=s_, fy=s_, interpolation=cv2.INTER_LINEAR), 540, cy, clamp(u / .08))
    if u > .45:
        ay = cy + 300 + 18 * math.sin(u * 7); pts = np.array([[540 - 46, ay - 26], [540 + 46, ay - 26], [540, ay + 26]], np.int32); cv2.fillPoly(fr, [pts], (255, 214, 64)); cv2.polylines(fr, [pts], True, (0, 0, 0), 5)
@lru_cache(maxsize=32)
def clue_img(txt, n):
    S4 = 2; f = F(FD + 'InterDisplay-Black.otf', 50 * S4); fs = F(FD + 'InterDisplay-Black.otf', 32 * S4); w = int(max(f.getlength(l) for l in txt.split('\n')) / S4) + 120; w = max(w, 420)
    nl = len(txt.split('\n')); h = 110 + 62 * nl; im = Image.new('RGBA', (w * S4, h * S4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10 * S4, 14 * S4, (w - 4) * S4, (h - 4) * S4], 26 * S4, fill=(0, 0, 0, 110))
    d.rounded_rectangle([0, 0, (w - 12) * S4, (h - 16) * S4], 26 * S4, fill=(255, 236, 160, 250), outline=(30, 24, 10, 255), width=4 * S4)
    d.rounded_rectangle([26 * S4, 22 * S4, (26 + 190) * S4, 70 * S4], 24 * S4, fill=(200, 40, 40, 255)); d.text(((26 + 95) * S4, 46 * S4), f'CLUE #{n}' if n else 'CLUE', font=fs, fill=(255, 255, 255, 255), anchor='mm')
    y = 86 * S4
    for ln in txt.split('\n'): d.text((30 * S4, y), ln, font=f, fill=(30, 24, 10, 255)); y += 62 * S4
    return pil2np(im.resize((w, h), Image.LANCZOS))
def draw_clue(fr, T_, txt, t0, t1, n=0, cy=560):
    """clue card that slides in from the left (shown while a clue is on screen)"""
    if not (t0 <= T_ < t1): return
    u = T_ - t0; v = t1 - T_; im = clue_img(txt, n); x = -im.shape[1] / 2 + (im.shape[1] / 2 + 60) * eob(min(u / .3, 1)) - (im.shape[1] + 100) * (1 - clamp(v / .25)) * (v < .25)
    blit(fr, im, x + im.shape[1] / 2 - 10, cy)
def glitch(fr, T_, t0, dur=.3):
    """short digital glitch (RGB split + slice shifts) for the final sting only"""
    if not (t0 <= T_ < t0 + dur): return fr
    r = np.random.default_rng(int(T_ * 30)); out = fr.copy(); sh = int(14 + 20 * r.random())
    out[..., 0] = np.roll(fr[..., 0], sh, 1); out[..., 2] = np.roll(fr[..., 2], -sh, 1)
    for _ in range(6):
        y0 = int(r.uniform(0, H - 80)); hh = int(r.uniform(20, 90)); out[y0:y0 + hh] = np.roll(out[y0:y0 + hh], int(r.uniform(-90, 90)), 1)
    return out

# ---------------------------------------------------------------- cinematic pass (Dec 2026): contact shadows, focus blur, bloom
def cine(img, dep, cam, o):
    """img uint8 RGB, dep (480x270 metres, ~200 = sky). Soft ambient occlusion from depth, then depth-of-field focused on cam['tgt'].
    shot keys: ao=0..1.5 (default 1), dof=0..1.5 (default .25 = subtle; 0 = off), focus=metres (default distance eye->tgt)"""
    f = img.astype(np.float32)
    a_ = o.get('ao', 1.)
    if a_:
        ds = cv2.resize(dep, (135, 240), interpolation=cv2.INTER_AREA); bl = cv2.GaussianBlur(ds, (0, 0), 4)
        ao = np.clip((ds - bl) / np.maximum(ds, .4) * 2.4, 0, .45) * (ds < 150)
        ao = cv2.resize(cv2.GaussianBlur(ao, (0, 0), 1.5), (W, H), interpolation=cv2.INTER_LINEAR)
        f *= (1 - ao * a_)[..., None]
    s_ = o.get('dof', .25)
    if s_ and cam:
        foc = o.get('focus', float(np.linalg.norm(np.subtract(cam['tgt'], cam['eye']))))
        coc = np.clip(np.abs(1 / np.maximum(dep, .3) - 1 / max(foc, .3)) * foc * s_ * 2.2, 0, 1)
        coc = cv2.GaussianBlur(cv2.resize(coc, (W // 4, H // 4), interpolation=cv2.INTER_LINEAR), (0, 0), 2)
        if coc.max() > .05:
            coc = cv2.resize(coc, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
            sm = cv2.resize(f, (W // 3, H // 3), interpolation=cv2.INTER_AREA)
            b1 = cv2.resize(cv2.GaussianBlur(sm, (0, 0), 2.2), (W, H), interpolation=cv2.INTER_LINEAR); b2 = cv2.resize(cv2.GaussianBlur(sm, (0, 0), 6), (W, H), interpolation=cv2.INTER_LINEAR)
            a1 = np.clip(coc * 2, 0, 1); a2 = np.clip(coc * 2 - 1, 0, 1)
            f = f + (b1 - f) * a1; f = f + (b2 - f) * a2
    return np.clip(f, 0, 255).astype(np.uint8)
def bloom(fr, amt):
    if amt <= 0: return fr
    sm = cv2.resize(fr, (270, 480), interpolation=cv2.INTER_AREA).astype(np.float32); l_ = sm.max(-1, keepdims=True)
    br = sm * np.clip((l_ - 205) / 50, 0, 1); b = cv2.GaussianBlur(br, (0, 0), 6) + cv2.GaussianBlur(br, (0, 0), 20) * .8
    return np.clip(fr.astype(np.float32) + cv2.resize(b, (W, H), interpolation=cv2.INTER_LINEAR) * amt, 0, 255).astype(np.uint8)
def flicker_k(T_, t0, t1, amt):
    """light flicker: returns a brightness factor (1 = normal) that drops in random short bursts between t0 and t1"""
    if not (t0 <= T_ < t1): return 1.
    k = int(T_ * 30); r = (math.sin(k * 12.9898) * 43758.5453) % 1; r2 = (math.sin(k * 78.233) * 12345.678) % 1
    return 1 - amt * (r > .72) - amt * .5 * (r2 > .85)
SEP = np.array([[.393, .769, .189], [.349, .686, .168], [.272, .534, .131]], np.float32)
def apply_fx(fr, kind):
    f = fr.astype(np.float32)
    if kind == 'sepia': f = f @ SEP.T; f = f * .92 + 12
    elif kind == 'blue': g_ = f.mean(-1, keepdims=True); f = (g_ * .55 + f * .45) * np.array([.78, .92, 1.18], np.float32)
    return np.clip(f, 0, 255).astype(np.uint8)


def frame(e, s, T_, i):
    u = T_ - s['t0']; d = s['t1'] - s['t0']; CHAR_LOG.clear(); o = FN[s['name']](T_, u, d)
    if 'card' in o: return end_card(T_, u, *o['card'])
    cam = o.get('cam')
    if 'flat' in o: fr = hgrade(o['flat'](T_, u, d), i, o.get('tone', 'lamp'))
    else:
        tn = o.get('tone', 'day'); env = o['env']; fl = o.get('fill', .38 if tn in DARK_TONES or tn in ('night', 'dusk') else 0.)
        if fl and cam:   # soft key/fill light just above and beside the camera so faces never go black in dark scenes
            ex, ey_, ez = cam['eye']; tx, ty, tz = cam['tgt']; vx, vz = tx - ex, tz - ez; n_ = math.hypot(vx, vz) or 1.
            fp = (ex + vz / n_ * .9 + vx / n_ * .4, ey_ + .7, ez - vx / n_ * .9 + vz / n_ * .4); rng = max(4.5, math.hypot(vx, vz) * 1.35 + 1.5)
            env = dict(env, lights=list(env.get('lights', []))[:11] + [(fp, rng, (1.0 * fl, .95 * fl, 1.05 * fl))])
        img, dep = e.render(o['dyn'].arr(), cam, env); img = cine(img, dep, cam, o)
        fr = bloom(hgrade(img, i, tn), o.get('bloom', .5 if tn in DARK_TONES or tn in ('night', 'dusk', 'lamp') else .15))
    if o.get('fx'): fr = apply_fx(fr, o['fx'])
    if 'flicker' in o:
        k_ = flicker_k(T_, *o['flicker'])
        if k_ < 1: fr = (fr.astype(np.float32) * k_).astype(np.uint8)
    if 'redpulse' in o:   # alarm light pulsing red over the frame
        t0_, t1_ = o['redpulse']
        if t0_ <= T_ < t1_: a_ = .5 + .5 * math.sin((T_ - t0_) * 2 * math.pi * 1.4); fr = np.clip(fr.astype(np.float32) * np.array([1 + .35 * a_, 1 - .3 * a_, 1 - .3 * a_], np.float32), 0, 255).astype(np.uint8)
    for img, cs in o.get('decals', ()): draw_decal(fr, cam, img, cs)
    if 'puffs' in o and cam: draw_puffs(fr, cam, T_, o['puffs'])
    if 'stars' in o and cam: draw_stars(fr, cam, T_, *o['stars'])
    if 'lines' in o: draw_lines(fr, T_, *o['lines'])
    if 'punch' in o: fr = punch_zoom(fr, T_, *o['punch'])
    if 'sweat' in o and cam: draw_sweat(fr, cam, T_, *o['sweat'])
    for b in o.get('bubbles', ()): draw_bubble(fr, cam, T_, *b)
    if 'label' in o: draw_label(fr, T_, *o['label'])
    if 'title' in o: draw_title(fr, T_, *o['title'])
    if 'slip' in o: draw_slip(fr, T_, *o['slip'])
    if 'shake' in o:
        dx, dy = shake_px(T_, *o['shake'])
        if dx or dy: fr = cv2.warpAffine(fr, np.float32([[1.04, 0, dx - 21.6], [0, 1.04, dy - 38.4]]), (W, H), borderMode=cv2.BORDER_REFLECT)
    if 'clue' in o: draw_clue(fr, T_, *o['clue'])
    if not o.get('nocap') and 'vote' not in o: captions(fr, T_)
    if 'vote' in o: draw_vote(fr, T_, *o['vote'])
    if 'glitch' in o: fr = glitch(fr, T_, *o['glitch'])
    if o.get('outro'): outro_overlay(fr, u)
    if 'flash' in o and 0 <= T_ - o['flash'] < .1: fr = np.clip(fr.astype(np.int16) + 150, 0, 255).astype(np.uint8)
    # no fade-in: the very first frame is what the Shorts feed shows, so it must be bright and busy (stats, 3 Dec 2026)
    return fr


STATIC = None   # set to a callable returning the static B() batch; default: all sets without Christmas decorations
_E = None
def engine():
    global _E
    if _E is None:
        st = STATIC() if STATIC else sets()[0]; _E = Engine(); _E.static(st.arr())
    return _E
def needs3d(names): return any('dyn' in FN[s['name']](s['t0'] + .05, .05, s['t1'] - s['t0']) for s in SH if s['name'] in names)
def run(mode, args):
    if mode == 'sheet':
        e = engine(); outs = []
        for s in SH:
            T_ = s['t0'] + (s['t1'] - s['t0']) * .6; fr = frame(e, s, T_, 0)
            cv2.putText(fr, f"{s['name']} {T_:.2f}", (30, 90), cv2.FONT_HERSHEY_SIMPLEX, 2.4, (255, 0, 255), 5); outs.append(cv2.resize(fr, (270, 480), interpolation=cv2.INTER_AREA))
        while len(outs) % 9: outs.append(np.zeros_like(outs[0]))
        cv2.imwrite('sheet.jpg', cv2.cvtColor(np.vstack([np.hstack(outs[k:k + 9]) for k in range(0, len(outs), 9)]), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 85]); e.close(); return
    if mode == 'lint':
        e = engine(); rep = []; nbad = 0
        for s in SH:
            iss = []
            for frac in (.25, .75):
                T_ = s['t0'] + (s['t1'] - s['t0']) * frac; u = T_ - s['t0']; CHAR_LOG.clear(); o = FN[s['name']](T_, u, s['t1'] - s['t0'])
                if 'dyn' not in o or o.get('outro'): continue
                cam = o['cam']; s2_ = dict(s, name='_lint'); FN['_lint'] = lambda *a, o=o: o; fr_ = frame(e, s2_, T_, 0); del FN['_lint']
                dep = e._last_dep; near = float((dep < .7).mean())
                if near > .18: iss.append(f'u={u:.1f}: {near:.0%} of the frame is closer than 0.7 m to the camera (camera inside or jammed against something)')
                lum = float(fr_.mean())
                if lum < 30 and 'flicker' not in o and 'flash' not in o: iss.append(f'u={u:.1f}: too dark (mean brightness {lum:.0f}/255): add a lamp, a lit window or raise amb')
                for p_, look, sit, jump in CHAR_LOG:
                    hp = (p_[0], p_[1] + jump + HEAD_Y, p_[2]); dd = float(np.linalg.norm(np.subtract(hp, cam['eye'])))
                    vf = np.subtract(cam['tgt'], cam['eye']); vf = vf / np.linalg.norm(vf)
                    if float(np.dot(np.subtract(hp, cam['eye']), vf)) <= .3: continue
                    x, y = project(cam, hp); top = project(cam, (hp[0], hp[1] + .32, hp[2]))[1]; bot = project(cam, (hp[0], hp[1] - .25, hp[2]))[1]
                    if not (-60 < x < W + 60): continue
                    if dd < 1.25: iss.append(f'u={u:.1f}: {look} head only {dd:.2f} m from the camera (too close; use cam_on(..., "close") at most)')
                    elif bot - top > 900: iss.append(f'u={u:.1f}: {look} head fills the frame ({bot - top:.0f} px tall); the simple faces look bad this big')
                    elif top < 40 and bot > 0: iss.append(f'u={u:.1f}: {look} head cut off at the top of the frame')
                    elif y > H - 260: iss.append(f'u={u:.1f}: {look} head at the very bottom of the frame (y={y:.0f})')
            if iss: nbad += 1; rep.append(s['name'] + ':\n  ' + '\n  '.join(dict.fromkeys(iss)))
        open('lint.txt', 'w').write('\n'.join(rep) or 'all shots OK'); print('\n'.join(rep) or 'all shots OK'); print(f'{nbad} shots with problems'); e.close(); return
    if mode == 'still':
        e = engine()
        for a in args[0].split(','):
            nm, uu = a.split(':'); s = [x for x in SH if x['name'] == nm][0]; T_ = s['t0'] + float(uu); fr = frame(e, s, T_, 0); cv2.imwrite(f'still_{nm}_{float(uu):.2f}.jpg', cv2.cvtColor(fr, cv2.COLOR_RGB2BGR))
        e.close(); return
    if mode == 'render':
        names = args[0].split(','); need = [s for s in SH if s['name'] in names]; os.makedirs('scenes', exist_ok=True)
        e = engine() if needs3d(names) else None
        for s in need:
            f0 = int(round(s['t0'] * FPS)); f1 = int(round(s['t1'] * FPS)); tmp = f"scenes/{s['name']}.tmp.mp4"
            p = subprocess.Popen(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-g', '60', tmp], stdin=subprocess.PIPE)
            for fi in range(f0, f1): p.stdin.write(frame(e, s, fi / FPS, fi).tobytes())
            p.stdin.close()
            if p.wait() == 0: os.replace(tmp, f"scenes/{s['name']}.mp4"); print(s['name'], f1 - f0, 'frames', flush=True)
        if e: e.close()
