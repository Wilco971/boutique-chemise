# Audit Skyvant externe (Hugo Mercier) — 19/12/2026

- E-mail reçu le 19/12/2026 à 12:59 de Hugo Mercier <hugo60625@gmail.com> : « Skyvant – ton audit complet et ton kit de lancement » (Gmail id 1a28e2c05cfa36b9, copie ~/workspace/email/gmail/7527e3a323e9cf2ef74f575606c51a72546635f236fad3df1747eddbf1d04012.md).
- 6 rapports (liens Claude.ai artifacts) : feuille de route de lancement, boîte à outils (5 prompts P0–P4), synthèse 1 page, audit UX/UI (44 recos), audit offre et valeur (31 recos), audit SEO et IA (29 recos).
  - https://claude.ai/artifact/3Tdj7zzbXWtCY4JBZoyYVo
  - https://claude.ai/artifact/B4kvVQQcchWdQpJPuS5gtY
  - https://claude.ai/artifact/EkjAsjJL7N9oXBWmX6oKw8
  - https://claude.ai/artifact/FjWTw7vdLZuj38uqTpUY1Q
  - https://claude.ai/artifact/JFJJHxHXbiie45U4EuN5Ta
  - https://claude.ai/artifact/MuLXX4Z6SHSHXhXREs9zhi
- Revendication prix à vérifier : SASU Sérénité « tout compris » affiché 294,16 € oublierait la TVA de l'annonce légale → réel 322,56 €.
- Dossier de test créé par l'auditeur le 18/12 ~13 h sur skyvant.fr : test-audit-skyvant@example.com / « TEST AUDIT UX » — À SUPPRIMER.
- 6 questions de l'auditeur en attente de décisions Wilco : (1) avocat partenaire (Me Nico : arrivée, nom, barreau, tarif, TVA, accord d'affichage) ; (2) seul ou équipe (formulation) ; (3) numéro de téléphone + horaires (Sérénité promet l'assistance téléphonique) ; (4) prix à valider par le comptable (point TVA ci-dessus) ; (5) orthographe du nom de Wilco (deux formes sur le site) ; (6) accès lecture Search Console (NE RIEN DONNER sans décision explicite de Wilco).
- Ordre de Wilco (19/12 13:01, vocal) : « en fonction de l'analyse de l'audit, tu mettras en place les agents pour réparer ».
- GARDE-FOUS : gel des déploiements Skyvant = AUCUNE modification du site en production sans vu-et-validé de Wilco. Prix, promesses, présentation de l'avocat = décisions de Wilco (+ Me Nico pour le juridique). Travail actuel = extraction, recoupement avec l'état réel, plan de réparation + équipe d'agents prête, bloc de validation unique pour la fin de service (18 h).

## Vérifications de Jean (19/12 ~13:03, détail : verification-prix-et-nom.md)
- PRIX : CONFIRMÉ au centime. Le site affiche « Sérénité 99 € HT — 294,16 € tout compris en SASU » ; la page Tarifs compte l'annonce légale à 142 € HT ; TVA 20 % = 28,40 € → total réel 322,56 € (chiffre exact de Hugo). Même écart mécanique sur Express (394,16 € affichés). Limite : récap de commande non visible sans démarrer un dossier.
- NOM : NON CONFIRMÉ sur les pages publiques — seule forme relevée « Wilco FRANCOIS » (7 pages légales). Pied de page et parcours de commande non vérifiables sans inscription.
- BONUS relevés : (1) mentions légales écrivent une fois « Skyvan » sans le t ; (2) les conditions des prestations (§3) citent encore les ANCIENS tarifs « 70 € Essentielle / 89 € Sérénité » contre 99 € affichés — deuxième incohérence de prix, déjà connue côté code local, confirmée en ligne.
- Extraction des 6 rapports : browser.open insuffisant (pages JS) → 3 tâches navigateur dédiées lancées le 19/12 ~13:02 pour extraction intégrale.

## Extraction SEO + boîte à outils (19/12 ~13:05)
- PDFs archivés : rapport-seo-ia.pdf (audit SEO/IA complet) et boite-a-outils.pdf ; extraction texte : extraction-seo-boite-a-outils.txt.
- Points critiques SEO (priorité 1, avant J-60) : S00 décision indexable vs noindex avant ouverture ; S02 prix (déjà confirmé par Jean) ; S03 branche avocat A ou B à écrire pareil partout ; S04 ARRÊTER le générateur « Économie & IA » (109 pages auto au 18/12, il en produit chaque jour) et retirer ses pages (410) + les liens du pied de page ; S05 doublons de pages par statut (301) ; S06 « statut : à vérifier » affiché sur 37/38 fiches démarches (à retirer, signer les pages) ; S07 page À propos positionnée « facturation » au lieu de « création ».
- Prompts P0–P4 présents dans la boîte à outils (texte intégral dans le PDF).

## Extraction feuille de route + audit offre (19/12 ~13:07)
- PDFs archivés : feuille-de-route.pdf, audit-offre.pdf ; extraction : extraction-feuille-de-route-offre.txt.
- LES 11 DÉCISIONS (bloc à présenter à Wilco) : D1 branche avocat A (signé, fiche validée) ou B (par défaut : « Avocat partenaire : ouverture le [date] » partout) + date ; D2 thème clair ou sombre (test 5 personnes, clair gagne si 4/5) ; D3 total SASU Sérénité corrigé 322,56 € (à faire confirmer par le comptable) ; D4 sort des 99 € si l'avocat reprend le dossier (règle écrite : remboursement carte sous 14 jours) ; D5 numéro + horaires + délai + prénom de la personne qui suit ; D6 visage du fondateur sur /a-propos et réseaux ; D7 Essentielle : Skyvant dépose ou non (le site promet le dépôt, l'art. 2 des conditions dit le contraire — contradiction réelle, notre règle dit : Skyvant dépose toujours) ; D8 retirer « conseil personnalisé inclus » de l'Express (risque conseil juridique) et écrire ce que fait la vérification humaine ; D9 les 4 démarches post-création à ouvrir (transfert de siège, changement de dirigeant, approbation/dépôt des comptes, dissolution) ; D10 une date pour chaque service « Bientôt » ou retrait du menu ; D11 métriques hebdo et qui les lit.
- Plan : 16 semaines en 4 phases (P0 Fondations S1–S2, P1 Confiance S3–S8, P2 Contenu S9–S12, P3 Ouverture S13–S16), démarre quand D1–D11 sont prises et P0 appliqué. Budget 0 €, 4–6 h/semaine.
- Positionnement de l'audit : pilier 1 la personne qui suit jusqu'au Kbis, pilier 2 l'avocat si besoin, pilier 3 le prix total sans abonnement — cohérent avec notre positionnement connu.

