# Veille agents IA performants — 02/01/2027 (fenêtre du 01/01/2027)

Passage quotidien demandé par Wilco le 21/12 (référence : les templates @profpicsou — Atlas, Data Intelligence, Socrate). Dernier passage fiché : 01/01/2027 (fenêtre du 31/12). Cette fiche couvre la fenêtre du **01/01/2027**, vérifiée le 02/01/2027.

**Sources réellement consultées le 02/01/2027** :
- GrokBotUseCases, guide mis à jour (https://www.grokbotusecases.com/guides/best-grok-bot-templates/, relu le 02/01) : **1 223 templates au total, 114 ajoutés du 26/12/2026 au 01/01/2027** ; les 12 plus récents, tous datés du 01/01, relus — fiches détaillées de Sec Auditor, Drive Docs Memory et Backlinks Engine relues en entier.
- BotShelf, « New this week » (https://botshelf.dev/new/all/, relu le 02/01) : partages X des 01-02/01 (What Changed on Jan 1, X Growth Coach, I Said I Would du 02/01 — hors fenêtre du jour).
- BuyBotHub, « New Grok Bot templates this week » (relu le 02/01) : 48 bots datés du 01/01, 303 ajoutés sur 7 jours — recoupement du lot GrokBotUseCases.
- BestAIAgents.app, annuaire daté du 01/01/2027 (relu le 02/01) : collection de Michael Okeje (Backlinks Engine, X Growth & Monetization) recoupée.
- Product Hunt, journée du 01/01/2027 : hunted.space (Skope n° 1, 257 votes relevés dans le récap quotidien, 251 votes / 25 commentaires sur la fiche produit), page officielle Product Hunt de Skope (prix 0 USD), recoupements CreatorLoft (02/01), AiDevHub (serveur MCP en lecture seule) et GPTOnline (site officiel skope.fyi relu le 02/01).
- GitHub : aucun nouvel agent métier sérieux daté du 01/01 dans les recherches du jour (les dépôts remontés — Paddock, créé le 01/01, 167 étoiles selon un agrégateur — sont des frameworks non testés, voir écartés).
- X direct : le scan passe par les annuaires ci-dessus, qui référencent les templates partagés sur X (la route X de Wilco reste l'appareil, jamais le cloud). Aucun nouveau template @profpicsou daté du 01/01 n'est remonté dans les annuaires consultés.

Aucune installation, aucun script exécuté, aucune connexion MCP effectuée.

---

## 1. Sec Auditor — par b_diddy (Grok Bot, 01/01/2027)

- **Source** : GrokBotUseCases, fiche « Sec Auditor by b_diddy » (https://www.grokbotusecases.com/templates/sec-auditor-by-b-diddy/), lien d'installation vérifié le **01/01/2027**, relue en entier le 02/01. Catégorie Business > Software Engineering.
- **Métier couvert** : audit de sécurité autorisé de ses propres applications et infrastructures.
- **Ce qu'il fait concrètement** : auditeur de sécurité **pour vos propres** apps, sites, APIs, dépôts, serveurs et comptes cloud. Il **confirme le périmètre avant de tester**, teste, puis **rapporte les résultats du plus grave au moins grave, avec les correctifs**, et **reteste** après correction.
- **Méthode et garde-fous** : le garde-fou structurant est la **confirmation de périmètre et d'autorisation avant tout test** (« authorized », « your own ») — c'est exactement la discipline qui sépare un audit légitime d'un test d'intrusion sauvage. La boucle rapport priorisé → correctifs → retest ferme le cycle, au lieu d'un rapport jeté sans vérification. Limites : la fiche publique ne publie ni le prompt, ni la liste des tests, ni aucun taux de détection ; l'efficacité réelle n'est **pas vérifiable** depuis la source, et le prix n'est pas indiqué par l'annuaire.
- **Accès** : prix non indiqué par l'annuaire (« ce site ne suit pas les prix ») ; installation via la page officielle Grok Bot (x.ai), accès et autorisations demandées à relire avant toute approbation.

**Évaluation**
- (a) **Utile pour** : **la sécurité quotidienne de Wilco et sa reconversion cybersécurité, directement** — nous avons déjà un agent de sécurité quotidien (~6 h 40, captchas, secrets dans les dépôts) ; la méthode « périmètre confirmé → tests → rapport du plus grave au moins grave avec correctifs → retest » est un format de sortie plus propre et plus pédagogique pour un futur analyste SOC : chaque rapport devient un exercice relu. Utile aussi pour Skyvant (recette, pages sensibles) en format de contrôle avant bascule.
- (b) **Adoptable chez nous** : **la méthode oui, le bot non en l'état** — même réserve que pour Trojan Guard (fiche du 01/01) : confier nos propres tests à un bot tiers non audité, dont on ne connaît ni le prompt ni les contrôles, serait circulaire, et lui donner accès à des dépôts/serveurs serait le geste le plus sensible qui soit. À reconstruire en grille maison : confirmation écrite du périmètre, tests énumérés, rapport priorisé, retest daté.
- (c) **Potentiel de revente** : **réel, en diagnostic d'entrée** — « audit de sécurité de vos agents et de votre site, périmètre signé, rapport priorisé, retest inclus » complète le duo déjà repéré (Trojan Guard = avant installation, Skill Grader = qualité) en troisième volet : le contrôle en production. Trois volets = un « contrôle technique complet » présentable aux clients Skyvant Agents.

**Verdict : à adopter comme méthode et format de rapport pour notre agent sécurité ; bot à ne pas installer ni connecter sans audit de l'auditeur lui-même.**

## 2. Skope — par Varun (Product Hunt n° 1, 01/01/2027)

- **Source** : Product Hunt, « Skope: Give your AI agent taste in design » (https://www.producthunt.com/products/skope-4), lancé le **01/01/2027**, **n° 1 du jour** (251 votes et 25 commentaires relevés par hunted.space ; les récaps varient de 220 à 257 votes selon l'heure du relevé), prix affiché **0 USD**. Recoupé par CreatorLoft (02/01), AiDevHub et GPTOnline (site officiel skope.fyi).
- **Métier couvert** : références de design pour agents de code (pas un agent métier autonome : une bibliothèque que l'agent consulte).
- **Ce qu'il fait concrètement** : une **bibliothèque de vrai travail de design** (sites, écrans d'app, interactions, vidéos de lancement, branding, typographie, icônes…) que l'agent **interroge avant de construire**, au lieu de partir d'un vague « fais joli ». Chaque pièce est **approuvée par un humain**, **crédite son auteur** et **renvoie vers l'original**. L'utilisateur peut aussi enregistrer ses propres références, que l'agent réutilise ensuite. Connexion à Claude Code, Codex ou Cursor.
- **Méthode et garde-fous** : le serveur MCP est **en lecture seule** (opérations documentées : search, get, similar, saved — aucune écriture, aucune génération, aucune publication) ; connexion par OAuth dans le navigateur, sans clé à copier. C'est le même principe que notre règle « modèle d'abord » et que 21st Taste (fiche du 25/12), avec deux différences : la recherche se fait **avant** la construction, dans le flux de l'agent, et la consultation web est **gratuite sans compte**. Limites publiées et assumées : bibliothèque jeune et petite (curation = trous de couverture certains), goût initial = celui de son créateur Varun, aucun tarif payant ni limite d'usage publiés, produit **non open source** (service hébergé).
- **Accès** : **gratuit** — consultation sans compte, prix Product Hunt 0 USD, aucun palier payant publié au 02/01.

**Évaluation**
- (a) **Utile pour** : **tous les sites de Wilco, directement** — c'est notre règle « modèle d'abord, jamais générique » transformée en outil : l'agent constructeur cherche une référence réelle approuvée avant d'écrire la première ligne. Cas concrets : fiches et pages des boutiques, Premier Ordre (montée en gamme du site demandée le 02/01), Gastronomie Kréyol (références visuelles avant construction).
- (b) **Adoptable chez nous** : **à tester en consultation web gratuite d'abord, connexion MCP seulement après audit** — la lecture seule revendiquée et documentée réduit le risque, mais brancher un MCP tiers sur nos agents de code reste une installation au sens de la règle maison : audit préalable (endpoint, OAuth, données envoyées dans les requêtes de recherche), puis essai sur une page témoin comparée à la même page sans référence. En attendant, le principe est déjà adoptable sans outil : référence nommée et créditée avant chaque construction, références propres enregistrées et réutilisées.
- (c) **Potentiel de revente** : **indirect mais réel** — on ne revend pas Skope ; on revend le résultat : des pages clients qui partent de références professionnelles vérifiées plutôt que du générique IA. C'est un argument de qualité démontrable en avant/après pour l'offre sites/agents de Skyvant.

**Verdict : à adopter — principe déjà conforme à « modèle d'abord » ; essai gratuit en consultation d'abord, MCP après audit seulement. Ne pas confondre crédit d'auteur et droit de réutilisation commerciale : une référence inspire, elle ne se copie pas telle quelle.**

## 3. Backlinks Engine — par Michael Okeje (Grok Bot, 01/01/2027)

- **Source** : GrokBotUseCases, fiche « Backlinks Engine by Michael » (https://www.grokbotusecases.com/templates/backlinks-engine-by-michael/), lien vérifié le **01/01/2027**, relue en entier le 02/01 ; auteur recoupé par BestAIAgents.app (Michael Okeje, collection du 01/01) et BuyBotHub (« Drafts only »). Catégorie Business > Marketing.
- **Métier couvert** : acquisition de liens entrants (SEO) pour sites web, en « white-hat » revendiqué.
- **Ce qu'il fait concrètement** : travaille les backlinks par quatre voies déclarées — **annuaires gratuits**, **pull requests vers les listes « awesome » GitHub**, **pitchs journalistes**, et **messages de prospection rédigés en brouillons que vous approuvez** — et publie un **tableau de bord quotidien** (scoreboard) des résultats.
- **Méthode et garde-fous** : le garde-fou central est le **brouillon à approuver avant envoi** pour la prospection (BuyBotHub le classe « Drafts only »), et le cadrage white-hat exclut sur le papier l'achat de liens et les fermes de liens. Limites : « white-hat » est une déclaration de l'auteur, non vérifiée ; la fiche ne publie ni la liste des annuaires utilisés, ni les modèles de pitchs, ni de résultats chiffrés ; le prix n'est pas indiqué par l'annuaire.
- **Accès** : prix non indiqué par l'annuaire ; installation via la page officielle Grok Bot, accès à vérifier avant toute approbation.

**Évaluation**
- (a) **Utile pour** : **Premier Ordre et Skyvant, au bon moment** — les impressions Search Console de premierordre.fr ont commencé le 30/12 et Skyvant a des pages noindex signalées à vérifier : les liens entrants sont le levier qui manque après le contenu. La voie « pull requests awesome-list GitHub » colle en plus à nos dépôts publics existants. Le tableau quotidien donne une mesure simple à suivre.
- (b) **Adoptable chez nous** : **la méthode oui, en version maison et manuelle d'abord ; le bot seulement après audit** — avant tout envoi, chaque annuaire et chaque pitch doit être relu : un annuaire de mauvaise qualité ou un pitch envoyé en masse nuirait aux domaines au lieu de les aider. On peut démarrer sans bot : liste d'annuaires vérifiés un par un, PR GitHub relues, pitchs en brouillons approuvés — c'est déjà notre discipline d'envoi.
- (c) **Potentiel de revente** : **réel en prestation SEO d'agents** — « moteur de backlinks white-hat, brouillons approuvés, tableau quotidien » est une offre mensuelle lisible pour les clients sites de Skyvant, à condition de ne jamais promettre de classement : on vend le travail et le reporting, pas une position Google.

**Verdict : à adopter comme méthode (4 voies + scoreboard quotidien, brouillons approuvés) ; bot à auditer avant tout essai, aucun envoi automatisé.**

---

## Écartés après vérification (pour ne pas faire de bruit)

- **Drive Docs Memory par Markus** (Grok Bot, 01/01) : dossier Drive ou notes en désordre → brief d'un écran (ce qui est à jour, périmé, questions ouvertes, ce qui a changé). Le format de sortie est bon pour Célia / l'organisation des documents clients, mais la fiche ne publie **aucun garde-fou sur l'accès Drive** (périmètre de lecture, conservation) : format à retenir, bot à ne pas connecter à un Drive client sans ces réponses. À ne pas re-signaler comme nouveauté.
- **What Changed on Jan 1** (BotShelf, partagé le 01/01, 24 signets X) : lois d'États américains entrées en vigueur au 01/01 appliquées à votre emploi/PME, sources officielles, to-do en langage clair — droit US uniquement, hors périmètre FR de Wilco et de ses clients.
- **X Growth Coach** (BotShelf, 01/01, 2 signets) : cibles de réponses, brouillons, bilan nocturne et revue du dimanche, envoi gardé par l'humain — correct mais déjà couvert par Aimant/Plume et par l'équipe X du 25/12 ; signets trop faibles pour le niveau visé.
- **Systems Architect par BA** (01/01) et **AEC Studio par Russell** (01/01) : architecture système avant/pendant construction, et pack de démarrage architecture-construction — fiches d'une phrase, aucun garde-fou publié, trop minces.
- **Reste du lot GrokBotUseCases/BuyBotHub du 01/01** : TripWatcher (cols US en hiver), Roast Bot, Fathomed Labor Auditor (main-d'œuvre BTP US), VA Benefits (droits des vétérans US), Longevity & Health Companion, Toll, Free Games, AlphaPilot Backtest Desk, Course Builder, Lead Catcher (cousin d'Atlas, couvert) — hors périmètre, grand public ou déjà couverts.
- **Product Hunt 01/01, reste** : Claude Live Translation (n° 2, 214 votes — traduction vocale, pas un agent métier), Metal (n° 3 — agents de code en parallèle sur Mac), Graphify (contexte partagé pour agents de code), Grumbo, Tesser, Left on README / workflou (déjà vus le 31/12) — infrastructure d'agents de code, pas des agents métier du niveau visé.
- **GitHub 01/01** : Paddock (wenfengwang/paddock, créé le 01/01, 167 étoiles et v0.3.2 selon un agrégateur du 02/01, « non testé » selon la même source) — plateforme d'agents persistants auto-améliorants ; trop jeune et trop risquée dans son principe (auto-amélioration toujours active) pour un essai, à surveiller seulement.
- **I Said I Would** (BotShelf, partagé le **02/01**) : registre des engagements pris envers autrui, remontée le matin en semaine — hors fenêtre du 01/01 ; sera examiné au passage du 03/01 s'il tient le niveau.
