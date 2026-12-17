# « Second brain » — @LiorNsnd / Octoways (X, 16/12/2026) — guide lu en entier le 17/12/2026

Source : https://x.com/liornsnd/status/2133241475995418694 → page https://octoways.io/secondbrain (déblocage : coller le lien du post X ; étape « suivre @liornsnd » facultative, passée). Le guide est un document Markdown gratuit de ~14 Ko, « Second Brain — Build It For Me » (copie archivée : guide-original.md dans ce dossier). Aucun prix, aucun e-mail collecté.

## Ce que c'est

Une « mission d'installation » à donner à un Claude disposant d'un accès à l'ordinateur local (fichiers, terminal, Computer Use) : construire un second cerveau personnel avec **Obsidian** (notes locales) + **Git / dépôt GitHub privé** (historique et sauvegarde). Message de démarrage fourni : « Follow the setup mission in this document. Build my second brain on this computer with Obsidian and a private GitHub backup… Do not stop at a plan. »

## Les 7 étapes du guide

1. **Comprendre comment je travaille** — vérifier d'abord les accès réels ; questions une par une (activité, projets en cours, infos toujours perdues, où elles vivent, 3 questions auxquelles les notes doivent répondre, langue) ; proposer une petite structure de dossiers avec un exemple par dossier, à approuver avant création. Pas de méthode universelle imposée.
2. **Préparer l'espace local** — vérifier/installer Obsidian et Git (sources officielles), choisir l'emplacement du coffre, créer les dossiers approuvés + 4 fichiers : `Start Here.md`, `Organisation.md` (quoi va où, outils restés dehors), `AGENTS.md` (règles de travail), `Access-local.md` (chemin local, jamais versionné). Modèles : fiche projet, décision (statut, date, raison, source), note source (origine, dates, contenu).
3. **Sauvegarde GitHub privée** — `.gitignore` strict (`.obsidian/`, `.env`, clés, `Access-local.md`…), périmètre d'envoi approuvé avant création du dépôt, visibilité privée vérifiée, commit/push puis **vérification** (propriétaire, visibilité, ID de commit distant, relecture d'une note). Rappel : un push ≠ synchronisation continue.
4. **Règles pour les sessions futures** — écrire dans `AGENTS.md` : lire `Organisation.md` avant de classer ; chercher avant de créer ; citer la note source et sa date ; distinguer faits confirmés / propositions / affirmations rapportées / manques ; ne capturer que ce qui est demandé explicitement ; demander avant de déplacer/fusionner/supprimer, publier, envoyer, connecter un service ou activer un arrière-plan ; inspecter le diff avant chaque commit ; si absent après recherche raisonnable, le dire au lieu d'inventer. + fichier `second-brain/SKILL.md` portable (méthode capture/recherche/mise à jour).
5. **Prouver que ça marche** — test fictif étiqueté : une session Claude NEUVE doit retrouver le fait enregistré, citer la bonne note et reconnaître le point « non décidé » comme non décidé ; puis test de mise à jour ciblée. Sans test en session neuve, le résultat reste « en attente ».
6. **Mode d'emploi** — `How to use my second brain.md` avec 6 demandes prêtes à copier : capturer, reprendre un projet, retrouver une décision, mettre à jour prudemment, ranger, sauvegarder. Ni base vectorielle ni service externe pour la V1 : recherche de fichiers et liens suffisent.
7. **Terminer avec des preuves** — passation courte : emplacement du coffre, organisation approuvée, tests réussis avec chemins sources et commit vérifié, ce qui est installé/automatique ou non, étapes bloquées et le seul geste attendu de l'utilisateur.

## Pour Wilco : ce qui est déjà en place, ce qui est réutilisable

- **L'équivalent est déjà en service chez lui** : mémoire persistante de Jean (MEMORY.md, sujets, fiches personnes), fichiers de contexte, sauvegardes GitHub, routines automatiques (mails 6 h, planning 18 h) — avec en plus l'exécution, pas seulement des notes. Le guide vise un poste local avec Obsidian ; aucun ordinateur de Wilco n'est appairé et son usage est mobile (iPad/iPhone) : ne pas lancer cette installation telle quelle.
- **À retenir pour améliorer l'existant** : (1) le test de restitution en session neuve (étape 5) comme contrôle qualité périodique de la mémoire ; (2) le modèle « note de décision » (statut, date, raison, source) — déjà largement la pratique, à systématiser ; (3) la règle « un push réussi ne vaut pas synchronisation » — déjà appliquée (vérification des commits).
