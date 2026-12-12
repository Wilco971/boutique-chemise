#!/usr/bin/env python3
"""Générateur des vectoriels packaging GUMBOUM (pots 60 gummies, marché US).
Gabarit standard provisoire : étiquette 200 x 100 mm (à ajuster aux dimensions
confirmées par ZOOMSHEAL). Valeurs nutritionnelles en TBD : aucun chiffre inventé.
"""
import os

OUT = os.path.expanduser("~/workspace/ecommerce-1688/packaging-vectoriels")
os.makedirs(OUT, exist_ok=True)
os.makedirs(os.path.join(OUT, "apercus"), exist_ok=True)

TURQUOISE = "#0FB5AE"
FONT_LOGO = "'Baloo 2','Arial Rounded MT Bold',sans-serif"
FONT_BODY = "'DejaVu Sans',sans-serif"

FORMULAS = {
    "beaute": {
        "file": "etiquette-gumboum-beaute",
        "name": "BEAUTÉ",
        "grad_top": "#FFE7DB",
        "grad_mid": "#FFB9A8",
        "grad_bottom": "#FF7E95",
        "pill": "#C2335C",
        "bears_pale": "#FFD9E0",
        "gummies": ["#F0567A", "#FF8FA3", "#0FB5AE", "#FFB3C1", "#E8436B"],
        "rows": [
            ("Calories", "TBD", ""),
            ("Total Carbohydrate", "TBD", "TBD"),
            ("Total Sugars", "TBD", ""),
            ("Biotin", "TBD mcg", "TBD"),
            ("Zinc", "TBD mg", "TBD"),
        ],
        "use": ["SUGGESTED USE: Adults chew 2 gummies daily,", "with or without food."],
        "footnote": "* Percent Daily Values are based on a 2,000 calorie diet.",
    },
    "sommeil": {
        "file": "etiquette-gumboum-sommeil",
        "name": "SOMMEIL",
        "grad_top": "#9A83CC",
        "grad_mid": "#6A4FB0",
        "grad_bottom": "#3A2568",
        "pill": "#241647",
        "bears_pale": "#CDBCF2",
        "gummies": ["#5B439B", "#8A6FC0", "#0FB5AE", "#B9A7E0", "#3A2568"],
        "rows": [
            ("Calories", "TBD", ""),
            ("Total Carbohydrate", "TBD", "TBD"),
            ("Total Sugars", "TBD", ""),
            ("Melatonin", "TBD mg", "†"),
        ],
        "use": ["SUGGESTED USE: Adults chew 2 gummies", "30 minutes before bedtime."],
        "footnote": "† Daily Value not established.",
    },
    "energie": {
        "file": "etiquette-gumboum-energie",
        "name": "ÉNERGIE",
        "grad_top": "#FFE9A8",
        "grad_mid": "#FFC93C",
        "grad_bottom": "#FF8A1E",
        "pill": "#C25E00",
        "bears_pale": "#FFE7A8",
        "gummies": ["#FF8A1E", "#FFC93C", "#0FB5AE", "#FF6B35", "#FFD93B"],
        "rows": [
            ("Calories", "TBD", ""),
            ("Total Carbohydrate", "TBD", "TBD"),
            ("Total Sugars", "TBD", ""),
            ("Vitamin B6", "TBD mg", "TBD"),
            ("Vitamin B12", "TBD mcg", "TBD"),
        ],
        "use": ["SUGGESTED USE: Adults chew 2 gummies daily,", "preferably in the morning."],
        "footnote": "* Percent Daily Values are based on a 2,000 calorie diet.",
    },
}