## Extraction UX/UI + synthèse (19/12 ~13:09) — extraction complète des 6 rapports terminée
- PDFs archivés : audit-ux-ui.pdf, synthese.pdf ; extraction : extraction-ux-ui-synthese.txt. Les 6 rapports sont maintenant archivés (PDF + extractions texte) dans ce dossier.
- NOM : l'audit avait raison — la synthèse précise : « Wilco FRANCOIS » dans les mentions légales, « François Wilco » sur /a-propos. La vérification de Jean n'avait pas extrait /a-propos sous cette forme ; l'écart est donc CONFIRMÉ par la synthèse (à corriger dans verification-prix-et-nom.md).
- La liste des 11 décisions de la synthèse ajoute par rapport à la feuille de route : la date d'ouverture J elle-même ; la durée du brouillon (24 h actuelles → 30 jours recommandés, avec lien de reprise) ; les « faits de confiance » à réunir avant tout affichage (hébergeur et pays, contact RGPD, prestataire de paiement, médiateur de la consommation — renvoie à notre dossier CM2C non finalisé).
- UX/UI priorité 1 (18 points) : parcours avocat en 5 étapes qui finit sur « Bientôt » (UX-T7), bouton « Être rappelé par l'avocat » qui mène au contact général (R04), menu mobile cassé (R09), bulle IA qui recouvre le bouton et s'ouvre seule (R08), « Étape 11 sur 11 » avant le dossier (UX-T2), total faux (R34), « conseil personnalisé » (R01), téléphone absent (R07).

