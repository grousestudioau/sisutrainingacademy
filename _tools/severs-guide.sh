#!/bin/sh
# Builds assets/docs/sisu-severs-guide.pdf from _tools/severs-guide.html. Needs Google Chrome and a connection (Ironstrike loads from Adobe Fonts).
cd "$(dirname "$0")/.." || exit 1
port=8766
python3 -m http.server $port --bind 127.0.0.1 >/dev/null 2>&1 & srv=$!
tmp=$(mktemp -d)
trap 'kill $srv; rm -rf "$tmp"' EXIT
sleep 1
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --disable-gpu --no-first-run --user-data-dir="$tmp" \
  --virtual-time-budget=15000 --no-pdf-header-footer \
  --print-to-pdf="$PWD/assets/docs/sisu-severs-guide.pdf" "http://127.0.0.1:$port/_tools/severs-guide.html"
