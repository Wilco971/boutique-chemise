# Prompt pour ChatGPT (Astra) — Rattachement de CurveSonnet à Shopify

À donner à ChatGPT/Astra après l'ouverture de la boutique Shopify par Wilco.
Phrase de transmission : « Lis le fichier boutique-body/prompt-rattachement-shopify.md du dépôt
boutique-chemise et exécute-le en entier. »

---

## Mission

Le site CurveSonnet existe déjà : 11 pages statiques en anglais US livrées par Astra dans
`boutique-body/public/` (branche `site-body-astra` du dépôt boutique-chemise), avec branding,
logo, offres, plan marketing et captures de contrôle. Il faut maintenant le **rattacher à
Shopify** pour vendre réellement : paiements, commandes, stock, étiquettes d'expédition.

## Ce que Wilco fait lui-même (ne pas le faire à sa place)
1. Créer la boutique Shopify (offre Basic) au nom de CurveSonnet.
2. Donner l'accès collaborateur à ChatGPT/Astra selon la procédure Shopify.
3. Valider avant toute mise en ligne publique.

## Travail demandé à Astra

1. **Convertir le site statique en thème Shopify** (Liquid) en recopiant fidèlement le design
   livré : héros immersif façon MUTO ONE (produit en très grand, typographie géante, teinte de
   page selon la couleur choisie, scène 3D Three.js), animations, charte et logo CurveSonnet.
   Si un effet ne peut pas être reproduit à l'identique dans Shopify, le signaler AVANT de le
   remplacer — jamais de dégradation silencieuse du design.
2. **Créer les produits** dans Shopify à partir des pages existantes : les deux modèles livrés
   (dos nu, dos haut), prix 39,99 $ (barré 54,99 $), lot de 2 à 69,99 $ « Most Popular + Free
   Shipping », tailles XS–5XL, couleurs de lancement (Black / Espresso / Cappuccino + tons peau).
3. **Préserver l'exigence n°1** : les mensurations s'affichent automatiquement au clic sur la
   taille (bust / waist / hip, pouces + bascule cm), mêmes chiffres que le guide des tailles.
4. **Pages légales** : intégrer les textes déjà rédigés (dossier `curvesonnet-legal/` :
   terms-of-service, shipping-and-returns, privacy-policy, cookie-policy, legal-notice) —
   garantie 60 jours et échange de taille gratuit inclus, aucune allégation de perte de poids.
5. **Pied de page standard** des boutiques du fondateur (modèle Skyvant / Cute Beauty adapté en
   anglais) : bloc marque + badges, colonnes de liens, CTA, colonne Legal, ligne « Secure payment
   by Stripe » + cartes, barre ©.
6. **Réglages boutique** : devise USD, marché États-Unis d'abord, livraison gratuite dès
   69,99 $, expédition standard 4,99 $ (délais 3–6 jours, préparation 1–2 jours), taxes US
   configurées, e-mails transactionnels aux couleurs de la marque.
7. **Domaine** : préparer le rattachement de curvesonnet.com (hébergé chez IONOS) à Shopify —
   donner les enregistrements DNS exacts à créer ; l'application dans IONOS se fait après
   validation du fondateur.
8. **Interdits** : aucun nom de fournisseur affiché ; aucun avis ou chiffre inventé ; produits en
   « OutOfStock » / boutique non indexée tant que le stock n'est pas arrivé ; **aucune mise en
   ligne publique sans validation du fondateur**.
9. **Sauvegarde GitHub** : tout le travail (thème, réglages documentés, captures avant/après)
   enregistré dans `boutique-body/` sur la branche `site-body-astra`, avec un rapport de
   rattachement listant ce qui est branché, ce qui diffère du site statique, et ce qui reste à
   faire par le fondateur (paiement Shopify, DNS IONOS, activation des paiements).
