# Prompt ChatGPT — CurveSonnet : finitions du thème Shopify (code uniquement)

Boutique : hi1t15-ma.myshopify.com — thème de PRÉVISUALISATION uniquement (id 214106734917). Ne rien publier, ne pas toucher au thème en ligne (Horizon), ne modifier aucun prix, aucun stock, aucun produit. Travaille uniquement sur le code du thème de prévisualisation et les réglages indiqués, puis rends un rapport avec captures (accueil pied de page, une fiche produit).

Contexte : boutique CurveSonnet (shapewear, US, USD). Les 5 pages légales existent déjà dans Shopify (masquées) : Privacy Policy, Terms of Service, Shipping & Returns, Cookie Policy, Legal Notice (handles : privacy-policy, terms-of-service, shipping-returns, cookie-policy, legal-notice — vérifie les handles réels avant de lier).

## Tâche 1 — Favicon
Le logo de marque existe dans le dépôt GitHub Wilco971/boutique-chemise : boutique-body/public/assets/mark.svg (monogramme CS crème sur fond brun). Pose ce fichier comme favicon du thème de prévisualisation (réglage du thème si disponible, sinon balise link rel="icon" dans theme.liquid pointant vers le fichier téléversé dans les Fichiers Shopify). Vérifie son affichage dans l'aperçu.

## Tâche 2 — Pied de page : colonne Légal vers les vraies pages
Aujourd'hui les liens légaux du pied de page pointent vers des vues internes courtes (/?view=privacy, /?view=terms, /?view=shipping, /?view=cookies). Remplace-les par les vraies pages Shopify :
- Privacy Policy -> /pages/privacy-policy
- Terms of Service -> /pages/terms-of-service
- Shipping & Returns -> /pages/shipping-returns
- Cookie Policy -> /pages/cookie-policy
- AJOUTE le lien manquant : Legal Notice -> /pages/legal-notice

## Tâche 3 — Pied de page : bloc newsletter
Le pied de page n'a aucun champ e-mail. Ajoute un bloc newsletter conforme au modèle standard de la marque : titre court, une phrase, champ e-mail + bouton (formulaire client Shopify natif), placé dans le bloc d'appel à l'action existant, sans casser la structure (bloc marque + badges, colonnes de liens, CTA, colonne Légal, ligne « Paiement sécurisé par Stripe » + icônes cartes, barre copyright).

## Tâche 4 — Politiques de la boutique (Paramètres -> Politiques)
Seule la Privacy Policy est définie. Renseigne les autres politiques en reprenant le contenu des pages légales déjà créées dans la boutique :
- Conditions de vente (Terms of Service) : contenu de la page Terms of Service.
- Politique d'expédition : contenu de la page Shipping & Returns.
- Mention légale : contenu de la page Legal Notice (après la tâche 5).
Ne change pas la Privacy Policy existante.

## Tâche 5 — Page Legal Notice : hébergeur
La page contient encore le texte provisoire « [HOSTING PROVIDER — TO BE COMPLETED BEFORE LAUNCH] ». Remplace-le par l'hébergeur réel de la boutique : Shopify Inc., 151 O'Connor Street, Ground floor, Ottawa, Ontario K2P 2L8, Canada. Ne modifie rien d'autre dans la page (éditeur : Wilco François, EI, SIRET 843 539 115 00033, 24 rue de Champagne, 29200 Brest — déjà en place).

## Interdictions
- Ne publie rien, ne retire pas le mot de passe de la boutique.
- Ne modifie ni prix, ni stocks, ni produits, ni réductions (WELCOME10 et la remise paire sont en place).
- N'invente aucun avis, aucune certification, aucun partenaire.
- Aucun nom de fournisseur nulle part.

## Rapport attendu
Pour chaque tâche : fait / pas fait et pourquoi, avec captures du pied de page corrigé et de l'onglet du navigateur montrant le favicon.
