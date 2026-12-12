# Prompt pour Claude — Visuels GUMBOUM sous Blender (photoréalistes, niveau « à couper le souffle »)

---

## 📋 Pour Wilco — à lire avant tout

Tu n'as qu'une phrase à dire à Claude :

> **« Lis le fichier `prompt-claude-visuels-gumboum-blender.md` et applique ce qu'il y a dedans. »**

Tout le reste est écrit pour lui, ci-dessous. Il doit tout produire seul : les rendus, les fichiers sources, le manifeste, et l'enregistrement dans le dépôt GitHub `Wilco971/boutique-chemise` (dossier `assets/visuels/`), pour que Jean Bouquin intègre ensuite les visuels à la boutique.

---

## 🎯 Mission — pour toi, Claude

Tu vas créer la totalité des visuels de la marque **GUMBOUM** (gummies compléments alimentaires) dans Blender, au niveau **photoréaliste le plus élevé que tu puisses atteindre** — le niveau « à couper le souffle » qui fait s'arrêter le pouce sur un fil Instagram et qui démarque immédiatement la marque de ses concurrents (Lemme, Vegobears, marques françaises de gummies). Leurs visuels sont propres mais convenus : pot posé, fond pastel, lumière plate. Toi, tu livres de la lévitation, une explosion de gummies figée en plein vol, de la macro extrême rétroéclairée et des scènes 3D stylisées par formule. Travaille comme un directeur artistique 3D senior : chaque pixel est intentionnel.

## La marque

- **GUMBOUM** — gummies compléments alimentaires, pot de **60 gummies**, marque blanche haut de gamme, fun et premium.
- **3 formules** (une seule marque, trois univers couleur) :
  - **BEAUTÉ** — biotine + zinc, pectine vegan. Couleur de formule : **corail / rose**. Gummies assortis : rose corail translucide.
  - **SOMMEIL** — formule du soir. Couleur de formule : **violet profond**. Gummies assortis : violet profond translucide.
  - **ÉNERGIE** — formule du matin / coup de boost. Couleur de formule : **orange / jaune vif**. Gummies assortis : orange lumineux translucide.
- **Univers de la boutique** (déjà construite, copie du modèle Vegobears) : **fond turquoise de marque** dominant, **section contrastée violette**, ton fun et premium. Tes visuels doivent être cohérents avec cette palette : le turquoise est la couleur de marque, le violet la couleur de contraste, et chaque formule garde SA couleur propre.

## Technique Blender imposée

