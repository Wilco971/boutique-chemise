# REPRISE — boutique GUMIZ (gummies vegan)

Fiche de reprise du projet : où se trouve quoi, ce qui est terminé et ce qui reste à faire.
État au 12 décembre 2026.

## 1. Le projet en une phrase

Une page produit de boutique en ligne pour des oursons gélifiés vegan (marque provisoire **GUMIZ**, saveur **Tropical**). Elle reprend la mise en page et les animations d'une boutique de référence vue en vidéo. Tous les visuels sont des rendus 3D faits avec Blender.

## 2. Structure du dépôt

```
boutique-gummies/
├── index.html        La boutique complète (HTML + CSS + JavaScript dans un seul fichier)
├── assets/           Les images (WebP), toutes rendues avec Blender
│   ├── hero.webp         Sachet Tropical sur présentoir orange (1re photo du carrousel)
│   ├── macro.webp        Gros plan d'un tas d'oursons (carrousel)
│   ├── pouch3q.webp      Sachet + oursons qui flottent, fond violet (carrousel)
│   ├── trio.webp         Les 3 saveurs côte à côte (carrousel + carte empilée)
│   ├── beach.webp        Sachet sur serviette de plage (carrousel + carte empilée)
│   ├── burst.webp        Oursons qui jaillissent du sachet (carte empilée)
│   ├── bear-yellow-a.webp  Ourson jaune détouré (décor, section violette, en haut)
│   ├── bear-yellow-b.webp  Ourson jaune détouré (décor, section violette, en bas)
│   └── bear-red-a.webp     Ourson rouge détouré (décor du bandeau défilant + animation panier)
├── blender/          Scripts Python (module bpy) pour refaire les visuels
│   ├── gum.py            Modèle 3D de l'ourson, matériau gélifié, sachet, éclairage, rendu
│   ├── labels.py         Étiquettes des sachets (Tropical, Agrumes, Pomme verte)
│   ├── r_cutouts.py      Oursons détourés sur fond transparent
│   ├── scenes.py         Les 6 mises en scène (hero, macro, pouch3q, beach, burst, trio)
│   └── assets.py         Conversion des rendus PNG en WebP dans assets/
├── README.md         Présentation rapide et mise en ligne
├── REPRISE.md        Ce fichier
└── .nojekyll         Indique à GitHub Pages de servir les fichiers tels quels
```

### Plan de la page (`index.html`, de haut en bas)

| Bloc | Classe ou id | Contenu |
|---|---|---|
| Bandeau | `.bar` | « Livraison offerte · Sans minimum » |
| En-tête | `.hd` | Bouton menu, logo GUMIZ en arc (SVG), bouton panier avec pastille |
| Produit | `.pd` | Carrousel photos (`#track`, points `#dots`) + bloc d'infos (`.info`) |
| Infos | `.info` | Note, titre « Tropical » + étiquettes Vegan/Gummies, description, packs (`#packs`), formules (`#optSub`, `#optOne`), bouton `#add`, accordéons |
| Section violette | `.why` | Bords festonnés, titre « Pourquoi on craque », 3 cartes orange, oursons flottants |
| Cartes empilées | `.snack` / `#stack` | 3 fenêtres colorées qui défilent seules (et au glisser) |
| Bandeau défilant | `.mq` | Bande verte inclinée « 100 % végétal • Sans gélatine… » |
| Avis | `#avis` | Message d'attente (pas encore d'avis) |
| Pied de page | `.ft` | Liens, mention « démonstration » |
| Tiroirs | `#menu`, `#cart` | Menu latéral et panier latéral |

### Repères de style

- Couleurs (variables CSS en tête du fichier) : turquoise `--teal #5eebdb`, vert foncé `--ink #0d4a44`, violet `--purple #8a3ae0`, orange `--orange #e0560a`, rouge `--red #e3232c`, jaune `--yellow #ffd21f`, bleu `--blue #2e9bf0`.
- Polices (Google Fonts) : **Anton** pour les titres, **Outfit** pour le texte.
- Animations : titres qui passent du flou au net (`.split`), sous-titres lettre par lettre (`.chars`), cartes qui « poppent » (`.card`), oursons qui flottent (`.fb`), bandeau défilant (`.trk`). Tout est coupé si le visiteur a activé « réduire les animations ».

## 3. Ce qui est fini

