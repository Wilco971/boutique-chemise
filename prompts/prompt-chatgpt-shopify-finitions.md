# Prompt ChatGPT n°2 — CurveSonnet Shopify : finitions

Suite du prompt `prompts/prompt-chatgpt-shopify-page-produit-identique.md` et de ton rapport `prompts/rapport-shopify-page-produit.md`. Même boutique (hi1t15-ma.myshopify.com), mêmes règles : **aucune publication, aucune suppression, tout reste en brouillon et le thème en prévisualisation**. Wilco validera avant toute mise en ligne.

## 1. Photos Nanbin qui ont échoué (3 fichiers)

Ton rapport signale 3 fichiers photo rejetés par Shopify. Identifie-les précisément (modèle, couleur, nom de fichier dans `fournisseur-nanbin/`), ré-encode-les proprement (JPEG, sRGB, moins de 20 Mo, moins de 5 000 px de côté) et rattache-les aux bonnes fiches. Objectif : chaque fiche Nanbin avec ses photos produit ET portées complètes. Si un fichier est corrompu à la source, dis lequel et pourquoi, sans le remplacer par une image inventée.

## 2. Descriptions des 12 autres produits

Seules les 3 fiches Nanbin ont leur description. Complète les 12 autres fiches avec les textes de la branche **`site-body-astra`** du dépôt (textes des fiches Astra correspondantes). Aucun avis inventé, aucune certification inventée, **jamais le nom d'un fournisseur** dans un texte visible. Si un produit n'a aucun texte source dans le dépôt, rédige une description courte et strictement factuelle à partir de son nom et de sa catégorie (coupe, matière seulement si elle est écrite quelque part dans le dépôt), et signale-la comme « description minimale » dans ton rapport.

## 3. Lot de 2 pièces à 69,99 $ : rendre la remise RÉELLE

Le lot est affiché dans le thème mais la remise n'est pas active. Mets en place un mécanisme réel et vérifiable (application officielle Shopify Bundles, ou remise automatique Shopify équivalente) pour que 2 pièces d'un même modèle coûtent bien 69,99 $ au panier. Teste-le dans un panier d'aperçu et décris dans ton rapport le mécanisme exact choisi et le résultat du test. L'affichage sur la fiche doit correspondre au centime près à ce que le panier calcule.

## 4. Code promo WELCOME10

Le code est créé par Jean dans l'admin : **vérifie sa présence dans Réductions** (WELCOME10, −10 %, tous les clients, une seule utilisation par client, sans montant minimum, sans date de fin). S'il est présent et conforme, ne crée aucun doublon et note-le dans ton rapport. S'il est absent, crée-le avec exactement ces réglages.

## 5. Pied de page : vérification bloc par bloc

Dans le thème de prévisualisation, vérifie le pied de page contre le modèle Skyvant décrit dans le premier prompt (bloc marque + badges de confiance ; colonnes de liens ; bloc newsletter ; colonne Légal reliée aux 5 pages existantes ; ligne « Paiement sécurisé par Stripe » + icônes de cartes ; barre © + ligne légale). Liste dans ton rapport, bloc par bloc : conforme / écart et correction faite.

## 6. Livraison États-Unis : préparer la structure

Crée la zone d'expédition « United States » et le profil de livraison par défaut pour les produits CurveSonnet. Pour les tarifs : reprends ceux affichés sur le site de la branche `site-body-astra` s'ils y figurent ; sinon, laisse les tarifs à zéro et signale-le comme point bloquant dans ton rapport (ne fixe aucun tarif au hasard).

## 7. Favicon de la boutique

Le favicon n'est pas encore posé. Prends le logo CurveSonnet de la branche `site-body-astra` (les vrais logos y sont), génère un favicon propre et lisible en petit format (carré, fond et monogramme de la marque), et pose-le dans les réglages du thème de prévisualisation. Signale-le dans ton rapport.

## À NE PAS faire dans cette mission

- Les 3 articles shaper (Mid-Thigh Shaper, Shaping Shorts, Core Sculpt Waist Cincher) sont déjà à 39,99 $ / 54,99 $ (fixés par Jean) : ne modifie pas leurs prix.
- Les stocks restent à 0 (aucun stock réel n'existe encore).
- Aucune activation de paiement, aucun DNS, aucune publication.

## Rapport

Mets à jour `prompts/rapport-shopify-page-produit.md` (branche main) avec une section « Finitions » : photos corrigées (lesquelles), descriptions complétées (lesquelles, source de chacune), mécanisme du lot et résultat du test panier, code WELCOME10 créé (capture des réglages), pied de page bloc par bloc, zone de livraison créée, et la liste finale de ce qui bloque encore la vente, point par point.