## Préparation des réparations TERMINÉE (19/12 ~15:13, ordre de Wilco « Commence à le faire »)
Trois lots préparés en lecture seule (aucune modification, aucun déploiement) :
- prep-p0-prix-textes.md : les totaux faux sont CALCULÉS, pas écrits en dur — la correction tient en un point : la ligne annonce légale de forms.ts passe de HT à TTC, et estimate()/feesTotal() propagent partout. Tableau complet vérifié (SASU Sérénité 322,56 €, Express 422,56 €, SCI Sérénité 407,91 €, encart avocat dès 622,56 €) — recoupe exactement les chiffres de l'audit. La copie de référence prix/textes est skyvant-grille/ (grille du 08/12) ; la production complète vit sur le dépôt GitHub privé, pas dans les clones locaux (anciens).
- prep-p1-uxui.md : 12 fiches détaillées + 3 courtes, chacune avant/après avec dépendances. D1 (avocat) bloque 7 fiches, D5 bloque R07, D3/D8 pour prix/Express ; D2 ne bloque rien dans ce lot. Faisables dès validation globale : menu mobile R09, bulle IA R08, « Étape 11 sur 11 » UX-T2, « Skyvan » R10, badge R11, R14.
- prep-p3-seo.md (+ liste-pages-economie-2026-12-19.txt) : sitemap du 19/12 = 196 adresses, 114 pages Économie & IA (le générateur tourne toujours : +2 le 19/12). Mécanisme : agent interne « marketing.press » ; arrêt propre = pause prévue par le code (setAgentStatus 'paused'), couper le budget IA ne suffit pas. « statut : à vérifier » = constante EDITORIAL affichée par le gabarit des fiches (37/38 vérifiées en direct) ; retrait dans le gabarit. Carte 301 des 8 doublons statut fournie.
- NOUVEL ARBITRAGE pour Wilco : Essentielle micro/EI à 0 € sur le site contre 59 € dans l'extrait grille (offers.ts:94) — notre grille publiée dit 0 € ; à confirmer dans le bloc de décisions.
- « Conseil personnalisé » : l'audit le constate en ligne (R01) mais l'extrait grille le liste comme une EXCLUSION — divergence prod/extrait à trancher lors de l'application.
- Prochaine étape : bloc de décisions unique à présenter à Wilco après son service (18 h), puis application via Astra sur le dépôt réel, contrôle de Jean page par page, rien en production sans son vu.

## Bloc VALIDÉ par Wilco (19/12/2026 à 18:01) — paquet d'exécution PRÊT
- Wilco a validé tout le bloc (« je valide tout le bloc »), avec les 3 choix par défaut retenus : **avocat branche B** tant que Me Nico n'a pas confirmé ; **retirer « et téléphone »** tant qu'aucun numéro n'est décidé ; **Essentielle micro/EI à 0 €** (grille publiée, pas les 59 € de l'extrait code).
- Paquet d'exécution produit le 19/12 au soir, dans ce dossier :
  - `prompt-astra-execution-reparations.md` — prompt complet prêt à coller à Astra : lot P0 (prix/textes, tableau des 15 totaux corrigés, article 2 aligné « Skyvant dépose toujours », « conseil personnalisé » retiré, avocat branche B à réglage unique, « Skyvan » corrigé, nom « Wilco FRANCOIS » unifié, suppression du compte de test), puis lot P3 (pause propre de l'agent `marketing.press` via `setAgentStatus 'paused'`, 410 sur les pages Économie, 301 des 8 doublons, retrait de « statut : à vérifier » dans le gabarit, À propos repositionnée création), puis lot P1 (fiches débloquées : R09, R08, UX-T2, R14, R11, R05, R07, R13 structure). Ordre impératif écrit dans le prompt : dépôt réel, **aucun déploiement en production**, livraison pour contrôle de Jean page par page.
  - `checklist-controle-jean.md` — grille de contrôle page par page au retour d'Astra (résultats chiffrés attendus, contrôles transverses, hors-périmètre à vérifier intact, blocages avant mise en ligne : date d'ouverture avocat, confirmation comptable SCI).
- État : **en attente de transmission du prompt à Astra par Wilco**, puis exécution par Astra (branche/prévisualisation), puis contrôle de Jean avec la checklist, puis vu-et-validé de Wilco avant toute mise en ligne (gel des déploiements inchangé). Aucune modification du site, aucun déploiement, aucun accès Search Console à ce stade.
