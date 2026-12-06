#!/usr/bin/env python3
"""Argparse builders and flag → invoke-args mapping for GoFuel CLI."""

from __future__ import annotations

import argparse
from typing import Any, Dict, List, Optional

from gofuel_client import fail, parse_object


def csv_list(raw: Optional[str]) -> Optional[List[str]]:
    if raw is None or raw == "":
        return None
    return [part.strip() for part in raw.split(",") if part.strip()]


def merge_args(flag_args: Dict[str, Any], args_json: Optional[str]) -> Dict[str, Any]:
    out = {key: value for key, value in flag_args.items() if value is not None}
    if args_json:
        out.update(parse_object(args_json, "--args"))
    return out


def add_args_flag(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--args",
        dest="args_json",
        help="JSON object merged into invoke args (overrides flags on key clash)",
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="gofuel_cli.py",
        description="GoFuel Agent CLI Python client. Prefer this over raw curl.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("get_health", help="Check CLI availability")
    add_args_flag(p)

    p = sub.add_parser("get_manifest", help="List tool definitions")
    add_args_flag(p)

    p = sub.add_parser("search_symbols", help="Resolve coin name → symbol")
    p.add_argument("--q", required=True)
    p.add_argument("--limit", type=int)
    add_args_flag(p)

    p = sub.add_parser("get_ticker", help="Latest price for one symbol")
    p.add_argument("--symbol", required=True)
    add_args_flag(p)

    p = sub.add_parser("get_tickers", help="Batch latest prices")
    p.add_argument("--symbols", required=True, help="Comma-separated, max 20")
    add_args_flag(p)

    p = sub.add_parser("get_klines", help="OHLC candles (max 50 bars)")
    p.add_argument("--symbol", required=True)
    p.add_argument("--interval", required=True, choices=["5m", "15m", "1h", "4h", "1d", "1w", "1month"])
    p.add_argument("--limit", type=int, help="1–50, default 50")
    p.add_argument("--format", dest="fmt", choices=["object", "compact"])
    add_args_flag(p)

    p = sub.add_parser("list_signals", help="Server-filtered signals")
    p.add_argument("--signal-type", dest="signal_type", choices=["strategy", "high_rebound", "high_rebound_watch", "surge_consolidation"])
    p.add_argument("--min-score", dest="min_score", type=int)
    p.add_argument("--symbol")
    p.add_argument("--query")
    p.add_argument("--limit", type=int)
    p.add_argument("--offset", type=int)
    p.add_argument("--sort-by", dest="sort_by", choices=["score", "change_pct"])
    p.add_argument("--sort-dir", dest="sort_dir", choices=["asc", "desc"])
    add_args_flag(p)

    p = sub.add_parser("get_signal", help="Signal for one symbol")
    p.add_argument("--symbol", required=True)
    p.add_argument("--signal-type", dest="signal_type", choices=["strategy", "high_rebound", "high_rebound_watch", "surge_consolidation"])
    add_args_flag(p)

    p = sub.add_parser("get_signal_metrics", help="List-column metrics for one symbol")
    p.add_argument("--symbol", required=True)
    p.add_argument("--signal-type", dest="signal_type", choices=["strategy", "high_rebound", "high_rebound_watch", "surge_consolidation"])
    add_args_flag(p)

    p = sub.add_parser("list_signal_filter_preset_results", help="Run account filter presets and return hits")
    p.add_argument("--preset-id", dest="preset_id")
    p.add_argument("--limit", type=int)
    p.add_argument("--include-filters", dest="include_filters", choices=["true", "false"])
    add_args_flag(p)

    p = sub.add_parser("list_trajectories", help="Trajectory list (not klines)")
    p.add_argument("--limit", type=int)
    p.add_argument("--offset", type=int)
    p.add_argument("--potential-10x", dest="potential_10x", choices=["true", "false"])
    add_args_flag(p)

    p = sub.add_parser("get_trajectory", help="Trajectory for one symbol")
    p.add_argument("--symbol", required=True)
    add_args_flag(p)

    p = sub.add_parser("list_news", help="News list")
    p.add_argument("--symbol")
    p.add_argument("--limit", type=int)
    add_args_flag(p)

    p = sub.add_parser("get_news", help="News by id")
    p.add_argument("--id", required=True)
    p.add_argument("--max-chars", dest="max_chars", type=int)
    add_args_flag(p)

    p = sub.add_parser("list_whale_activity", help="Whale activity list")
    p.add_argument("--symbol")
    p.add_argument("--limit", type=int)
    add_args_flag(p)

    p = sub.add_parser("get_onchain_summary", help="Cached on-chain summary")
    p.add_argument("--symbol", required=True)
    add_args_flag(p)

    p = sub.add_parser("list_crypto_rankings", help="Cached rankings")
    p.add_argument("--exchange")
    p.add_argument("--limit", type=int)
    add_args_flag(p)

    p = sub.add_parser("get_token_security", help="Cached token security (heavy)")
    p.add_argument("--symbol", required=True)
    add_args_flag(p)

    p = sub.add_parser("invoke", help="Generic POST /v1/invoke")
    p.add_argument("--tool", required=True, dest="invoke_tool", help="Tool name")
    p.add_argument("--args", dest="args_json", default="{}", help="JSON object of args")

    return parser


def args_from_namespace(ns: argparse.Namespace) -> tuple[str, Dict[str, Any]]:
    command = ns.command
    if command == "invoke":
        return ns.invoke_tool, parse_object(ns.args_json or "{}", "--args")

    if command == "search_symbols":
        flags: Dict[str, Any] = {"q": ns.q, "limit": ns.limit}
    elif command == "get_ticker":
        flags = {"symbol": ns.symbol}
    elif command == "get_tickers":
        flags = {"symbols": csv_list(ns.symbols)}
    elif command == "get_klines":
        limit = ns.limit
        if limit is not None and limit > 50:
            limit = 50
        if limit is not None and limit < 1:
            limit = 1
        flags = {
            "symbol": ns.symbol,
            "interval": ns.interval,
            "limit": limit,
            "format": ns.fmt,
        }
    elif command == "list_signals":
        flags = {
            "signal_type": ns.signal_type,
            "min_score": ns.min_score,
            "symbol": ns.symbol,
            "query": ns.query,
            "limit": ns.limit,
            "offset": ns.offset,
            "sort_by": ns.sort_by,
            "sort_dir": ns.sort_dir,
        }
    elif command == "get_signal":
        flags = {"symbol": ns.symbol, "signal_type": ns.signal_type}
    elif command == "get_signal_metrics":
        flags = {"symbol": ns.symbol, "signal_type": ns.signal_type}
    elif command == "list_signal_filter_preset_results":
        include = None
        if ns.include_filters == "true":
            include = True
        elif ns.include_filters == "false":
            include = False
        flags = {
            "preset_id": ns.preset_id,
            "limit": ns.limit,
            "include_filters": include,
        }
    elif command == "list_trajectories":
        pot = None
        if ns.potential_10x == "true":
            pot = True
        elif ns.potential_10x == "false":
            pot = False
        flags = {"limit": ns.limit, "offset": ns.offset, "potential_10x": pot}
    elif command == "get_trajectory":
        flags = {"symbol": ns.symbol}
    elif command == "list_news":
        flags = {"symbol": ns.symbol, "limit": ns.limit}
    elif command == "get_news":
        flags = {"id": ns.id, "max_chars": ns.max_chars}
    elif command == "list_whale_activity":
        flags = {"symbol": ns.symbol, "limit": ns.limit}
    elif command == "get_onchain_summary":
        flags = {"symbol": ns.symbol}
    elif command == "list_crypto_rankings":
        flags = {"exchange": ns.exchange, "limit": ns.limit}
    elif command == "get_token_security":
        flags = {"symbol": ns.symbol}
    elif command in ("get_health", "get_manifest"):
        flags = {}
    else:
        fail(f"unknown command {command}")

    return command, merge_args(flags, getattr(ns, "args_json", None))
