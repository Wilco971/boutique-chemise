# Thème Shopify « The Silhouette »

Code du nouveau site CurveSonnet, dans `theme-silhouette/`. Publié le 19 décembre 2026 avec l'accord de Wilco. La boutique reste protégée par mot de passe et en noindex.

## Revenir à l'ancien thème

Dans Shopify : Boutique en ligne > Thèmes > « SAUVEGARDE — ancien thème (19 déc. 2026) » > Publier. Ses fichiers texte sont aussi dans `theme-en-ligne-sauvegarde-2026-12-19/`.

## Régler le site sans code

Dans l'éditeur de thème, « Paramètres du thème » :

| Groupe | Réglage |
|---|---|
| Colors | Couleurs du site. Le beige studio doit rester celui des rendus. |
| Before launch | Mode avant ouverture (paiement fermé) et noindex |
| Offers | Prix Solo, Duo et Trio, badges, seuil de livraison offerte. Ces prix sont un affichage : la remise correspondante doit exister dans Shopify. |

Les textes et l'ordre des produits se changent section par section.

## Avant d'ouvrir

1. Créer une zone de livraison États-Unis et le tarif gratuit dès 69,99 $.
2. Créer la remise Trio à 94,99 $, sinon le panier affichera un autre total.
3. Mettre du stock sur les modèles et tailles à vendre.
4. Couper le mode avant ouverture, puis le noindex, puis le mot de passe.

## Ce que fait le thème

- **Accueil** : body 3D qui tourne au défilement et suit la souris, ligne des onze coupes, grille éditoriale, gros plans, calcul de taille, lots, questions.
- **Collections** : filtres par taille, couleur et coupe ; le modèle tourne au survol.
- **Fiche produit** : visionneuse 3D en premier, photos et rendus à la couleur choisie, lots, tailles épuisées barrées, gros plans 3D, avis à zéro tant qu'il n'y en a pas de vrais.
- **Studio 3D** : `/collections/curvesonnet?view=studio`.
- **Panier coulissant** avec le lot suivant mis en avant.

## Fichiers utiles

| Fichier | Rôle |
|---|---|
| `assets/sil.css`, `assets/sil.js` | Styles et comportements |
| `assets/sil-viewer.js`, `assets/sil-three.js` | Visionneuse 3D |
| `assets/cs3d-*.glb` | Modèles 3D |
| `assets/cs-*-front/back/angle.webp` | Rendus par modèle et par couleur |
| `snippets/sil-model.liquid` | Lien entre un produit et son modèle 3D |
| `snippets/sil-shade.liquid` | Pastilles de couleur |

Pour ajouter un produit : ajouter son identifiant dans `sil-model.liquid`. Sans modèle 3D, le site affiche ses photos.
