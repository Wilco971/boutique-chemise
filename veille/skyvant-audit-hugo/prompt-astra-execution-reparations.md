# Prompt pour Astra — Exécution des réparations Skyvant (audit Hugo Mercier)
Préparé par Jean le 19/12/2026. Décisions validées par Wilco le 19/12/2026 à 18:01 (« je valide tout le bloc »). À coller à Astra tel quel.

---

Astra, tu exécutes les réparations du site **Skyvant** (skyvant.fr) issues de l'audit externe de Hugo Mercier, selon les décisions de Wilco écrites ci-dessous. Lis ce prompt en entier avant de commencer : il est complet, ne demande pas de précisions, et travaille lot par lot dans l'ordre imposé (P0, puis P3, puis P1).

## 0. Règles de travail (impératives)

1. **Tu travailles sur le dépôt réel de production** (dépôt GitHub privé Wilco971/novalya). Les clones locaux (`celia-etape2/novalya`, `skyvant-grille/`) sont des états anciens : ils servent de repères pour localiser la logique, jamais de source à recopier telle quelle. Avant chaque correction, re-vérifie l'emplacement dans le dépôt réel.
2. **NE RIEN DÉPLOYER EN PRODUCTION.** Tu livres les modifications sur une branche / un environnement de prévisualisation, avec un rapport de livraison. Jean contrôlera chaque page une par une avant toute mise en ligne, et la mise en ligne elle-même attendra le vu-et-validé de Wilco. Aucune exception.
3. **Aucun accès Search Console**, aucun envoi de message à qui que ce soit, aucune modification hors du périmètre des trois lots ci-dessous.
4. À la fin de chaque lot : arrête-toi, produis le rapport du lot (fichiers modifiés, avant/après, points en réserve), et attends le contrôle de Jean avant d'enchaîner si Jean le demande ; sinon enchaîne dans l'ordre P0 → P3 → P1 et livre un rapport par lot.

## 1. Décisions validées par Wilco (noir sur blanc — ne pas les rediscuter)

