"""Maison Tonkin — logo generator.

Builds every logo file from the Cormorant Garamond outlines (text converted to vector paths,
so the files render identically everywhere, without the font installed).

Usage: python3 logo.py FONT_DIR OUT_DIR
"""
import io, json, os, sys
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import cairosvg
from PIL import Image

FONT_DIR, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)

BROWN, GOLD, CREAM, GOLD_LT, NOIR, CREAM_BG = "#2a1d14", "#a97c50", "#f6eee2", "#d9ab74", "#171310", "#faf6f0"


class Face:
    def __init__(self, woff2):
        f = TTFont(woff2); f.flavor = None
        buf = io.BytesIO(); f.save(buf); data = buf.getvalue()
        self.tt = TTFont(io.BytesIO(data))
        self.gs = self.tt.getGlyphSet()
        self.upem = self.tt["head"].unitsPerEm
        self.hbfont = hb.Font(hb.Face(hb.Blob(data)))
        self.order = self.tt.getGlyphOrder()

    def shape(self, text, size, tracking=0.0):
        buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
        hb.shape(self.hbfont, buf, {"kern": True, "liga": False})
        s = size / self.upem
        glyphs, x = [], 0.0
        n = len(buf.glyph_infos)
        for i, (info, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
            glyphs.append((self.order[info.codepoint], x + pos.x_offset * s))
            x += pos.x_advance * s + (tracking * size if i < n - 1 else 0)
        return glyphs, x

    def path(self, text, size, x0, baseline, tracking=0.0):
        glyphs, w = self.shape(text, size, tracking)
        s = size / self.upem
        pen = SVGPathPen(self.gs, ntos=lambda v: ("%.2f" % v).rstrip("0").rstrip("."))
        for name, gx in glyphs:
            self.gs[name].draw(TransformPen(pen, (s, 0, 0, -s, x0 + gx, baseline)))
        return pen.getCommands(), w

    def bbox(self, text, size):
        """ink bounds (xmin, ymin_from_baseline_up, xmax, ymax) in px at this size"""
        from fontTools.pens.boundsPen import BoundsPen
        glyphs, w = self.shape(text, size)
        s = size / self.upem
        bp = BoundsPen(self.gs)
        for name, gx in glyphs:
            self.gs[name].draw(TransformPen(bp, (s, 0, 0, s, gx, 0)))
        return bp.bounds, w


serif = Face(os.path.join(FONT_DIR, "cormorant-garamond-latin-500-normal.woff2"))
serif_b = Face(os.path.join(FONT_DIR, "cormorant-garamond-latin-600-normal.woff2"))


import math
_mask_n = [0]


def strand_path(cx, y0, half, amp, thick):
    """A tapered hair strand: an S-curve whose width swells in the middle and fades to a point."""
    n = 64
    pts = []
    for i in range(n + 1):
        t = i / n
        x = cx - half + 2 * half * t
        y = y0 - amp * math.sin(2 * math.pi * t) * (0.55 + 0.45 * t)
        dx = 2 * half / n
        dy = -amp * (2 * math.pi / n) * math.cos(2 * math.pi * t) * (0.55 + 0.45 * t)
        L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
        w = thick * (math.sin(math.pi * t) ** 0.9) / 2
        pts.append((x, y, nx, ny, w))
    top = [f"{x + nx * w:.2f} {y + ny * w:.2f}" for x, y, nx, ny, w in pts]
    bot = [f"{x - nx * w:.2f} {y - ny * w:.2f}" for x, y, nx, ny, w in reversed(pts)]
    return "M" + " L".join(top + bot) + "Z"


def emblem(cx, cy, r, ink, gold, ring=True, strand=True, knock=True):
    """MT monogram: M in ink, a taller T in gold whose bar floats above the M and whose stem
    passes through it (with a fine gap cut around the T), inside a double ring, over a hair strand."""
    parts = []
    if ring:
        parts.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="{gold}" stroke-width="{r*0.024:.2f}"/>')
        parts.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r*0.9:.2f}" fill="none" stroke="{gold}" stroke-width="{r*0.011:.2f}"/>')
    msize = r * (0.98 if ring else 1.2)
    tsize = msize * 1.34
    (mxmin, mymin, mxmax, mymax), _ = serif_b.bbox("M", msize)
    (txmin, tymin, txmax, tymax), _ = serif_b.bbox("T", tsize)
    top_extent = tymax                      # T is the tallest letter
    bottom_extent = r * 0.24 if strand else 0
    base = cy + (top_extent - bottom_extent) / 2
    mx = cx - (mxmin + mxmax) / 2
    tx = cx - (txmin + txmax) / 2
    dm, _ = serif_b.path("M", msize, mx, base)
    dt, _ = serif_b.path("T", tsize, tx, base)
    if knock:
        _mask_n[0] += 1
        mid = f"mtk{_mask_n[0]}"
        gap = r * 0.05
        parts.append(f'<defs><mask id="{mid}" maskUnits="userSpaceOnUse" x="{cx-r*1.2:.2f}" y="{cy-r*1.2:.2f}" width="{r*2.4:.2f}" height="{r*2.4:.2f}">'
                     f'<rect x="{cx-r*1.2:.2f}" y="{cy-r*1.2:.2f}" width="{r*2.4:.2f}" height="{r*2.4:.2f}" fill="#fff"/>'
                     f'<path d="{dt}" fill="#000" stroke="#000" stroke-width="{gap:.2f}" stroke-linejoin="round"/></mask></defs>')
        parts.append(f'<path d="{dm}" fill="{ink}" mask="url(#{mid})"/>')
    else:
        parts.append(f'<path d="{dm}" fill="{ink}"/>')
    parts.append(f'<path d="{dt}" fill="{gold}"/>')
    if strand:
        parts.append(f'<path d="{strand_path(cx, base + r * 0.15, r * 0.6, r * 0.07, r * 0.05)}" fill="{gold}"/>')
    return "\n  ".join(parts)


