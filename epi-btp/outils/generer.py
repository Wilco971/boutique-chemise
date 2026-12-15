#!/usr/bin/env python3
"""Génère toutes les pages du site EPI BTP à partir des fichiers de données.

    python3 outils/generer.py            pages avec adresses propres (…/gants/), pour la mise en ligne
    python3 outils/generer.py --apercu   liens explicites (…/gants/index.html), pour l'aperçu ou l'ouverture locale

Données :
    data/site.json       nom de la boutique, coordonnées, société, réglages du formulaire
    data/products.json   familles, produits, prix (prix_ht vide = « Prix sur demande »)

Ne retouchez pas les pages générées à la main : modifiez les JSON puis relancez ce script.
Les prix sont aussi relus par le navigateur dans data/products.json : un prix modifié s'affiche
même sans régénérer (la régénération reste utile pour le référencement).
"""
import argparse
import datetime as dt
import html
import json
import re
import sys
import unicodedata
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
LISTE_PAGES = RACINE / "outils" / ".pages-generees.txt"
AC = "[À COMPLÉTER]"


# ---------------------------------------------------------------- utilitaires

def e(v):
    return html.escape("" if v is None else str(v), quote=True)


def manquant(v):
    if v is None:
        return True
    if isinstance(v, str):
        s = v.strip()
        return not s or s.startswith("[") or s.lower().startswith("à compléter")
    if isinstance(v, (list, tuple)):
        return len(v) == 0
    return False


def ac(libelle="À compléter"):
    return f'<span class="ac">{e(libelle)}</span>'


def valeur(v):
    return ac() if manquant(v) else e(v)


def slugifier(t):
    t = unicodedata.normalize("NFD", str(t)).encode("ascii", "ignore").decode()
    t = re.sub(r"[^a-zA-Z0-9]+", "-", t).strip("-").lower()
    return t or "produit"


def couper(t, n=155):
    t = re.sub(r"\s+", " ", str(t or "")).strip()
    if len(t) <= n:
        return t
    return t[: n - 1].rsplit(" ", 1)[0].rstrip(",;:.") + "…"


def svg(chemins, classe=""):
    c = f' class="{classe}"' if classe else ""
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{chemins}</svg>')


FLECHE = svg('<path d="M5 12h14M13 6l6 6-6 6"/>')
CHEVRON = svg('<path d="m6 9 6 6 6-6"/>')
BURGER = svg('<path d="M4 7h16M4 12h16M4 17h16"/>')
LOUPE = svg('<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>')
COCHE = svg('<path d="m5 12 5 5L20 7"/>')
I_LISTE = svg('<path d="M9 6h11M9 12h11M9 18h11"/><path d="M4 6h.01M4 12h.01M4 18h.01"/>')
I_ENVOI = svg('<path d="M22 2 11 13"/><path d="M22 2 15 22l-4-9-9-4 20-7z"/>')
I_DEVIS = svg('<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>')


# ---------------------------------------------------------------- le site

