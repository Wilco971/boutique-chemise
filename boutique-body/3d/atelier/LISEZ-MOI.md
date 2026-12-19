# Atelier 3D CurveSonnet

Scripts qui fabriquent les bodys 3D, du corps au GLB web. Ils tournent avec Blender 4.5 en module Python (`bpy`). Le modèle MT000459 sert de base aux modèles suivants.

## Installation

Les scripts attendent le dossier de travail `/home/claude/w3d`.

```bash
python3.11 -m venv v45
v45/bin/pip install bpy==4.5.17 numpy scipy opencv-python-headless pillow
gcc -O3 -march=native -shared -fPIC -o src/rast.so src/rast.c -lm
cd web && npm install
```

Données du corps, toutes sous licence CC0 (usage commercial libre) :

| Source | Dossier attendu |
|---|---|
| npm `ara3d-data@1.3.1` | `dl/ara/package` |
| PyPI `makehuman==1.3.2` | `dl/mh/x/makehuman` |

## Fabrication, dans l'ordre

| Étape | Commande | Résultat |
|---|---|---|
| Silhouette, coupe, tension du tissu, patron, finitions, textures | `bash src/tout.sh` | `out/`, `tex/` |
| Finitions allégées pour le web | `v45/bin/python src/t_web.py` | `out/t2w.pkl` |
| Ombres et couleur de peau | `v45/bin/python src/bake.py` | `tex/` |
| Aperçu rapide | `v45/bin/python src/t_scene.py cocoa face,trois_quarts,dos 900 24` | `out/` |
| Rendus studio | `v45/bin/python src/rendu_final.py cocoa:trois_quarts,face,dos` | `final/` |
| GLB brut, puis GLB allégé | `v45/bin/python src/glb.py`, puis `node optim.mjs` dans `web/` | `web/` |
| Fichier Blender | `v45/bin/python src/blend.py modele.blend` | `.blend` |
| Contrôle qualité | `MOTS_INTERDITS=… v45/bin/python src/qa.py modele.glb modele.blend` et `node valide.mjs modele.glb` | 14 points |

## Où régler quoi

| Réglage | Fichier |
|---|---|
| Morphologie et pose | `src/shape.py` (`MORPH`, `ARM`) |
| Lignes de coupe du vêtement | `src/garment.py` (`FRONT`, `ARMF`, `SIDE`, `BACK`) |
| Maille, côtes, fronces, lignes ajourées | `src/features.py` |
| Biais, ourlets, bretelles, boucles | `src/trims.py` |
| Couleurs | `src/couleurs.json` (rendus), `WEBCOL` dans `src/glb.py` (web) |
| Lumière studio et fond #E7DFD5 | `src/scene.py` |
