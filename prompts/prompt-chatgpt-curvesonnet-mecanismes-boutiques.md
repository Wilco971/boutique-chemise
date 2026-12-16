# Prompt ChatGPT — CurveSonnet : appliquer à la fiche produit les mécanismes des boutiques qui vendent

Mission suite aux prompts `prompts/prompt-chatgpt-shopify-page-produit-identique.md` et `prompts/prompt-chatgpt-shopify-finitions.md`. Même boutique (hi1t15-ma.myshopify.com), mêmes règles : **aucune publication, aucune suppression, tout reste en brouillon et le thème « CurveSonnet — Prévisualisation » en prévisualisation. La boutique reste protégée par mot de passe.** Wilco validera avant toute mise en ligne.

## D'où viennent ces changements (à lire AVANT de coder)

Le 16 décembre 2026, une étude terrain a visité les vraies boutiques citées dans les posts X de référence et relevé leurs prix et mécanismes réels. Lis ces fichiers du dépôt avant de commencer :

- `modeles/etudes-boutiques-2026-12-16/synthesis.md` — la synthèse : les 8 mécanismes qui reviennent partout et la liste d'application CurveSonnet.
- `modeles/etudes-boutiques-2026-12-16/facelove.md` — section 7 « Ce qui les rend rentables » (formule réutilisable) et section 6 (le funnel raconté par Dave Diederen, dont le panier sans détail des économies, qualifié d'« énorme déblocage » manqué).
- `modeles/etudes-boutiques-2026-12-16/comfort.md` — Comfrt (comfrt.com) : bundles nommés −20 % sur chaque fiche, seuils placés au-dessus du produit d'appel, précommande encadrée.
- `modeles/etudes-boutiques-2026-12-16/supplements-jonasstaben.md` — les 10 marques de compléments : sélecteur de lot à 3 paliers, palier rentable présélectionné « Most Popular », prix par unité affichés, garantie près du bouton.

Modèles de la bibliothèque à recopier pour la FORME (comme toujours : modèle d'abord, on ne part pas d'une page générique) :

- La base reste la page produit du site de la branche **`site-body-astra`** (le HTML Astra déjà reporté dans le thème) : tu pars d'elle, tu ne la remplaces pas.
- `modeles/pdp-scaling-ajay-2/` — prix par pièce affiché dans la carte du lot, garantie formulée dans/sous le bouton d'achat, UGC sous le bloc d'achat, guide des tailles dans le bloc d'achat.
- `modeles/pdp-sternify-canceylan/` — order bumps, coupon copiable, urgence chiffrée (uniquement si elle est réelle, voir interdictions).
- `modeles/landers-supplements-jonasstaben/` — la structure du sélecteur de lot des marques qui scalent (Buy 2 Get 1 Free présélectionné « Most Popular », « Best Value »).

## Changements concrets à appliquer à la fiche produit (template commun du thème de prévisualisation)

### 1. Les deux premiers écrans
- Première image : le bénéfice principal et l'offre doivent être lisibles dès la première image de la galerie (texte intégré à l'image ou bandeau au-dessus, sans dénaturer les photos existantes).
- **Prix directement sous le titre** : 39,99 $ barré 54,99 $, visible sans scroll, avant tout bloc de texte.
- Le **sélecteur de lot** (point 2) et le **guide des tailles** cliquable (mensurations dynamiques XS–5XL, déjà dans le modèle Astra) vivent dans le bloc d'achat, dans le deuxième écran au plus tard.
- Note étoiles : **uniquement si le produit a de vrais avis dans Shopify**. Sinon, n'affiche rien (aucune étoile vide, aucun compteur).

### 2. L'offre : sélecteur de lot à paliers, RÉEL au panier
- Palier 1 : 1 pièce — 39,99 $.
- Palier 2 : **2 pièces — 69,99 $, PRÉSÉLECTIONNÉ, badge « Most Popular », prix par pièce affiché : 34,99 $/body.** C'est le mécanisme central relevé partout (le client paie le lot, le prix par pièce baisse).
- Palier 3 : seulement si tu peux le rendre lui aussi réel au panier avec un prix par pièce cohérent et le signaler dans ton rapport ; sinon, deux paliers propres valent mieux qu'un troisième fictif.
- **Le lot doit être réel au panier** (application officielle Shopify Bundles ou remise automatique équivalente) : ajoute 2 exemplaires du même modèle au panier d'aperçu et prouve que le total est bien 69,99 $ (capture). L'affichage sur la fiche doit correspondre au centime près à ce que le panier calcule. Si le mécanisme choisi entre en conflit avec le code WELCOME10 déjà créé (−10 %, tous clients, 1 fois/client), documente le comportement exact au panier plutôt que de le masquer.
- Ne crée aucun doublon de WELCOME10.

