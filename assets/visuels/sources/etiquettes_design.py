"""Design 2D des étiquettes GUMBOUM (pots, dessus de bouchon, sachet édition limitée).

Appelé par regenerer.py (nécessite Pillow + numpy : pip install pillow numpy).
Les PNG produits sont enregistrés dans sources/ et embarqués dans le .blend.
"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ICI = os.path.dirname(os.path.abspath(__file__))
FONTS = next((d for d in (os.path.join(ICI, 'fonts'), os.path.join(ICI, 'sources', 'fonts')) if os.path.isdir(d)),
             os.path.join(ICI, 'fonts'))
TURQUOISE = (94, 235, 219)
BLANC_CASSE = (248, 244, 238)


def rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def police(nom, taille):
    return ImageFont.truetype(os.path.join(FONTS, nom), taille)


def degrade_vertical(w, h, haut, bas):
    t = np.linspace(0, 1, h)[:, None, None]
    a, b = np.array(rgb(haut), float), np.array(rgb(bas), float)
    img = a * (1 - t) + b * t
    return Image.fromarray(np.repeat(img, w, axis=1).astype(np.uint8), 'RGB').convert('RGBA')


def masque_texte(texte, fnt, espacement=0):
    """Masque L du texte (avec interlettrage), recadré serré."""
    largeurs = [fnt.getlength(c) for c in texte]
    W = int(sum(largeurs) + espacement * (len(texte) - 1) + fnt.size)
    H = int(fnt.size * 1.6)
    m = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(m)
    x = fnt.size * 0.5
    for c, lw in zip(texte, largeurs):
        d.text((x, fnt.size * 0.3), c, font=fnt, fill=255)
        x += lw + espacement
    return m.crop(m.getbbox())


def relief(m, couleur=(255, 255, 255), force=1.0):
    """Lettres pleines avec un léger effet bombé (éclairage haut-gauche)."""
    a = np.asarray(m, dtype=np.float32) / 255.0
    h = np.asarray(m.filter(ImageFilter.GaussianBlur(m.height * 0.05)), dtype=np.float32) / 255.0
    gy, gx = np.gradient(h)
    k = 9.0 * force
    nx, ny, nz = -gx * k, -gy * k, np.ones_like(h)
    n = np.sqrt(nx ** 2 + ny ** 2 + nz ** 2)
    L = np.array([-0.45, -0.65, 0.62])
    L = L / np.linalg.norm(L)
    ombrage = (nx * L[0] + ny * L[1] + nz * L[2]) / n
    teinte = np.clip(0.80 + 0.26 * ombrage, 0.74, 1.04)
    brillance = np.clip((ombrage - 0.9) * 6, 0, 1) * 0.25
    c = np.array(couleur, np.float32)[None, None, :] / 255.0
    rgbf = np.clip(c * teinte[..., None] + brillance[..., None], 0, 1)
    out = np.dstack([rgbf * 255, a * 255]).astype(np.uint8)
    return Image.fromarray(out, 'RGBA')


def ombre_douce(m, couleur, opacite, flou, decalage):
    o = Image.new('RGBA', (m.width + 4 * flou, m.height + 4 * flou), (*couleur, 0))
    al = Image.new('L', o.size, 0)
    al.paste(m, (2 * flou, 2 * flou))
    al = al.filter(ImageFilter.GaussianBlur(flou)).point(lambda v: int(v * opacite))
    o.putalpha(al)
    return o, (decalage[0] - 2 * flou, decalage[1] - 2 * flou)


def coller(base, img, cx, cy, wrap=False):
    x, y = int(cx - img.width / 2), int(cy - img.height / 2)
    base.alpha_composite(img, (max(0, x), max(0, y)), (max(0, -x), max(0, -y)))
    if wrap:
        for dx in (-base.width, base.width):
            xx = x + dx
            if xx < base.width and xx + img.width > 0:
                base.alpha_composite(img, (max(0, xx), max(0, y)), (max(0, -xx), max(0, -y)))


def pastille(w, h, couleur):
    s = 4
    im = Image.new('RGBA', (w * s, h * s), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, w * s - 1, h * s - 1], radius=h * s // 2, fill=(*couleur, 255))
    return im.resize((w, h), Image.LANCZOS)


def eclat(w, h, couleur, opacite, rayons=28):
    """Éclat « BOUM » : rayons doux en éventail, ton sur ton."""
    s = 2
    im = Image.new('L', (w * s, h * s), 0)
    d = ImageDraw.Draw(im)
    cx, cy, R = w * s / 2, h * s / 2, max(w, h) * s
    for k in range(rayons):
        a0 = 2 * math.pi * k / rayons
        a1 = a0 + math.pi / rayons * 0.9
        d.polygon([(cx, cy), (cx + R * math.cos(a0), cy + R * math.sin(a0)), (cx + R * math.cos(a1), cy + R * math.sin(a1))],
                  fill=255)
    im = im.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(6))
    # fondu radial : fort au centre, s'efface vers l'extérieur
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    fondu = np.clip(1.15 - r, 0, 1) ** 1.2
    al = (np.asarray(im, np.float32) * fondu * opacite).astype(np.uint8)
    out = Image.new('RGBA', (w, h), (*couleur, 0))
    out.putalpha(Image.fromarray(al))
    return out


def texte_simple(texte, fnt, couleur, espacement=0):
    m = masque_texte(texte, fnt, espacement)
    im = Image.new('RGBA', m.size, (*couleur, 0))
    im.putalpha(m)
    return im


# ---------------------------------------------------------------------------- étiquette du pot
def etiquette_pot(chemin, nom, haut, bas, pastille_c, gummies_png=None, mentions=True, w=4096, h=2048,
                  rapport_physique=3.29):
    """Texture 4096×2048 d'enroulement complet. Dessinée à la bonne proportion physique
    (circonférence / hauteur), puis comprimée horizontalement à 4096 px."""
    W = int(h * rapport_physique)
    cx = W // 2                                   # face avant (u = 0,5)
    can = Image.new('RGBA', (W, h), (*BLANC_CASSE, 255))
    # panneau avant coloré (±115°)
    demi = int(W * 115 / 360)
    pan = degrade_vertical(2 * demi, h, haut, bas)
    can.alpha_composite(pan, (cx - demi, 0))
    # bandeau turquoise en arc léger (tout le tour)
    d = ImageDraw.Draw(can)
    ys = []
    for x in range(0, W, 4):
        ang = (x - cx) / W * 2 * math.pi
        y = 150 - 52 * (math.cos(ang) + 1) / 2         # plus haut au centre de la face avant
        ys.append((x, y))
    haut_b = [(x, y - 22) for x, y in ys] + [(W, ys[-1][1] - 22)]
    bas_b = [(W, ys[-1][1] + 22)] + [(x, y + 22) for x, y in reversed(ys)]
    d.polygon(haut_b + bas_b, fill=(*TURQUOISE, 255))
    filet = [(x, y + 34) for x, y in ys] + [(W, ys[-1][1] + 34)]
    d.line(filet, fill=(255, 255, 255, 230), width=6)
    # éclat BOUM derrière le logo
    ecl = eclat(1900, 1150, (255, 255, 255), 0.22)
    coller(can, ecl, cx, 760)
    # GUMBOUM : lettres rondes pleines, bombées, ombre portée douce
    fnt = police('Fredoka-Bold.ttf', 520)
    m = masque_texte('GUMBOUM', fnt, espacement=6)
    if m.width > 1880:
        m = m.resize((1880, int(m.height * 1880 / m.width)), Image.LANCZOS)
    sh, (ox, oy) = ombre_douce(m, rgb(pastille_c), 0.55, 26, (16, 26))
    coller(can, sh, cx + 16, 735 + 26)
    coller(can, relief(m), cx, 735)
    # pastille du nom de formule (plus foncée que le fond), capitales blanches espacées
    if nom:
        t = texte_simple(nom, police('Fredoka-SemiBold.ttf', 112), (255, 255, 255), espacement=26)
        p = pastille(t.width + 170, 176, rgb(pastille_c))
        coller(can, p, cx, 1195)
        coller(can, t, cx, 1195)
    # frise de gummies illustrés
    if gummies_png and os.path.exists(gummies_png):
        g = Image.open(gummies_png).convert('RGBA')
        g = g.crop(g.getbbox())
        gh = 330
        g = g.resize((int(g.width * gh / g.height), gh), Image.LANCZOS)
        al = g.getchannel('A').filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.35))
        om = Image.new('RGBA', g.size, (*rgb(pastille_c), 0))
        om.putalpha(al)
        coller(can, om, cx + 10, 1590 + 18)
        coller(can, g, cx, 1590)
    # mentions autorisées, petites et propres
    if mentions:
        f2 = police('Outfit-ExtraBold.ttf', 54)
        a = texte_simple('60 GUMMIES', f2, (255, 255, 255), 7)
        b = texte_simple('COMPLÉMENT ALIMENTAIRE', f2, (255, 255, 255), 7)
        gap = 70
        tot = a.width + gap + b.width
        x0 = cx - tot / 2
        coller(can, a, x0 + a.width / 2, 1905)
        dd = ImageDraw.Draw(can)
        dd.ellipse([x0 + a.width + gap / 2 - 8, 1897, x0 + a.width + gap / 2 + 8, 1913], fill=(255, 255, 255, 255))
        coller(can, b, x0 + a.width + gap + b.width / 2, 1905)
    # face arrière : blanc cassé, pastille d'en-tête au nom de la formule, reste vide (zone réservée)
    if nom:
        t2 = texte_simple(nom, police('Fredoka-SemiBold.ttf', 96), (255, 255, 255), espacement=22)
        p2 = pastille(t2.width + 150, 150, rgb(bas))
        for x in (0, W):
            coller(can, p2, x, 360, wrap=False)
            coller(can, t2, x, 360, wrap=False)
    out = can.convert('RGB').resize((w, h), Image.LANCZOS)
    out.save(chemin)
    return chemin


def dessus_bouchon(chemin, couleur, taille=2048):
    im = Image.new('RGBA', (taille, taille), (*rgb(couleur), 255))
    fnt = police('Fredoka-Bold.ttf', 300)
    m = masque_texte('GUMBOUM', fnt, 4)
    lw = int(taille * 0.62)
    m = m.resize((lw, int(m.height * lw / m.width)), Image.LANCZOS)
    t = Image.new('RGBA', m.size, (255, 255, 255, 0))
    t.putalpha(m)
    coller(im, t, taille / 2, taille / 2)
    im.convert('RGB').save(chemin)
    return chemin


# ---------------------------------------------------------------------------- sachet édition limitée
ARC_EN_CIEL = ['#ff5fa2', '#ff8a2b', '#ffd23f', '#5ed65a', '#3fd9d0', '#8a3ae0']


def degrade_arc_en_ciel(w, h, clair=0.0):
    """Bandes franches qui se fondent : rose, orange, jaune, vert, turquoise, violet (haut -> bas)."""
    cols = np.array([rgb(c) for c in ARC_EN_CIEL], float)
    cols = cols * (1 - clair) + 255 * clair
    n = len(cols)
    t = np.linspace(0, 1, h) * (n - 1)
    i0 = np.clip(np.floor(t).astype(int), 0, n - 2)
    fr = t - i0
    # plateau franc puis fondu court entre deux bandes
    fr = np.clip((fr - 0.45) / 0.55, 0, 1)
    fr = fr * fr * (3 - 2 * fr)
    col = cols[i0] * (1 - fr[:, None]) + cols[i0 + 1] * fr[:, None]
    img = np.repeat(col[:, None, :], w, axis=1)
    return Image.fromarray(img.astype(np.uint8), 'RGB').convert('RGBA')


def etiquette_sachet(chemin, gummies_png=None, w=2048, h=2867):
    """Face du doypack (avant et arrière). Textes : GUMBOUM, ÉDITION LIMITÉE, ARC-EN-CIEL — et rien d'autre."""
    can = degrade_arc_en_ciel(w, h)
    cx = w // 2
    encre = (42, 14, 92)
    # éclat doux derrière le logo
    coller(can, eclat(1900, 1500, (255, 255, 255), 0.2, 32), cx, 1100)
    # ÉDITION LIMITÉE : pastille blanche sous le zip
    t = texte_simple('ÉDITION LIMITÉE', police('Fredoka-SemiBold.ttf', 92), encre, espacement=18)
    p = pastille(t.width + 140, 150, (255, 255, 255))
    coller(can, p, cx, 730)
    coller(can, t, cx, 730)
    # GUMBOUM
    fnt = police('Fredoka-Bold.ttf', 400)
    m = masque_texte('GUMBOUM', fnt, 6)
    lw = 1640
    m = m.resize((lw, int(m.height * lw / m.width)), Image.LANCZOS)
    sh, (ox, oy) = ombre_douce(m, encre, 0.62, 22, (14, 22))
    coller(can, sh, cx + 14, 1090 + 22)
    coller(can, relief(m), cx, 1090)
    # ARC-EN-CIEL
    t2 = texte_simple('ARC-EN-CIEL', police('Fredoka-Bold.ttf', 170), (255, 255, 255), espacement=22)
    m2 = t2.getchannel('A')
    sh2, _ = ombre_douce(m2, encre, 0.8, 9, (0, 0))
    coller(can, sh2, cx + 6, 1420 + 9)
    coller(can, relief(m2), cx, 1420)
    # frise de gummies multicolores
    if gummies_png and os.path.exists(gummies_png):
        g = Image.open(gummies_png).convert('RGBA')
        g = g.crop(g.getbbox())
        gw = 1500
        g = g.resize((gw, int(g.height * gw / g.width)), Image.LANCZOS)
        al = g.getchannel('A').filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.35))
        om = Image.new('RGBA', g.size, (*encre, 0))
        om.putalpha(al)
        coller(can, om, cx + 12, 2000 + 24)
        coller(can, g, cx, 2000)
    can.convert('RGB').save(chemin)
    return chemin


def fond_arc_en_ciel(chemin, w, h):
    """Fond assorti au sachet : arc-en-ciel adouci et lumineux, vignettage léger."""
    im = degrade_arc_en_ciel(w, h, clair=0.45).filter(ImageFilter.GaussianBlur(h / 40))
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.sqrt(((xx - w / 2) / (w / 1.4)) ** 2 + ((yy - h / 2) / (h / 1.4)) ** 2)
    v = np.clip(1.06 - 0.22 * r ** 2, 0.8, 1.06)
    a = np.asarray(im.convert('RGB'), np.float32) * v[..., None]
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(chemin)
    return chemin


def fond_turquoise(chemin, w, h):
    """Fond turquoise de marque des packshots : léger dégradé radial."""
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.sqrt(((xx - w / 2) / (w / 1.3)) ** 2 + ((yy - h * 0.46) / (h / 1.3)) ** 2)
    c0, c1 = np.array([126, 243, 230], float), np.array([60, 214, 200], float)
    t = np.clip(r, 0, 1)[..., None] ** 1.4
    a = c0 * (1 - t) + c1 * t
    Image.fromarray(a.astype(np.uint8)).save(chemin)
    return chemin
