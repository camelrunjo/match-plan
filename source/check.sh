#!/bin/bash
# Builds the app and runs its checks. Run from this folder. Needs python3 with playwright, and node.
set -e; cd "$(dirname "$0")"; python3 en.py; python3 build.py
for t in t7 t9; do node tests/$t.js > /tmp/$t.log; ! grep -q FAIL /tmp/$t.log; echo "ok $t"; done
python3 -m http.server 8124 -d app >/dev/null 2>&1 & A=$!; python3 -m http.server 8125 -d out/free >/dev/null 2>&1 & B=$!; trap 'kill $A $B' EXIT; sleep 1
T="t5 t6 t10 t11"; [ -f app/packs/fksa.json ] && T="$T t12 t13"
for t in $T; do python3 tests/$t.py > /tmp/$t.log 2>&1 || { tail -5 /tmp/$t.log; echo "FAILED $t"; exit 1; }; ! grep -qE "^ERR|OVERFLOW" /tmp/$t.log || { grep -E "^ERR|OVERFLOW" /tmp/$t.log; exit 1; }; echo "ok $t"; done
cp out/free/index.html ../index.html; echo "index.html is ready"
