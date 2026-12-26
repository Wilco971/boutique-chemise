# Veille GitHub 2026-12-26 — video-shotcraft : promos produit cinématographiques par agent (Remotion), sans générateur vidéo

Relevé le 2026-12-26 via le connecteur GitHub (dépôt et README lus à la source). **Aucune installation faite** : audit de sécurité + feu vert de Wilco requis, comme pour toute skill tierce.

## Le dépôt
- **Vincentwei1021/video-shotcraft** — https://github.com/Vincentwei1021/video-shotcraft
- 29 095 étoiles, 2 648 forks, 190 commits, 2 releases. Licence **Apache-2.0**. Créé le 2026-07-19, actif (dernier commit 2026-12-24). En tendance GitHub le 25/12 (+204 étoiles sur la journée relevée par le flux trending JS/TS).
- Skill pour **Claude Code et Codex** : on demande « fais une promo pour mon produit », l'agent capture les vraies pages du produit, choisit des plans dans une bibliothèque de recettes de mouvement, storyboarde, anime avec **Remotion**, cale sur le rythme musical, ajoute le design sonore, contrôle chaque image et livre un MP4 éditable.
- Bibliothèque : **124 cartes de plans / 150 plans** en 10 catégories (ouverture/marque, caméra — dont « exploded-view » —, transitions, typographie, data, lumière…). Sortie : MP4 1920×1080 30 fps avec musique et effets, projet Remotion complet (chaque plan = un composant React modifiable), éditeur navigateur « Motion Workbench » façon CapCut, export optionnel en projet JianYing (CapCut CN).
- Point clé : **ce n'est pas un générateur vidéo IA**. Chaque image est dessinée par le code à partir de nos propres captures et textes — donc net, aux couleurs de la marque, entièrement modifiable, et **0 crédit de génération vidéo**.

## Pourquoi ça nous concerne
- **Skyvant / Premier Ordre (sites et services)** : c'est exactement le cas d'usage — promo d'un site ou d'un service à partir de captures de ses vraies pages. Films de lancement, présentations de fiches ETF et de graphiques (catégorie « Data ») pour Premier Ordre, promo de skyvant.fr, sans payer de crédits vidéo.
- **CurveSonnet / GUMBOUM / Maison Tonkin** : promos « page produit » animées (la page, les packshots et les textes bougent) pour les réseaux et les fiches. Complément, pas remplaçant : pour la vidéo produit à partir d'une photo, ClipForge (fiché le 22/12) et OpenShorts (fiché le 25/12) restent les briques dédiées.
- Même famille que Cinetic (déjà classé dans la boîte à outils vidéo) mais centré **promo produit** avec bibliothèque de plans prête et contrôle image par image.

## Vigilances (avant tout test)
- README propose une installation via **skills.sh** (`npx skills add …`) : **à ne pas utiliser** chez nous (affaire skills.sh / JFrog du 22/12) — clone manuel + audit du SKILL.md et des scripts d'abord.
- Publication sociale optionnelle via l'API tierce **Upload-Post** : ne pas brancher sans décision explicite ; nos publications passent par nos propres routes.
- Sons : effets téléchargés depuis Freesound par projet — garder le manifeste de crédits, certains fichiers sont en CC BY (crédit obligatoire à la publication).
- Rendu testé surtout sur macOS ; sous Linux headless le README documente 3 réglages (concurrence Remotion à 1 sur petite machine, binaire chrome-headless-shell, CDN Remotion parfois bloqué).
- Le gabarit fourni contient des captures de démonstration : les remplacer par nos propres pages/produits avant toute publication (règle maison : rien d'inventé, que du réel).

## Action proposée
Candidat sérieux pour un **test encadré** (audit d'abord) : une promo courte de skyvant.fr ou un film de lancement Premier Ordre, produite en local, coût marginal ≈ 0 €. Aucune installation sans l'audit et le feu vert de Wilco.
