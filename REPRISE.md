# REPRISE — boutique GUMBOUM

> **Depuis le 12/12/2026 la boutique est la version US** (anglais, USD) : voir la section 10. Les sections 2 à 9
> décrivent la démo française, conservée sur la branche `version-fr` du dépôt.

Fiche de reprise du projet : où se trouve quoi, ce qui est terminé et ce qui reste à faire.
État au 12 décembre 2026.

## 1. Le projet en une phrase

La boutique en ligne de **GUMBOUM**, gummies compléments alimentaires en pot de 60 : trois formules (Beauté, Sommeil, Énergie) et un sachet édition limitée ARC-EN-CIEL. Deux pages : une **page d'accueil** (rangée de pots en 3D qui défile, code repris du site Cute Beauty) et la **page produit** (mise en page et animations de la boutique de référence vue en vidéo). Tous les visuels sont des rendus 3D Blender.

## 2. Structure du dépôt

```
boutique-chemise/
├── index.html            Page d'accueil (héros, collection 3D qui défile, bandeau, 3 formules)
├── produit.html          Page produit / boutique avec panier (ex-index.html)
├── assets/
│   ├── web/              Images allégées pour le site (WebP 1080×1350 et gummies détourés)
│   └── visuels/          Livrables Blender en pleine définition, vidéos, .blend, scripts
│       └── MANIFEST.md   Liste, format et usage de chaque visuel
├── prompts/              Consignes (visuels des pots, sachet, étiquettes, page d'accueil)
├── archives/gumiz/       Ancienne version provisoire GUMIZ (images et scripts), plus utilisée
├── README.md
├── REPRISE.md            Ce fichier
└── .nojekyll             GitHub Pages sert les fichiers tels quels
```

### Plan de la page d'accueil (`index.html`)