- **Moteur Cycles** obligatoire (path tracing, matériaux physiques) pour tous les rendus finaux. Pas d'Eevee pour les livrables.
- **Gummies en subsurface scattering** : matériau translucide réaliste (SSS avec profondeur et teinte assortie à la formule), **enrobage sucre cristallisé en micro-géométrie et/ou particules** sur la surface — c'est le détail qui vend le réalisme en macro. Légères imperfections volontaires (micro-bulles internes, variations de teinte) : le parfait plastique se voit et se rejette.
- **Reflets et caustiques** soignés : verre/plastique du pot, surface d'appui quand il y en a une, lumière qui traverse les gummies.
- **HDRI studio** pour les réflexions, **éclairage 3 points + rim light colorée** (la rim light prend la couleur de la formule — c'est la signature lumineuse GUMBOUM).
- **Profondeur de champ macro** sur les gros plans : bokeh propre, mise au point chirurgicale sur le sujet.
- **Script `bpy` paramétrique et régénérable EXIGÉ** : un seul script maître, les 3 formules sont des **variantes** du même script (paramètres : couleur SSS, couleur rim light, couleur de fond, nom de formule sur l'étiquette). Livrer le `.blend` ET le script `.py` commenté, de sorte que n'importe quel visuel puisse être régénéré ou ajusté sans tout refaire.

## Livrables visuels — le cœur du travail

### 1. Packshot héros de chaque formule (×3)
Pot **flottant en lévitation**, gummies **en orbite** autour du pot, fond couleur de marque (turquoise) ou couleur de formule selon la variante, ombre douce portée cohérente avec la lévitation.
- PNG **fond transparent** + PNG **fond plein**.
- Format vertical **4:5, 2160 × 2700 px minimum**.

### 2. Le visuel signature « BOUM » — celui que les concurrents n'ont pas
**Explosion figée** de gummies multicolores (les 3 couleurs de formules mélangées) **jaillissant du pot ouvert**, comme un ralenti extrême photographié au millième de seconde : trajectoires dynamiques, sucre qui scintille, lumière dramatique, fond turquoise profond. C'est LE visuel héros de la marque.
- Version affiche héros (vertical 4:5) + version carrée réseaux (1:1).

### 3. Macro extrême (×3, une par formule)
**UN seul gummy en très gros plan** : texture du sucre cristallisé, translucidité **rétroéclairée** (la lumière traverse le gummy), micro-bulles visibles, profondeur de champ macro. Fond assorti à la formule.

### 4. Scènes lifestyle 3D stylisées (×3, une par formule)
Scènes entièrement 3D (objets et décors uniquement — voir garde-fous), le pot intégré naturellement :
- **BEAUTÉ** : vanity lumineuse, ambiance matin clair, miroir, tons corail et lumière douce.
- **SOMMEIL** : nuit, lune, tons violets profonds, ambiance feutrée et calme.
- **ÉNERGIE** : aube dynamique, tons chauds orange/jaune, sensation de mouvement et de départ.

### 5. Boucle vidéo de lévitation (×3, une par formule)
Boucle parfaite de **6 secondes** : le pot lévite doucement, les gummies orbitent, raccord invisible. Cohérente avec le packshot héros de la même formule (même cadrage, même lumière) — elle animera le héros de la boutique.
- **MP4 + WebM**, **1080 × 1350** (vertical 4:5).

### 6. Set réseaux sociaux
Chaque visuel clé (signature BOUM, packshots, macros, scènes lifestyle) décliné en **1:1** et **9:16**, avec **marges de sécurité** respectées : sujet et étiquette jamais dans les 15 % de bords haut/bas que les plateformes recouvrent de texte et de boutons.

## Intégration — nommage fixe et dépôt GitHub

Enregistre **tous** les rendus dans le dépôt GitHub **`Wilco971/boutique-chemise`**, dossier **`assets/visuels/`**, avec exactement ces noms (aucune variation, aucun espace, aucun accent dans les noms de fichiers) :

| Fichier | Contenu |
|---|---|
| `assets/visuels/gumboum-beaute-heros.png` | Packshot héros Beauté, fond plein, 4:5 |
| `assets/visuels/gumboum-beaute-heros-transparent.png` | Packshot héros Beauté, fond transparent |
| `assets/visuels/gumboum-sommeil-heros.png` | Packshot héros Sommeil, fond plein, 4:5 |
| `assets/visuels/gumboum-sommeil-heros-transparent.png` | Packshot héros Sommeil, fond transparent |
| `assets/visuels/gumboum-energie-heros.png` | Packshot héros Énergie, fond plein, 4:5 |
| `assets/visuels/gumboum-energie-heros-transparent.png` | Packshot héros Énergie, fond transparent |
| `assets/visuels/gumboum-signature-boum.png` | Visuel signature BOUM, affiche héros 4:5 |
| `assets/visuels/gumboum-signature-boum-carre.png` | Visuel signature BOUM, version 1:1 |
| `assets/visuels/gumboum-beaute-macro.png` | Macro extrême Beauté |
| `assets/visuels/gumboum-sommeil-macro.png` | Macro extrême Sommeil |
| `assets/visuels/gumboum-energie-macro.png` | Macro extrême Énergie |
| `assets/visuels/gumboum-beaute-scene.png` | Scène lifestyle Beauté (vanity, matin) |
| `assets/visuels/gumboum-sommeil-scene.png` | Scène lifestyle Sommeil (nuit, lune) |
| `assets/visuels/gumboum-energie-scene.png` | Scène lifestyle Énergie (aube) |
| `assets/visuels/gumboum-beaute-levitation.mp4` | Boucle lévitation Beauté 6 s, 1080×1350 |
| `assets/visuels/gumboum-beaute-levitation.webm` | Boucle lévitation Beauté 6 s, WebM |
| `assets/visuels/gumboum-sommeil-levitation.mp4` | Boucle lévitation Sommeil 6 s, 1080×1350 |
| `assets/visuels/gumboum-sommeil-levitation.webm` | Boucle lévitation Sommeil 6 s, WebM |
| `assets/visuels/gumboum-energie-levitation.mp4` | Boucle lévitation Énergie 6 s, 1080×1350 |
| `assets/visuels/gumboum-energie-levitation.webm` | Boucle lévitation Énergie 6 s, WebM |
| `assets/visuels/gumboum-signature-boum-1x1.png` | Déclinaison réseaux 1:1 du visuel BOUM |
| `assets/visuels/gumboum-signature-boum-9x16.png` | Déclinaison réseaux 9:16 du visuel BOUM |
| `assets/visuels/gumboum-beaute-heros-1x1.png` | Déclinaison réseaux 1:1 du héros Beauté |
| `assets/visuels/gumboum-beaute-heros-9x16.png` | Déclinaison réseaux 9:16 du héros Beauté |
| `assets/visuels/gumboum-sommeil-heros-1x1.png` | Déclinaison réseaux 1:1 du héros Sommeil |
| `assets/visuels/gumboum-sommeil-heros-9x16.png` | Déclinaison réseaux 9:16 du héros Sommeil |
| `assets/visuels/gumboum-energie-heros-1x1.png` | Déclinaison réseaux 1:1 du héros Énergie |
| `assets/visuels/gumboum-energie-heros-9x16.png` | Déclinaison réseaux 9:16 du héros Énergie |
| `assets/visuels/gumboum-beaute-macro-1x1.png` | Déclinaison réseaux 1:1 de la macro Beauté |
| `assets/visuels/gumboum-beaute-macro-9x16.png` | Déclinaison réseaux 9:16 de la macro Beauté |
| `assets/visuels/gumboum-sommeil-macro-1x1.png` | Déclinaison réseaux 1:1 de la macro Sommeil |
| `assets/visuels/gumboum-sommeil-macro-9x16.png` | Déclinaison réseaux 9:16 de la macro Sommeil |
| `assets/visuels/gumboum-energie-macro-1x1.png` | Déclinaison réseaux 1:1 de la macro Énergie |
| `assets/visuels/gumboum-energie-macro-9x16.png` | Déclinaison réseaux 9:16 de la macro Énergie |
| `assets/visuels/gumboum-beaute-scene-1x1.png` | Déclinaison réseaux 1:1 de la scène Beauté |
| `assets/visuels/gumboum-beaute-scene-9x16.png` | Déclinaison réseaux 9:16 de la scène Beauté |
| `assets/visuels/gumboum-sommeil-scene-1x1.png` | Déclinaison réseaux 1:1 de la scène Sommeil |
| `assets/visuels/gumboum-sommeil-scene-9x16.png` | Déclinaison réseaux 9:16 de la scène Sommeil |
| `assets/visuels/gumboum-energie-scene-1x1.png` | Déclinaison réseaux 1:1 de la scène Énergie |
| `assets/visuels/gumboum-energie-scene-9x16.png` | Déclinaison réseaux 9:16 de la scène Énergie |
| `assets/visuels/gumboum-visuels.blend` | Fichier Blender source complet |
| `assets/visuels/regenerer.py` | Script bpy paramétrique (3 formules = variantes) |
| `assets/visuels/MANIFEST.md` | Manifeste des livrables (voir ci-dessous) |

Crée en plus **`assets/visuels/MANIFEST.md`** : la liste de **chaque** livrable avec son nom de fichier, son format (dimensions, fond transparent ou plein, durée pour les vidéos), et **son usage prévu sur le site** (héros boutique, fiche formule, section lifestyle, réseaux sociaux…). Jean Bouquin s'en servira pour intégrer les visuels à la boutique sans avoir à deviner.

## Garde-fous — non négociables

- **Étiquettes des pots** : uniquement le texte « **GUMBOUM** » et le nom de la formule (« **BEAUTÉ** », « **SOMMEIL** » ou « **ÉNERGIE** »). **Aucun autre texte inventé** : pas d'allégation santé, pas de promesse (« cheveux plus forts », « sommeil profond »…), pas de dosage, pas de quantité autre que celle fournie, pas de logo ni de nom de concurrent, pas de faux label ou de fausse certification.
- **Aucune main, aucun visage, aucune personne photoréaliste** : objets, produits et scènes uniquement. Les scènes lifestyle sont des décors 3D sans personnages.
- **Forme du pot** : pot standard décrit ici — cylindre droit, bouchon large à visser, étiquette pleine hauteur aux couleurs de la formule. Si une référence produit réelle est nécessaire pour aller plus loin, **demande-la à Wilco au lieu d'inventer** une forme de pot fantaisiste.
- **Cohérence boutique** : turquoise de marque et violet de contraste identiques à l'univers de la boutique ; les couleurs de formules (corail/rose, violet profond, orange/jaune vif) restent stables d'un visuel à l'autre.

## Contrôle qualité — 6 points à vérifier avant de livrer

1. **Netteté** : aucun flou involontaire ; le sujet est piqué au pixel près aux formats livrés.
2. **Lisibilité de l'étiquette** : « GUMBOUM » et le nom de la formule sont parfaitement lisibles sur chaque visuel où le pot apparaît de face — aucun texte parasite, aucune lettre déformée.
3. **Cohérence des couleurs** : turquoise, violet et couleurs de formules conformes à l'univers de la boutique, identiques entre packshot, macro, scène et vidéo d'une même formule.
4. **Translucidité propre** : aucun artefact (taches, bandes, bruit parasite, sucre flottant dans le vide) dans le subsurface scattering ni dans l'enrobage cristallisé.
5. **Formats respectés** : dimensions, ratios (4:5, 1:1, 9:16, 1080×1350), fonds (transparent/plein) et durée des boucles (6 s, raccord invisible) conformes à la table.
6. **Nommage respecté** : chaque fichier porte exactement le nom prévu dans la table, au bon endroit (`assets/visuels/`), et figure dans `MANIFEST.md`.

## Ce que tu dois rapporter à Wilco quand tu as fini

Quand tout est livré et poussé dans le dépôt, dis à Wilco, en quelques lignes :
1. La **confirmation** que les visuels sont enregistrés dans `Wilco971/boutique-chemise`, dossier `assets/visuels/`, avec le nombre total de fichiers livrés.
2. Le **visuel signature BOUM** et les **3 packshots héros** présentés en premier (ce sont eux qu'il regardera).
3. Toute **hypothèse** que tu as dû faire (forme du pot, teinte exacte…) et toute **limite** rencontrée.
4. Ce qu'il peut te demander d'ajuster facilement grâce au script paramétrique (couleurs, angles, rythme des boucles).
