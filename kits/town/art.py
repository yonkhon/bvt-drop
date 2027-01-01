"""pictures inside the world, all drawn here: the feed on the phones (feed.png), six memories (mem0..5.png), rankings"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, random, os
H = os.path.dirname(os.path.abspath(__file__)); F = lambda s: ImageFont.truetype(H + '/InterDisplay-Black.otf', s)
def grad(w, h, a, b): im = Image.new('RGB', (1, h)); [im.putpixel((0, y), tuple(int(p + (q - p) * y / h) for p, q in zip(a, b))) for y in range(h)]; return im.resize((w, h))
def man(d, x, y, s, top, pants=(40, 60, 110), skin=(240, 190, 150), hair=(90, 54, 34), arms=0.):
    d.rounded_rectangle((x - s * .5, y - s * 1.0, x + s * .5, y), s * .12, fill=top); [d.rounded_rectangle((x + k * s * .26 - s * .22, y, x + k * s * .26 + s * .22, y + s * .8), s * .08, fill=pants) for k in (-1, 1)]; [d.line((x + k * s * .6, y - s * .85, x + k * s * (.85 + .2 * arms), y - s * (.2 + 1.2 * arms)), fill=top, width=int(s * .3)) for k in (-1, 1)]; d.rounded_rectangle((x - s * .36, y - s * 1.75, x + s * .36, y - s * 1.02), s * .14, fill=skin); d.rounded_rectangle((x - s * .42, y - s * 1.9, x + s * .42, y - s * 1.5), s * .16, fill=hair); [d.ellipse((x + k * s * .16 - s * .05, y - s * 1.42, x + k * s * .16 + s * .05, y - s * 1.28), fill=(30, 24, 24)) for k in (-1, 1)]; d.arc((x - s * .14, y - s * 1.32, x + s * .14, y - s * 1.12), 20, 160, fill=(120, 50, 40), width=max(2, int(s * .05)))
def feed():
    w, h = 270, 540; out = Image.new('RGB', (w, h * 8)); C = [((255, 94, 98), (255, 195, 113)), ((58, 28, 113), (215, 109, 119)), ((17, 153, 142), (56, 239, 125)), ((30, 60, 114), (110, 190, 240)), ((247, 151, 30), (255, 220, 80)), ((131, 58, 180), (253, 90, 90)), ((20, 30, 48), (90, 120, 160)), ((240, 140, 190), (250, 220, 160))]; r = random.Random(4)
    for i in range(8):
        im = grad(w, h, *C[i]); d = ImageDraw.Draw(im); c = (w * .45, h * .5)
        if i == 0: man(d, c[0], c[1] + 40, 90, (250, 230, 90), arms=1)
        elif i == 1: [d.ellipse((c[0] - q, c[1] - q, c[0] + q, c[1] + q), outline=(255, 255, 255), width=8) for q in (30, 60, 90)]
        elif i == 2: d.ellipse((60, 190, 190, 320), fill=(250, 250, 250)); [d.regular_polygon((125 + 38 * math.cos(a), 255 + 38 * math.sin(a), 16), 5, fill=(30, 30, 34)) for a in (0, 2.1, 4.2)]
        elif i == 3: d.rectangle((0, 360, w, h), fill=(236, 210, 150)); d.polygon([(60, 260), (190, 260), (125, 190)], fill=(230, 70, 60)); d.line((125, 260, 125, 380), fill=(120, 80, 50), width=8)
        elif i == 4: d.rounded_rectangle((60, 260, 190, 350), 12, fill=(255, 250, 240)); d.rectangle((60, 290, 190, 308), fill=(230, 90, 120)); [d.rectangle((q, 226, q + 8, 260), fill=(90, 150, 230)) for q in (84, 120, 156)]
        elif i == 5: man(d, c[0] - 30, c[1] + 30, 62, (90, 220, 210), arms=1); man(d, c[0] + 50, c[1] + 60, 62, (250, 250, 250), arms=.6)
        elif i == 6: [d.line((q, 300 - v, q, 300 + v), fill=(120, 240, 255), width=10) for q, v in zip(range(40, 220, 20), (20, 50, 90, 40, 110, 60, 80, 30, 50))]
        else: d.ellipse((60, 200, 190, 330), fill=(250, 200, 80)); [d.ellipse((q, 245, q + 16, 265), fill=(40, 30, 30)) for q in (96, 138)]; d.arc((90, 250, 160, 310), 10, 170, fill=(40, 30, 30), width=7)
        for k, y in enumerate((300, 370, 440)): d.ellipse((222, y, 256, y + 34), fill=(255, 255, 255) if k else (255, 60, 90))
        d.rounded_rectangle((16, 470, 150, 486), 8, fill=(255, 255, 255)); d.rounded_rectangle((16, 496, 200, 508), 6, fill=(230, 230, 230)); out.paste(im, (0, h * i))
    out.save(H + '/feed.png')
def mems():
    for i in range(6):
        w = 420; im = Image.new('RGB', (w, 500), (250, 247, 238)); p = grad(372, 380, *[((255, 214, 150), (240, 150, 90)), ((170, 200, 250), (250, 200, 220)), ((255, 226, 170), (250, 170, 120)), ((150, 210, 250), (190, 230, 170)), ((250, 180, 200), (250, 220, 160)), ((120, 200, 250), (250, 230, 170))][i]); d = ImageDraw.Draw(p)
        if i == 0: d.ellipse((70, 170, 302, 230), fill=(240, 236, 228)); d.pieslice((70, 90, 302, 320), 0, 180, fill=(70, 120, 170)); d.ellipse((88, 178, 284, 222), fill=(224, 120, 40)); [d.arc((q, 60, q + 40, 160), 90, 270, fill=(255, 255, 255), width=9) for q in (120, 170, 220)]; [d.ellipse((q, 190, q + 18, 204), fill=(250, 210, 90)) for q in (120, 170, 220)]
        elif i == 1: [(d.ellipse((x, y, x + 54, y + 42), fill=(60, 50, 110)), d.rectangle((x + 44, y - 110, x + 54, y + 20), fill=(60, 50, 110))) for x, y in ((70, 240), (210, 210))]; d.polygon([(114, 130), (264, 100), (264, 130), (114, 160)], fill=(60, 50, 110))
        elif i == 2: man(d, 145, 250, 96, (200, 138, 58), (63, 95, 110), hair=(107, 63, 38)); man(d, 252, 282, 64, (238, 230, 214), (39, 64, 124))
        elif i == 3: [d.ellipse((x, 210, x + 110, 320), outline=(40, 40, 50), width=12) for x in (50, 210)]; d.line([(105, 265), (160, 170), (250, 170), (265, 265), (180, 265), (160, 170)], fill=(220, 60, 60), width=12); d.line([(250, 170), (240, 140), (275, 135)], fill=(40, 40, 50), width=10)
        elif i == 4: d.rounded_rectangle((80, 200, 292, 320), 16, fill=(255, 252, 244)); d.rectangle((80, 240, 292, 262), fill=(230, 90, 120)); [(d.rectangle((q, 140, q + 12, 200), fill=(90, 150, 230)), d.ellipse((q - 4, 112, q + 16, 142), fill=(255, 200, 60))) for q in (120, 178, 236)]
        else: d.rectangle((0, 260, 372, 380), fill=(238, 212, 150)); d.pieslice((90, 90, 290, 290), 180, 360, fill=(230, 70, 60)); d.line((190, 190, 190, 330), fill=(120, 80, 50), width=10); d.ellipse((250, 290, 310, 350), fill=(250, 250, 250))
        im.paste(p, (24, 24)); im.save(H + f'/mem{i}.png')
if __name__ == '__main__': feed(); mems()
