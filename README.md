# GUMBOUM — boutique (version US)

Boutique en anglais américain, prix en USD : `index.html` (accueil) et `gummies.html` (fiche produit), pages
`about`, `contact`, `terms`, `privacy`, `404`, `sitemap.xml`, `robots.txt`. **Pages générées** par
`python3 outils/generer_us.py` (voir `REPRISE.md`, section 10). Démo française : branche `version-fr`.

---

# GUMBOUM — boutique de gummies compléments alimentaires

Boutique mobile d'abord pour la gamme GUMBOUM : trois formules en pot de 60 gummies (**Beauté**, **Sommeil**, **Énergie**) et un sachet **édition limitée ARC-EN-CIEL**.

- `index.html` — page d'accueil : GUMBOUM en très grand avec les pots qui flottent, la rangée de pots en rendus 3D qui défile (code repris du site Cute Beauty), bandeau défilant, les trois formules
- `produit.html` — page produit avec le panier :
  - choix de la formule (la galerie, le titre, les couleurs et la composition changent)
  - galerie : boucle vidéo du pot en lévitation, packshot, macro du gummy, scène lifestyle, visuel BOUM
  - quantité (1, 2 ou 3 pots), abonnement (-15 %) ou achat unique, panier latéral
  - section violette « Pourquoi on craque », cartes empilées des trois scènes, bandeau défilant
  - bannière « Ça fait BOUM » et section édition limitée avec la vidéo du sachet

Tous les visuels sont des rendus 3D Blender (Cycles) : voir `assets/visuels/MANIFEST.md`.

## Mettre en ligne avec GitHub Pages

Settings › Pages › Source : **Deploy from a branch** › branche `main`, dossier `/ (root)` › Save.

## Avant la vente

Prix de démonstration, composition et allégations à valider, paiement à brancher (Shopify ou Stripe) : la liste complète est dans `REPRISE.md`.
