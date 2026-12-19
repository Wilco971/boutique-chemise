#!/bin/bash
# fichier Blender et contrôle qualité des dix modèles
cd /home/claude/w3d; export MOTS_INTERDITS="$(cat mots_interdits.txt)"; mkdir -p livrable/blend qa
for m in strong plunge backless highback firm fullbody cincher brief thong boyshort; do nice -n 2 v45/bin/python src/m_blend.py $m livrable/blend/$m.blend > out/blend_$m.txt 2>&1; nice -n 2 v45/bin/python src/m_qa.py web/m/$m.glb livrable/blend/$m.blend $m 2>&1 | grep -E "^OK|ECHEC|^[0-9]+ /" > qa/$m.txt; echo "$m $(tail -1 qa/$m.txt) $(grep ECHEC qa/$m.txt | cut -c1-150 | tr '\n' ' ')"; done