class Site:
    def __init__(self, donnees, apercu, leger=False):
        self.leger = leger
        self.cfg = json.loads((donnees / "site.json").read_text(encoding="utf-8"))
        self.cat = json.loads((donnees / "products.json").read_text(encoding="utf-8"))
        self.apercu = apercu
        self.nom = self.cfg.get("nom_boutique") or "EPI BTP"
        self.marque = self.cfg.get("marque_produits") or ""
        self.url_site = (self.cfg.get("url_site") or "").rstrip("/") + "/" if self.cfg.get("url_site") else ""
        self.cacher_ac = bool(self.cfg.get("masquer_a_completer"))
        self.familles = sorted(self.cat.get("familles", []), key=lambda f: f.get("ordre", 99))
        self.fam = {f["slug"]: f for f in self.familles}
        vus = set()
        self.produits = []
        for p in self.cat.get("produits", []):
            if p.get("famille") not in self.fam:
                print(f"! produit ignoré (famille inconnue) : {p.get('reference')}", file=sys.stderr)
                continue
            s = p.get("slug") or slugifier(p.get("reference") or p.get("nom"))
            base, k = s, 2
            while s in vus:
                s, k = f"{base}-{k}", k + 1
            vus.add(s)
            p["slug"] = s
            self.produits.append(p)
        self.par_fam = {f["slug"]: [p for p in self.produits if p["famille"] == f["slug"]] for f in self.familles}
        self.familles = [f for f in self.familles if self.par_fam[f["slug"]]]
        self.pages = []
        self.annee = dt.date.today().year

    # -- adresses ----------------------------------------------------------
    def chemin_famille(self, f):
        return f"{f['slug']}/index.html"

    def chemin_produit(self, p):
        return f"{p['famille']}/{p['slug']}/index.html"

    def href(self, depuis, cible):
        """Lien relatif de la page `depuis` vers le fichier `cible` (chemins depuis la racine du site)."""
        prefixe = "../" * depuis.count("/")
        if self.apercu:
            return prefixe + cible
        if cible == "index.html":
            return prefixe or "./"
        if cible.endswith("/index.html"):
            return prefixe + cible[: -len("index.html")]
        return prefixe + cible

    def url_absolue(self, cible):
        if not self.url_site:
            return ""
        if cible == "index.html":
            return self.url_site
        if cible.endswith("/index.html"):
            cible = cible[: -len("index.html")]
        return self.url_site + cible

    def asset(self, depuis, chemin):
        return "../" * depuis.count("/") + chemin

    # -- données dérivées ----------------------------------------------------
    def normes_catalogue(self):
        """Normes et marquages réellement imprimés dans les fiches, regroupés par famille (les plus fréquents d'abord)."""
        res = []
        for f in self.familles:
            compte = {}
            for p in self.par_fam[f["slug"]]:
                for n in p.get("normes") or []:
                    n = str(n).strip()
                    if n and not re.match(r"^(NRR|SNR)\b", n):
                        compte[n] = compte.get(n, 0) + 1
            if compte:
                res.append((f, sorted(compte, key=lambda n: (-compte[n], n))))
        return res

    def image(self, p, taille=900):
        imgs = p.get("images") or []
        if not imgs:
            return None
        if self.leger:
            taille = 400
        return imgs[0].replace("-900.", f"-{taille}.") if taille != 900 else imgs[0]

    def visuel_famille(self, f):
        if f.get("visuel"):
            return f["visuel"]
        prods = self.par_fam.get(f["slug"]) or []
        for p in prods:
            if p.get("images"):
                return self.image(p, 400)
        return None

    # -- gabarit commun ------------------------------------------------------
    def entete(self, ch, actif):
        def a(cible, texte, cle=None):
            cur = ' aria-current="page"' if cle and cle == actif else ""
            return f'<a href="{self.href(ch, cible)}"{cur}>{texte}</a>'

        liens_fam = "".join(
            f'<a href="{self.href(ch, self.chemin_famille(f))}">{e(f["nom"])}<small>{len(self.par_fam[f["slug"]])}</small></a>'
            for f in self.familles)
        menu_fam = "".join(
            f'<a href="{self.href(ch, self.chemin_famille(f))}">{e(f["nom"])}<small>{len(self.par_fam[f["slug"]])} produits</small></a>'
            for f in self.familles)
        return f"""<a class="saut" href="#contenu">Aller au contenu</a>
<header class="hd"><div class="wrap hd-in">
<a class="logo" href="{self.href(ch, 'index.html')}" aria-label="{e(self.nom)}, accueil"><i aria-hidden="true"></i>{e(self.nom)}</a>
<nav class="nav" aria-label="Navigation principale">
<div class="drop"><button type="button" aria-expanded="false" aria-controls="drop-cat">Catalogue {CHEVRON}</button>
<div class="drop-p" id="drop-cat">{liens_fam}<hr><a href="{self.href(ch, 'catalogue/index.html')}">Tout le catalogue<small>{len(self.produits)}</small></a></div></div>
<a href="{self.href(ch, 'index.html')}#normes">Normes</a>
{a('a-propos/index.html', 'À propos', 'a-propos')}
{a('contact/index.html', 'Contact', 'contact')}
</nav>
<a class="btn-devis" href="{self.href(ch, 'devis/index.html')}">{I_DEVIS}<span>Mon devis</span><b data-compte hidden>0</b><span class="sr"> produits sélectionnés</span></a>
<button class="burger" type="button" aria-expanded="false" aria-controls="menu" aria-label="Menu">{BURGER}</button>
</div></header>
<div class="menu" id="menu">
<p class="menu-titre">Catalogue</p>
{menu_fam}
<a href="{self.href(ch, 'catalogue/index.html')}">Tout le catalogue<small>{len(self.produits)} produits</small></a>
<div class="menu-sec">
<p class="menu-titre">Informations</p>
<a href="{self.href(ch, 'devis/index.html')}">Mon devis <span data-compte-txt></span></a>
<a href="{self.href(ch, 'index.html')}#normes">Normes et conformité</a>
<a href="{self.href(ch, 'a-propos/index.html')}">À propos</a>
<a href="{self.href(ch, 'contact/index.html')}">Contact</a>
</div>
</div>"""

    def pied(self, ch):
        c = self.cfg.get("contact", {})
        soc = self.cfg.get("societe", {})
        fams = "".join(f'<li><a href="{self.href(ch, self.chemin_famille(f))}">{e(f["nom"])}</a></li>' for f in self.familles)
        email = c.get("email")
        tel = c.get("telephone")
        l_email = f'<li><a href="mailto:{e(email)}">{e(email)}</a></li>' if not manquant(email) else f'<li>E-mail : {ac()}</li>'
        l_tel = f'<li><a href="tel:{e(re.sub(r"[^0-9+]", "", tel))}">{e(tel)}</a></li>' if not manquant(tel) else f'<li>Téléphone : {ac()}</li>'
        titulaire = soc.get("raison_sociale") if not manquant(soc.get("raison_sociale")) else self.nom
        marque = f" de la marque {e(self.marque)}" if self.marque else ""
        return f"""<footer class="pied"><div class="bande" aria-hidden="true"></div><div class="wrap">
<div><a class="logo" href="{self.href(ch, 'index.html')}"><i aria-hidden="true"></i>{e(self.nom)}</a>
<p>Équipements de protection individuelle{marque} pour les professionnels du BTP et de l'industrie. Site en mode catalogue : les prix sont communiqués sur devis.</p></div>
<div><h2>Catalogue</h2><ul>{fams}<li><a href="{self.href(ch, 'catalogue/index.html')}">Tout le catalogue</a></li></ul></div>
<div><h2>Informations</h2><ul>
<li><a href="{self.href(ch, 'a-propos/index.html')}">À propos</a></li>
<li><a href="{self.href(ch, 'contact/index.html')}">Contact</a></li>
<li><a href="{self.href(ch, 'mentions-legales/index.html')}">Mentions légales</a></li>
<li><a href="{self.href(ch, 'cgv/index.html')}">Conditions générales de vente</a></li>
<li><a href="{self.href(ch, 'confidentialite/index.html')}">Confidentialité</a></li>
</ul></div>
<div><h2>Contact</h2><ul>{l_email}{l_tel}<li><a href="{self.href(ch, 'devis/index.html')}">Demander un devis</a></li></ul></div>
<div class="pied-bas"><span>© {self.annee} {e(titulaire)}</span><span>Aucun paiement en ligne : commande sur devis</span></div>
</div></footer>
<div class="toast" id="toast" role="status" aria-live="polite"><span data-t></span><a href="{self.href(ch, 'devis/index.html')}" hidden>Voir mon devis</a></div>
<script src="{self.asset(ch, 'assets/js/site.js')}" defer></script>"""

    def page(self, ch, titre, description, corps, *, actif=None, image=None, jsonld=None, noindex=False, recherche=""):
        canon = self.url_absolue(ch)
        img_abs = (self.url_site + image) if (image and self.url_site) else ""
        meta = [f'<meta name="description" content="{e(couper(description, 160))}">']
        if canon and not noindex:
            meta.append(f'<link rel="canonical" href="{e(canon)}">')
        if noindex:
            meta.append('<meta name="robots" content="noindex">')
        meta += [
            f'<meta property="og:type" content="{"product" if jsonld and jsonld.get("@type") == "Product" else "website"}">',
            f'<meta property="og:site_name" content="{e(self.nom)}">',
            f'<meta property="og:title" content="{e(titre)}">',
            f'<meta property="og:description" content="{e(couper(description, 200))}">',
            '<meta property="og:locale" content="fr_FR">',
        ]
        if canon:
            meta.append(f'<meta property="og:url" content="{e(canon)}">')
        if img_abs:
            meta.append(f'<meta property="og:image" content="{e(img_abs)}">')
            meta.append('<meta name="twitter:card" content="summary_large_image">')
        ld = ""
        if jsonld:
            ld = '<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False).replace("</", "<\\/") + "</script>"
        cherche = ""
        if self.apercu:
            cherche = f'<meta name="claude:search" content="{e(recherche or "Site catalogue et demande de devis pour des équipements de protection individuelle du BTP, en noir et jaune : familles de produits, fiches produit, panier-devis.")}">'
        racine = "../" * ch.count("/")
        doc = f"""<!DOCTYPE html>
<html lang="fr" data-racine="{racine}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titre)}</title>
{cherche}
{chr(10).join(meta)}
<meta name="theme-color" content="#0b0b0c">
<link rel="icon" href="{self.asset(ch, 'assets/img/favicon.svg')}" type="image/svg+xml">
<link rel="apple-touch-icon" href="{self.asset(ch, 'assets/img/apple-touch-icon.png')}">
<link rel="preload" href="{self.asset(ch, 'assets/fonts/barlow-condensed-latin-800-normal.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{self.asset(ch, 'assets/fonts/barlow-latin-400-normal.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{self.asset(ch, 'assets/css/site.css')}">
<script>document.documentElement.classList.add("js")</script>
{ld}
</head>
<body{' class="cache-ac"' if self.cacher_ac else ''}>
{self.entete(ch, actif)}
<main id="contenu">
{corps}
</main>
{self.pied(ch)}
</body>
</html>
"""
        doc = re.sub(r"\n{2,}", "\n", doc)
        cible = RACINE / ch
        cible.parent.mkdir(parents=True, exist_ok=True)
        cible.write_text(doc, encoding="utf-8")
        self.pages.append(ch)

    # -- briques -------------------------------------------------------------
    def fil(self, ch, etapes, clair=True):
        items = []
        for i, (texte, cible) in enumerate(etapes):
            if cible and i < len(etapes) - 1:
                items.append(f'<li><a href="{self.href(ch, cible)}">{e(texte)}</a></li>')
            else:
                items.append(f'<li aria-current="page">{e(texte)}</li>')
        return f'<ol class="fil{" fil-c" if clair else ""}" aria-label="Fil d\'Ariane">{"".join(items)}</ol>'

    def fil_ld(self, etapes):
        if not self.url_site:
            return None
        return {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": t, **({"item": self.url_absolue(c)} if c else {})}
            for i, (t, c) in enumerate(etapes)]}

    def img_tag(self, ch, p, *, classe_taille="carte", priorite=False):
        src9 = self.image(p, 900)
        if not src9:
            return f'<span class="ac">Photo à compléter</span>'
        src4 = self.image(p, 400)
        alt = e(p.get("nom") or p.get("reference"))
        if classe_taille == "carte":
            if self.leger:
                return f'<img src="{self.asset(ch, src4)}" alt="{alt}" width="400" height="400" loading="lazy" decoding="async">'
            sizes = "(min-width:1120px) 300px, (min-width:720px) 30vw, 46vw"
            return (f'<img src="{self.asset(ch, src4)}" srcset="{self.asset(ch, src4)} 400w, {self.asset(ch, src9)} 900w" '
                    f'sizes="{sizes}" alt="{alt}" width="400" height="400" loading="lazy" decoding="async">')
        sizes = "(min-width:980px) 600px, 92vw"
        fp = ' fetchpriority="high"' if priorite else ' loading="lazy"'
        if self.leger:
            return f'<img src="{self.asset(ch, src4)}" alt="{alt}" width="400" height="400"{fp} decoding="async">'
        return (f'<img src="{self.asset(ch, src9)}" srcset="{self.asset(ch, src4)} 400w, {self.asset(ch, src9)} 900w" '
                f'sizes="{sizes}" alt="{alt}" width="900" height="900"{fp} decoding="async">')

    def prix_html(self, p, balise="span", classe="prix"):
        prix = p.get("prix_ht")
        if isinstance(prix, (int, float)) and prix > 0:
            txt = f"{prix:,.2f}".replace(",", " ").replace(".", ",") + " € HT" + (f" / {e(p['unite'])}" if p.get("unite") else "")
            return f'<{balise} class="{classe}" data-prix="{e(p["slug"])}">{txt}</{balise}>'
        return f'<{balise} class="{classe} demande" data-prix="{e(p["slug"])}">Prix sur demande</{balise}>'

    def carte(self, ch, p):
        f = self.fam[p["famille"]]
        chips = "".join(f'<span class="chip">{e(n)}</span>' for n in (p.get("normes") or [])[:2])
        cherche = " ".join(str(x) for x in [p.get("reference"), p.get("nom"), f["nom"], " ".join(p.get("normes") or []), p.get("mots_cles", "")] if x)
        tags = "|".join(p.get("tags") or [])
        return (f'<li data-cherche="{e(cherche)}" data-tags="{e(tags)}"><a class="carte" href="{self.href(ch, self.chemin_produit(p))}">'
                f'<div class="carte-img">{self.img_tag(ch, p)}</div>'
                f'<div class="carte-c"><span class="ref">{e(p.get("reference") or "Sans référence")}</span>'
                f'<h3>{e(p.get("nom"))}</h3>'
                f'{f"<div class=chips>{chips}</div>" if chips else ""}'
                f'{self.prix_html(p)}</div></a></li>')

    def appel(self, ch):
        return f"""<section class="appel"><div class="wrap">
<div class="rv"><h2>Équipez<br>vos équipes</h2><p>Sélectionnez vos produits, indiquez tailles et quantités, puis envoyez votre demande : nous revenons vers vous avec un devis.</p></div>
<a class="btn btn-n rv" style="--d:120" href="{self.href(ch, 'devis/index.html')}">Demander un devis {FLECHE}</a>
</div></section>"""

    # -- pages ---------------------------------------------------------------
    def accueil(self):
        ch = "index.html"
        zones = [f for f in sorted(self.familles, key=lambda f: f.get("ordre_corps", 99)) if f.get("zone")][:6]
        corps_items = []
        for i, f in enumerate(zones):
            v = self.visuel_famille(f)
            img = f'<img src="{self.asset(ch, v)}" alt="" width="400" height="400" decoding="async">' if v else ""
            n = len(self.par_fam[f["slug"]])
            corps_items.append(
                f'<li style="--i:{i}"><a href="{self.href(ch, self.chemin_famille(f))}">{img}'
                f'<span><em>{e(f["zone"])}</em><small>{e(f.get("nom_court") or f["nom"])} · {n} produit{"s" if n > 1 else ""}</small></span></a></li>')
        normes = self.normes_catalogue()
        tuiles = []
        for i, f in enumerate(self.familles):
            v = self.visuel_famille(f)
            n = len(self.par_fam[f["slug"]])
            img = f'<img src="{self.asset(ch, v)}" alt="" width="400" height="400" loading="lazy" decoding="async">' if v else ""
            tuiles.append(
                f'<a class="fam rv" style="--d:{(i % 4) * 70}" href="{self.href(ch, self.chemin_famille(f))}">'
                f'<h3>{e(f["nom"])}</h3><p>{n} produit{"s" if n > 1 else ""}</p>{img}<span class="fleche">{FLECHE}</span></a>')
        cartes_normes = "".join(
            f'<a class="norme rv" style="--d:{(i % 3) * 80}" href="{self.href(ch, self.chemin_famille(f))}"><b>{e(f.get("nom_court") or f["nom"])}</b>'
            f'<span class="chips">{"".join(f"<span class=chip-n>{e(n)}</span>" for n in liste[:14])}</span></a>'
            for i, (f, liste) in enumerate(normes))
        sec_normes = ""
        if normes:
            sec_normes = f"""<section class="sec noir" id="normes"><div class="wrap">
<div class="sec-t rv"><h2 class="h2">Normes et<br>conformité</h2><p>Uniquement les normes et marquages imprimés dans le catalogue du fabricant, famille par famille. Le détail figure sur chaque fiche produit.</p></div>
<div class="normes">{cartes_normes}</div>
<p class="note rv">Ces mentions reprennent le catalogue du fabricant. Pour toute question sur la conformité d'un produit, contactez-nous avant de commander.</p>
</div></section>"""
        nb_fam = len(self.familles)
        sous = self.cfg.get("accroche") or ("Chaussures de sécurité, vêtements haute visibilité, gants, casques, lunettes et protections auditives"
                                             " pour les professionnels du BTP et de l'industrie. Composez votre sélection, nous vous envoyons un devis.")
        corps = f"""<section class="hero" aria-labelledby="titre-accueil"><div class="wrap hero-in">
<div class="hero-txt">
<h1 class="h1" id="titre-accueil"><span class="e" style="--d:60">Protection</span><span class="e" style="--d:160">de la tête</span><span class="e" style="--d:260">aux pieds.</span></h1>
<p class="sous e" style="--d:420">{e(sous)}</p>
<div class="ctas e" style="--d:520"><a class="btn btn-j" href="{self.href(ch, 'catalogue/index.html')}">Voir le catalogue {FLECHE}</a><a class="btn btn-g" href="{self.href(ch, 'devis/index.html')}">Demander un devis</a></div>
<p class="faits e" style="--d:640"><span><b>{len(self.produits)}</b>produits</span><span><b>{nb_fam}</b>familles</span><span><b>Devis</b>sans engagement</span></p>
</div>
<ol class="corps" aria-label="Les familles, de la tête aux pieds">{"".join(corps_items)}</ol>
</div></section>
<div class="bande" aria-hidden="true"></div>
<section class="sec" id="familles"><div class="wrap">
<div class="sec-t rv"><h2 class="h2">Le catalogue<br>par familles</h2><p>{len(self.produits)} produits {e(self.marque)} répartis en {nb_fam} familles. Chaque fiche reprend les matières, tailles, conditionnements et normes du catalogue.</p></div>
<div class="fams{" par3" if nb_fam % 3 == 0 and nb_fam % 4 else ""}{" reste2" if nb_fam % 4 == 2 else ""}{" reste1-3" if nb_fam % 3 == 1 else ""}">{"".join(tuiles)}</div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
<div class="sec-t rv"><h2 class="h2">Votre devis<br>en trois étapes</h2><p>Pas de paiement en ligne : vous nous dites ce qu'il vous faut, nous vous répondons avec nos prix.</p></div>
<ol class="etapes">
<li class="rv">{I_LISTE}<h3>Sélectionnez</h3><p>Ajoutez les produits à votre devis avec la taille et la quantité voulues.</p></li>
<li class="rv" style="--d:90">{I_ENVOI}<h3>Envoyez</h3><p>Indiquez vos coordonnées et vos précisions (lieu de livraison, délai souhaité), puis envoyez la demande.</p></li>
<li class="rv" style="--d:180">{I_DEVIS}<h3>Recevez</h3><p>Nous revenons vers vous avec un devis pour votre sélection.</p></li>
</ol>
</div></section>
{sec_normes}
{self.appel(ch)}"""
        titre = f"{self.nom} : EPI pour le BTP et l'industrie, de la tête aux pieds"
        desc = (f"{len(self.produits)} équipements de protection individuelle {self.marque} pour le BTP et l'industrie : "
                f"{', '.join(f['nom'].lower() for f in self.familles[:4])}… Prix sur demande, demande de devis en ligne.")
        ld = {"@context": "https://schema.org", "@type": "WebSite", "name": self.nom, "inLanguage": "fr-FR"}
        if self.url_site:
            ld["url"] = self.url_site
        self.page(ch, titre, desc, corps, jsonld=ld, image=self.cfg.get("image_partage"),
                  recherche="Page d'accueil d'un site catalogue d'équipements de protection individuelle pour le BTP, noir et jaune : grand titre « Protection de la tête aux pieds », familles de produits de la tête aux pieds, normes imprimées et demande de devis.")

    def catalogue(self):
        ch = "catalogue/index.html"
        fil = [("Accueil", "index.html"), ("Catalogue", None)]
        filtres = "".join(f'<button type="button" data-filtre="{e(f["slug"])}" aria-pressed="false">{e(f.get("nom_court") or f["nom"])}</button>' for f in self.familles)
        groupes = "".join(
            f'<section class="groupe" aria-labelledby="g-{e(f["slug"])}"><h2 id="g-{e(f["slug"])}"><a href="{self.href(ch, self.chemin_famille(f))}">{e(f["nom"])}</a></h2>'
            f'<ul class="grille">{"".join(self.carte(ch, dict(p, tags=[p["famille"]] + (p.get("tags") or []))) for p in self.par_fam[f["slug"]])}</ul></section>'
            for f in self.familles)
        corps = f"""<section class="tete"><div class="wrap"><div>
{self.fil(ch, fil, clair=False)}
<h1 class="h-page">Catalogue</h1>
<p class="intro">Les {len(self.produits)} produits du catalogue {e(self.marque)}, classés par famille. Cherchez une référence, un type de produit ou une norme.</p>
</div></div></section>
<section class="sec" style="padding-top:28px"><div class="wrap">
<div class="outils"><label class="recherche"><span class="sr">Rechercher un produit</span>{LOUPE}<input id="recherche" type="search" placeholder="Référence, produit, norme…" autocomplete="off"></label><span class="resultat" id="nb-resultats" aria-live="polite">{len(self.produits)} produits</span></div>
<div class="filtres" role="group" aria-label="Filtrer par famille"><button type="button" data-filtre="" aria-pressed="true">Tout</button>{filtres}</div>
<p class="vide" id="aucun" hidden>Aucun produit ne correspond à votre recherche.</p>
{groupes}
</div></section>
{self.appel(ch)}"""
        ld = {"@context": "https://schema.org", "@graph": [x for x in [
            {"@type": "CollectionPage", "name": f"Catalogue {self.nom}", "inLanguage": "fr-FR"}, self.fil_ld(fil)] if x]}
        self.page(ch, f"Catalogue EPI : {len(self.produits)} produits {self.marque} | {self.nom}",
                  f"Tout le catalogue {self.marque} : {len(self.produits)} équipements de protection individuelle classés par famille, avec recherche par référence. Prix sur demande.",
                  corps, jsonld=ld)

    def famille(self, f):
        ch = self.chemin_famille(f)
        prods = self.par_fam[f["slug"]]
        fil = [("Accueil", "index.html"), ("Catalogue", "catalogue/index.html"), (f["nom"], None)]
        v = self.visuel_famille(f)
        img = f'<img class="tete-img" src="{self.asset(ch, v)}" alt="" width="400" height="400">' if v else ""
        sous_types = []
        for p in prods:
            for t in p.get("tags") or []:
                if t not in sous_types:
                    sous_types.append(t)
        filtres = ""
        if len(sous_types) > 1:
            filtres = ('<div class="filtres" role="group" aria-label="Filtrer"><button type="button" data-filtre="" aria-pressed="true">Tout</button>'
                       + "".join(f'<button type="button" data-filtre="{e(t)}" aria-pressed="false">{e(t)}</button>' for t in sous_types) + "</div>")
        intro = f.get("intro") or (f"{len(prods)} produits {self.marque} de la famille {f['nom'].lower()}. Chaque fiche reprend les informations du catalogue du fabricant.")
        corps = f"""<section class="tete"><div class="wrap"><div>
{self.fil(ch, fil, clair=False)}
<h1 class="h-page{" long" if len(f["nom"]) > 28 else (" moyen" if len(f["nom"]) > 20 else "")}">{e(f["nom"])}</h1>
<p class="intro">{e(intro)}</p>
<span class="compte">{len(prods)} produit{"s" if len(prods) > 1 else ""}</span>
</div>{img}</div></section>
<section class="sec" style="padding-top:28px"><div class="wrap">
{filtres}
<span class="sr" id="nb-resultats" aria-live="polite"></span>
<ul class="grille">{"".join(self.carte(ch, p) for p in prods)}</ul>
</div></section>
{self.appel(ch)}"""
        titre = f.get("seo_titre") or f"{f['nom']} {self.marque} : {len(prods)} modèles | {self.nom}"
        desc = f.get("seo_description") or intro + " Prix sur demande, devis en ligne."
        ld = {"@context": "https://schema.org", "@graph": [x for x in [
            {"@type": "CollectionPage", "name": f["nom"], "inLanguage": "fr-FR"}, self.fil_ld(fil)] if x]}
        self.page(ch, titre, desc, corps, jsonld=ld, image=v)

    def produit(self, p):
        ch = self.chemin_produit(p)
        f = self.fam[p["famille"]]
        fil = [("Accueil", "index.html"), ("Catalogue", "catalogue/index.html"), (f["nom"], self.chemin_famille(f)), (p.get("reference") or p.get("nom"), None)]
        imgs = p.get("images") or []
        mini = ""
        if len(imgs) > 1:
            boutons = []
            for i, src in enumerate(imgs):
                s4 = src.replace("-900.", "-400.")
                gros = s4 if self.leger else src
                jeu = "" if self.leger else f' data-srcset="{self.asset(ch, s4)} 400w, {self.asset(ch, src)} 900w"'
                boutons.append(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}" aria-label="Photo {i + 1}" '
                               f'data-src="{self.asset(ch, gros)}"{jeu}>'
                               f'<img src="{self.asset(ch, s4)}" alt="" width="76" height="76" loading="lazy"></button>')
            mini = f'<div class="g-mini">{"".join(boutons)}</div>'
        tailles = p.get("tailles")
        if tailles:
            radios = "".join(f'<label><input type="radio" name="taille" value="{e(t)}"><span>{e(t)}</span></label>' for t in tailles)
            bloc_taille = f'<fieldset class="champ" style="border:0;padding:0;margin:0"><legend class="lab">Taille</legend><div class="tailles">{radios}</div><p class="erreur" id="err-taille" hidden>Choisissez une taille.</p></fieldset>'
        else:
            bloc_taille = ""
        unite = p.get("unite") or ""
        lignes = [("Référence", e(p.get("reference")) if not manquant(p.get("reference")) else ac(), "")]
        labels = set()
        for c in p.get("caracteristiques") or []:
            labels.add(str(c.get("label")))
            if manquant(c.get("valeur")) and self.cacher_ac:
                continue
            if c.get("a_confirmer"):
                lignes.append((e(c.get("label")), f'{e(c.get("valeur"))} {ac("à confirmer")}', "ac-l"))
            else:
                lignes.append((e(c.get("label")), valeur(c.get("valeur")), ""))
        def manque(lib, groupe):
            if not (labels & groupe) and not self.cacher_ac:
                lignes.append((lib, ac(), "ac-l"))
        manque("Matières", {"Matière", "Matières", "Tige", "Tissu", "Support", "Sangle", "Matière (tableau)"})
        if not tailles and f.get("tailles_requises", True):
            manque("Tailles", {"Tailles", "Pointures", "Taille", "Taille (tour de tête)", "Longueur", "Longueurs"})
        if p.get("conditionnement"):
            lignes.append(("Conditionnement", e(p["conditionnement"]), ""))
        elif not self.cacher_ac:
            lignes.append(("Conditionnement", ac(), "ac-l"))
        a_normes_txt = any(l.startswith("Norme") for l in labels)
        if p.get("normes") and not a_normes_txt:
            lignes.append(("Normes et marquages", "".join(f'<span class="chip chip-n">{e(n)}</span> ' for n in p["normes"]), ""))
        elif not p.get("normes") and not a_normes_txt and not self.cacher_ac:
            lignes.append(("Normes et marquages", ac(), "ac-l"))
        if self.marque:
            lignes.append(("Marque", e(self.marque), ""))
        dl = "".join(f'<div{f" class={k}" if k else ""}><dt>{l}</dt><dd>{v}</dd></div>' for l, v, k in lignes)
        pts = p.get("points") or []
        points_html = (f'<ul class="points">{"".join(f"<li>{e(x)}</li>" for x in pts)}</ul>') if pts else ""
        desc_txt = p.get("description")
        desc_html = f'<p class="f-desc">{e(desc_txt)}</p>' if not manquant(desc_txt) else (f'<p class="f-desc ac-l">Description : {ac()}</p>' if not self.cacher_ac else "")
        voisins = [x for x in self.par_fam[f["slug"]] if x["slug"] != p["slug"]]
        i0 = self.par_fam[f["slug"]].index(p)
        voisins = (voisins[i0:] + voisins[:i0])[:4]
        sec_voisins = ""
        if voisins:
            sec_voisins = f"""<section class="voisins"><div class="wrap"><h2>Dans la même famille</h2>
<ul class="grille">{"".join(self.carte(ch, x) for x in voisins)}</ul></div></section>"""
        img_principale = self.image(p, 400) or ""
        corps = f"""<div class="wrap">
{self.fil(ch, fil)}
<div class="fiche">
<div class="galerie"><div class="g-main">{self.img_tag(ch, p, classe_taille="fiche", priorite=True)}</div>{mini}</div>
<div class="f-info">
<div class="f-marque">{f'<span class="ref">Réf. {e(p["reference"])}</span>' if p.get("reference") else '<span class="ac">Réf. à compléter</span>'}{f"<span>{e(self.marque)}</span>" if self.marque else ""}<a href="{self.href(ch, self.chemin_famille(f))}">{e(f["nom"])}</a></div>
<h1 class="f-titre">{e(p.get("nom"))}</h1>
{desc_html}
<form class="f-achat" id="ajout" data-slug="{e(p["slug"])}" data-ref="{e(p.get("reference") or "")}" data-nom="{e(p.get("nom"))}" data-img="{e(img_principale)}" data-url="{e(self.href("index.html", ch))}" data-unite="{e(unite)}" novalidate>
<div class="f-prix">{self.prix_html(p, "strong", "")}<span>{"Tarif communiqué sur devis" if not isinstance(p.get("prix_ht"), (int, float)) else "Prix indicatif, confirmé sur devis"}</span></div>
{bloc_taille}
<div class="champ"><span class="lab" id="lab-qte">Quantité{f" ({e(unite)})" if unite else ""}</span>
<div class="ligne-achat"><div class="qte" role="group" aria-labelledby="lab-qte"><button type="button" data-pas="-1" aria-label="Diminuer la quantité">−</button><input name="qte" type="number" inputmode="numeric" min="1" value="1" aria-label="Quantité"><button type="button" data-pas="1" aria-label="Augmenter la quantité">+</button></div>
<button class="btn btn-j" type="submit">Ajouter au devis {FLECHE}</button></div></div>
<div class="rassure"><span>{COCHE}Devis sans engagement</span><span>{COCHE}Aucun paiement en ligne</span></div>
</form>
{f'<section class="specs" aria-labelledby="t-pts"><h2 id="t-pts">Points clés</h2>{points_html}</section>' if points_html else ''}
<section class="specs" aria-labelledby="t-specs"><h2 id="t-specs">Caractéristiques</h2><dl>{dl}</dl></section>
</div>
</div>
</div>
{sec_voisins}"""
        nom = p.get("nom") or p.get("reference")
        titre = p.get("seo_titre") or (f"{nom} · réf. {p['reference']} | {self.nom}" if p.get("reference") else f"{nom} | {self.nom}")
        morceaux = [f"{nom}, réf. {p['reference']}, {self.marque}." if p.get("reference") else f"{nom}, {self.marque}."]
        if p.get("matieres"):
            morceaux.append("Matières : " + ", ".join(p["matieres"]) + ".")
        if tailles:
            morceaux.append(f"Tailles {tailles[0]} à {tailles[-1]}." if len(tailles) > 2 else "Tailles : " + ", ".join(tailles) + ".")
        if p.get("normes"):
            morceaux.append("Normes : " + ", ".join(p["normes"]) + ".")
        morceaux.append("Prix sur demande, devis en ligne.")
        desc = p.get("seo_description") or (couper(desc_txt, 120) + " Prix sur demande, devis en ligne." if not manquant(desc_txt) else " ".join(morceaux))
        prod_ld = {"@type": "Product", "name": nom, "sku": p.get("reference"), "category": f["nom"]}
        if self.marque:
            prod_ld["brand"] = {"@type": "Brand", "name": self.marque}
        if not manquant(desc_txt):
            prod_ld["description"] = desc_txt
        if imgs and self.url_site:
            prod_ld["image"] = [self.url_site + i for i in imgs]
        if isinstance(p.get("prix_ht"), (int, float)) and p["prix_ht"] > 0 and self.url_site:
            prod_ld["offers"] = {"@type": "Offer", "priceCurrency": "EUR", "price": f"{p['prix_ht']:.2f}", "url": self.url_absolue(ch)}
        ld = {"@context": "https://schema.org", "@graph": [x for x in [prod_ld, self.fil_ld(fil)] if x]}
        self.page(ch, titre, desc, corps, jsonld=ld, image=imgs[0] if imgs else None)

    def devis(self):
        ch = "devis/index.html"
        c = self.cfg.get("contact", {})
        fcfg = self.cfg.get("formulaire_devis", {})
        email = c.get("email") if not manquant(c.get("email")) else ""
        corps = f"""<div class="wrap">
{self.fil(ch, [("Accueil", "index.html"), ("Mon devis", None)])}
<h1 class="h-page" style="margin-top:4px">Mon devis</h1>
<div class="devis">
<section aria-labelledby="t-sel"><h2 class="sr" id="t-sel">Ma sélection</h2>
<div id="devis-vide" class="vide">Votre sélection est vide. Parcourez le <a href="{self.href(ch, 'catalogue/index.html')}">catalogue</a> et ajoutez des produits avec le bouton « Ajouter au devis ».</div>
<div id="devis-plein" hidden><p class="resultat" id="nb-lignes" aria-live="polite"></p>
<ul class="lignes" id="lignes" style="margin-top:10px"></ul>
<p style="margin-top:16px"><a href="{self.href(ch, 'catalogue/index.html')}">Ajouter d'autres produits</a></p></div>
</section>
<div class="d-form">
<form id="form-devis" data-endpoint="{e(fcfg.get('endpoint') or '')}" data-email="{e(email)}" data-suite="{self.href(ch, 'devis/confirmation/index.html')}">
<h2>Vos coordonnées</h2>
<div class="deux">
<div class="champ"><label for="nom">Nom et prénom *</label><input id="nom" name="nom" autocomplete="name" required></div>
<div class="champ"><label for="societe">Société</label><input id="societe" name="societe" autocomplete="organization"></div>
</div>
<div class="deux">
<div class="champ"><label for="email">E-mail *</label><input id="email" name="email" type="email" autocomplete="email" required></div>
<div class="champ"><label for="telephone">Téléphone</label><input id="telephone" name="telephone" type="tel" autocomplete="tel"></div>
</div>
<div class="champ"><label for="message">Message</label><textarea id="message" name="message" placeholder="Lieu de livraison, délai souhaité, précisions sur les tailles…"></textarea></div>
<div class="piege" aria-hidden="true"><label>Site web <input name="site_web" tabindex="-1" autocomplete="off"></label></div>
<label class="case"><input type="checkbox" name="rgpd" required><span>J'accepte que mes coordonnées soient utilisées pour traiter ma demande de devis (voir la <a href="{self.href(ch, 'confidentialite/index.html')}">politique de confidentialité</a>). *</span></label>
<p class="alerte" id="alerte-devis" role="alert" hidden></p>
<button class="btn btn-j btn-l" type="submit">Envoyer ma demande {FLECHE}</button>
<p class="resultat">* Champs obligatoires. Aucun paiement en ligne.</p>
</form>
</div>
</div>
</div>"""
        self.page(ch, f"Mon devis | {self.nom}", "Votre sélection de produits et le formulaire de demande de devis.", corps, noindex=True)

    def confirmation(self):
        ch = "devis/confirmation/index.html"
        corps = f"""<div class="wrap texte" id="confirmation" style="max-width:56rem">
<div id="c-envoye" hidden><span class="ok">{COCHE}</span><h1 class="h-page" style="margin-top:18px">Demande envoyée</h1><p style="margin-top:14px">Merci : votre demande de devis nous est parvenue. Nous revenons vers vous à l'adresse e-mail indiquée.</p></div>
<div id="c-email" hidden><h1 class="h-page">Dernière étape</h1><p style="margin-top:14px">Votre demande est prête. Envoyez-la par e-mail à <b data-email></b> : le bouton ouvre votre messagerie avec la demande déjà rédigée. Si rien ne s'ouvre, copiez la demande et envoyez-la à cette adresse.</p><p class="ctas" style="margin-top:20px"><a class="btn btn-j" id="lien-mail" href="#">Ouvrir l'e-mail de demande {FLECHE}</a></p></div>
<div id="c-non-configure" hidden><h1 class="h-page">Demande prête</h1><p class="alerte" style="margin-top:16px">L'envoi des demandes n'est pas encore configuré sur ce site : l'adresse e-mail de réception reste à compléter.</p><p style="margin-top:12px">Votre sélection est conservée. Vous pouvez copier la demande ci-dessous.</p></div>
<div id="c-aucun" hidden><h1 class="h-page">Aucune demande en cours</h1><p style="margin-top:14px"><a href="{self.href(ch, 'devis/index.html')}">Retour à mon devis</a></p></div>
<div id="c-recap" hidden><h2>Votre demande</h2><pre class="recap" data-recap></pre>
<p class="ctas" style="margin-top:14px"><button class="btn btn-g" type="button" id="copier">Copier la demande</button><button class="btn btn-g" type="button" id="vider">Vider ma sélection</button><a class="btn btn-g" href="{self.href(ch, 'catalogue/index.html')}">Retour au catalogue</a></p></div>
</div>"""
        self.page(ch, f"Demande de devis | {self.nom}", "Confirmation de votre demande de devis.", corps, noindex=True)

    def page_texte(self, ch, cle, titre_page, titre_seo, desc, contenu, fil_nom):
        corps = f"""<div class="wrap texte">
{self.fil(ch, [("Accueil", "index.html"), (fil_nom, None)])}
<h1 class="h-page" style="margin-top:4px">{titre_page}</h1>
{contenu}
</div>"""
        self.page(ch, titre_seo, desc, corps, actif=cle)

    def pages_fixes(self):
        c = self.cfg.get("contact", {})
        s = self.cfg.get("societe", {})
        v = valeur
        noms_fam = ", ".join(f["nom"].lower() for f in self.familles)
        marque = self.marque or "du fabricant"
        # À propos
        self.page_texte("a-propos/index.html", "a-propos", "À propos", f"À propos | {self.nom}",
                        f"{self.nom} propose des équipements de protection individuelle {self.marque} pour le BTP et l'industrie, sur devis.",
                        f"""<p style="margin-top:18px">{e(self.nom)} propose une sélection d'équipements de protection individuelle de la marque {e(marque)} pour les professionnels du BTP et de l'industrie : {e(noms_fam)}.</p>
<p>Le site fonctionne en mode catalogue : vous choisissez les produits, les tailles et les quantités, puis vous envoyez une demande de devis. Il n'y a pas de paiement en ligne.</p>
<p>Les caractéristiques, tailles, conditionnements et normes affichés sur les fiches reprennent le catalogue du fabricant. Pour toute précision sur un produit, <a href="{self.href('a-propos/index.html', 'contact/index.html')}">contactez-nous</a>.</p>
<h2>Qui sommes-nous</h2>
<p>{ac("Présentation de l'entreprise à compléter")}</p>""", "À propos")
        # Contact
        def coord(lib, val, lien=None):
            if manquant(val):
                return f"<div><dt>{lib}</dt><dd>{ac()}</dd></div>"
            if lien:
                return f'<div><dt>{lib}</dt><dd><a href="{e(lien)}">{e(val)}</a></dd></div>'
            return f"<div><dt>{lib}</dt><dd>{e(val)}</dd></div>"
        tel = c.get("telephone")
        self.page_texte("contact/index.html", "contact", "Contact", f"Contact | {self.nom}",
                        f"Contacter {self.nom} : demande de devis, question sur un produit ou une norme.",
                        f"""<p style="margin-top:18px">Pour une demande de prix, le plus simple est de composer votre sélection puis d'envoyer une <a href="{self.href('contact/index.html', 'devis/index.html')}">demande de devis</a>. Pour toute autre question, voici nos coordonnées.</p>
<dl class="coord">
{coord("E-mail", c.get("email"), "mailto:" + str(c.get("email")))}
{coord("Téléphone", tel, "tel:" + re.sub(r"[^0-9+]", "", str(tel or "")))}
{coord("Adresse", c.get("adresse"))}
{coord("Horaires", c.get("horaires"))}
</dl>
<p class="ctas" style="margin-top:28px"><a class="btn btn-j" href="{self.href('contact/index.html', 'devis/index.html')}">Demander un devis {FLECHE}</a><a class="btn btn-g" href="{self.href('contact/index.html', 'catalogue/index.html')}">Voir le catalogue</a></p>""", "Contact")
        # Mentions légales
        brouillon = '<p class="alerte" style="margin-top:18px">Brouillon : les champs « À compléter » sont à remplir et le texte est à faire valider par un professionnel du droit avant la mise en ligne.</p>'
        self.page_texte("mentions-legales/index.html", "mentions", "Mentions légales", f"Mentions légales | {self.nom}",
                        f"Mentions légales du site {self.nom}.",
                        f"""{brouillon}
<h2>Éditeur du site</h2>
<ul>
<li>Raison sociale : {v(s.get("raison_sociale"))}</li>
<li>Forme juridique et capital : {v(s.get("forme_juridique"))} · {v(s.get("capital"))}</li>
<li>Siège social : {v(s.get("siege"))}</li>
<li>SIRET : {v(s.get("siret"))}</li>
<li>Immatriculation (RCS ou RNE) : {v(s.get("rcs"))}</li>
<li>Numéro de TVA intracommunautaire : {v(s.get("tva"))}</li>
<li>E-mail : {v(c.get("email"))} · Téléphone : {v(c.get("telephone"))}</li>
<li>Directeur ou directrice de la publication : {v(s.get("directeur_publication"))}</li>
</ul>
<h2>Hébergement</h2>
<p>Hébergeur (nom, adresse, téléphone) : {v(s.get("hebergeur"))}</p>
<h2>Propriété intellectuelle</h2>
<p>Les textes, la mise en page et les éléments graphiques du site sont protégés. Les photos et la marque {e(marque)} appartiennent à leurs titulaires respectifs ; les visuels des produits proviennent du catalogue du fabricant.</p>
<h2>Données personnelles et stockage local</h2>
<p>Le traitement des données envoyées par le formulaire de devis est décrit dans la <a href="{self.href('mentions-legales/index.html', 'confidentialite/index.html')}">politique de confidentialité</a>. Le site ne dépose pas de cookie de mesure d'audience ni de publicité. Il garde votre sélection de produits dans votre navigateur (stockage local) uniquement pour constituer votre demande de devis.</p>""", "Mentions légales")
        # CGV
        self.page_texte("cgv/index.html", "cgv", "Conditions générales de vente", f"Conditions générales de vente | {self.nom}",
                        f"Conditions générales de vente de {self.nom} (brouillon).",
                        f"""{brouillon}
<h2>1. Objet et champ d'application</h2>
<p>Les présentes conditions s'appliquent aux ventes conclues entre {v(s.get("raison_sociale"))} (le vendeur) et ses clients professionnels, sur la base d'un devis accepté. Clientèle concernée (professionnels uniquement ou aussi particuliers) : {ac()}</p>
<h2>2. Devis et commande</h2>
<p>Le site permet d'envoyer une demande de devis ; il ne permet pas de commander ni de payer en ligne. La vente est conclue à l'acceptation écrite du devis par le client. Durée de validité des devis : {ac()}</p>
<h2>3. Prix</h2>
<p>Les prix sont indiqués sur le devis, en euros. Hors taxes ou toutes taxes comprises, frais de livraison et d'emballage : {ac()}</p>
<h2>4. Paiement</h2>
<p>Modalités et délais de paiement, acompte éventuel : {ac()}</p>
<p>En cas de retard de paiement entre professionnels, des pénalités de retard sont dues ainsi que l'indemnité forfaitaire pour frais de recouvrement de 40 € prévue par l'article L441-10 du Code de commerce. Taux des pénalités : {ac()}</p>
<h2>5. Livraison</h2>
<p>Zones desservies, délais indicatifs, frais et transfert des risques : {ac()}</p>
<h2>6. Réception et réclamations</h2>
<p>Délai et forme des réserves à la livraison, conditions de retour : {ac()}</p>
<h2>7. Garanties</h2>
<p>Les produits bénéficient des garanties légales applicables. Garantie commerciale éventuelle : {ac()}</p>
<h2>8. Responsabilité</h2>
<p>Le client choisit les équipements adaptés aux risques de ses postes de travail et vérifie les normes requises pour son activité. Limitation de responsabilité éventuelle : {ac()}</p>
<h2>9. Réserve de propriété</h2>
<p>Clause de réserve de propriété (transfert de propriété au paiement complet) : {ac("À compléter ou à supprimer")}</p>
<h2>10. Données personnelles</h2>
<p>Voir la <a href="{self.href('cgv/index.html', 'confidentialite/index.html')}">politique de confidentialité</a>.</p>
<h2>11. Droit applicable et litiges</h2>
<p>Les présentes conditions sont soumises au droit français. Tribunal compétent et démarche amiable préalable : {ac()}</p>""", "CGV")
        # Confidentialité
        self.page_texte("confidentialite/index.html", "confidentialite", "Confidentialité", f"Politique de confidentialité | {self.nom}",
                        f"Comment {self.nom} traite les données envoyées par le formulaire de demande de devis.",
                        f"""{brouillon}
<h2>Responsable du traitement</h2>
<p>{v(s.get("raison_sociale"))}, {v(s.get("siege"))}. Contact pour les données personnelles : {v(c.get("email"))}</p>
<h2>Données collectées</h2>
<p>Quand vous envoyez une demande de devis : nom, société, adresse e-mail, téléphone, message, et les produits, tailles et quantités choisis.</p>
<h2>Finalité et base légale</h2>
<p>Ces données servent uniquement à répondre à votre demande de devis et à son suivi commercial (mesures précontractuelles prises à votre demande, article 6.1.b du RGPD).</p>
<h2>Destinataires</h2>
<p>Personnes habilitées du vendeur et, le cas échéant, prestataire d'envoi des formulaires : {ac()}</p>
<h2>Durée de conservation</h2>
<p>{ac()}</p>
<h2>Vos droits</h2>
<p>Vous pouvez demander l'accès à vos données, leur rectification, leur effacement, la limitation du traitement, vous y opposer et demander leur portabilité, à l'adresse de contact ci-dessus. Vous pouvez aussi adresser une réclamation à la CNIL (cnil.fr).</p>
<h2>Stockage local et cookies</h2>
<p>Le site ne dépose pas de cookie de mesure d'audience ni de publicité. Votre sélection de produits est gardée dans votre navigateur (stockage local) pour constituer votre demande ; vous pouvez la vider à tout moment depuis la page de confirmation ou en effaçant les données du site dans votre navigateur.</p>""", "Confidentialité")

    def page_404(self):
        corps = f"""<section class="tete"><div class="wrap"><div>
<h1 class="h-page">Page<br>introuvable</h1>
<p class="intro">Cette page n'existe pas ou a été déplacée.</p>
<p class="ctas" style="margin-top:24px"><a class="btn btn-j" href="{self.url_site + 'catalogue/' if self.url_site and not self.apercu else 'catalogue/index.html'}">Voir le catalogue {FLECHE}</a><a class="btn btn-g" href="{self.url_site or 'index.html'}">Accueil</a></p>
</div></div></section>"""
        self.page("404.html", f"Page introuvable | {self.nom}", "Page introuvable.", corps, noindex=True)

    def plan(self):
        if not self.url_site:
            return
        exclus = {"devis/index.html", "devis/confirmation/index.html", "404.html"}
        jour = dt.date.today().isoformat()
        urls = "".join(f"<url><loc>{e(self.url_absolue(ch))}</loc><lastmod>{jour}</lastmod></url>\n" for ch in self.pages if ch not in exclus)
        (RACINE / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n', encoding="utf-8")
        (RACINE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {self.url_site}sitemap.xml\n", encoding="utf-8")

    def tout(self):
        self.accueil()
        self.catalogue()
        for f in self.familles:
            self.famille(f)
        for p in self.produits:
            self.produit(p)
        self.devis()
        self.confirmation()
        self.pages_fixes()
        self.page_404()
        self.plan()


def nettoyer_anciennes_pages():
    if not LISTE_PAGES.exists():
        return
    for ligne in LISTE_PAGES.read_text(encoding="utf-8").splitlines():
        ch = ligne.strip()
        if not ch or ".." in ch or not ch.endswith(".html"):
            continue
        f = RACINE / ch
        if f.is_file():
            f.unlink()
            d = f.parent
            while d != RACINE and d.is_dir() and not any(d.iterdir()):
                d.rmdir()
                d = d.parent


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apercu", action="store_true", help="liens explicites vers index.html (aperçu, ouverture locale)")
    ap.add_argument("--leger", action="store_true", help="aperçu allégé : photos 400 px uniquement (implique --apercu)")
    ap.add_argument("--donnees", type=Path, default=RACINE / "data", help="dossier des fichiers JSON")
    args = ap.parse_args()
    site = Site(args.donnees, args.apercu or args.leger, args.leger)
    nettoyer_anciennes_pages()
    site.tout()
    LISTE_PAGES.write_text("\n".join(site.pages) + "\n", encoding="utf-8")
    print(f"{len(site.pages)} pages générées · {len(site.produits)} produits · {len(site.familles)} familles"
          + (" · mode aperçu" if args.apercu else ""))


if __name__ == "__main__":
    main()
