# Étude terrain — Facelove Cosmetics

Date d'étude : 2026-12-16 (lecture texte via browser.open / browser.search, sources publiques gratuites, aucun compte, aucun achat).
Source déclenchante : post X de @DaveDiederen (https://x.com/davediederen/status/2132581397239840832, lu via https://api.fxtwitter.com/davediederen/status/2132581397239840832 — jamais l'app X) + vidéo breakdown complète du même auteur (post https://x.com/davediederen/status/2131433836340731962, transcription dans `sources/`).

**Boutique réelle : https://facelove-cosmetics.com** — Shopify, USD, marché US d'abord. Positionnement : maquillage « pro-age » pour femmes 45+ / peaux matures. Entité légale vue sur la page des conditions : Facelove Cosmetics LLC, 30 N Gould St, Ste R, Sheridan, WY 82801, USA ; support : support@facelove-cosmetics.com. Un second domaine, tryfacelove.com, est cité par une source tierce (vidéo YouTube de revue) — **non vérifié** directement.

---

## 1. URLs exactes visitées (lecture texte)

Post / sources :
- https://api.fxtwitter.com/davediederen/status/2132581397239840832 (texte du post du 2026-12-14)
- Vidéo : https://video.twimg.com/amplify_video/2131386646683648000/vid/avc1/3840x2160/v2wmHRB4dYbZSiB_.mp4?tag=29 (téléchargée, voir `sources/`)

Boutique :
- Accueil : https://facelove-cosmetics.com/?syclid=041ec7b1-7d23-43ff-a71a-1568129a5fe6 (crawl du 2026-12-13)
- Collection lots : https://facelove-cosmetics.com/collections/bundles
- Collection fêtes : https://facelove-cosmetics.com/collections/holiday-collection
- PDP principale (stick, version « main ») : https://facelove-cosmetics.com/products/changing-foundation-stick-main?tw_adid=120254631265230432&tw_source=ig
- PDP stick « regular PDP » : https://facelove-cosmetics.com/products/regular-pdp-foundation-stick
- PDP stick Black Friday (ancienne version direct-response) : https://facelove-cosmetics.com/products/changing-foundation-stick-black-friday-sale-copy?gad_campaignid=24430118060&gad_source=2&tw_adid=832586883964&tw_campaign=24430118060&tw_kwdid&tw_source=google
- PDP fond de teint liquide : https://facelove-cosmetics.com/collections/face/products/color-changing-foundation-main?tw_adid=120254415306450432&tw_source=fb
- PDP mascara : https://facelove-cosmetics.com/products/everlove-mascara-regular-pdp?variant=56709043388758
- Produit « Shipping Insurance / Premium Shipping Protection » : https://facelove-cosmetics.com/products/shipping-insurance (via recherche)

Non visitées / non vérifiées : page panier et checkout (impossibles à relever en lecture texte sans ajout au panier — **non vérifié**), page post-achat (order bump / upsell post-purchase — **non vérifié** en direct, seul indice : un produit « color-changing-foundation-upsell » à 30,00 $ existe dans le catalogue).

Limite méthode : l'extraction texte des PDP ne restitue pas fidèlement le buy-box (sélecteurs de quantité/lots, libellé exact du bouton, ordre visuel pixel par pixel). Tout ce qui concerne ces éléments est marqué « non vérifié » quand il n'a pas pu être lu.

---

## 2. Faits relevés sur la boutique réelle

### 2.1 Accueil
- Bandeau : « The Christmas Collection · Limited edition ».
- Hero : « Give a little Facelove this Christmas. Our best sellers, now in limited-edition red. Made for mature skin and lashes ».
- Preuve sociale dès le hero : « Excellent 4.8 · 7,295+ reviews », « Loved by 1M+ customers », « 4.8 out of 5 stars From 7,295+ reviews », « Trusted by leading dermatologists ».
- Positionnement répété : « Made for mature skin — Formulas made for women 45+ », « Makeup that loves your face back », « Loved, not corrected ».
- Sections : Shop by category, Christmas Collection (« Only until it's gone »), « Real women, real results », valeurs de marque, avantages compte membre (suivi de commande, accès prioritaire aux lancements/éditions limitées, teintes favorites sauvegardées, checkout plus rapide), capture e-mail (« A little more Facelove in your inbox »).

### 2.2 Produits et PRIX EXACTS vus
| Produit | Prix vu | Prix barré | Badge |
|---|---|---|---|
| Changing Foundation Stick (main / regular PDP) | **39,00 $** | 59,00 $ | BESTSELLER |
| Color Changing Foundation (liquide, 30 ml) | **40,00 $** | (60,00 $ sur la version « Black Friday Deal ») | — |
| Everlove Mascara – For Mature Lashes | **29,00 $** | 60,00 $ (mention « 60% OFF » sur certaines variantes de page) | BESTSELLER |
| Facelove Premium Shipping Protection | **4,95 $** | — | — |
| Premium Insured Shipping (upgrade proposé sur PDP) | **2,99 $** | — | — |
| Color Changing Foundation – version « upsell » | **30,00 $** | 40,00 $ | — |

Collections (prix vus le 2026-12-16) :
- Bundle & Save : The 'Ready In Five' Set **59,00 $** ~~147,00 $~~ (−60 %) ; Autumn Edit Bundle **61,50 $** ~~153,75 $~~ (−60 %) ; The Glow Edit Bundle **112,00 $** ~~140,00 $~~ ; Loved All Season **139,00 $** ~~178,00 $~~ ; Back to Basics Bundle **75,00 $** ~~100,00 $~~ ; Daily Routine Trio **55,00 $** ~~79,00 $~~ ; Minimal Elegance Set **56,00 $** ~~70,00 $~~ ; Long Lash Duo **44,00 $** ~~55,00 $~~ ; Flawless Glow Duo **52,00 $** ~~65,00 $~~ ; Eye Define Set **35,00 $** ~~43,00 $~~ ; Color Changing Foundation Duo **45,00 $** ~~50,00 $~~ ; Eyelash & Eyebrow Serum Duo **44,00 $** ~~55,00 $~~ ; Shine & Define Trio **45,00 $** ~~57,00 $~~ ; Facelove Cleaning Set **30,00 $** ~~38,00 $~~.
- Holiday Collection : Color Changing Foundation Christmas Edition **39,00 $** ~~59,00 $~~ ; Everlove Mascara Christmas Edition **29,00 $** ~~60,00 $~~ ; The Mistletoe Duo **54,00 $** ~~68,00 $~~ ; The Christmas Glow Edit **99,00 $** ~~128,00 $~~ ; Loved All Season **139,00 $** ~~178,00 $~~.

### 2.3 Structure d'offre
- Prix d'ancrage systématique : prix barré élevé (59–60 $ pour un produit à 29–40 $), badge −% partout en collection.
- **Lots pré-construits** = le principal levier de panier : page « Bundle & Save » dédiée, remises de 10 % à 60 %, sets à 30–139 $.
- **BOGO** sur les PDP promotionnelles (Black Friday / Holiday) : « Buy 1, Get 1 FREE » — chaque unité achetée donne une seconde unité pleine taille gratuite, expédiée ensemble.
- **Abonnement** : « One-time purchase / Subscribe & save » présent sur la PDP stick « regular » et sur la PDP mascara. Le taux de remise de l'abonnement n'a pas pu être lu (**non vérifié**). À l'inverse, les PDP promotionnelles affichent en gros « **This is NOT a subscription.** » — la marque sait que sa cible (45+) craint l'abonnement piégeux et le désamorce explicitement.
- Remises quantité dans le buy-box (paliers 1/2/3+) : **non vérifié** en extraction texte ; indice indirect : l'image « Kaching-Bundles-Shipping » sur la PDP Black Friday et l'app Kaching détectée par ListSignal (voir §5) suggèrent des paliers gérés par une app de bundles.
- Cadeaux : sur la PDP Black Friday : « FREE Mystery Gift », « Free Primer » dans le buy-box.

### 2.4 Réassurance (vue sur les PDP « main / regular »)
- « Free Worldwide Shipping — Every order ships free with international tracking included. »
- « Processing & Delivery » : expédition sous 24–48 h malgré « our sale is very popular right now », livraison 5–7 jours ouvrés.
- « Want It Faster? Upgrade to Premium Insured Shipping for just $2.99 » (traitement prioritaire + protection transit).
- « Easy 30-Day Returns » : retour sous 30 jours après livraison, produits neufs/non utilisés/emballage d'origine (la politique détaillée, citée par des sources tierces, exclut les produits ouverts pour hygiène — tension à noter avec le discours « money-back »).
- Sur d'autres PDP : « 30-day money-back guarantee », « Free shipping on every order », « Cruelty-Free Products » en badges sous le titre (PDP fond de teint liquide).
- Pied de page répété partout : Free Shipping (US), Need help? support@facelove-cosmetics.com, Secure Payment : PayPal, American Express, Apple Pay, Google Pay, Maestro, Mastercard, Visa (+ Shop Pay sur les PDP).

### 2.5 Avant / après le bouton d'achat (PDP stick « main » et « regular »)
D'après l'ordre du texte extrait (ordre visuel exact **non vérifié**) :
- AVANT : titre → **prix directement sous le titre (39,00 $ / ~~59,00 $~~)** → badge BESTSELLER → choix d'édition (Original / Christmas sur le mascara : couleurs) → phrase bénéfice courte (« A flawless shade match in seconds… ») → « One-time purchase / Subscribe & save » (version regular) → « In stock, ready to ship ». **Aucune note étoilée ni nombre d'avis collé au titre** sur ces deux versions.
- APRÈS (dans le corps de page, sous le buy-box) : description longue, mode d'emploi en 4 étapes, accordéons/blocs livraison-retours-assurance premium, **cross-sells à prix affichés (deux produits à 30,00 $ et 25,00 $ sur la PDP stick ; 24,00 $ et 19,00 $ sur la PDP mascara — noms non restitués par l'extraction, non vérifié)**, puis section avis « Thousands of 5-star reviews / Trusted by 1,000,000+ women… » avec témoignages « Verified buyer » chacun suivi d'un lien « Shop now » vers le produit, comparatif, ingrédients détaillés avec références d'études, résultats attendus (1re utilisation / semaine 2 / mois 1+), FAQ très longue, pied de réassurance.
- Note structurée (données produit) : stick 4,72/5 — 4 624 avis ; fond de teint liquide 4,88/5 — 16 avis. Ces notes apparaissent en bas de page dans l'extraction, pas près du titre.

### 2.6 Ancienne PDP promotionnelle (Black Friday) — le contraste
- Témoignage client **au-dessus** du titre, « HOT PRODUCT | LOW STOCK », titre d'offre BOGO, liste d'USP produit (« Matches your exact skin tone in seconds », « Loved by 100,000+ women aged 25–70+ »), « Ships FREE by [date du lendemain] », « This is NOT a subscription », garantie 30 jours en toutes lettres, badges FREE Shipping / FREE Mystery Gift / Free Primer, barre « Holiday Sale – Selling fast / Due to high demand, limited quantities available », FAQ : « This special offer ends tonight at midnight! ».
- C'est la version « heavy direct-response » que le post décrit comme en cours de remplacement.

### 2.7 Barre promo / urgence / rareté
- Accueil : collection « Limited edition », « Only until it's gone ».
- PDP main/regular : urgence douce — « In stock, ready to ship », mention de popularité de la vente dans le bloc livraison. Pas de compte à rebours lu sur ces versions (**non vérifié** visuellement).
- PDP promo : urgence dure — LOW STOCK, « ends tonight at midnight », « Selling fast », date d'expédition gratuite datée au lendemain.

### 2.8 Signaux d'acquisition
- Paramètres d'URL vus en direct : `tw_source=fb`, `tw_source=ig`, `gad_source=2` / campagne Google Ads — les PDP vivent par le trafic payant Meta + Google, avec des **variantes de PDP par canal et par saison** (main, regular-pdp, black-friday, halloween, christmas, secret deal, kopie… des dizaines de slugs quasi identiques).
- Réseaux : Instagram @facelovecosmetics, TikTok @facelovecosmetics (chiffres détaillés au §5, sources tierces).
- Programme UGC repéré via Trybe (source tierce, §5).
- Klaviyo détecté (e-mail marketing) par ListSignal ; capture e-mail + compte membre sur l'accueil.

---

## 3. Ce que dit le post X du 2026-12-14 (Dave Diederen)

Texte intégral lu via fxtwitter : Facelove « teste une version substantiellement différente de sa PDP ». 6 changements cités dans le texte (le post annonce « 9 changements » détaillés dans l'image jointe — le détail des 9 points de l'image n'est pas lisible en texte, **non vérifié**) :
1. Prix introduit directement sous le titre.
2. Preuve sociale proéminente retirée autour du titre.
3. USP produit remplacés par de la réassurance d'achat.
4. Rareté/urgence restructurées.
5. Expérience post-CTA entièrement repensée.
6. Cross-sells basés sur la preuve sociale introduits.
Thèse : passage d'une PDP direct-response lourde à une expérience d'achat plus conventionnelle, « sans sacrifier les mécanismes d'offre ». Dave dit son étonnement sur le retrait des avis/preuve sociale d'achat près du titre.

---

## 4. Comparaison post ↔ boutique réelle

| Annonce du post | Constat sur la boutique (2026-12-16) | Verdict |
|---|---|---|
| Prix directement sous le titre | PDP stick main et regular : titre → 39,00 $ / ~~59,00 $~~ immédiatement dessous. Idem mascara (29,00 $ / ~~60,00 $~~). | **Confirmé** |
| Preuve sociale retirée autour du titre | Aucune étoile/avis près du titre sur main/regular ; la preuve sociale est repoussée plus bas (« Trusted by 1,000,000+ women », témoignages) et reste massive sur l'accueil (4.8 · 7,295+ reviews). L'ancienne PDP promo, elle, ouvrait par un témoignage au-dessus du titre. | **Confirmé** (sur les versions main/regular) |
| USP produit → réassurance d'achat | Versions main/regular : blocs Free Worldwide Shipping, expédition 24–48 h, Premium Insured Shipping 2,99 $, Easy 30-Day Returns juste après le buy-box ; la phrase bénéfice subsiste mais courte. Version promo : USP produit en liste dès le haut. | **Confirmé** (tendance nette entre versions) |
| Rareté/urgence restructurées | Main/regular : urgence douce (stock prêt à partir, popularité). Promo : LOW STOCK, fin à minuit, selling fast. | **Confirmé** (restructuration = adoucissement, pas suppression) |
| Expérience post-CTA repensée | Post-CTA des versions main/regular : long contenu éditorial (ingrédients sourcés par études, timeline de résultats, FAQ exhaustive) très différent de la PDP promo centrée avis + BOGO. Le panier/checkout lui-même : **non vérifié**. | **Partiellement confirmé** |
| Cross-sells basés sur la preuve sociale | Cross-sells présents sous le buy-box (30 $/25 $ ; 24 $/19 $) et témoignages « Verified buyer » avec « Shop now » produit par produit = la preuve sociale vend le produit suivant. Noms exacts des cross-sells : **non vérifié**. | **Confirmé dans le principe** |
| « Sans sacrifier les mécanismes d'offre » | BOGO, bundles −60 %, abonnement, assurance expédition : tout coexiste encore sur le site (pages promo/collections actives). | **Confirmé** |

Point de vigilance : la boutique sert **plusieurs versions de PDP en parallèle** (test A/B et/ou variantes par canal). Il n'existe pas « une » nouvelle PDP unique visible par tous au 2026-12-16.

---

## 5. Signaux tiers (à distinguer des faits boutique — sources publiques, chiffres non audités)

- Gravity/Benchr (lecture oct. 2026) : Shopify (plan standard), USD, ~544 k visites en sept. 2026 (+184 %), 107 pubs Meta actives, Instagram 13,6 k abonnés, Trustpilot 4,4, best-seller n°1 = « Shipping Insurance » 4,95 $ (signe qu'un order bump à petit prix est attaché à un très grand nombre de commandes), puis le stick et le mascara.
- Copyfy (14 déc. 2026) : 10,8 M visites/mois estimées (nov. 2026), 268 pubs actives, 57 produits, trafic US 85 %.
- WhatScales (16 déc. 2026, d'après Meta Ad Library) : 4 161 pubs actives Facebook/Instagram, 2 129 lancées en 4 semaines — volume de test créatif massif. **Chiffres très divergents selon les outils (107 / 268 / 4 161) : à retenir comme ordre de grandeur « publicité Meta massive », pas comme un chiffre exact.**
- ListSignal (24 nov. 2026) : thème Palo Alto ; apps détectées : FreeGifts, Kaching (bundles), Klaviyo ; retrait d'UpCart détecté.
- Trybe Insider (vérifié 16 déc. 2026) : programme UGC Facelove, 750+ créateurs, 1 420 soumissions sur 30 jours, 10 $ par soumission.
- TikTok @facelovecosmetics : 34,2 k abonnés / 353,4 k likes (crawl récent) ; TikTok Shop affiliate cité par Rateful : ~48,2 k $ sur 30 jours à 30 % de commission (estimation tierce).
- Réputation contrastée : Trustpilot cité entre 3,7 et 4,4 selon sources/dates ; une revue YouTube signale des avis 1 étoile nombreux et l'absence de réponse de la marque ; la note affichée sur le site (4.8 · 7,295+) est très supérieure aux notes Trustpilot citées. Écart à signaler, pas à trancher ici.
- Entité jumelle allemande faccelove.de (ODAQ B.V., Pays-Bas) citée par une revue — lien de propriété **non confirmé**.

## 6. Ce que dit la vidéo, en détail

Source : vidéo complète de Dave Diederen (fondateur SyntraLabs, développeur Shopify / CRO), post X du 2026-12-11, durée 14 min 39 s (878,64 s). Fichiers : `sources/dave-diederen-facelove-funnel-breakdown.mp4` (341 932 135 octets, ~327 Mio) et transcription automatique locale (Whisper small, EN) `sources/transcription-video-facelove-dave-diederen.txt` (+ dossier `sources/transcription-facelove-video/`, 15 chunks, 0 frontière contestée). Avertissement transcription : quelques mots sont déformés par l'ASR (« lyrical » = *listicle*, « Faceloft » = Facelove, « smooch » = Smooche, une autre marque qu'il a analysée) ; les passages incertains sont signalés. Dave précise qu'il découvre le funnel « en temps réel » : c'est un audit externe, pas des données internes de la marque.

### 6.1 Étape 1 — Acquisition : les pubs (Meta Ad Library)
- Format : vidéos **long format** (« long-form videos »), le format « qui marche pour tout le monde » en ce moment selon lui.
- Angle créatif **émotionnel et nominatif sur la cible** : les pubs nomment l'âge et la blessure — exemples cités : une femme de **54 ans**, « my husband left me » ; « at 55, [she] never imagined her marriage would end like this **after 29 years** ». Angle : des femmes qui « ont été trompées/abandonnées, ne se sentent plus aimées », veulent se sentir mieux. Il note que cette audience (femmes matures) « performe de façon folle » chez toutes les marques en ce moment.
- **Tout le trafic part vers UNE seule page d'arrivée** (celle qu'il a trouvée) : pas de dispersion.

### 6.2 Étape 2 — Page d'arrivée : le listicle
- Titre : « **10 reasons why** [women 50+] look 35 with this age-reversing foundation » (transcription : « 10 reasons… 50… look 35 »).
- **Congruence pub → page** (« ad congruency »), le point qu'il souligne le plus : la pub parle du mari parti pour une plus jeune, le listicle reprend immédiatement le même angle ; même message dans la pub, le listicle et la PDP.
- **Images de femmes de la tranche d'âge visée** partout. Contre-exemple qu'il donne : des marques envoient du trafic « douleur à la cheville » vers des images hors sujet. Anecdote chiffrée de son agence : pour une marque gym ciblant les 60+, remplacer les images PDP/landers par des personnes de 60+ a fait monter la performance d'**environ +10 %**.
- Structure du listicle : études mises en avant, problèmes, solution produit, **risk reversal**, expert/dermatologue, puis l'offre. Il le juge simple et bon.
- Ses critiques du listicle : (1) la vente « holiday sale » avec CTA est affichée **24/7 dès le dessus de page** (« above the fold ») — il testerait l'apparition du CTA/sticky CTA **après 30 % de scroll**, ce qui « performe un peu mieux » dans ses tests ; (2) tester des **advertorials** et des pages hybrides avec buy-box directement sur la page ; (3) jouer sur la longueur du titre.

### 6.3 Étape 3 — La PDP qu'il audite (version holiday/direct-response)
Dans l'ordre où il la parcourt :
- **Preuve sociale au-dessus de la ligne de flottaison** et titre produit « bénéfice » : pas « Changing Foundation Stick » sec, mais « **The stick that makes mature skin glow again** ». Il dit avoir testé ce principe de titre-résultat sur **~25 marques**, toujours supérieur.
- Galerie : avant/après, démonstration du produit, et un élément d'urgence du type « voici en combien de temps vous voyez les résultats » (formulation ASR incertaine).
- **Levée d'objection teinte** : la page traite le « est-ce que la teinte va m'aller ? » comme un essayage taille — il adore ; suggestion : ajouter le risk reversal (**30-day money-back**) jusque dans la galerie.
- **Research callouts** (mise en avant d'études) : donne confiance ; « 100 % mobile, un peu trop » mais « si ça marche, ça marche ».
- **Tableau comparatif** vs autres marques/solutions : « toujours » en mettre un, surtout pour une marque nouvelle qui scale ; les gens sont visuels.
- Ingrédients accessibles pour celles qui s'y intéressent.
- **Preuve sociale « célébrité/influence »** : une section avec un prénom (transcription : « Freya », peut-être une influenceuse connue de la cible) — il prévient : ça ne marche QUE si la cible reconnaît réellement la personne, sinon ne pas le faire.
- Section avis avec titre de preuve sociale (« social proof title ») qu'il adore ; point technique cassé : le bouton « view all » ne scrolle pas là où il devrait (bug relevé en direct).
- **Barre d'annonce** : holiday sale **jusqu'à −60 %**, **compte à rebours jusqu'à la fin de la journée** — « parfait, exactement comme je le ferais » : vente + montant d'économie + dépêche-toi.
- Rangée d'USP/icônes : « natural look for 24 hours », « adapts to your skin tone », « hides imperfections », « lightweight » — efficaces à condition de connaître sa cliente ; il a vu des marques échouer là-dessus faute de connaissance cliente.
- **« Holiday sale — while supplies last »** : urgence intégrée sans timer ; lui fait pareil (il ne montre pas la vente, il dit juste « low stock / selling fast »).

### 6.4 Étape 4 — L'offre et ses paliers (PRIX CITÉS PAR DAVE)
- Palier 1 : **1 stick au prix régulier** (39 $ sur la boutique — voir §2).
- Palier 2 : **2 sticks en « temporary deal »** : « **only $10 more** » pour le deuxième stick, soit **49 $ le panier** (sous-total qu'il lit dans le panier : **$49**), avec **3 cadeaux gratuits** (« free gifts »). Il cite une économie affichée de type **« Save 69 % »** (transcription) et, à un autre moment, une économie d'environ **$20** sur le stick — communication qu'il juge contradictoire (« regular price » mais économie affichée ; badge d'économie manquant).
- Valeur « catalogue » du panier 2 sticks selon SON calcul proposé : **118 $ (2 × 59 $) + 30 $ + 10 $ (les cadeaux) + 4,95 $ (livraison) = 162,95 $**, ramené à 49 $.
- Bouton d'ajout au panier **avec le prix dedans** : il adore ; testerait l'économie affichée à côté du prix dans le bouton.
- Ses critiques/pistes sur l'offre : mieux communiquer l'offre ; **pré-sélectionner le palier 2 sticks** (meilleure affaire) comme choix par défaut ; A/B tester **% d'économie vs montant en $** (selon les audiences, l'un ou l'autre gagne) ; ajouter les avis **entre le titre et le prix** (ordre : avis → titre → prix, prix qui se met à jour selon le palier) ; répondre à l'objection manquante : **« combien d'utilisations dure un stick ? »**.

### 6.5 Étape 5 — Sous le CTA : réassurance
- « **This is NOT a subscription** » affiché sur la PDP : le point qu'il loue le plus. Les clientes « se sont fait avoir tellement de fois ces derniers mois par des marques qui cachaient un abonnement » que le dire explicitement crée énormément de confiance. Il vérifie au checkout : ce n'est effectivement pas un abonnement.
- **Money-back guarantee / risk reversal** : adoré. Doublon relevé : les cadeaux gratuits sont mis en avant deux fois — il en supprimerait une occurrence.
- « Holiday sale — selling fast » : il note que cet élément vient de **Smooche** (marque d'une de ses vidéos précédentes) — les bonnes marques se copient entre elles.
- Manque selon lui : des **accordéons/dropdowns** d'objections — description, livraison, mode d'emploi, garantie, ingrédients. « Il y a un énorme déblocage qui les attend » sur ce point + le panier.

### 6.6 Étape 6 — Panier (cart)
- Le panier contient de l'urgence et « a l'air bien », adresses OK.
- **Le manque n°1 : aucun récapitulatif chiffré des économies.** Sa proposition exacte : sous le bouton checkout, afficher le détail — prix réguliers 118 + 30 + 10, livraison 4,95 $, total valeur 162,95 $, moins les économies, **sous-total $49, livraison gratuite mise en avant**. Sans ce breakdown, « les gens peuvent bloquer sur le montant » sans réaliser ce qu'ils économisent.

### 6.7 Étape 7 — Checkout
- Checkout invité (guest), logo propre, **réservation automatique du panier** (« auto reserve » — timer de réservation) : « c'est le modèle Smooche, ça marche énormément, un checkout bien optimisé, rien à dire ».

### 6.8 Ce que la vidéo ne couvre PAS
- **Aucun upsell post-achat** montré ou mentionné (il s'arrête au checkout).
- **Aucune rétention / e-mail / SMS** analysée.
- Aucun chiffre interne de la marque (ni CA, ni taux de conversion, ni CPA, ni budget pub) : tous les chiffres sont ceux des prix publics et de ses propres tests d'agence.

### 6.9 Tous les chiffres cités par Dave (récapitulatif)
Âges pub 54 / 55 ans ; mariage de 29 ans ; listicle « 10 reasons » ; +10 % (son client gym, pas Facelove) ; titre testé sur ~25 marques ; CTA après 30 % de scroll ; −60 % (barre holiday sale) ; 24 h (tenue) ; 2 sticks = +10 $ seulement ; sous-total panier 49 $ ; valeur théorique 118 + 30 + 10 + 4,95 = 162,95 $ ; économie ~20 $ évoquée ; « Save 69 % » (transcription, à confirmer visuellement) ; garantie 30 jours.

### 6.10 Croisement vidéo ↔ boutique réelle (2026-12-16)
| Dit par Dave (vidéo du 11 déc.) | Vu en direct le 16 déc. | Verdict |
|---|---|---|
| Titre bénéfice « The stick that makes mature skin glow again » | Titre exact de la PDP main | **Confirmé** |
| Pubs vidéo long format, angle émotionnel 50+ | Paramètres `tw_source=fb/ig` sur les PDP ; volumes d'ads tiers (§5) | **Confirmé (principe)** |
| Listicle « 10 reasons » comme page d'arrivée unique | Non visité (URL non publique dans nos sources) | **Non vérifiable** |
| Palier 2 sticks à +10 $ (49 $) + 3 cadeaux | Buy-box non restitué par l'extraction texte ; PDP promo : BOGO + « FREE Mystery Gift » + « Free Primer » (2 cadeaux nommés) à 39 $ | **Partiellement confirmé / non vérifié sur les paliers exacts** |
| Compte à rebours fin de journée dans la barre | Non lu dans l'extraction des PDP main/regular ; urgence textuelle présente sur les PDP promo (« ends tonight at midnight ») | **Non vérifié en l'état** |
| « This is NOT a subscription » | Présent mot pour mot sur les PDP promo ; MAIS la PDP regular propose un « Subscribe & save » optionnel | **Confirmé, avec évolution** : la marque teste les deux discours selon les pages |
| Garantie 30 jours partout | Confirmée sur toutes les PDP visitées | **Confirmé** |
| Livraison à 4,95 $ dans son calcul de valeur | Livraison affichée GRATUITE sur la boutique ; un produit « Premium Shipping Protection » existe à 4,95 $ et un upgrade « Premium Insured Shipping » à 2,99 $ | **Nuancé** : les 4,95 $ correspondent vraisemblablement à la protection expédition, pas à la livraison de base |
| Panier sans breakdown d'économies ; checkout type « Smooche » avec auto-reserve | Panier/checkout non accessibles en lecture texte | **Non vérifiable** |
| Dave (post du 14 déc.) : la nouvelle PDP met le prix sous le titre et retire la preuve sociale du titre | C'est l'inverse de ce qu'il recommandait dans la vidéo (ajouter les avis entre titre et prix) — la marque a tranché autrement dans son test | **Évolution documentée, pas une contradiction de notre part** |


## 7. Ce qui les rend rentables

Trois catégories strictement séparées : **[V]** = cité par la vidéo de Dave ; **[B]** = vérifié par moi sur la boutique le 2026-12-16 ; **[D]** = déduction signalée comme telle.

### 7.1 Le moteur, fait par fait
- **[V+B] Panier construit, pas subi** : le produit d'appel est à 39 $ [B], mais l'offre mise en avant pousse le palier **2 unités à 49 $ (+10 $ seulement)** avec 3 cadeaux [V]. Le geste d'achat « intelligent » pour la cliente est le palier supérieur.
- **[B] Ancrage prix partout** : 59 $ → 39 $, 60 $ → 29 $, sets barrés jusqu'à −60 % (147 $ → 59 $). La cliente a toujours l'impression d'acheter une promotion, jamais un prix plein.
- **[B] Échelle de bundles** : 14 lots de 30 $ à 139 $ (page Bundle & Save) — la boutique peut monter le panier jusqu'à ~3,5× le produit d'appel sans nouveau produit, juste par assemblage.
- **[B] Micro-bumps à marge quasi pure** : Premium Shipping Protection **4,95 $** (produit le plus vendu du catalogue selon Gravity, §5) et Premium Insured Shipping **2,99 $** proposée sur la PDP. Une assurance expédition attachée à une grande part des commandes ajoute ~3–5 $ par commande à coût quasi nul.
- **[V] Cadeaux comme monnaie d'échange** : les cadeaux (valeur faciale 30 $ + 10 $ dans le calcul de Dave) coûtent peu à produire mais justifient le passage au palier 2 et la perception d'une valeur totale de 162,95 $ pour 49 $ payés.
- **[B] Livraison gratuite mondiale** : supprime le frein n°1 au checkout et déplace la marge dans le prix produit (39 $ pour un stick).
- **[B] Récurrence intégrée** : produits consommables (fond de teint 30 ml, mascara), option **Subscribe & save** sur les PDP regular, compte membre, capture e-mail, Klaviyo détecté. La cliente 45+ qui trouve « sa » teinte sans effort a une raison structurelle de racheter le même produit.
- **[B] Acquisition industrielle** : des centaines/milliers de variantes d'annonces Meta (chiffres tiers divergents, §5), UGC acheté en volume (750+ créateurs, 1 420 soumissions/30 j via Trybe), TikTok + TikTok Shop affilié à 30 %. Le listicle unique [V] concentre ce trafic vers une seule machine à convertir.
- **[V] Confiance comme levier de conversion** : « NOT a subscription », garantie 30 jours, congruence pub→listicle→PDP, images de la vraie tranche d'âge (+10 % dans le test d'agence cité) : chaque point de friction retiré augmente le taux de conversion, donc le CPA supportable.

### 7.2 Arithmétique du panier (déductions [D], à partir des prix publics [B] et [V])
- Panier « cliente type » poussé par l'offre : 2 sticks 49 $ + protection expédition 4,95 $ = **~54 $** ; avec l'upgrade insured shipping à la place : ~52 $. Panier d'entrée simple : 39 $ (1 stick) ou 29 $ (mascara).
- Panier bundle : 55–112 $ pour les sets médians, 139 $ le plus gros set vu.
- **[D] Panier moyen plausible : 50–70 $** (hypothèse construite sur le palier mis en avant + bumps ; le vrai AOV n'est pas public — **non vérifié**).
- **[D] Marge** : aucun coût produit public. Déduction signalée : pour vendre 39 $ un stick avec livraison mondiale gratuite, BOGO saisonnier et −60 % sur bundles tout en achetant du trafic Meta en masse, le coût landed doit être une fraction faible du prix (ordre de grandeur habituel du maquillage marque blanche/private label : quelques dollars par unité) — **à ne pas citer comme un fait Facelove**.
- **[D] Équation complète** : AOV ~50 $+ × conversion dopée à la confiance × rachat consommable (abonnement + e-mail) = un CPA Meta élevé reste rentable, ce qui explique l'escalade des volumes d'annonces observée par les outils tiers (trafic estimé en multiplication par ~5–20 en quelques mois selon les sources, §5).

### 7.3 Formule réutilisable (pour le prompt d'application)
1. Un produit-héros à problème visible, titre = résultat (« The stick that makes mature skin glow again »).
2. Trafic payant émotionnel, ultra-ciblé sur UNE douleur d'UNE tranche d'âge, envoyé vers UN listicle congruent mot pour mot avec la pub.
3. PDP : preuve sociale et bénéfice en haut, offre en paliers où le palier rentable ne coûte que « +10 $ », cadeaux à forte valeur perçue, bouton avec prix dedans.
4. Réassurance explicite anti-arnaque (« pas un abonnement », garantie 30 jours, livraison gratuite) adaptée aux peurs réelles de la cible.
5. Panier qui doit (selon Dave, pas encore fait chez eux) détailler l'économie totale : valeur barrée 162,95 $ → 49 $ payés.
6. Bumps 3–5 $ quasi gratuits à encaisser (protection expédition) sur chaque commande.
7. Bundles pré-assemblés jusqu'à 3× le ticket d'entrée, abonnement optionnel assumé, e-mail/UGC pour le rachat.


## 8. À copier / à éviter pour les boutiques de Wilco

### À copier
- **Cute Beauty (beauté, copie directe)** : prix sous le titre sans étoiles parasites ; réassurance juste après le CTA (livraison gratuite, délais écrits, retours 30 jours, paiement sécurisé) ; désamorçage explicite « ce n'est pas un abonnement » si un subscribe & save existe ; bundles nommés comme des routines (« Ready in Five ») à −20/−60 % affichés ; assurance expédition 2,99–4,95 $ en bump ; FAQ géante qui traite chaque objection ; ingrédients/résultats sourcés ; témoignages vérifiés avec « Shop now » = cross-sell par la preuve sociale ; une variante de PDP par canal/saison plutôt qu'une page unique.
- **CurveSonnet (body gainant US)** : même squelette — prix clair sous le titre, réassurance avant les arguments produit, urgence douce (stock/délai) plutôt que faux compteurs, bundle « 2e à prix cassé » déjà aligné avec son lot 2×, cross-sell témoignage (photo cliente → produit porté).
- **GUMBOUM (gummies US)** : l'abonnement assumé mais rassurant (subscribe & save visible à côté du one-time, jamais pré-coché piégeux), bundles par durée (1/2/3 mois = équivalent des sets Facelove), bump petit prix, UGC massif à bas coût (modèle Trybe : beaucoup de créateurs, petit ticket par contenu).

### À éviter
- Multiplier les dizaines de PDP quasi identiques sans discipline de nommage/test : dette de maintenance et incohérences (prix du même fond de teint à 40 $, 30 $ « upsell », BOGO ailleurs).
- L'écart entre note affichée sur site (4.8) et notes publiques externes (3,7–4,4) : risque de confiance et de litiges ; ne jamais afficher une note que les avis réels ne soutiennent pas.
- Garantie « money-back » en façade vs politique réelle « produits ouverts non remboursés » : contradiction lisible par n'importe quel client — aligner les deux textes.
- Urgence fabriquée permanente (Black Friday qui « finit à minuit » tous les jours, LOW STOCK permanent) : ça convertit à court terme, ça détruit la marque et attire les régulateurs US (FTC) comme UE.
- Dépendance quasi totale à Meta Ads avec des milliers de variantes : efficace mais fragile (compte pub, CPM) ; Facelove compense par UGC/TikTok Shop/e-mail Klaviyo — copier aussi cette diversification, pas que les pubs.
