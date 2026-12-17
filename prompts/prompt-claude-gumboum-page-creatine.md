# Prompt pour Claude — GUMBOUM : ajouter la page produit « Creatine Gummies » en recopiant la page modèle

Lis ce fichier en entier, puis exécute-le. Travail sur le dépôt **boutique-chemise** (le site GUMBOUM validé par Wilco, version US en anglais et en dollars, servi par GitHub Pages depuis la racine : `index.html`, `produit.html`, `gummies.html`).

## 1. La tâche

Ajouter au site une **page produit pour une 4e formule GUMBOUM : « Creatine Monohydrate Gummies »** (pastèque), en **recopiant à l'identique** la page produit modèle que Wilco a envoyée : la fiche réalisée par le designer @johntech778 pour Omni Longevity « Creatine Monohydrate Gummies », archivée dans ce dépôt à `modeles/pdp-creatine-gummies-johntech/` (capture `01.jpg` et `README.md` d'analyse bloc par bloc — lis les deux avant de coder).

« À l'identique » veut dire : même disposition, mêmes blocs dans le même ordre, mêmes mécanismes. Seuls changent la marque (GUMBOUM), le produit (le pot GUMBOUM) et les textes adaptés au produit.

## 2. La page à recopier, bloc par bloc

1. **Barre d'annonce** avec emplacement compte à rebours (voir garde-fou n°2).
2. **En-tête** du site GUMBOUM (celui des pages existantes).
3. **Colonne gauche** : galerie du produit (grand visuel + miniatures).
4. **Colonne droite** :
   - badge « BESTSELLER » ;
   - titre produit ;
   - ligne note + nombre de clients (voir garde-fou n°1) ;
   - prix et prix barré, pastille d'économie (« Save $40.00 » sur l'offre Single) ;
   - sélecteur de parfum ;
   - **3 cartes d'offres** : Single **39,99 $** (barré 79,99 $) ; Duo **72,99 $** (barré 159,98 $) badge « MOST POPULAR », **présélectionnée**, avec un sélecteur de parfum par pot ; Trio **94,99 $** (barré 239,97 $) badge « BEST VALUE » ;
   - **5 bénéfices à coches** (adaptés à la créatine : force, performance, récupération, prise de masse, format gummies sans poudre) ;
   - bouton d'achat pleine largeur ;
   - ligne « 30-Day Guarantee | Ships in 24H » et rangée des logos de paiement (Mastercard, Amex, Apple Pay, Google Pay, Shop Pay, Visa, PayPal).
5. **Pied de page** : celui du site actuel, à l'identique.

## 3. Adaptation GUMBOUM

- Format GUMBOUM : **pot de 60 gummies** (pas le sachet du modèle) ; parfum pastèque ; 3 g de créatine par portion, 30 portions par pot.
- Charte GUMBOUM du site existant : logo en arc, bandeau turquoise de marque, signature « BOUM », mêmes polices et mêmes composants que `produit.html`.
- Visuels : réutilise les assets du dépôt (`assets/`) ; le pot créatine n'existe pas encore en rendu — mets le visuel signature BOUM en visuel principal provisoire et signale-le dans ton résumé (ne redessine jamais l'étiquette).
- Intégration : nouvelle page `creatine.html` à la racine ; ajoute la formule « Créatine » dans la rangée collection de `index.html` et dans la section des formules, avec lien vers `creatine.html`, **sans rien casser de l'existant** (les 3 formules actuelles et leurs pages restent inchangées).

## 4. Garde-fous (obligatoires)

1. **Aucune preuve sociale inventée** : la note « 4.8 » et « 10,000+ Happy Customers » sont les chiffres du modèle, pas ceux de GUMBOUM. Recopie les emplacements visuels, mais mets des valeurs d'attente signalées par un commentaire HTML `<!-- A VALIDER PAR WILCO -->` ; ne présente jamais ces chiffres comme réels.
2. **Pas de faux compte à rebours permanent** : prévois l'emplacement dans la barre d'annonce, inactif tant que Wilco n'a pas fixé une vraie offre datée.
3. **Prix** : ceux du modèle (39,99 / 72,99 / 94,99 $ et prix barrés associés) sont repris comme prix de travail, signalés `<!-- PRIX DU MODELE, A VALIDER PAR WILCO -->` dans le code. La formule créatine n'est pas encore sourcée chez le fournisseur : la page est une maquette de vente, pas une page de commande active — le bouton d'achat reste présent visuellement mais la page ne doit pas être reliée à un paiement réel.
4. **Branche de travail** : `gumboum-creatine`, pull request vers `main`, **aucune fusion** (Wilco validera la page avant publication — GitHub Pages sert `main`, donc ne pousse rien sur `main`).

## 5. Livraison

Termine par un résumé : fichiers créés/modifiés, ce qui est recopié à l'identique du modèle, les emplacements marqués « à valider par Wilco » (preuve sociale, compte à rebours, prix), et ce qui manque pour passer en réel (rendu du pot créatine, sourcing de la formule, prix définitifs).
