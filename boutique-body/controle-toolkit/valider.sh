#!/bin/bash
# Contrôle du thème avec le skill officiel « shopify » (aucun envoi : opt-out vérifié d'abord, aucune écriture en boutique)
# usage : valider.sh <dossier du thème> [sortie.json]
set -u; export OPT_OUT_INSTRUMENTATION=true DO_NOT_TRACK=1
test -f ~/.config/shopify-ai-toolkit/opt-out || { echo "opt-out absent : arrêt"; exit 3; }
S=$(ls -d ~/.claude/plugins/cache/shopify-ai-toolkit/shopify-plugin/*/skills/shopify/scripts | sort -V | tail -1); T=$(realpath "$1"); O=${2:-/tmp/validation-theme.json}
F=$(cd "$T" && find layout sections snippets templates config locales blocks -type f \( -name '*.liquid' -o -name '*.json' \) 2>/dev/null | sort | paste -sd,)
node --no-deprecation "$S/validate.mjs" --api liquid --theme-path "$T" --files "$F" --json > "$O" 2> "${O%.json}.err"
python3 - "$O" <<'P'
import json,sys,collections
r=json.load(open(sys.argv[1]))['responses']; c=collections.Counter(x['result'] for x in r)
for x in r:
    if x['result']!='success': print(x['result'].upper(),x['resultDetail'])
print(f"{len(r)} fichiers : {c['success']} sans remarque, {c['inform']} avec avertissement, {c['failed']} en erreur"); sys.exit(1 if c['failed'] else 0)
P
