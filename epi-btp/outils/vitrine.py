#!/usr/bin/env python3
"""Vitrine du site en UN seul fichier HTML autonome.

Contenu : la page d'accueil, puis tout le catalogue (238 produits classés par famille,
avec la recherche et les filtres). Styles, polices, photos et script sont intégrés :
le fichier s'ouvre seul, sans connexion, et peut être envoyé tel quel.
Les fiches produit détaillées, le panier-devis et les pages légales restent sur le site complet.

Usage, depuis le dossier du site :
    python3 outils/vitrine.py               -> vitrine.html
    python3 outils/vitrine.py --taille 400  -> photos plus nettes, fichier plus lourd
Pillow (pip install pillow) sert à réduire les photos ; sans lui, les photos 400 px sont reprises telles quelles.
"""
import argparse
import base64
import io
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]

try:
    from PIL import Image
except ImportError:  # repli : photos 400 px d'origine
    Image = None

MIME = {".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
        ".svg": "image/svg+xml", ".woff2": "font/woff2"}


def data_uri(octets, mime):
    return f"data:{mime};base64,{base64.b64encode(octets).decode()}"


class Integrateur:
    """Remplace les chemins d'images par des données intégrées (une seule conversion par image)."""

    def __init__(self, site, taille, qualite):
        self.site, self.taille, self.qualite, self.cache = site, taille, qualite, {}

    def photo(self, rel):
        if rel in self.cache:
            return self.cache[rel]
        chemin = self.site / rel
        source = chemin.with_name(chemin.name.replace("-400.webp", "-900.webp"))
        if Image is not None and "/produits/" in rel and source.exists():
            im = Image.open(source)
            if im.mode in ("RGBA", "LA", "P"):
                im = im.convert("RGBA")
                fond = Image.new("RGB", im.size, (255, 255, 255))
                fond.paste(im, mask=im.split()[-1])
                im = fond
            else:
                im = im.convert("RGB")
            im.thumbnail((self.taille, self.taille), Image.LANCZOS)
            tampon = io.BytesIO()
            im.save(tampon, "WEBP", quality=self.qualite, method=6)
            uri = data_uri(tampon.getvalue(), "image/webp")
        else:
            uri = data_uri(chemin.read_bytes(), MIME[chemin.suffix.lower()])
        self.cache[rel] = uri
        return uri

    def images(self, html):
        html = re.sub(r'\s+(?:srcset|sizes)="[^"]*"', "", html)
        return re.sub(r'src="(?:\.\./)*(assets/img/[^"]+)"', lambda m: f'src="{self.photo(m.group(1))}"', html)


def ancres(html, familles):
    """Liens vers les autres pages -> ancres internes à la vitrine."""
    def cible(m):
        url = m.group(1)
        propre = re.sub(r"^(?:\.\./)+", "", url)
        if propre.startswith(("#", "http", "mailto:", "tel:", "data:")):
            return m.group(0)
        chemin, _, frag = propre.partition("#")
        chemin = chemin.removesuffix("index.html").rstrip("/")
        if chemin == "":
            nouvelle = "#" + frag if frag else "#haut"
        elif chemin in familles:
            nouvelle = f"#g-{chemin}"
        elif chemin == "catalogue":
            nouvelle = "#catalogue"
        elif chemin.startswith("devis"):
            nouvelle = "#devis"
        elif chemin == "contact":
            nouvelle = "#contact"
        elif chemin in ("a-propos", "mentions-legales", "cgv", "confidentialite"):
            nouvelle = "#pied"
        else:
            nouvelle = "#catalogue"
        return f'href="{nouvelle}"'
    return re.sub(r'href="([^"]*)"', cible, html)


CSS_VITRINE = """
/* vitrine en un seul fichier */
@media (prefers-reduced-motion:no-preference){html{scroll-behavior:smooth}}
.vitrine .carte{cursor:default}
"""

JS_VITRINE = """
{
  /* Vitrine : un lien vers une famille ou vers le catalogue réaffiche tous les produits avant de défiler. */
  document.addEventListener("click", (e) => {
    const a = e.target.closest('a[href^="#g-"], a[href="#catalogue"]');
    if (a) {
      const champ = document.getElementById("recherche");
      if (champ) champ.value = "";
      const tout = document.querySelector('.filtres button[data-filtre=""]');
      if (tout) tout.click();
    }
  });
}
"""


