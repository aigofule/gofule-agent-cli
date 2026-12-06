#!/usr/bin/env python3
"""GoFuel Agent CLI — entrypoint for external agents.

Usage (from skill root):

  python3 scripts/gofuel_cli.py get_ticker --symbol BTCUSDT
  python3 scripts/gofuel_cli.py list_signals --args '{"filters":{"change":"up"}}'
  python3 scripts/gofuel_cli.py invoke --tool get_ticker --args '{"symbol":"BTCUSDT"}'

Modules:
  gofuel_cli.py       this entry
  gofuel_client.py    HTTP / invoke
  gofuel_commands.py  argparse + flag mapping

Env: GOFUEL_API_KEY (required for billable tools), GOFUEL_CLI_URL (optional).
Stdout: envelope JSON. Exit 0 only when ok=true.
"""

from __future__ import annotations

import json
import sys
from typing import Optional, Sequence

from gofuel_client import invoke
from gofuel_commands import args_from_namespace, build_parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    ns = build_parser().parse_args(argv)
    tool, args = args_from_namespace(ns)
    payload = invoke(tool, args)
    print(json.dumps(payload, ensure_ascii=False))
    return 0 if payload.get("ok") is True else 1


if __name__ == "__main__":
    raise SystemExit(main())