def wordmark(x0, baseline, size, ink, tracking=0.2):
    d, w = serif.path("MAISON TONKIN", size, x0, baseline, tracking)
    return f'<path d="{d}" fill="{ink}"/>', w


def svg(w, h, body, bg=None):
    rect = f'<rect width="{w}" height="{h}" fill="{bg}"/>\n  ' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}">\n'
            f'  <title>Maison Tonkin</title>\n  {rect}{body}\n</svg>\n')


def lockups(ink, gold):
    out = {}
    # horizontal: emblem + wordmark
    R = 48; pad = 6; size = 46
    (bx0, by0, bx1, by1), _ = serif.bbox("M", size)
    cap = by1
    ex = pad + R; ey = pad + R
    em = emblem(ex, ey, R, ink, gold)
    gap = 26
    wm, ww = wordmark(ex + R + gap, ey + cap / 2, size, ink)
    W = ex + R + gap + ww + pad; H = 2 * R + 2 * pad
    out["horizontal"] = (W, H, em + "\n  " + wm)
    # stacked: emblem above, wordmark below
    R2 = 62; size2 = 40
    _, ww2 = serif.shape("MAISON TONKIN", size2, 0.2)
    W2 = max(2 * R2, ww2) + 2 * pad
    em2 = emblem(W2 / 2, pad + R2, R2, ink, gold)
    (_, _, _, cap2), _ = serif.bbox("M", size2)
    base2 = pad + 2 * R2 + 30 + cap2
    wm2, _ = wordmark((W2 - ww2) / 2, base2, size2, ink)
    rule_y = base2 + 18
    rule = f'<path d="M{W2/2-34:.2f} {rule_y:.2f} H{W2/2+34:.2f}" stroke="{gold}" stroke-width="1.2"/>'
    out["vertical"] = (W2, rule_y + pad + 4, em2 + "\n  " + wm2 + "\n  " + rule)
    # monogram alone
    R3 = 60
    out["monogramme"] = (2 * R3 + 2 * pad, 2 * R3 + 2 * pad, emblem(R3 + pad, R3 + pad, R3, ink, gold))
    # wordmark alone
    size4 = 48; (_, _, _, cap4), _ = serif.bbox("M", size4)
    wm4, ww4 = wordmark(pad, pad + cap4, size4, ink)
    out["logotype"] = (ww4 + 2 * pad, cap4 + 2 * pad + 2, wm4)
    return out


files = []
for variant, ink, gold, bg in (("", BROWN, GOLD, CREAM_BG), ("-clair", CREAM, GOLD_LT, NOIR)):
    for kind, (W, H, body) in lockups(ink, gold).items():
        name = f"maison-tonkin-{kind}{variant}"
        open(f"{OUT}/{name}.svg", "w").write(svg(W, H, body))
        scale = {"vertical": 4, "monogramme": 12}.get(kind, 5)
        cairosvg.svg2png(bytestring=svg(W, H, body).encode(), write_to=f"{OUT}/{name}-transparent.png", output_width=int(W * scale))
        # solid background: generous margin around the mark
        m = max(W, H) * 0.18
        solid = svg(W + 2 * m, H + 2 * m, f'<g transform="translate({m:.2f},{m:.2f})">\n  {body}\n  </g>', bg=bg)
        cairosvg.svg2png(bytestring=solid.encode(), write_to=f"{OUT}/{name}-fond-{'creme' if not variant else 'brun'}.png", output_width=int((W + 2 * m) * scale))
        files.append(name)

# favicon: gold MT on deep brown, no ring (legible at 16 px)
fav_body = (f'<rect width="64" height="64" rx="14" fill="{NOIR}"/>\n  ' + emblem(32, 32, 30, CREAM, GOLD_LT, ring=False, strand=False, knock=False))
fav = svg(64, 64, fav_body)
open(f"{OUT}/favicon.svg", "w").write(fav)
for px in (32, 180, 192, 512):
    cairosvg.svg2png(bytestring=fav.encode(), write_to=f"{OUT}/favicon-{px}.png", output_width=px)
Image.open(f"{OUT}/favicon-512.png").save(f"{OUT}/favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])

# inline versions for the page: currentColor for the ink, a CSS variable for the gold
def inline(kind):
    W, H, body = lockups("currentColor", "var(--logo-gold)")[kind]
    return W, H, body
json.dump({k: inline(k) for k in ("horizontal", "monogramme")}, open(f"{OUT}/../.logo-inline.json", "w"))
json.dump({"favicon": fav}, open(f"{OUT}/../.favicon.json", "w"))
print("ok", files)
