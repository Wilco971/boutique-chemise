#!/usr/bin/env python3
"""Génère la fiche produit US (gummies.html) en HTML statique complet.

Exigence n°1 du prompt n°10 (audit SEO) : les 3 formules, tous les packs et tous les prix sont
écrits dans le HTML servi ; le JavaScript ne sert qu'aux interactions et au panier.

    python3 outils/generer_us.py          (depuis la racine du dépôt)

Les données (formules, textes, prix) sont ci-dessous ; la mise en page, le CSS, les sections fixes
et le JavaScript sont dans outils/gabarit-gummies.html. Prix = grille USD PROVISOIRE du prompt n°7,
à valider par Wilco. Ne rien inventer : aucun avis, aucune note, aucun chiffre non fourni.
"""
import html
import json
import pathlib

RACINE = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://wilco971.github.io/boutique-chemise/"

# ---- Grille USD provisoire (prompt n°7) : totaux par pack, achat unique et abonnement (-15 %)
PACKS = [
    {"n": 1, "unique": 24.90, "abo": 21.16},
    {"n": 2, "unique": 44.90, "abo": 38.16},
    {"n": 3, "unique": 59.90, "abo": 50.91},
]
PRIX_UNITAIRE = 24.90          # 1 pot en achat unique : référence des prix barrés (n × 24,90)
PRIX_SACHET = 19.90

# ---- Formules (textes : prompt n°7 et textes existants de la boutique, traduits)
FORMULES = [
    {
        "k": "beauty", "fichier": "beaute", "nom": "Beauty",
        "c": "#ff4f7a", "cd": "#c8284f", "ac": "#b8234a",
        "titre": "Beauty Gummies with Biotin &amp; Zinc",
        "desc": "Biotin and zinc in a coral, pectin-based vegan gummy. Jar of 60 gummies.",
        "jsonld": "Pectin-based gummies with biotin and zinc. Jar of 60 gummies.",
        "h1a": "Beauty also", "h1b": "starts from within", "sous": "Delicious coral gummies",
        "ingr": "Biotin &amp; zinc", "couleur": "coral",
        "compo": "Biotin, zinc, fruit pectin (plant-based gelling agent), flavors, colors from natural sources.",
        "probleme": "Dull hair, tired-looking skin, nails that keep breaking — the morning mirror shows it before anyone else does.",
        "reponse": "Beauty also starts from within. Two fruity gummies a day: a pleasure ritual that fits right into your routine. No capsules, no hassle.",
        "bienfaits": ["Biotin helps support healthy hair and skin.", "Zinc supports healthy-looking skin and strong nails."],
    },
    {
        "k": "sleep", "fichier": "sommeil", "nom": "Sleep",
        "c": "#6a24e0", "cd": "#1b0750", "ac": "#6a24e0",
        "titre": "Sleep Gummies, Your Evening Ritual",
        "desc": "The evening formula, in a deep-purple gummy. Jar of 60 gummies.",
        "jsonld": "Evening-formula pectin-based gummies with melatonin. Jar of 60 gummies.",
        "h1a": "A simple ritual", "h1b": "to end the day", "sous": "Delicious deep-purple gummies",
        "ingr": "With melatonin", "couleur": "deep-purple",
        "compo": "",
        "probleme": "The day is over, but your mind keeps spinning — and sleep takes its time coming.",
        "reponse": "One gummy as part of your evening wind-down, right when the screens go off: a simple ritual that marks the end of the day.",
        "bienfaits": ["Melatonin helps you fall asleep faster and supports restful sleep."],
    },
    {
        "k": "energy", "fichier": "energie", "nom": "Energy",
        "c": "#ff8a00", "cd": "#c85000", "ac": "#a84300",
        "titre": "Energy Gummies, Your Morning Boost",
        "desc": "The morning formula, in a bright-orange gummy. Jar of 60 gummies.",
        "jsonld": "Morning-formula pectin-based gummies with B vitamins. Jar of 60 gummies.",
        "h1a": "A fruity boost,", "h1b": "day after day", "sous": "Delicious bright-orange gummies",
        "ingr": "With B vitamins", "couleur": "bright-orange",
        "compo": "",
        "probleme": "The 3 p.m. slump. Mornings when the engine takes forever to start.",
        "reponse": "The morning (or afternoon) gummy: a fruity boost that's easy to keep up, day after day.",
        "bienfaits": ["B vitamins support energy production and help reduce everyday fatigue."],
    },
]

usd = lambda v: f"${v:,.2f}"
esc = html.escape

