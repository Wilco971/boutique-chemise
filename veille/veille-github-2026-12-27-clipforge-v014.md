# Veille GitHub 2026-12-27 — ClipForge passe en v0.14.0 (deux jours après la 0.13.1)

Relevé le 2026-12-27 via le connecteur GitHub (commits, `package.json` et README lus à la source). **Aucune installation faite** : audit de sécurité + feu vert de Wilco requis, comme pour toutes les fiches précédentes.

## Le dépôt
- **xixihhhh/clipforge** — https://github.com/xixihhhh/clipforge
- 1 775 étoiles (+9 vs 25/12), 394 forks. Licence **AGPL-3.0-only** inchangée (confirmée dans `package.json`).
- Rappel : générateur open source photo produit → vidéo de vente (TikTok Shop / Reels / Shorts), produit verrouillé sans déformation, scripts relus par un panel de 5 juges, MCP `clipforge-mcp` (40 outils).

## Ce qui change depuis la fiche du 25/12 (v0.13.1)
- **v0.13.3 le 2026-12-27 à 03 h 01 UTC** (commit `99349e5`) : correctif du manifest — les timelines externes, métadonnées et avertissements sont désormais préservés.
- **v0.14.0 le 2026-12-27 à 07 h 45 UTC** (commit `080c46d`, version confirmée dans `package.json` et dans l'image Docker `0.14.0` du README) : trois apports annoncés dans le commit — **revue portable** (le deck de relecture `review.html` consultable hors ligne, pensé pour le téléphone), **tâches MuxGate récupérables** (les rendus via la passerelle vidéo MuxGate peuvent reprendre au lieu d'être perdus), et un **remix « coffee »** (nouvel exemple complet : une photo de concentré de café froid → storyboard verrouillé → film de 4 plans avec voix native).
- Même matinée : tutoriel pour brancher une passerelle compatible OpenAI (script, images, vidéo) (#69, 07 h 02 UTC) et durcissement des commandes d'installation MCP dans la doc (03 h 17 UTC). Le badge README annonce `clipforge-mcp` **v0.3.4** (0.3.1 au 25/12).

## Pourquoi ça nous concerne
- C'est le dépôt fiché le 22/12 pour **CurveSonnet / GUMBOUM / Maison Tonkin** (photo produit → vidéo TikTok Shop) et **Figélia**. La cadence est très rapide (0.13.1 → 0.14.0 en deux jours) : si un test est décidé un jour, partir de la **0.14.0**, jamais d'une version plus ancienne.
- La revue portable sur téléphone colle à notre façon de valider les rendus (Wilco valide sur son appareil).

## Vigilances (inchangées + une)
- Licence **AGPL-3.0** : usage en service pour des tiers à cadrer juridiquement avant tout usage commercial branché à Skyvant ou aux boutiques.
- Le README pousse une installation via **skills.sh** : on ne passe pas par là (affaire JFrog/skills.sh du 22/12) — audit du dépôt et de ses dépendances d'abord, installation contrôlée ensuite, seulement avec le feu vert de Wilco.
- Marché chinois d'abord (Douyin/Kuaishou/Xiaohongshu) : vérifier la qualité des sorties TikTok Shop US/UE sur nos produits avant tout jugement.
- Aucune installation, aucun test lancé à ce passage.

## Action proposée
Mettre à jour la référence : **ClipForge = v0.14.0** dans le suivi. Test éventuel seulement après audit + feu vert.
