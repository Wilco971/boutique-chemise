# Prompt pour ChatGPT (Astra) — Création de la boutique Shopify CurveSonnet

À donner à ChatGPT/Astra. Ce prompt remplace l'ancien prompt de « rattachement » :
la boutique Shopify n'existe pas encore, c'est ChatGPT qui la crée.
Phrase de transmission : « Lis le fichier boutique-body/prompt-creation-shopify-curvesonnet.md
du dépôt boutique-chemise et exécute-le en entier. »

---

## Mission

Le site CurveSonnet existe déjà en statique : 11 pages en anglais US livrées par Astra dans
`boutique-body/public/` (branche `site-body-astra` du dépôt boutique-chemise), avec branding,
logo, offres, plan marketing et captures de contrôle. Objectif : **créer la boutique Shopify
CurveSonnet et y installer ce site**, pour vendre réellement (paiements, commandes, stock,
étiquettes d'expédition). Le fondateur ne crée pas la boutique lui-même : tu la crées via ton
accès Shopify. S'il faut sa connexion, sa signature ou un moyen de paiement, arrête-toi à
cette étape précise et dis-lui exactement quoi cliquer — n'invente aucun identifiant.

## Étape 0 — Créer la boutique

1. Crée une boutique Shopify nommée **CurveSonnet**, forfait **Basic** (profiter de l'offre
   d'essai en cours : 3 jours gratuits puis 1 €/mois pendant 3 mois ; si la création via un
   outil IA ouvre droit à l'essai prolongé de 4 mois relevé dans le centre d'aide Shopify,
   prendre cette voie).
2. Réglages de base : devise **USD**, marché principal **États-Unis**, langue anglais,
   fuseau Europe/Paris pour l'administration.
3. Vendeur : entreprise individuelle Wilco François, SIRET 843 539 115 00033,
   24 rue de Champagne, 29200 Brest, France. E-mail de la boutique pour l'instant :
   francois.wilco@gmail.com (contact@curvesonnet.com le remplacera quand le domaine sera actif).
4. Note l'adresse de la boutique (en *.myshopify.com) : elle doit figurer en tête du rapport
   final, c'est elle qui servira au branchement du domaine.

## Étape 1 — Installer le site : le même site, sur Shopify

1. **Recréer le site à l'identique sur Shopify.** Exigence du fondateur, non négociable : le
   site Shopify doit être **exactement** celui qu'Astra a créé dans `boutique-body/public/` —
   mêmes pages, même design, mêmes effets (héros immersif façon MUTO ONE : produit en très
   grand, typographie géante, teinte de page selon la couleur choisie, scène 3D Three.js,
   animations), même charte, même logo CurveSonnet. Le Liquid n'est que le contenant technique
   imposé par Shopify pour brancher le panier, le paiement et les commandes derrière ce même
   site : il ne doit **rien changer au rendu visible**. Interdictions : partir d'un thème
   générique (Dawn ou autre), simplifier un effet, « adapter » le design. Si un effet semble
   impossible à reproduire à l'identique, le signaler AVANT toute substitution — jamais de
   dégradation silencieuse. **Preuve exigée** : captures côte à côte (site statique / site
   Shopify) pour chaque page, jointes au rapport ; tout écart visible non résolu = travail
   non livré.
2. **Créer les produits** : les deux modèles livrés (dos nu, dos haut), prix 39,99 $
   (barré 54,99 $), lot de 2 à 69,99 $ « Most Popular + Free Shipping », tailles XS–5XL,
   couleurs de lancement (Black / Espresso / Cappuccino + tons peau). Préparer aussi la
   structure pour recevoir les 13 modèles sélectionnés chez le fournisseur dès que leurs
   photos HD et leurs prix arriveront (voir `boutique-body/prompt-arguments-modeles.md`).
3. **Préserver l'exigence n°1** : les mensurations s'affichent automatiquement au clic sur la
   taille (bust / waist / hip, pouces + bascule cm), mêmes chiffres que le guide des tailles.
4. **Fiches produit** : appliquer les mécanismes des pages de référence enregistrées dans
   `modeles/landing-pages-tendances/` du même dépôt (valeur empilée chiffrée, bundles,
   garantie visible près du bouton, order bump pertinent) sans copier leurs textes et sans
   inventer d'avis ni de chiffres.
5. **Pages légales** : intégrer les textes déjà rédigés (dossier `curvesonnet-legal/` :
   terms-of-service, shipping-and-returns, privacy-policy, cookie-policy, legal-notice) —
   garantie 60 jours et échange de taille gratuit inclus, aucune allégation de perte de poids.
6. **Pied de page standard** des boutiques du fondateur (modèle Skyvant / Cute Beauty adapté en
   anglais) : bloc marque + badges, colonnes de liens, CTA, colonne Legal, ligne « Secure
   payment by Stripe » + cartes, barre ©.
7. **Réglages boutique** : livraison gratuite dès 69,99 $, expédition standard 4,99 $
   (délais 3–6 jours, préparation 1–2 jours), taxes US configurées, e-mails transactionnels
   aux couleurs de la marque.

## Étape 2 — Domaine curvesonnet.com

1. Dans l'admin Shopify : Paramètres → Domaines → « Connect existing domain » →
   curvesonnet.com, et suivre le flux jusqu'à l'affichage des enregistrements DNS exigés.
2. **Donner les enregistrements DNS exacts** (A, CNAME, TXT de vérification éventuel) dans le
   rapport final : Jean les créera chez IONOS dès que le domaine y sera actif (vérification
   IONOS en cours au 16/12/2026). Ne jamais annoncer le domaine comme branché tant que les
   DNS ne sont pas en place et propagés.

## Interdits

- Aucun nom de fournisseur affiché, nulle part.
- Aucun avis, nombre de ventes ou chiffre inventé.
- Produits en « OutOfStock », boutique protégée par mot de passe et non indexée tant que le
  stock n'est pas arrivé.
- **Aucune mise en ligne publique sans validation du fondateur.**
- Aucun paiement ni engagement au nom du fondateur : si Shopify demande une carte pour le
  forfait, s'arrêter et le signaler dans le rapport.

## Sauvegarde et rapport (obligatoire)

- Tout le travail enregistré sur GitHub au fur et à mesure : thème et documentation dans
  `boutique-body/` sur la branche `site-body-astra` du dépôt boutique-chemise. Si ce n'est
  pas poussé sur GitHub, ce n'est pas livré.
- Rapport final `boutique-body/rapport-creation-shopify.md` contenant : l'adresse
  *.myshopify.com de la boutique, ce qui a été créé (thème, produits, pages, réglages), les
  écarts éventuels avec le site statique, **les enregistrements DNS exacts à créer chez
  IONOS**, et la liste de ce qui reste à faire par le fondateur (moyen de paiement du forfait,
  activation des paiements, validation avant ouverture).