- **D1 — Avocat : branche B.** Tant que Me Nico Italique n'a pas confirmé par écrit (nom, barreau, tarif, accord d'affichage), l'avocat partenaire est présenté en branche B partout : une seule phrase, pilotée par un réglage unique (voir lot P0, point P0-6) : « **Avocat partenaire : ouverture le [date].** » Aucun texte ne promet un avocat disponible aujourd'hui ; aucun bouton avocat ne mène à « Bientôt » en fin de parcours ni au formulaire de contact général. La date d'ouverture sera renseignée dans le réglage par Wilco avant la mise en ligne : si elle est vide, le lot est livré avec le réglage en place et la date signalée en réserve dans ton rapport.
- **D5 — Téléphone : retiré.** Aucun numéro n'est décidé. La promesse « assistance e-mail **et téléphone** » devient « assistance par e-mail » **partout** (cartes formules, pages statut, tunnel, e-mails). N'affiche aucun numéro, aucun horaire, aucun délai de réponse chiffré.
- **Essentielle micro-entreprise / EI : 0 €.** C'est la grille publiée qui fait foi. Si le code contient 59 € pour l'Essentielle micro/EI (repéré dans un extrait : `offers.ts:94`), corrige-le à 0 €.
- **D7 — Skyvant dépose toujours.** Pour chaque formule, y compris l'Essentielle à 0 €, Skyvant dépose le dossier du client sur le Guichet Unique, sur mandat signé. L'article 2 des conditions des prestations, qui dit le contraire, est corrigé en conséquence (lot P0, point P0-5).
- **D3 — Prix corrigés** selon le tableau du lot P0 (annonce légale comptée TTC). Réserve connue : le greffe SCI (60,38 €) et l'annonce légale SCI (191 € HT) restent à confirmer par le comptable — applique quand même les totaux calculés du tableau et signale la réserve dans ton rapport, sans bloquer le lot.
- **D8 — « Conseil personnalisé » retiré de l'Express.** Skyvant ne promet pas de conseil juridique. Remplacements prescrits au lot P0, point P0-4. Les occurrences où le conseil personnalisé est attribué à l'avocat partenaire sont conservées.
- **Nom du fondateur : une seule forme partout : « Wilco FRANCOIS »** (corriger « François Wilco », notamment sur /a-propos).
- **Marque : « Skyvant »**, jamais « Skyvan » (corriger l'occurrence des mentions légales et toute autre occurrence, y compris tunnel, parcours avocat, e-mails et PDF).
- **Compte de test à supprimer** : le dossier/compte créé par l'auditeur le 18/12/2026, e-mail **test-audit-skyvant@example.com**, nom « **TEST AUDIT UX** ». Selon l'auditeur : aucun paiement, aucune signature, aucun document. Supprime le compte et le dossier, et confirme la suppression dans ton rapport. Si tu y trouves quoi que ce soit d'autre (paiement, document, signature), arrête-toi sur ce point et signale-le au lieu de supprimer.

## 2. Lot P0 — Prix et textes (à exécuter en premier)

### P0-1. Corriger les totaux « tout compris » (annonce légale en TTC)

Le défaut est structurel : les totaux faux ne sont écrits en dur nulle part. L'annonce légale est stockée en HT dans `forms.ts` et additionnée telle quelle par `feesTotal()` ; `estimate()` propage le total faux sur l'accueil, /tarifs, les pages statut, la page prix (JSON-LD compris) et le tunnel. **Corrige à la source, en un point** : dans `forms.ts`, la ligne « annonce légale » de chaque statut doit porter la TVA explicitement (champ TVA par ligne de frais, `feesTotal()` calcule le total réellement payé en TTC, le détail « 142 € HT + TVA 20 % = 170,40 € TTC » reste affichable ligne par ligne). Emplacements repérés (à re-vérifier dans le dépôt réel) : `forms.ts:37` (constantes greffe/BE), `forms.ts:78` (SASU), `:94` (SAS), `:110` (EURL), `:126` (SARL), `:142` (SCI), `forms.ts:188` (`feesTotal()`), `offers.ts` (`estimate()`, lignes 104-107 de l'extrait grille), `sections.tsx:220`, `tarifs-page.tsx:50-67, 100-101, 107`, `forme-page.tsx:78-79`, `prix-page.tsx:35, 47`, `SasuOffers.tsx`, `SasuRecap.tsx:51` (composant `CreationCost`).

Briques (inchangées) : greffe société commerciale 33,83 € ; greffe société civile (SCI) 60,38 € ; bénéficiaires effectifs 19,33 € ; honoraires Skyvant : Essentielle 0 €, Sérénité 99 €, Express 199 €.

Annonce légale par statut (HT → TTC à 20 %) : SASU 142,00 € → **170,40 €** ; SAS 199,00 € → **238,80 €** ; EURL 124,00 € → **148,80 €** ; SARL 148,00 € → **177,60 €** ; SCI 191,00 € → **229,20 €**.

**Frais légaux corrigés (annonce TTC + greffe + bénéficiaires effectifs)** : SASU **223,56 €** ; SAS **291,96 €** ; EURL **201,96 €** ; SARL **230,76 €** ; SCI **308,91 €**.

**Totaux « tout compris » corrigés attendus (honoraires + frais légaux corrigés)** :

| Statut | Essentielle (0 €) | Sérénité (99 €) | Express (199 €) |
| --- | --- | --- | --- |
| SASU | **223,56 €** | **322,56 €** | **422,56 €** |
| SAS | **291,96 €** | **390,96 €** | **490,96 €** |
| EURL | **201,96 €** | **300,96 €** | **400,96 €** |
| SARL | **230,76 €** | **329,76 €** | **429,76 €** |
| SCI | **308,91 €** | **407,91 €** | **507,91 €** |

Encart avocat de /tarifs (exemple SASU Sérénité + option avocat dès 300 €) : « dès 594,16 € tout compris » devient « **dès 622,56 € tout compris** ». Dans le tunnel, la mention « Budget estimé hors TVA éventuelle sur l'annonce » est remplacée par le total corrigé, TVA comprise, avec le même libellé « tout compris » partout. Après correction, vérifie que `STRIPE_FORMALITY_PRICES_JSON` reste cohérent avec les honoraires (0 / 99 / 199 €, inchangés) et signale tout écart dans ton rapport.

### P0-2. Honoraires affichés « sans TVA » (pas « HT »)

Skyvant est en franchise en base de TVA : il ne facture pas de TVA sur ses honoraires. Remplace « 99 € HT » / « 199 € HT » par « **99 €, sans TVA** » / « **199 €, sans TVA** », et ajoute sous les cartes, dans les tableaux et au récapitulatif du tunnel : « **TVA non applicable, art. 293 B du CGI** » (honoraires) et « Frais légaux : TVA incluse » là où les deux se côtoient. La convention « toujours HT » écrite en commentaire dans `offers.ts` est à mettre à jour dans le dépôt réel.

### P0-3. Anciens tarifs des conditions des prestations (§ 3)

Sur https://www.skyvant.fr/conditions-prestations, § 3 : « 70 € pour Essentielle et 89 € pour Sérénité » devient « **Essentielle 0 €, Sérénité 99 €, Express 199 €** » (micro-entreprise/EI : Essentielle 0 €). Les pages légales ne sont dans aucun clone local : la correction se fait dans le dépôt de production (ou le CMS qui les sert). À terme, ces chiffres ne doivent plus être recopiés à la main : si le dépôt le permet simplement, génère-les depuis `offers.ts` ; sinon, signale-le en réserve.

### P0-4. Retirer « conseil personnalisé inclus » de l'Express

Sur la carte Express (page SASU, pages statut, tunnel) : supprime « conseil personnalisé inclus » et la coche « Conseil personnalisé ». Ligne de remplacement sur la carte : « **Votre dossier traité en 24 h ouvrées** » et, pour la vérification : « **Assistance prioritaire sur votre dossier (questions pratiques)** ». Écris ce que fait réellement la vérification humaine (cohérence des réponses, pièces, mentions obligatoires). Sur la carte Sérénité, la croix / ligne « Conseil personnalisé » devient : « **Avocat partenaire : ouverture le [date]** » (branche B, pilotée par le réglage du point P0-6). Ne touche pas aux occurrences où le conseil personnalisé est attribué à l'avocat partenaire (sections accompagnement, différenciateur) : elles sont légitimes.

### P0-5. Article 2 des conditions : Skyvant dépose toujours

Conditions des prestations, article 2 : le texte actuel dit que l'Essentielle « ne comprend pas le dépôt du dossier par Skyvant », alors que le site promet « Dépôt par Skyvant sur le guichet unique, jusqu'au SIRET ». Aligne l'article 2 sur la décision de Wilco : **le dépôt par Skyvant est compris dans toutes les formules, sur mandat signé par le client**. Garde la formulation au plus près du texte existant (modification minimale), la relecture juridique finale par Me Nico est prévue hors de ce lot.

### P0-6. Avocat branche B : réglage unique et phrase unique

Crée un réglage unique « avocat ouvert : oui / non » + « date d'ouverture », qui pilote **tous** les textes, boutons et parcours avocat du site (un embryon existe : `LAWYER_FEE_CONFIRMED` dans `src/lib/creation/offers.ts` ; les libellés « Bientôt avec un partenaire » / « Le raccordement est en cours » vivent dans `src/lib/formalities/catalog.ts`, `STATUS_LABEL.partner`). Réglage livré en branche B (avocat non ouvert) :
- Phrase unique partout où l'avocat est évoqué comme à venir : « **Avocat partenaire : ouverture le [date].** »
- L'accueil (« Notre force ») ne promet plus que l'avocat « reprend le dossier » : aligne-le sur la phrase unique.
- Parcours avocat (fiche UX-T7) : les 5 étapes qui finissent sur « Bientôt » et le contact général sont remplacées par **un seul écran** : titre « L'avocat partenaire ouvre le [date] », ce qu'il fera, son forfait « dès 300 € HT, sur devis écrit », et un champ e-mail « Être prévenu ».
- Bouton « Être rappelé par l'avocat » (fiche R04) : il devient « **Être prévenu de l'ouverture** » et ouvre l'écran unique ci-dessus. Il ne mène plus au formulaire de contact général.
- Bouton « 📞 Parler à l'avocat » de /accompagnement (fiche R05) : retirer l'emoji 📞 (aucun numéro n'existe) ; le bouton devient « Être prévenu de l'ouverture » et mène au même écran unique.
- Cas particuliers du questionnaire « Choisir mon statut » (fiche R06) : retirer « Besoin de conseil pour choisir un statut » des cas qui arrêtent le parcours (renvoyer vers le questionnaire normal) ; pour les cas qui arrêtent vraiment le parcours, l'écran d'arrivée branche B devient : titre « Votre projet mérite un regard sur mesure », texte « [Point coché] dépasse nos modèles automatiques. L'avocat partenaire ouvre le [date] : laissez votre e-mail pour être prévenu. »
- Si le formulaire de contact reste une destination quelque part pour l'avocat : ajouter l'objet « L'avocat partenaire » et retirer l'objet « Question ou pilote » pour ce parcours.

### P0-7. « Skyvan » → « Skyvant » et nom unifié

- Mentions légales (https://www.skyvant.fr/legal/mentions-legales) : « Skyvan est la marque… » devient « **Skyvant** est la marque… ».
- Recherche exhaustive de « Skyvan » (sans le t final) dans tout le dépôt, les gabarits d'e-mails (`src/lib/email/templates.ts`, `src/lib/email/layout.ts`) et les PDF : zéro occurrence à la livraison, y compris dans le tunnel et le parcours avocat (l'audit en a compté 3 à l'étape 1 de la création).
- « François Wilco » devient « **Wilco FRANCOIS** » partout, notamment sur /a-propos.

### P0-8. Suppression du compte de test

Supprime le compte et le dossier de test de l'auditeur (e-mail test-audit-skyvant@example.com, nom « TEST AUDIT UX », créé le 18/12/2026) via l'administration, selon la décision du §1. Confirme la suppression dans ton rapport de lot (ou signale l'anomalie si le compte contient autre chose que le dossier de test vide annoncé).

## 3. Lot P3 — SEO (après le lot P0)

### P3-1. Arrêter proprement le générateur « Économie & IA » (S04)

Le générateur est un agent interne de la plateforme : « Chargé de presse Économie & IA », clé `marketing.press` (défini dans `src/lib/agents/press.ts:11-16` ; publication via `publishPressArticle`, `src/lib/economy/editorial.ts:70`, articles stockés en base dans `platform_settings`, clé `economy_articles`). **Ne coupe pas le budget IA** : en cas d'échec de rédaction, le code publie quand même un article de repli à 0 €. Le seul arrêt propre est la pause prévue par le code :
1. **Pauser l'agent** via `setAgentStatus(client, 'marketing.press', 'paused', 'Arrêt décidé suite audit SEO S04', userId)` (`src/lib/agents/control.ts:46-51`) ou le bouton pause équivalent de l'administration des agents. Le moteur (`src/lib/agents/engine.ts:112-145` et `:253`) ne planifie que les agents `status='active'`.
2. **Retirer l'affichage public** (sans rien effacer en base) : toutes les adresses `/economie/point-ia-*` répondent **410**. La liste de référence des 114 pages relevées le 19/12/2026 est dans le fichier `liste-pages-economie-2026-12-19.txt` (dossier d'audit) ; applique le 410 par règle sur le préfixe, pas page par page. Le hub `/economie` répond aussi **410** (le choix 301 vers /blog ne serait justifié que par des liens externes, non vérifiables sans Search Console — accès non donné).
3. **Ne pas** ajouter `Disallow: /economie/` dans robots.txt : Google doit pouvoir visiter ces adresses pour constater le 410. Aucun changement d'indexabilité du reste du site (S00 : le site reste indexable, pas de noindex global, jamais de `Disallow: /`).
4. **Retirer les liens du pied de page** : `href="/economie"` (« Économie & IA »), `href="/marches"`, `href="/equipe-ia"` (« Équipe IA ») — vérifiés en direct le 19/12 sur l'accueil. Le code du pied de page est dans le dépôt de production.
5. **Nettoyer le sitemap** : retirer par règle les adresses `/economie/*` de la génération du sitemap.
6. Dans ton rapport : confirme la pause (statut en base + motif tracé) ; Jean vérifiera après 24 h qu'aucune nouvelle adresse `point-ia-*` n'apparaît dans le sitemap.

### P3-2. Redirections 301 des doublons de pages par statut (S05)

| Ancienne adresse (301) | Page conservée |
| --- | --- |
| `/demarches/creation-sasu` | `/creer-mon-entreprise/sasu` |
| `/demarches/creation-sas` | `/creer-mon-entreprise/sas` |
| `/demarches/creation-eurl` | `/creer-mon-entreprise/eurl` |
| `/demarches/creation-sarl` | `/creer-mon-entreprise/sarl` |
| `/demarches/creation-sci` | `/creer-mon-entreprise/sci` |
| `/demarches/creation-micro-entreprise` | `/creer-mon-entreprise/micro-entreprise` |
| `/demarches/creation-entreprise-individuelle` | `/creer-mon-entreprise/entreprise-individuelle` |
| `/demarches/creation-association` | `/creer-mon-entreprise/association` |

Avec les 301 : reprends les blocs utiles des fiches supprimées dans les pages conservées, mets à jour les liens du hub `/demarches`, retire les 8 anciennes adresses du sitemap. Les 30 autres fiches `/demarches/*` ne sont pas des doublons et restent en place. (Repère : dans `src/lib/formalities/catalog.ts:127-134`, chaque fiche création porte déjà un `moreHref` vers sa page `/creer-mon-entreprise/<statut>`.)

### P3-3. Retirer « statut : à vérifier » des fiches démarches (S06)

La ligne publique « Rédigé le 21/11/2026 · statut : à vérifier · validation : Avocat partenaire (validation des contenus en attente) » apparaît sur 37 fiches démarches sur 38. Elle vient de la constante `EDITORIAL` (`src/lib/formalities/catalog.ts:54-59`) affichée par le gabarit des fiches. **Retrait correct : dans le gabarit d'affichage des fiches** (front, dépôt de production), supprime le segment « · statut : … · validation : … » et remplace la ligne par « **Mis à jour le [date]** ». **Ne modifie pas la constante `EDITORIAL`** : elle sert au suivi interne (tâche avocat dans `src/lib/admin/brain.ts:31`, alerte dans `src/lib/formalities/agents.ts:164`) ; changer sa valeur ferait croire à tort que l'avocat a relu les fiches.

### P3-4. Page À propos repositionnée « création » (S07)

Le titre actuel est « À propos : facturation et gestion avec IA · Skyvant » et le mot « facturation » apparaît 12 fois dans la page : les moteurs et les IA rangent Skyvant dans la facturation au lieu de la création d'entreprise. Réécris le titre et les textes de /a-propos pour positionner « **création d'entreprise** » d'abord (la facturation/gestion ne vient qu'en second, comme service d'après-création). Le nom affiché y est « Wilco FRANCOIS » (voir P0-7).

## 4. Lot P1 — UX/UI : fiches débloquées par les décisions validées (après les lots P0 et P3)

Les fiches ci-dessous étaient bloquées par D1/D5 ou ne demandaient aucune décision ; les décisions du §1 les débloquent toutes, en branche B et sans téléphone.

- **R09 — Menu mobile** : le menu ouvert fait 855 px pour un écran de 664 px et ne défile pas. Correction : menu en position fixe sous l'en-tête jusqu'au bas de l'écran, `overflow-y: auto`, `overscroll-behavior: contain` sur le menu, défilement de la page bloqué quand le menu est ouvert. Test obligatoire sur petit écran (iPhone SE, 375 × 667). (Composant d'en-tête : front, dépôt de production.)
- **R08 — Bulle de l'assistant IA** : supprimer l'ouverture automatique (mobile et desktop) — c'est elle qui recouvre le bouton « Créer mon entreprise » et le menu. Garder la pastille, avec le mot « Aide ». Nom affiché : « Assistant de Skyvant (IA) ». Message d'ouverture : « Bonjour, je suis l'assistant de Skyvant (IA). Je peux vous aider à créer votre entreprise. » Deux boutons de même taille : « Poser ma question » et « Parler à une personne ». Questions proposées sur les pages de création : « Que comprend le prix de 322,56 € ? », « Combien de temps pour créer ma SASU ? », « Qui vérifie mon dossier ? », « L'avocat est-il inclus ? ». Recentrage des réponses sur la création : la base actuelle (`src/lib/support/kb.ts`) parle du logiciel de gestion (factures, abonnement) — alimente l'assistant avec le corpus création (`src/lib/formalities/catalog.ts`, `src/lib/creation/landing.ts`). L'escalade humaine existe déjà (`src/lib/support/engine.ts:93`, `service.ts:46`) ; l'icône est `src/components/AiOrb.tsx`.
- **UX-T2 — Tunnel annoncé en 4 parties** : supprimer « Étape 11 sur 11 ». Dès le 1er écran : « 1 Votre projet → 2 Votre dossier → 3 Signature et paiement → 4 Dépôt et Kbis », avec « Vous êtes ici : Votre projet ». Écran d'accueil du tunnel : « Créons votre SASU ensemble » · « 7 questions sur votre projet, environ 5 minutes, sans compte ». Récapitulatif renommé « **Votre projet est prêt** », avec la ligne : « Relisez : vous pouvez tout modifier. Il reste à compléter votre dossier, signer et payer, puis nous déposons. » (Repère : le questionnaire SASU des clones, `src/lib/creation/sasu-questionnaire.ts`, est déjà structuré en parties nommées `SASU_STEPS` — généralise cette logique.)
- **R14 — Concurrence des boutons verts** : le vert plein est réservé à « Créer mon entreprise », « Démarrer avec … » de la formule mise en avant, et « Continuer » dans le tunnel. Passent en bouton bordé (style secondaire existant) : « Logiciel de facturation et de gestion », le bouton avocat (« Être prévenu de l'ouverture », voir P0-6), et la pastille de l'assistant IA.
- **R11 — Badge « Le plus choisi »** : le site n'a aucun client, l'affirmation est invérifiable. Le badge de la carte Sérénité devient « **Recommandé pour une société** », mise en avant visuelle conservée (`featured: true` dans `offers.ts` ; le libellé est dans le front).
- **R05 (partie libre) — Boutons qui ne font pas ce qu'ils disent** : sur /accompagnement, « Commencer mon dossier » (qui mène à la page de connexion) devient « **Créer mon entreprise** » et pointe vers la grille des statuts, comme partout ailleurs. Sur la page de connexion, ajouter : « Pas encore de dossier ? Commencer sans compte → ». (La partie avocat de R05 est traitée en P0-6.)
- **R07 — Téléphone retiré de Sérénité** : déjà prescrit en décision D5 (§1) : la phrase source « Suivi jusqu'au Kbis, assistance e-mail et téléphone » (formule Sérénité de `COMPANY_OFFERS` dans `src/lib/creation/offers.ts`) devient « **Suivi jusqu'au Kbis, assistance par e-mail** » — une seule source alimente cartes, pages statut et tunnel. Aucun bloc « Une question ? » avec numéro n'est ajouté.
- **R13 (structure) — Page SASU** : à droite du titre, la carte prix détaillée (même composant que l'accueil, réutilisé) au lieu du grand vide ; tableau des prix avec une colonne « **Total** » (322,56 € / 422,56 € pour la SASU, montants du lot P0) et, dessous, « Démarrer avec Sérénité » et « Démarrer avec Express ». Les contenus des pages statut sont dans `src/lib/creation/landing.ts`, la carte prix vient d'`offers.ts`, le gabarit est dans le front. Le titre définitif de la page dépend de la question « seul ou équipe », non tranchée : ne change pas le titre dans ce lot.

## 5. Hors périmètre de ce passage (ne pas toucher)

- **Thème clair ou sombre (D2)** : aucune refonte visuelle ; le test auprès de 5 personnes n'a pas eu lieu.
- **Remboursement des 99 € si l'avocat reprend un dossier (D4)** : aucune règle écrite tant que Me Nico ne l'a pas confirmée. N'écris rien à ce sujet sur le site.
- **Titre de l'accueil (R02)** : le sous-titre et les textes avocat sont alignés en branche B via P0-6, mais le titre principal ne change pas dans ce passage (question « seul ou équipe » en attente).
- **Search Console** : aucun accès, aucune ouverture de propriété, aucune soumission de sitemap.
- **La constante `EDITORIAL`** (suivi interne avocat) : ne pas modifier (voir P3-3).
- **Les articles déjà en base** (`economy_articles`) : ne rien effacer, seulement retirer l'affichage public (voir P3-1).
- **Stripe** : aucun prix à recréer dans ce passage ; signale seulement un écart éventuel avec `offers.ts` (voir P0-1).

## 6. Livraison attendue

Pour chaque lot, un rapport contenant : la liste des fichiers modifiés avec avant/après pour chaque correction ; l'adresse de prévisualisation (branche ou environnement de test — **jamais la production**) ; les points en réserve (connus à ce jour : date d'ouverture de l'avocat à renseigner dans le réglage, greffe et annonce SCI à confirmer par le comptable, chiffres des conditions à générer depuis `offers.ts` si non fait) ; et pour P0, la confirmation explicite de la suppression du compte de test. Jean contrôlera ensuite chaque page une par une sur la prévisualisation ; rien ne part en production sans son contrôle puis le vu-et-validé de Wilco.
