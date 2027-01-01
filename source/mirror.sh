#!/bin/bash
# Mirrors the finished app into FanPulse365 (folder "fanpulse" of the Saudi-N repository) and runs that app's own check.
# Use: ./mirror.sh /path/to/saudi-n     It changes files there; committing to main publishes them.
set -eo pipefail; cd "$(dirname "$0")/.."; F="$1/fanpulse"; test -f "$F/tools/plan.mjs"
git diff --quiet HEAD -- index.html || { echo "commit index.html here first"; exit 1; }; C=$(git rev-parse --short HEAD)
cp index.html "$F/plan/index.html"; cp source/icons/plan-*.png "$F/public/"; sed -i "s/match-plan (commit [0-9a-f]*)/match-plan (commit $C)/" "$F/README.md"
python3 - "$F/public/sw.js" <<'P'
import re,sys
p=sys.argv[1];s=open(p).read();n,k=re.subn(r"const C='fp(\d+)'",lambda m:f"const C='fp{int(m[1])+1}'",s);assert k==1;open(p,'w').write(n)
P
cd "$F" && node tools/game.mjs >/dev/null && node tools/plan.mjs && python3 test/ui.py | tail -1; echo "mirrored $C"
