# Veille agents IA performants — 01/01/2027

Passage quotidien demandé par Wilco le 21/12 (référence : les templates @profpicsou — Atlas, Data Intelligence, Socrate). Dernier passage fiché : 28/12/2026. Passages des 29-31/12 non fichés pendant la pause des routines (reprise le 31/12 à 11 h 27) — cette fiche couvre en priorité la fenêtre du 31/12/2026, vérifiée le 01/01/2027, sans prétendre rattraper tout l'intervalle.

**Sources réellement consultées le 01/01/2027** :
- GrokBotUseCases, guide mis à jour le 31/12/2026 (https://www.grokbotusecases.com/guides/best-grok-bot-templates/, relu le 01/01) : **1 190 templates au total, 101 ajoutés du 25 au 31/12/2026** ; les 12 plus récents, tous datés du 31/12, relus — fiches détaillées de Trojan Guard, Skill Grader et Outreach Scout relues en entier.
- AllGrokBot, « How to build a coordinated 10-Bot Grok Bot team for 2027 » (https://allgrokbot.com/post/how-to-build-coordinated-10-grok-bot-team-2027-drafting-to-privacy-r8v4n), source publiée le 31/12/2026, relu en entier le 01/01 ; post X d'origine d'Anatoli Kopadze du 31/12 cité par l'article.
- BotShelf, « New this week » (relu le 01/01) : partages X du 31/12 recoupant le lot GrokBotUseCases (Claude Code to Grok Build Migration Planner, foibot, CHIEF, etc.).
- Product Hunt, journée du 31/12/2026, via deux récaps relus le 01/01 (startupcorners.com, digests des 31/12/2026 et 01/01/2027) : Left on README, workflou, GitHub Copilot Automations for JetBrains, 0security (177 votes), Firecrawl People Search (232 votes) — aucun agent métier du niveau visé, voir écartés.
- GitHub, recherche de frameworks d'agents de décembre 2026 : Omega (Future AGI, créé le 10/12, déjà hors fenêtre) et AgentLoom — aucun nouvel agent métier sérieux daté du 31/12.
- X direct : le scan passe par les annuaires ci-dessus, qui référencent les templates partagés sur X (la route X de Wilco reste l'appareil, jamais le cloud).

Aucune installation, aucun script exécuté.

---

## 1. Équipe coordonnée de 10 bots pour 2027 — Anatoli Kopadze (X, 31/12/2026)

- **Source** : Anatoli Kopadze (@AnatoliKopadze), post X du **31/12/2026** partageant 10 cartes de bots conçus pour travailler ensemble ; synthèse AllGrokBot du 31/12, relue en entier. **Ce n'est ni un template officiel xAI, ni le même lot que l'équipe X en 8 bots du 25/12** (fiche du 26/12) ni que le lot du 18/12 : la nouveauté est l'**équipe emboîtée** — un coordinateur distribue, des bots produisent, un relecteur indépendant contrôle, un coach revoit la performance de l'équipe chaque semaine.
- **Métier couvert** : orchestration d'une équipe d'agents métier (direction de cabinet, production, veille, audit).
- **Ce qu'elle fait concrètement** : **Autopilot** (prépare réponses, notes, documents promis et suivis dans une file courte à approuver, approbation valable pour le seul élément choisi) ; **Chief of Staff** (trie l'entrée non triée — traiter, déléguer, demander, abandonner — selon les objectifs du trimestre) ; **YapBot** (apprend le style d'écriture par destinataire, brouillons non envoyés) ; **Night Researcher** (une question par nuit, sources originales **dont une source dissidente**, réponse du matin avec niveau de confiance) ; **Content Desk** (une idée → brouillons de la semaine en plusieurs formats, chiffres sourcés vérifiés, revue hebdomadaire) ; **Stalk Bot** (suit sites, annonces, offres d'emploi et avis des concurrents choisis, ne signale que le nouveau pertinent) ; **Blind Auditor** (relit le travail fini d'un autre bot **sans savoir qui l'a produit**, signale erreurs et points incertains, **ne modifie pas** le travail) ; **Deal Hunter** (compare le coût total, port et taxes inclus, alerte **sans acheter**) ; **Ghost** (cherche vos coordonnées chez les courtiers en données, prépare les demandes de retrait à valider) ; **Coach** (revoit chaque semaine les retours sur les autres bots, propose **une** correction, la teste, propose de mettre en pause les routines peu utiles).
- **Méthode et garde-fous** : séparation producteur / relecteur aveugle, approbation par élément (jamais globale), publication gardée par l'humain (Content Desk), alerte sans achat (Deal Hunter), relecture sans droit de modification (Blind Auditor). AllGrokBot rappelle les recommandations de la documentation officielle Grok Bot : commencer par **deux bots** (un producteur + un relecteur), drafts d'abord, approbation exigée avant envoi, achat, suppression ou publication ; chaque routine programmée consomme de l'usage.
- **Accès** : blueprints publiés sur X (gratuits à lire) ; l'exécution passe par un compte Grok Bot — prix non indiqué dans les sources consultées.

**Évaluation**
- (a) **Utile pour** : **l'usine IA Skyvant et Jauge, directement** — c'est notre architecture (file de tâches, relecture croisée, rapport) décrite en 10 rôles nets. Deux rôles à copier tels quels dans nos chartes : **Blind Auditor** (relecture aveugle, sans nom de l'auteur, sans droit d'édition — plus propre que notre relecture croisée actuelle, qui sait qui a produit) et **Coach** (une seule correction par semaine, testée, + mise en pause des routines inutiles — réponse directe au risque de routines qui tournent pour rien).
- (b) **Adoptable chez nous** : **la méthode oui, aucun bot à installer** — ce sont des blueprints de prompts d'un créateur indépendant, non vérifiés comme templates officiels ; on reconstruit les deux rôles dans nos propres chartes, sans importer de bot tiers ni connecter de compte.
- (c) **Potentiel de revente** : **fort en cadrage** — « une équipe d'agents coordonnée, avec relecteur aveugle et coach hebdomadaire » est exactement l'argument qui distingue une offre Skyvant Agents sérieuse d'un bot unique : le client achète un système contrôlé, pas un gadget.

**Verdict : à adopter comme méthode (Blind Auditor + Coach dans les chartes de l'usine / Jauge). Aucune installation.**

## 2. Trojan Guard — par Chris (Grok Bot, 31/12/2026)

- **Source** : GrokBotUseCases, fiche « Trojan Guard by Chris » (https://www.grokbotusecases.com/templates/trojan-guard-by-chris/), lien d'installation vérifié le **31/12/2026**, relue en entier le 01/01. Catégorie Business > Software Engineering.
- **Métier couvert** : audit de sécurité préalable à l'installation d'outils d'agents.
- **Ce qu'il fait concrètement** : on lui envoie **paquets, code GitHub ou skills d'agents avant de les installer** ; il cherche **contrefaçons, malwares cachés et injections de prompt**, puis **attend que l'utilisateur tape APPROVED**.
- **Méthode et garde-fous** : le garde-fou central est la porte explicite « APPROVED » tapée par l'humain après l'analyse — rien ne s'installe sur un simple feu vert implicite. Limites : la fiche publique ne publie ni le prompt, ni la liste des contrôles, ni de taux de détection ; l'efficacité réelle n'est donc **pas vérifiable** depuis la source.
- **Accès** : prix non indiqué par l'annuaire (« ce site ne suit pas les prix ») ; installation via la page officielle Grok Bot, accès à vérifier avant tout approbation.

**Évaluation**
- (a) **Utile pour** : **la règle maison de Wilco — aucune skill ni aucun outil tiers sans audit préalable** (règle appliquée depuis l'alerte skills de décembre). Le concept valide notre procédure et la rend vendable comme étape nommée.
- (b) **Adoptable chez nous** : **le principe oui, le bot non en l'état** — confier l'audit d'un code suspect à un bot tiers non audité, dont on ne connaît ni le prompt ni les contrôles, serait circulaire. À reconstruire en check-list d'audit maison (provenance, scripts d'installation, accès fichiers/réseau, injection de prompt) plutôt qu'à installer.
- (c) **Potentiel de revente** : **réel en prestation d'entrée** — « audit de vos agents et skills avant mise en production » est une première marche crédible pour les clients Skyvant Agents, à condition de livrer une grille de contrôles explicite, ce que ce bot ne publie pas.

**Verdict : à surveiller ; principe (porte APPROVED explicite) à intégrer à notre procédure d'audit, bot à ne pas installer sans audit de l'auditeur lui-même.**

## 3. Skill Grader — par Shayan (Grok Bot, 31/12/2026)

- **Source** : GrokBotUseCases, fiche « Skill Grader by Shayan » (https://www.grokbotusecases.com/templates/skill-grader-by-shayan/), lien vérifié le **31/12/2026**, relue en entier le 01/01. Même auteur que Site Persona Tester (fiche du 25/12).
- **Métier couvert** : évaluation qualité d'une skill d'agent.
- **Ce qu'il fait concrètement** : note une **skill, un dossier ou un dépôt GitHub de skills de 0 à 100 (grade A à F)**, produit une **liste de corrections**, et **signale les skills en double ou qui se recouvrent**.
- **Méthode et garde-fous** : **lecture seule, n'installe rien** — c'est écrit noir sur blanc dans la fiche, et c'est le bon défaut pour un outil d'évaluation. Limites : grille de notation non publiée dans la fiche ; on ne sait pas quels critères font le score.
- **Accès** : prix non indiqué par l'annuaire ; installation via la page officielle Grok Bot.

**Évaluation**
- (a) **Utile pour** : **le parc de skills de Wilco** (skills système + custom-skills qui s'accumulent) — la détection de doublons/recouvrements est un vrai besoin d'hygiène, et un score + liste de corrections donne à Jauge un format de sortie tout prêt pour son audit hebdomadaire.
- (b) **Adoptable chez nous** : **le format oui (score, grade, fix list, doublons), l'outil seulement après audit** — lecture seule revendiquée, mais la revendication vient de la fiche d'annuaire, pas d'un code relu ; aucune installation ce jour.
- (c) **Potentiel de revente** : **complémentaire de Trojan Guard** — sécurité (Trojan Guard) + qualité (Skill Grader) = un « contrôle technique d'agents » en deux volets, présentable en diagnostic payant avant toute prestation d'installation chez un client.

**Verdict : à adopter comme format d'audit pour Jauge (score + corrections + doublons) ; outil à auditer avant tout essai.**

---

## Écartés après vérification (pour ne pas faire de bruit)

- **Outreach Scout par Track** (Grok Bot, 31/12) : trouve projets et partenaires, collecte un contact, rédige un premier message « vous n'avez qu'à cliquer pour envoyer » — cousin direct d'Atlas maison, sans garde-fou publié au-delà du clic d'envoi ; couvert, pas de re-signalement futur comme nouveauté.
- **Invest Tracker par CosmosMapper** (31/12) : suivi multi-courtiers actions/ETF/crypto avec page interactive et what-if — Data Intelligence couvre déjà ce périmètre pour Premier Ordre ; fiche trop courte pour juger des garde-fous financiers.
- **Claude Code to Grok Build Migration Planner par Brian** (31/12) : aide à la migration Claude Code → Grok Build, brouillons à approuver, plan par étapes avec retour arrière — utile en théorie pour l'usine, mais Grok Build n'est pas notre plateforme et Wilco n'y a pas d'abonnement ; pas d'adoption.
- **Product Hunt 31/12, reste** : 0security (agents open source qui trouvent et corrigent des failles, 177 votes — infrastructure sécurité, pas un agent métier), Firecrawl People Search (232 votes — recherche de personnes dans ChatGPT/Claude, hors périmètre et sensible côté données personnelles), Left on README / workflou / Copilot Automations for JetBrains (outillage d'agents de code, déjà couvert), Gabriel Operator 4.0 (12 votes) et Brandy Agents (6 votes) — scores trop faibles et fiches trop minces pour le niveau visé.
- **GitHub décembre, rappels hors fenêtre** : Omega / Future AGI (créé le 10/12, 6 275 étoiles relevées le 26/12 par une source secondaire) — framework, déjà ancien dans la fenêtre du jour ; AgentLoom (9 étoiles) — recherche personnelle, trop petit.
- **CHIEF / Bot Fleet Manager / Bot Factory (BotShelf, 30-31/12)** : cousins des candidats 1 et des écartés des 25-26/12 (Bot Grader, Bot Watchdog) — orchestration de flotte déjà couverte par le candidat 1.
