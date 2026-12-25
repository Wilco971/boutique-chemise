# Veille GitHub 2026-12-25 — OpenShorts (mutonby/openshorts) : vidéos longues → Shorts viraux, open source MIT, pilotable par agent (MCP)

Relevé le 2026-12-25 via le connecteur GitHub (recherche, commits et README lus à la source : https://github.com/mutonby/openshorts). **Aucune installation faite** : audit de sécurité + feu vert de Wilco requis, comme pour tout outil tiers.

## Le dépôt, chiffres vérifiés à la source
- **mutonby/openshorts** — **10 831 étoiles**, 2 316 forks, 878 commits, licence **MIT**.
- Actif : derniers commits le 2026-12-23 (correctifs API/auth/transcription), dépôt mis à jour le 2026-12-25.
- **Aucune release ni tag publié** (0 release) : le versionnage est encore immature malgré la popularité — à garder en tête avant tout usage régulier.
- À ne pas confondre avec `gameplayxx111/openshorts` (20 étoiles, inactif depuis mai 2026), qui reprend le même nom.

## Ce que ça fait
Alternative open source à OpusClip, en trois outils :
1. **Clip Generator** : on colle un lien YouTube ou un fichier long (podcast, interview, webinaire, live) → détection des moments forts (Gemini, score de viralité par clip), recadrage 9:16 intelligent avec suivi de visage (MediaPipe + YOLOv8 ; mode « deux intervenants empilés » avec sous-titres sur la couture), sous-titres mot à mot incrustés (faster-whisper), accroche écrite automatiquement, éditeur de clips au niveau du mot.
2. **AI Shorts (UGC)** : vidéos marketing avec acteurs IA (lip-sync, voix off, b-roll, sous-titres TikTok) depuis une description produit ou une URL — modes annoncés ~0,65 $ (éco) à ~2 $ (premium) par vidéo, via des API externes (fal.ai / ElevenLabs selon la configuration).
3. **YouTube Studio** : titres IA, miniatures avec visage, descriptions avec chapitres.
- **Pilotable par agent** : serveur MCP (`/mcp`), API REST + clés, webhooks de fin de job, CLI, skill d'agent et exemples n8n — donc branchable sur nos chaînes d'agents sans interface manuelle.
- **Auto-hébergement Docker gratuit, sans filigrane et sans limite** (8 Go de RAM minimum ; GPU NVIDIA optionnel ; LLM local possible via Ollama/LM Studio sans clé Google). Version cloud hébergée : gratuit limité (filigrane), payant dès 12 $/mois avec publication automatique (Upload-Post) et « Autopilot » (chaque nouvelle vidéo YouTube devient des Shorts planifiés) — **toute dépense reste soumise à l'accord de Wilco**.

## Usage concret chez Wilco
- **Premier Ordre** : transformer les formats longs (analyses, lives, interviews marché) en Shorts/Reels/TikTok sous-titrés avec accroche et score de viralité — exactement la mécanique « découper ce qui marche » de l'agent Aimant, sans payer OpusClip. Le MCP permet à un agent de lancer le découpage et de récupérer les clips.
- **Figélia / CurveSonnet** : le module AI Shorts UGC est une piste de secours à comparer à ClipForge (fiché le 22/12) et à la chaîne Runware/Higgsfield — à tester sur UN même brief produit avant de choisir.
- **Swealo / contenus longs** : même logique de recyclage long → court.

## Vigilances (audit avant tout usage)
- **Les vidéos UGC générées alimentent une galerie publique** (chaque vidéo a sa page SEO publique sur openshorts.app) : ne jamais y envoyer de visuels produits non publiés ni de contenus de marque sensibles sans avoir vérifié le réglage/la voie auto-hébergée.
- Le mode auto-hébergé exige ses propres clés API (Gemini, ElevenLabs, fal.ai…) : les coûts par vidéo restent réels, seul le logiciel est gratuit.
- 0 release publiée : pas de version épinglable proprement ; en cas de test, figer un commit précis et auditer le code (le dépôt touche à yt-dlp, aux comptes sociaux via Upload-Post et à des clés API).
- Publication automatique vers les réseaux : chez nous, les règles de publication par plateforme restent celles déjà posées (jamais d'envoi sans le cadre validé).
