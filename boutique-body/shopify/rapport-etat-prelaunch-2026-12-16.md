# CurveSonnet — état de préparation Shopify
Date : 16 décembre 2026

## Modifications réalisées

- Import du thème `CurveSonnet — Prévisualisation` depuis `boutique-body/shopify/CurveSonnet-1.0.0.zip`.
- Thème conservé en statut `UNPUBLISHED`. Le thème `Horizon` reste le thème principal.
- Correction du routage produit pour les handles Shopify réels :
  - `backless-sculpt-bodysuit`
  - `high-back-sculpt-bodysuit`
- Correction de la lecture des variantes : Shopify expose actuellement `Size` en option 1 et `Color` en option 2.
- Préparation du sac d'achat en mode aperçu local : il ne crée pas de commande et ne réserve aucun stock.
- Ajout du contrat visuel `theme/DESIGN.md`.
- Création des pages Shopify `Size guide`, `Our story` et `Creators & affiliates`, toutes en brouillon.
- Création du marché `United States` en brouillon, avec USD comme devise du marché. Il n'est pas activé.
- Vérification : la protection par mot de passe de la boutique est activée.

## Configuration de sécurité conservée

- Thème CurveSonnet non publié.
- `prelaunch = true`.
- `pair_ready = false`.
- `show_offer = false`.
- Indexation désactivée dans le thème (`noindex,nofollow`).
- Aucun paiement, aucune commande réelle et aucune ouverture publique activés.

## Éléments qui empêchent encore l'ouverture commerciale

### Devise et marché
- Devise principale actuelle de la boutique : EUR.
- Seule devise de présentation activée au niveau de la boutique : EUR.
- Le marché France est le seul marché actif.
- Le marché United States existe en brouillon et utilise USD, mais n'est pas encore activé.
- Les prix du catalogue doivent être alignés sur les prix publics USD avant toute activation.

### Livraison et stock
- Les pays actuellement autorisés dans les destinations d'expédition sont BE, DE, ES, FR, IT et NL.
- L'unique emplacement Shopify actif est à Brest, France. Aucun emplacement d'expédition américain n'est configuré.
- Le stock Shopify est à zéro sur tous les produits.
- Les produits ne doivent pas être rendus achetables tant que le stock et le lieu d'expédition réels ne sont pas confirmés.

### Catalogue
- 15 produits existent dans Shopify et sont tous en brouillon.
- Les deux produits de lancement ont chacun 27 variantes, mais aucun stock.
- Les 10 nouveautés ajoutées récemment sont des fiches de préparation : prix à 0,00, variante par défaut, sans description ni photo. Elles restent en brouillon en attendant les informations fournisseur.
- Les illustrations du thème sont des créations IA identifiées comme telles. Elles ne remplacent pas des photos réelles des échantillons.

### Paiement, domaine et conformité
- Stripe n'est pas connecté.
- Le DNS du domaine `curvesonnet.com` n'est pas encore raccordé à Shopify.
- Les pages Terms of Service, Shipping & Returns, Privacy Policy, Cookie Policy et Legal Notice restent en brouillon. Les informations légales et commerciales réelles doivent être ajoutées et relues.
- Les tarifs et délais d'expédition américains, le lieu réel d'expédition, les taxes et les paramètres de retour doivent être confirmés.

## Prochaines étapes avant toute ouverture

1. Confirmer la devise principale et finaliser les prix USD (ou configurer une grille de prix USD dédiée au marché américain).
2. Configurer un emplacement d'expédition américain réel et les tarifs de livraison.
3. Renseigner les stocks et vérifier les variantes XS–5XL et les trois teintes sur les deux produits de lancement.
4. Remplacer les illustrations IA par des photos réelles autorisées des échantillons.
5. Compléter les pages juridiques avec les coordonnées et informations exactes de l'entreprise.
6. Connecter Stripe, puis effectuer une commande de test.
7. Raccorder le DNS IONOS et vérifier le domaine.
8. Effectuer les tests mobile/desktop, panier, tailles, livraison, taxes et paiement.
9. Obtenir l'accord explicite du fondateur avant de publier le thème, activer les paiements ou retirer le mot de passe.

Aucune de ces étapes de publication ou d'activation n'a été effectuée dans cette intervention.

## Traçabilité technique

- Thème Shopify importé : `CurveSonnet — Prévisualisation` (`gid://shopify/OnlineStoreTheme/214106734917`), rôle `UNPUBLISHED`.
- Version enregistrée dans l'historique du thème : `c2282a1ae457d2997204e68cc21530107de85af2`.
- Les corrections de code ont également été enregistrées dans la branche GitHub `site-body-astra` (routage, variantes, sac d'aperçu et contrat visuel).
- L'archive ZIP `CurveSonnet-1.0.0.zip` reste l'archive d'import d'origine ; elle n'a pas été reconstruite après ces corrections. Le thème Shopify importé, lui, contient les corrections enregistrées ci-dessus.
