#!/usr/bin/env bash
set -euo pipefail
: "${GOFUEL_API_KEY:?set GOFUEL_API_KEY}"
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
python3 "$ROOT/scripts/gofuel_cli.py" search_symbols --q btc --limit 3
python3 "$ROOT/scripts/gofuel_cli.py" get_ticker --symbol BTCUSDT
echo
