# Cinetic v3 — skill de motion design pour Claude Code / Codex

Source : post X de @joaopedroiaa (16/12/2026) citant @LexnLin — https://x.com/joaopedroiaa/status/2133322568807706740
Dépôt vérifié : **github.com/Leonxlnx/cinetic** (Leon Lin), licence **MIT**, gratuit.

## Ce que c'est

Un skill qui transforme l'agent de code (Claude Code ou Codex) en réalisateur de vidéos de lancement produit : on décrit le produit en une phrase, on demande une durée (~20 s), et l'agent écrit le film **en code** (typographie cinétique qui bouge sur la musique, coupes calées sur le rythme), rend la vidéo avec FFmpeg, et livre **la vidéo + le code source** — on peut ensuite changer un mot ou une couleur sans tout refaire.

- v3 = « Cinetic Studio » (Python : skia, uharfbuzz, OpenCV, FFmpeg) ; le kit v2 Remotion (React) est inclus dans le dépôt.
- Scripts par métier : `kinetic.py` (typo animée), `sound.py` / `rhythm.py` (musique et coupes), `tempo.py` (**repère les passages trop lents du montage** pour resserrer avant de poster), `review.py` (contrôle de l'export).
- Installation Claude Code : `/plugin marketplace add Leonxlnx/cinetic` puis `/plugin install cinetic@cinetic`. Ou via le CLI skills : `npx skills add Leonxlnx/cinetic --skill cinetic-studio`. Prérequis : Python 3.10+, FFmpeg.

## Les deux pièges signalés par le post (vérifiés dans la doc)

1. **Par défaut, le rendu est horizontal 1920×1080.** Pour Reels/TikTok, demander le **vertical 1080×1920 dès la première demande** : la scène entière est pensée dans le format dès le départ, on ne recadre pas après coup.
2. La musique et les sons viennent de sources externes : **vérifier la licence de chaque piste** avant de publier un film qui l'utilise.

## Application pour Wilco

- **Figélia** : les vidéos de lancement et de démonstration de l'app (le skill fait exactement le format « film de lancement produit »).
- **GUMBOUM / CurveSonnet** : annonces de lancement verticales pour TikTok/Reels, texte qui bouge sur la musique, modifiables en code (changer l'offre ou la couleur sans régénérer).
- À installer dans le Claude Code de Wilco (2 commandes, fichier prêt : `~/workspace/ecommerce-1688/message-claude-cinetic-install.txt`). Jean ne peut pas l'installer à sa place dans son Claude.
