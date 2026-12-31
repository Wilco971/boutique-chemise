# Veille X — @xuliang198241 : MuseDive, Muse prend le contrôle du téléphone (partagé par Wilco le 28/12/2026, lu et traité le 31/12)

Source : https://x.com/xuliang198241/status/2137450980698620272 (28/12 07:30 UTC, lu via l'API publique ; post en chinois, traduit par Jean)

## Ce que c'est

Un développeur a publié en open source **MuseDive**, qui permet à Muse de voir l'écran d'un téléphone et de le piloter (toucher, glisser, taper du texte, écouter la voix) :

- **iPhone** (github.com/notef-neighbor/musedive-iphone) : deux canaux — partage d'écran pour « voir », et une carte de développement ESP32 Bluetooth (ESP32, S3, C3, C6) qui simule un clavier/souris Bluetooth pour « agir ». Sans jailbreak ni compilation Xcode ; après le premier appairage, peut fonctionner sans Mac. Démonstration de l'auteur sur iPhone 14 / iOS 27.2 (Réglages, Notes, App Store, saisie japonaise et emoji).
- **Android** (github.com/notef-neighbor/musedive-android) : même auteur, via les permissions d'accessibilité, sans matériel supplémentaire.
- L'auteur lui-même prévient : ne pas confier paiements, suppressions ou envois à l'automatisation sans contrôle ; raccrocher un appel vocal n'arrête pas forcément la tâche (bouton Stop dans l'app).

## Évaluation pour Wilco (règle : appliquer, ou dire pourquoi on n'applique pas)

Le sujet touche sa friction n° 1 : les passages qui dépendent du navigateur de son appareil (X, Brevo, YouTube Studio, TikTok) sautent quand l'appareil est hors ligne ou non pilotable.

**Non-application à ce stade, pour trois raisons explicites :**
1. **Achat requis** côté iPhone (carte ESP32) — dépense à décider par Wilco, pas un geste anodin.
2. **Sécurité** : code tiers non audité avec un accès de contrôle quasi total au téléphone (comptes réels, données personnelles) — les règles de Wilco imposent un audit avant toute installation, et l'enjeu ici est maximal.
3. **Besoin non bloquant aujourd'hui** : l'appairage actuel donne déjà un accès partiel aux appareils ; les blocages récents venaient d'appareils hors ligne, ce que MuseDive ne résout pas (un téléphone éteint ou hors réseau reste impilotable).

**À surveiller** : si le pilotage de l'appareil devient le goulot qui bloque des revenus de façon répétée, rouvrir le dossier avec audit du code source des deux dépôts avant toute décision.
