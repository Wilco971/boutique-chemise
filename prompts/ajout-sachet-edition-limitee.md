# Ajout au prompt visuels GUMBOUM — Sachet ÉDITION LIMITÉE « Arc-en-ciel »

---

## 📋 Pour Wilco — à lire avant tout

Claude est déjà en train de produire les visuels du prompt principal. Dis-lui en plus :

> **« Lis aussi le fichier `prompts/ajout-sachet-edition-limitee.md` dans le dépôt boutique-chemise et produis ces visuels en même temps que les autres. »**

Décision de Wilco (2026-12-12) : la gamme principale GUMBOUM reste en **pot** ; le **sachet arc-en-ciel flashy** devient une **édition limitée**.

---

## Pour Claude — à appliquer en complément du prompt principal

Tu produis, avec la même exigence photoréaliste (Cycles, matériaux physiques, script `bpy` paramétrique régénérable, `.blend` livré), les visuels d'un **sachet souple (doypack avec zip refermable)** pour l'édition limitée GUMBOUM :

### Le produit

- Sachet doypack mat au **dégradé arc-en-ciel vif et flashy** (bandes de couleurs franches qui se fondent : rose, orange, jaune, vert, turquoise, violet), avec une **touche holographique/iridescente** légère dans les reflets — joli et joyeux, jamais kitsch.
- Contenu : un **mix de gummies multicolores** (les couleurs des trois formules réunies).
- Textes autorisés sur le sachet, et eux seuls : **« GUMBOUM »**, **« ÉDITION LIMITÉE »**, **« ARC-EN-CIEL »**. Aucun autre texte, aucune allégation santé, aucun dosage, aucun logo tiers.
- Le sachet doit avoir l'air réel : plis légers du film, soudures haut et bas, zip visible en haut, reflets de studio cohérents avec les autres visuels de la marque.

### Livrables (même dossier, même manifeste)

À enregistrer dans le dépôt `Wilco971/boutique-chemise`, dossier `assets/visuels/`, et à ajouter au `MANIFEST.md` :

1. `gumboum-sachet-le-heros.png` — packshot héros du sachet en lévitation, fond transparent, vertical 4:5 (2160×2700 min).
2. `gumboum-sachet-le-heros-fond.png` — même packshot sur fond arc-en-ciel assorti.
3. `gumboum-sachet-le-boum.png` — déclinaison du visuel signature « BOUM » : explosion figée de gummies multicolores jaillissant du sachet ouvert.
4. `gumboum-sachet-le-scene.png` — scène lifestyle lumineuse et festive (confettis de couleurs sobres, lumière claire), sachet intégré naturellement.
5. `gumboum-sachet-le-levitation.mp4` + `.webm` — boucle de lévitation 6 s (1080×1350), cohérente avec les boucles des pots.
6. Déclinaisons réseaux **1:1** et **9:16** des visuels 1, 3 et 4 (suffixes `-carre` et `-story`), marges de sécurité pour le texte.
7. Le `.blend` et le script `regenerer-sachet-le.py` dans le même dossier de travail que les autres livrables Blender.

### QC (en plus des 6 points du prompt principal)

- Le dégradé arc-en-ciel reste fidèle d'un visuel à l'autre (mêmes couleurs, même ordre).
- L'iridescence reste subtile : elle se voit dans les reflets, elle ne déforme pas la lisibilité de « GUMBOUM ».
- Les trois textes autorisés sont nets et correctement orthographiés ; aucun autre texte n'apparaît.
