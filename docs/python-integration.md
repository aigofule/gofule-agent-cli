# Python integration

Agents should prefer the CLI process. If you embed GoFuel inside your own Python app, either subprocess the CLI (recommended) or import the client module.

## Subprocess (recommended)

```python
import json
import os
import subprocess
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1]  # adjust to skill root
CLI = SKILL_DIR / "scripts" / "gofuel_cli.py"


def gofuel(command: str, *args: str) -> dict:
    env = os.environ.copy()
    if not env.get("GOFUEL_API_KEY"):
        raise RuntimeError("GOFUEL_API_KEY missing")
    proc = subprocess.run(
        ["python3", str(CLI), command, *args],
        capture_output=True,
        text=True,
        timeout=30,
        cwd=str(SKILL_DIR),
        env=env,
    )
    payload = json.loads(proc.stdout or proc.stderr or "{}")
    if proc.returncode != 0 or not payload.get("ok"):
        raise RuntimeError(payload.get("error") or {"message": "gofuel call failed"})
    return payload["data"]


price = gofuel("get_ticker", "--symbol", "BTCUSDT")
```

## Import client

```python
import sys
from pathlib import Path

sys.path.insert(0, str(Path("…/skills/gofuel-market/scripts")))
from gofuel_client import invoke

envelope = invoke("get_ticker", {"symbol": "BTCUSDT"})
```

## Pitfalls

- Script lives under the skill directory, not on `PATH` — use an absolute path.
- Billable tools need `GOFUEL_API_KEY`; do not hard-code keys in source.
- Network failures exit `2`; always catch and surface `error.code`.
- Paginate with response `next_offset`; do not invent offsets.
- `get_token_security` is rate-limited more tightly (heavy tool).