ICO = {
    "coeur": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="M12 20s-7.5-4.6-7.5-10.4A4.1 4.1 0 0 1 12 7.3a4.1 4.1 0 0 1 7.5 2.3C19.5 15.4 12 20 12 20z"/></svg>',
    "feuille": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20c9 0 16-6 16-16C11 4 4 10 4 20z"/><path d="M4 20l9-9M8 12c2 .2 3.6 1 4.6 2.4"/></svg>',
    "gelule": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><rect x="3.5" y="8.5" width="17" height="7" rx="3.5" transform="rotate(-40 12 12)"/><path d="M4 4l16 16"/></svg>',
    "fiole": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 3h6M10 3v6.2L4.8 18a2 2 0 0 0 1.7 3h11a2 2 0 0 0 1.7-3L14 9.2V3"/><path d="M7.5 15h9"/></svg>',
    "verre": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 4h12l-1.6 16H7.6z"/><path d="M3 3l18 18"/></svg>',
    "pause": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M10 9v6M14 9v6"/></svg>',
    "play": '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M3 2v8l7-4z" fill="currentColor"/></svg>',
    "coche": '<svg viewBox="0 0 26 26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="13" cy="13" r="11"/><path d="M8.3 13.4l3.2 3.2 6.2-6.6"/></svg>',
    "camion": '<svg viewBox="0 0 32 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 5h17v12H2zM19 9h6l4 4.5V17H19z"/><circle cx="8" cy="18.5" r="2.3"/><circle cx="24" cy="18.5" r="2.3"/></svg>',
    "cadeau": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="11" width="24" height="6" rx="1"/><path d="M6 17v11h20V17M16 11v17M16 11c-3-6-10-5-8-1s8 1 8 1zM16 11c3-6 10-5 8-1s-8 1-8 1z"/></svg>',
    "etoile": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 16.9 6.3 20l1.2-6.4L2.8 9.2l6.4-.8z"/></svg>',
    "panier": '<svg viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 4h4l3 14h13l3-10H8"/><circle cx="11" cy="23" r="1.8"/><circle cx="20" cy="23" r="1.8"/></svg>',
    "gauche": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>',
    "droite": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>',
}


def barre(v):
    return f'<s><span class="sr">instead of </span>{usd(v)}</s>'


