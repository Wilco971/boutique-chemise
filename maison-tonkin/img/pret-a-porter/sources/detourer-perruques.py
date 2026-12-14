"""Collection prête à porter — détourage propre des perruques à partir des fiches promo.

Garde uniquement les photos produits exploitables (mannequins, dos, lace), sans prix, badges,
textes, balances ni mains ; agrandit ×3 (EDSR), détoure (rembg), pose sur un fond crème
aux couleurs du site et exporte en WebP sans métadonnées.

Usage : python3 wigs.py SRC_DIR OUT_DIR EDSR_MODEL
"""
import os, sys
import numpy as np
import cv2
from PIL import Image, ImageFilter
from rembg import new_session, remove

SRC, OUT, EDSR = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(OUT, exist_ok=True)
SHEET = {
    "lisse": "bob-lisse-13x4-upgrade.jpg",
    "ww": "bob-water-wave-glueless-13x4.jpg",
    "long": "perruque-26-13x4.jpg",
}
sr = cv2.dnn_superres.DnnSuperResImpl_create(); sr.readModel(EDSR); sr.setModel("edsr", 3)
session = new_session("isnet-general-use")


def load(key):
    return cv2.imread(os.path.join(SRC, SHEET[key]), cv2.IMREAD_COLOR)


def crop(img, box):
    x0, y0, x1, y1 = box
    return img[y0:y1, x0:x1].copy()


def erase_text(img, rects, rule):
    """Efface un texte incrusté : masque par couleur dans les zones données, puis reconstruction."""
    mask = np.zeros(img.shape[:2], np.uint8)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    for (x0, y0, x1, y1) in rects:
        sub = img[y0:y1, x0:x1].astype(int); sh = hsv[y0:y1, x0:x1].astype(int)
        b, g, r = sub[..., 0], sub[..., 1], sub[..., 2]
        m = rule(r, g, b, sh)
        mask[y0:y1, x0:x1][m] = 255
    mask = cv2.dilate(mask, np.ones((5, 5), np.uint8), iterations=2)
    return cv2.inpaint(img, mask, 6, cv2.INPAINT_TELEA)


def upscale(img):
    up = sr.upsample(img)
    return cv2.detailEnhance(up, sigma_s=6, sigma_r=0.08) if False else up


