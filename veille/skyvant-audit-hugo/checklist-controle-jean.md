# Checklist de contrôle de Jean — retour d'Astra (réparations Skyvant, audit Hugo)
Préparée par Jean le 19/12/2026. À appliquer **page par page sur la prévisualisation livrée par Astra** (jamais directement en production). Bloc validé par Wilco le 19/12/2026 à 18:01. Une ligne = un contrôle ; cocher seulement après vérification visuelle ou chiffrée. Tout écart = retour à Astra avant mise en ligne.

## 0. Contrôles préalables (avant d'ouvrir les pages)
- [ ] Le rapport d'Astra liste, par lot (P0, P3, P1), les fichiers modifiés avec avant/après.
- [ ] La livraison est sur une branche / prévisualisation — **la production skyvant.fr est inchangée** (contrôle rapide : l'accueil en ligne affiche encore l'ancien état au moment du contrôle).
- [ ] Confirmation explicite d'Astra : compte de test supprimé (voir § 5).
- [ ] Points en réserve annoncés par Astra relus : date d'ouverture avocat, réserve comptable SCI, génération des chiffres des conditions.

## 1. Lot P0 — Prix et totaux (chiffrés, au centime)
Frais légaux corrigés attendus : SASU 223,56 € · SAS 291,96 € · EURL 201,96 € · SARL 230,76 € · SCI 308,91 €. Annonce légale affichée en TTC : SASU 170,40 € · SAS 238,80 € · EURL 148,80 € · SARL 177,60 € · SCI 229,20 € (détail « HT + TVA 20 % » visible).

