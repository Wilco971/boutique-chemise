# MANIFEST — visuels GUMBOUM

Visuels produits le 12 décembre 2026 dans Blender 5.3, moteur **Cycles** (path tracing, matériaux physiques), par les scripts paramétriques `regenerer.py` (pots) et `regenerer-sachet-le.py` (sachet édition limitée).
Consignes appliquées : `prompts/prompt-claude-visuels-gumboum-blender.md`, `prompts/ajout-sachet-edition-limitee.md`, `prompts/ajout-design-etiquette.md`.

**73 fichiers livrés dans `assets/visuels/`.**

## Pour Jean : intégration rapide

- **Héros animé de la boutique** : la boucle se raccorde sans saut (l'image 145 serait identique à l'image 1).
  ```html
  <video autoplay muted loop playsinline poster="assets/visuels/gumboum-beaute-heros.png">
    <source src="assets/visuels/gumboum-beaute-levitation.webm" type="video/webm">
    <source src="assets/visuels/gumboum-beaute-levitation.mp4" type="video/mp4">
  </video>
  ```
  La vidéo a exactement le cadrage et la lumière de `gumboum-<formule>-heros.png` : le PNG sert d'image d'attente (`poster`).
- **PNG transparents** (`-heros-transparent`, `sachet-le-heros`) : ombre douce incluse dans la transparence, à poser sur le turquoise `#5eebdb` ou sur la section violette `#8a3ae0`.
- **Réseaux** : `-1x1` (pots) et `-carre` (sachet) = 1080×1080 ; `-9x16` (pots) et `-story` (sachet) = 1080×1920. `gumboum-signature-boum-carre.png` est le carré haute définition (2160×2160). Dans les stories, le produit et l'étiquette restent dans les 70 % centraux (15 % libres en haut et en bas).
- Les 4:5 sont en 2160×2700 : prévoir `srcset` avec une version réduite (1080×1350) pour le mobile.

## Tableau des livrables

### Packshots héros (pot en lévitation, gummies en orbite)

| Fichier | Format | Usage prévu sur le site |
|---|---|---|
| `gumboum-beaute-heros.png` | PNG 2160×2700 (4:5), fond plein | Héros de la fiche formule Beauté ; visuel principal de la carte produit |
| `gumboum-beaute-heros-transparent.png` | PNG 2160×2700 (4:5), fond transparent | Pot Beauté détouré avec ombre douce, à poser sur n'importe quel fond (turquoise, section violette) |
| `gumboum-sommeil-heros.png` | PNG 2160×2700 (4:5), fond plein | Héros de la fiche formule Sommeil ; visuel principal de la carte produit |
| `gumboum-sommeil-heros-transparent.png` | PNG 2160×2700 (4:5), fond transparent | Pot Sommeil détouré avec ombre douce, à poser sur n'importe quel fond (turquoise, section violette) |
| `gumboum-energie-heros.png` | PNG 2160×2700 (4:5), fond plein | Héros de la fiche formule Énergie ; visuel principal de la carte produit |
| `gumboum-energie-heros-transparent.png` | PNG 2160×2700 (4:5), fond transparent | Pot Énergie détouré avec ombre douce, à poser sur n'importe quel fond (turquoise, section violette) |

### Visuel signature BOUM

| Fichier | Format | Usage prévu sur le site |
|---|---|---|
| `gumboum-signature-boum.png` | PNG 2160×2700 (4:5), fond plein | Héros de la page d'accueil (affiche verticale) |
| `gumboum-signature-boum-carre.png` | PNG 2160×2160 (1:1), fond plein | Version carrée haute définition (bannière carrée, presse, partenaires) |

### Macros extrêmes (un gummy, rétroéclairé, sucre cristallisé)

| Fichier | Format | Usage prévu sur le site |
|---|---|---|
| `gumboum-beaute-macro.png` | PNG 2160×2700 (4:5), fond plein | Section « texture / qualité » de la fiche Beauté |
| `gumboum-sommeil-macro.png` | PNG 2160×2700 (4:5), fond plein | Section « texture / qualité » de la fiche Sommeil |
| `gumboum-energie-macro.png` | PNG 2160×2700 (4:5), fond plein | Section « texture / qualité » de la fiche Énergie |

### Scènes lifestyle 3D