### 3. Réassurance autour du bouton d'achat (le mouvement Facelove)
Juste au-dessus et juste au-dessous du bouton d'achat, un bloc de réassurance court et factuel :
- « 60-Day Fit Guarantee — free size exchange or refund » **dans ou immédiatement sous le bouton** (formulation du pack Ajay n°2).
- Paiement sécurisé par Stripe + icônes de cartes (comme le pied de page).
- Livraison : n'écris que des délais **réels et déjà établis** dans le site Astra ou les réglages de la boutique ; si aucun délai n'est établi, mets la mention générique déjà présente sur le site et signale le point comme bloquant dans ton rapport — **n'invente aucun délai**.
- Aucun argumentaire produit long au-dessus du bouton : la réassurance d'abord, les arguments ensuite (ordre relevé sur la nouvelle PDP Facelove).

### 4. Sous le bloc d'achat
- Section **UGC** : photos réelles des produits portés (uniquement les photos déjà présentes dans la boutique ou dans `fournisseur-nanbin/` du dépôt) sous le bloc d'achat. Aucune photo générée présentée comme une cliente.
- Section comparatif « us vs them » **strictement factuelle** (coupe, matière documentée, échange 60 jours) — aucune allégation sur des concurrents nommés.
- **FAQ accordéons** traitant les objections une par une : choix de taille (renvoi au guide), échange sous garantie 60 jours, composition (**uniquement** là où elle est documentée : 77 % polyamide / 23 % élasthanne pour les 3 modèles Nanbin MT000459, MT000460, MT000494), entretien. Pour les produits sans composition documentée, la question matière ne doit pas apparaître.

### 5. Cross-sells
- Bloc « Complete the set » / « You may also like » sous la FAQ : les autres modèles **réels** de la collection CurveSonnet de la boutique, avec leurs prix réels.
- Cross-sell par témoignage **uniquement** si un avis réel existe pour le produit lié ; sinon cross-sell produit simple, sans preuve sociale ajoutée.

### 6. Panier : le détail des économies (le « déblocage » de Dave Diederen)
Dans le tiroir panier / la page panier du thème de prévisualisation, affiche le calcul complet : valeur totale barrée (aux prix 54,99 $) → remises appliquées (lot, code) → **total payé** → **économie totale en dollars**. Le client doit revoir au panier le calcul que la fiche lui a promis.

## Interdictions absolues
- **Aucun avis, aucune note, aucun nombre d'avis, aucune certification inventés.** Si la boutique n'a pas d'avis réel pour un produit, la fiche n'affiche aucune preuve sociale chiffrée.
- **Jamais le nom d'un fournisseur** (ni Nanbin, ni aucun autre) dans un texte, un nom de fichier visible ou une légende.
- **Aucun faux compte à rebours, aucune fausse rareté** (« plus que 3 en stock » alors que les stocks sont à 0). Urgence uniquement si elle est datée et réelle ; sinon, pas d'urgence du tout.
- **Ne change aucun prix** : 39,99 $ / 54,99 $ et lot 2× 69,99 $ sont fixés. Stocks à 0 inchangés.
- Aucune activation de paiement, aucun DNS, aucune publication, aucun retrait du mot de passe de la vitrine.
- Pied de page : ne le refais pas ; il suit le modèle standard Skyvant déjà en place. Vérifie seulement qu'il n'a pas été cassé par tes changements.

## Rapport de vérification (obligatoire)
Écris `prompts/rapport-mecanismes-boutiques.md` (branche main) avec :
1. Pour chaque point 1 à 6 ci-dessus : **fait / écart / bloqué**, et pourquoi.
2. Les **captures** : fiche produit (premier et deuxième écran), sélecteur de lot avec le palier 2 présélectionné, **panier de test avec 2 pièces du même modèle affichant 69,99 $**, panier montrant le détail des économies.
3. Le mécanisme technique exact du lot (application ou remise, réglages) et son comportement combiné avec WELCOME10.
4. La liste finale, point par point, de ce qui bloque encore la vente (photos manquantes sur 12 fiches, délais de livraison à établir, domaine curvesonnet.com en activation chez IONOS, entité commerciale et paiements à valider par Wilco, stocks à 0).
