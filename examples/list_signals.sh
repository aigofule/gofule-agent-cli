#!/usr/bin/env bash
set -euo pipefail
: "${GOFUEL_API_KEY:?set GOFUEL_API_KEY}"
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
python3 "$ROOT/scripts/gofuel_cli.py" list_signals --signal-type strategy --min-score 60 --limit 5
echo
