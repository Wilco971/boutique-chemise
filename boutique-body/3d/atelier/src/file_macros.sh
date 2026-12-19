#!/bin/bash
# gros plans et images éditoriales du site
cd /home/claude/w3d; mkdir -p macros
Z(){ o=$1; shift; [ -f macros/$o.png ] && return; nice -n 5 v45/bin/python src/m_zoom.py "$@" > out/macro_$o.txt 2>&1; n=$1; k=${3%%:*}; cp out/mz_${n}_$k.png macros/$o.png && echo "$o $(date +%H:%M)"; }
RATIO=1.25 Z ed-backless backless Espresso "dos:ar,0,.36:-.45,1,.06:.60" 1500 20
Z mac-neckline brief Cocoa "col:av,0,.25:-.25,-1,.12:.30" 1100 24
Z mac-seat hero Cocoa "fesse:ar,.07,.78:.55,1,.05:.42" 1100 24
Z mac-hooks firm Black "agrafes:av,0,.62:-.5,-1,.05:.26" 1100 24
Z mac-lace fullbody Skin "dentelle:av,.085,1.30:-.3,-1,.0:.26" 1100 24
Z mac-arches highback Cappuccino "arches:av,.04,.68:-.2,-1,.05:.30" 1100 24
Z mac-zip cincher Coffee "zip:av,0,.60:-.45,-1,.1:.26" 1100 24
Z mac-strap strong Cocoa "bretelle:ar,.095,.17:.35,1,.2:.24" 1100 24
RATIO=1.25 Z ed-firm firm Black "ed:av,0,.50:-.6,-1,.02:.62" 1500 20
echo MACROS_FINIES