def article(f):
    k, fi, nom = f["k"], f["fichier"], f["nom"]
    lazy = '' if k == "beauty" else ' loading="lazy"'   # formules masquées au chargement : images chargées à l'affichage
    gm = lambda x, y, r, w: f'<img class="ph-gm" src="assets/web/gummy-{fi}.webp" alt="" width="240" height="370"{lazy} style="left:{x}%;bottom:{y}%;rotate:{r}deg;width:{w}%">'
    badge = (f'<svg class="ph-badge" viewBox="0 0 140 140" aria-hidden="true"><circle cx="70" cy="70" r="66" fill="#fff"/>'
             f'<circle cx="70" cy="70" r="58" fill="none" stroke="{f["ac"]}" stroke-width="1.5"/><defs><path id="bc-{k}" d="M70 70m-46 0a46 46 0 1 1 92 0a46 46 0 1 1-92 0"/></defs>'
             f'<text font-family="Outfit, sans-serif" font-weight="800" font-size="15" letter-spacing="2.4" fill="{f["ac"]}"><textPath href="#bc-{k}" textLength="284" lengthAdjust="spacing">NEW • GUMBOUM • NEW • GUMBOUM • </textPath></text>'
             f'<image href="assets/web/gummy-{fi}.webp" x="50" y="44" width="40" height="52"/></svg>')
    tuiles = [(ICO["coeur"], "Fruity taste"), (ICO["feuille"], "Vegan pectin"), (ICO["gelule"], "No capsules"), (None, "Gummies per jar")]
    tuiles_html = "".join(f'<li><i>{i if i else "<b>60</b>"}</i>{t}</li>' for i, t in tuiles)
    slides = [
        (f"assets/web/rangee-{fi}.webp", "", f'<div class="panel"><div class="ph-t"><p class="ph-k">{nom} formula</p><p class="ph-h">{f["h1a"]}<br><em>{f["h1b"]}</em></p><p class="ph-s">{f["sous"]}</p></div>'
            f'<div class="ph-img"><span class="ph-floor"></span><span class="ph-ball"></span>{gm(3, 4, -24, 15)}{gm(15, 1, 12, 14)}{gm(27, 8, -8, 12)}'
            f'<img class="ph-pot" src="assets/web/rangee-{fi}.webp" alt="GUMBOUM {nom} jar of 60 {f["couleur"]} gummies" width="640" height="901"{lazy}>{gm(70, 3, 20, 13)}{badge}</div>'
            f'<ul class="ph-tiles">{tuiles_html}</ul></div>'),
        (f"assets/web/heros-{fi}.webp", "v", f'<video muted loop playsinline preload="none" poster="assets/web/heros-{fi}.webp" aria-label="GUMBOUM {nom} jar levitating, gummies in orbit"><source src="assets/visuels/gumboum-{fi}-levitation.webm" type="video/webm"><source src="assets/visuels/gumboum-{fi}-levitation.mp4" type="video/mp4"></video><span class="tagv glass">Levitating</span>'),
        (f"assets/web/macro-{fi}.webp", "", f'<img src="assets/web/macro-{fi}.webp" alt="Close-up of a sugar-coated GUMBOUM {nom} gummy" width="1080" height="1350" loading="lazy">'),
        (f"assets/web/scene-{fi}.webp", "", f'<img src="assets/web/scene-{fi}.webp" alt="GUMBOUM {nom} jar in an everyday setting" width="1080" height="1350" loading="lazy">'),
        ("assets/web/boum.webp", "", '<img src="assets/web/boum.webp" alt="Gummies bursting out of an open GUMBOUM jar" width="1080" height="1350" loading="lazy">'),
    ]
    slides_html = "".join(f'<div class="slide">{c}</div>' for _, _, c in slides)
    thumbs_html = "".join(f'<button type="button" data-i="{i}" aria-label="Image {i + 1} of 5"{" aria-current=\"true\"" if i == 0 else ""}><img src="{t}" alt="" width="120" height="120" loading="lazy">{"<span class=\"pl\">" + ICO["play"] + "</span>" if v else ""}</button>' for i, (t, v, _) in enumerate(slides))
    bens = [(ICO["fiole"], f["ingr"]), (f'<img src="assets/web/gummy-{fi}.webp" alt="" width="240" height="370" loading="lazy">', "Delicious &amp; easy to take"), (ICO["verre"], "No water needed"), (ICO["pause"], "No-commitment subscription")]
    bens_html = "".join(f'<div class="ben">{i}<span>{t}</span></div>' for i, t in bens)
    chips = "".join(f'<a class="fm" href="#{o["k"]}" style="--c:{o["c"]}"{" aria-current=\"true\"" if o["k"] == k else ""}><i></i>{o["nom"]}</a>' for o in FORMULES)
    ticks = ["60 gummies per jar", "Fruity taste", "Vegan pectin", "No capsules, no water", "Free shipping", "Pause or cancel anytime"]
    ticks_html = "".join(f'<li>{ICO["coche"]}{t}</li>' for t in ticks)
    # prix : 6 combinaisons (pack × formule d'achat), toutes écrites ; le CSS montre la combinaison choisie
    gros, bouton, unique = [], [], []
    for i, p in enumerate(PACKS):
        ref = round(p["n"] * PRIX_UNITAIRE, 2)
        for plan, v in (("s", p["abo"]), ("o", p["unique"])):
            gain = round(ref - v, 2)
            gros.append(f'<span class="v v{i}{plan}"><b>{usd(v)}</b>' + (f'{barre(ref)}<span class="save">Save {usd(gain)}</span>' if gain > 0 else '') + '</span>')
            bouton.append(f'<span class="v v{i}{plan}">' + (f'{barre(ref)} ' if gain > 0 else '') + f'<b>{usd(v)}</b></span>')
        unique.append(f'<span class="v vp{i}">{usd(p["unique"])}</span>')
    packs = []
    for i, p in enumerate(PACKS):
        ref = round(p["n"] * PRIX_UNITAIRE, 2)
        nb = f'{p["n"]} jar{"s" if p["n"] > 1 else ""}'
        pz = (f'<span class="vs"><b>{usd(p["abo"])}</b>{barre(ref)}</span>'
              f'<span class="vo"><b>{usd(p["unique"])}</b>' + (barre(ref) if ref - p["unique"] > 0.009 else "") + '</span>')
        pp = f'<span class="vs">{usd(p["abo"] / p["n"])}/jar</span><span class="vo">{usd(p["unique"] / p["n"])}/jar</span>'
        rib = '<span class="rib">Best value</span>' if i == 2 else ""
        packs.append(f'<button class="pk{" big" if i == 2 else ""}" type="button" role="radio" aria-checked="{"true" if i == 0 else "false"}" data-i="{i}" data-s="{p["abo"]}" data-o="{p["unique"]}" data-n="{p["n"]}">{rib}<span class="radio"></span>'
                     f'<span class="nm"><b>{nb}</b> ({p["n"] * 60} gummies)</span><span class="ln"><span class="pp">{pp}</span><span class="pz">{pz}</span></span></button>')
    return f'''
<article class="fx" id="{k}" data-k="{k}" data-nom="{nom}" data-fichier="{fi}" data-p="0" data-plan="s" style="--c:{f["c"]};--cd:{f["cd"]};--ac:{f["ac"]}" aria-labelledby="t-{k}">
<div class="pd">
  <div class="gal">
    <div class="gbox">
      <div class="track" tabindex="0" aria-label="GUMBOUM {nom} images">{slides_html}</div>
      <div class="bens">{bens_html}</div>
    </div>
    <div class="thumbs">
      <button class="arr prev" type="button" aria-label="Previous image">{ICO["gauche"]}</button>
      <div class="tl">{thumbs_html}</div>
      <button class="arr next" type="button" aria-label="Next image">{ICO["droite"]}</button>
    </div>
  </div>
  <div class="gifts">
    <h3>Included with your order!</h3>
    <ul>
      <li><img class="gi" src="assets/web/sachet-heros.webp" alt="GUMBOUM Rainbow limited-edition pouch" width="58" height="66" loading="lazy"><span>Rainbow pouch with 3 jars<br>({usd(PRIX_SACHET)} value)</span></li>
      <li><span class="gi">{ICO["camion"]}</span><span>Free shipping<br>(no minimum)</span></li>
      <li><span class="gi round">{ICO["etoile"]}</span><span>No-commitment<br>subscription</span></li>
    </ul>
  </div>
  <div class="info">
    <nav class="forms" aria-label="Choose a formula">{chips}</nav>
    <div class="rate"><svg viewBox="0 0 150 26" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><g id="st-{k}"><path d="M13 2.5l3.1 6.6 7.2.8-5.4 4.9 1.5 7.1L13 18.3l-6.4 3.6 1.5-7.1-5.4-4.9 7.2-.8z"/></g><use href="#st-{k}" x="30"/><use href="#st-{k}" x="60"/><use href="#st-{k}" x="90"/><use href="#st-{k}" x="120"/></svg><span>New</span><a href="#reviews">(Write a review)</a></div>
    <p class="pre">New · 60-count jar</p>
    <h2 class="ttl" id="t-{k}">{f["titre"]}</h2>
    <p class="desc">{f["desc"]}</p>
    <div class="price">{"".join(gros)}</div>
    <ul class="ticks">{ticks_html}</ul>
    <div class="giftbar">{ICO["cadeau"]}<span>Order <b>3 jars</b> and get the <b>Rainbow pouch FREE</b> with your order!</span></div>
    <p class="step" id="q-{k}">1. Select your supply</p>
    <div class="packs" role="radiogroup" aria-labelledby="q-{k}">{"".join(packs)}</div>
    <p class="step" id="o-{k}">2. Choose your plan &amp; save 15%</p>
    <div class="opts" role="radiogroup" aria-labelledby="o-{k}">
      <div class="opt" role="radio" tabindex="0" aria-checked="true" data-plan="s">
        <div class="hdr sub"><span class="radio"></span>Subscribe &amp; Save (15% off)<small>Most popular</small></div>
        <div class="more"><div>
          <div class="del"><label class="sr" for="freq-{k}">Delivery frequency</label><select id="freq-{k}" class="freq"><option value="4" selected>Deliver every 4 weeks</option><option value="6">Deliver every 6 weeks</option><option value="8">Deliver every 8 weeks</option></select></div>
          <ul class="chk"><li>15% off every order</li><li>Pause or cancel anytime</li><li>Free shipping on every order</li><li>Flexible schedule</li></ul>
        </div></div>
      </div>
      <div class="opt" role="radio" tabindex="0" aria-checked="false" data-plan="o">
        <div class="hdr"><span class="radio"></span>One-time purchase<span class="p">{"".join(unique)}</span></div>
      </div>
    </div>
    <button class="cta add" type="button">{ICO["panier"]}<span class="lab">Add to cart</span><span class="ap">{"".join(bouton)}</span></button>
    <ul class="trust">
      <li>{ICO["coche"]}Pause or cancel anytime</li>
      <li>{ICO["camion"]}Free shipping, no minimum</li>
      <li>{ICO["feuille"]}Vegan pectin gummies</li>
    </ul>
    <div class="ship"><p>{ICO["camion"]}<span>Estimated delivery <span class="dates">in 3–5 business days</span><span class="cd-l"> if you order within</span></span></p><b class="countdown"></b></div>
    <a class="see" href="#ingredients">Ingredients &amp; product information ↓</a>
  </div>
</div>
</article>'''


