"""drawn faces for the cast: python3 faces2.py -> f_<who>_<expr>.png (512 px, transparent)"""
from PIL import Image, ImageDraw
import os
N = 1024; S = '/home/claude/w/seasons' if os.path.isdir('/home/claude/w/seasons') else '.'
WHO = dict(jake=dict(brow=(70, 42, 26), iris=(70, 120, 190)), hana=dict(brow=(84, 48, 30), iris=(176, 112, 40), lash=1), gramps=dict(brow=(150, 150, 156), iris=(90, 110, 130), old=1, thick=44), granny=dict(brow=(170, 168, 176), iris=(110, 90, 130), lash=1, round=1, old=1),
           c1=dict(brow=(30, 24, 30), iris=(80, 60, 40)), c2=dict(brow=(150, 70, 40), iris=(70, 120, 190), lash=1))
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
import sys
for w in WHO:
    if len(sys.argv) > 1: face(w, sys.argv[1], *EX[sys.argv[1]]); continue
    for e, (b, ey, mo) in EX.items(): face(w, e, b, ey, mo)
    face(w, 'down', -.6, .9, 'frown', (0, .9)); face(w, 'side', -.2, 1., 'flat', (1., 0)); face(w, 'sideL', -.2, 1., 'flat', (-1., 0)); face(w, 'up', -.6, 1.1, 'wob', (0, -1.)); face(w, 'blink', 0., 1., 'smile', closed=True); face(w, 'sleep', -.2, 1., 'flat', closed='sleep'); face(w, 'tear', -.85, .9, 'wob', (0, .5), tear=.35); face(w, 'cry', -.9, .8, 'frown', (0, .6), tear=1.); face(w, 'heart', -.2, 1., 'grin', heart=True, blush=1); face(w, 'shy', -.5, .95, 'small', (0, .6), blush=1); face(w, 'upsad', -.75, 1., 'flat', (0, -1.)); face(w, 'upsmile', -.3, 1., 'smile', (0, -1.)); face(w, 'sidesad', -.7, .95, 'frown', (1., 0)); face(w, 'sideLs', -.7, .95, 'flat', (-1., .2))