def gummybear(x, y, s, color, detail=True, opacity=1.0):
    """Nounours (gummy bear) : silhouette vectorielle, centré en (x, y), échelle s."""
    parts = [
        f'<g transform="translate({x},{y}) scale({s})" fill="{color}" opacity="{opacity}">',
        '<circle cx="-25" cy="-46" r="12"/><circle cx="25" cy="-46" r="12"/>',
        '<circle cx="0" cy="-30" r="25"/>',
        '<ellipse cx="-36" cy="2" rx="11" ry="22" transform="rotate(18 -36 2)"/>',
        '<ellipse cx="36" cy="2" rx="11" ry="22" transform="rotate(-18 36 2)"/>',
        '<ellipse cx="0" cy="20" rx="31" ry="36"/>',
        '<ellipse cx="-19" cy="56" rx="14" ry="10"/><ellipse cx="19" cy="56" rx="14" ry="10"/>',
    ]
    if detail:
        parts += [
            '<ellipse cx="0" cy="24" rx="17" ry="23" fill="#FFFFFF" opacity="0.28"/>',
            '<ellipse cx="0" cy="-22" rx="11" ry="8" fill="#FFFFFF" opacity="0.38"/>',
            '<ellipse cx="0" cy="-26" rx="4.5" ry="3.2" fill="#000000" opacity="0.22"/>',
        ]
    parts.append("</g>")
    return "".join(parts)


def rays(cx, cy):
    parts = [f'<g transform="translate({cx},{cy})">']
    for i in range(36):
        parts.append(
            f'<polygon points="0,0 -6,-470 6,-470" fill="#FFFFFF" opacity="0.08" '
            f'transform="rotate({i * 10})"/>'
        )
    parts.append("</g>")
    return "".join(parts)


def panneau_dos(f):
    f = dict(f, slug=f["file"].replace("etiquette-gumboum-", ""))
    """Panneau dos (Supplement Facts US), dessiné centré sur x=0 (largeur 670),
    pour être placé sur le raccord arrière de l'étiquette."""
    rows = []
    y = 392
    for label, value, dv in f["rows"]:
        rows.append(
            f'<line x1="-300" y1="{y - 30}" x2="300" y2="{y - 30}" stroke="#111111" stroke-width="1.5"/>'
            f'<text x="-280" y="{y}" font-family="{FONT_BODY}" font-size="24" fill="#111111">{label}</text>'
        )
        if value:
            rows.append(
                f'<text x="130" y="{y}" font-family="{FONT_BODY}" font-size="24" fill="#111111" text-anchor="end">{value}</text>'
            )
        if dv:
            rows.append(
                f'<text x="277" y="{y}" font-family="{FONT_BODY}" font-size="24" fill="#111111" text-anchor="end">{dv}</text>'
            )
        y += 40
    return f"""
<g id="dos-{f["slug"]}">
<rect x="-335" y="44" width="670" height="908" rx="28" fill="#FFFBF4" stroke="#E3D9CB" stroke-width="2"/>
<rect x="-150" y="72" width="300" height="54" rx="27" fill="{f["pill"]}"/>
<text x="0" y="108" font-family="{FONT_LOGO}" font-weight="800" font-size="28" fill="#FFFFFF" text-anchor="middle" letter-spacing="4">{f["name"]}</text>
<rect x="-300" y="156" width="600" height="476" fill="#FFFFFF" stroke="#111111" stroke-width="3"/>
<text x="-280" y="212" font-family="{FONT_BODY}" font-weight="bold" font-size="40" fill="#111111">Supplement Facts</text>
<rect x="-300" y="226" width="600" height="10" fill="#111111"/>
<text x="-280" y="266" font-family="{FONT_BODY}" font-size="25" fill="#111111">Serving Size</text>
<text x="277" y="266" font-family="{FONT_BODY}" font-size="25" fill="#111111" text-anchor="end">2 Gummies</text>
<text x="-280" y="300" font-family="{FONT_BODY}" font-size="25" fill="#111111">Servings Per Container</text>
<text x="277" y="300" font-family="{FONT_BODY}" font-size="25" fill="#111111" text-anchor="end">30</text>
<line x1="-300" y1="312" x2="300" y2="312" stroke="#111111" stroke-width="5"/>
<text x="-280" y="342" font-family="{FONT_BODY}" font-weight="bold" font-size="20" fill="#111111">Amount Per Serving</text>
<text x="277" y="342" font-family="{FONT_BODY}" font-weight="bold" font-size="20" fill="#111111" text-anchor="end">% Daily Value</text>
<line x1="-300" y1="354" x2="300" y2="354" stroke="#111111" stroke-width="2"/>
{''.join(rows)}
<text x="-280" y="606" font-family="{FONT_BODY}" font-size="15.5" fill="#111111">{f["footnote"]}</text>
<text x="-300" y="676" font-family="{FONT_BODY}" font-size="19" fill="#333333">{f["use"][0]}</text>
<text x="-300" y="704" font-family="{FONT_BODY}" font-size="19" fill="#333333">{f["use"][1]}</text>
<text x="-300" y="742" font-family="{FONT_BODY}" font-size="16" fill="#333333">WARNING: Keep out of reach of children.</text>
<text x="-300" y="766" font-family="{FONT_BODY}" font-size="16" fill="#333333">Do not use if seal is broken.</text>
<text x="-300" y="802" font-family="{FONT_BODY}" font-size="13" fill="#555555">These statements have not been evaluated by the Food and Drug Administration.</text>
<text x="-300" y="823" font-family="{FONT_BODY}" font-size="13" fill="#555555">This product is not intended to diagnose, treat, cure, or prevent any disease.</text>
<text x="-300" y="866" font-family="{FONT_BODY}" font-size="17" fill="#333333">Distributed by GUMBOUM</text>
<text x="-300" y="892" font-family="{FONT_BODY}" font-size="17" fill="#333333">gumboum.com</text>
<rect x="90" y="838" width="210" height="84" fill="#FFFFFF" stroke="#999999" stroke-width="2" stroke-dasharray="8 6"/>
<text x="195" y="886" font-family="{FONT_BODY}" font-size="17" fill="#999999" text-anchor="middle">BARCODE TBD</text>
</g>"""


