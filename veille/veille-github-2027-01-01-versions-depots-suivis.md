# Veille GitHub — 1er janvier 2027 : nouvelles versions de dépôts suivis

Passage du 2027-01-01 (fenêtre depuis le 2026-12-28). Chiffres et versions vérifiés à la source via le connecteur GitHub (search_repositories, list_commits, get_file_contents).

## addyosmani/agent-skills — nouvelle version 0.6.22 (30/12/2026)

- Version précédente vue : 0.6.21 (22/12). Bump des manifests le 2026-12-30 03:28 UTC.
- 127 755 étoiles (+674 vs 28/12), 13 312 forks.
- Contenu utile : correctif sécurité du skill « security-and-hardening » (vérifier le contenu réel d'un fichier téléversé, pas son type déclaré), correctif du hook de cache (ne plus mettre en cache les réponses non-2xx), correctif d'accessibilité sur les noms de fichiers contenant des délimiteurs d'URL.
- Application : référence pour nos propres skills d'agents — le patron « vérifier le contenu, pas l'étiquette » vaut pour tout audit d'upload. Aucune installation : dépôt de référence seulement, audit + feu vert de Wilco requis avant tout usage.

## xixihhhh/clipforge — v0.19.1 (31/12/2026)

- Version précédente fichée : v0.16.0 (28/12). Sauts : v0.17.0 (runtime desktop), v0.18.0 (30/12, « Video QC Gate » déterministe FFmpeg — contrôle qualité automatique des vidéos générées), v0.19.0 puis v0.19.1 (31/12, modèle Alibaba HappyWan / Wan, vidéos continues jusqu'à 45 s, clipforge-mcp v0.5.2).
- 1 800 étoiles (+12 vs 28/12), 400 forks. Licence AGPL-3.0 inchangée.
- Application : le QC Gate automatique est exactement le contrôle de cohérence que Wilco exige avant de montrer un visuel/vidéo — patron à retenir pour Figélia et Premier Ordre si ClipForge est testé un jour. Aucune installation (audit de sécurité + feu vert requis ; AGPL à valider pour un usage commercial).

## PopostAI/popost — 4.6.37 (30/12/2026)

- Version précédente : 4.6.34 (24/12). 14 145 étoiles (+2 252 vs 28/12 — forte croissance). Commits 30–31/12 : transparence sur la destination des enregistrements vocaux de l'utilisateur, README multilingues. Rien de bloquant nouveau ; les vigilances de la fiche du 26/12 restent (licence non standard, mise à jour automatique à neutraliser). Aucune installation.

## Dépôts suivis sans changement actionnable

- **affaan-m/ECC** : toujours **2.2.3** (package.json revérifié à la source le 01/01). 332 841 étoiles (+2 186 vs 28/12). Commits actifs 31/12–01/01 (nouveaux fournisseurs LLM Anubis/AI API, correctifs) mais aucune nouvelle version : rien à mettre à jour dans Codex.
- **msitarzewski/agency-agents** : 179 359 étoiles (+821). Commits 01/01 : nouvel agent « AI Skill Protocol Engineer » (#1405) et correctifs Hermes — documentation/agents, rien d'actionnable pour les business.
- **wshobson/agents** : 44 325 étoiles (+127) ; dernier commit toujours 25/12 (docs Cursor).
- **anthropics/knowledge-work-plugins** : 38 835 étoiles (+110) ; dernier commit toujours 18/12.
- **anthropics/claude-quickstarts** : 22 912 étoiles (+42) ; dernier commit toujours 17/12.
- **Shopify/Shopify-AI-Toolkit** : 684 étoiles (+4) ; dernier commit toujours 17/12.
- **nexscope-ai/eCommerce-Skills** : 2 015 étoiles ; commits 31/12 = liens README seulement, skills inchangées depuis le 04/12.
- **mutonby/openshorts** : 11 030 étoiles (+114) ; commits = durcissement de l'inscription de leur service hébergé, rien pour l'open source local.
- **Vincentwei1021/video-shotcraft** : 30 197 étoiles (+898) ; dernier commit fonctionnel toujours 24/12 (29/12 = sponsor README).
- **JuneYaooo/rea-video** : 23 351 étoiles (+949) ; correctifs 30/12 (répartition des visages, images de fin), rien de nouveau à ficher.
- **motis-project/motis** (repère Vialtique) : 668 étoiles ; maintenance active 31/12 (image Docker Alpine 3.25), rien d'actionnable.

## Recherches de nouveautés (01/01)

Requêtes GitHub poussées après le 28/12 avec seuils d'étoiles (Shopify, vidéo IA/UGC, skills d'agents, GTFS/transport, plans 3D, signature/facturation) : aucune trouvaille réelle non fichée. Écartés : ZeroLu/awesome-seedance (déjà écarté, collection de prompts), agrégateurs de skills déjà connus (vercel-labs/skills, google/skills), shmuelzon/home-assistant-floor-plan (Home Assistant, hors sujet Planézia).

## Conclusion

Deux nouvelles versions d'outils déjà fichés (agent-skills 0.6.22, ClipForge 0.19.1) et une mineure (Popost 4.6.37). ECC, l'outil installé, reste en 2.2.3 : aucune mise à jour à faire. Aucune installation, aucune dépense.
