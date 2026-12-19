# Thème Shopify « The Silhouette »

Code du nouveau site CurveSonnet, dans `theme-silhouette/`. La boutique reste protégée par mot de passe et en noindex.

## Versions dans Shopify

| Thème | État | Contenu |
|---|---|---|
| « CurveSonnet — The Silhouette (nouveau site 3D) » (214243803461) | En ligne | Première version, publiée le 19 décembre 2026 avec l'accord de Wilco |
| « CurveSonnet — The Silhouette (rendus définitifs) » (214300590405) | Copie non publiée | Identique à ce dépôt : rendus définitifs, page d'ouverture, corrections |
| « SAUVEGARDE — ancien thème (19 déc. 2026) » (214106734917) | Non publiée | Ancien site, intact |

Le thème en ligne ne se modifie pas et ne se republie pas sans la validation de Wilco.

Avant de publier la copie : comparer les deux thèmes fichier par fichier. Des applications écrivent directement dans le thème en ligne. Judge.me l'a fait le 19 décembre (`snippets/sil-card.liquid` et `templates/product.json`) ; ses ajouts ont été repris ici.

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
2. Créer la remise Trio à 94,99 $, sinon le panier affichera un autre total. L'opération est prête et validée dans `controle-toolkit/op-trio.graphql`.
3. Mettre du stock sur les modèles et tailles à vendre.
4. Couper le mode avant ouverture, puis le noindex, puis le mot de passe.

## Contrôles avant chaque livraison

1. `controle-toolkit/valider.sh theme-silhouette` : contrôle officiel Shopify de tous les fichiers Liquid et JSON. Attendu : aucune remarque.
2. Parcours d'achat, ruptures de stock et accessibilité sur l'aperçu local.
3. Empreinte de chaque fichier reçu par Shopify, comparée à celle du dépôt.

## Ce que fait le thème

- **Page d'ouverture** (mot de passe) : logo actuel, body 3D qui tourne seul, inscription par e-mail, entrée par mot de passe. Le message réglé dans Shopify remplace le texte s'il existe.
- **Avis** : widgets Judge.me dans la section Reviews, aux couleurs de la marque. Les badges vides sont masqués.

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