def css_prix():
    regles = []
    for i in range(len(PACKS)):
        for plan in "so":
            regles.append(f'.fx[data-p="{i}"][data-plan="{plan}"] .v{i}{plan}')
        regles.append(f'.fx[data-p="{i}"] .vp{i}')
    return (".v{display:none!important}\n" + ",\n".join(regles) + "{display:var(--vd,inline)!important}\n"
            '.fx[data-plan="s"] .vo,.fx[data-plan="o"] .vs{display:none!important}\n')


def pourquoi():
    principal, mini = [], []
    for f in FORMULES:
        k, fi, nom = f["k"], f["fichier"], f["nom"]
        bien = "".join(f"<li>{b}*</li>" for b in f["bienfaits"])
        principal.append(f'''<article class="pq-main" data-k="{k}" style="--fd:{f["cd"]}" aria-labelledby="pq-{k}">
      <div class="pq-hd"><img src="assets/web/gummy-{fi}.webp" alt="" width="240" height="370"><div><span class="pq-tag glass">Formula</span><h3 id="pq-{k}">{nom}</h3></div></div>
      <ol class="pq-steps">
        <li><span class="pq-n" aria-hidden="true">1</span><h4>The problem</h4><p>{f["probleme"]}</p></li>
        <li><span class="pq-n" aria-hidden="true">2</span><h4>The GUMBOUM answer</h4><p>{f["reponse"]}</p></li>
        <li><span class="pq-n" aria-hidden="true">3</span><h4>The benefits</h4><ul>{bien}</ul></li>
      </ol>
    </article>''')
        mini.append(f'<a class="pq-c" href="#{k}" data-k="{k}" style="--cd:{f["cd"]}"><img src="assets/web/gummy-{fi}.webp" alt="" width="240" height="370"><b>{nom}</b><small>{f["probleme"]}</small><i>See this formula →</i></a>')
    return "\n    ".join(principal), "".join(mini)


