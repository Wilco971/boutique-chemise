# Audit VoiceStudio — 20/12/2026

Mission : audit + test de VoiceStudio (post @SilenceCaPrompt du 19/12/2026), sur feu vert explicite de Wilco (« Audite VoiceStudio et teste-le », 20/12/2026 00:18). Audit mené en lecture seule sur un clone en quarantaine (`~/workspace/skills-audit/voicestudio-quarantaine/`), aucun script du dépôt exécuté avant la fin de l'audit.

## 1. Identification du dépôt officiel

- **Dépôt retenu : https://github.com/debpalash/VoiceStudio** (développeur : Debpalash / Palash Deb, solo).
- Pourquoi celui-ci : c'est le dépôt canonique — anciennement `debpalash/OmniVoice-Studio` (redirection en place), cité comme référence par les annuaires tiers ; description mot pour mot celle du post X : « the open-source, fully-local ElevenLabs alternative — voice cloning, voice design, video dubbing, dictation, transcription & audiobook creation in 646 languages ». Les dizaines d'autres dépôts « VoiceStudio » trouvés (hi4mamrit, faqundo, imusiro, k2s1…) sont des forks/miroirs du même code.
- **Étoiles : 130 411** · Forks : 14 701 · Créé le 09/04/2026 · **Dernier push : 19/12/2026** (projet très actif).
- **Licence de l'application : AGPL-3.0.** ⚠️ Les licences des **modèles** sont séparées et décisives (voir §4).
- Taille du clone : 183 Mo, 5 310 fichiers. Architecture : application desktop Electron (React) + backend Python FastAPI local + moteurs TTS/ASR enfichables (16 moteurs TTS, 11 ASR annoncés), API locale compatible OpenAI (`/v1/audio/speech`) et serveur MCP sur loopback.

## 2. Inventaire audité

