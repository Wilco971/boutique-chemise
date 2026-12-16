# MoneyPrinterTurbo — outil open source de production automatique de vidéos courtes

Post de @Lucy_love_AI (露西的百宝箱, « le coffre aux trésors de Lucy »), publié le 16 décembre 2026 : https://x.com/lucy_love_ai/status/2133081460618006980
Vidéo du post archivée en local : `video.mp4` (41 secondes, 1888×720) + 2 images extraites (`frame-05s.jpg`, `frame-25s.jpg`).

Marqueurs utilisés dans ce fichier : **[Post]** = ce que l'auteure affirme ; **[GitHub]** = ce que le dépôt officiel montre réellement (vérifié le 16/12/2026) ; **[Non vérifié]** = affirmation sans preuve accessible.

---

## 1. Le post — texte original et traduction fidèle

Texte original (chinois) :

> 🚨这可能是你离"印钞机"最近的一次，而且完全免费。
> 一个中国开发者刚在 GitHub 上开源了一个工具，star 已经超过 10 万。它叫 MoneyPrinterTurbo。
> 说白了就是一台量产短视频的机器，抖音、快手、视频号直接发，你几乎什么都不用干。
> 怎么用（为什么它正在刷屏）：
> 1. 给它一个主题或关键词
> 2. AI 写出完整脚本
> 3. 自动生成配音
> 4. 生成字幕
> 5. 自动找素材并放好
> 6. 全部剪完，直接把成片给你
> 一条流水线，几分钟搞定。
> 以前你得开五六个工具，每个都要花钱，还耗时间。现在全给你整合到一起，免费，不限量。
> 已经在用的人，光靠短视频一个月能挣 4 万到 7 万元人民币。
> 差距很直接：他们付订阅费。你一分钱不花。
> 安装 5 分钟。代码 100% 开源。
> 现在就收藏这条。
> 下一条评论我放官方 GitHub 链接，免费下载：

Traduction fidèle :

> 🚨 C'est peut-être la fois où tu es le plus proche d'une « machine à imprimer des billets », et c'est entièrement gratuit.
> Un développeur chinois vient de mettre en open source sur GitHub un outil dont les étoiles dépassent déjà les 100 000. Il s'appelle MoneyPrinterTurbo.
> En clair, c'est une machine à produire des vidéos courtes en masse : tu publies directement sur Douyin, Kuaishou et les Comptes Vidéo (WeChat), tu n'as presque rien à faire.
> Comment ça s'utilise (et pourquoi il est en train d'inonder les écrans) :
> 1. Tu lui donnes un thème ou un mot-clé
> 2. L'IA écrit le script complet
> 3. La voix off est générée automatiquement
> 4. Les sous-titres sont générés
> 5. Les images et vidéos d'illustration sont trouvées et placées automatiquement
> 6. Tout est monté, le produit fini t'est livré directement
> Une seule chaîne de production, bouclée en quelques minutes.
> Avant, il fallait ouvrir cinq ou six outils, chacun payant, et ça prenait du temps. Maintenant tout est intégré au même endroit, gratuit, sans limite.
> Les gens qui l'utilisent déjà gagnent, rien qu'avec les vidéos courtes, 40 000 à 70 000 yuans par mois.
> L'écart est simple : eux paient un abonnement. Toi, tu ne dépenses pas un centime.
> Installation en 5 minutes. Code 100 % open source.
> Enregistre ce post tout de suite.
> Dans le commentaire suivant, je mets le lien GitHub officiel, téléchargement gratuit :

---

## 2. Le lien GitHub officiel

- **[Post]** L'auteure annonce le lien officiel « dans le commentaire suivant ». **Ces réponses à son propre post ne sont pas récupérables sans compte X** (même limite que pour les fils précédents : l'API publique ne renvoie pas les réponses). Le lien exact qu'elle a posté n'a donc pas pu être lu.
- **[GitHub]** Le dépôt retrouvé par recherche du nom exact, et c'est sans ambiguïté le dépôt officiel (le plus étoilé de très loin, les autres résultats sont des miroirs/forks) :
  - **https://github.com/harry0703/MoneyPrinterTurbo**
  - Propriétaire : harry0703. Description : « 利用 AI 大模型和自动化工作流，根据主题或关键词一键生成高清短视频。Generate HD short videos from a topic or keyword with an automated AI workflow. »
  - **149 429 étoiles** et 24 131 forks au 16/12/2026 — l'affirmation « plus de 100 000 étoiles » du post est donc **vraie, et même dépassée**.
  - Licence : **MIT**. Langage : Python. Créé le 11/03/2024.
  - **Actif** : dernier push le 16/12/2026 (le jour même du post), dépôt mis à jour en continu, 106 issues ouvertes.
  - Sujets GitHub : ai-video-generator, tiktok, instagram-reels, youtube-shorts, subtitles, text-to-speech, ffmpeg, llm.

