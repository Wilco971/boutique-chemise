# Ajout — Page produit GUMBOUM : appliquer le modèle « Flow » (thème Evoke)

## Mission

Refaire la **zone d'achat de la page produit GUMBOUM** de ce dépôt en suivant, section par section et dans le même ordre, la structure de la page produit **Flow — Sleep Gummies** (page construite sur le thème Shopify Evoke, modèle de page produit à forte conversion partagé par le créateur e-commerce Lios). Le reste de la page (composition, « Pourquoi on craque », scènes lifestyle, section sachet, pied de page) ne change pas.

## La règle n° 1 — copier la forme du modèle, ne changer que le produit

Reproduis la disposition et les mécaniques de la page Flow : mêmes blocs, même ordre, même logique de présentation. Seuls le produit (GUMBOUM), les couleurs (palette GUMBOUM de ce dépôt), les textes (ceux de la boutique actuelle) et les prix (grille GUMBOUM ci-dessous) changent. Ne réinvente pas une autre mise en page.

## La structure Flow à appliquer, dans l'ordre

1. **Héros produit** : le pot en grand à gauche (ou au centre sur mobile), avec **3 tuiles bénéfices verticales à droite du pot**, comme Flow (« 60 Sleep Gummies / Rest / Fresh »). Pour GUMBOUM, par formule : tuile 1 « 60 GUMMIES », tuiles 2 et 3 = les deux bénéfices principaux de la formule, repris des textes déjà présents dans la boutique (aucune allégation santé nouvelle). Badge « BEST SELLER » en haut à gauche de l'image → « N° 1 DES VENTES » seulement si Wilco le valide ; sinon badge « NOUVEAU ».
2. **Miniatures** de la galerie sous l'image principale, comme aujourd'hui.
3. **Ligne de preuve sociale** sous la galerie (avatars + texte, comme Flow). **INTERDIT d'inventer un nombre de clients, d'avis ou de professionnels.** La boutique n'a pas encore d'avis : garder la mention actuelle « Vos avis arrivent bientôt » à cet emplacement, dans le même style visuel, en attendant les vrais avis.
4. **Titre + prix ancré** : nom de la formule, prix actuel et prix barré avec badge de réduction, comme Flow (« SAVE 27 % » → format « −15 % »), calculés depuis la grille ci-dessous, sans changer les prix.
5. **4 bénéfices en puces** avec icônes, repris des textes de la boutique.
6. **Sélecteur de bundles en cartes**, comme Flow : 3 cartes verticales avec radio, photo du ou des pots, prix barré et prix actuel, économie affichée. **La carte du milieu est présélectionnée** avec le ruban « LE PLUS CHOISI », la plus grosse porte le ruban « MEILLEURE OFFRE ». Grille GUMBOUM à conserver telle quelle : 1 pot 21,16 €/pot, 2 pots 19,08 €/pot, 3 pots 16,97 €/pot. **Sur la carte 3 pots, ajouter la ligne cadeau : « + Sachet Arc-en-ciel OFFERT (valeur 19,90 €) »** avec la miniature du sachet, comme les cadeaux des paliers supérieurs des pages du même modèle.
7. **L'abonnement reste présent** sous les bundles, dans son bloc actuel (« LE PLUS CHOISI » actuel passe sur le bundle du milieu ; l'abonnement garde sa présentation et son prix de 21,16 € toutes les 4 semaines, achat unique 24,90 €).
8. **Bouton d'ajout au panier fixe** (sticky) affichant les deux prix (barré et actuel), comme Flow.
9. **Ligne stock et livraison** sous le bouton : pastille verte « En stock » + « Commande aujourd'hui, reçois-le entre le [date] et le [date] » (délai 3 à 5 jours ouvrés calculé depuis la date du jour).
10. **Bloc garantie** sous la ligne de livraison, comme Flow (« 30-Day Return Guarantee ») : « Satisfait ou remboursé — 30 jours », avec la mention de démonstration déjà présente en pied de page ; noter dans le fichier REPRISE que cette garantie est **à valider par Wilco avant mise en ligne**.

## Ce qui ne change pas

- Les **prix** et la mention « prix et textes de démonstration, à valider avant la mise en ligne ».
- Le **sélecteur de formules** (Beauté / Sommeil / Énergie) et son fonctionnement : les tuiles, puces et bundles se mettent à jour par formule, comme le reste de la page aujourd'hui.
- Les **visuels** : ceux de `assets/`, avec le design d'étiquette officiel (voir `prompts/ajout-design-etiquette.md`). Aucune étiquette inventée, aucun texte légal inventé.
- La **page d'accueil** en cours de création (autre fichier prompt) : ne pas y toucher.

## Livrables

- La page produit modifiée dans ce dépôt, visuels inchangés dans `assets/`.
- Le fichier **REPRISE** mis à jour : blocs repris du modèle Flow, correspondance bloc par bloc, la garantie 30 jours signalée comme à valider, et ce qui reste à faire.
