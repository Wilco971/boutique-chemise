"""Pouch label textures for the GUMIZ brand (original design)."""
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

F = '/home/claude/fonts/'
W, H = 1024, 1434
GREEN = (14, 74, 69)


def font(name, size):
    return ImageFont.truetype(F + name, size)


def gradient(top, bottom):
    im = Image.new('RGB', (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / (H - 1)
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    return im.convert('RGBA')


def arched_text(img, text, cx, cy, radius, fnt, fill, stroke, stroke_w, spacing=1.0):
    # measure total angle
    widths = [fnt.getbbox(ch)[2] - fnt.getbbox(ch)[0] for ch in text]
    gap = 6
    total = sum(widths) + gap * (len(text) - 1)
    ang_total = total / radius
    a = -ang_total / 2
    for ch, w in zip(text, widths):
        mid = a + (w / 2) / radius
        size = fnt.size * 2
        tile = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        td = ImageDraw.Draw(tile)
        bb = fnt.getbbox(ch)
        td.text((size / 2 - (bb[0] + bb[2]) / 2, size / 2 - (bb[1] + bb[3]) / 2), ch, font=fnt,
                fill=fill, stroke_width=stroke_w, stroke_fill=stroke)
        tile = tile.rotate(-math.degrees(mid), resample=Image.BICUBIC)
        x = cx + radius * math.sin(mid)
        y = cy - radius * math.cos(mid)
        img.alpha_composite(tile, (int(x - size / 2), int(y - size / 2)))
        a += (w + gap) / radius


def centered(d, y, text, fnt, fill, spacing=0, stroke=None, sw=0):
    if spacing:
        widths = [d.textlength(c, font=fnt) for c in text]
        total = sum(widths) + spacing * (len(text) - 1)
        x = (W - total) / 2
        for c, w in zip(text, widths):
            d.text((x, y), c, font=fnt, fill=fill, stroke_width=sw, stroke_fill=stroke)
            x += w + spacing
    else:
        w = d.textlength(text, font=fnt)
        d.text(((W - w) / 2, y), text, font=fnt, fill=fill, stroke_width=sw, stroke_fill=stroke)


def make(path, top, bottom, bear_png, flavor, notes, band=GREEN, flavor_color=(255, 214, 51)):
    im = gradient(top, bottom)
    d = ImageDraw.Draw(im)
    # heat-seal zone
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.rectangle([0, 0, W, 150], fill=(255, 255, 255, 40))
    for y in range(18, 140, 9):
        od.line([(0, y), (W, y)], fill=(255, 255, 255, 45), width=2)
    for x in range(40, W - 40, 26):
        od.line([(x, 160), (x + 13, 160)], fill=(255, 255, 255, 170), width=3)
    im.alpha_composite(ov)
    # sunburst disc behind bear
    disc = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(disc)
    cx, cy = W // 2, 775
    for k in range(24):
        a0 = k * 2 * math.pi / 24
        a1 = a0 + math.pi / 24
        dd.polygon([(cx, cy), (cx + 900 * math.cos(a0), cy + 900 * math.sin(a0)),
                    (cx + 900 * math.cos(a1), cy + 900 * math.sin(a1))], fill=(255, 255, 255, 34))
    dd.ellipse([cx - 300, cy - 300, cx + 300, cy + 300], fill=(255, 255, 255, 235))
    im.alpha_composite(disc)
    # bear
    b = Image.open(bear_png).convert('RGBA')
    b = b.crop(b.getbbox())
    bh = 540
    b = b.resize((int(b.width * bh / b.height), bh), Image.LANCZOS)
    sh = Image.new('RGBA', b.size, (0, 0, 0, 0))
    sh.putalpha(b.getchannel('A').point(lambda v: int(v * 0.25)))
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    im.alpha_composite(sh, (cx - b.width // 2 + 18, cy - bh // 2 + 26))
    im.alpha_composite(b, (cx - b.width // 2, cy - bh // 2))
    # arched wordmark
    arched_text(im, 'GUMIZ', W // 2, 900, 640, font('Anton.ttf', 250), (255, 255, 255), GREEN, 12)
    d = ImageDraw.Draw(im)
    centered(d, 418, 'GUMMIES VEGAN', font('Outfit-900.ttf', 46), (255, 255, 255), spacing=8,
             stroke=GREEN, sw=5)
    # flavor band (rotated)
    band_im = Image.new('RGBA', (860, 190), (0, 0, 0, 0))
    bd = ImageDraw.Draw(band_im)
    bd.rounded_rectangle([0, 0, 859, 189], radius=34, fill=band)
    fnt = font('Anton.ttf', 128)
    tw = bd.textlength(flavor, font=fnt)
    bd.text(((860 - tw) / 2, 4), flavor, font=fnt, fill=flavor_color)
    band_im = band_im.rotate(3, resample=Image.BICUBIC, expand=True)
    im.alpha_composite(band_im, ((W - band_im.width) // 2, 1040))
    d = ImageDraw.Draw(im)
    centered(d, 1282, notes, font('Outfit-800.ttf', 40), GREEN, spacing=3)
    # badges
    labels = ['100% VÉGÉTAL', 'SANS GÉLATINE', 'SANS GLUTEN']
    bf = font('Outfit-800.ttf', 26)
    widths = [d.textlength(t, font=bf) + 44 for t in labels]
    x = (W - (sum(widths) + 20 * 2)) / 2
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for t, w in zip(labels, widths):
        od.rounded_rectangle([x, 1348, x + w, 1400], radius=26, outline=(255, 255, 255, 255), width=4,
                             fill=(14, 74, 69, 90))
        od.text((x + 22, 1358), t, font=bf, fill=(255, 255, 255, 255))
        x += w + 20
    im.alpha_composite(ov)
    im.convert('RGB').save(path, quality=95)


if __name__ == '__main__':
    R = '/home/claude/renders/'
    make(R + 'label_tropical.png', (255, 92, 160), (255, 140, 45), R + 'label_red.png',
         'TROPICAL', 'MANGUE · ANANAS · FRAISE')
    make(R + 'label_agrumes.png', (138, 60, 220), (70, 120, 245), R + 'label_yellow.png',
         'AGRUMES', 'CITRON · ORANGE · PAMPLEMOUSSE')
    make(R + 'label_pomme.png', (255, 205, 40), (255, 120, 40), R + 'label_green.png',
         'POMME VERTE', 'POMME · KIWI · CITRON VERT', flavor_color=(140, 235, 80))
    print('ok')
