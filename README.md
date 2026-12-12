# GUMIZ — boutique de gummies vegan

Page produit d'une boutique de bonbons gélifiés vegan (saveur Tropical), mobile d'abord, avec :

- bandeau « Livraison offerte », en-tête avec menu et panier
- carrousel photos du produit
- choix de la quantité (3, 6 ou 10 sachets), abonnement (-15 %) ou achat unique
- panier latéral fonctionnel (conservé dans le navigateur du visiteur)
- accordéons Ingrédients / Informations produit
- section violette ondulée « Pourquoi on craque » avec oursons flottants
- cartes empilées animées « Prêts, partez, croquez ! »
- bandeau défilant incliné et pied de page

Les visuels (oursons gélifiés, sachets, mises en scène) sont des rendus 3D faits avec Blender (moteur Cycles). Les scripts sont dans `blender/`.

## Mettre en ligne avec GitHub Pages

Settings › Pages › Source : **Deploy from a branch** › branche `main`, dossier `/ (root)` › Save.
L'adresse sera `https://wilco971.github.io/boutique-gummies/`.

## À personnaliser avant la vente

- **Prix** : en haut du script dans `index.html` (`PACKS` et `SUB_OFF`).
- **Ingrédients, poids, allergènes, valeurs nutritionnelles** : textes indicatifs à remplacer par la fiche du fabricant.
- **Mentions** « 100 % végétal, sans gélatine, sans gluten, sans OGM » : à garder seulement si le fournisseur les garantit.
- **Paiement** : le bouton « Passer commande » est une démo ; à brancher sur Shopify ou Stripe.
- **Marque** : « GUMIZ » est un nom provisoire ; vérifier sa disponibilité à l'INPI avant de l'utiliser.

## Régénérer les visuels

```bash
pip install bpy pillow fonttools brotli
python3 blender/r_cutouts.py          # oursons détourés
python3 blender/labels.py             # étiquettes des sachets (polices Anton + Outfit en .ttf dans fonts/)
python3 blender/scenes.py -- hero macro pouch3q beach burst trio
python3 blender/assets.py             # conversion en WebP dans assets/
```

Les chemins sont réglés pour `/home/claude/` : adapte les constantes `R`, `A` et `F` en tête des scripts.