def ingredients():
    cartes = []
    for f in FORMULES:
        compo = f["compo"] or "Full ingredient list: TBD (manufacturer's specification sheet)."
        cartes.append(f'''<div class="ing-c" style="--cd:{f["cd"]}">
      <h3>{f["nom"]}</h3>
      <p><b>Ingredients:</b> {compo}</p>
      <p><b>Supplement Facts:</b> serving size, amounts per serving and allergens — TBD (final formula from the manufacturer).</p>
    </div>''')
    return "\n    ".join(cartes)


def jsonld():
    blocs = []
    for f in FORMULES:
        blocs.append({
            "@context": "https://schema.org", "@type": "Product",
            "name": f"GUMBOUM {f['nom']} — 60 gummies jar",
            "description": f["jsonld"],
            "image": SITE + f"assets/web/heros-{f['fichier']}.webp",
            "url": SITE + f"gummies.html#{f['k']}",
            "brand": {"@type": "Brand", "name": "GUMBOUM"},
            "offers": {"@type": "Offer", "priceCurrency": "USD", "price": f"{PACKS[0]['unique']:.2f}",
                       "availability": "https://schema.org/InStock", "url": SITE + f"gummies.html#{f['k']}"},
        })
    return "\n".join(f'<script type="application/ld+json">\n{json.dumps(b, ensure_ascii=False, indent=2)}\n</script>' for b in blocs)


REPONSE_COURTE = {   # accueil : une phrase par formule (prompt n°7, version courte)
    "beauty": "Two fruity gummies a day: a pleasure ritual that fits right into your routine.",
}


def accueil():
    rangee = ["beauty", "sleep", "energy", "rainbow"] * 2
    par_k = {f["k"]: f for f in FORMULES}
    items = []
    for i, k in enumerate(rangee):
        if k == "rainbow":
            nom, sous, fi, h, alt = "Rainbow", "Limited-edition pouch", "sachet-le", 933, "3D render of the GUMBOUM Rainbow limited-edition pouch"
        else:
            f = par_k[k]; nom, sous, fi, h, alt = f["nom"], "Jar of 60 gummies", f["fichier"], 901, f"3D render of the GUMBOUM {f['nom']} jar"
        items.append(f'<a class="coll-it" href="gummies.html#{k}" style="transition-delay:{i * 60}ms" aria-label="{nom}, {sous.lower()}: see it in the shop">'
                     f'<img src="assets/web/rangee-{fi}.webp" alt="{alt}" loading="lazy" width="640" height="{h}"><span>{nom}<small>{sous}</small></span></a>')
    pq = []
    for f in FORMULES:
        rep = REPONSE_COURTE.get(f["k"], f["reponse"])
        pq.append(f'''<a class="pqh-c" href="gummies.html#{f["k"]}" style="--cd:{f["cd"]}">
     <div class="pqh-hd"><img src="assets/web/gummy-{f["fichier"]}.webp" alt="" width="240" height="370" loading="lazy"><b>{f["nom"]}</b></div>
     <div class="pqh-bd"><p class="pqh-l">The problem</p><p>{f["probleme"]}</p><span class="pqh-ar" aria-hidden="true">↓</span><p class="pqh-l">The GUMBOUM answer</p><p>{rep}</p></div>
     <span class="pqh-go">See this formula →</span>
   </a>''')
    cartes = []
    for i, f in enumerate(FORMULES):
        cartes.append(f'''<a class="fc rv" href="gummies.html#{f["k"]}" style="--c:{f["c"]};--cd:{f["cd"]};transition-delay:{i * 120}ms">
     <img src="assets/web/rangee-{f["fichier"]}.webp" alt="GUMBOUM {f["nom"]} jar" width="640" height="901" loading="lazy">
     <div><h3>{f["nom"]}</h3><p>{f["desc"]}</p></div>
     <div class="pr"><span><b>{usd(PACKS[0]["unique"])}</b> or {usd(PACKS[0]["abo"])} with subscription</span><span class="go glass">Discover →</span></div>
   </a>''')
    org = {"@context": "https://schema.org", "@type": "Organization", "name": "GUMBOUM", "url": SITE,
           "logo": SITE + "assets/web/logo-gumboum.png"}   # sameAs : seulement quand les comptes officiels existeront
    return {
        "{{COLLECTION}}": "".join(items),
        "{{POURQUOI_COURT}}": "\n   ".join(pq),
        "{{FORMULES_CARTES}}": "\n   ".join(cartes),
        "{{JSONLD_ORG}}": f'<script type="application/ld+json">\n{json.dumps(org, ensure_ascii=False, indent=2)}\n</script>',
    }


