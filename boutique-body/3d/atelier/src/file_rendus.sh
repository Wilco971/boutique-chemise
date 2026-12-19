#!/bin/bash
# file d'attente des rendus finaux : reprend là où elle s'est arrêtée
cd /home/claude/w3d
for m in strong plunge backless highback firm fullbody cincher brief thong boyshort hero; do
  nice -n 15 v45/bin/python src/m_rendu.py $m face,trois_quarts,dos 1500 20 >> passes/log.txt 2>&1
  nice -n 10 v45/bin/python src/m_teindre.py $m >> passes/assemblage.txt 2>&1
done
echo FIN >> passes/journal.txt