- `scripts/install.sh` (l'installeur « une commande » servi par voicestudio.sh) : lu en entier.
- `scripts/uninstall.sh`, scripts de build : suppressions limitées à leurs propres dossiers temporaires.
- Backend Python (`backend/`) : services d'analytics locale, de mise à jour, de téléchargement de modèles, de cloud sync, paramètres d'écoute réseau.
- Recherche ciblée dans tout le code : télémétrie (PostHog/Sentry/…), `rm -rf`/`sudo`, accès aux secrets/identifiants, hôtes réseau sortants.
- `pyproject.toml` / `uv.lock` : dépendances du backend.
- `backend/config/models.yaml` + `docs/engines/*.md` : moteurs, tailles de modèles, licences, conditions d'accès.

## 3. Résultats de l'audit

### Points propres (vérifiés dans le code)
- **Aucune télémétrie.** PostHog a été proposé puis **rejeté** par le projet (PR #1110) ; le module `backend/services/local_stats.py` est explicitement conçu « read-only, no content, no network » : il agrège uniquement la base SQLite locale de l'utilisateur et ne transmet rien. Aucun SDK Sentry/PostHog/Mixpanel dans le code actuel. (La config gitleaks mentionne d'anciens jetons PostHog retirés de l'historique — vestige, pas une fonction active.)
- **Installeur soigneux** : téléchargement des binaires depuis GitHub Releases uniquement, **vérification SHA-256 obligatoire** (refus d'installer si la somme ne correspond pas), **aucun `sudo`**, aucun `rm -rf` hors de ses propres dossiers temporaires et de staging ; désinstallation = déplacement de l'app dans un dossier récupérable, données préservées.
- **Backend en loopback par défaut** : `uvicorn` écoute `127.0.0.1` (commentaires de sécurité explicites dans `backend/main.py`) ; les surfaces distantes exigent un identifiant/PIN. Seul le point d'entrée Docker écoute `0.0.0.0`, dans le conteneur, avec mapping de port loopback côté hôte.
- **Suppressions Python (`shutil.rmtree`)** : uniquement sur les dossiers de jobs/sorties de l'application elle-même.
- **Aucun accès aux secrets de l'utilisateur** : pas de lecture de `~/.ssh`, de trousseau ou de jetons ; les intégrations cloud optionnelles (OpenAI, OpenRouter, Twilio) utilisent les clés que l'utilisateur saisit lui-même et restent éteintes par défaut.
- **Téléchargements de modèles** : depuis HuggingFace (`huggingface.co`, miroir `hf-mirror.com`) et `download.pytorch.org`, à la demande, révisions épinglées par SHA pour certains moteurs.

### Points de vigilance
- **L'installeur modifie les profils shell** : il ajoute un bloc PATH dans `~/.profile`, `~/.bash_profile`, `~/.bash_login`, `~/.bashrc`, `~/.zshrc` et crée `~/.config/fish/conf.d/voicestudio.fish`, plus un lien symbolique `~/.local/bin/voicestudio`. Bénin et documenté, mais à savoir.
- **Vérifications de mise à jour sortantes** : l'app Electron vérifie les mises à jour environ toutes les 6 h (GitHub) et la galerie de voix fait de même. Aucune donnée personnelle envoyée, mais le trafic existe — le « 100 % local » vaut pour l'audio et les données, pas pour ces contrôles.
- **Cloud Sync optionnel** : un service `cloud_sync` peut synchroniser vers `appapi.voicestudio.sh` (fonction liée aux comptes/Pro). Éteint sans compte ; à laisser éteint.
- **Projet jeune et en bêta active** : créé en avril 2026, changements fréquents ; le README prévient que des choses peuvent casser entre versions.
- Les binaires `bin/omnivoice-tts-*` du dépôt sont des **espaces réservés de 0 octet** (les vrais binaires sont dans les Releases).

## 4. ⚠️ Le point qui change tout pour un usage commercial : les licences des modèles

L'application est AGPL-3.0, mais **chaque moteur a sa propre licence de poids** :

- **Moteur par défaut OmniVoice (k2-fsa) : poids en CC-BY-NC = usage NON commercial.** Vendre ou monétiser de l'audio produit avec le moteur par défaut (vidéos Figélia pour des clients, contenus Premier Ordre monétisés) n'est **pas** couvert. C'est écrit noir sur blanc dans le README du projet.
- Moteurs à licences plus favorables (à vérifier moteur par moteur dans le Model Manager avant tout usage client) : Kokoro et KittenTTS (Apache-2.0), PocketTTS (code MIT, poids CC-BY-4.0 mais **gated** sur HuggingFace derrière un accord d'usage), Supertonic-3 (SDK MIT, poids **OpenRAIL-M** avec restrictions d'usage, acceptation de licence requise dans l'app).
- Conséquence pratique : VoiceStudio est utilisable pour les projets de Wilco **uniquement avec un moteur dont la licence autorise l'usage commercial**, jamais avec le moteur par défaut tel quel.

## 5. Verdict d'audit

**SÛR SOUS CONDITIONS.** Aucun élément malveillant, destructeur ou de collecte de données trouvé ; le code est au contraire défensif (checksums, loopback, refus de télémétrie documenté). Conditions précises :

1. Installer uniquement depuis les Releases GitHub officielles de `debpalash/VoiceStudio` (l'installeur officiel vérifie le SHA-256) — jamais un fork/miroir.
2. **Ne jamais utiliser le moteur par défaut OmniVoice pour un contenu monétisé** (poids CC-BY-NC) ; choisir un moteur à licence commerciale compatible et vérifier sa fiche avant chaque usage client.
3. Laisser **Cloud Sync éteint**, ne pas créer de compte Pro/Cloud, garder le backend en loopback (défaut) et ne pas activer le mode serveur sans identifiant admin.
4. Accepter les deux seuls trafics sortants : téléchargements de modèles (HuggingFace) et contrôles de mise à jour GitHub (~toutes les 6 h).
5. Savoir que l'installeur ajoute un bloc PATH aux profils shell et un lien dans `~/.local/bin`.

## 6. Test de génération — NON RÉALISÉ, blocage exact

Le test demandé (un échantillon français « Bonjour, ceci est un test de VoiceStudio pour Figélia et Premier Ordre. ») n'a pas été exécuté, pour des raisons qui relèvent des règles d'arrêt posées dans la mission :

1. **Moteur par défaut trop lourd** : les poids OmniVoice pèsent **≈ 3,3 Go**, au-dessus du plafond de 2 Go fixé pour ce test.
2. **Aucun GPU sur cette machine** (VM 4 CPU partagés, 7 Go de RAM) et pile backend lourde : le backend exige torch + torchaudio + transformers + pyannote + WhisperX (plusieurs Go d'environnement) pour une application pensée desktop (Electron) ; l'orchestration des moteurs légers passe par l'app elle-même.
3. **Les moteurs légers compatibles français sont fermés par des portails d'acceptation** : PocketTTS (français, CPU, ~100 M de paramètres) a des poids **gated sur HuggingFace** — il faudrait un compte HuggingFace et l'acceptation d'un accord d'usage (création de compte interdite par la mission) ; Supertonic-3 (~400 Mo, ONNX CPU, 31 langues) est **gated par l'acceptation de sa licence OpenRAIL-M dans l'application**, non faisable en mode headless sans installer toute l'app.

Aucune installation n'a été faite dans `~/workspace/skills-audit/voicestudio-test/` (dossier non créé), aucun fichier audio produit, aucune dépense, aucun compte créé, aucune donnée de Wilco utilisée. Le clone d'audit reste en quarantaine dans `~/workspace/skills-audit/voicestudio-quarantaine/`, jamais exécuté.

**Pour débloquer un vrai test** : installer l'application officielle sur une machine de Wilco (Mac/PC, idéalement avec GPU ou Apple Silicon), accepter dans l'app la licence d'un moteur léger compatible français (PocketTTS ou Supertonic-3), puis générer l'échantillon — 10 minutes une fois l'app ouverte. Alternative : Wilco crée/accepte lui-même les conditions HuggingFace de PocketTTS, après quoi le test peut être refait ici.

## 7. Recommandation

Adopter VoiceStudio comme piste sérieuse pour les voix off locales de Figélia et Premier Ordre (zéro coût récurrent, données qui ne sortent pas), **à condition de verrouiller le choix du moteur sur une licence commerciale** (point 4) avant toute production client. Ne pas l'installer sur cette VM : la tester sur une machine de Wilco.
