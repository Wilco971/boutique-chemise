# Veille GitHub 2026-12-28 — ClipForge passe en v0.16.0 (le lendemain de la 0.14.0)

Relevé le 2026-12-28 via le connecteur GitHub (commits et `package.json` lus à la source). **Aucune installation faite** : audit de sécurité + feu vert de Wilco requis, comme pour toutes les fiches précédentes.

## Le dépôt
- **xixihhhh/clipforge** — https://github.com/xixihhhh/clipforge
- 1 788 étoiles (+13 vs 27/12), 396 forks. Licence **AGPL-3.0-only** inchangée (confirmée dans `package.json`, version `0.16.0`).
- Rappel : générateur open source photo produit → vidéo de vente (TikTok Shop / Reels / Shorts), produit verrouillé sans déformation, MCP `clipforge-mcp`.

## Ce qui change depuis la fiche du 27/12 (v0.14.0)
- **v0.15.1 le 2026-12-28 à 01 h 24 UTC** (commit `1b2b8b2`) : release intermédiaire, avec `clipforge-mcp` **v0.3.6** (0.3.4 au 27/12).
- **v0.16.0 le 2026-12-28 à 04 h 13 UTC** (commit `d0b5cb0`, version confirmée dans `package.json`) : trois apports annoncés dans le message de release — **contrôles de l'audio parlé** (spoken audio checks), **révisions portables** (la revue portable amorcée en 0.14.0 devient révisable), et **titres partagés** (shared titles).
- Cadence : 0.13.1 (25/12) → 0.14.0 (27/12) → 0.16.0 (28/12). Le projet bouge tous les jours.

## Pourquoi ça nous concerne
- Dépôt fiché le 22/12 pour **CurveSonnet / GUMBOUM / Maison Tonkin** (photo produit → vidéo TikTok Shop) et **Figélia**. Si un test est décidé un jour, partir de la **0.16.0**, jamais d'une version plus ancienne.
- Les contrôles d'audio parlé touchent directement la qualité des voix off des vidéos produit — le point faible habituel de ces outils.

## Vigilances (inchangées)
- Licence **AGPL-3.0** : usage en service pour des tiers à cadrer juridiquement avant tout usage commercial branché à Skyvant ou aux boutiques.
- Ne pas passer par **skills.sh** pour l'installation (affaire JFrog/skills.sh du 22/12) — audit du dépôt et de ses dépendances d'abord, seulement avec le feu vert de Wilco.
- Marché chinois d'abord (Douyin/Kuaishou/Xiaohongshu) : vérifier la qualité des sorties TikTok Shop US/UE sur nos produits avant tout jugement.
- Aucune installation, aucun test lancé à ce passage.

## Action proposée
Mettre à jour la référence : **ClipForge = v0.16.0** dans le suivi. Test éventuel seulement après audit + feu vert.
