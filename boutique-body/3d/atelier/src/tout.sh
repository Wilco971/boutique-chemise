set -e
cd /home/claude/w3d; PY=v45/bin/python
$PY src/relax.py 2>&1 | grep -E 'body:|tension|rror' ; $PY src/param.py 2>&1 | grep -v Warn | tail -1; $PY src/features.py; $PY src/trims.py 2>&1 | grep -E "^\{|rror" ; $PY src/textures.py fabric skin
