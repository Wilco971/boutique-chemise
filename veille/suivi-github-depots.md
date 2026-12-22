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