- [x] Page produit complète, mobile d'abord, mise en page adaptée à l'ordinateur (2 colonnes)
- [x] Carrousel photos avec glissement, points et flèches du clavier
- [x] Choix 3 / 6 / 10 sachets avec prix par sachet recalculé
- [x] Abonnement (-15 %, fréquence 2 à 8 semaines) ou achat unique
- [x] Panier latéral : ajout, quantités +/−, retrait, sous-total, mémorisé dans le navigateur du visiteur
- [x] Animation d'ajout au panier (ourson qui vole vers le panier, pastille, message)
- [x] Menu latéral
- [x] Accordéons Ingrédients / Informations produit
- [x] Section violette festonnée, cartes animées, oursons flottants avec effet de profondeur
- [x] Cartes empilées qui défilent toutes seules et au glisser
- [x] Bandeau défilant incliné
- [x] 6 visuels produit + 5 oursons détourés rendus dans Blender, et les scripts pour les refaire
- [x] Vérifié sur téléphone (390 px) et ordinateur (1366 px), sans erreur JavaScript

## 4. Ce qui reste à faire

### Indispensable avant de vendre

- [ ] **Paiement** : le bouton « Passer commande » n'encaisse rien (démo). Le relier à Shopify (bouton d'achat ou thème) ou à Stripe Checkout.
- [ ] **Prix** : ce sont des exemples. Les modifier dans `index.html`, au début du `<script>` :
  ```js
  const PACKS = [{n:3, price:18.99}, {n:6, price:32.99}, {n:10, price:49.99}];
  const SUB_OFF = 0.15;   // remise abonnement
  ```
- [ ] **Abonnement** : la fréquence est enregistrée dans le panier, mais aucun prélèvement récurrent n'existe. Il faut un outil d'abonnement (Shopify Subscriptions, Stripe Billing…).
- [ ] **Fiche produit** : remplacer les ingrédients indicatifs par la fiche du fabricant, et ajouter poids net, valeurs nutritionnelles et allergènes.
- [ ] **Mentions** « 100 % végétal, sans gélatine, sans gluten, sans OGM, arômes naturels » : ne les garder que si le fournisseur les garantit par écrit.
- [ ] **Marque** : « GUMIZ » est provisoire. Vérifier sa disponibilité (INPI) ou la remplacer partout : logo SVG de l'en-tête, titres, étiquettes des sachets (`blender/labels.py`, puis refaire les rendus).
- [ ] **Pages légales** : CGV, mentions légales, politique de confidentialité, livraison et retours. Les liens du pied de page renvoient pour l'instant en haut de page.

### Améliorations

- [ ] Pages des deux autres saveurs (Agrumes, Pomme verte) : les étiquettes existent déjà dans `blender/labels.py`.
- [ ] Vrais avis clients à brancher dans la section `#avis` quand il y en aura (pas de faux avis).
- [ ] Photos réelles ou rendus avec des mains et des personnes pour les cartes empilées, si souhaité.
- [ ] Nom de domaine personnalisé pour GitHub Pages.
- [ ] Mesure d'audience sans cookie et bannière de consentement si un outil avec cookies est ajouté.

## 5. Comment reprendre

**Voir la page en local** : ouvrir `index.html` dans un navigateur (aucune installation nécessaire).

**Mettre en ligne (GitHub Pages)** : Settings › Pages › Source : *Deploy from a branch* › `main` / `(root)` › Save. Adresse : `https://wilco971.github.io/boutique-gummies/`.

**Changer une image** : remplacer le fichier dans `assets/` en gardant le même nom (WebP, carré 1000 × 1000 pour le carrousel, 800 × 900 pour les cartes empilées).

**Refaire les visuels 3D** :

```bash
pip install bpy pillow fonttools brotli
python3 blender/r_cutouts.py
python3 blender/labels.py
python3 blender/scenes.py -- hero macro pouch3q beach burst trio
python3 blender/assets.py
```

Les chemins des scripts pointent vers `/home/claude/` : changer les constantes `R`, `A` et `F` en tête des fichiers. `labels.py` a besoin des polices Anton et Outfit au format `.ttf` dans un dossier `fonts/`. Compter environ 10 minutes de rendu sur un processeur à 2 cœurs.

## 6. Visuels GUMBOUM (Blender) — ajout du 12 décembre 2026

- Dossier `assets/visuels/` : packshots, visuel signature BOUM, macros, scènes lifestyle, boucles vidéo, déclinaisons réseaux, textures d'étiquettes, sachet édition limitée ARC-EN-CIEL, fichiers `.blend` et scripts `regenerer.py` / `regenerer-sachet-le.py`.
- **Liste complète, formats et usage de chaque fichier : `assets/visuels/MANIFEST.md`.**
- Consignes appliquées : `prompts/prompt-claude-visuels-gumboum-blender.md`, `prompts/ajout-sachet-edition-limitee.md`, `prompts/ajout-design-etiquette.md`.
- Reste à faire :
  - [ ] Fichier vectoriel d'impression des étiquettes (Jean), avec les mentions légales au dos, une fois les dimensions du pot confirmées par ZOOMSHEAL ; puis relancer les rendus avec ces dimensions.
  - [ ] Intégrer les visuels GUMBOUM dans la boutique (la page actuelle utilise encore la marque provisoire GUMIZ et ses visuels).
