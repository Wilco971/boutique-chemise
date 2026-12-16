# Rapport Shopify — CurveSonnet : fiche produit et catalogue

Date : 16 décembre 2026  
Boutique : `hi1t15-ma.myshopify.com`  
Branche du thème : `site-body-astra`  
Thème Shopify : `CurveSonnet — Prévisualisation`  
Commit Shopify : `eb5094137491acb70eed070f231a0ebc7b74a02c`

## 1. Modèle produit Liquid

- Template Shopify : `templates/product.json`.
- Routage : `sections/cs-store.liquid`.
- Modèle commun : `snippets/cs-product.liquid`.
- Interactions : `assets/cs-product.js`.
- Les deux fiches Astra historiques conservent leurs snippets dédiés : `cs-backless.liquid` et `cs-highback.liquid`.
- Le thème est enregistré mais reste non publié.

### Sections et fidélité au HTML Astra

| Section | État | Écart / raison |
|---|---|---|
| Galerie photo et miniatures | Partiel | Utilise les médias Shopify disponibles ; affiche un état « photo à venir » si aucun média. |
| Titre, prix, prix barré | Oui, avec limite | Montants cibles affichés en USD sur les produits tarifés. |
| Avis | Partiel | Aucun avis inventé ; affiche que les avis viendront après lancement. |
| Offre 1 pièce / lot de 2 | Visuel seulement | 39,99 $ / 69,99 $ en aperçu ; remise réelle du lot à configurer et tester. |
| Code WELCOME10 | Non | Non créé : audience à confirmer. |
| Sélecteurs de variantes | Oui si variantes réelles | Les options Shopify Taille/Couleur existantes sont utilisées. |
| Mensurations dynamiques | Partiel | Les deux fiches Astra historiques conservent leur tableau. Pas de tableau Nanbin : mesures en cm non confirmées. |
| Garantie 60 jours | Oui, en aperçu | Mention d'échange gratuit ; conditions juridiques finales à valider. |
| Bouton d'achat | Désactivé volontairement | Aperçu uniquement, aucune commande ni réservation de stock. |
| Bénéfices / détails / composition | Partiel | Affiche les informations connues ; ne complète pas les compositions inconnues. |
| Guide des tailles | Partiel | Renvoi vers la page Size guide ; mensurations par modèle encore à confirmer. |
| Livraison et retours | Partiel | Renvoi vers la page Shopify ; délais et conditions définitifs à confirmer. |
| FAQ | Oui, prudente | Pas de délais ni de promesses non confirmés. |

### Pied de page

Le pied de page global est conservé : logo et présentation CurveSonnet, badges de confiance, colonnes Shop / Help / About / Legal, appel à l'action, liens légaux et ligne de paiement. La mention Stripe reste qualifiée « Planned at launch · Checkout is closed » : Stripe n'est pas connecté.

## 2. État des 15 produits

Tous les produits restent en **BROUILLON**. Aucun doublon n'a été créé. Les 15 produits sont maintenant rattachés à la collection **CurveSonnet**.

| Produit | Photos Shopify | Prix / prix barré | Variantes | Collection |
|---|---:|---|---:|---|
| Backless Sculpt Bodysuit | 0 | 39,99 / 54,99 | 27 | Oui |
| High-Back Sculpt Bodysuit | 0 | 39,99 / 54,99 | 27 | Oui |
| Sculpt Seamless Mid-Thigh Bodysuit (MT000459) | 5 | 39,99 / 54,99 | 24 | Oui |
| Sculpt Seamless Brief Bodysuit (MT000460) | 4 | 39,99 / 54,99 | 30 | Oui |
| Sculpt Seamless Thong Bodysuit (MT000494) | 3 | 39,99 / 54,99 | 18 | Oui |
| Unlined Plunge Thong Bodysuit | 0 | 39,99 / 54,99 | 1 variante par défaut | Oui |
| Mid-Thigh Bodysuit | 0 | 39,99 / 54,99 | 1 variante par défaut | Oui |
| Zip-Front Brief Bodysuit | 0 | 39,99 / 54,99 | 1 variante par défaut | Oui |
| Boyshort Bodysuit | 0 | 39,99 / 54,99 | 1 variante par défaut | Oui |
| Mid-Thigh Shaper | 0 | 0,00 / aucun prix barré | 1 variante par défaut | Oui |
| Shaping Shorts | 0 | 0,00 / aucun prix barré | 1 variante par défaut | Oui |
| Tank Bodysuit | 0 | 39,99 / 54,99 | 1 variante par défaut | Oui |
| Short-Sleeve Bodysuit | 0 | 39,99 / 54,99 | 1 variante par défaut | Oui |
| Square-Neck Thong Bodysuit | 0 | 39,99 / 54,99 | 1 variante par défaut | Oui |
| Core Sculpt Waist Cincher | 0 | 0,00 / aucun prix barré | 1 variante par défaut | Oui |

