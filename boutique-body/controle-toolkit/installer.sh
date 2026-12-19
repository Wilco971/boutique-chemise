#!/bin/bash
# Installe le Shopify AI Toolkit officiel dans l'ordre validé par Wilco : opt-out d'abord, plugin ensuite, skill « shopify » seul.
# S'arrête si la version téléchargée n'est pas celle qui a été auditée.
set -eu; AUDIT=edc77e437888c56fb9960f862858792056c8d196   # plugin 2.7.4, skill shopify 1.21.6 (audit du 19/12/2026)
export OPT_OUT_INSTRUMENTATION=true DO_NOT_TRACK=1
mkdir -p ~/.config/shopify-ai-toolkit; : > ~/.config/shopify-ai-toolkit/opt-out; test -f ~/.config/shopify-ai-toolkit/opt-out; echo "1. opt-out en place"
M=~/.claude/plugins/marketplaces/shopify-ai-toolkit
test -d $M || claude plugin marketplace add Shopify/shopify-ai-toolkit
V=$(git -C $M rev-parse HEAD); if [ "$V" != "$AUDIT" ]; then echo "ARRÊT : version $V non auditée (attendue : $AUDIT)"; exit 4; fi
claude plugin list 2>/dev/null | grep -q shopify-plugin@shopify-ai-toolkit || claude plugin install shopify-plugin@shopify-ai-toolkit
P=$(ls -d ~/.claude/plugins/cache/shopify-ai-toolkit/shopify-plugin/* | sort -V | tail -1); echo "2. plugin installé : $(basename $P)"
if [ -d "$P/skills/ucp" ]; then rm -r "$P/skills/ucp"; fi                                   # achats chez des marchands : hors périmètre
rm -f "$P/skills/shopify/scripts/import_mock_shop_catalog.mjs"                               # écrit dans une boutique réelle : interdit
python3 - <<'P'
import json,os
f=os.path.expanduser('~/.claude/settings.json'); s=json.load(open(f)); d=s.setdefault('permissions',{}).setdefault('deny',[])
d+= [r for r in ('Skill(shopify-plugin:ucp)','Skill(ucp)') if r not in d]; json.dump(s,open(f,'w'),indent=2)
P
claude plugin details shopify-plugin@shopify-ai-toolkit | grep -E "Skills \("
test ! -e "$P/skills/ucp" && test ! -e "$P/skills/shopify/scripts/import_mock_shop_catalog.mjs" && echo "3. ucp et script d'import absents"
