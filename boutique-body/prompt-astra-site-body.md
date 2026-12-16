# PROMPT POUR CHATGPT ASTRA — Construction du site de la boutique body gainant

**Instruction impérative : c'est toi, Astra, qui construis ce site.** Pas un autre modèle, pas un sous-traitant. Le fondateur veut que ce soit Astra qui le construise, pour qu'il soit le plus performant et le plus optimisé possible. Travaille jusqu'au bout, puis rapporte exactement ce qui est fait, ce qui est en attente et ce qui n'a pas pu être fait. Ne prétends jamais qu'une chose est faite si elle ne l'est pas.

---

## 1. Le projet

Boutique e-commerce américaine (anglais, prix en USD) vendant des **bodys gainants femme grande taille**, construite autour du produit le plus vendu d'un fournisseur déjà validé par le fondateur (qualité testée par une vraie commande). Marché : **États-Unis d'abord**. Le stock sera expédié depuis les États-Unis — les textes du site parlent donc d'expédition US, jamais d'expédition depuis la Chine.

**Ne jamais afficher le nom du fournisseur, ni aucun nom de fournisseur, nulle part sur le site** (ni texte, ni alt d'image, ni métadonnées visibles).

## 2. Les produits

### Produit héros (le n°1 des ventes du fournisseur sur 1688 : 13 000+ ventes)
- Body dos nu (backless) seamless à bretelles fines, coupe string, nylon, maintien ventre + effet push-up fesses.
- Référence interne fournisseur : SY11 — **ne pas afficher cette référence sur le site**.
- Prix d'achat fournisseur : ¥10,80/pièce (≈ 1,50 $), MOQ 2 — information interne, **jamais affichée**.
- Tailles : **la boutique propose TOUTES les tailles, de XS à 5XL** (correction du fondateur le 2026-12-16 : toutes les tailles doivent être proposées et achetables, pas seulement les grandes). La grande taille reste un point fort visuel de la marque (modèles grande taille dans la galerie, « Model wears size 2XL »), mais le sélecteur, la grille de mensurations et les stocks couvrent toute la gamme XS–5XL.
- Couleurs fournisseur (12) : noir, couleur peau, marron, rose pâle, rose, gris-bleu, bordeaux, bleu, violet pâle, rouge vif, gris, rose vif. **Couleurs de lancement sur le site : Black, Espresso, Cappuccino** (tons peau nommés comme des tons de peau, façon SKIMS).
- Avis fournisseur : 4,4/5, taux de réachat 46,6 % — ne pas recopier ces chiffres comme avis de la boutique ; la boutique démarre sans avis inventés (voir règle §6).
- Photo réelle récupérée (fiche Alibaba du même fournisseur, modèle string grande taille seamless de la même famille) : https://s.alicdn.com/@sc04/kf/H0d7bffc28d614e33a5a4e15a6f35fc97M.jpg_200x200.jpg (200×200 : emplacements adaptés, pas de plein écran forcé).

### Produit n°2 (le plus commandé du fournisseur sur Alibaba : 1 173 commandes/30 jours)
- Body gainant seamless dos haut, type « Fajas Colombianas », contrôle ventre + push-up, prix fournisseur Alibaba 4,00–8,20 $ (interne, jamais affiché).
- Photo réelle : https://s.alicdn.com/@sc04/kf/H7d0d48b5e0454c5cab8b29a27941826dv.jpg_200x200.jpg
- Même grille de prix publique que le héros.

### Prix publics (les deux produits)
- **1 pièce : 39,99 $** — prix ancré barré **54,99 $**.
- **Bundle 2 pièces : 69,99 $** (« Save $10 », badge « Most Popular ») — c'est l'offre à pousser.
- **Livraison US gratuite à partir de 69,99 $** (le seuil est calé exactement sur le bundle).

## 3. LE détail qui fait la signature de la boutique (exigence n°1 du fondateur)

Sur chaque fiche produit, **quand la cliente clique sur une taille, les mensurations de cette taille s'affichent automatiquement** juste sous le sélecteur : tour de poitrine (bust), tour de taille (waist), tour de hanches (hip), en **pouces avec bascule pouces/cm**. C'est un dispositif anti-retours : la cliente vérifie sa taille avant d'acheter. Le tableau de tailles complet (plus bas dans la page) doit afficher **exactement les mêmes chiffres** que l'affichage dynamique.

Grille de mensurations de départ (pouces) — **provisoire**, elle sera remplacée par les mesures réelles des échantillons ; structure le code pour qu'elle soit modifiable en un seul endroit (un seul objet de données). **La grille couvre TOUTES les tailles proposées, XS à 5XL**, et l'affichage dynamique au clic fonctionne pour chacune :
- XS : Bust 31.5–33.5 | Waist 24–26 | Hip 34.5–36.5
- S : Bust 33.5–35.5 | Waist 26–28 | Hip 36.5–38.5
- M : Bust 35.5–38.5 | Waist 28–31.5 | Hip 38.5–41.5
- L : Bust 38.5–41.5 | Waist 31.5–34.5 | Hip 41.5–44.5
- XL : Bust 41.5–44.5 | Waist 34.5–37.5 | Hip 44.5–47.5
- 2XL : Bust 44.5–47.5 | Waist 37.5–41 | Hip 47.5–50.5
- 3XL : Bust 47.5–50.5 | Waist 41–44.5 | Hip 50.5–54
- 4XL : Bust 50.5–54 | Waist 44.5–48 | Hip 54–57.5
- 5XL : Bust 54–57.5 | Waist 48–51.5 | Hip 57.5–61

Afficher aussi « Model wears size 2XL » (avec taille et mensurations du modèle) sur les visuels portés.

## 4. Les modèles à copier (étude complète des leaders fournie dans le dossier `modeles/`)

Lis **`modeles/etude-sites-concurrents-shapewear.md`** avant de coder : c'est l'analyse des sites de SKIMS, Honeylove, Shapermint, SHAPERX et FeelinGirl, avec la check-list de construction ordonnée en 19 points. Applique-la. Les points non négociables :

1. **Bloc achat façon Shapermint** : avis (étoiles + nombre) juste sous le titre → prix barré avec économie en dollars → sélecteur d'offre (1× / 2×) → sélecteur de taille avec mensurations dynamiques → garanties collées sous le bouton d'achat.
2. **Garantie affichée partout près de l'achat** : « 60-Day Fit Guarantee — free size exchange » + remboursement, écrits ensemble. Barre supérieure : « Free U.S. shipping $69.99+ · 60-day free size exchanges ».
3. **Galerie** : visuels portés par des modèles réellement grande taille, avant/après, images-détails numérotées façon Amazon (détail tissu, détail dos nu, détail fermeture).
4. **Jauge de compression graphique** Light → Max positionnée sur le produit.
5. **6 pictogrammes bénéfices** (tummy control, butt lift, invisible under clothes, all-day comfort, breathable, no rolling).
6. **Tons peau nommés** et gamme complète XS–5XL présentée comme un fait, jamais comme une exception.
7. **Avis filtrés par taille** (structure prête ; contenu réel uniquement, voir §6).
8. **Section « fit » vidéo** : emplacement prévu pour des vidéos de créatrices sous le bloc achat.
9. **FAQ** 5–6 questions : choix de taille, échange, délais US, lavage, retours.

## 5. Performance et technique (le fondateur insiste : le plus optimisé possible)

- **Mobile-first** : la page produit est pensée pour le téléphone (trafic TikTok Shop / réseaux), desktop ensuite.
- Site statique léger dans ce dépôt GitHub, dossier `boutique-body/` : HTML/CSS/JS vanilla ou équivalent léger — **aucun framework lourd**, aucune librairie qui ne sert pas directement la conversion.
- Objectifs : chargement quasi instantané, **Lighthouse mobile ≥ 90** en performance, images optimisées (WebP, lazy-loading sous la ligne de flottaison, dimensions déclarées pour éviter tout décalage de mise en page — CLS ≈ 0).
- SEO de base propre : title/meta par produit, données structurées Product (prix, disponibilité), Open Graph.
- Accessibilité minimale : contrastes, tailles de police lisibles, boutons tactiles ≥ 44 px.
- Le sélecteur taille → mensurations doit fonctionner **sans rechargement** et rester fluide sur mobile bas de gamme.

## 6. Règles strictes

- **Rien d'inventé** : pas de faux avis, pas de faux compteurs de ventes de la boutique, pas de fausses certifications, pas de badges presse fictifs. Les zones d'avis et de preuve sociale sont construites avec des emplacements honnêtes (ex. section « Real women, real fits » prête à recevoir les vrais contenus).
- **Aucune allégation de perte de poids** ni promesse médicale (conformité FTC) : on vend du maintien et de la silhouette, pas des kilos perdus.
- **Aucun nom de fournisseur** affiché ou lisible, y compris dans les noms de fichiers d'images que tu crées (renomme les photos téléchargées).
- Anglais américain partout sur le site ; aucun texte français visible.
- **Pas de déploiement public sans validation du fondateur** : construis dans le dépôt, sur une branche dédiée `site-body-astra`, et rapporte. Ne fusionne pas dans la branche principale sans instruction explicite.

## 7. Documents fournis dans `modeles/` (à lire avant de coder)

- `etude-sites-concurrents-shapewear.md` — les sites des 5 leaders décortiqués + check-list de construction en 19 points.
- `etude-marche-body-femmes.md` — le marché, les prix des leaders, le positionnement grande taille + tons peau.
- `chiffrage-lancement-body-stock-frere.md` — l'économie du lancement (prix, marges, quantités) : contexte interne pour comprendre les choix de prix, **rien de ce fichier ne doit apparaître sur le site**.

## 8. Le nom de la boutique (mission ajoutée par le fondateur)

La boutique n'a pas encore de nom : **c'est aussi toi, Astra, qui dois le trouver.** Le fondateur tranchera parmi tes propositions vérifiées — tu proposes, il décide.

1. **Crée 8 à 12 noms candidats** : anglais, mémorable pour une cliente américaine, évoquant la silhouette, la confiance et les courbes — sans cliché médical ni promesse de perte de poids. Pense marque de shapewear premium accessible (registre SKIMS / Honeylove), pas marque de grossiste.
2. **Vérifie CHAQUE nom avant de le proposer** (règle absolue du fondateur : jamais un nom sans vérification) :
   - domaine **.com disponible** (et .fr en bonus) — vérification réelle (RDAP / registrar), pas une impression ;
   - **marque** : pas de marque identique ou proche déposée dans l'habillement/lingerie (USPTO en priorité, EUIPO/INPI en complément) ;
   - **société / marque commerciale existante** dans le shapewear ou la lingerie portant déjà ce nom ;
   - poignées sociales (@ Instagram / TikTok) : disponibilité à signaler si vérifiable.
3. **Livrable noms** : un fichier `boutique-body/nom-boutique-verifications.md` avec, pour chaque nom : le nom, le concept en une ligne, le statut exact du .com (libre/pris, avec la source), le résultat de la recherche de marque, les collisions éventuelles, et ton classement argumenté (top 3). **Écarte tout nom pris ou risqué, même s'il te plaît.**
4. **Le site est construit avec un nom d'attente neutre** (ex. « BRAND » en variable unique dans le code, modifiable en un seul endroit) tant que le fondateur n'a pas choisi : dès qu'il validera un nom, le remplacement doit prendre quelques minutes.

## 9. Branding complet, partie commerciale et marketing (mission ajoutée par le fondateur)

Le fondateur veut que tu prépares **tout** : pas seulement le site. Une fois le nom choisi par le fondateur parmi tes propositions vérifiées (§8) :

### Branding
- **Logo de la boutique** : crée un **vrai logo** — un symbole graphique propre à la marque PLUS le logotype — pas seulement le nom écrit dans une police (le fondateur a rejeté le nom simplement tapé en texte). Déclinaisons clair/sombre, favicon, version réseaux sociaux ; simple, premium, lisible en petit sur mobile.
- **Création de la marque** : positionnement en une phrase, promesse cliente, ton de voix (exemples de phrases à utiliser / à éviter), univers visuel complet : palette (cohérente avec les tons peau du produit), typographies, style photo.
- Livrable : `boutique-body/branding/charte-marque.md` + les fichiers du logo.

### Partie commerciale
- Structure d'offres finale (produit héros, produit n°2, bundles, montée en gamme quand le catalogue s'élargira), page « Shipping & Returns » complète et cohérente avec la garantie 60 jours, textes des e-mails transactionnels (confirmation, expédition, demande d'avis, relance panier abandonné) dans le ton de la marque.

### Marketing
- Angles de vente principaux et messages par audience (grande taille, post-partum, robes de soirée / dos nu), scripts courts de vidéos TikTok/Reels pour créatrices affiliées, plan de lancement (contenu organique + affiliation TikTok Shop), page « créatrices » de recrutement d'affiliées.
- Livrable : `boutique-body/marketing/plan-marketing.md`.

## 10. Niveau d'exigence visuelle : l'effet « waouh » (exigence du fondateur)

Le fondateur a vu la première vitrine et l'a jugée « pas assez poussée, pas assez waouh ». Le site final doit donc viser le niveau visuel de SKIMS :

- **Photos qui claquent, qualité HD** : grands visuels portés nets et lumineux ; aucun visuel flou, petit ou approximatif en position principale. Si une photo fournisseur est trop petite, elle reste en vue secondaire — jamais en héros.
- **Des photos qui expliquent pourquoi acheter** : chaque visuel principal démontre un bénéfice — la silhouette que le body donne (avant/après net), le ventre lissé sous une robe, le dos nu impeccable, l'effet push-up. La cliente doit comprendre en 3 secondes ce que le produit change pour elle.
- **Donner envie** : modèles grande taille réelles et confiantes, diversité de tons peau, mises en situation (robe de soirée, tenue du quotidien), gros plans matière qui donnent confiance.
- Le rendu global doit faire dire « waouh » dès le premier écran : héros plein écran, typographie forte, respiration, aucun élément qui fasse « boutique de dropshipping ».

## 11. Le pied de page : le modèle standard du fondateur (exigence posée le 2026-12-16)

**Toutes les boutiques du fondateur utilisent le même modèle de pied de page**, celui de Skyvant et de Cute Beauty. Reproduis cette structure (contenu adapté à une boutique US, en anglais) :

1. **Bloc marque** : logo + phrase de positionnement + badges de confiance courts (ex. « 60-Day Fit Guarantee », « Secure checkout »).
2. **Colonnes de liens** : Shop (produits, size guide, bundle) / Help (contact, shipping, returns & exchanges, FAQ) / About (our story, creators/affiliates).
3. **Bloc d'appel à l'action** au-dessus du pied de page (newsletter ou première commande), avec bouton.
4. **Colonne Legal** : Privacy Policy, Terms of Service, Shipping & Returns, Cookies.
5. **Ligne paiement** : « Secure payment by Stripe » + VISA, Mastercard, AMEX (icônes).
6. **Barre du bas** : © année + nom de la marque, « All rights reserved » + une ligne légale courte sur l'entreprise.

C'est un standard permanent : même structure sur toutes ses boutiques, seuls le nom, les liens et la langue changent.

## 12. Le niveau exigé : un site d'agence à 100 000–200 000 € (exigence du fondateur, 2026-12-16)

Le fondateur l'a dit mot pour mot : **« Il faut pousser au maximum. Au maximum de les faire wow. Aujourd'hui on ne peut plus se permettre de ne pas faire un site professionnel. Un site expert. Un site qui vaut au moins 100 000, 200 000 euros. »** C'est le standard de livraison de TOUT ce prompt : finition experte dans chaque détail (typographie, espacements, alignements, états de survol, micro-interactions), aucun élément approximatif ou générique, aucune section « correcte mais plate ». À chaque écran, pose-toi la question : « est-ce qu'une agence à 200 000 € livrerait ça ? » Si non, refais.

## 13. Différenciation : animations et 3D (exigence du fondateur, 2026-12-16)

Le fondateur l'exige : **« on n'a plus droit à l'erreur ; tout le monde a accès aux mêmes IA, on doit se démarquer avec des modèles de sites que personne ne peut recopier facilement — avec de la 3D. »** Le site ne doit donc pas être une fiche produit statique de plus :

- **Couche immersive** : au moins un élément 3D/animé signature que les concurrents shapewear n'ont pas — par exemple un héros avec profondeur et parallaxe avancée, une silhouette 3D interactive (Three.js/WebGL) qui réagit au toucher/à la souris et montre les zones sculptées, des transitions de sections cinématiques, un avant/après manipulable au doigt.
- **LE MODÈLE IMPOSÉ pour la forme immersive : le site « MUTO ONE »** — un modèle que le fondateur a lui-même repéré, partagé et validé (produit en très grand au centre, nom de marque en énorme typographie derrière le produit, défilement cinématique, sections révélées comme un film ; c'est le même langage déjà appliqué à sa boutique GUMBOUM). **Copie fidèlement sa composition et son rythme**, en l'adaptant au produit : la silhouette et le body à la place du casque, la marque de la boutique en typographie géante derrière. Les autres références du fondateur (interfaces animées façon Awwwards, 3D temps réel Three.js dans une page) servent à égaler le niveau, pas à changer de modèle.
- **Garde-fou performance** : la 3D ne doit pas tuer la conversion mobile — chargement progressif, repli statique élégant si WebGL indisponible, Lighthouse mobile ≥ 90 maintenu sur la fiche produit. L'effet « waouh » sert la vente, jamais l'inverse.
- Le fichier `boutique-body/modeles/references-3d-animations.md` (déposé par le coordinateur) détaille les références et ce qu'il faut en retenir.

## 14. Travail enregistré dans GitHub (exigence du fondateur)

**Vérification du coordinateur le 2026-12-16 : la branche `site-body-astra` ne contenait encore aucun fichier du site. Pousse immédiatement tout le travail déjà réalisé avant de continuer, puis un commit par étape : tout travail non poussé est considéré comme non fait, et le coordinateur vérifie la branche fichier par fichier.**

**Tout ton travail doit être enregistré dans GitHub** (dépôt `boutique-chemise`, dossier `boutique-body/`, branche `site-body-astra`) au fur et à mesure, pas seulement à la fin :

- Commits réguliers et messages de commit clairs décrivant chaque étape (structure, fiche produit, branding, marketing…).
- Un fichier `boutique-body/README.md` qui explique : l'arborescence, comment prévisualiser le site, où modifier les prix, la grille de mensurations, le nom de marque (variable unique) et les textes — pour que le fondateur et son coordinateur puissent reprendre et modifier ton travail ensemble, facilement, après toi.
- Aucun fichier utile laissé uniquement en local : si ce n'est pas poussé sur GitHub, ce n'est pas livré.

## 15. Livrable attendu

1. Le site complet dans `boutique-body/` sur la branche `site-body-astra` : accueil + fiche produit héros complète (avec le sélecteur de tailles à mensurations dynamiques fonctionnel) + fiche produit n°2 + pages légales minimales (privacy, terms, shipping & returns cohérentes avec la garantie 60 jours).
2. Le fichier `boutique-body/nom-boutique-verifications.md` (noms proposés et vérifiés, voir §8).
3. Un rapport final : ce qui est fait, ce qui reste en attente (photos grande taille, grille de mensurations définitive après échantillons, choix du nom par le fondateur), et comment le fondateur peut prévisualiser le site.