Les montants sont les montants cibles en USD. **La devise principale Shopify est encore EUR** ; le changement USD n'a pas été effectué. Les montants enregistrés ne signifient donc pas que la boutique facture déjà en USD.

### Photos fournisseur

12 photos ont été importées depuis `fournisseur-nanbin/` et rattachées aux trois modèles :
- MT000459 : 5 photos ;
- MT000460 : 4 photos ;
- MT000494 : 3 photos.

Trois autres fichiers de photos portées MT000459 ont échoué à l'import Shopify et n'ont pas été attachés. Les autres modèles sélectionnés n'ont pas de photos fournisseur exploitables dans le dépôt. Les illustrations IA du thème ne sont pas présentées comme des photos réelles.

### Descriptions, composition et variantes

- Les trois argumentaires Nanbin ont été intégrés en anglais, sans nom de fournisseur.
- MT000459 : composition indiquée uniquement pour ce modèle — 77 % polyamide / 23 % élasthanne.
- MT000460 et MT000494 : composition non affichée, en attente de confirmation.
- Les dix autres fiches ajoutées récemment n'ont pas de descriptions fournisseur ou de textes Astra exploitables ; elles restent à compléter.
- Les variantes des trois modèles Nanbin existaient déjà et correspondent aux couleurs et tailles présentes dans Shopify.
- Les dix autres fiches ont encore une seule variante par défaut : options fournisseur non inventées.

## 3. Réglages et vérifications

| Réglage | État |
|---|---|
| Nom du magasin | Encore « Ma boutique » ; à remplacer par CurveSonnet dans Shopify Admin. |
| Devise principale | EUR ; USD non appliqué. |
| Code WELCOME10 | Absent ; création en attente de confirmation de l'audience (tous les clients ou nouveaux clients). |
| Pages légales | Les cinq pages existent en brouillon : Terms of Service, Shipping & Returns, Privacy Policy, Cookie Policy, Legal Notice. Les liens correspondants sont présents dans le pied de page. |
| Collection CurveSonnet | 15 produits rattachés. |
| Statut produits | 15/15 en brouillon. |
| Thème | CurveSonnet — Prévisualisation, non publié. |
| Mot de passe boutique | Toujours activé. |
| Paiements / Stripe | Non connectés ; aucune commande réelle. |

## 4. Captures de contrôle

Captures réalisées sur le thème non publié :
1. Accueil — bureau, 1440 px.
2. Fiche Sculpt Seamless Mid-Thigh — mobile, 390 px.
3. Fiche Sculpt Seamless Mid-Thigh — bureau, 1440 px.

L'outil de capture n'a pas fourni d'URL publique de prévisualisation. Le thème reste consultable dans Shopify via l'aperçu du thème non publié.

## 5. Reste à faire avant ouverture

1. Renommer la boutique en CurveSonnet et passer la devise principale en USD dans Shopify Admin.
2. Confirmer l'audience du code WELCOME10, puis créer et tester le code.
3. Configurer et tester réellement l'offre de deux pièces à 69,99 $.
4. Recevoir les photos et descriptions manquantes ; ajouter les options fournisseur exactes aux fiches qui n'ont qu'une variante par défaut.
5. Obtenir les tableaux de mensurations par modèle et les compositions manquantes.
6. Confirmer stocks, fournisseur, lieu d'expédition, tarifs, délais, retours, taxes et droits pour le marché américain.
7. Connecter Stripe ou le prestataire choisi, puis tester le checkout.
8. Finaliser et relire les cinq pages légales.
9. Connecter `curvesonnet.com` chez IONOS avec les valeurs DNS Shopify exactes.
10. Faire la recette complète avant de demander à Wilco l'autorisation de publier.

**Aucune publication, activation de paiement, ouverture au public ou commande réelle n'a été effectuée.**
