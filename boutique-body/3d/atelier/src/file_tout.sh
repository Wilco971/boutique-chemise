#!/bin/bash
# GLB des dix modèles, puis file des rendus finaux
cd /home/claude/w3d
for m in brief thong boyshort strong plunge backless highback firm fullbody cincher; do v45/bin/python src/m_glb.py $m > out/glb_$m.txt 2>&1 || echo "GLB $m en erreur"; (cd web && node optim_m.mjs $m tous > ../out/opt_$m.txt 2>&1) || echo "optim $m en erreur"; echo "glb $m $(stat -c %s web/m/$m.glb)"; done
echo GLB_FINIS
./src/file_rendus.sh
