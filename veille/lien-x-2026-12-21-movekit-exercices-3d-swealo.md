# MoveKit — 697 exercices 3D open source pour apps fitness (Swealo)

- Source : post X de @williammeloads (« so adaptar e botar pra vender » — « juste l'adapter et le mettre en vente »), citant @BasetaTube, 20-21/12/2026 — https://x.com/williammeloads/status/2134758008878182663
- Vérifié par Jean sur GitHub le 21/12/2026 (organisation movekit-dev).

## Les dépôts (vérifiés)
- **movekit-dev/exercise-database** — 328 étoiles, licence **CC-BY-4.0** : base d'exercices ouverte en JSON & CSV (muscles, équipements, alias de salle) avec **aperçus MP4 3D**. Alternative zéro-clé à ExerciseDB, adossée à MoveKit.
- **movekit-dev/agent-skills** — 10 étoiles, **MIT** : plugin agent, skills et **serveur MCP** pour les 697 animations 3D ; compatible Claude Code, Cursor, **Codex**, Copilot. ⚠️ Installation soumise à l'audit de sécurité habituel avant tout usage dans Codex.
- **movekit-dev/movekit** — MIT : SDK et CLI TypeScript des 697 vidéos 3D en boucle, posters et données, **sans clé API**.
- **movekit-dev/muscle-map** — MIT : carte anatomique **SVG interactive** (React / React Native / shadcn), alignée 1:1 avec les **16 muscles** canoniques de la base.
- Annonce du post cité : 697 exercices 3D en **13 langues**, installation en une ligne, aucun compte, **16 muscles et 29 types d'équipement**, gabarits d'apps Expo / Flutter / Swift.

## Usage décidé pour Wilco — SWEALO
- Le chantier de finition de Swealo (lancé le 21/12 au soir) a reçu la ressource en cours de build : vidéos 3D en boucle dans le lecteur de séance, carte musculaire SVG pour les « muscles travaillés en direct » (le format viral @tivollem à 9,4 M de vues), attribution CC-BY-4.0 affichée dans l'app.
- Le MCP/agent-skills MoveKit pour Codex : candidat utile pour les futurs builds fitness — **audit de sécurité avant installation** (règle du 18/12), non installé à ce jour.
