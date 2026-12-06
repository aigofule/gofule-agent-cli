#!/usr/bin/env python3
"""HTTP client for GoFuel Agent CLI (stdlib only)."""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = "https://cli.example.com"
TIMEOUT_SEC = 30
FREE_TOOLS = frozenset({"get_health", "get_manifest"})
USER_AGENT = "gofuel-market-skill/1.5 (python-cli)"


def base_url() -> str:
    return os.environ.get("GOFUEL_CLI_URL", DEFAULT_BASE_URL).rstrip("/")


def api_key() -> str:
    return os.environ.get("GOFUEL_API_KEY", "").strip()


def fail(message: str, code: int = 3) -> None:
    print(
        json.dumps(
            {"ok": False, "error": {"code": "cli_error", "message": message}},
            ensure_ascii=False,
        ),
        file=sys.stderr,
    )
    raise SystemExit(code)


def parse_object(raw: str, label: str) -> Dict[str, Any]:
    try:
        value = json.loads(raw)
    except json.JSONDecodeError as exc:
        fail(f"{label} is not valid JSON: {exc}")
    if not isinstance(value, dict):
        fail(f"{label} must be a JSON object")
    return value


def http_json(method: str, url: str, body: Optional[Dict[str, Any]], require_key: bool) -> Dict[str, Any]:
    headers = {
        "Accept": "application/json",
        "User-Agent": USER_AGENT,
    }
    key = api_key()
    if key:
        headers["Authorization"] = f"Bearer {key}"
    elif require_key:
        fail("GOFUEL_API_KEY is not set. Create a key on the website Agent CLI page.")

    data = None
    if body is not None:
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_SEC) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            status = resp.getcode()
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        status = exc.code
        try:
            payload = json.loads(raw) if raw else {}
        except json.JSONDecodeError:
            payload = {}
        if isinstance(payload, dict) and "ok" in payload:
            return payload
        return {
            "ok": False,
            "error": {
                "code": "http_error",
                "message": (raw[:500] if raw else f"HTTP {status}"),
            },
        }
    except urllib.error.URLError as exc:
        fail(f"network error talking to {base_url()}: {exc.reason}", code=2)

    try:
        payload = json.loads(raw) if raw else {}
    except json.JSONDecodeError:
        fail(f"non-JSON response (HTTP {status}): {raw[:200]}", code=2)
    if not isinstance(payload, dict):
        fail(f"unexpected JSON type (HTTP {status})", code=2)
    if "ok" not in payload:
        ok = 200 <= status < 300
        return {
            "ok": ok,
            "data": payload,
            "error": None if ok else {"code": "http_error", "message": f"HTTP {status}"},
        }
    return payload


def invoke(tool: str, args: Dict[str, Any]) -> Dict[str, Any]:
    return http_json(
        "POST",
        f"{base_url()}/v1/invoke",
        {"tool": tool, "args": args},
        require_key=tool not in FREE_TOOLS,
    )