def construire(site, taille, qualite):
    import json
    donnees = json.loads((site / "data" / "products.json").read_text(encoding="utf-8"))
    familles = [f["slug"] for f in donnees["familles"]]
    integ = Integrateur(site, taille, qualite)

    accueil = (site / "index.html").read_text(encoding="utf-8")
    catalogue = (site / "catalogue" / "index.html").read_text(encoding="utf-8")
    css = (site / "assets" / "css" / "site.css").read_text(encoding="utf-8")
    js = (site / "assets" / "js" / "site.js").read_text(encoding="utf-8")

    # Styles : polices intégrées
    css = re.sub(r"url\(\.\./fonts/([^)]+)\)",
                 lambda m: f'url("{data_uri((site / "assets" / "fonts" / m.group(1)).read_bytes(), "font/woff2")}")', css)

    # En-tête du document
    titre = re.search(r"<title>.*?</title>", accueil, re.S).group(0)
    description = re.search(r'<meta name="description"[^>]*>', accueil).group(0)
    icone = data_uri((site / "assets" / "img" / "favicon.svg").read_bytes(), "image/svg+xml")

    # Corps de l'accueil
    corps = accueil[accueil.index("<body>") + len("<body>"):accueil.index("</body>")]
    corps = re.sub(r'<script src="[^"]*site\.js"[^>]*></script>', "", corps)
    corps = corps.replace('<section class="sec" style="padding-top:0">', '<section class="sec" id="devis" style="padding-top:0">', 1)
    corps = corps.replace('<footer class="pied">', '<footer class="pied" id="pied">', 1)
    corps = corps.replace("<div><h2>Contact</h2>", '<div id="contact"><h2>Contact</h2>', 1)

    # Catalogue complet : en-tête + recherche, filtres et groupes par famille
    main = catalogue[catalogue.index('<main id="contenu">') + len('<main id="contenu">'):catalogue.index("</main>")]
    main = re.sub(r'<section class="appel">.*?</section>', "", main, flags=re.S)
    main = re.sub(r'<ol class="fil".*?</ol>', "", main, flags=re.S)
    main = main.replace('<section class="tete">', '<section class="tete" id="catalogue">', 1)
    main = re.sub(r'<h1 class="h-page">(.*?)</h1>', r'<h2 class="h-page">Tout le catalogue</h2>', main, count=1)
    main = re.sub(r'<h2 id="g-([^"]+)"><a href="[^"]*">(.*?)</a></h2>', r'<h2 id="g-\1">\2</h2>', main)
    main = re.sub(r'<a class="carte" href="[^"]*">(.*?)</a>', r'<div class="carte">\1</div>', main, flags=re.S)
    main = re.sub(r'\s+data-prix="[^"]*"', "", main)
    corps = corps.replace("</main>", main + "</main>", 1)

    corps = integ.images(ancres(corps, familles))
    reste = re.findall(r'href="(?!#|https?:|mailto:|tel:)[^"]*"', corps)
    if reste:
        raise SystemExit(f"liens non convertis : {reste[:5]}")

    return f"""<!DOCTYPE html>
<html lang="fr" data-racine="" class="vitrine">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{titre}
{description}
<meta name="robots" content="noindex">
<meta name="theme-color" content="#0b0b0c">
<link rel="icon" href="{icone}" type="image/svg+xml">
<style>
{css}
{CSS_VITRINE}
</style>
<script>document.documentElement.classList.add("js")</script>
</head>
<body id="haut">{corps}<script>
{js}
</script>
<script>{JS_VITRINE}</script>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--taille", type=int, default=360, help="côté des photos en pixels (360 par défaut)")
    ap.add_argument("--qualite", type=int, default=72, help="qualité WebP des photos (72 par défaut)")
    ap.add_argument("--sortie", type=Path, default=RACINE / "vitrine.html")
    args = ap.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        copie = Path(tmp) / "site"
        copie.mkdir()
        for nom in ("data", "assets", "outils"):
            shutil.copytree(RACINE / nom, copie / nom)
        # Les pages sont générées dans une copie, en mode aperçu : le site lui-même n'est pas modifié.
        subprocess.run([sys.executable, "-I", str(copie / "outils" / "generer.py"), "--apercu"],
                       check=True, cwd=copie, stdout=subprocess.DEVNULL)
        html = construire(copie, args.taille, args.qualite)
    args.sortie.write_text(html, encoding="utf-8")
    print(f"{args.sortie.name} : {len(html.encode()) / 1e6:.1f} Mo")


if __name__ == "__main__":
    main()