| Fichier | Format | Usage prévu sur le site |
|---|---|---|
| `gumboum-beaute-scene.png` | PNG 2160×2700 (4:5), fond plein | Section lifestyle de la fiche Beauté (vanity du matin) |
| `gumboum-sommeil-scene.png` | PNG 2160×2700 (4:5), fond plein | Section lifestyle de la fiche Sommeil (nuit, lune) |
| `gumboum-energie-scene.png` | PNG 2160×2700 (4:5), fond plein | Section lifestyle de la fiche Énergie (aube sur un toit) |

### Boucles vidéo de lévitation

| Fichier | Format | Usage prévu sur le site |
|---|---|---|
| `gumboum-beaute-levitation.mp4` | H264 1080×1350, 6 s, 24 i/s, boucle | Animation du héros Beauté (MP4 H.264, compatible partout) |
| `gumboum-beaute-levitation.webm` | VP9 1080×1350, 6 s, 24 i/s, boucle | Même boucle en WebM VP9 (plus légère), source prioritaire |
| `gumboum-sommeil-levitation.mp4` | H264 1080×1350, 6 s, 24 i/s, boucle | Animation du héros Sommeil (MP4 H.264, compatible partout) |
| `gumboum-sommeil-levitation.webm` | VP9 1080×1350, 6 s, 24 i/s, boucle | Même boucle en WebM VP9 (plus légère), source prioritaire |
| `gumboum-energie-levitation.mp4` | H264 1080×1350, 6 s, 24 i/s, boucle | Animation du héros Énergie (MP4 H.264, compatible partout) |
| `gumboum-energie-levitation.webm` | VP9 1080×1350, 6 s, 24 i/s, boucle | Même boucle en WebM VP9 (plus légère), source prioritaire |

### Déclinaisons réseaux sociaux (marges de sécurité : rien d'important dans les 15 % haut et bas)

| Fichier | Format | Usage prévu sur le site |
|---|---|---|
| `gumboum-signature-boum-1x1.png` | PNG 1080×1080 (1:1), fond plein | Post carré Instagram / Facebook (BOUM) |
| `gumboum-signature-boum-9x16.png` | PNG 1080×1920 (9:16), fond plein | Story / Reel / TikTok (BOUM) |
| `gumboum-beaute-heros-1x1.png` | PNG 1080×1080 (1:1), fond plein | Post carré Instagram / Facebook (héros Beauté) |
| `gumboum-beaute-heros-9x16.png` | PNG 1080×1920 (9:16), fond plein | Story / Reel / TikTok (héros Beauté) |
| `gumboum-sommeil-heros-1x1.png` | PNG 1080×1080 (1:1), fond plein | Post carré Instagram / Facebook (héros Sommeil) |
| `gumboum-sommeil-heros-9x16.png` | PNG 1080×1920 (9:16), fond plein | Story / Reel / TikTok (héros Sommeil) |
| `gumboum-energie-heros-1x1.png` | PNG 1080×1080 (1:1), fond plein | Post carré Instagram / Facebook (héros Énergie) |
| `gumboum-energie-heros-9x16.png` | PNG 1080×1920 (9:16), fond plein | Story / Reel / TikTok (héros Énergie) |
| `gumboum-beaute-macro-1x1.png` | PNG 1080×1080 (1:1), fond plein | Post carré Instagram / Facebook (macro Beauté) |
| `gumboum-beaute-macro-9x16.png` | PNG 1080×1920 (9:16), fond plein | Story / Reel / TikTok (macro Beauté) |
| `gumboum-sommeil-macro-1x1.png` | PNG 1080×1080 (1:1), fond plein | Post carré Instagram / Facebook (macro Sommeil) |
| `gumboum-sommeil-macro-9x16.png` | PNG 1080×1920 (9:16), fond plein | Story / Reel / TikTok (macro Sommeil) |
| `gumboum-energie-macro-1x1.png` | PNG 1080×1080 (1:1), fond plein | Post carré Instagram / Facebook (macro Énergie) |
| `gumboum-energie-macro-9x16.png` | PNG 1080×1920 (9:16), fond plein | Story / Reel / TikTok (macro Énergie) |
| `gumboum-beaute-scene-1x1.png` | PNG 1080×1080 (1:1), fond plein | Post carré Instagram / Facebook (scène Beauté) |
| `gumboum-beaute-scene-9x16.png` | PNG 1080×1920 (9:16), fond plein | Story / Reel / TikTok (scène Beauté) |
| `gumboum-sommeil-scene-1x1.png` | PNG 1080×1080 (1:1), fond plein | Post carré Instagram / Facebook (scène Sommeil) |
| `gumboum-sommeil-scene-9x16.png` | PNG 1080×1920 (9:16), fond plein | Story / Reel / TikTok (scène Sommeil) |
| `gumboum-energie-scene-1x1.png` | PNG 1080×1080 (1:1), fond plein | Post carré Instagram / Facebook (scène Énergie) |
| `gumboum-energie-scene-9x16.png` | PNG 1080×1920 (9:16), fond plein | Story / Reel / TikTok (scène Énergie) |