def label_svg(f):
    """Étiquette complète : la face avant est l'illustration d'origine du site
    (texture officielle, nounours inclus, intégrée en haute résolution) ;
    le panneau Supplement Facts est posé sur le raccord arrière."""
    import base64
    import cairosvg

    slug = f["file"].replace("etiquette-gumboum-", "")
    tex_path = os.path.join(OUT, "refs-site", f"etiquette-{slug}-source.png")
    with open(tex_path, "rb") as fh:
        tex_b64 = base64.b64encode(fh.read()).decode()
    dos = panneau_dos(f)
    # Aperçu du dos seul (le panneau est coupé en deux par le raccord dans le fichier complet)
    dos_svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="700" height="1000" '
        f'viewBox="-350 0 700 1000"><rect x="-350" y="0" width="700" height="1000" '
        f'fill="#F8F4EE"/>{dos}</svg>'
    )
    cairosvg.svg2png(
        bytestring=dos_svg.encode(),
        write_to=os.path.join(OUT, "apercus", f"dos-{slug}.png"),
        output_width=700,
    )
    # Aperçu de lecture (NE PAS IMPRIMER) : même étiquette pivotée d'un quart
    # de tour pour montrer la face avant (à gauche) et le dos entier (à droite)
    # sans la coupure du raccord. Le fichier d'impression, lui, garde le
    # raccord au centre du dos, comme il se doit sur le pot.
    lecture_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="2000" height="1000" viewBox="0 0 2000 1000">