def remplir(gabarit, sortie, remplacements):
    g = (RACINE / "outils" / gabarit).read_text(encoding="utf-8")
    g = g.replace("{{PIED}}", (RACINE / "outils" / "pied-us.html").read_text(encoding="utf-8").strip())
    for cle, val in remplacements.items():
        assert cle in g, cle
        g = g.replace(cle, val)
    assert "{{" not in g, g[g.index("{{"):g.index("{{") + 40]
    (RACINE / sortie).write_text(g, encoding="utf-8")
    print(sortie, "généré :", len(g), "caractères")


DATE_MAJ = "2026-12-12"   # lastmod du sitemap : date de la dernière génération des pages
FDA = ("These statements have not been evaluated by the Food and Drug Administration. "
       "This product is not intended to diagnose, treat, cure, or prevent any disease.")

CSS_PAGE = """:root{color-scheme:light;--teal:#5eebdb;--teal2:#b4f7ef;--ink:#0d4a44;--mute:#285f5a;--yellow:#ffd21f;--d:'Anton',Impact,'Arial Narrow',sans-serif;--b:'Outfit',system-ui,sans-serif;--r:'Fredoka','Outfit',system-ui,sans-serif}
*{box-sizing:border-box;min-width:0}
html{overflow-x:clip}
body{margin:0;background:var(--teal);color:var(--ink);font:16px/1.6 var(--b);overflow-x:clip;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%;height:auto}a{color:inherit}
h1,h2,h3{font-family:var(--d);font-weight:400;line-height:1.05;margin:0;text-transform:uppercase}
:focus-visible{outline:3px solid var(--ink);outline-offset:3px}
.w{max-width:1180px;margin:0 auto;padding:0 18px}
.bar{background:#fff;text-align:center;font:800 12px/1 var(--b);letter-spacing:.08em;padding:11px 12px;text-transform:uppercase}
.hd{display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap;padding:12px 18px;max-width:1180px;margin:0 auto}
.logo{display:block;width:min(170px,44vw);color:var(--ink);text-decoration:none}
.logo svg{width:100%;height:auto;overflow:visible}
.hnav{display:flex;flex-wrap:wrap;gap:0 18px}
.hnav a{display:inline-flex;align-items:center;justify-content:center;min-height:44px;min-width:44px;font:600 15px var(--b);text-decoration:none}
.hnav a[aria-current=page]{text-decoration:underline;text-underline-offset:5px}
.cta{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:0 26px;border-radius:999px;background:var(--ink);color:#fff;font:800 15px var(--b);text-decoration:none;text-transform:uppercase;letter-spacing:.04em;border:3px solid var(--ink);box-shadow:0 5px 0 #062c28}
.cta.light{background:#fff;color:var(--ink)}
.doc{max-width:820px;width:calc(100% - 28px);margin:18px auto 64px;background:#fff;border:3px solid var(--ink);border-radius:24px;box-shadow:0 6px 0 var(--ink);padding:clamp(22px,4vw,44px)}
.doc h1{font-size:clamp(40px,8vw,64px);margin-bottom:10px}
.doc h2{font-size:clamp(22px,4vw,28px);margin:30px 0 8px}
.doc p,.doc li{font-size:16.5px}
.doc .note{background:#fff6cc;border:2px dashed #b38f00;border-radius:12px;padding:10px 14px;font-weight:600}
.doc table{width:100%;border-collapse:collapse;margin:10px 0}
.doc th,.doc td{text-align:left;padding:10px 8px;border-bottom:1px solid #d5e6e3;vertical-align:top}
.doc th{width:38%;font-weight:700}
.tbd{display:inline-block;background:#fff6cc;border-radius:6px;padding:0 6px;font-weight:700}
.btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
"""

ENTETE = """<div class="bar">Free shipping · No minimum</div>
<header class="hd">
  <a class="logo" href="{base}index.html" aria-label="GUMBOUM home"><svg viewBox="0 -8 220 74" aria-hidden="true"><defs><path id="arc" d="M14 50 A150 150 0 0 1 206 50"/></defs><text font-family="Fredoka, Outfit, sans-serif" font-weight="700" font-size="38" letter-spacing="1" fill="currentColor"><textPath href="#arc" startOffset="50%" text-anchor="middle">GUMBOUM</textPath></text><text x="110" y="63" font-family="Outfit, sans-serif" font-weight="800" font-size="7.6" letter-spacing="1.6" text-anchor="middle" fill="currentColor">BEAUTY · SLEEP · ENERGY</text></svg></a>
  <nav class="hnav" aria-label="Main navigation"><a href="{base}gummies.html">Shop</a><a href="{base}about.html"{cur_about}>About</a><a href="{base}contact.html"{cur_contact}>Contact</a></nav>
</header>"""


def page(fichier, titre, desc, corps, cur="", indexable=True, base=""):
    head = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{desc}">