### Édition limitée ARC-EN-CIEL — sachet doypack

| Fichier | Format | Usage prévu sur le site |
|---|---|---|
| `gumboum-sachet-le-heros.png` | PNG 2160×2700 (4:5), fond transparent | Sachet détouré en lévitation, gummies multicolores en orbite (fond transparent) |
| `gumboum-sachet-le-heros-fond.png` | PNG 2160×2700 (4:5), fond plein | Même packshot sur fond arc-en-ciel assorti : héros de la page édition limitée |
| `gumboum-sachet-le-boum.png` | PNG 2160×2700 (4:5), fond plein | Déclinaison du visuel BOUM : bannière de lancement de l'édition limitée |
| `gumboum-sachet-le-scene.png` | PNG 2160×2700 (4:5), fond plein | Scène festive (confettis) : section lifestyle de la page édition limitée |
| `gumboum-sachet-le-levitation.mp4` | H264 1080×1350, 6 s, 24 i/s, boucle | Animation du héros édition limitée (MP4) |
| `gumboum-sachet-le-levitation.webm` | VP9 1080×1350, 6 s, 24 i/s, boucle | Même boucle en WebM |
| `gumboum-sachet-le-heros-carre.png` | PNG 1080×1080 (1:1), fond plein | Post carré réseaux (héros sachet) |
| `gumboum-sachet-le-heros-story.png` | PNG 1080×1920 (9:16), fond plein | Story 9:16 (héros sachet) |
| `gumboum-sachet-le-boum-carre.png` | PNG 1080×1080 (1:1), fond plein | Post carré réseaux (BOUM sachet) |
| `gumboum-sachet-le-boum-story.png` | PNG 1080×1920 (9:16), fond plein | Story 9:16 (BOUM sachet) |
| `gumboum-sachet-le-scene-carre.png` | PNG 1080×1080 (1:1), fond plein | Post carré réseaux (scène sachet) |
| `gumboum-sachet-le-scene-story.png` | PNG 1080×1920 (9:16), fond plein | Story 9:16 (scène sachet) |

### Étiquettes (textures appliquées dans Blender)

| Fichier | Format | Usage prévu sur le site |
|---|---|---|
| `etiquettes/gumboum-etiquette-beaute.png` | PNG 4096×2048 (4096:2048), fond plein | Texture d'enroulement complet du pot Beauté (face avant au centre, dos réservé au fichier d'impression) |
| `etiquettes/gumboum-bouchon-beaute.png` | PNG 2048×2048 (1:1), fond plein | Impression du dessus du bouchon Beauté |
| `etiquettes/gumboum-etiquette-sommeil.png` | PNG 4096×2048 (4096:2048), fond plein | Texture d'enroulement complet du pot Sommeil (face avant au centre, dos réservé au fichier d'impression) |
| `etiquettes/gumboum-bouchon-sommeil.png` | PNG 2048×2048 (1:1), fond plein | Impression du dessus du bouchon Sommeil |
| `etiquettes/gumboum-etiquette-energie.png` | PNG 4096×2048 (4096:2048), fond plein | Texture d'enroulement complet du pot Énergie (face avant au centre, dos réservé au fichier d'impression) |
| `etiquettes/gumboum-bouchon-energie.png` | PNG 2048×2048 (1:1), fond plein | Impression du dessus du bouchon Énergie |
| `etiquettes/gumboum-etiquette-boum.png` | PNG 4096×2048 (4096:2048), fond plein | Étiquette du pot du visuel BOUM (couleurs de marque, sans nom de formule) |
| `etiquettes/gumboum-etiquette-sachet-le.png` | PNG 2048×2867 (2048:2867), fond plein | Face du sachet édition limitée ARC-EN-CIEL |

