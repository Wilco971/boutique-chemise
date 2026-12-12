# REPRISE — boutique GUMBOUM

Fiche de reprise du projet : où se trouve quoi, ce qui est terminé et ce qui reste à faire.
État au 12 décembre 2026.

## 1. Le projet en une phrase

La boutique en ligne de **GUMBOUM**, gummies compléments alimentaires en pot de 60 : trois formules (Beauté, Sommeil, Énergie) et un sachet édition limitée ARC-EN-CIEL. La mise en page et les animations reprennent la boutique de référence vue en vidéo ; tous les visuels sont des rendus 3D Blender.

## 2. Structure du dépôt

```
boutique-chemise/
├── index.html            La boutique (HTML + CSS + JavaScript dans un seul fichier)
├── assets/
│   ├── web/              Images allégées pour le site (WebP 1080×1350 et gummies détourés)
│   └── visuels/          Livrables Blender en pleine définition, vidéos, .blend, scripts
│       └── MANIFEST.md   Liste, format et usage de chaque visuel
├── prompts/              Consignes de production des visuels (pots, sachet, étiquettes)
├── archives/gumiz/       Ancienne version provisoire GUMIZ (images et scripts), plus utilisée
├── README.md
├── REPRISE.md            Ce fichier
└── .nojekyll             GitHub Pages sert les fichiers tels quels
```

### Plan de la page (`index.html`)

| Bloc | Classe ou id | Contenu |
|---|---|---|
| Bandeau + en-tête | `.bar`, `.hd` | Livraison offerte, menu, logo GUMBOUM en arc, panier |
| Produit | `.pd` | Galerie (`#track`, générée par formule) + infos (`#info`) |
| Infos | `#forms`, `#packs`, `#optSub`, `#optOne`, `#add` | Formule, quantité en pots, abonnement ou achat unique, ajout au panier, accordéons |
| Pourquoi on craque | `.why` | Section violette festonnée, 3 cartes, gummies flottants |
| Cartes empilées | `#stack` | Scènes Beauté, Sommeil, Énergie |
| Bandeau défilant | `.mq` | Formules et édition limitée |
| Ça fait BOUM | `.boum` | Visuel signature |
| Édition limitée | `#edition` | Vidéo du sachet, prix, bouton d'ajout |
| Avis, pied de page | `#avis`, `.ft` | Message d'attente, liens |

Réglages en tête du `<script>` : `FORMULES` (nom, couleurs, description, composition), `PACKS` et `SUB_OFF` (prix), `PRIX_SACHET`.

## 3. Ce qui est fini

- [x] Boutique GUMBOUM complète, mobile et ordinateur, vérifiée sans erreur JavaScript ni débordement horizontal
- [x] Sélecteur de formule : galerie, titre, étiquette de couleur, description et composition changent
- [x] Boucle vidéo du pot en lévitation en tête de galerie (lecture automatique, muette, en boucle)
- [x] Panier (formule, nombre de pots, abonnement ou achat unique, sachet), mémorisé dans le navigateur du visiteur
- [x] Section édition limitée avec la vidéo du sachet ARC-EN-CIEL
- [x] Tous les visuels GUMBOUM produits dans Blender (voir `assets/visuels/MANIFEST.md`)

## 4. Ce qui reste à faire

### Indispensable avant de vendre

- [ ] **Paiement** : « Passer commande » n'encaisse rien (démo). Brancher Shopify ou Stripe Checkout.
- [ ] **Prix** : exemples (24,90 € le pot, 19,90 € le sachet). À fixer dans `PACKS` et `PRIX_SACHET`.
- [ ] **Abonnement** : aucun prélèvement récurrent n'existe encore (Shopify Subscriptions, Stripe Billing…).
- [ ] **Fiches produit** : composition complète, dose journalière, valeurs et allergènes de chaque formule (fiche du fabricant). Seule Beauté a une composition indicative (biotine, zinc, pectine).
- [ ] **Allégations** : la page n'en contient aucune. Toute allégation santé ajoutée devra figurer dans la liste européenne autorisée, avec ses conditions d'emploi.
- [ ] **Étiquettes** : fichier vectoriel d'impression (Jean) avec les mentions légales au dos, une fois les dimensions du pot confirmées par ZOOMSHEAL ; puis relancer les rendus Blender avec ces dimensions.
- [ ] **Pages légales** : CGV, mentions légales, confidentialité, livraison et retours (les liens du pied de page renvoient en haut de page).

### Améliorations

- [ ] Une page par formule (les visuels existent déjà en carré et en story pour les réseaux).
- [ ] Vrais avis clients dans `#avis` quand il y en aura.
- [ ] Nom de domaine personnalisé.

## 5. Comment reprendre

- **Voir la page** : ouvrir `index.html` dans un navigateur.
- **Mettre en ligne (GitHub Pages)** : Settings › Pages › Source : *Deploy from a branch* › `main` / `(root)` › Save.
- **Changer un visuel du site** : remplacer le fichier dans `assets/web/` en gardant le même nom (WebP 1080×1350).
- **Refaire les visuels 3D** : `assets/visuels/regenerer.py` et `regenerer-sachet-le.py` (mode d'emploi dans `assets/visuels/MANIFEST.md`).

## 6. Visuels GUMBOUM (Blender)

- Dossier `assets/visuels/` : packshots, visuel signature BOUM, macros, scènes lifestyle, boucles vidéo, déclinaisons réseaux, textures d'étiquettes, sachet ARC-EN-CIEL, fichiers `.blend` et scripts.
- **Liste complète, formats et usage de chaque fichier : `assets/visuels/MANIFEST.md`.**
- Consignes appliquées : `prompts/prompt-claude-visuels-gumboum-blender.md`, `prompts/ajout-sachet-edition-limitee.md`, `prompts/ajout-design-etiquette.md`.
- Intégrés dans la boutique le 12 décembre 2026 (versions allégées dans `assets/web/`, vidéos lues directement depuis `assets/visuels/`).
