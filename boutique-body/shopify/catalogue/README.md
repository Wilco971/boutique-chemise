# Catalogue CurveSonnet

Le fichier `launch-shopify.csv` regroupe deux produits en brouillon. Chaque produit a 27 variantes, d’abord la couleur, puis la taille. La gamme de départ inclut les tons Espresso et Cappuccino. Les quantités initiales sont nulles et chaque variante refuse la vente en rupture. La colonne de quantité du CSV concerne une boutique à emplacement unique. Pour plusieurs emplacements, contrôler le fichier des stocks Shopify et les quantités disponibles par emplacement avant toute activation.

Importer uniquement dans une boutique neuve, protégée, en USD, sans écraser un produit existant. Vérifier les deux identifiants d’URL `backless` et `highback`. Le catalogue n’importe aucune illustration de maquette comme photographie réelle. Le thème fournit les illustrations de travail. Utiliser les images vérifiées pour les fiches et les canaux commerciaux avant ouverture.

La remise de 9,99 $ sur deux pièces du même modèle doit être configurée côté Shopify. Le CSV ne crée aucune remise ni aucun stock de lot indépendant. Le montant du duo est de 69,99 $ avant taxes. Voir le rapport pour les contrôles du panier et de la livraison.

Les 13 coupes de `upcoming.json` correspondent dans l’ordre au [brief des modèles](https://github.com/Wilco971/boutique-chemise/blob/9a7733b/boutique-body/prompt-arguments-modeles.md). Elles restent hors du thème et hors import. Aucune grille ni teinte des deux premières coupes n’est appliquée aux nouvelles références par défaut.

Exécuter `node shopify/catalogue.mjs` depuis `boutique-body` après mise à jour de la grille commune. Le fichier des mensurations et la table du thème proviennent de `src/catalog.mjs`.