''' + (f'''<link rel="canonical" href="{SITE}{fichier}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="GUMBOUM">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{titre}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{fichier}">
<meta property="og:image" content="{SITE}assets/web/og-gumboum.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="GUMBOUM Beauty, Sleep and Energy gummy jars">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{titre}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}assets/web/og-gumboum.jpg">
''' if indexable else '<meta name="robots" content="noindex">\n') + f'''<link rel="icon" type="image/png" href="{base}assets/web/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Fredoka:wght@600;700&family=Outfit:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<!-- Généré par outils/generer_us.py : modifier le script, puis relancer -->
<style>
{CSS_PAGE}</style>
</head>
<body>
'''
    entete = ENTETE.format(base=base, cur_about=' aria-current="page"' if cur == "about" else "", cur_contact=' aria-current="page"' if cur == "contact" else "")
    pied = (RACINE / "outils" / "pied-us.html").read_text(encoding="utf-8").strip()
    if base:   # 404 : servie à n'importe quelle profondeur, liens absolus
        pied = pied.replace('href="', f'href="{base}').replace(f'href="{base}https://', 'href="https://').replace('<image class="g g1" href="', f'<image class="g g1" href="{base}')
        pied = pied.replace(f'href="{base}{base}', f'href="{base}')
        pied = pied.replace('href="assets/', f'href="{base}assets/')
    html_ = head + entete + f'\n<main id="top">\n{corps}\n</main>\n' + pied + "\n</body>\n</html>\n"
    if base:
        html_ = html_.replace('href="assets/web/gummy-', f'href="{base}assets/web/gummy-')
    (RACINE / fichier).write_text(html_, encoding="utf-8")
    print(fichier, "généré")


def pages_confiance():
    T = '<span class="tbd">TBD</span>'
    page("about.html", "About GUMBOUM — Supplement Gummies in Three Formulas",
         "GUMBOUM makes pop, fruity supplement gummies in three formulas — Beauty, Sleep and Energy — in 60-count jars, plus a limited-edition Rainbow pouch.",
         f'''<article class="doc">
  <h1>About GUMBOUM</h1>
  <p>GUMBOUM is a brand of supplement gummies in three formulas — <a href="gummies.html#beauty">Beauty</a>, <a href="gummies.html#sleep">Sleep</a> and <a href="gummies.html#energy">Energy</a> — plus a limited-edition <a href="gummies.html#rainbow">Rainbow pouch</a>. Each jar holds 60 pectin-based gummies.</p>
  <h2>Why gummies?</h2>
  <p>Because a ritual you enjoy is a ritual you keep. Fruity taste, a texture that melts in your mouth, no glass of water, no hassle: a supplement that feels like candy is one you'll actually take every day — and consistency is what makes it work.</p>
  <h2>The BOUM</h2>
  <p>Our jars are made to stand out: colorful caps, pop labels, one color per formula. And a signature — sixty gummies bursting out of the jar.</p>
  <h2>Where we are</h2>
  <p>GUMBOUM is preparing its launch in the United States. Company details and the US distributor will be published on the <a href="contact.html">Contact page</a> before the first sale ({T}).</p>
  <p class="note">This shop is a demo: prices and copy are to be validated before launch, and no order or payment is processed yet.</p>
  <div class="btns"><a class="cta" href="gummies.html">Shop the gummies</a><a class="cta light" href="contact.html">Contact</a></div>
</article>''', cur="about")
    page("contact.html", "Contact GUMBOUM — Customer Care",
         "How to reach GUMBOUM customer care. Company details and the US distributor of GUMBOUM supplement gummies will be published here before launch.",
         f'''<article class="doc">
  <h1>Contact</h1>
  <p>Questions about GUMBOUM gummies, an order or a subscription? Here is how to reach us.</p>
  <table>
    <tr><th scope="row">Brand</th><td>GUMBOUM</td></tr>
    <tr><th scope="row">US distributor (company name)</th><td>{T}</td></tr>
    <tr><th scope="row">Business address</th><td>{T}</td></tr>
    <tr><th scope="row">Email</th><td>{T}</td></tr>
    <tr><th scope="row">Phone</th><td>{T}</td></tr>
    <tr><th scope="row">Customer care hours</th><td>{T}</td></tr>
  </table>
  <p class="note">These details are not confirmed yet. Until they are, this shop is a demo: no order is processed and no payment is taken.</p>
  <div class="btns"><a class="cta" href="gummies.html">Back to the shop</a></div>
</article>''', cur="contact")
    page("terms.html", "Terms of Service — GUMBOUM",
         "GUMBOUM Terms of Service (draft): seller, demo prices in USD, subscriptions, shipping and returns. To be completed and reviewed before launch.",
         f'''<article class="doc">
  <h1>Terms of Service</h1>
  <p class="note">Draft — to be completed and reviewed by a lawyer before launch. Sections marked TBD are not decided yet.</p>
  <h2>1. Who we are</h2>
  <p>The GUMBOUM online shop is operated by: {T} (company name, address and contact details, see <a href="contact.html">Contact</a>).</p>
  <h2>2. Demo shop</h2>
  <p>This website is currently a demo. Prices are shown in US dollars and are provisional. No order is processed and no payment is taken.</p>
  <h2>3. Products</h2>
  <p>GUMBOUM products are dietary supplements sold in jars of 60 gummies. {FDA}</p>
  <h2>4. Subscriptions</h2>
  <p>As described on the product page, “Subscribe &amp; Save” gives 15% off every delivery, every 4, 6 or 8 weeks, and can be paused or cancelled at any time. Billing, renewal and cancellation terms: {T}.</p>
  <h2 id="shipping">5. Shipping &amp; returns</h2>
  <p>Free shipping, no minimum, as advertised on the shop (to be confirmed before launch). Shipping areas and delivery times: {T}. Returns and refunds policy: {T}.</p>
  <h2>6. Contact</h2>
  <p>See the <a href="contact.html">Contact page</a>.</p>
