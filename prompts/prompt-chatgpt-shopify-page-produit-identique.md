# Prompt ChatGPT — CurveSonnet : page produit Shopify à l'identique du HTML Astra + produits complets

À exécuter par ChatGPT, en une seule mission, jusqu'au bout. Boutique Shopify : **hi1t15-ma.myshopify.com** (compte francois.wilco@gmail.com). Dépôt de référence : **Wilco971/boutique-chemise**.

## Source de vérité du design (à recopier, pas à réinterpréter)

La branche **`site-body-astra`** du dépôt contient le site HTML livré par Astra : 11 pages EN/US, vrais logos CurveSonnet, charte, fiches produit complètes. **La page produit de cette branche est le modèle EXACT à reproduire sur Shopify.** Fidélité exigée : mêmes sections dans le même ordre, mêmes textes, mêmes prix affichés, mêmes couleurs, même hiérarchie visuelle, version mobile d'abord. Ne pars pas d'un thème générique : pars du thème Shopify en place, crée un **modèle de page produit (template Liquid) dédié** qui reproduit la fiche Astra section par section, puis applique-le aux produits.

Éléments de la fiche Astra à reproduire à l'identique :
- Galerie photo produit + photos portées.
- Titre, prix **39,99 $ barré 54,99 $**, avis étoiles.
- Sélecteur de taille **XS–5XL** avec **mensurations dynamiques** : au clic sur une taille, le tableau des mensurations (tour de poitrine, taille, hanches, en cm et en pouces) se met à jour pour cette taille, comme dans le HTML.
- Sélecteur de couleur.
- **Lots** : 1 pièce 39,99 $ ; **lot de 2 pièces 69,99 $ mis en avant** (badge type « BEST SELLER »), comme dans le HTML.
- Boîte code promo copiable **WELCOME10** au-dessus des lots (−10 %).
- Garantie **60 jours, échange gratuit**, affichée près du bouton d'achat ; icônes de paiement sous le bouton.
- Bouton d'ajout au panier bien visible, prix rappelé.
- Sections de la fiche Astra dans le même ordre (bénéfices, détails/composition, guide des tailles, livraison et retours, FAQ, avis).
- Langue de la boutique : **anglais (US)**, devise **USD**.

## Pied de page : IDENTIQUE à celui de Skyvant (exigence ferme de Wilco)

Le pied de page de la boutique Shopify doit être **identique, dans sa structure et son enchaînement de blocs, à celui du site Skyvant (skyvant.fr)** — c'est le modèle de pied de page standard de TOUTES les boutiques de Wilco (modèle Skyvant / Cute Beauty). Ne crée pas un pied de page « inspiration Shopify » ni celui du thème Horizon : recopie le modèle Skyvant, bloc par bloc, dans cet ordre :

1. **Bloc marque** : logo CurveSonnet + phrase de positionnement de la marque + **badges de confiance** (paiement sécurisé, garantie 60 jours, échanges gratuits).
2. **Colonnes de liens** : navigation boutique (Accueil, Catalogue/Collection, Guide des tailles, FAQ, Contact) et aide cliente (Livraison, Retours et échanges, Suivi de commande).
3. **Bloc d'appel à l'action** : inscription à la newsletter avec le champ e-mail et le bouton, comme sur Skyvant.
4. **Colonne Légal** : liens vers les 5 pages légales déjà créées en brouillon dans la boutique (Terms of Service, Shipping & Returns, Privacy Policy, Cookie Policy, Legal Notice).
5. **Ligne paiement** : « Paiement sécurisé par Stripe » accompagnée des icônes de cartes et moyens de paiement acceptés.
6. **Barre du bas** : ligne « © 2026 CurveSonnet » + la ligne légale de l'entreprise (même formulation que le modèle, adaptée à CurveSonnet).

Seuls le nom de la marque, les liens et la langue (anglais) changent par rapport à Skyvant ; **la structure, l'ordre des blocs et l'esprit visuel restent identiques**. Si un bloc du modèle Skyvant ne peut pas être reproduit tel quel dans Shopify, signale-le dans ton rapport en expliquant l'écart — ne le remplace pas silencieusement par autre chose.

