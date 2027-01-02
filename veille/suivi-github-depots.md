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

## Passage du 2026-12-26
- **affaan-m/ECC** : release latest toujours **v2.2.3** (revérifiée via get_latest_release). 329 204 étoiles (+809 vs 25/12), 47 979 forks. Dernier commit toujours 2026-12-23. Rien à mettre à jour.
- **msitarzewski/agency-agents** : 178 147 étoiles (+208), 29 153 forks. Commits 25–26/12 = correctifs de l'installeur seulement (préserver les fichiers modifiés par l'utilisateur lors d'une réinstallation #1390, messages après installs superposées/interrompues #1393 le 26/12 03:01 UTC). Rien d'actionnable pour les business.
- **wshobson/agents** : 44 122 étoiles (+21), 4 667 forks. Commits du 25/12 = documentation seulement (comment Cursor charge les plugins, #965/#966), suite au correctif sécurité du 24/12 déjà fiché. Rien de nouveau.
- **anthropics/knowledge-work-plugins** : 38 639 étoiles (+38). Dernier commit toujours 2026-12-18. Rien de nouveau.
- **anthropics/claude-quickstarts** : 22 844 étoiles (+5). Dernier commit toujours 2026-12-17. Rien de nouveau.
- **addyosmani/agent-skills** : toujours **0.6.21** (release revérifiée). 126 794 étoiles (+121). Dernier commit toujours 2026-12-22. Rien de nouveau.
- **Shopify/Shopify-AI-Toolkit** : 678 étoiles (+1), dernier commit toujours 2026-12-17. Rien de nouveau.
- **nexscope-ai/eCommerce-Skills** : 1 910 étoiles ; dernier commit toujours 2026-12-04. Rien de nouveau.
- **40RTY-ai/shopify-admin-skills** : 210 étoiles (inchangé) ; dernier commit toujours 2026-12-23 (CI seulement). Rien de nouveau.
- **xixihhhh/clipforge** : toujours **v0.13.1** (release revérifiée). 1 766 étoiles (+6). Commits du 25/12 = documentation/traductions du site seulement.
- **mutonby/openshorts** (fiché le 25/12) : 10 852 étoiles (+21), toujours **aucune release** (latest 404 confirmé). Commits 25–26/12 = nettoyage de tests/fichiers et documentation. Rien d'actionnable.
- Recherches nouveautés du 26/12 (GitHub poussés après le 25/12 avec seuils d'étoiles : Shopify, vidéo IA/UGC, signature/facturation, GTFS, plans 3D, éducation financière, avatars, skills d'agents + trending) : deux trouvailles réelles non encore fichées → fiches dédiées ci-dessous. Écartés après vérification : heygen-com/hyperframes (114 069 étoiles) et Leonxlnx/cinetic (13 254 étoiles) — déjà classés dans la boîte à outils vidéo (référence seulement) ; zeikar/iki (141 étoiles, avatar VTuber 2D, trop éloigné de Figélia réaliste) ; Matysh/houseplan-card (123 étoiles, intégration Home Assistant, hors sujet Planézia).

## Passage du 2026-12-27
- **affaan-m/ECC** : 329 970 étoiles (+766 vs 26/12), 48 081 forks. Dernier commit toujours 2026-12-23 ; version de référence toujours **2.2.3** (aucun commit de release depuis). Rien à mettre à jour.
- **msitarzewski/agency-agents** : 178 300 étoiles (+153), 29 171 forks. Commits du 26/12 au soir = documentation sponsors seulement (#1395). Rien d'actionnable.
- **wshobson/agents** : 44 149 étoiles (+27), 4 674 forks. Dernier commit toujours 2026-12-25 (docs Cursor). Rien de nouveau.
- **anthropics/knowledge-work-plugins** : 38 672 étoiles (+33). Dernier commit toujours 2026-12-18. Rien de nouveau.
- **anthropics/claude-quickstarts** : 22 854 étoiles (+10). Dernier commit toujours 2026-12-17. Rien de nouveau.
- **addyosmani/agent-skills** : toujours **0.6.21** (dernier commit toujours 2026-12-22). 126 925 étoiles (+131). Rien de nouveau.
- **Shopify/Shopify-AI-Toolkit** : 680 étoiles (+2), dernier commit toujours 2026-12-17. Rien de nouveau.
- **nexscope-ai/eCommerce-Skills** : 1 936 étoiles (+26) ; dernier commit toujours 2026-12-04. Rien de nouveau.
- **40RTY-ai/shopify-admin-skills** : 210 étoiles (inchangé) ; dernier commit toujours 2026-12-23 (CI). Rien de nouveau.
- **xixihhhh/clipforge** : **nouvelle version v0.14.0 le 2026-12-27** (07 h 45 UTC ; v0.13.3 le même jour à 03 h 01, v0.13.1 au 25/12) — revue portable hors ligne, tâches MuxGate récupérables, remix « coffee », clipforge-mcp v0.3.4. 1 775 étoiles (+9). AGPL-3.0 inchangée. → fiche `veille-github-2026-12-27-clipforge-v014.md`.
- **mutonby/openshorts** (fiché le 25/12) : 10 879 étoiles (+27). Commits du 26/12 = interrupteur de tests A/B (#266) et e-mail client en cas d'échec de renouvellement facturation (#263) — fonctions de leur service hébergé, rien d'actionnable pour l'open source local.
- **Vincentwei1021/video-shotcraft** (fiché le 26/12) : 29 299 étoiles (+204), dernier commit toujours 2026-12-24. Rien de nouveau.
- **PopostAI/popost** (fiché le 26/12) : 11 893 étoiles (+510), dernier commit 2026-12-27 = documentation seulement (QR du groupe WeChat) ; version toujours **4.6.34** (24/12). Rien de nouveau.
- **motis-project/motis** (repère Vialtique, noté le 21/12) : 666 étoiles (+5) ; commits 26–27/12 actifs (option `--progress` à l'import #1774, exemple Docker, constructeur OSM) — maintenance saine, toujours le seul repère transport temps réel ; rien d'actionnable à ce stade.
- Recherches nouveautés du 27/12 (GitHub, poussés après le 26/12, seuils d'étoiles ; Shopify, vidéo IA/UGC, signature/facturation, GTFS, plans 3D, éducation financière, avatars, skills d'agents, Remotion) : une trouvaille réelle non fichée → fiche dédiée ci-dessous. Écartés après vérification : google/skills (27 756 étoiles, officiel Google mais centré Google Cloud — commits du 27/12 = observabilité réseau GCP, pas d'usage direct pour nos business) ; scenario-labs/skills (6 132 étoiles, MIT, mais adossé au service payant Scenario et à ses crédits — pas d'installation sans décision de dépense) ; ZeroLu/awesome-seedance (2 949 étoiles, simple collection de prompts Seedance).

## Passage du 2026-12-28
- **affaan-m/ECC** : 330 655 étoiles (+685 vs 27/12), 48 146 forks. Commit du 2026-12-28 = bump de dépendance CI seulement (softprops/action-gh-release, #4578) ; dernier commit fonctionnel toujours 2026-12-23 ; version de référence toujours **2.2.3**. Rien à mettre à jour.
- **msitarzewski/agency-agents** : 178 538 étoiles (+238), 29 197 forks. Commits 27–28/12 = merges documentation/licence (#1397, #1398, #1400). Rien d'actionnable.
- **wshobson/agents** : 44 198 étoiles (+49). Dernier commit toujours 2026-12-25 (docs Cursor). Rien de nouveau.
- **anthropics/knowledge-work-plugins** : 38 725 étoiles (+53). Dernier commit toujours 2026-12-18. Rien de nouveau.
- **anthropics/claude-quickstarts** : 22 870 étoiles (+16). Dernier commit toujours 2026-12-17. Rien de nouveau.
- **addyosmani/agent-skills** : toujours **0.6.21** (dernier commit toujours 2026-12-22). 127 081 étoiles (+156). Rien de nouveau.
- **Shopify/Shopify-AI-Toolkit** : 680 étoiles (inchangé), dernier commit toujours 2026-12-17. Rien de nouveau.
- **nexscope-ai/eCommerce-Skills** : dernier commit toujours 2026-12-04. Rien de nouveau.
- **xixihhhh/clipforge** : **nouvelle version v0.16.0 le 2026-12-28** (04 h 13 UTC ; v0.15.1 le même jour à 01 h 24 avec clipforge-mcp v0.3.6 ; v0.14.0 au 27/12) — contrôles de l'audio parlé, révisions portables, titres partagés. 1 788 étoiles (+13). AGPL-3.0 inchangée. → fiche `veille-github-2026-12-28-clipforge-v016.md`.
- **mutonby/openshorts** (fiché le 25/12) : 10 916 étoiles (+37). Rien d'actionnable relevé.
- **Vincentwei1021/video-shotcraft** (fiché le 26/12) : dernier commit toujours 2026-12-24. Rien de nouveau.
- **PopostAI/popost** (fiché le 26/12) : dernier commit toujours 2026-12-27 (docs) ; version toujours **4.6.34**. Rien de nouveau.
- **JuneYaooo/rea-video** (fiché le 27/12) : 22 402 étoiles (+245). Toujours actif, rien de nouveau à ficher.
- **motis-project/motis** (repère Vialtique) : dernier commit toujours 2026-12-27. Maintenance saine, rien d'actionnable.
- Recherches nouveautés du 28/12 (GitHub, poussés après le 27/12, seuils d'étoiles ; Shopify, vidéo IA/UGC, skills d'agents, GTFS, plans 3D) : aucune trouvaille réelle non fichée. Écartés : tensorpass/aiconnect et rush86999/atom (Shopify, hors sujet direct), ZeroLu/awesome-seedance (déjà écarté le 27/12, simple collection de prompts).

## Passage du 2027-01-01 (fenêtre 28/12 → 01/01 ; pas de passage les 29–31/12)
- **affaan-m/ECC** : toujours **2.2.3** (package.json revérifié). 332 841 étoiles (+2 186 vs 28/12), 48 416 forks. Commits 31/12–01/01 actifs (fournisseurs LLM, correctifs) sans nouvelle version. Rien à mettre à jour.
- **msitarzewski/agency-agents** : 179 359 étoiles (+821), 29 307 forks. Commits 01/01 = nouvel agent AI Skill Protocol Engineer (#1405), correctifs Hermes. Rien d'actionnable.
- **wshobson/agents** : 44 325 étoiles (+127) ; dernier commit toujours 2026-12-25.
- **anthropics/knowledge-work-plugins** : 38 835 étoiles (+110) ; dernier commit toujours 2026-12-18.
- **anthropics/claude-quickstarts** : 22 912 étoiles (+42) ; dernier commit toujours 2026-12-17.
- **addyosmani/agent-skills** : **nouvelle version 0.6.22 le 2026-12-30** (vue précédente 0.6.21) — correctifs sécurité (contenu réel des uploads), cache et accessibilité. 127 755 étoiles (+674). → fiche `veille-github-2027-01-01-versions-depots-suivis.md`.
- **Shopify/Shopify-AI-Toolkit** : 684 étoiles (+4) ; dernier commit toujours 2026-12-17.
- **nexscope-ai/eCommerce-Skills** : 2 015 étoiles ; commits 31/12 = README seulement.
- **xixihhhh/clipforge** : **v0.19.1 le 2026-12-31** (v0.18.0 le 30/12 avec Video QC Gate FFmpeg, v0.19.0 le 31/12 ; vue précédente v0.16.0). 1 800 étoiles (+12). → même fiche.
- **mutonby/openshorts** : 11 030 étoiles (+114) ; commits = durcissement inscription du service hébergé. Rien d'actionnable.
- **Vincentwei1021/video-shotcraft** : 30 197 étoiles (+898) ; dernier commit fonctionnel toujours 2026-12-24.
- **PopostAI/popost** : **4.6.37 le 2026-12-30** (vue précédente 4.6.34). 14 145 étoiles (+2 252). Mineur. → même fiche.
- **JuneYaooo/rea-video** : 23 351 étoiles (+949) ; correctifs 30/12 seulement.
- **motis-project/motis** : 668 étoiles ; maintenance 31/12 (Docker Alpine 3.25). Rien d'actionnable.
- Recherches nouveautés du 01/01 (poussés après le 28/12, seuils d'étoiles ; Shopify, vidéo IA/UGC, skills, GTFS, plans 3D, signature/facturation) : aucune trouvaille réelle non fichée.

## Passage du 2027-01-02
- **affaan-m/ECC** : toujours **2.2.3** (package.json revérifié). 333 326 étoiles (+485 vs 01/01), 48 498 forks. Commits du 02/01 = correctifs hooks/sessions, pas de nouvelle version. Rien à mettre à jour.
- **addyosmani/agent-skills** : toujours **0.6.22** (dernier commit toujours 30/12). 127 973 étoiles (+218).
- **msitarzewski/agency-agents** : 179 575 étoiles (+216) ; commits 01/01 au soir = documentation contributeurs. Rien d'actionnable.
- **wshobson/agents** : 44 352 étoiles (+27) ; dernier commit toujours 25/12.
- **anthropics/knowledge-work-plugins** : 38 861 étoiles (+26) ; dernier commit toujours 18/12.
- **anthropics/claude-quickstarts** : 22 916 étoiles (+4) ; dernier commit toujours 17/12.
- **Shopify/Shopify-AI-Toolkit** : 684 étoiles (inchangé) ; dernier commit toujours 17/12.
- **nexscope-ai/eCommerce-Skills** : 2 022 étoiles (+7). Rien de nouveau.
- **xixihhhh/clipforge** : **v0.20.2 le 2027-01-02** (v0.20.0 et v0.20.1 le même jour ; vue précédente v0.19.1) — export bundle CutStudio en un clic, clipforge-mcp v0.6.2, correctif SSRF IPv6 inclus. 1 801 étoiles (+1). AGPL-3.0 inchangée. → fiche `veille-github-2027-01-02-clipforge-v0202.md`.
- **mutonby/openshorts** : 11 062 étoiles (+32). Rien d'actionnable.
- **Vincentwei1021/video-shotcraft** : 30 336 étoiles (+139). Pas de nouveau commit fonctionnel.
- **PopostAI/popost** : toujours **4.6.37** (dernier commit 31/12). 14 447 étoiles (+302).
- **JuneYaooo/rea-video** : 23 556 étoiles (+205). Rien de nouveau à ficher.
- **motis-project/motis** : 669 étoiles (+1) ; maintenance 01–02/01, rien d'actionnable.
- Recherches nouveautés du 02/01 (poussés après le 01/01, seuils d'étoiles ; Shopify, vidéo IA/UGC, skills, GTFS, plans 3D, signature/facturation) : aucune trouvaille réelle non fichée. Écarté : Mastershort/neonplan3d (Home Assistant, hors sujet Planézia).

## Nouveautés repérées le 2026-12-27 (fiche dédiée)
- **JuneYaooo/rea-video** (22 157 étoiles, 3 093 forks, Apache-2.0, créé le 2026-10-29, très actif le 27/12) : décompose n'importe quelle vidéo plan par plan (filmé / IA / code) et dit comment la refaire, sortie au format ouvert VIDEO.md ; démo pub TikTok filmée vs remake IA avec un autre produit. L'étape d'analyse qui complète Popost et video-shotcraft pour Aimant → fiche `veille-github-2026-12-27-rea-video-analyse-remake.md`. Aucune installation (audit + feu vert ; l'auteur signale un faux jeton crypto à son nom, à ignorer).

## Nouveautés repérées le 2026-12-26 (fiches dédiées)
- **Vincentwei1021/video-shotcraft** (29 095 étoiles, Apache-2.0, actif 24/12, en tendance le 25/12) : skill Claude Code/Codex — promos produit cinématographiques en Remotion à partir des vraies pages du produit, 124 cartes de plans, MP4 éditable, 0 crédit de génération vidéo → fiche `veille-github-2026-12-26-video-shotcraft-promos-produit.md`. Aucune installation (audit + feu vert ; ne pas passer par skills.sh).
- **PopostAI/popost** (11 383 étoiles, v4.6.34 le 24/12, 557 commits) : refaire un format viral vidéo/carrousel depuis un lien, projet éditable, 200+ gabarits — l'outil-type pour la méthode d'Aimant → fiche `veille-github-2026-12-26-popost-remake-viral.md`. Vigilances bloquantes : licence « Other/NOASSERTION » à clarifier et mise à jour automatique en arrière-plan à neutraliser. Aucune installation.
