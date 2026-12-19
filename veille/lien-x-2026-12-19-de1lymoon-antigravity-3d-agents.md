# Lien X partagé par Wilco le 19/12/2026 — @de1lymoon : Antigravity, mondes 3D et équipe d'agents

Source : https://x.com/de1lymoon/status/2134032635340976547 (Alex @de1lymoon, 18/12/2026, 16,4 k vues) + article cité du même auteur « Gemini 4 Neon Inc » (03/12/2026, 207,9 k vues). Lu en entier le 19/12.

⚠️ Vigilance noms : « Gemini 4 Neon », « Nano Banana 3 », « GPT-6.2 Astra » = étiquettes des créateurs, **aucune confirmation officielle** (même prudence que « GPT-6.3 Astra »). Les dépôts GitHub cités, eux, sont réels et vérifiables.

## Le post — 10 dépôts pour construire des mondes 3D avec des agents
- sickn33/antigravity-awesome-skills — 3 800+ skills d'agents (dont three.js, jeux)
- google/skills — skills officielles Google
- vudovn/antigravity-kit — règles/skills/agents pour Antigravity
- google-gemini/gemini-skills — skills API/SDK Gemini
- mrdoob/three.js — LE moteur 3D du web
- majidmanzarpour/threejs-game-skills — jeux three.js jouables (gameplay, UI, QA)
- neilsonnn/image-blaster — une image → monde 3D explorable (maillages + son)
- google/model-viewer — modèles 3D sur un site + réalité augmentée
- YouMind-OpenLab/awesome-nano-banana-pro-prompts — **10 000+ prompts Nano Banana Pro avec aperçus, 16 langues**
- chongdashu/cc-skills-nanobananapro — skills Nano Banana + scènes three.js

## L'article — « embaucher » une équipe d'agents en 10 étapes (méthode)
1. Un modèle « CEO » qui planifie et révise, des modèles rapides qui exécutent.
2. L'environnement de travail (fichiers, terminal, navigateur) = le « bureau ».
3. Grille de coût par niveau de réflexion : commencer haut, réserver le max aux échecs.
4. Une charte unique (AGENTS.md) lue par tous les agents ; y ajouter une ligne à chaque erreur répétée.
5. Un fichier de poste par agent.
6. Un orchestrateur qui route planificateur/exécutants.
7. Essaim (/swarm) : coordinateur qui découpe en voies sans chevauchement, workers à contexte propre, worktrees Git si risque de collision, journal partagé en ajout seul.
8. **QA indépendante** : un vérificateur (autre modèle/niveau) qui lit l'artefact réel, jamais le rapport du worker. Règle : 1 vérificateur pour 2–4 workers.
9. Équipement : MCP et skills — seulement ce qui est utilisé (chaque outil reste dans le contexte). Exemple cité : piloter Blender via MCP.
10. **CFO en code** : plafonds durs (tâches/run, tentatives, dollars/run) écrits dans un script, pas dans un prompt ; les tokens de réflexion = 80–90 % de la facture de sortie ; le cache d'entrée divise le coût des fichiers stables.

## Applications pour Wilco
- **CurveSonnet 3D / sites immersifs** : three.js + model-viewer (showroom 3D, AR) et image-blaster (photo produit → scène explorable) rejoignent le chantier Blender de Claude ; à citer dans les briefs.
- **Images (Figélia, pubs)** : la bibliothèque de 10 000+ prompts Nano Banana Pro = matière première pour les prompts d'images réalistes (le modèle qui a servi au test Figélia est de cette famille).
- **Organisation des agents (Skyvant, Premier Ordre)** : la méthode recoupe la nôtre — charte, postes, QA indépendante — plus deux ajouts à retenir : **plafonds de coût codés en dur** et **vérificateur qui lit l'artefact, pas le rapport**.
- Rien installé (code tiers = audit + décision de Wilco, règle du 18/12).
