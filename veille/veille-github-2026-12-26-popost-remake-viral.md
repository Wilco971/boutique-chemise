# Veille GitHub 2026-12-26 — Popost : refaire un format viral (vidéo ou carrousel) en projet éditable, depuis un simple lien

Relevé le 2026-12-26 via le connecteur GitHub (dépôt et README lus à la source). **Aucune installation faite** : audit de sécurité + feu vert de Wilco requis, et licence à clarifier avant tout usage commercial (voir Vigilances).

## Le dépôt
- **PopostAI/popost** — https://github.com/PopostAI/popost
- 11 383 étoiles, 695 forks, 557 commits. Créé le 2026-11-19, très actif : version **4.6.34 le 2026-12-24**. Licence affichée « Other (NOASSERTION) » par GitHub malgré un fichier LICENSE au dépôt — **à vérifier avant usage commercial**.
- Skill pour **20+ agents (dont Codex et Claude Code)** : on colle le lien d'un contenu viral (10+ plateformes : TikTok, Instagram, YouTube, X, Threads, LinkedIn, Reddit, Douyin, Xiaohongshu…), l'agent analyse la référence (accroche, structure, rythme, plans) et produit **notre version** — vidéo ou carrousel d'images — dans un projet qui reste éditable (« Post to code » : chaque élément se modifie comme un document, sans tout régénérer).
- 200+ gabarits de contenus viraux prêts à l'emploi. Catégories démontrées : présentateur IA, publicité de marque créative, promo produit, motion design, vidéos « shoppable », animation, explications. Fonctionne en local ; les modèles image/vidéo/voix peuvent être les nôtres (nos clés API) ou hébergés par Popost (payants chez eux).

## Pourquoi ça nous concerne
- C'est l'outil qui industrialise exactement la consigne de Wilco pour l'agent **Aimant** (24/12) : recopier les mécanismes qui marchent et produire des pièces finies. Usages directs : **Premier Ordre** (reprendre la structure d'un Short finance qui cartonne, avec nos contenus et le renard), **Figélia** (formats UGC viraux), **CurveSonnet** (vidéos shoppable et carrousels TikTok Shop repris de formats prouvés).
- Le carrousel éditable est un plus pour Instagram Premier Ordre et les fiches TikTok Shop : on ajuste texte et visuels sans relancer une génération.

## Vigilances (bloquantes avant usage)
- **Licence non standard** (« Other / NOASSERTION ») : lire le fichier LICENSE et le NOTICE à l'audit ; tant que l'usage commercial n'est pas clair, référence seulement.
- **Mise à jour automatique en arrière-plan** après `npm install -g popost` (le programme se met à jour tout seul entre patchs et mineures) : comportement à neutraliser (`POPOST_NO_AUTO_UPDATE=1`) et à auditer — chez nous, aucun outil ne se met à jour sans contrôle.
- **Droits sur les formats repris** : reprendre une structure, un rythme et une accroche ≠ copier le contenu protégé d'un créateur. Rester sur la mécanique, avec nos textes, nos visuels et nos produits — cohérent avec les règles Premier Ordre (éducation, aucune promesse de gain).
- Modèles hébergés Popost = coûts et envoi de nos assets chez un tiers : préférer nos propres clés/modèles si test il y a.

## Action proposée
À garder en **référence prioritaire pour Aimant** ; test éventuel seulement après audit (licence + auto-update + ce que l'installeur touche sur la machine) et feu vert de Wilco.
