"""drawn faces for the cast in cfg.WHO (and the crowd): python3 faces.py -> f_<who>_<look>.png
quiet: calm soft smile grin smirk proud shy heart talk plead sad sadsmile tear cry down side sideL up upsad upsmile sidesad sideLs blink sleep blank lost angry grit   loud: yell pop dizzy evil wow haha sob sly tired"""
from PIL import Image, ImageDraw
import os, sys
from cfg import WHO as _W
WHO = {**dict(crowd1=dict(brow=(60, 40, 30), iris=(110, 80, 50)), crowd2=dict(brow=(150, 104, 50), iris=(70, 130, 170), lash=1), crowd3=dict(brow=(34, 26, 24), iris=(70, 50, 40)), crowd4=dict(brow=(110, 60, 36), iris=(90, 120, 70), lash=1)), **_W}
N = 1024; S = os.path.dirname(os.path.abspath(__file__))
K = (26, 20, 30, 255); W_ = (255, 255, 255, 255)
def face(who, nm, brow=0., eye=1., mouth='flat', look=(0, 0), closed=False, tear=0, blush=0, heart=False):
    c = WHO[who]; im = Image.new('RGBA', (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im); bc = c['brow'] + (255,); th = c.get('thick', 40)
    for s in (-1, 1):
        cx, cy = N / 2 + s * 165, 430; h = 92 * eye
        if blush: [d.line([cx + s * 70 + q * 34 - 40, cy + 190, cx + s * 70 + q * 34 - 64, cy + 226], fill=(236, 110, 120, 255), width=14) for q in (0, 1, 2)]
        if heart: hx = 40; d.ellipse([cx - 66, cy - 62, cx + 4, cy + 8], fill=(226, 40, 70, 255)); d.ellipse([cx - 4, cy - 62, cx + 66, cy + 8], fill=(226, 40, 70, 255)); d.polygon([(cx - 62, cy - 12), (cx + 62, cy - 12), (cx, cy + 76)], fill=(226, 40, 70, 255))
        elif closed == 'sleep': d.arc([cx - 62, cy - 50, cx + 62, cy + 34], 20, 160, fill=K, width=20)
        elif closed: d.arc([cx - 62, cy - 40, cx + 62, cy + 50], 200, 340, fill=K, width=22)
        else:
            d.ellipse([cx - 62, cy - h, cx + 62, cy + h], fill=K); x, y = cx + look[0] * 22, cy + look[1] * 22
            d.ellipse([x - 40, y - h * .72, x + 40, y + h * .72], fill=c['iris'] + (255,)); d.ellipse([x - 24, y - h * .42, x + 24, y + h * .42], fill=K); d.ellipse([x - 34, y - h * .62, x - 4, y - h * .62 + 34], fill=W_)
            if c.get('lash'): [d.line([cx + s * (44 + 8 * q), cy - h * .62 + 26 * q, cx + s * (88 + 8 * q), cy - h * .92 + 34 * q], fill=K, width=16) for q in (0, 1)]
        if tear:
            tx = cx + s * 14; ty = cy + h * .7; d.rounded_rectangle([tx - 15, ty, tx + 15, ty + 150 + 90 * tear], 15, fill=(120, 190, 255, 235)); d.ellipse([tx - 26, ty + 120 + 90 * tear, tx + 26, ty + 184 + 90 * tear], fill=(150, 208, 255, 255)); d.ellipse([tx - 14, ty + 134 + 90 * tear, tx + 2, ty + 154 + 90 * tear], fill=W_)
        x0, x1 = cx - 92, cx + 92; yi, yo = cy - 150 + 70 * brow, cy - 165 - 20 * brow; a, b = ((x0, yo), (x1, yi)) if s < 0 else ((x0, yi), (x1, yo)); d.line([a, b], fill=bc, width=th); [d.ellipse([p[0] - th / 2, p[1] - th / 2, p[0] + th / 2, p[1] + th / 2], fill=bc) for p in (a, b)]
        if c.get('glasses'): d.ellipse([cx - 112, cy - 116, cx + 112, cy + 116], outline=(150, 110, 60, 255), width=18)
    if c.get('glasses'): d.line([N / 2 - 55, 425, N / 2 + 55, 425], fill=(150, 110, 60, 255), width=18)
    if c.get('round'):
        for s in (-1, 1): d.ellipse([N / 2 + s * 165 - 122, 430 - 122, N / 2 + s * 165 + 122, 430 + 122], outline=(40, 34, 44, 255), width=20)
        d.arc([N / 2 - 48, 396, N / 2 + 48, 470], 200, 340, fill=(40, 34, 44, 255), width=18)
    if c.get('old'): [d.arc([N / 2 + s * 165 + s * 60 - 60, 470 + 34 * q, N / 2 + s * 165 + s * 60 + 60, 560 + 34 * q], 200 if s > 0 else 250, 290 if s > 0 else 340, fill=(188, 140, 112, 255), width=9) for s in (-1, 1) for q in (0, 1)]; [d.arc([N / 2 + s * 250 - 80, 590, N / 2 + s * 250 + 80, 760], 120 if s < 0 else 0, 180 if s < 0 else 60, fill=(188, 140, 112, 255), width=10) for s in (-1, 1)]
    if c.get('freck'): [d.ellipse([N / 2 + s * (150 + 34 * q) - 8, 566 + 16 * (q % 2) - 8, N / 2 + s * (150 + 34 * q) + 8, 566 + 16 * (q % 2) + 8], fill=(176, 116, 76, 255)) for s in (-1, 1) for q in (0, 1, 2)]
    m = N / 2; y = 690
    if mouth == 'small': d.arc([m - 62, y - 60, m + 62, y + 26], 25, 155, fill=K, width=22)
    if mouth == 'talk': d.rounded_rectangle([m - 52, y - 26, m + 52, y + 44], 32, fill=K); d.ellipse([m - 30, y + 10, m + 30, y + 40], fill=(214, 84, 92, 255))
    if mouth == 'flat': d.line([m - 70, y, m + 70, y], fill=K, width=22)
    if mouth == 'wob': d.line([(m - 95, y + 12), (m - 48, y - 14), (m, y + 12), (m + 48, y - 14), (m + 95, y + 12)], fill=K, width=22, joint='curve')
    if mouth == 'frown': d.arc([m - 90, y - 10, m + 90, y + 120], 200, 340, fill=K, width=24)
    if mouth == 'smirk': d.line([(m - 70, y + 8), (m - 10, y + 16), (m + 50, y), (m + 95, y - 34)], fill=K, width=24, joint='curve')
    if mouth == 'smile': d.arc([m - 120, y - 110, m + 120, y + 50], 20, 160, fill=K, width=26)
    if mouth == 'grin': d.pieslice([m - 125, y - 130, m + 125, y + 110], 0, 180, fill=K); d.rectangle([m - 100, y - 10, m + 100, y + 22], fill=W_); d.pieslice([m - 60, y + 30, m + 60, y + 105], 0, 180, fill=(214, 84, 92, 255))
    if mouth == 'shout': d.rounded_rectangle([m - 85, y - 50, m + 85, y + 75], 40, fill=K); d.rounded_rectangle([m - 62, y - 38, m + 62, y - 8], 10, fill=W_); d.ellipse([m - 50, y + 20, m + 50, y + 70], fill=(214, 84, 92, 255))
    if mouth == 'scream': d.rounded_rectangle([m - 100, y - 70, m + 100, y + 130], 70, fill=K); d.rounded_rectangle([m - 74, y - 56, m + 74, y - 24], 10, fill=W_); d.ellipse([m - 62, y + 48, m + 62, y + 122], fill=(214, 84, 92, 255))
    if mouth == 'grit': d.rounded_rectangle([m - 90, y - 34, m + 90, y + 38], 22, fill=K); d.rounded_rectangle([m - 74, y - 20, m + 74, y + 24], 10, fill=W_); [d.line([m + x, y - 20, m + x, y + 24], fill=K, width=8) for x in (-37, 0, 37)]; d.line([m - 74, y + 2, m + 74, y + 2], fill=K, width=7)
    im.resize((512, 512), Image.LANCZOS).save(f'{S}/f_{who}_{nm}.png')
EX = dict(calm=(0., 1., 'flat'), angry=(1., .82, 'flat'), shout=(1., .85, 'shout'), grit=(1., .8, 'grit'), smirk=(.55, .72, 'smirk'), wide=(-.5, 1.12, 'wob'), scream=(-.7, 1.18, 'scream'), smile=(-.1, 1., 'smile'), grin=(-.1, .95, 'grin'), sad=(-.75, .9, 'frown'), proud=(.45, .75, 'grin'), soft=(-.25, .95, 'small'), sadsmile=(-.75, .9, 'small'), blank=(-.42, 1.08, 'small'), lost=(-.60, 1.14, 'flat'), talk=(-.2, 1., 'talk'), plead=(-.8, 1.05, 'talk'))
for w in WHO:
    if len(sys.argv) > 1: face(w, sys.argv[1], *EX[sys.argv[1]]); continue
    for e, (b, ey, mo) in EX.items(): face(w, e, b, ey, mo)
    face(w, 'down', -.6, .9, 'frown', (0, .9)); face(w, 'side', -.2, 1., 'flat', (1., 0)); face(w, 'sideL', -.2, 1., 'flat', (-1., 0)); face(w, 'up', -.6, 1.1, 'wob', (0, -1.)); face(w, 'blink', 0., 1., 'smile', closed=True); face(w, 'sleep', -.2, 1., 'flat', closed='sleep'); face(w, 'tear', -.85, .9, 'wob', (0, .5), tear=.35); face(w, 'cry', -.9, .8, 'frown', (0, .6), tear=1.); face(w, 'heart', -.2, 1., 'grin', heart=True, blush=1); face(w, 'shy', -.5, .95, 'small', (0, .6), blush=1); face(w, 'upsad', -.75, 1., 'flat', (0, -1.)); face(w, 'upsmile', -.3, 1., 'smile', (0, -1.)); face(w, 'sidesad', -.7, .95, 'frown', (1., 0)); face(w, 'sideLs', -.7, .95, 'flat', (-1., .2))

# ---- the loud ones
import math
W = W_
def base(c, brow, by=-40, th=None):
    im = Image.new('RGBA', (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im); th = th or c.get('thick', 40)
    for s in (-1, 1): a, b = (N / 2 + s * 90, 262 + by - brow), (N / 2 + s * 262, 262 + by + brow); d.line([a, b], fill=c['brow'] + (255,), width=th); [d.ellipse([p[0] - th / 2, p[1] - th / 2, p[0] + th / 2, p[1] + th / 2], fill=c['brow'] + (255,)) for p in (a, b)]
    return im, d
def eyes(d, r=(104, 128), pup=26, dx=0, dy=0, cy=425):
    for s in (-1, 1): x = N / 2 + s * 168; d.ellipse([x - r[0], cy - r[1], x + r[0], cy + r[1]], fill=W, outline=K, width=16); d.ellipse([x + dx - pup, cy + dy - pup, x + dx + pup, cy + dy + pup], fill=K)
for w, c in WHO.items():
    im, d = base(c, 34); eyes(d); d.rounded_rectangle([N / 2 - 178, 585, N / 2 + 178, 905], 128, fill=K); d.rounded_rectangle([N / 2 - 138, 602, N / 2 + 138, 652], 16, fill=W); d.ellipse([N / 2 - 112, 760, N / 2 + 112, 890], fill=(222, 84, 96, 255)); im.resize((512, 512), Image.LANCZOS).save(f'f_{w}_yell.png')
    im, d = base(c, 40, -60); eyes(d, (112, 140), 20, 0, 8); d.line([(N / 2 - 70, 720), (N / 2 - 35, 700), (N / 2, 720), (N / 2 + 35, 700), (N / 2 + 70, 720)], fill=K, width=22, joint='curve'); im.resize((512, 512), Image.LANCZOS).save(f'f_{w}_pop.png')
    im, d = base(c, 10, -30); 
    for s in (-1, 1):
        x, y = N / 2 + s * 168, 425; P = [(x + (8 + 6.2 * a) * math.cos(a * 1.0) , y + (8 + 6.2 * a) * math.sin(a * 1.0)) for a in [i * .25 for i in range(58)]]; d.ellipse([x - 112, y - 112, x + 112, y + 112], fill=W, outline=K, width=14); d.line(P, fill=K, width=14, joint='curve')
    d.line([(N / 2 - 95, 712), (N / 2 - 48, 686), (N / 2, 712), (N / 2 + 48, 686), (N / 2 + 95, 712)], fill=K, width=22, joint='curve'); im.resize((512, 512), Image.LANCZOS).save(f'f_{w}_dizzy.png')

    im, d = base(c, 30, -20)                                                               # wow: big shining eyes, open smile
    for s in (-1, 1): x = N / 2 + s * 168; d.ellipse([x - 100, 300, x + 100, 540], fill=K); d.ellipse([x - 78, 330, x + 78, 520], fill=c['iris'] + (255,)); d.ellipse([x - 44, 370, x + 44, 480], fill=K); d.ellipse([x - 66, 326, x + 2, 394], fill=W); d.ellipse([x + 16, 446, x + 56, 486], fill=W)
    d.pieslice([N / 2 - 110, 560, N / 2 + 110, 800], 0, 180, fill=K); d.pieslice([N / 2 - 60, 690, N / 2 + 60, 800], 0, 180, fill=(222, 84, 96, 255)); im.resize((512, 512), Image.LANCZOS).save(f'f_{w}_wow.png')
    im, d = base(c, 6, -20)                                                                # haha: eyes shut, huge laugh
    for s in (-1, 1): x = N / 2 + s * 168; d.line([(x - 80 * s, 380), (x + 50 * s, 432), (x - 80 * s, 484)] if s < 0 else [(x + 80, 380), (x - 50, 432), (x + 80, 484)], fill=K, width=30, joint='curve') if False else d.arc([x - 84, 380, x + 84, 520], 200, 340, fill=K, width=28)
    d.pieslice([N / 2 - 165, 460, N / 2 + 165, 880], 0, 180, fill=K); d.rectangle([N / 2 - 140, 672, N / 2 + 140, 712], fill=W); d.pieslice([N / 2 - 90, 730, N / 2 + 90, 876], 0, 180, fill=(222, 84, 96, 255)); im.resize((512, 512), Image.LANCZOS).save(f'f_{w}_haha.png')
    im, d = base(c, 46, -10)                                                               # sob: streams of tears
    for s in (-1, 1): x = N / 2 + s * 168; d.arc([x - 84, 360, x + 84, 470], 20, 160, fill=K, width=26); d.rounded_rectangle([x - 40, 470, x + 40, 900], 30, fill=(140, 206, 250, 235)); d.rounded_rectangle([x - 14, 490, x + 6, 860], 10, fill=(225, 244, 255, 255))
    d.ellipse([N / 2 - 88, 640, N / 2 + 88, 840], fill=K); d.ellipse([N / 2 - 52, 760, N / 2 + 52, 832], fill=(222, 84, 96, 255)); im.resize((512, 512), Image.LANCZOS).save(f'f_{w}_sob.png')
    for nm, br, lid in (('evil', -46, 60), ('sly', -26, 84), ('tired', 22, 96)):            # half-closed eyes
        im, d = base(c, br, 26)
        for s in (-1, 1): x = N / 2 + s * 168; d.ellipse([x - 78, 330, x + 78, 520], fill=W, outline=K, width=14); d.ellipse([x - 34, 396, x + 34, 486], fill=c['iris'] + (255,) if nm != 'evil' else (200, 30, 36, 255)); d.ellipse([x - 16, 420, x + 16, 464], fill=K); d.rectangle([x - 92, 316, x + 92, 330 + lid], fill=(0, 0, 0, 0)); d.line([x - 82, 330 + lid, x + 82, 330 + lid], fill=K, width=20)
        if nm == 'evil': d.pieslice([N / 2 - 150, 540, N / 2 + 150, 800], 0, 180, fill=K); d.polygon([(N / 2 - 130 + 26 * i, 676 + 34 * (i % 2)) for i in range(11)] + [(N / 2 + 130, 672), (N / 2 - 130, 672)], fill=W)
        elif nm == 'sly': d.line([(N / 2 - 80, 706), (N / 2 - 10, 716), (N / 2 + 60, 694), (N / 2 + 112, 650)], fill=K, width=24, joint='curve')
        else: d.line([(N / 2 - 70, 716), (N / 2 + 70, 704)], fill=K, width=22); [d.arc([N / 2 + s * 168 - 70, 470, N / 2 + s * 168 + 70, 580], 30, 150, fill=(170, 120, 110, 255), width=10) for s in (-1, 1)]
        im.resize((512, 512), Image.LANCZOS).save(f'f_{w}_{nm}.png')