## 3. Ce que montre la vidéo du post

Enregistrement d'écran de 41 secondes (images extraites archivées) :
- À 5 s : téléchargement d'un package « MoneyPrinterTurbo-Portable-Windows-1.2.6.7z » depuis un Google Drive (page « fichier trop volumineux pour l'aperçu »).
- À 25 s : la page GitHub du projet, avec un badge affichant **83K étoiles** et « #1 Repository Of The Day » (GitHub Trending) — la vidéo a donc été tournée quand le dépôt comptait ~83 000 étoiles ; il en compte 149 429 aujourd'hui.

---

## 4. Ce que l'outil fait VRAIMENT — d'après son README GitHub [GitHub]

### Le pipeline
Entrée : un **thème ou un mot-clé** (ou un script personnalisé). L'outil enchaîne automatiquement : génération du script par un LLM → recherche et téléchargement des images/vidéos d'illustration → voix off → sous-titres → musique de fond → montage et rendu final. Génération **par lots** possible (plusieurs vidéos d'un coup), historique des tâches et progression par étape. Quatre modes d'usage : **interface web (WebUI), API, CLI et « AI Agent »**.

### Les modèles (script)
Le script est écrit par un LLM au choix de l'utilisateur, via sa propre clé API : OpenAI, Anthropic Claude, Google Gemini, DeepSeek, Kimi/Moonshot, Qwen (Alibaba), Azure OpenAI, xAI Grok, MiniMax, Ollama en local, plus une longue liste de passerelles compatibles OpenAI (OpenRouter, LiteLLM, OneAPI, etc.). **L'outil lui-même est gratuit, mais les appels LLM passent par les clés de l'utilisateur** — coût réel selon le fournisseur choisi.

### Les images et vidéos d'illustration (素材)
- Banques libres via API : **Pexels (gratuit), Pixabay (gratuit), Coverr**, et une plateforme chinoise (Aigei).
- Fichiers **locaux** de l'utilisateur (ses propres images/vidéos).
- Génération d'images : services compatibles OpenAI, ou un service local SDXL fourni avec le projet.
- Génération vidéo par IA possible via des comptes tiers connectés (Kling, Google Veo 3.1 / Flow, Seedance via Dreamina) — ce sont les comptes/abonnements de l'utilisateur, pas une fonction gratuite intégrée.
- Réglages : durée des plans, vitesse, transitions, recadrage ou bandes pour adapter le format, correspondance素材 aléatoire ou séquentielle.

### Voix, sous-titres, musique
- Voix off : **Edge TTS intégré (gratuit, sans clé API)**, ou Azure Speech, ElevenLabs, MiniMax, Google Gemini, Kokoro, Fish Audio, Chatterbox, etc. Clonage de voix possible (VoxCPM, à partir d'un audio de référence).
- Sous-titres : générés depuis les horodatages TTS ou par **Whisper en local** ; affichage phrase par phrase ou mot à mot, animation « pop », police/position/couleur/taille/ contour réglables.
- Musique : bibliothèque aléatoire, fichiers locaux, ou génération (services tiers).

### Sorties et publication
- Formats : **9:16 (1080×1920), 16:9 (1920×1080), 1:1 (1080×1080)**.
- **Publication automatique** vers TikTok, Instagram et YouTube Shorts, avec titre, description et hashtags générés par le LLM.
- Installation : Python 3.11+, Docker, package pip officiel, version portable Windows ; GPU non obligatoire (utile pour Whisper local et les gros lots). Configuration minimale annoncée : 4 cœurs / 4 Go de RAM.

### En résumé [GitHub]
C'est un **assembleur automatique** : texte IA + voix de synthèse + images/vidéos de banques libres + sous-titres + musique, montés par FFmpeg. Il ne filme personne et ne génère pas, par lui-même, de personnage qui parle face caméra.

---

## 5. Ce qui est affirmé mais NON vérifié

- **[Non vérifié — marketing]** « Les utilisateurs gagnent 40 000 à 70 000 yuans par mois rien qu'avec les vidéos courtes » : aucune source, aucun cas documenté dans le post ni sur le dépôt. C'est l'argumentaire type des posts d'affiliation/promotion d'outils. **À ne jamais reprendre comme un fait.**
- **[Non vérifié]** « Installation en 5 minutes » et « gratuit, sans limite » : le code est bien gratuit et open source (MIT), mais l'usage réel suppose des clés API LLM (souvent payantes) et des clés Pexels/Pixabay ; la voix Edge TTS est le seul maillon réellement gratuit sans clé.
- **[Post, confirmé depuis]** « Plus de 100 000 étoiles » : vrai (149 429 au 16/12/2026).

---

## 6. Applicabilité pour Wilco — Figélia

Figélia vend des **vidéos UGC photoréalistes produites par une figure IA** (l'abonné ne génère rien lui-même ; modèle de référence : Arcads / HeyGen / Visaj). MoneyPrinterTurbo ne fait pas la même chose, mais son architecture est directement instructive :

**Ce que ce pipeline peut apporter ou inspirer à Figélia :**
- **Le schéma d'usine complète en open source** : un seul enchaînement thème → script LLM → voix →素材 → sous-titres → musique → rendu → **publication automatique TikTok/Instagram/YouTube Shorts**. C'est exactement le type de chaîne que Figélia doit industrialiser ; ici elle existe, gratuite, sous licence MIT (réutilisable même commercialement), en Python, avec API et CLI — donc pilotable par les agents de Wilco.
- **La génération par lots et l'historique des tâches** : modèle à copier pour produire les vidéos quotidiennes des abonnés en série, avec suivi d'avancement par étape.
- **Les briques gratuites ou quasi gratuites** : Edge TTS (voix off sans clé), Whisper local (sous-titres), Pexels/Pixabay (illustrations d'appoint), FFmpeg (montage) — utiles pour les vidéos d'ambiance, les B-rolls et les contenus secondaires de Figélia, à coût marginal nul.
- **La publication automatique multi-plateformes** avec titres/hashtags générés par LLM : brique directement transposable à la distribution Figélia et aux réseaux de Skyvant.

**Ses limites évidentes face à Figélia :**
- **Aucun avatar UGC** : l'outil assemble des images de banques d'images avec une voix off ; il n'y a **personne qui parle face caméra**, pas de visage récurrent, pas de synchronisation labiale d'un personnage. Or c'est précisément le produit Figélia (une figure photoréaliste qui présente et vend). MoneyPrinterTurbo ne remplace ni HeyGen, ni Arcads, ni la génération d'avatars.
- **Rendu générique** : les vidéos produites se ressemblent toutes (stock + voix de synthèse + gros sous-titres) — le format saturé des chaînes « faceless » automatisées, à l'opposé du positionnement premium et personnalisé de Figélia.
- **Coûts cachés** : hors Edge TTS, chaque maillon de qualité (LLM, voix premium type ElevenLabs, génération vidéo Kling/Veo) passe par les clés et abonnements de l'utilisateur.
- **Publication pensée Chine d'abord** dans le post (Douyin, Kuaishou, WeChat) ; le dépôt couvre TikTok/Instagram/Shorts, mais la conformité (droits des素材, règles des plateformes sur le contenu automatisé de masse) reste à la charge de l'exploitant.

**Conclusion d'usage** : à garder comme **référence d'architecture et boîte à briques gratuites** (TTS, sous-titres, montage, publication) pour la chaîne Figélia — pas comme moteur de production des vidéos UGC elles-mêmes.

---

## Fichiers archivés (local)
- `video.mp4` — vidéo du post (41 s, 6,0 Mo, 1888×720)
- `frame-05s.jpg` — image extraite à 5 s (téléchargement du package portable Windows)
- `frame-25s.jpg` — image extraite à 25 s (page GitHub, badge 83K étoiles)
- `README.md` — le présent fichier

## Non récupéré
- Le commentaire de l'auteure contenant son lien GitHub officiel (réponses à son propre post inaccessibles sans compte X) — le dépôt officiel a été retrouvé et vérifié directement sur GitHub (voir section 2).
