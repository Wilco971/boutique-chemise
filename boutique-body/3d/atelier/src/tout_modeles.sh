#!/bin/bash
# fabrique complète : coupe, dessin, finitions, textures
cd /home/claude/w3d
for m in $1; do for e in m_fabrique m_motifs m_finitions; do v45/bin/python src/$e.py $m 2>&1 | grep -E 'rror|File|sommets' ; done; done
v45/bin/python - "$1" <<'P' 2>&1 | tail -1
import sys; sys.path.insert(0,'/home/claude/w3d/src'); import m_scene
for n in sys.argv[1].split(): m_scene.textures(n)
print('textures',sys.argv[1])
P