</article>''')
    page("privacy.html", "Privacy Policy — GUMBOUM",
         "GUMBOUM Privacy Policy (draft): what this demo site does with your data today — no account, no form, no tracking; the cart stays in your browser.",
         f'''<article class="doc">
  <h1>Privacy Policy</h1>
  <p class="note">Draft — to be reviewed before launch, when checkout, email and analytics tools are chosen.</p>
  <h2>What this site does today</h2>
  <ul>
    <li>There is no customer account, no form and no payment on this demo site.</li>
    <li>Your cart is stored only in your own browser (local storage) and is never sent to us. You can clear it at any time from the cart or your browser settings.</li>
    <li>We set no cookies and use no analytics or advertising trackers.</li>
    <li>Fonts are loaded from Google Fonts: as with any web request, Google receives technical data such as your IP address and browser information.</li>
    <li>The site is hosted on GitHub Pages: GitHub may process technical data such as IP addresses to deliver and secure the site.</li>
  </ul>
  <h2>Who is responsible</h2>
  <p>Data controller: {T}. Contact for privacy requests: {T} (see <a href="contact.html">Contact</a>).</p>
</article>''')
    base = "/boutique-chemise/"
    page("404.html", "Page not found — GUMBOUM", "This page does not exist. Go back to GUMBOUM gummies.",
         f'''<article class="doc" style="text-align:center">
  <img src="{base}assets/web/boum-anime-fin.webp" alt="GUMBOUM gummies bursting out of a jar" width="1080" height="1350" style="width:min(320px,80%);margin:0 auto 18px;border-radius:20px;border:3px solid var(--ink)">
  <h1>BOUM! Page not found</h1>
  <p>This page doesn't exist (or it went BOUM). Let's get you back to the gummies.</p>
  <div class="btns" style="justify-content:center"><a class="cta" href="{base}gummies.html">See the gummies</a><a class="cta light" href="{base}">Home</a></div>
</article>''', indexable=False, base=base)
    # ---- indexation
    pages = ["", "gummies.html", "about.html", "contact.html", "terms.html", "privacy.html"]
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{SITE}{p}</loc><lastmod>{DATE_MAJ}</lastmod></url>\n" for p in pages) + "</urlset>\n"
    (RACINE / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    robots = ("# GUMBOUM: every crawler is welcome (search engines and AI assistants)\n"
              "User-agent: *\nAllow: /\n\n"
              "User-agent: Googlebot\nAllow: /\n\nUser-agent: Bingbot\nAllow: /\n\n"
              "User-agent: GPTBot\nAllow: /\n\nUser-agent: OAI-SearchBot\nAllow: /\n\nUser-agent: ChatGPT-User\nAllow: /\n\n"
              "User-agent: ClaudeBot\nAllow: /\n\nUser-agent: Claude-User\nAllow: /\n\nUser-agent: PerplexityBot\nAllow: /\n\n"
              "User-agent: Google-Extended\nAllow: /\n\n"
              f"Sitemap: {SITE}sitemap.xml\n")
    (RACINE / "robots.txt").write_text(robots, encoding="utf-8")
    # ---- ancienne adresse de la fiche (démo française) : redirection vers la fiche US
    (RACINE / "produit.html").write_text(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><title>GUMBOUM gummies</title>
<link rel="canonical" href="{SITE}gummies.html">
<script>var m={{beaute:'beauty',sommeil:'sleep',energie:'energy',edition:'rainbow',panier:'cart'}},h=location.hash.slice(1);location.replace('gummies.html'+(m[h]?'#'+m[h]:''));</script>
<meta http-equiv="refresh" content="0;url=gummies.html"></head>
<body><p><a href="gummies.html">GUMBOUM gummies</a></p></body></html>
''', encoding="utf-8")
    print("sitemap.xml, robots.txt, produit.html (redirection) générés")


def main():
    remplir("gabarit-accueil.html", "index.html", accueil())
    pm, pc = pourquoi()
    remplir("gabarit-gummies.html", "gummies.html", {
        "{{JSONLD}}": jsonld(),
        "{{CSS_PRIX}}": css_prix(),
        "{{ARTICLES}}": "".join(article(f) for f in FORMULES),
        "{{WHY_MAIN}}": pm,
        "{{WHY_MINI}}": pc,
        "{{INGREDIENTS}}": ingredients(),
        "{{PRIX_SACHET}}": usd(PRIX_SACHET),
        "{{PRIX_SACHET_NUM}}": f"{PRIX_SACHET:.2f}",
    })
    pages_confiance()


if __name__ == "__main__":
    main()