| Bloc | Classe ou id | Contenu |
|---|---|---|
| Bandeau + en-tête | `.bar`, `.hd` | Livraison offerte, logo GUMBOUM en arc, lien vers la boutique (pas de panier sur l'accueil) |
| Héros | `.hero`, `.prod`, `.parts`, `.pt` | GUMBOUM en très grand, les 3 pots qui flottent, gummies flottants, boutons vers la boutique |
| Collection 3D | `#collection3d`, `.coll`, `.coll-row`, `.coll-it` | 8 rendus 3D en rangée (Beauté, Sommeil, Énergie, sachet, puis on recommence) ; chaque pot ouvre la page produit sur sa formule (`produit.html#beaute`, `#sommeil`, `#energie`), le sachet sur `produit.html#edition` |
| Bandeau défilant | `.ticker` | 60 GUMMIES PAR POT ✦ 3 FORMULES ✦ PECTINE VEGAN ✦ LIVRAISON OFFERTE |
| Ça fait BOUM | `.boum`, `.bwrap`, `#boumVid`, `.bpop` | Vidéo Higgsfield (Cinema Studio 3.0) : le bouchon saute et les gummies explosent vers la caméra ; repli automatique sur l'animation Blender si la vidéo Higgsfield ne charge pas. « BOUM ! » qui claque à l'image du BOUM ; tourne en boucle tant qu'elle est à l'écran (pause quand elle n'y est plus), le « BOUM ! » claque à chaque tour, un toucher la reprend au début ; bouton « Voir le BOUM » si le téléphone bloque la lecture automatique |
| Les 3 formules | `#formules`, `.fc` | Une carte par formule : pot, description de la page produit, 24,90 € ou 21,16 € en abonnement |
| Pied de page | `.ft` | Celui de la boutique, à l'identique (liens vers `produit.html`) |

Réglages en tête du `<script>` : `FORMULES` (mêmes textes que la page produit), `PRIX_POT`, `SUB_OFF`, `PRIX_SACHET`, `RANGEE` (ordre des produits de la rangée), `PAGE_PRODUIT`.

#### Code repris de Cute Beauty (`Wilco971/cutebeauty-vitrine`, `index.html`)

Repris tel quel ; seuls le produit, les couleurs, les polices de la marque et les textes changent :

- **Collection 3D** : `.coll`, `.hd3`, `.coll-row` (défilement horizontal `scroll-snap`), `.coll-it` (entrée en cascade `translateY(60px)` → 0, transitions .8 s / .9 s, délai i × 60 ms), décalage des impairs `translateY(14px)`, survol `translateY(-22px) scale(1.06)`, ombre `drop-shadow`, déclenchement par `IntersectionObserver` (classe `.in`, seuil .15).
- **Flottement** : `.prod > div` + keyframes `bob` (5 s, alterné) pour les pots du héros ; `.parts`, `.pt`, `.pt > i` + keyframes `fl` et la fonction `particles()` (position au hasard hors du centre, entrée depuis le centre) pour les gummies.
- **Bandeau** : `.ticker` + keyframes `tick` (36 s, linéaire, infini).

Adaptations obligées par le produit (et seulement celles-là) : largeur des produits de la rangée `clamp(120px,15vw,230px)` au lieu de `clamp(78px,8.2vw,118px)` (un pot est plus large qu'un tube de gloss ; 132 px sur mobile au lieu de 92 px) ; `justify-content: safe center` pour que la rangée, plus longue que l'écran, défile depuis le premier pot ; les produits de la rangée sont des liens vers la page produit (sur Cute Beauty, des boutons d'ajout au panier).

### Plan de la page produit (`produit.html`)

| Bloc | Classe ou id | Contenu |
|---|---|---|
| Bandeau + en-tête | `.bar`, `.hd` | Livraison offerte, menu, logo GUMBOUM en arc, panier |
| En-tête | `.logo`, `#menu` | Le logo et « Accueil » ramènent à `index.html` |
| Produit | `.pd` | Galerie (`#track`, générée par formule) + infos (`#info`) |
| Infos | `#forms`, `#packs`, `#optSub`, `#optOne`, `#add` | Formule, quantité en pots, abonnement ou achat unique, ajout au panier, accordéons |
| Pourquoi on craque | `.why` | Section violette festonnée, 3 cartes, gummies flottants |
| Cartes empilées | `#stack` | Scènes Beauté, Sommeil, Énergie |
| Bandeau défilant | `.mq` | Formules et édition limitée |
| Ça fait BOUM | `.boum`, `#boumVid` | Vidéo BOUM (bouchon projeté, gummies qui jaillissent), en boucle continue tant qu'elle est à l'écran, « BOUM ! » à chaque tour |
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
- [x] Page d'accueil `index.html` (12 décembre 2026) : héros, collection 3D qui défile, bandeau, 3 formules, pied de page ; vérifiée sur ordinateur et mobile, sans erreur JavaScript ni débordement horizontal
- [x] Page produit : le logo GUMBOUM et le lien « Accueil » du menu ramènent à l'accueil ; la formule se choisit depuis l'adresse (`produit.html#sommeil`), donc chaque pot de l'accueil ouvre sa formule
- [x] Animation BOUM (Blender, 4,2 s) : plan serré sur le pot qui tremble et dont le bouchon se soulève, BOUM avec flash dans le pot et secousse de la caméra, bouchon projeté, 60 gummies qui jaillissent (quelques-uns foncent vers l'objectif), la caméra recule pour révéler l'explosion ; dernière image = visuel signature. Sur la page, un « BOUM ! » jaune claque à l'écran avec une secousse à l'image exacte du BOUM (`BOUM_T`, image 26). Sur l'accueil et à la place de l'image fixe dans la section « Ça fait BOUM » de la page produit
- [x] Vidéo BOUM Higgsfield (12/12/2026) : Cinema Studio 3.0, 5 s, 3:4, générée à partir de la première et de la dernière image de l'animation Blender (`assets/visuels/higgsfield/`). Le bouchon saute à l'image 23 (0,96 s). Version web 1080×1440 H.264 (3 Mo) et image d'aperçu hébergées chez Higgsfield (adresses `d2ol7oe51mr4n9.cloudfront.net` dans `index.html` et `produit.html`), placées en première source ; l'animation Blender du dépôt reste en seconde source. Le moment du « BOUM ! » s'adapte à la vidéo lue (`boumT`). L'aperçu Claude bloque les fichiers externes : il montre donc l'animation Blender. Pour mettre la vidéo Higgsfield dans le dépôt, il faut autoriser le domaine `d2ol7oe51mr4n9.cloudfront.net` dans les réglages réseau de Claude
- [x] iPhone : image du BOUM toujours visible derrière la vidéo, MP4 en premier, bouton « Voir le BOUM » quand le mode économie d'énergie bloque la lecture automatique
- [x] Analyse des pubs vidéo des concurrents et plan pour faire mieux : `docs/analyse-concurrents-pubs.md`
- [x] Rendus 3D « rangée » des 3 pots et du sachet (`assets/web/rangee-*.webp`, pleine définition dans `assets/visuels/gumboum-*-rangee.png`, script `assets/visuels/rangee.py`)

## 4. Ce qui reste à faire

### Indispensable avant de vendre

- [ ] **Paiement** : « Passer commande » n'encaisse rien (démo). Brancher Shopify ou Stripe Checkout.
- [ ] **Prix** : exemples (24,90 € le pot, 19,90 € le sachet). À fixer dans `PACKS` et `PRIX_SACHET`.
- [ ] **Abonnement** : aucun prélèvement récurrent n'existe encore (Shopify Subscriptions, Stripe Billing…).
- [ ] **Fiches produit** : composition complète, dose journalière, valeurs et allergènes de chaque formule (fiche du fabricant). Seule Beauté a une composition indicative (biotine, zinc, pectine).
- [ ] **Allégations à revalider sur la composition définitive ZOOMSHEAL et après déclaration Compl'Alim** : la section « Pourquoi GUMBOUM » de la page produit en contient (voir section 7). Tant que ce n'est pas fait, la mention « Prix et textes de démonstration, à valider avant la mise en ligne » reste affichée.
- [ ] **Étiquettes** : fichier vectoriel d'impression (Jean) avec les mentions légales au dos, une fois les dimensions du pot confirmées par ZOOMSHEAL ; puis relancer les rendus Blender avec ces dimensions.
- [ ] **Pages légales** : CGV, mentions légales, confidentialité, livraison et retours (les liens du pied de page renvoient en haut de page).

### Améliorations

- [ ] Une page par formule (les visuels existent déjà en carré et en story pour les réseaux).
- [ ] Vrais avis clients dans `#avis` quand il y en aura.
- [ ] Nom de domaine personnalisé.

## 5. Comment reprendre

- **Voir le site** : ouvrir `index.html` (accueil) dans un navigateur ; la boutique est `produit.html`.
- **Site public (GitHub Pages)** : une fois Pages activé (Settings → Pages → Deploy from a branch → `main` / `/ (root)`), le site est à l'adresse https://wilco971.github.io/boutique-chemise/ , ouvrable par tout le monde. Le fichier `.nojekyll` sert les fichiers tels quels (pas de traitement Jekyll).
- **Mettre en ligne (GitHub Pages)** : Settings › Pages › Source : *Deploy from a branch* › `main` / `(root)` › Save.
- **Changer un visuel du site** : remplacer le fichier dans `assets/web/` en gardant le même nom (WebP 1080×1350).
- **Refaire les visuels 3D** : `assets/visuels/regenerer.py` et `regenerer-sachet-le.py` (mode d'emploi dans `assets/visuels/MANIFEST.md`) ; rendus de la rangée : `python3 rangee.py -- --qui beaute,sommeil,energie,sachet-le` (mêmes scènes héros, sans gummies ni ombre, fond transparent) ; animation BOUM : `python3 boum_anime.py -- --sortie dossier --samples 20` puis encodage ffmpeg (commande en tête de `boum_anime.py`).

## 6. Visuels GUMBOUM (Blender)

- Dossier `assets/visuels/` : packshots, visuel signature BOUM, macros, scènes lifestyle, boucles vidéo, déclinaisons réseaux, textures d'étiquettes, sachet ARC-EN-CIEL, fichiers `.blend` et scripts.
- **Liste complète, formats et usage de chaque fichier : `assets/visuels/MANIFEST.md`.**
- Consignes appliquées : `prompts/prompt-claude-visuels-gumboum-blender.md`, `prompts/ajout-sachet-edition-limitee.md`, `prompts/ajout-design-etiquette.md`, `prompts/ajout-page-accueil-collection-3d.md`.
- Intégrés dans la boutique le 12 décembre 2026 (versions allégées dans `assets/web/`, vidéos lues directement depuis `assets/visuels/`).

## 7. Design Google et section « Pourquoi GUMBOUM » (12/12/2026)

Consigne appliquée : `prompts/amelioration-design-google-section-pourquoi.md`, avec les ressources de
`Wilco971/ressources-design-google` (format DESIGN.md et exemple Atmospheric Glass, extract-design-md,
modern-web-guidance, gemini-frontend-design, a11y-debugging, cours Learn Responsive Design).

### Fiche de marque

- **`DESIGN.md`** créé à la racine, au format Google : jetons (couleurs, typographies, rayons, espacements,
  mouvements, composants) extraits des pages, puis règles d'usage. C'est la référence pour toute modification.

### Finitions appliquées (A2)

- **Changement de formule** : les teintes `--f` et `--fd` sont des propriétés CSS enregistrées (`@property`) et
  passent en fondu de 450 ms ; la galerie du pot fait un fondu court (200 ms) ; la section « Pourquoi » aussi.
- **Apparition au défilement** : la nouvelle section apparaît en fondu + montée légère, dans l'esprit des autres.
  Accueil (code Cute Beauty) inchangé, seul le bandeau « Pourquoi » s'ajoute.
- **Verre dépoli** (classe `.glass`) : badges « En lévitation », « Édition limitée », « Découvrir → » des cartes
  formules et « Formule » de la section Pourquoi. **La barre d'achat fixe n'existe pas encore** : elle arrive avec
  `prompts/ajout-modele-flow-page-produit.md` ; il suffira de lui donner la classe `.glass`.
- **Micro-interactions** : cartes de quantité (bundles) qui rebondissent à la sélection et se soulèvent au survol,
  appui visible sur les cartes formules de l'accueil, bouton panier qui se balance à chaque ajout, survol des boutons
  (souris uniquement).

### Section « Pourquoi GUMBOUM » (chantier B)

- **Page produit** (`#pourquoi`) : juste après la zone d'achat. La composition est un accordéon *dans* la zone
  d'achat, la section ne peut donc pas passer avant elle sans la déplacer. La formule choisie est en grand
  (le problème → la réponse GUMBOUM → les bienfaits), les deux autres en cartes réduites (un toucher change la
  formule de toute la page), puis le bloc « Pourquoi des gummies plutôt que des gélules ? ».
- **Accueil** (`#pourquoi`) : bandeau de 3 cartes entre « Ça fait BOUM » et les formules, problème → réponse,
  lien vers la formule.
- Textes : ceux de la consigne, recopiés. Sur l'accueil, la réponse Beauté reprend seulement sa seconde phrase
  (« une phrase chacune »).

### Allégations utilisées — à revalider sur la composition définitive ZOOMSHEAL et après déclaration Compl'Alim

| Formule | Allégation affichée | Condition |
|---|---|---|
| Beauté | La biotine contribue au maintien de cheveux normaux et d'une peau normale. | Biotine en quantité suffisante dans la formule définitive |
| Beauté | Le zinc contribue au maintien d'une peau normale et d'ongles normaux. | Zinc en quantité suffisante |
| Sommeil | La mélatonine contribue à réduire le temps d'endormissement. | Au moins 1 mg de mélatonine par portion ; la page affiche l'information obligatoire « L'effet bénéfique est obtenu par la consommation de 1 mg de mélatonine peu avant le coucher. » |
| Énergie | Les vitamines B contribuent à réduire la fatigue et à un métabolisme énergétique normal. | **À préciser** : le registre européen liste ces allégations vitamine par vitamine (fatigue : B2, B3, B5, B6, B9, B12 ; métabolisme énergétique : B1, B2, B3, B5, B6, biotine, B12). Il faudra nommer les vitamines réellement présentes (ex. « La vitamine B6 contribue à réduire la fatigue ») |

- Correction : la consigne écrivait « temps d'endormement » ; le règlement dit « temps d'endormissement ».
- Aucune autre allégation, aucun chiffre, aucun avis inventé ; étiquettes non modifiées.
- Ton : le site vouvoie, les textes « Pourquoi » tutoient (« ta routine ») : à harmoniser avant la mise en ligne.

### Contrôles (A3), le 12/12/2026

- **Responsive** : aucun débordement horizontal à 360, 768 et 1366 px, sur les deux pages et les trois formules.
- **Contrastes** : tous les textes à 4,5:1 minimum (3:1 pour les grands titres), fonds unis mesurés par calcul,
  dégradés et verre mesurés pixel par pixel ; trois teintes de formules vérifiées. Corrigés pour y arriver :
  sticker « 60 gummies » sur la teinte profonde, cartes formules de l'accueil profondes dès 48 %, texte secondaire
  `#285f5a`, cartes « Pourquoi on craque » `#c2480a`, pastilles violettes au lieu de lilas, opacités retirées
  sur deux petites mentions.
- **Zones tactiles** : 44 px minimum partout (points de la galerie, menu de fréquence, boutons + / − et « Retirer »
  du panier, lien avis, liens du pied de page).
- **Performance** : aucune librairie ajoutée, CSS et JavaScript natifs.
- Aucune erreur JavaScript ; changement de formule, cartes réduites, ajout au panier et liens de l'accueil testés.

## 8. Page produit refaite sur le modèle THRIVE (12/12/2026)

Demande de Wilco : capture de la page produit THRIVE Wellness (gummies NAD+), « la page doit être identique pour
l'instant ». Le haut de `produit.html` (bandeau, en-tête, zone d'achat) reprend ce modèle bloc par bloc, dans le même
ordre ; le reste de la page (Pourquoi GUMBOUM, Pourquoi on craque, cartes empilées, BOUM, édition limitée, avis,
pied de page) ne change pas.

| Bloc THRIVE | Version GUMBOUM |
|---|---|
| Bandeau violet « Spring Wellness Sale: Save 55% » | Bandeau couleur de la formule : « Livraison offerte sur toutes les commandes, sans minimum ! » (aucune promo inventée) |
| En-tête : logo à gauche, 5 liens, compte + panier | Logo GUMBOUM, liens « Gummies [formule] », Nos ingrédients, Pourquoi GUMBOUM, Édition limitée, Avis ; icône compte (« Espace client bientôt disponible ») + panier |
| Grand panneau : « ADVANCED FORMULA », titre en serif avec mots en couleur, sous-titre, produit + boule + gummies, badge rond « Made in the USA », 4 tuiles rondes à droite | « FORMULE [NOM] », titre tiré des textes de Wilco (« La beauté vient / aussi de l'intérieur », etc.), « De délicieux gummies … », pot 3D + boule + gummies, badge rond « NOUVEAU • GUMBOUM », tuiles Goût fruité / Pectine vegan / Sans gélule / 60 gummies par pot |
| 4 cartes bénéfices sous le visuel | Ingrédient de la formule (biotine et zinc / mélatonine / vitamines B), Délicieux et facile à prendre, Sans verre d'eau, Abonnement sans engagement |
| Miniatures + flèches | 5 miniatures (panneau, vidéo, gros plan, scène, BOUM) + flèches |
| « FREE GIFTS WITH YOUR ORDER! » (3 cadeaux) | « Inclus avec votre commande ! » : sachet Arc-en-ciel dès 3 pots, livraison offerte, abonnement sans engagement |
| Étoiles « 4.8/5 (10,256+ Reviews) » | Étoiles vides « Nouveauté (Donnez votre avis) » — **à remplacer par la vraie note quand il y aura des avis** |
| « 83% of customers report: » + titre « Less Signs of Aging in 26 Days » | « Nouveau · pot de 60 gummies » + titre « Gummies [formule] … » — **aucun chiffre client inventé** |
| Prix + prix barré + « Save $86 » | Prix + prix barré + « Économisez X € » |
| 6 puces en 2 colonnes | 60 gummies par pot, Goût fruité, Pectine vegan, Sans gélule ni verre d'eau, Livraison offerte, Paiement en 3x ou 4x |
| Encadré cadeau « Order by June 9 » | « Commandez 3 pots et recevez le sachet Arc-en-ciel OFFERT » |
| « 1. SELECT YOUR SUPPLY » : 5 cartes, « MOST POPULAR », « BEST VALUE » | « 1. Choisissez votre quantité » : 1, 2, 3 pots (grille existante, pas de 5 ou 6 pots inventés), « MEILLEURE OFFRE » sur 3 pots |
| « 2. CHOOSE YOUR PLAN & SAVE 20% » : abonnement en bandeau coloré, menu, 4 avantages ; achat unique | Même bloc, −15 % (taux existant), « Le plus choisi » (texte existant) |
| Bouton « ADD TO CART – $155 $69 » | « Ajouter au panier – prix barré + prix » |
| 3 lignes de confiance (garantie 90 jours, livraison, expédition 24 h) | Pause ou arrêt à tout moment, Livraison offerte sans minimum, Paiement 3x 4x dès 35 € (aucune garantie ni délai inventés) |
| « Ships tomorrow if ordered within 18hrs 24mins » | « Livraison estimée entre le [J+3 ouvrés] et le [J+5 ouvrés] si vous commandez dans les [compte à rebours jusqu'à minuit] » |

Style : cartes blanches à bord fin, fonds clairs teintés, accent = couleur de la formule (`--ac`, assombrie pour le
contraste : Beauté #b8234a, Sommeil #6a24e0, Énergie #a84300), titres en **Lora** (serif, comme le modèle).
C'est un écart volontaire et temporaire au `DESIGN.md` (pas de contours encre ni d'ombres pleines dans cette zone).

### À valider par Wilco

- [ ] **Sachet Arc-en-ciel offert dès 3 pots** (affiché, et ajouté au panier à 0 €) : offre reprise du prompt Flow.
- [ ] **Livraison estimée 3 à 5 jours ouvrés + compte à rebours jusqu'à minuit** : estimation de démonstration.
- [ ] **Prix barrés** : référence = prix d'un pot à l'unité en achat unique (24,90 €) × nombre de pots. En France,
  un prix barré de « réduction » doit être le prix le plus bas des 30 jours précédents (directive Omnibus) :
  à vérifier avant la mise en ligne.
- [ ] **Note et avis** : remplacer « Nouveauté (Donnez votre avis) » par la vraie note quand des avis existeront.
- [ ] Les éléments retirés plus tard (« on enlèvera le reste après ») : à lister par Wilco.

### Contrôles

Aucune erreur JavaScript ; aucun débordement à 360, 768 et 1366 px ; contrastes ≥ 4,5:1 (calcul + mesure pixel sur
les fonds teintés) pour les trois formules ; zones tactiles ≥ 44 px ; prix, compte à rebours, miniatures, flèches,
sachet offert et changement de formule testés.

## 9. Pied de page inspiré de Cute Beauty (12/12/2026)

Même structure que le pied de page `ft2` de Cute Beauty (`Wilco971/cutebeauty-vitrine`), sur les deux pages :
grand titre « Trois formules. Un seul BOUM. Trouvez la vôtre. » + bouton « Choisir ma formule », trait, colonnes
(Les formules, La marque, Informations, Service client, Paiement), nom GUMBOUM géant qui monte à l'écran avec trois
gummies qui sautent dessus, ligne de copyright avec la mention de démonstration. Dégradé encre de la marque, titres
de colonnes en jaune.

- « Mon panier » ouvre le panier (depuis l'accueil : `produit.html#panier`) ; les liens de formules changent la
  formule sans recharger la page produit ; ancre `#boum` ajoutée à la section « Ça fait BOUM ».
- Pas de colonne « Suivre » (réseaux sociaux) ni de logos de cartes bancaires : aucun compte social ni moyen de
  paiement n'existe encore. À ajouter quand ce sera le cas.
- [ ] **Pages légales et contact** : les liens Livraison & retours, CGV, Mentions légales, Confidentialité et
  Nous contacter ne mènent encore nulle part (pages à créer).

## 10. Version US + audit SEO (prompts n°7 et n°10, 12/12/2026)

La boutique est maintenant **entièrement en anglais américain, prix en USD**. La démo française est conservée sur la
branche **`version-fr`** (l'étiquette git n'a pas pu être poussée par le proxy). `produit.html` redirige vers la fiche US
(`#sommeil` → `#sleep`, etc.).

### Comment modifier

Les pages sont **générées** : `python3 outils/generer_us.py` (depuis la racine). Données (formules, textes, prix,
allégations) dans le script ; mise en page, CSS, sections fixes et JavaScript dans `outils/gabarit-gummies.html` et
`outils/gabarit-accueil.html` ; pied de page commun dans `outils/pied-us.html`. Ne jamais retoucher les pages générées
à la main (index, gummies, about, contact, terms, privacy, 404, sitemap.xml, robots.txt, produit.html).

### Pages

| Fichier | Contenu |
|---|---|
| `index.html` | Accueil (héros, collection 3D, bandeau, BOUM, « Why GUMBOUM » court, 3 formules avec prix, pied de page) |
| `gummies.html` | Fiche produit : les 3 formules (`#beauty`, `#sleep`, `#energy`) au format THRIVE, « Why GUMBOUM » + disclaimer FDA, `#ingredients`, sections de la démo traduites, `#rainbow`, `#reviews` |
| `about.html`, `contact.html`, `terms.html`, `privacy.html` | Pages confiance (anglais) |
| `404.html` | Page introuvable aux couleurs GUMBOUM, liens absolus `/boutique-chemise/…` |
| `sitemap.xml`, `robots.txt` | Indexation |

### Exigences du prompt n°10, une par une

1. **Tout dans le HTML** — fait. Le HTML brut de `gummies.html` contient les 3 formules, les 3 packs et les 6
   combinaisons de prix (abonnement / achat unique), les prix par pot, le sachet ; le CSS montre la sélection, le
   JavaScript ne fait que changer d'attribut (`data-f`, `data-p`, `data-plan`) et gérer le panier. Sans JavaScript,
   les 3 formules s'affichent l'une sous l'autre. Accueil : collection, « Why » et cartes formules (prix compris) aussi
   écrits dans le HTML. Liens de l'accueil vers `gummies.html#beauty|#sleep|#energy` (les `id` existent).
2. **Fondations d'indexation** — fait : `sitemap.xml` (6 pages, `lastmod` 2026-12-12), `robots.txt` (tout autorisé,
   Googlebot, Bingbot et robots IA nommés, ligne `Sitemap:`), `canonical` sur chaque page (accueil = `…/boutique-chemise/`
   pour fusionner `/` et `/index.html`), `404.html`.
   **Limite** : sur une adresse de projet GitHub Pages (`wilco971.github.io/boutique-chemise/`), les robots ne lisent que
   `wilco971.github.io/robots.txt` ; ce `robots.txt` ne sera lu qu'avec un nom de domaine propre (ou à soumettre le
   sitemap dans Google Search Console). Les adresses absolues (canonical, og:image, sitemap) supposent GitHub Pages :
   **à remplacer par le futur domaine** (`SITE` en tête de `outils/generer_us.py`, puis relancer).
3. **Vitesse** — fait : vidéo BOUM recompressée **660 Ko** (`assets/visuels/gumboum-boum-web.mp4`, 720×900, contre
   4,4 Mo), `preload="metadata"`, lecture à l'affichage, poster WebP du dépôt (`assets/web/boum-anime-fin.webp`).
   Autres vidéos en `preload="none"`. Mesures (téléphone, ressources du site) : accueil **366 Ko** au chargement
   (0 vidéo), fiche **≈ 650 Ko** au chargement (0 vidéo) ; après défilement complet les vidéos se chargent car on les
   regarde (BOUM 645 Ko, sachet 697 Ko).
   **Écart** : l'image et la vidéo Higgsfield sur CloudFront n'ont pas pu être rapatriées (domaine bloqué depuis cet
   environnement). La version US utilise donc l'**animation Blender** (même scène) et plus aucun fichier CloudFront.
   Pour remettre la vidéo Higgsfield : joindre le MP4 dans la conversation (ou autoriser `d2ol7oe51mr4n9.cloudfront.net`),
   puis le compresser sous 1 Mo et régler `BOUM_T` (image 23 au lieu de 26).
4. **Pages confiance** — fait : About (rien d'inventé), Contact (distributeur US, adresse, e-mail, téléphone, horaires
   en **TBD**), Terms of Service et Privacy Policy (**brouillons** marqués « à faire relire par un avocat », seuls les
   faits du site sont décrits, le reste en TBD), disclaimer FDA sous « Why GUMBOUM » et dans le pied de page, tous les
   liens du pied de page branchés. Section avis honnête (« Your reviews are coming soon »), aucune note, aucun avis.
5. **Données structurées** — fait : 3 blocs `Product`/`Offer` (USD, 24.90, `InStock`), `Organization` sur l'accueil
   (logo `assets/web/logo-gumboum.png`, pas de `sameAs` tant qu'il n'y a pas de comptes officiels), aucun `aggregateRating`.
6. **Titles, descriptions, partages** — fait : accueil « GUMBOUM — Gummies That Go BOUM | Beauty, Sleep & Energy »,
   fiche « GUMBOUM Gummies — Beauty, Sleep & Energy | 60 Count Jars », meta descriptions 138–147 caractères, Open Graph
   + Twitter Card partout (image `assets/web/og-gumboum.jpg` 1200×630, les 3 pots), `lang="en"`, favicon.
7. **Images** — fait : `alt` rédigés pour tous les visuels produits (pots, sachet, gros plans, scènes, BOUM) ; `alt` vide
   seulement pour les gummies décoratifs. Images locales en WebP (nouvelles : image de partage en JPEG pour la
   compatibilité des réseaux, logo et favicon en PNG).

### Vérification finale (12/12/2026)

- HTML brut de `gummies.html` sans JavaScript : 3 titres de formules présents, tous les prix présents
  ($24.90, $44.90, $59.90, $21.16, $38.16, $50.91, prix par pot, $19.90), `id` beauty/sleep/energy/why/ingredients/
  rainbow/reviews présents, disclaimer FDA 2 fois, aucun texte français visible.
- `sitemap.xml` valide (XML), `robots.txt` sans `Disallow`, canonical sur les 6 pages indexables, `noindex` sur 404 et
  sur la redirection `produit.html`, JSON-LD valides (Product ×3, Organization), 10 balises og + Twitter Card.
- Poids : voir l'exigence 3. Aucune erreur JavaScript ; pas de débordement à 360 et 1366 px ; contrastes ≥ 4,5:1 et
  zones tactiles ≥ 44 px sur les 7 pages ; changement de formule, packs, formule d'achat, panier (sachet offert dès
  3 pots), liens depuis l'accueil et ancienne adresse testés.

### TBD / à valider par Wilco

- [ ] **Grille USD provisoire** (prompt n°7) : $24.90 / $44.90 / $59.90 en achat unique ; $21.16 / $38.16 / $50.91 en
  abonnement (−15 %) ; sachet $19.90. Prix barrés = n × $24.90.
- [ ] **Identité du distributeur US**, adresse, e-mail, téléphone, horaires (page Contact) ; responsable des données
  (Privacy) ; conditions d'abonnement, livraison et retours (Terms).
- [ ] **Claims à revalider sur la composition définitive ZOOMSHEAL** (biotine + zinc, mélatonine, vitamines B).
- [ ] **Étiquette US** : panneau « Supplement Facts » à faire (les étiquettes actuelles des rendus sont la version UE,
  en français : « COMPLÉMENT ALIMENTAIRE », « SOMMEIL »… — voir `prompts/vectoriels-packaging.md`).
- [ ] Livraison offerte, sachet offert dès 3 pots, délai 3 à 5 jours ouvrés + compte à rebours : textes de démonstration.
- [ ] Nom de domaine propre, puis mettre à jour `SITE` dans le générateur.

## 11. Fond paillettes animé pour le hero Cute Beauty (prompt n°14, 13/12/2026)

Livré dans `fond-paillettes-anime/` (rien d'autre n'a été touché, rien n'a été publié) :

| Fichier | Contenu |
|---|---|
| `fond-hero-paillettes-sephora.webp` | Image source fournie par Wilco (1376 × 1824), copiée telle quelle |
| `fond-paillettes.blend` | Scène Blender (image empaquetée dans le fichier) |
| `scene_paillettes.py` | Script qui construit la scène (`build`) et rend les images (`render 0 240`) |
| `fond-paillettes-boucle.webm` | Boucle VP9, 1080 × 1432, 8 s, 30 i/s, **1,1 Mo** |
| `fond-paillettes-boucle.mp4` | Boucle H.264, 1080 × 1432, 8 s, 30 i/s, **2,2 Mo** |
| `fond-paillettes-poster.png` | Première image de la boucle (repli), 1080 × 1432 |
| `integration-hero.html` | Extrait HTML/CSS : vidéo `autoplay muted loop playsinline` en fond de hero, image statique en poster et en repli |

Les deux vidéos sont sous les 3 Mo visés : pas besoin de version compressée en plus.

**Réglages clés de la scène** : plan au ratio exact de l'image (0,754), caméra orthographique fixe, matériau en émission
pure (l'image source telle quelle), gestion des couleurs « Standard » (couleurs identiques à la source : moyenne
203,1 / 184,1 / 194,6 contre 202,9 / 184,0 / 194,5), Cycles 8 échantillons, sans débruitage (il effacerait les
paillettes), 1080 × 1432 (même ratio que la source). Toute l'animation est dans le shader et dépend d'une seule valeur
« Phase » (image ÷ 240), animée de 0 à 1 dans le `.blend` :
1. **scintillement** des paillettes déjà présentes : les points clairs de l'image (luminance > 0,70) s'allument et
   s'éteignent, chaque grain avec sa phase et 1, 2 ou 3 battements par boucle ;
2. **petites étoiles à 4 branches** (13 % des cases d'une grille de 13 par hauteur) qui flashent brièvement, couleur
   prise dans l'image ;
3. **reflets bokeh** : deux couches très douces qui dérivent sur un petit cercle en sens contraires et reviennent à
   leur point de départ ;
4. **balayage lumineux** diagonal léger (+10 %) entre 1,4 s et 5,4 s, hors champ au début et à la fin.

Aucun texte, logo, produit ni élément ajouté ; le mouvement reste lent (1 à 3 battements en 8 s).

**Boucle invisible, vérifiée** : écart moyen entre deux images consécutives 0,04 à 0,61 (moyenne 0,15 sur 255) ;
écart à la jonction 239 → 0 : **0,05**, donc dans la plage normale : la reprise ne se voit pas. Toutes les fonctions
du temps ont une période qui divise 240 images.

**Pour refaire le rendu** : `cd fond-paillettes-anime && python3 scene_paillettes.py render 0 240` (≈ 8 s par image
sur 2 cœurs, ≈ 32 min), puis
`ffmpeg -framerate 30 -i rendus/f%03d.png -c:v libvpx-vp9 -crf 32 -b:v 0 -row-mt 1 -pix_fmt yuv420p -an fond-paillettes-boucle.webm`
et `ffmpeg -framerate 30 -i rendus/f%03d.png -c:v libx264 -preset slow -crf 22 -pix_fmt yuv420p -movflags +faststart fond-paillettes-boucle.mp4`.
Les 240 images (`rendus/`) ne sont pas versionnées.

- [ ] À valider par Wilco, puis à copier dans `img/` du dépôt cutebeauty-vitrine avec l'extrait `integration-hero.html`.

