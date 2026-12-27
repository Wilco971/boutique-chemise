# Veille GitHub 2026-12-27 — rea-video : décomposer n'importe quelle vidéo plan par plan pour la refaire avec notre produit

Relevé le 2026-12-27 via le connecteur GitHub (dépôt, README et licence lus à la source). **Aucune installation faite** : audit de sécurité + feu vert de Wilco requis.

## Le dépôt
- **JuneYaooo/rea-video** — https://github.com/JuneYaooo/rea-video
- 22 157 étoiles, 3 093 forks, 8 issues ouvertes. Créé le 2026-10-29. Licence **Apache-2.0** (licence commerciale propre, contrairement à Popost fiché le 26/12).
- Python (≥ 3.10) + FFmpeg. Conçu pour les agents : tourne dans **Claude Code / Codex** comme CLI et comme plugin d'agent.
- Principe : on lui donne une vidéo, il la **décompose plan par plan** et dit pour chaque plan si c'est **filmé, généré par IA ou fait en code**, puis **comment la refaire**. La décomposition sort dans **VIDEO.md**, un format ouvert (videomd) que les agents relisent couche par couche.
- Démonstration du README : à gauche une pub TikTok filmée au téléphone (un décor, deux positions de caméra), à droite son remake IA avec un autre produit (8 plans, 3 générations) — l'outil distingue les deux et documente la recette.
- Très actif : plusieurs commits le 2026-12-27 même (les agents peuvent regarder les clips ou lire les images selon ce qu'ils voient, détection de la langue des prompts, corrections stop-motion, récupération de la dernière image d'une vidéo, invalidation du cache quand la source change).

## Pourquoi ça nous concerne
- C'est l'**étape d'analyse** qui manquait à la méthode d'**Aimant** : avant de recopier un format qui cartonne, on obtient sa recette exacte (nombre de plans, cadrages, ce qui est réel vs IA, générations nécessaires). Complète les deux fiches du 26/12 : **Popost** (refaire depuis un lien, licence floue) et **video-shotcraft** (créer des promos Remotion). Ici : comprendre d'abord, avec une licence Apache-2.0 propre.
- Usages directs : **Premier Ordre** (décortiquer les Shorts finance qui percent avant de produire les nôtres), **CurveSonnet / GUMBOUM** (analyser une pub produit virale et la refaire avec notre produit, comme la démo TikTok du README), **Figélia** (savoir quels plans d'une UGC sont filmés ou générés, et à quel coût de génération).

## Vigilances
- **Arnaque signalée par l'auteur lui-même** dans le README : un jeton crypto utilise le nom du projet ; l'auteur n'a lancé aucun jeton et le désavoue. Ne rien acheter, ne suivre que le dépôt GitHub officiel.
- Refaire la **mécanique** d'une vidéo (structure, plans, rythme) ≠ copier son contenu protégé : nos textes, nos visuels, nos produits — même règle que pour Popost.
- L'analyse envoie les images de la vidéo au modèle de vision de l'agent : ne pas y passer de contenus clients confidentiels sans cadre.
- Aucune installation à ce passage : audit (ce que le CLI installe et exécute) + feu vert de Wilco avant tout test.

## Action proposée
Garder en **référence prioritaire pour Aimant**, devant Popost (licence claire, analyse avant remake). Test éventuel sur une pub TikTok publique de concurrent CurveSonnet, après audit + feu vert.
