# Ajout au prompt visuels GUMBOUM — Le design de l'ÉTIQUETTE du pot

---

## 📋 Pour Wilco — à lire avant tout

Tu as demandé une étiquette **très jolie** : ce fichier donne à Claude le design complet de l'étiquette à appliquer sur les pots dans Blender. Dis-lui en plus :

> **« Lis aussi le fichier `prompts/ajout-design-etiquette.md` dans le dépôt boutique-chemise et applique ce design d'étiquette sur tous les pots. »**

Le fichier vectoriel d'impression final (avec toutes les mentions légales au dos, aux dimensions exactes du pot) sera fourni par Jean dès que ZOOMSHEAL confirme les dimensions du pot. En attendant, Claude applique le design ci-dessous, avec un dos propre réservé — aucun texte légal inventé.

---

## Pour Claude — design d'étiquette à appliquer sur chaque pot

Le prompt principal ne donnait que le minimum (marque + nom de formule). Voici le **design complet** de l'étiquette, à créer comme **texture haute résolution** appliquée sur le pot (cylindre, étiquette pleine hauteur) :

### Format de la texture

- Texture d'étiquette **4096 × 2048 px** (enroulement complet du pot), générée par ton script ou un outil 2D, puis appliquée en matériau du cylindre.
- **Face avant** centrée sur le pot vu de face ; **face arrière** diamétralement opposée, propre et réservée (voir plus bas).
- Finition : étiquette **mate veloutée** (roughness élevée), textes et motifs nets — aucun flou, aucune lettre déformée.

### La face avant — design imposé

Composition verticale, du haut vers le bas :

1. **Fond** : dégradé doux de la **couleur de la formule** (Beauté : corail/rose ; Sommeil : violet profond ; Énergie : orange/jaune vif), plus clair en haut, plus soutenu en bas.
2. **Bandeau supérieur turquoise** (couleur de marque) en arc léger, fin et élégant — c'est le fil conducteur commun aux trois formules.
3. **« GUMBOUM »** en très grosses lettres **rondes et pleines**, blanches, avec un léger effet bombé/relief et une ombre portée douce — le logo domine l'étiquette, lisible de loin.
4. Derrière le logo, un **éclat « BOUM » discret** : rayons doux en éventail, ton sur ton (plus clair que le fond), qui donne l'énergie de la marque sans voler la vedette au nom.
5. **Nom de la formule** (« BEAUTÉ », « SOMMEIL » ou « ÉNERGIE ») en capitales blanches bien espacées, dans une **pastille arrondie** au ton plus foncé que le fond.
6. **Rangée de gummies illustrés** en bas de l'étiquette : 3 à 5 gummies translucides assortis à la formule, posés comme une frise joyeuse.
7. Mentions avant autorisées, en petit et propre, en bas : **« 60 GUMMIES »** et **« COMPLÉMENT ALIMENTAIRE »**. Rien d'autre.

### La face arrière — zone réservée

- Fond **blanc cassé propre**, avec la même pastille couleur de formule en en-tête portant le nom de la formule.
- Le reste de la surface reste **vide et net** : c'est là que viendra le fichier vectoriel d'impression de Jean avec les mentions légales européennes (ingrédients, valeurs, coordonnées de l'importateur). **N'invente aucun texte légal, aucun tableau nutritionnel, aucun code-barres.**

### Le bouchon

- Bouchon **couleur de la formule**, fini mat assorti à l'étiquette.
- Sur le dessus : **« GUMBOUM »** imprimé en blanc, centré, en lettres rondes comme le logo.

### Cohérence et QC (en plus des points du prompt principal)

- Les trois étiquettes forment une **famille** : même composition, même logo, même bandeau turquoise — seule la couleur de formule change.
- « GUMBOUM » parfaitement lisible sur chaque visuel où le pot est de face ; aucun texte parasite.
- Le design reste **premium et joyeux** : jamais chargé, jamais enfantin, jamais « médicament ».