### Sources Blender (régénération)

| Fichier | Format | Usage prévu sur le site |
|---|---|---|
| `gumboum-visuels.blend` | 11.0 Mo | Toutes les scènes des pots : héros animés (boucle 1-144), BOUM, macros, scènes lifestyle |
| `regenerer.py` | 0.1 Mo | Script maître bpy paramétrique (3 formules = variantes du même script) |
| `gumboum-sachet-le.blend` | 8.4 Mo | Scènes du sachet édition limitée (héros animé, BOUM, scène festive) |
| `regenerer-sachet-le.py` | 0.0 Mo | Script bpy du sachet (s'appuie sur regenerer.py) |
| `boum_anime.py` | 0.0 Mo | Animation BOUM : même scène que le visuel signature, bouchon projeté et gummies qui jaillissent, image par image (Cycles, données persistantes) |
| `rangee.py` | 0.0 Mo | Rendus « rangée » pour la page d'accueil : scènes héros sans gummies ni ombre, fond transparent, recadrées sur le produit |
| `sources/etiquettes_design.py` | 0.0 Mo | Design 2D des étiquettes (Pillow) appelé par les scripts |
| `sources/assembler.py` | 0.0 Mo | Recadrages 4:5 / 1:1 / 9:16, fonds, assemblage et encodage des vidéos |

## Hypothèses retenues

- **Forme du pot** : pot standard décrit dans le prompt (cylindre droit Ø ≈ 10 cm pour ≈ 11 cm de corps, large bouchon cranté à visser). À ajuster dès que ZOOMSHEAL confirme les dimensions : `R, H` dans `pot()`.
- **Gummies** : forme d'ourson (cohérente avec la boutique), couleurs corail/rose (Beauté), violet profond (Sommeil), orange (Énergie).
- **Pot du visuel BOUM** : les gummies des trois formules jaillissent ensemble, donc le pot porte l'étiquette de la marque (turquoise, sans nom de formule). Pour un BOUM par formule : `construire_boum()` avec `pot_formule(sc, 'beaute', ...)`.
- **Étiquettes** : design du fichier `ajout-design-etiquette.md` (dégradé de formule, bandeau turquoise en arc, GUMBOUM en lettres rondes bombées, éclat ton sur ton, pastille foncée, frise de 4 gummies, « 60 GUMMIES » et « COMPLÉMENT ALIMENTAIRE »). Dos blanc cassé avec la seule pastille de formule : **aucun texte légal, tableau ou code-barres inventé** ; la zone attend le fichier d'impression de Jean.
- **Bouchon** : couleur de la formule, mat, « GUMBOUM » imprimé en blanc sur le dessus.
- **Sachet** : doypack mat, dégradé rose → orange → jaune → vert → turquoise → violet, film mince iridescent léger dans les reflets, zip et soudures crantées, intérieur métallisé. Textes : GUMBOUM, ÉDITION LIMITÉE, ARC-EN-CIEL, rien d'autre.
- **Polices** : Fredoka (logo, lettres rondes) et Outfit (petites mentions), licence SIL Open Font License, fournies dans `sources/fonts/`.
- **HDRI studio** : généré par le script (softboxes de studio), aucun téléchargement n'étant possible depuis l'atelier de rendu.

## Limites rencontrées

- **Boucles vidéo** : rendues en trois passes Cycles pour tenir le temps de calcul : le produit (rendu une fois, puis translaté verticalement image par image), l'ombre portée (modulée selon la hauteur), et les gummies rendus image par image avec le produit comme masque d'occultation. Le produit ne tourne pas (étiquette toujours de face) ; les ombres des gummies sur le sol ne figurent pas dans les vidéos.
- **Caustiques réfractives** désactivées dans les rendus finaux : sur un processeur à 2 cœurs, elles ajoutaient surtout du bruit. Les reflets (studio, coat, film iridescent) et la lumière qui traverse les gummies (subsurface + transmission) sont bien calculés.
- **Subsurface** : « random walk » + cristaux de sucre transmissifs pour les macros ; modèle « Burley », plus rapide, pour les gummies plus petits à l'image.
- Échantillonnage modéré (24 à 32 par pixel) complété par le débruitage OpenImageDenoise : pour un tirage d'impression grand format, relancer avec `--samples 128`.

## Ajuster et régénérer

```bash
pip install bpy pillow numpy            # ou : blender -b -P regenerer.py -- <options>
python3 regenerer.py --visuel heros --formule sommeil          # héros 9:16 maître (2160×3840)
python3 regenerer.py --visuel levitation --formule energie     # boucle (passes + images)
python3 regenerer.py --visuel boum | macro | scene
python3 regenerer-sachet-le.py --visuel heros | boum | scene | levitation
python3 sources/assembler.py --rendus rendus --livraison .       # recadrages, fonds, MP4/WebM
```

Ce qui se règle en une ligne :
- **Couleurs** : dictionnaire `FORMULES` (gummy, rim light, étiquette, bouchon, fond) et `MARQUE_*` ; dégradé du sachet : `ARC_EN_CIEL` dans `sources/etiquettes_design.py`.
- **Lévitation** : `AMPLITUDE_LEVITATION`, `DUREE_BOUCLE_S`, `IPS`, et `ANNEAUX` (nombre de gummies, rayon, inclinaison, crans de rotation par boucle).
- **Angles** : appels `camera(...)` dans chaque `construire_*`.
- **Taille des gummies** : `TAILLE_GUMMY` ; densité de sucre : argument `sucre=` de `gummy()`.
- **Iridescence du sachet** : `FILM_IRIDESCENCE` (épaisseur du film en nm).

## Rendus « rangée » (page d'accueil, 12 décembre 2026)

| Fichier | Format | Usage |
|---|---|---|
| `gumboum-beaute-rangee.png` | 640×901, PNG transparent | Pot Beauté seul, pour la collection 3D de la page d'accueil |
| `gumboum-sommeil-rangee.png` | 640×901, PNG transparent | Pot Sommeil seul |
| `gumboum-energie-rangee.png` | 640×901, PNG transparent | Pot Énergie seul |
| `gumboum-sachet-le-rangee.png` | 640×933, PNG transparent | Sachet ARC-EN-CIEL seul |

Rendus Cycles (48 échantillons, débruitage) depuis les mêmes scènes héros que les packshots, avec les étiquettes officielles ; versions WebP pour le site dans `assets/web/rangee-*.webp`.

## Animation BOUM (12 décembre 2026)

| Fichier | Format | Usage |
|---|---|---|
| `gumboum-boum-anime.mp4` | 1080×1350, 24 i/s, 4,2 s (100 images), H.264 | Plan serré sur le pot qui tremble, BOUM à l'image 26 (flash, secousse de caméra, bouchon projeté), 60 gummies qui jaillissent et quelques-uns qui foncent vers l'objectif, recul de la caméra ; dernière image = visuel signature. Lecture unique (pas de boucle), section « Ça fait BOUM » de l'accueil et de la page produit |
| `gumboum-boum-anime.webm` | idem, VP9 | Même animation, plus légère, lue en priorité par les navigateurs |

Affiche (dernière image) pour le site : `assets/web/boum-anime-fin.webp`. Script : `boum_anime.py` (commandes de rendu et d'encodage en tête du fichier).

### Vidéo BOUM Higgsfield (12/12/2026)

| Fichier | Format | Usage |
|---|---|---|
| `higgsfield/gumboum-debut.jpg` | JPEG 1012×1350 | Image de départ donnée à Higgsfield (gros plan du pot fermé, image 1 de l'animation Blender) |
| `higgsfield/gumboum-fin.jpg` | JPEG 1012×1350 | Image de fin donnée à Higgsfield (visuel signature BOUM, image 100) |
| Vidéo web (hébergée chez Higgsfield) | MP4 H.264 High 4.0, 1080×1440, 24 i/s, 5 s, 3 Mo, sans son | Section « Ça fait BOUM » de l'accueil et de la page produit. Bouchon qui saute à l'image 23 |
| Image d'aperçu (hébergée chez Higgsfield) | JPEG 1080×1440 | Explosion à 2 s : image affichée avant la lecture ou si la lecture automatique est bloquée |

Modèle : Higgsfield Cinema Studio 3.0, genre action, 1080p, 3:4, 65 crédits. Original Higgsfield : 1248×1664, 11,5 Mb/s.
