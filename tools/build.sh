#!/bin/sh
# Rebuild the atlas from data/raw: merge -> render -> coverage -> site checks.
# Citation checking is separate because it is slow:  python3 tools/verify.py  (rerun this script afterwards
# so the pages show the verification badges).
set -e
cd "$(dirname "$0")/.."
PY="${PYTHON:-python3}"
"$PY" tools/merge.py
"$PY" tools/render.py
"$PY" tools/coverage.py
"$PY" tools/check_site.py
