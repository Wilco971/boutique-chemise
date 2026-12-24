# Veille agents IA performants — 24/12/2026

Passage quotidien demandé par Wilco le 21/12 (référence : les templates @profpicsou — Atlas, Data Intelligence, Socrate). Dernier passage : 22/12 ; les routines du 23/12 n'ont pas tourné (limite d'utilisation Muse, réinitialisation le 24/12 à 11 h 02) — cette fiche couvre donc la fenêtre 22 → 24/12.

**Sources réellement consultées le 24/12** :
- GrokBotUseCases, « Best Grok Bot Templates » (https://www.grokbotusecases.com/guides/best-grok-bot-templates/), relu le 24/12 : **97 templates ajoutés du 17 au 23/12, 1 077 au total** ; les 12 plus récents datent des 22-23/12.
- GrokSearcher, « New Grok Bot Templates & Agents This Week » (https://www.groksearcher.com/agents/new) : toujours la mise à jour du 21/12 (107 ajoutés, 410 au total) — pas de nouveau lot depuis le passage du 22/12.
- GrokBotWiki, « New Grok Bots in December 2026 » : 132 listés, vérifié le 24/12 — recoupement, rien de plus sérieux que le lot GrokBotUseCases.
- BotShelf, « New this week » (https://botshelf.dev/new/) : partages X des 22-23/12 (Change Advisory Bot, DOGE, AI Pareidolia Check…) — corrects mais génériques, voir écartés.
- Documentation officielle OpenAI (developers.openai.com, guides Agents API) pour le candidat n° 1.
- Site officiel lelu-ai.com pour le candidat n° 2 (prix recoupés par l'article GPTOnline du 24/12, qui déclare les avoir vérifiés sur le site officiel).
- GitHub : `amikloskovacs/agent-skills-advent` revérifié (voir écartés), `jeffweisbein/openclaw-starter-kit` v2.8 du 23/12 (voir écartés).
- Product Hunt (listes des 23/12 via hunted.space et récaps du 23-24/12) : Lelu (candidat n° 2) ; le reste de la journée est de l'infrastructure autour des agents, pas des agents métier du niveau visé.
- X direct : pas de nouveau constat ce passage ; le scan passe par les annuaires ci-dessus, qui référencent les templates partagés sur X (liens d'installation vérifiés le 23/12 par GrokBotUseCases).

Aucune installation, aucun script exécuté.

---

## 1. Agents préconstruits OpenAI — Code Review, CI Diagnosis, Security Review (Agents API, 23/12/2026)

- **Source** : OpenAI, documentation officielle de l'Agents API (bêta publique) — guides « Configuring Agents », « CI diagnosis agent » et « Security review agent » sur https://developers.openai.com/api/docs/guides/agents-api/configuration ; annonce relayée le 23/12 par OpenAI Developers sur X, recoupée par trois récaps indépendants du 23-24/12.
- **Métier couvert** : revue de code / qualité logicielle — trois agents d'ingénierie distincts.
- **Ce qu'ils font concrètement** : ce sont les versions publiques des agents internes d'OpenAI.
  - *Code review* (`openai-code-review-v1`) : compare le commit de tête d'une PR à sa base de fusion, retrace appelants et tests, classe les régressions potentielles.
  - *CI diagnosis* (`openai-ci-v1`) : reçoit un dépôt + l'ID d'un run GitHub Actions terminé, récupère les logs, isole la **première** erreur pertinente, vérifie si elle apparaissait dans les runs antérieurs, et recommande les prochaines vérifications.
  - *Security review* (`openai-security-v1`) : examine un diff sous l'angle de l'accessibilité du code modifié (qui peut l'atteindre, quel nouvel accès, quelles protections restent), cite le code à l'appui et signale les preuves manquantes.
- **Méthode et garde-fous** : **lecture seule stricte** — accès GitHub via un jeton fin (fine-grained) en lecture seule, stocké dans le coffre (vault) de l'Agents API, périmètres distincts par agent (Contents seul pour Security, Contents + Actions pour CI, Contents + Pull requests pour Code review) ; aucun sandbox par défaut mais **aucun pouvoir d'écrire, fusionner, approuver ou relancer un job** ; chaque réglage (modèle, instructions, outils, sous-agents parallèles) peut être surchargé pour une session sans modifier le template publié. Limite honnête : OpenAI ne publie **aucun chiffre de précision** — la qualité réelle n'est pas démontrée.
- **Accès** : bêta publique de l'Agents API ; pas de prix propre aux templates annoncé, facturation API standard d'OpenAI.

**Évaluation**
- (a) **Utile pour** : le développement de Skyvant et de Premier Ordre (dépôts GitHub actifs, revues de PR et échecs CI récurrents) — un relecteur indépendant, en lecture seule, avant tout déploiement.
- (b) **Adoptable chez nous** : oui, prudemment — périmètre lecture seule exemplaire, jeton par dépôt, à tester d'abord sur **une** PR déjà relue à la main pour comparer le rapport à notre propre revue avant tout usage régulier. Aucun accès d'écriture à lui donner.
- (c) **Potentiel de revente** : moyen en direct (clientèle technique uniquement), fort en crédibilité — « nos revues utilisent les mêmes gabarits que les équipes d'OpenAI » est un argument pour l'offre « outil IA accompagné » de Skyvant, à condition de ne pas promettre une qualité qu'OpenAI lui-même ne chiffre pas.

**Verdict : à adopter (en test comparatif, lecture seule), à surveiller côté qualité.**

## 2. Lelu — moteur d'autorisation / garde-fous pour agents (Product Hunt, 23/12/2026)

- **Source** : lancement Product Hunt du 23/12/2026 ; site officiel https://lelu-ai.com/ relu le 24/12 ; prix recoupés sur le site officiel par GPTOnline (article du 24/12).
- **Métier couvert** : contrôle d'autorisation des agents — ce n'est pas un agent métier, c'est la couche qui décide ce qu'un agent a le droit de faire.
- **Ce qu'il fait concrètement** : un moteur open source placé entre l'agent et ses outils. Avant **chaque** appel d'outil, l'agent demande une autorisation ; Lelu répond par l'une de quatre décisions : **autoriser**, **refuser**, **mettre en pause pour revue humaine**, ou **réacheminer vers une alternative plus sûre** (ex. déployer en staging plutôt qu'en production). Hooks fournis pour Claude Code et Codex, SDK TypeScript/Python/Go et serveur MCP pour les agents maison ; démarrage en mode « shadow » (enregistre seulement, ne bloque rien) avant d'activer le blocage.
- **Méthode et garde-fous** : politiques écrites comme du code (YAML, Rego, Cedar ou CEL), vérifiées dans le moteur et **pas dans le prompt** — l'agent ne peut pas négocier une politique qu'il ne voit pas ; décision combinant identité, politique, **niveau de confiance déclaré par l'agent** (seuils : ≥ 0,90 autorisé, 0,70-0,89 revue, 0,50-0,69 lecture seule, < 0,50 refusé) et filtrage anti-injection de prompt dans les entrées ; chaque décision part dans un journal d'audit signé avec identifiant de trace. Limite déclarée : Lelu conseille/décide, c'est l'agent qui doit obéir à la décision ; les approbations Slack du cloud hébergé sont encore « à venir » (disponibles en auto-hébergé).
- **Accès** : auto-hébergé **gratuit pour toujours, licence MIT, appels illimités, sans compte** ; cloud hébergé : gratuit jusqu'à 1 000 appels/mois, puis 20 $/mois (100 000 appels) et 99 $/mois (1 000 000), agents et sièges illimités sur tous les plans.

**Évaluation**
- (a) **Utile pour** : toute l'équipe d'agents maison de Jean (Skyvant, Premier Ordre) — c'est la formalisation technique de nos règles actuelles (validation avant envoi/dépense/production, journal de ce qui a été décidé).
- (b) **Adoptable chez nous** : **à auditer avant tout essai** — open source MIT et auto-hébergeable, donc auditable ; essai uniquement en mode shadow sur un agent non sensible, jamais installé à l'aveugle ni branché d'emblée sur un outil qui envoie ou paie.
- (c) **Potentiel de revente** : **fort**. Pour vendre des agents à des PME, l'objection n° 1 est « et s'il fait une bêtise ? » — une couche d'autorisation avec revue humaine et journal d'audit signé est exactement la réponse chiffrable dans l'offre Skyvant Agents (490 € HT + 59 €/mois et au-delà).

**Verdict : à auditer puis tester en mode shadow ; argument de vente immédiat pour l'offre agents.**

## 3. The HR Guy — par Ken (Grok Bot template, 23/12/2026)

- **Source** : GrokBotUseCases, page template dédiée (https://www.grokbotusecases.com/templates/the-hr-guy-by-ken/), lien d'installation officiel vérifié le 23/12/2026 ; listé parmi les 12 templates les plus récents de l'annuaire (1 077).
- **Métier couvert** : back-office RH pour très petites entreprises.
- **Ce qu'il fait concrètement** : assistant RH pour dirigeants de petites structures de **2 à 10 salariés payés à l'heure** : intégration des nouveaux (onboarding), formation, checklists par site/établissement, et circuit d'approbations avec **escalade à 48 heures** quand une décision n'arrive pas.
- **Méthode et garde-fous** : périmètre assumé et étroit (petites équipes horaires, pas de RH généraliste) ; il donne de l'**information générale uniquement, explicitement pas de conseil juridique** ; l'installation se fait sur la page officielle Grok Bot et l'utilisateur reste maître des accès accordés.
- **Accès** : template Grok Bot public via lien de partage officiel x.ai ; l'annuaire ne fixe pas de prix — conditions à vérifier sur la page d'installation.

**Évaluation**
- (a) **Utile pour** : pas directement pour Wilco (pas d'équipe salariée à gérer), mais c'est un **modèle de fiche métier** pour notre catalogue : un agent vertical étroit, avec escalade temporisée — le format à copier pour des agents « métier de PME » français.
- (b) **Adoptable chez nous** : comme référence de conception seulement. Le fond RH est calibré pour un contexte non français (équipes horaires, pas de droit du travail FR) : **ne pas l'importer tel quel** pour un client français ; en reprendre la structure (onboarding, checklists, escalade 48 h) dans un agent maison conforme au droit français.
- (c) **Potentiel de revente** : réel — les clients visés par Skyvant (artisans, commerces, petites structures qui embauchent) ont exactement ce besoin d'onboarding et de checklists ; un équivalent français « assistant RH TPE, information générale, jamais de conseil juridique » tient dans l'offre agents, à côté des formalités.

**Verdict : à vendre (comme modèle d'agent métier à reconstruire en version française), pas à importer.**

---

## Écartés après vérification (pour ne pas faire de bruit)

- **amikloskovacs/agent-skills-advent** (GitHub, déjà signalé le 22/12) : revérifié le 24/12 — le dépôt contient **toujours uniquement les jours 1 à 3** (2 commits, 0 étoile), alors que le calendrier annonce les jours 23 (« Lead agent setup ») et 24 (« Tool-loop cap »). Le calendrier n'est pas tenu ; rien de nouveau à exploiter. Reste « à surveiller », sans relance.
- **jeffweisbein/openclaw-starter-kit v2.8** (GitHub, 75 étoiles, MIT, mis à jour le 23/12) : template d'espace de travail générique pour agent OpenClaw (personnalité, mémoire, escouade) ; la v2.8 est explicitement une mise à jour « guidance-only » (journal d'apprentissage, contrôles d'exploitation), sans agent métier nouveau. Pas du niveau Atlas/Data/Socrate pour nos usages.
- **Tab · Sole-owner money buddy — par John** (Grok Bot, 23/12) : trie les dépenses pro/perso d'un indépendant et tient son registre, en lecture seule bancaire et « rien ne sort sans votre oui » — garde-fous propres, mais le sujet (suivi de dépenses) est hors du périmètre d'aide que Wilco a fixé pour ses finances (rentrées uniquement). Non retenu.
- **Lot BotShelf / GrokBotUseCases des 22-23/12** (Change Advisory Bot, DOGE, Lossless Handoff, Orchestrator Bot, LazyBooks Starter, Painter Bot…) : idées correctes — porte de validation avant production, audit anti-gaspillage d'agents, passation entre Claude Code et Codex — mais descriptions courtes, aucun élément vérifiable au-delà de l'annuaire, et déjà couvertes en substance par nos agents maison ou par Lelu (candidat n° 2). À ne pas re-signaler comme neufs.
- **Product Hunt 23/12, reste du plateau** (Devin mobile, Statefold, Axiom MCP…) : infrastructure autour des agents, pas d'agent métier nouveau du niveau visé.
