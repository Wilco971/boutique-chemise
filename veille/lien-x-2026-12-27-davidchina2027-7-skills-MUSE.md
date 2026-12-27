# Lien X — @DavidChina2027 : 7 projets GitHub à brancher sur Muse

- **Source** : post X de David China (@DavidChina2027), 26/12/2026 19:37 UTC — https://x.com/davidchina2027/status/2136909211615498293 — 164 likes, 13 RT, 45 409 vues, vidéo jointe. Partagé par Wilco le 27/12/2026.
- **Texte (traduit)** : « Un Muse avec des Skills installés et un Muse sans, ce n'est pas la même espèce. Arrête d'apprendre les astuces de prompts : donne-lui ces 7 projets open source et laisse-le évoluer et travailler tout seul. » Le post propose en fin une « méthode paresseuse » : donner le lien à Muse avec l'instruction d'étudier les 7 projets, vérifier sécurité/compatibilité/doublons, filtrer selon les besoins, puis installer après confirmation.

## Les 7 projets

1. **muse-active-learning** (shuo4476-ship-it/…) — « évolution autonome » : face à une tâche inconnue, Muse cherche une solution sur GitHub et transforme l'expérience réussie en nouvelle skill.
2. **Lieflat Less AI Tone** (larashero3-dot/…) — détection et suppression du « ton IA » / ton traduit dans les textes, basé sur un corpus de 5,2 M de caractères (chinois), en gardant le style personnel.
3. **muse-xkit** (Jonnyhlkw/muse-…) — lecture de X (posts publics, commentaires, profils, tendances) sans clé API ni cookie.
4. **find-skills** (vercel-labs/skills…) — méta-skill : Muse cherche lui-même la skill adaptée à un besoin.
5. **muse-video-prompt-skill** (masonmosen/muse-…) — workflow vidéo pour le modèle vidéo intégré de Muse : gabarits de prompts, longues vidéos en segments, contrôle par extraction d'images.
6. **Agent Reach** (Panniantong/Agent…) — veille multi-plateformes : X, Reddit, YouTube, Xiaohongshu, Bilibili ; capture des sujets chauds, recherche et études approfondies.
7. **Remotion** (remotion-dev/remotion) — vidéo programmatique par le code (promos produit, sous-titres dynamiques, animations de données).

## Lecture pour Wilco (état au 27/12, rien installé)

- **Doublons probables avec notre pile** : find-skills recoupe notre recherche de skills ; muse-xkit recoupe notre lecture X par API publique (fxtwitter) ; Remotion déjà connu (fiches video-shotcraft du 26/12, Popost).
- **Pertinence faible** : Lieflat est calibré sur un corpus chinois — sans valeur pour nos textes français ; muse-video-prompt-skill vise le modèle vidéo intégré de Muse, que nous n'utilisons pas (notre vidéo passe par Runware/Higgsfield/éditeurs).
- **À auditer si intérêt** : Agent Reach (veille multi-plateformes pour Aimant et la veille X — mais tout outil qui agrège des comptes connectés se juge sur ce qu'il lit et envoie) ; muse-active-learning (auto-modification des skills = surface de risque maximale, à traiter comme stitch-loop : référence seulement tant que l'audit n'a pas tout passé en revue).
- **Règle maison inchangée** : aucune skill tierce installée sans audit complet + feu vert de Wilco (précédent : skills design Google du 25/12, 8 activées, 3 écartées).
