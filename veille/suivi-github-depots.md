# Suivi des dépôts GitHub surveillés — fil d'Ariane des versions vues

Créé le 2026-12-21 (premier passage de la veille GitHub quotidienne demandée par Wilco le 2026-12-21). À chaque passage : comparer avec la ligne la plus récente de chaque dépôt, ne signaler que les écarts réels et actionnables. Chiffres relevés à la source via le connecteur GitHub (search_repositories + list_commits), le jour du passage.

## affaan-m/ECC — installé dans Codex chez Jean
- 2026-12-21 : version vue **2.2.3** (docs/releases/2.2.3 présents ; aucune trace d'une 2.2.4 dans docs/releases). 325 933 étoiles, 47 632 forks. Dernier commit 2026-12-21 07:49 UTC (bump de dépendance CI) ; correctifs fiabilité contexte/évaluation mergés le 2026-12-20. → Pas de nouvelle version : rien à mettre à jour.

## msitarzewski/agency-agents
- 2026-12-21 : 177 108 étoiles, 28 961 forks. Dernier commit 2026-12-03 (exemple JWT, correctifs installeur). → Calme depuis le 03/12, rien de nouveau.

## wshobson/agents
- 2026-12-21 : 43 995 étoiles, 4 647 forks. Dernier commit 2026-12-14 (rapports d'équipe : séparer travail vérifié / non vérifié). → Rien depuis le 14/12.

## anthropics/knowledge-work-plugins
- 2026-12-21 : 38 505 étoiles, 4 352 forks. Dernier commit 2026-12-18 (pin security-guidance 2.0.27, correctif connexion Definite). → Activité de maintenance, rien d'actionnable pour les business de Wilco.

## anthropics/claude-quickstarts
- 2026-12-21 : 22 802 étoiles, 3 742 forks. Dernier commit 2026-12-17 (nouveau quickstart « PR review crew », Agent SDK 0.2.192, actions GitHub épinglées par SHA). → Le quickstart relecture de PR peut servir nos revues de code ; pas d'urgence.

## addyosmani/agent-skills
- 2026-12-21 : version vue **0.6.20** (bump des manifests le 2026-12-19). 125 995 étoiles, 13 130 forks. → Version de référence à comparer au prochain passage.

## Shopify/Shopify-AI-Toolkit — outil Shopify officiel suivi
- 2026-12-21 : 677 étoiles, 102 forks. Dernier commit 2026-12-17 (miroir depuis ai-toolkit-source). Audit déjà classé : `veille/audit-shopify-ai-toolkit-2026-12-19.md` sur GitHub. → Pas de nouvelle version depuis l'audit.

## Passage du 2026-12-22
- **affaan-m/ECC** : dernière release toujours **v2.2.3** (confirmée via get_latest_release). 326 518 étoiles (+585), 47 672 forks. Nouveaux commits du 2026-12-22 (correctifs Qwen frontmatter, notes de session des hooks) — pas de nouvelle version : rien à mettre à jour.
- **msitarzewski/agency-agents** : 177 250 étoiles (+142), 28 999 forks. Commits du 2026-12-22 = documentation seulement (transparence des contributeurs, fork communautaire vietnamien). Rien d'actionnable.
- **wshobson/agents** : 44 021 étoiles (+26), 4 650 forks. Nouveau commit 2026-12-21 20:42 UTC (correctif de guidance Temporal dans l'agent backend-development) — mineur, rien d'actionnable.
- **anthropics/knowledge-work-plugins** : 38 536 étoiles (+31). Dernier commit toujours 2026-12-18 (pin security-guidance 2.0.27). Rien de nouveau.
- **anthropics/claude-quickstarts** : 22 815 étoiles (+13). Dernier commit toujours 2026-12-17 (PR review crew, Agent SDK 0.2.192). Rien de nouveau.
- **addyosmani/agent-skills** : toujours **0.6.20** (dernier commit 2026-12-19). 126 160 étoiles (+165). Rien de nouveau.
- **Shopify/Shopify-AI-Toolkit** : dernier commit toujours 2026-12-17. Rien de nouveau.
- **nexscope-ai/eCommerce-Skills / 40RTY-ai/shopify-admin-skills** (fichés le 21/12) : derniers commits 2026-12-04 et 2026-12-13 — pas d'évolution depuis la fiche.
- Recherches nouveautés du 22/12 (GitHub, poussés récemment, seuils d'étoiles) : signature électronique/facturation, plans de maison 3D, éducation financière, avatars parlants → aucun résultat exploitable. Transport : motis-project/motis toujours le seul repère Vialtique (661 étoiles, déjà noté le 21/12).

## Nouveautés repérées (fiches dédiées)
- 2026-12-21 : nexscope-ai/eCommerce-Skills et 40RTY-ai/shopify-admin-skills → fiche `veille-github-2026-12-21-skills-ecommerce-shopify.md`. Aucune installation (audit de sécurité + feu vert de Wilco requis).
- 2026-12-22 : xixihhhh/clipforge (générateur open source photo produit → vidéo de vente, v0.13.0) → fiche `veille-github-2026-12-22-clipforge-video-produit.md`. Aucune installation (audit de sécurité + feu vert de Wilco requis ; ne pas passer par skills.sh, voir la fiche).

## Passage du 2026-12-25 (fenêtre 22 → 25/12 ; pas de passage les 23–24/12, limite Muse le 23/12)
- **affaan-m/ECC** : dernière release toujours **2.2.3** (page releases revérifiée le 25/12). 328 395 étoiles (+1 877 vs 22/12), 47 883 forks. Commits du 2026-12-23 = correctifs mineurs (détection Symfony, UTF-8/BOM) — pas de nouvelle version : rien à mettre à jour.
- **msitarzewski/agency-agents** : 177 939 étoiles (+689), 29 100 forks. Commits 23–24/12 = correctifs WebMCP de l'agent AEO Foundations Architect (contrôles inventés remplacés, merge #1385 le 24/12). Rien d'actionnable.
- **wshobson/agents** : 44 101 étoiles (+80), 4 662 forks. Commits du 2026-12-24 dont un **correctif de sécurité** (#960 : les hooks de gouvernance lançaient `npx` depuis le dossier du plugin, un faux paquet pouvait remplacer le contrôle — démarrage racine + `--ignore-scripts` désormais) et CI des tests de hooks (#963). Dépôt non installé : rien à mettre à jour, patron de vigilance retenu. → fiche `veille-github-2026-12-25-versions-securite-depots-suivis.md`.
- **anthropics/knowledge-work-plugins** : 38 601 étoiles (+65), 4 361 forks. Dernier commit toujours 2026-12-18. Rien de nouveau.
- **anthropics/claude-quickstarts** : 22 839 étoiles (+24). Dernier commit toujours 2026-12-17. Rien de nouveau.
- **addyosmani/agent-skills** : **nouvelle version 0.6.21** (2026-12-22 22:03 UTC ; vue précédente 0.6.20). 126 673 étoiles (+513), 13 175 forks. Correctif sécurité d'un exemple d'en-têtes de cache (réponses API marquées publiques), hook simplify-ignore, exemples idempotence/pagination/migration. → fiche `veille-github-2026-12-25-versions-securite-depots-suivis.md`.
- **Shopify/Shopify-AI-Toolkit** : 677 étoiles (inchangé), dernier commit toujours 2026-12-17. Rien de nouveau.
- **nexscope-ai/eCommerce-Skills** : dernier commit toujours 2026-12-04. Rien de nouveau.
- **40RTY-ai/shopify-admin-skills** : 210 étoiles ; commits 22–23/12 = notes de contenu (réponses IA sur livraison/retours, produits vendus via ChatGPT) et CI du site — pas d'évolution des skills elles-mêmes.
- **xixihhhh/clipforge** (fiché le 22/12) : **nouvelle version 0.13.1** — gouvernance sécurité (Dependabot 214 → 23 alertes, 0 critique/élevé en exécution), anti-SSRF sur les téléchargements, clipforge-mcp v0.3.1. 1 760 étoiles (+28). Si test un jour : partir de la 0.13.1. → fiche `veille-github-2026-12-25-versions-securite-depots-suivis.md`.
- Recherches nouveautés du 25/12 (GitHub, poussés après le 22/12, seuils d'étoiles ; requêtes Shopify, vidéo IA/UGC, signature/facturation, plans 3D, GTFS, éducation financière, avatars, skills d'agents) : un seul résultat réellement exploitable, **mutonby/openshorts** (10 831 étoiles, MIT, vidéo longue → Shorts 9:16 + UGC IA, MCP) → fiche `veille-github-2026-12-25-openshorts-clips-shorts.md`. Écartés après vérification : gameplayxx111/openshorts (20 étoiles, inactif, homonyme), AnirudhDabas/shelf (11 étoiles, optimisation catalogue pour recherche IA — idée à surveiller, trop jeune), Frio99/muse-ugc-skills (199 étoiles, déjà couvert par la veille X Muse UGC), DRYTRIX/TimeTracker (661 étoiles, suivi d'heures auto-hébergé + facturation Peppol — repère Mes Heures/Skyvant, pas d'usage direct, Mes Heures est maison).