- [ ] **Accueil** — cartes formules : « 223,56 € tout compris en SASU » (Essentielle), « 322,56 € » (Sérénité), « 422,56 € » (Express). Aucune trace de 195,16 / 294,16 / 394,16 €.
- [ ] **/tarifs** — tableau des formules : mêmes totaux SASU (223,56 / 322,56 / 422,56 €).
- [ ] **/tarifs** — encart avocat : « dès **622,56 €** tout compris » (et non 594,16 €).
- [ ] **/tarifs** — détail des frais SASU : annonce légale 170,40 € TTC (142 € HT + TVA), greffe 33,83 €, bénéficiaires effectifs 19,33 €.
- [ ] **Pages statut** (/creer-mon-entreprise/sasu, /sas, /eurl, /sarl, /sci) — frais légaux par statut : 223,56 / 291,96 / 201,96 / 230,76 / 308,91 €.
- [ ] **Pages statut** — totaux par formule : SAS 291,96 / 390,96 / 490,96 € ; EURL 201,96 / 300,96 / 400,96 € ; SARL 230,76 / 329,76 / 429,76 € ; SCI 308,91 / 407,91 / 507,91 €.
- [ ] **/creer-mon-entreprise/prix** — comparatif et « à partir de » recalculés sur les frais corrigés ; **JSON-LD** de la page : mêmes montants corrigés (vérifier le code source de la page).
- [ ] **Tunnel SASU — choix de formule** : « Sérénité — 322,56 € tout compris », « Express — 422,56 € tout compris », « + 223,56 € de frais légaux estimés ».
- [ ] **Tunnel SASU — récapitulatif** : « Total à prévoir : 322,56 € » ; détail « Honoraires 99,00 € (sans TVA) · Annonce légale 170,40 € TTC (142 € HT) · Greffe 53,16 € » ; la mention « Budget estimé hors TVA éventuelle sur l'annonce » a disparu.
- [ ] **Micro-entreprise / EI** : Essentielle à **0 €** partout (aucun 59 € résiduel), frais légaux 0 €.
- [ ] **Mentions TVA** : « 99 €, sans TVA » et « 199 €, sans TVA » (plus de « 99 € HT ») ; « TVA non applicable, art. 293 B du CGI » sous les cartes, dans les tableaux et au récapitulatif ; « Frais légaux : TVA incluse » présent.
- [ ] **Stripe** : Astra a confirmé la cohérence de `STRIPE_FORMALITY_PRICES_JSON` avec les honoraires 0 / 99 / 199 € (ou signalé l'écart).

## 2. Lot P0 — Textes légaux et promesses
- [ ] **/conditions-prestations, § 3** : « Essentielle 0 €, Sérénité 99 €, Express 199 € ». Recherche sur la page : « 70 € » et « 89 € » = 0 occurrence tarifaire.
- [ ] **/conditions-prestations, article 2** : le dépôt par Skyvant est compris dans toutes les formules, sur mandat signé ; plus aucune phrase disant que l'Essentielle ne comprend pas le dépôt.
- [ ] **Carte Express** (page SASU, pages statut, tunnel) : « conseil personnalisé inclus » et la coche « Conseil personnalisé » ont disparu ; ligne présente : « Votre dossier traité en 24 h ouvrées » + « Assistance prioritaire sur votre dossier (questions pratiques) ».
- [ ] **Carte Sérénité** : la ligne « Conseil personnalisé » est remplacée par « Avocat partenaire : ouverture le [date] ».
- [ ] **Occurrences conservées** : le conseil personnalisé attribué à l'avocat partenaire (page accompagnement, différenciateur) est toujours là — pas de suppression en trop.
- [ ] **/legal/mentions-legales** : « Skyvant est la marque… » (avec le t).
- [ ] **Recherche globale** sur la prévisualisation (code + pages rendues + e-mails types) : « Skyvan » sans t = **0 occurrence** ; « François Wilco » = **0 occurrence** ; « Wilco FRANCOIS » présent sur /a-propos.
- [ ] **/a-propos** : nom « Wilco FRANCOIS » (et repositionnement « création » contrôlé au § 4).

## 3. Lot P0 — Avocat branche B et téléphone retiré
- [ ] **Réglage unique** : l'administration (ou le code livré) montre un seul réglage « avocat ouvert : oui/non » + « date d'ouverture », et tous les textes avocat en découlent.
- [ ] **Phrase unique** : partout où l'avocat est évoqué comme à venir (accueil « Notre force », fiches, pages statut, accompagnement) : « Avocat partenaire : ouverture le [date]. » — aucune variante (« Bientôt avec un partenaire », « Le raccordement est en cours » ont disparu des pages publiques).
- [ ] **Parcours avocat** : un seul écran (titre « L'avocat partenaire ouvre le [date] », missions, forfait « dès 300 € HT, sur devis écrit », champ e-mail « Être prévenu »). Les 5 anciennes étapes ont disparu.
- [ ] **Bouton avocat** : libellé « Être prévenu de l'ouverture », il ouvre l'écran unique — il ne mène plus au formulaire de contact général.
- [ ] **/accompagnement** : le bouton « 📞 Parler à l'avocat » a disparu (plus d'emoji 📞) ; remplacé par « Être prévenu de l'ouverture ».
- [ ] **Formulaire de contact** (si atteint depuis un parcours avocat) : objet « L'avocat partenaire » proposé ; « Question ou pilote » absent de ce parcours.
- [ ] **Questionnaire « Choisir mon statut »** : cocher « Besoin de conseil pour choisir un statut » ne bloque plus le parcours ; un cas bloquant (ex. holding) affiche « Votre projet mérite un regard sur mesure » + texte branche B + champ e-mail.
- [ ] **Téléphone** : recherche globale « et téléphone » = 0 occurrence dans les promesses ; phrase Sérénité lue sur une carte, une page statut et dans le tunnel : « Suivi jusqu'au Kbis, assistance par e-mail ». Aucun numéro, horaire ou délai chiffré affiché nulle part.
- [ ] **Date d'ouverture** : si le réglage est vide au moment du contrôle, noter le blocage — **la date doit être fournie par Wilco avant mise en ligne**.

## 4. Lot P3 — SEO
- [ ] **Administration des agents** : agent `marketing.press` en statut **paused**, motif tracé (« Arrêt décidé suite audit SEO S04 »), date et auteur du changement visibles.
- [ ] **Contrôle à 24 h** (après la pause, sur la production une fois déployée — à planifier) : re-télécharger le sitemap ; aucune nouvelle adresse `point-ia-*` ; la plus récente reste celle du 19/12/2026, 08:00 UTC.
- [ ] **Pages Économie** : échantillon de 5 adresses de `liste-pages-economie-2026-12-19.txt` + le hub `/economie` → réponse **410** pour chacune.
- [ ] **Sitemap** (prévisualisation) : 0 adresse `/economie/*` ; les 114 pages ont disparu du sitemap.
- [ ] **Pied de page** (accueil + une page statut) : les liens `/economie` (« Économie & IA »), `/marches`, `/equipe-ia` (« Équipe IA ») ont disparu.
- [ ] **robots.txt** : inchangé — pas de `Disallow: /economie/`, pas de `Disallow: /` ; l'accueil garde `index, follow`.
- [ ] **Redirections 301** (tester les 8, une par une) : /demarches/creation-sasu → /creer-mon-entreprise/sasu ; creation-sas → /sas ; creation-eurl → /eurl ; creation-sarl → /sarl ; creation-sci → /sci ; creation-micro-entreprise → /micro-entreprise ; creation-entreprise-individuelle → /entreprise-individuelle ; creation-association → /association. Code HTTP bien **301** (pas 302).
- [ ] **Hub /demarches** : les liens pointent vers les pages conservées ; les 8 anciennes adresses ont disparu du sitemap ; les 30 autres fiches démarches répondent toujours (échantillon : transfert-siege, annonce-legale).
- [ ] **Fiches démarches** (échantillon : creation via redirection, transfert-siege, annonce-legale, avocat-partenaire) : la mention « statut : à vérifier » et « validation : Avocat partenaire… » ont disparu ; la ligne affichée est « Mis à jour le [date] ».
- [ ] **Constante EDITORIAL** : Astra confirme qu'elle n'a **pas** été modifiée (le retrait est dans le gabarit, pas dans la donnée interne).
- [ ] **/a-propos** : titre et textes positionnés « création d'entreprise » d'abord ; le mot « facturation » n'apparaît plus qu'en second plan (compter les occurrences : 12 avant, doit chuter nettement).

## 5. Compte de test de l'auditeur
- [ ] Administration : recherche du compte **test-audit-skyvant@example.com** / dossier « TEST AUDIT UX » → **introuvable** (supprimé).
- [ ] Le rapport d'Astra confirme la suppression explicitement, ou signale l'anomalie rencontrée (auquel cas : ne rien forcer, remonter à Wilco).

## 6. Lot P1 — UX/UI
- [ ] **R09 — Menu mobile** (iPhone SE 375 × 667 ou émulation équivalente) : le menu défile jusqu'au dernier lien, la page derrière ne bouge pas, tous les liens sont atteignables et cliquables.
- [ ] **R08 — Bulle IA** : à l'arrivée sur l'accueil (mobile et desktop), la bulle **ne s'ouvre pas toute seule** ; elle ne recouvre ni le bouton « Créer mon entreprise » ni le menu ouvert. Pastille libellée « Aide ». Ouverte à la main : nom « Assistant de Skyvant (IA) », message « Bonjour, je suis l'assistant de Skyvant (IA). Je peux vous aider à créer votre entreprise. », boutons « Poser ma question » / « Parler à une personne » de même taille. Questions proposées sur une page de création : les 4 prévues, dont « Que comprend le prix de 322,56 € ? ». Test question : « Comment créer ma SASU ? » → réponse sur la création (pas sur les factures).
- [ ] **UX-T2 — Tunnel** : le 1er écran annonce « 1 Votre projet → 2 Votre dossier → 3 Signature et paiement → 4 Dépôt et Kbis » + « Vous êtes ici : Votre projet » ; écran d'accueil « Créons votre SASU ensemble » · « 7 questions sur votre projet, environ 5 minutes, sans compte » ; « Étape 11 sur 11 » a disparu de tout le tunnel ; le récapitulatif s'intitule « Votre projet est prêt » avec la ligne « Relisez : vous pouvez tout modifier. Il reste à compléter votre dossier, signer et payer, puis nous déposons. »
- [ ] **R14 — Boutons verts** (premier écran de l'accueil) : vert plein uniquement sur « Créer mon entreprise » (et « Démarrer avec … » / « Continuer » ailleurs) ; « Logiciel de facturation et de gestion », bouton avocat et pastille IA sont en style bordé/secondaire.
- [ ] **R11 — Badge Sérénité** : « Recommandé pour une société » ; « Le plus choisi » a disparu partout.
- [ ] **R05 — /accompagnement** : « Commencer mon dossier » a disparu ; « Créer mon entreprise » mène à la grille des statuts. Page de connexion : lien « Pas encore de dossier ? Commencer sans compte → » présent.
- [ ] **R13 — Page SASU** : carte prix détaillée à droite du titre (même composant que l'accueil) ; tableau des prix avec colonne « Total » (322,56 € / 422,56 €) ; boutons « Démarrer avec Sérénité » et « Démarrer avec Express » sous le tableau. Titre de la page inchangé (question seul/équipe en attente — vérifier qu'Astra ne l'a pas modifié).

## 7. Hors périmètre — vérifier qu'Astra n'y a PAS touché
- [ ] Thème visuel global inchangé (pas de bascule clair/sombre).
- [ ] Aucune règle de remboursement des 99 € écrite sur le site (D4 en attente de Me Nico).
- [ ] Titre principal de l'accueil inchangé (R02 en attente).
- [ ] Articles `economy_articles` toujours en base (affichage retiré, données conservées).
- [ ] Aucun accès Search Console utilisé, aucune propriété ouverte, aucun sitemap soumis.

## 8. Avant mise en ligne (rappel des blocages restants)
- [ ] Date d'ouverture de l'avocat renseignée dans le réglage unique (décision Wilco).
- [ ] Confirmation comptable des montants SCI (greffe 60,38 €, annonce 191 € HT) — réserve D3.
- [ ] Vu-et-validé de Wilco sur la prévisualisation contrôlée (gel des déploiements).
- [ ] Après déploiement seulement : contrôle sitemap à 24 h (pause du générateur) et contrôle Search Console à 4–6 semaines (disparition des /economie/* de l'index) — ce dernier suppose une décision séparée de Wilco sur l'accès.
