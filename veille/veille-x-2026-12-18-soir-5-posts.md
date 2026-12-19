# Veille X — 5 publications partagées par Wilco le 18/12/2026 au soir

Synthèse et applications par projet (textes lus intégralement via le navigateur le 18/12/2026).

## 1. @yanisbkl_ — Stratégie Meta Ads 0 → 4 000 €/jour (produit skincare)

Structure exacte (détails donnés par l'auteur dans ses réponses) :
- **Testing** : 1 campagne CBO, 100 €, ~72 h. 2 ad sets séparés : un images, un vidéos (pour laisser l'algorithme répartir). 10 vidéos + 20 images testées, plusieurs angles marketing. Budget de testing indexé sur son CPA break-even.
- **Scaling** : après 2 à 3 semaines, CBO de scaling qui démarre à 300 €/jour, structure Broad / Lookalike / Interest, 2 ad sets par angle gagnant, 4 à 5 créas par ad set. Montée progressive : +20 % de budget par jour, pendant 10+ jours.
- Preuve : capture 4 085,44 € de ventes sur la journée du 18/12/2026.

**Application** : playbook de lancement publicitaire prêt pour CurveSonnet (et la future marque skincare, et GUMBOUM ensuite). Rien à dépenser maintenant : la boutique n'est pas ouverte. Détail dans `~/workspace/ecommerce-1688/strategie-meta-ads-lancement.md`.

## 2. @jonasstaben — Refonte CRO d'une marque de compléments (HealthyCell)

8 changements sur la fiche produit, psychologie à l'appui :
1. La barre du haut vend l'offre de la page (ex. « 3 achetées = -10 % + -15 % en abonnement »), pas un quiz ou autre chose.
2. Miniatures de galerie au lieu de points (on voit ce qu'on va swiper).
3. Note chiffrée « 4,77 — basé sur 1 157 avis » : une preuve, pas une décoration.
4. Une ligne sous le titre qui dit ce que le produit fait.
5. Trois bénéfices en puces AU-DESSUS du prix.
6. Aucun prix sur le bouton (« Ajouter au panier »), garantie satisfait/remboursé juste en dessous.
7. Un avis d'acheteur vérifié avec photo, juste sous le bouton.
8. UN seul chemin d'achat (le second bouton d'achat rapide a été supprimé).
Panier : barre de progression vers le palier de remise suivant (« plus qu'1 boîte pour -5 % »), remises par quantité visibles, proposition d'abonnement -15 % dans le panier, un seul cross-sell.

**Application** : écarts à intégrer au gabarit fiche produit standard (Mellow) — voir les ajouts dans `~/workspace/ecommerce-1688/modeles-pdp-a-copier.md`. Directement utile pour GUMBOUM (compléments, abonnement -15 % = modèle de la marque analysée), CurveSonnet et Wilcozy.

## 3. @flasheurinvest — Google Finance gratuit sur iPhone + mécanique mot-clé

Google Finance est disponible gratuitement sur iOS partout dans le monde : comparaisons d'actions, questions à l'IA (« pourquoi Nvidia a chuté ? »), analyse de portefeuille par capture ou fichier Excel, résumé matinal, « missions » récurrentes, Deep Search (rapport complet sur une action), plan d'investissement généré — 0 €/mois.
Sa mécanique : le post X renvoie vers son reel Instagram ; le guide PDF part en DM contre un commentaire « GOOGLE » sous le reel (47 commentaires relevés le 18/12).

**Application Premier Ordre** : (a) sujet de contenu tout trouvé pour les débutants (« Google Finance devient ton analyste gratuit ») avec notre mécanique CHECKLIST ; (b) le renvoi croisé X → Instagram pour concentrer les commentaires là où le mot-clé se collecte. Aussi utile à Wilco lui-même pour suivre ses positions.

## 4. @gusmoliner — Sam Altman : des entreprises de 10 personnes à 1 milliard

Citation d'Altman (vidéo 22 s) : l'IA rend possible le fondateur solo et les micro-équipes valorisées 1 milliard ; « le garçon le plus chanceux de l'histoire » à 22 ans aujourd'hui.
**Application** : c'est le modèle d'exploitation de Wilco (Skyvant + agents) — angle de contenu possible pour Premier Ordre/X perso, et validation du cap. Le post cité (guide « GPT-6.3 Astra » de @angeldot_) contient 3 gabarits de prompts réutilisables (audit, planification, recherche) pour les prompts Astra de Wilco.

## 5. @kobaHUB — « 30 skills GPT-6.3 Astra » ⚠️ À VÉRIFIER, RIEN INSTALLÉ

Liste de dépôts GitHub de « skills » pour agents IA (3D/Blender, vidéo, design, finance, code). Points d'attention :
- Les posts 4 et 5 parlent d'un modèle « GPT-6.3 Astra » d'OpenAI : **non vérifié** à ce stade, ton de contenu d'engagement ; à ne pas prendre pour une annonce officielle (veille IA à confirmer).
- Règle de Wilco : aucun code tiers installé/exécuté sans sa décision + passage de l'agent Sécurité. **Rien n'a été installé.**
- Dépôts notés pour évaluation ultérieure éventuelle : blender-skills (workflows Blender — lien avec la 3D CurveSonnet/GUMBOUM), remotion-best-practices et hyperframes (vidéo programmatique — lien avec les Reels Premier Ordre), frontend-design / design-taste-frontend.

## Évaluation des 3 dépôts (lecture seule, 18/12/2026 au soir — rien installé)

- **EL4CTEO/blender-skills** (~6 700 étoiles, MIT, créé oct. 2026, actif) : vrai pack de 28 workflows Blender pour agents + scripts Python. Un scan tiers signale un `rm -rf` dans le script d'installation → **à tester plus tard, après audit sécurité**, sur la machine Blender uniquement, en sélectionnant les seuls skills utiles (core, scene-setup, asset-qa). **Statut 18/12/2026 (23 h 15) : BLOQUÉ — dépôt cloné en zone d'audit (`~/workspace/skills-audit/`) mais le résultat du clonage a déclenché un contrôle de sécurité « risque d'exécution » du système : audit et installation suspendus, en attente d'une confirmation explicite de Wilco pour traiter ce contenu tiers.**
- **remotion-dev/skills** (~9 600 étoiles, dépôt OFFICIEL de l'équipe Remotion, ~1,1 M d'installations) : bonnes pratiques Remotion en format skill, contenu surtout documentaire → **à tester plus tard, premier choix pour produire les Reels Premier Ordre en vidéo programmatique** (graphiques animés + sous-titres automatiques). Vigilance : licence Remotion gratuite pour petites structures, payante au-delà de certains seuils — à vérifier le moment venu. **Statut 18/12/2026 (23 h 15) : BLOQUÉ — même contrôle de sécurité que ci-dessus ; cloné en zone d'audit, ni audité ni installé, en attente de confirmation explicite de Wilco.**
- **heygen-com/hyperframes** (~107 000 étoiles, Apache 2.0, HeyGen) : vrai framework HTML→MP4, mais jeune (v0.10), hype marketing forte, pente commerciale (Studio par crédits) et redondant avec Remotion → **référence seulement**, à réévaluer dans quelques mois.

## 6. @wuyi_ai — « Dashboard Design Skill » (lien envoyé par Wilco à 23 h 07)

Post d'un compte chinois d'outils IA présentant une skill open source pour agents de code (Claude Code, Codex, Cursor) : concevoir des tableaux de bord propres et honnêtes, distillée de 127 dashboards en production. Points forts : affichage honnête des données (pas de « -100 % » rouge alarmiste quand on passe de 1 vente à 0), normes graphiques (échelles, couleurs, cartes KPI), et auto-contrôle par captures d'écran sur 3 largeurs (ultra-large, desktop, mobile). Dépôt : github.com/abdiraimov-otabek/dashboard-design-skill — MIT, ~1 600 étoiles, 120 forks, 23 commits.
**Application possible** : les back-offices de Wilco construits par des agents (Admin Figélia, tableau de bord partenaires Skyvant, Mes Heures). **Statut 18/12/2026 (23 h 15) : BLOQUÉ — dépôt cloné en zone d'audit (`~/workspace/skills-audit/`), mais le clonage a déclenché un contrôle de sécurité « risque d'exécution » du système : ni audité ni installé, en attente d'une confirmation explicite de Wilco pour traiter ce contenu tiers.**
