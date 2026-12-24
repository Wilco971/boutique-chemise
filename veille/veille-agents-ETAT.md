# Veille agents IA performants — fil d'état

Créé le 2026-12-22 (premier passage du job quotidien `veille-agents-performants`, demandé par Wilco le 21/12). À chaque passage : comparer avec les éléments ci-dessous, ne jamais retraiter deux fois la même nouveauté.

## Déjà vus / déjà classés (ne pas retraiter)

- 2026-12-21 — @profpicsou, 3 templates Grok Bot : **Atlas** (prospection), **Data Intelligence AI** (analyse financière), **Socrate** (tuteur socratique). Fiche : `lien-x-2026-12-21-profpicsou-templates-agents-grok.md`. Déjà déclinés en agents maison chez Jean.
- 2026-12-21 — ECC (72 agents Claude Code, @ephraim_jerdy) et Marketingskills : fichés le 21/12, installés après audit le 21/12. Voir `suivi-github-depots.md`.
- 2026-12-21 — Dépôts GitHub suivis (ECC, agency-agents, wshobson/agents, knowledge-work-plugins, claude-quickstarts, addyosmani/agent-skills, Shopify AI Toolkit) : état au 22/12 dans `suivi-github-depots.md` (veille GitHub quotidienne, job séparé).
- 2026-12-22 — @profpicsou, **Reset.exe** (protocole d'audit de fin d'année par agent, repris de @liam_fallen) : déjà fiché ce jour dans `lien-x-2026-12-22-profpicsou-reset-exe-audit-agent.md` (partage direct de Wilco). Non repris comme « nouveauté » dans la fiche agents du 22/12 pour éviter le doublon ; application Reset (blocs 1 + 2B) en attente du oui de Wilco.
- 2026-12-22 — **xixihhhh/clipforge** : déjà fiché par la veille GitHub du 22/12 (`veille-github-2026-12-22-clipforge-video-produit.md`), pas un agent métier.

## Passage du 2026-12-22 (11 h 27)

Sources réellement consultées :
- GrokSearcher — page « New Grok Bot Templates & Agents This Week » relue le 22/12 à 10 h 27 UTC : **107 agents ajoutés dans la mise à jour du 21/12/2026, 410 au total** dans l'annuaire. C'est le lot des dernières 24 h côté Grok Bot.
- GrokBotWiki — « New Grok Bots in December 2026 » : 133 listés, vérifié le 22/12 (recoupement, rien de plus sérieux que le lot GrokSearcher).
- GitHub — recherche nouveautés agents du 22/12 (voir fiche du jour) : `amikloskovacs/agent-skills-advent`, `nguyenhx2/agent-harness-bootstrap` (écarté, voir fiche).
- Product Hunt via l'agrégateur MAE (listes des 20/12 et antérieures relues) : aucun agent métier du niveau Atlas/Data/Socrate dans la fenêtre ; produits notables déjà couverts par d'autres veilles.
- X direct : **injoignable depuis le navigateur cloud ce matin** (constaté par les passages X du 22/12 dès 07 h 53, « This site can't be reached ») — le scan X passe donc par les annuaires GrokSearcher/GrokBotWiki qui référencent les templates partagés sur X. À re-tenter en direct au prochain passage.

Candidats retenus (fiche `veille-agents-2026-12-22.md`) :
1. Fair Witness (Darin) — Grok Bot, vérification/fact-checking, 21/12.
2. Chief of Staff & Team Vault (Strictly) — Grok Bot, orchestration d'équipe d'agents, 21/12.
3. Daily Site Audit (Kyle) — Grok Bot, audit quotidien de sites web, 21/12.

## Passage du 2026-12-24 (11 h 27) — fenêtre 22 → 24/12

Note : pas de passage le 23/12 (limite d'utilisation Muse, routines arrêtées, réinitialisation le 24/12 à 11 h 02).

Sources réellement consultées :
- GrokBotUseCases (relu 24/12) : 97 templates ajoutés du 17 au 23/12, 1 077 au total ; nouveautés des 22-23/12 listées.
- GrokSearcher : toujours le lot du 21/12 (410 au total), pas de nouveau lot. GrokBotWiki : 132 listés en décembre, vérifié le 24/12.
- BotShelf « New this week » : partages X des 22-23/12.
- Documentation officielle OpenAI (Agents API) et site officiel lelu-ai.com : vérifications à la source des candidats 1 et 2.
- GitHub : agent-skills-advent revérifié (toujours jours 1-3 seulement), openclaw-starter-kit v2.8 du 23/12.
- Product Hunt 23/12 (hunted.space + récaps) : Lelu retenu, reste = infrastructure.

Candidats retenus (fiche `veille-agents-2026-12-24.md`) :
1. OpenAI — agents préconstruits Agents API : Code Review / CI Diagnosis / Security Review (23/12, lecture seule GitHub, aucun chiffre de précision publié).
2. Lelu — moteur d'autorisation pour agents (Product Hunt 23/12 ; MIT auto-hébergé gratuit, cloud 0/20/99 $) : à auditer avant tout essai, mode shadow d'abord.
3. The HR Guy (Ken) — Grok Bot RH TPE 2-10 salariés horaires (23/12) : modèle à reconstruire en version française, pas à importer (droit non FR).

Écartés ce jour (vus, à ne pas re-signaler comme neufs) :
- agent-skills-advent : calendrier toujours non tenu au 24/12 (jours 23/24 annoncés, dépôt figé aux jours 1-3).
- jeffweisbein/openclaw-starter-kit v2.8 (23/12) : guidance-only, générique.
- Tab · Sole-owner money buddy (John, Grok Bot 23/12) : suivi de dépenses, hors périmètre finances de Wilco.
- Lot 22-23/12 BotShelf/GrokBotUseCases : Change Advisory Bot, DOGE, Lossless Handoff, Orchestrator Bot, LazyBooks Starter, Painter Bot — génériques ou déjà couverts (Lelu / agents maison).

## Passage du 2026-12-22 (suite)

Écartés ce jour (vus, à ne pas re-signaler comme neufs) :
- agent-skills-advent (Agent Team Plan) : calendrier annoncé jusqu'au 24/12 (jour 21 « Approval gate », jour 22 « Agency skills handover ») mais **dépôt vérifié le 22/12 : seuls les jours 1 à 3 sont réellement publiés** (2 commits, 0 étoile). À surveiller, pas exploitable en l'état.
- nguyenhx2/agent-harness-bootstrap (11 étoiles, AGPL-3.0, créé/mis à jour le 22/12) : spec-builder + garde-fous bloquants, intéressant sur le papier mais trop jeune/petit, et distribution via skills.sh déconseillée après l'alerte JFrog LeaderboardCoup du 22/12 (voir veille IA du jour). Aucune installation.
- Reste du lot GrokSearcher du 21/12 (Eisenhower Prioritizer, Sweep, LinkedIn Intent, Head of Content, etc.) : corrects mais génériques ou déjà couverts par les agents maison ; pas du niveau des 3 retenus.
