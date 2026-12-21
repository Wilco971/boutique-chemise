# Pascal Editor — concurrent open source de Revit, piste directe pour Planézia

- Source : post X de @Ark_Nes (Nes Rodríguez, « Arquitecto 3.0 »), 20/12/2026, citant une vidéo de @j_brissonneau
- Lien : https://x.com/ark_nes/status/2134713431680782686
- Lu par Jean le 21/12/2026 (API fxtwitter, jamais l'app X)

## Ce que dit le post (espagnol, traduit)
« Architectes : Revit a maintenant un concurrent qui vaut la peine d'être pris au sérieux. Il s'appelle Pascal : gratuit, open source, fonctionne dans le navigateur, et permet de connecter des agents IA pour créer et modifier des bâtiments. Plus de 26 000 étoiles sur GitHub. » (nombre d'étoiles = chiffre du post, non revérifié dépôt par dépôt)

## Vérifié par Jean (21/12/2026, API GitHub)
- Projet réel : **Pascal Editor**, organisation GitHub `pascalorg` — dépôt principal : https://github.com/pascalorg/editor (« full-featured 3D architectural editor »).
- Écosystème confirmé : `pascalorg/pascal-blender` (ouvrir les scènes Pascal dans Blender, glisser-déposer, éditable), `pascalorg/blender-addon` (import GLB avec niveaux, zones, portes, métadonnées), plugins tiers (ComfyUI-PascalEditor, génération de modèles GLB par IA), et outils MCP d'édition de scène par agents (fork « pascal_editor » avec MCP scene-editing tools).
- Stack : React Three Fiber + WebGPU + Next.js (d'après les forks) — 100 % navigateur.

## Pourquoi c'est important pour Planézia
- PlanFilm vient d'échouer partiellement sur le plan du Gosier (13 murs, 1 seule pièce détectée) : il manque une couche d'édition/correction des murs.
- Pascal est un ÉDITEUR de bâtiment complet dans le navigateur, open source, connectable aux agents IA (MCP) et ponté vers Blender : c'est exactement la brique « corriger et construire le modèle » qui manque à Planézia.
- Test proposé (à décider par Wilco, en attente dans le choix Planézia) : charger la maison du Gosier dans Pascal Editor et vérifier le rendu 3D + la correction des murs, avant de trancher entre les 3 options PlanFilm déjà présentées.