## Produits : compléter l'existant, ne rien recréer

La boutique contient déjà **15 produits en brouillon** (vendor CurveSonnet). Ne crée AUCUN doublon. Travail à faire sur chacun :
1. **Rattacher chaque produit à la collection « CurveSonnet »** (elle existe déjà ; seuls 2 produits y sont pour l'instant).
2. **Attacher les photos** depuis le dossier **`fournisseur-nanbin/`** de la branche main du dépôt (photos produit et photos portées des modèles MT000459, MT000460, MT000494 ; le fichier `mapping.csv` du même dossier donne la correspondance fichier → modèle/couleur/angle). Pour les 10 autres modèles, utilise les photos du catalogue fournisseur déjà présentes dans le dépôt quand elles existent ; sinon, laisse la fiche sans photo et signale-le dans ton rapport (n'invente aucune image).
3. **Prix** : 39,99 $ et prix barré 54,99 $ sur tous les modèles de bodies, variantes comprises. Les 10 fiches créées aujourd'hui sont à 0,00 $ : corrige-les. (Les prix d'achat fournisseur ne sont pas encore connus : ne touche pas aux prix de vente.)
4. **Variantes** : couleurs et tailles selon les photos/fiches du dépôt ; pour les 3 modèles Nanbin : tailles fournisseur S, M, L, XL, 2XL, 3XL et leurs couleurs (MT000459 : Black, Cocoa, Jasper, Khaki ; MT000460 : + Red ; MT000494 : Black, Cocoa, Khaki).
5. **Descriptions** : reprends les argumentaires déjà rédigés dans **`fournisseur-nanbin/argumentaires-produits.md`** (branche main) pour les 3 modèles Nanbin ; pour les autres, reprends les textes des fiches Astra quand ils existent. Aucun avis inventé, aucune certification inventée, **jamais le nom d'un fournisseur** (ni Nanbin, ni SKIMS, ni aucun autre) dans un texte ou un nom de fichier visible par les clientes.
6. **Composition** quand elle est connue : MT000459 = 77 % polyamide / 23 % élasthanne. Pour les autres modèles, ne mets que ce qui est écrit dans les fichiers du dépôt.

## Réglages de la boutique à appliquer

- Nom de la boutique : « Ma boutique » → **CurveSonnet**.
- Devise : EUR → **USD**.
- Les **5 pages légales existent déjà** en brouillon (Terms, Shipping & Returns, Privacy, Cookie, Legal Notice) : ne les recrée pas ; vérifie seulement qu'elles sont bien reliées au pied de page.
- Crée le code promo **WELCOME10** (−10 %, actif, sans date de fin) s'il n'existe pas.

## Interdictions

- **Ne rien publier** : tous les produits restent en **BROUILLON**, le thème modifié reste en **aperçu/non publié**. Wilco validera avant toute mise en ligne.
- Ne supprime aucun produit, aucune page, aucune collection existante.
- Ne change ni les prix de vente (39,99/54,99, lot 69,99) ni la garantie 60 jours.

## Livrable et rapport

À la fin, écris ton rapport dans le dépôt : **`prompts/rapport-shopify-page-produit.md`** (branche main), avec :
- le nom du template Liquid créé et la liste des sections reproduites (en cochant celles qui sont fidèles au HTML et celles qui diffèrent, avec la raison) ;
- pour chacun des 15 produits : photos attachées (nombre), prix vérifiés, variantes, rattachement à la collection — fait ou pas fait, et pourquoi ;
- les réglages appliqués (nom, devise, code promo) ;
- la liste précise de ce qui manque encore (photos absentes, textes absents) ;
- 3 captures d'écran décrites (accueil, fiche produit mobile, fiche produit bureau) ou, à défaut, l'URL d'aperçu du thème pour que Wilco voie le résultat.

Phrase de lancement pour Wilco : « Lis le fichier prompts/prompt-chatgpt-shopify-page-produit-identique.md du dépôt boutique-chemise (branche main) et exécute-le en entier. »