def backdrop(w, h):
    """Fond crème chaud, lumière douce au centre-haut."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt(((xx - w * 0.5) / (w * 0.75)) ** 2 + ((yy - h * 0.38) / (h * 0.75)) ** 2)
    d = np.clip(d, 0, 1) ** 1.4
    c0 = np.array([248, 242, 232], np.float32); c1 = np.array([228, 213, 190], np.float32)
    bg = c0[None, None, :] * (1 - d[..., None]) + c1[None, None, :] * d[..., None]
    return Image.fromarray(bg.astype(np.uint8), "RGB")


def cutout_on_cream(img_bgr, name, height_frac=0.9, top_pad=None):
    rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)
    cut = remove(Image.fromarray(rgb), session=session, alpha_matting=True,
                 alpha_matting_foreground_threshold=235, alpha_matting_background_threshold=15,
                 alpha_matting_erode_size=8, post_process_mask=True)
    a = np.array(cut)[..., 3]
    ys, xs = np.where(a > 12)
    cut = cut.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    W, H = 960, 1200
    bg = backdrop(W, H)
    k = (H * height_frac) / cut.height
    if cut.width * k > W * 0.9: k = W * 0.9 / cut.width
    cut = cut.resize((int(cut.width * k), int(cut.height * k)), Image.LANCZOS)
    cut = cut.filter(ImageFilter.UnsharpMask(radius=1.2, percent=45, threshold=2))
    x = (W - cut.width) // 2
    y = H - cut.height if top_pad is None else int(H * top_pad)
    # ombre douce de contact pour asseoir le sujet
    sh = Image.new("L", (W, H), 0)
    sh.paste(cut.split()[3].point(lambda v: int(v * 0.32)), (x + 10, y + 14))
    sh = sh.filter(ImageFilter.GaussianBlur(22))
    dark = Image.new("RGB", (W, H), (120, 90, 60))
    bg = Image.composite(dark, bg, sh)
    bg.paste(cut, (x, y), cut)
    bg.save(os.path.join(OUT, name + ".webp"), "WEBP", quality=86, method=6)
    return bg


def detail(img_bgr, name):
    """Gros plan (lace, bonnet) : la photo est conservée telle quelle, agrandie, et présentée
    comme un tirage aux coins arrondis sur le fond crème (format 4:5 commun à toutes les vues)."""
    up = cv2.cvtColor(upscale(img_bgr), cv2.COLOR_BGR2RGB)
    ph = Image.fromarray(up)
    W, H = 960, 1200
    bg = backdrop(W, H)
    k = min(W * 0.84 / ph.width, H * 0.7 / ph.height)
    ph = ph.resize((int(ph.width * k), int(ph.height * k)), Image.LANCZOS)
    ph = ph.filter(ImageFilter.UnsharpMask(radius=1.2, percent=40, threshold=2))
    m = Image.new("L", ph.size, 0)
    from PIL import ImageDraw
    ImageDraw.Draw(m).rounded_rectangle([0, 0, ph.width - 1, ph.height - 1], radius=28, fill=255)
    x, y = (W - ph.width) // 2, (H - ph.height) // 2
    sh = Image.new("L", (W, H), 0); sh.paste(m.point(lambda v: int(v * .35)), (x + 8, y + 18))
    sh = sh.filter(ImageFilter.GaussianBlur(26))
    bg = Image.composite(Image.new("RGB", (W, H), (110, 82, 55)), bg, sh)
    bg.paste(ph, (x, y), m)
    bg.save(os.path.join(OUT, name + ".webp"), "WEBP", quality=86, method=6)


def clone_patch(img, rect, src_dy):
    """Recouvre un texte en recopiant la texture voisine (décalée de src_dy lignes), bords fondus."""
    x0, y0, x1, y1 = rect
    out = img.astype(np.float32)
    patch = img[y0 + src_dy:y1 + src_dy, x0:x1].astype(np.float32)
    h, w = y1 - y0, x1 - x0
    fy = np.minimum(np.arange(h) + 1, np.arange(h)[::-1] + 1) / 3.0
    fx = np.minimum(np.arange(w) + 1, np.arange(w)[::-1] + 1) / 10.0
    a = np.clip(np.minimum(fy[:, None], fx[None, :]), 0, 1)[..., None]
    out[y0:y1, x0:x1] = patch * a + out[y0:y1, x0:x1] * (1 - a)
    return out.astype(np.uint8)


ONLY = set(filter(None, os.environ.get("ONLY", "").split(",")))
want = lambda n: not ONLY or n in ONLY


def erase_rect(img, rect):
    """Efface un texte posé sur une zone unie (ici la lace couleur peau) par reconstruction."""
    mask = np.zeros(img.shape[:2], np.uint8)
    x0, y0, x1, y1 = rect; mask[y0:y1, x0:x1] = 255
    return cv2.inpaint(img, mask, 9, cv2.INPAINT_TELEA)


L, WW, LG = load("lisse"), load("ww"), load("long")

# --- Bob lisse 13x4 : mannequin de profil (au-dessus du badge de densité) + 2 gros plans
if want("bob-lisse"): cutout_on_cream(upscale(crop(L, (519, 120, 800, 638))), "bob-lisse", 0.93)
if want("bob-lisse-lace"):
    lace = crop(L, (260, 182, 513, 310))           # sous le mot « Upgrade »
    lace = clone_patch(lace, (72, 72, 240, 102), 26)  # « Small knots » recouvert par la lace voisine
    detail(lace, "bob-lisse-lace")
if want("bob-lisse-bonnet"): detail(crop(L, (260, 517, 513, 660)), "bob-lisse-bonnet")

# --- Bob Water Wave glueless : 4 couleurs, vues de profil (rangée du haut, sans prix)
for i, nm in enumerate(["noir", "brun-4", "bordeaux-99j", "meche-p4-27"]):
    if want(f"bob-water-wave-{nm}"): cutout_on_cream(upscale(crop(WW, (i * 200 + 3, 152, i * 200 + 197, 413))), f"bob-water-wave-{nm}", 0.9)

# --- Longue 26" : 4 textures vues de dos (entre l'étiquette et le badge de prix) + 2 gros plans
for i, (nm, top) in enumerate([("lisse", 436), ("body-wave", 436), ("water-wave", 486), ("jerry-curly", 486)]):
    if not want(f"longue-26-{nm}"): continue
    t = crop(LG, (i * 200 + 3, top, i * 200 + 197, 766))
    if top < 480:   # l'étiquette ST/BW est au-dessus de la tête : on l'efface avant le détourage
        t = erase_text(t, [(0, 0, 194, 46)], lambda r, g, b, h: (r > 150) & ((r - g) > 40))
    cutout_on_cream(upscale(t), f"longue-26-{nm}", 0.92)
if want("longue-26-lace"): detail(crop(LG, (268, 135, 535, 343)), "longue-26-lace")
if want("longue-26-bonnet"): detail(crop(LG, (542, 135, 800, 280)), "longue-26-bonnet")   # au-dessus du marquage « 13x4 »
print("ok", sorted(os.listdir(OUT)))
