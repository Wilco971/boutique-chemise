# Prompt pour Claude — Maison Hanoï : rendre la vitrine VIVANTE

## Le fichier à reprendre

La vitrine actuelle est dans ce dépôt, ici :

- **`maison-hanoi/index.html`** — page unique autonome (HTML/CSS/JS, assets intégrés).

C'est une boutique démo de cheveux vietnamiens premium, en français, nom de travail « Maison Hanoï ».
Elle contient déjà : les 5 méthodes (Tape-In, Kératine, Clip-In, Weft & Bundles, Perruques),
un configurateur fonctionnel (méthode, longueur, nuance, grade A+/A++/A+++, texture, quantité)
avec calcul de prix en direct et échéancier 3×/4× sans frais, la grille tarifaire complète,
les 18 textures et les 66 nuances, une section atelier, un simulateur de paiement fractionné et une FAQ.

## Le problème (retour de Wilco, mot pour mot)

« Le site il est bien mais il est dormant. Il est pas assez animé. Il donne pas envie.
Il est pas charmant. Pour moi c'est pas encore à la hauteur de mes exigences. »

## Deux exigences précises de Wilco (prioritaires)

1. **La première page (le hero) est LE plus important** : pas trop de blabla.
   Une image forte : **une femme avec de beaux cheveux longs**, le minimum de texte,
   l'envie immédiate. Tout le reste de la page vient après.
2. **Le pied de page doit être au top niveau** : le même pied de page que les autres
   sites de Wilco (niveau Skyvant / Cute Beauty) — complet, structuré, premium
   (marque, navigation, liens légaux, contact, éléments de confiance, copyright).
   Et si tu peux en faire quelque chose d'**exceptionnel**, fais-le : c'est un plus
   explicitement demandé.

3. **Une vraie histoire d'entreprise (storytelling), quelque chose de carré** :
   raconte l'histoire de la maison et de son atelier partenaire — **sans jamais nommer
   le fournisseur** — en parlant de la fabrication des cheveux. Matière vérifiée à utiliser
   (issue du catalogue fournisseur, ne rien inventer au-delà) : atelier à Hanoï (Vietnam)
   qui fabrique depuis 2006, plus de 800 m² d'atelier, cheveux 100 % humains vietnamiens,
   tissages et finitions faits main, tri et contrôle qualité pièce par pièce, trois grades
   (Single Drawn A+, Double Drawn A++, Super Double Drawn A+++), 18 textures, 66 nuances,
   longueurs de 6″ à 34″, préparation à la commande. Ton : maison sérieuse, savoir-faire,
   circuit direct sans intermédiaire. C'est cette histoire qui justifie le positionnement
   premium et le « direct atelier ».

## Ta mission

Reprendre cette vitrine et la rendre **beaucoup plus vivante, animée et charmante**,
au niveau d'un site beauté haut de gamme qui donne envie d'acheter.
**Niveau d'animation de référence exigé par Wilco : celui de Cute Beauty** (le site
beauté qu'il fait réaliser pour un client) — c'est ce standard d'animation qui doit
être atteint, pas un niveau en dessous :

- Hero vivant : visuel en mouvement (vidéo ou animation générée — par exemple un fond ou
  un élément 3D/animé produit sous Blender, rendu en WebM/MP4 en boucle, avec poster de repli),
  typographie qui s'anime à l'arrivée, parallaxe douce.
- Animations au défilement partout : révélations, compteurs, transitions entre sections,
  micro-interactions sur les cartes produits et les pastilles de nuances.
- Le configurateur doit rester **100 % fonctionnel** (mêmes données, mêmes prix, même
  échéancier) mais devenir un plaisir à utiliser : transitions animées quand on change de
  méthode/longueur/nuance, photo qui réagit aux choix.
- Ambiance « charmante » : palette beauté premium, rythme, respirations, détails soignés,
  version mobile impeccable, mode clair/sombre conservés.

## Règles NON négociables

1. **Ne JAMAIS afficher le nom du fournisseur** (ni son nom, ni sa marque, ni ses coordonnées,
   ni ses badges) — ni dans les textes, ni dans les images, ni dans les métadonnées.
   On parle uniquement de « notre atelier partenaire au Vietnam ». Les clientes ne doivent
   avoir aucune piste pour commander en direct chez le fournisseur.
2. **Aucun faux avis client**, aucune fausse certification, aucun faux partenaire.
3. Les **données produits restent celles du fichier actuel** : méthodes, longueurs par famille
   (le 34″ n'existe que pour le Weft), grades et leurs pourcentages, 18 textures, 66 nuances.
4. Les **prix restent ceux de la grille actuelle**, étiquetés « tarifs de pré-lancement /
   grille provisoire » tant que la grille définitive n'est pas fournie.
5. Le français partout, le paiement en 3×/4× sans frais mis en avant, aucun nom de marque
   définitif autre que « Maison Hanoï » (nom de travail).

## Livraison

- Mets à jour `maison-hanoi/index.html` (et ses éventuels assets dans `maison-hanoi/`)
  directement dans ce dépôt, avec un message de commit clair.
- À la fin, résume ce que tu as animé/ajouté, section par section, pour que Wilco puisse
  comparer avec la version actuelle.