<defs>{dos}<clipPath id="clip-lecture"><rect x="0" y="0" width="2000" height="1000"/></clipPath></defs>
<g clip-path="url(#clip-lecture)">
<image x="-500" y="0" width="2000" height="1000" preserveAspectRatio="none" xlink:href="data:image/png;base64,{tex_b64}"/>
<image x="1500" y="0" width="2000" height="1000" preserveAspectRatio="none" xlink:href="data:image/png;base64,{tex_b64}"/>
<use href="#dos-{slug}" x="1500"/>
</g>
<text x="1000" y="985" font-family="'DejaVu Sans',sans-serif" font-weight="bold" font-size="26" fill="#C0392B" text-anchor="middle">APERÇU DE LECTURE — NE PAS IMPRIMER (valeurs TBD)</text>
</svg>"""
    cairosvg.svg2png(
        bytestring=lecture_svg.encode(),
        write_to=os.path.join(OUT, "apercus", f"lecture-{slug}.png"),
        output_width=1600,
    )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="200mm" height="100mm" viewBox="0 0 2000 1000">
<title>GUMBOUM — Étiquette {f["name"]} (avant : illustration du site ; dos : Supplement Facts US)</title>
<defs>
{dos}
<clipPath id="clip"><rect x="0" y="0" width="2000" height="1000"/></clipPath>
</defs>
<image x="0" y="0" width="2000" height="1000" preserveAspectRatio="none" xlink:href="data:image/png;base64,{tex_b64}"/>
<g clip-path="url(#clip)">
<use href="#dos-{slug}"/>
<use href="#dos-{slug}" x="2000"/>
</g>
</svg>
"""


def logo_svg():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160mm" height="80mm" viewBox="0 0 1600 800">
<text x="800" y="300" font-family="{FONT_LOGO}" font-weight="800" font-size="215" fill="{TURQUOISE}" text-anchor="middle" letter-spacing="2">GUMBOUM</text>
<rect x="0" y="420" width="1600" height="380" fill="{TURQUOISE}"/>
<text x="800" y="690" font-family="{FONT_LOGO}" font-weight="800" font-size="215" fill="#FFFFFF" text-anchor="middle" letter-spacing="2">GUMBOUM</text>
</svg>'''


def caps_svg():
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="150mm" height="50mm" viewBox="0 0 1500 500">']
    for i, key in enumerate(["beaute", "sommeil", "energie"]):
        f = FORMULAS[key]
        cx = 250 + i * 500
        parts.append(f'<circle cx="{cx}" cy="250" r="225" fill="{f["grad_bottom"]}"/>')
        parts.append(f'<circle cx="{cx}" cy="250" r="225" fill="none" stroke="{f["pill"]}" stroke-width="6"/>')
        parts.append(
            f'<text x="{cx}" y="272" font-family="{FONT_LOGO}" font-weight="800" font-size="72" '
            f'fill="#FFFFFF" text-anchor="middle" letter-spacing="1">GUMBOUM</text>'
        )
    parts.append("</svg>")
    return "".join(parts)


WATERMARK = (
    '<text x="1000" y="520" font-family="\'DejaVu Sans\',sans-serif" font-weight="bold" '
    'font-size="120" fill="#FF0000" opacity="0.20" text-anchor="middle" '
    'transform="rotate(-12 1000 520)">DRAFT — VALUES TBD</text>'
)

import cairosvg

for key, f in FORMULAS.items():
    svg = label_svg(f)
    path = os.path.join(OUT, f["file"] + ".svg")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(svg)
    preview = svg.replace("</svg>", WATERMARK + "</svg>")
    cairosvg.svg2png(bytestring=preview.encode(), write_to=os.path.join(OUT, "apercus", f["file"] + ".png"), output_width=1400)
    cairosvg.svg2pdf(bytestring=svg.encode(), write_to=os.path.join(OUT, "apercus", f["file"] + ".pdf"))
    print("OK", path)

for name, svg in [("gumboum-logo", logo_svg()), ("gumboum-bouchons", caps_svg())]:
    path = os.path.join(OUT, name + ".svg")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "apercus", name + ".png"), output_width=1200)
    cairosvg.svg2pdf(bytestring=svg.encode(), write_to=os.path.join(OUT, "apercus", name + ".pdf"))
    print("OK", path)
