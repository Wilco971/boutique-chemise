# Veille agents IA performants — 26/12/2026

Passage quotidien demandé par Wilco le 21/12 (référence : les templates @profpicsou — Atlas, Data Intelligence, Socrate). Dernier passage : 25/12 — cette fiche couvre la fenêtre 25 → 26/12.

**Sources réellement consultées le 26/12** :
- GrokBotUseCases, « Friday recap Issue 10 » (http://grokbotusecases.com/blog/friday-recap-2026-12-25/), relu le 26/12 : **109 templates ajoutés du 19 au 25/12, total porté à 1 109** ; marketplace officiel stable à 97 listings, tout le nouveau vient de liens publics x.ai/bot partagés sur X.
- GrokBotUseCases, fiche détaillée « Asia Visual Arbitrage by Jonathan » relue le 26/12 (voir écartés).
- AllGrokBot, « How to build an 8-bot Grok Bot team for your X account » (https://allgrokbot.com/post/how-to-build-an-8-grok-bot-team-for-your-x-account-x8m2k), publié le 25/12, relu le 26/12 : les 8 bots y sont dits vérifiés en ligne le 25/12.
- BotShelf, « New this week » et fiches du 26/12 (Socratic Tutor by Jacob, X Growth Team Builder by temetro, Bot Watchdog by Gaurav Singh du 25/12) : recoupement, voir écartés.
- Product Hunt, journée du 25/12 (classement relu via HuntMonitor, https://huntmonitor.co/day/2026-12-25/) : **Pushary for Partners n° 1 (188 points)**, LangChain raven-1 n° 5 (115 points), Vercel Drives n° 8, Airgen n° 10.
- Pushary : prix et fonctionnement recoupés par le décryptage AiPost du 25/12 (https://www.aipost.tech/2026/12/your-ai-agent-isnt-autonomous-its.html), recherche documentaire assumée par son auteur, chiffres repris de l'éditeur.
- raven-1 : rapport technique LangChain du 16/12 recoupé par plusieurs récaps du 25-26/12 (WeRank, Kongchang, Yushang) — prix, architecture en deux étages et limites concordent.
- GitHub : pas de nouvel agent métier du niveau Atlas/Data/Socrate dans la fenêtre (frameworks Rust/TypeScript déjà connus ou génériques).
- X direct : le scan passe par les annuaires ci-dessus, qui référencent les templates partagés sur X (la route X de Wilco reste l'appareil, jamais le cloud).

Aucune installation, aucun script exécuté. Un résultat de recherche de ce passage n'a pas passé le contrôle de sécurité du navigateur : il n'a été ni suivi ni utilisé ; les vérifications ci-dessous reposent uniquement sur les pages relues directement.

---

## 1. Pushary for Partners — la sonnette d'approbation des agents (n° 1 Product Hunt le 25/12/2026)

- **Source** : Product Hunt du 25/12/2026, **n° 1 du jour avec 188 points et 39 commentaires** (HuntMonitor, relu le 26/12) ; éditeur **RalphNex OÜ** (Tallinn, Estonie, fondée en 2024). Le lancement du 25/12 est la version « Partners » : le même mécanisme, vendu aux entreprises dont les agents demandent le oui de leurs propres clients.
- **Métier couvert** : gouvernance d'agents — l'approbation humaine à distance, là où Lelu (fiche du 24/12) couvrait l'autorisation en amont.
- **Ce qu'il fait concrètement** : il se place entre l'agent et le monde réel. Avant qu'un agent exécute une commande, dépense, envoie un message ou livre du code, une règle écrite une fois répond **allow / deny / ask a human** — la même politique couvre Claude Code, Codex, Gemini CLI et Cursor. Si « ask », une notification arrive sur le téléphone (écran verrouillé), on tape approuver/refuser ; sans réponse, Pushary peut **appeler** la personne. Chaque règle porte un minuteur : à l'expiration, l'agent attend, refuse, escalade ou autorise — **le silence ne devient jamais un oui par accident**, sauf si la règle le dit. Chaque décision tombe dans un **journal append-only** (quoi, qui, combien de temps l'agent a attendu).
- **Méthode et garde-fous** : lecture de fichiers toujours libre, suppression toujours demandée, exemple donné : un remboursement au-delà de 500 passe à un manager. Limites déclarées honnêtement par les relecteurs : les demandes transitent avec la commande à approuver, secrets connus retirés, transcriptions chiffrées/redactées sur la machine, mais l'éditeur dit lui-même que l'incorporation UE ne garantit pas que toutes les données restent dans l'UE et ne revendique aucune certification non obtenue. Le bouton ne supprime pas le tampon en caoutchouc : si la question affichée est incompréhensible, on approuvera quand même.
- **Accès** : **pas de plan gratuit** ; essai 3 jours avec carte demandée d'après les listings recoupés. Agent **9,99 $/mois** (5 000 notifications, app Mac, historique 30 jours), Agent Pro **19,99 $/mois** (illimité, plafond de dépense, 90 jours), Team **59 $/mois** (5 personnes, piste d'audit partagée, 365 jours), Partner Launch **99 $/mois** (5 000 utilisateurs, 25 000 requêtes, SDK/REST/MCP), Growth 299 $, Scale 799 $.

**Évaluation**
- (a) **Utile pour** : le problème exact et répété de Wilco — les cartes d'autorisation qui bloquent les agents quand il n'est pas devant l'écran (conduite, service Ilévia). Un canal unique « approuver/refuser depuis le téléphone, avec journal » répond à une friction documentée chez nous depuis le 18/12. Utile aussi en miroir pour Jauge : le journal append-only est la forme produit de « passage sauté = échec visible ».
- (b) **Adoptable chez nous** : **pas d'installation à ce stade** — aucun plan gratuit, carte exigée pour l'essai, et les demandes d'approbation (donc des commandes d'agents) transiteraient par un tiers estonien sans certification revendiquée. À auditer sérieusement avant tout essai payant décidé par Wilco. Le principe, lui, est adoptable sans l'outil : règles allow/deny/ask écrites par type d'action, silence ≠ oui, journal des décisions.
- (c) **Potentiel de revente** : **fort en cadrage**. La version Partners est littéralement le produit « votre agent demande le oui de votre client avant de dépenser/envoyer » — c'est un argument de vente et un modèle de tarification (par approbation, ~0,4 centime/requête au tarif Partner) pour l'offre Skyvant Agents : vendre l'approbation tracée comme fonction, pas comme contrainte.

**Verdict : à surveiller de près, principe à adopter dans nos règles d'agents ; aucun essai sans audit + décision de Wilco (payant, carte d'essai).**

## 2. L'équipe X en 8 bots — Anatoli Kopadze (Grok Bot, 25/12/2026)

- **Source** : post X d'**Anatoli Kopadze** (@AnatoliKopadze) du 25/12/2026, résumé et vérifié par AllGrokBot le 25/12 (page relue le 26/12). Les 8 bots sont dits **vérifiés en ligne le 25/12** par AllGrokBot, liens officiels à l'appui.
- **Métier couvert** : exploitation complète d'un compte X par une équipe d'agents spécialisés — veille, concurrence, rédaction, ton, vidéo, recherche.
- **Ce qu'elle fait concrètement** : cinq bots du marketplace officiel + trois bots communautaires x.ai/bot, chacun sur UN poste :
  - *X Brief* : brief quotidien court à partir de comptes et sujets choisis, **sans jamais publier à votre place**.
  - *Stalk Bot* : surveille sites concurrents, prix, changelogs, recrutements, newsletters, onboarding et X, sous sa propre adresse de recherche, et signale les changements de positionnement.
  - *Copy Humanizer* : réécrit brouillons, e-mails et pages dans votre voix, **en montrant chaque modification et sans inventer de faits**.
  - *Clip Bot* : découpe une longue vidéo (upload ou lien) en clips courts sous-titrés, avec transcription et horodatages.
  - *last30days* : installe le skill GitHub du même nom et produit un brief sourcé sur 30 jours (Reddit, X, YouTube, TikTok, Hacker News, Polymarket, GitHub, web).
  - *Feedwise* (Calix) : veille les changements d'algorithme X, règles de paiement, tendances de niche et posts concurrents.
  - *X Posting Curator* (PixelRainbow) : chaîne en 3 temps — sourcing (Scout), accroche dans votre voix (Hook), vérification des faits (Receipts).
  - *X Growth & Voice-Learning Coach* (beastnug) : relit les analytiques des dernières 24 h, note les brouillons de 1 à 10 et apprend votre voix au fil du temps.
- **Méthode et garde-fous** : le point fort est la discipline affichée — X Brief et Stalk Bot déclarent explicitement ne jamais publier ni contacter qui que ce soit ; le flux recommandé démarre en **lecture seule**, tout brief/brouillon/clip passe en revue humaine avant mise en ligne. Contexte vérifié : Grok Bot double les limites hebdomadaires jusqu'au 4 janvier (annonce officielle @bot du 22/12).
- **Accès** : bots du marketplace Grok Bot et templates communautaires x.ai/bot ; prix non affichés par l'annuaire — un abonnement donnant accès à Grok Bot reste nécessaire côté xAI.

**Évaluation**
- (a) **Utile pour** : **Premier Ordre sur X, directement** — c'est le découpage que nous avons déjà (Aimant pour la veille virale, Plume pour la rédaction, Cadreur pour la vidéo), mais formalisé en 8 postes nommés avec leurs livrables, plus deux pièces que nous n'avons pas : le *coach qui note les brouillons de 1 à 10 à partir des analytiques des 24 h* et le *brief concurrentiel Stalk Bot* (prix, changelogs, recrutements). Transposable aussi à la veille X quotidienne de Wilco.
- (b) **Adoptable chez nous** : comme **plan d'équipe à recopier, pas comme bots à installer** — la route X de Wilco est l'appareil uniquement, jamais le cloud, et aucun template tiers ne se branche sur le compte @PremierOrdreFR sans audit. En revanche, ajouter à Aimant/Plume les deux livrables manquants (note chiffrée des brouillons, brief concurrentiel hebdo) est faisable avec nos propres agents, sans rien installer.
- (c) **Potentiel de revente** : **réel** — « une équipe d'agents qui fait tourner votre compte X, en lecture seule, vous validez tout » est un pack vendable aux TPE/artisans qui veulent une présence X sans community manager ; le découpage en 8 postes donne la matière d'une fiche d'offre chiffrée par poste.

**Verdict : à adopter comme plan d'équipe pour Premier Ordre (2 livrables à ajouter à Aimant/Plume) ; à vendre comme pack X en lecture seule. Aucune installation sur le compte de Wilco.**

## 3. LangChain raven-1 — le modèle-juge des trajectoires d'agents (Product Hunt le 25/12/2026)

- **Source** : Product Hunt du 25/12/2026, **n° 5 du jour (115 points)** ; modèle mis en ligne le 16/12 par **LangChain Labs**, rapport technique du 16/12 recoupé le 26/12 par plusieurs récaps indépendants concordants.
- **Métier couvert** : évaluation d'agents en production — noter ce qu'un agent a RÉELLEMENT fait, preuves à l'appui. C'est la version « modèle spécialisé » du poste que Jauge (créé le 25/12 chez nous, d'après Bot Grader/Blast Radius) occupe à la main.
- **Ce qu'il fait concrètement** : il lit la **trajectoire** complète d'une session d'agent (messages, appels d'outils, résultats, sous-agents, dans l'ordre) et répond à des questions d'évaluation fermées — oui/non, QCM jusqu'à 16 options, notes jusqu'à 10 niveaux — **plusieurs questions en un seul appel**, en **citant le passage exact** qui justifie chaque réponse. Architecture en deux étages : un petit modèle de projection (70 M de paramètres) lit la trajectoire entière par morceaux de 128 tokens et repère les passages pertinents, puis un modèle de décision (base Qwen3.6-35B-A3B allégée) juge sur ce dossier réduit — d'où des trajectoires gérables **jusqu'à 5 millions de tokens**. Formats acceptés : OpenAI, Anthropic, ATIF, via LangSmith Online Evaluators, OpenRouter ou Vercel AI Gateway.
- **Méthode et garde-fous** : chiffres **auto-rapportés par LangChain, à prendre comme tels** — score interne 77,3 (contre 85,3 pour la meilleure configuration Claude testée par LangChain) sur 23 767 questions issues de 6 agents internes ; **74,8 % seulement des passages cités correspondent aux preuves de référence** : la citation d'évidence est bonne, pas parfaite, et ne dispense pas d'un contrôle humain sur les cas sensibles. Modèle entraîné sans traces clients, annoncé « zero data retention », mais **hébergé uniquement aux États-Unis** — rédhibitoire pour des données soumises à résidence UE. Gratuit dans LangSmith Online Evaluators **jusqu'au 31/12/2026** et variante gratuite sur OpenRouter.
- **Accès** : **0,00075 $ par requête + 0,0025 $ par million de tokens d'entrée** (tokens au-delà de 200 000 facturés à 20 %) ; coût modélisé par LangChain : **1,14 $ pour 1 000 trajectoires**. Fenêtre gratuite jusqu'au 31/12 (voir ci-dessus).

**Évaluation**
- (a) **Utile pour** : **Jauge, directement** — passer l'audit hebdo de la flotte (11 agents + tournées usine) d'un échantillon lu à la main à une notation systématique des trajectoires, chaque verdict pointant son passage source : c'est exactement le contrôle « erreur silencieuse / travail non vérifié » qui a manqué les 23-24/12, à un coût modélisé dérisoire.
- (b) **Adoptable chez nous** : **à tester uniquement sur des trajectoires non sensibles et anonymisées**, pendant la fenêtre gratuite (jusqu'au 31/12), via OpenRouter/LangSmith — jamais sur des transcriptions contenant des données clients Skyvant, à cause de l'hébergement US uniquement. Aucun branchement sur la production sans audit. Le principe « juge spécialisé bon marché + preuves citées » est adoptable dès maintenant dans la méthode Jauge, même sans raven-1.
- (c) **Potentiel de revente** : **moyen mais crédible en appoint** — dans une prestation « audit de flotte » Skyvant (voir fiche du 25/12), une notation de trajectoires chiffrée et sourcée rend l'audit mesurable et renouvelable chaque semaine, donc vendable en abonnement de suivi plutôt qu'en one-shot.

**Verdict : à tester en gratuit avant le 31/12 sur données anonymisées seulement ; principe à intégrer à Jauge. Aucune donnée client, aucun branchement production sans audit.**

---

## Écartés après vérification (pour ne pas faire de bruit)

- **Asia Visual Arbitrage — par Jonathan** (Grok Bot, 25/12, fiche GrokBotUseCases relue le 26/12) : repère les formats visuels qui cartonnent sur le X chinois/japonais/coréen et les transforme en plans de reconstruction en anglais pour créateurs/marketeurs. Sujet en plein dans le périmètre d'Aimant, mais fiche d'**une phrase, aucun garde-fou publié, prix non indiqué** (« ce site ne suit pas les prix ») : **à surveiller**, pas à retenir ce jour.
- **Socratic Tutor — par Jacob** (BotShelf, publié le 26/12) : tuteur socratique en 4 phases visant 4/5 de maîtrise (5/5 sur les fondamentaux). Sérieux sur le papier, mais c'est le poste de **Socrate, déjà chez nous** depuis le 21/12 : doublon, à ne pas re-signaler.
- **X Growth Team Builder — par temetro** (BotShelf, publié le 26/12) : audite un compte X et construit une équipe de 3 bots (Trend Scout, Account Analyst, Content Lead) en chat de groupe partagé, alertes tendances 24/7. Même sujet que le candidat n° 2, en moins documenté : couvert par lui.
- **Bot Watchdog — par Gaurav Singh** (Grok Bot, 25/12) : audite la flotte pour ratés silencieux, exécutions échouées, travail non vérifié et gros consommateurs, + revues de terrain de 7 jours. Cousin direct du duo Bot Grader/Blast Radius retenu le 25/12 et déjà décliné en Jauge : à ne pas re-signaler séparément.
- **Product Hunt 25/12, reste du plateau** (Vercel Drives, stockage de fichiers persistant pour agents ; Airgen, équipes d'agents auto-améliorantes dans son propre cloud ; Bun 1.5, Neutrino-2) : infrastructure ou modèles, pas des agents métier du niveau Atlas/Data/Socrate.
- **Reste du lot GrokBotUseCases du 19-25/12** (109 templates : Parks, Middle-earth Reread Club, Chief Engineer métiers du bâtiment US, Sponsor & Media Kit Bot, Homepage Lead Qualifier…) : loisirs, calibrés US, ou déjà couverts par les agents maison.
