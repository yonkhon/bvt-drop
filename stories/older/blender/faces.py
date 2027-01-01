"""Draws the face decals (transparent PNG, 512x512) for each expression, matching the engine's style."""
from PIL import Image, ImageDraw
import math, sys
S = 512; INK = (40, 30, 30, 255)
def eye(d, cx, cy, kind, look=0):
    if kind == 'closed':      # happy ^ ^
        d.arc([cx-34, cy-20, cx+34, cy+40], 200, 340, fill=INK, width=11)
    elif kind == 'wide':
        d.ellipse([cx-34, cy-40, cx+34, cy+40], fill=(255,255,255,255), outline=INK, width=7)
        d.ellipse([cx-14, cy-16, cx+14, cy+16], fill=INK)
    else:
        d.ellipse([cx-24, cy-34, cx+24, cy+34], fill=INK)
        d.ellipse([cx-4+look, cy-24, cx+10+look, cy-8], fill=(255,255,255,255))   # catchlight
def brow(d, cx, cy, ang, side):
    L = 34; a = math.radians(ang) * side
    x0, y0 = cx - L*math.cos(a), cy - L*math.sin(a) * side * side
    d.line([cx - L, cy + side*ang*.6, cx + L, cy - side*ang*.6], fill=INK, width=10)
def mouth(d, kind):
    cx, cy = 256, 360
    if kind == 'smile':  d.arc([cx-60, cy-50, cx+60, cy+25], 20, 160, fill=INK, width=10)
    elif kind == 'open': d.ellipse([cx-30, cy-26, cx+30, cy+34], fill=(120,30,40,255), outline=INK, width=7); d.ellipse([cx-18, cy+6, cx+18, cy+28], fill=(240,120,130,255))
    elif kind == 'flat': d.line([cx-34, cy, cx+34, cy], fill=INK, width=10)
    elif kind == 'frown':d.arc([cx-46, cy, cx+46, cy+60], 200, 340, fill=INK, width=10)
    elif kind == 'talk': d.ellipse([cx-24, cy-14, cx+24, cy+24], fill=(120,30,40,255), outline=INK, width=7)
EXPR = {  # eyes, brow tilt (deg, + = angry inward-down), mouth
 'neutral': ('dot', 0, 'flat'), 'smile': ('dot', -4, 'smile'), 'happy': ('closed', -6, 'open'),
 'shock': ('wide', -14, 'open'), 'angry': ('dot', 16, 'flat'), 'sad': ('dot', -16, 'frown'),
 'worried': ('dot', -12, 'flat'), 'talk': ('dot', 0, 'talk'), 'blink': ('closed', 0, 'flat')}
def face(name, blush=False):
    e, b, m = EXPR[name]
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for side, cx in ((-1, 176), (1, 336)):
        eye(d, cx, 250, e if name != 'blink' else 'closed')
        t = b * (1 if side > 0 else -1)
        d.line([cx - 36, 178 - t*-.9*side*side + (b*.9 if side<0 else -b*.9)*0, cx + 36, 178], fill=INK, width=10) if False else None
        # brow: inner end (toward centre) lower when angry (b>0), higher when sad (b<0)
        inner = cx + 36*(-side) * -1 if False else (cx - 36 if side > 0 else cx + 36)
        outer = cx + 36 if side > 0 else cx - 36
        d.line([inner, 176 + b, outer, 176 - b*.4], fill=INK, width=10)
    mouth(d, m)
    if blush:
        for cx in (150, 362): d.ellipse([cx-34, 300, cx+34, 330], fill=(240,140,150,110))
    return im
if __name__ == '__main__':
    for n in EXPR:
        face(n).save(f'faces/{n}.png'); face(n, True).save(f'faces/{n}_blush.png')
    print('ok')
