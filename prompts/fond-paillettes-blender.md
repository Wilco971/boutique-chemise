# Prompt n°14 — Animer le fond paillettes (style Sephora) sous Blender, pour le hero Cute Beauty

## Contexte

Jean a recopié l'arrière-plan de la pub de Noël Sephora (« Here it is ») pour **Cute Beauty** (marque beauté du client de Wilco) : un fond pailleté festif en dégradé — argenté et bleu glacier en haut, rose poudré en bas — couvert de micro-paillettes et de reflets scintillants type bokeh. Le fond statique existe déjà :

- fichier : `fond-hero-paillettes-sephora.webp` (Wilco te le fournira ; il est aussi rangé dans le dépôt cutebeauty-vitrine, dossier `img/`)
- **si tu n'as pas ce fichier, demande-le à Wilco — ne régénère pas un autre fond et n'en invente pas un différent.**

Wilco placera ce fond derrière la photo de la première partie (hero) du site Cute Beauty. Il veut ce fond **en mouvement**, animé par toi sous Blender.

## Ta mission

Créer, sous Blender, une **boucle vidéo parfaitement fluide** de ce fond pailletté animé, fidèle à l'image source.

### Fidélité au modèle (règle de Wilco : copier la forme, ne pas réinterpréter)

- Mêmes couleurs, même dégradé (argenté/bleu glacier → rose poudré), même densité de paillettes que l'image source.
- Aucun texte, aucun logo, aucun produit, aucun personnage, aucun élément ajouté.
- Le fond seul, pleine page, dans le format portrait de l'image source.

### Animation attendue

- Mouvement **lent, subtil et premium** : scintillement des paillettes (twinkle), dérive très douce de quelques reflets, léger balayage lumineux — comme la pub Sephora, mais en mouvement.
- Rien de rapide ni de distrayant : ce fond vivra derrière une vraie photo produit.
- Voies possibles : l'image source en texture de base sur un plan, shader animé pour le scintillement (bruit/Voronoi en émission), plus un système de particules léger pour la profondeur. Caméra fixe.
- **Boucle parfaite et invisible** : 8 secondes, 30 fps, la transition fin → début ne doit pas se voir.

### Livrables (à commiter dans ce dépôt, dossier `fond-paillettes-anime/`)

1. Le fichier `.blend` de la scène.
2. La boucle rendue en **WebM (VP9)** et en **MP4 (H.264)**, au format portrait de l'image source (1080 × 1350 ou supérieur, même ratio).
3. Une image **poster PNG** (première frame) en secours.
4. Poids web visé : ≤ 3 Mo par vidéo ; si le rendu dépasse, fournis aussi une version compressée.
5. Un court extrait d'intégration HTML/CSS : `<video autoplay muted loop playsinline>` en fond de hero, avec l'image statique en `poster` et en repli si la vidéo ne charge pas.
6. Une note dans `REPRISE.md` : ce qui a été fait, les réglages clés de la scène, et où sont les fichiers.

### Règles

- Ne rien déployer, ne rien publier : livrer les fichiers dans le dépôt, Wilco validera.
- Ne pas toucher au reste du site ni aux autres dossiers.
- Compte rendu final à Wilco : fichiers livrés, durée/format/poids des vidéos, et confirmation que la boucle est invisible.
