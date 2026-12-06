# Changelog

## 1.8.0

- Add `list_signal_filter_preset_results`: run website-saved signal filter presets for the API Key account and return slim list hits per preset

## 1.7.0

- Split signal payloads: `list_signals` / `get_signal` stay slim; `get_signal_metrics` returns only identity + list-column `metrics`

## 1.6.1

- Agent CLI no longer hosts `/.well-known/agent-skills`; install by copying this folder into the agent skills dir

## 1.6.0

- Restore `get_klines` on Agent CLI / Python CLI / skill docs
- Hard cap: **max 50 bars** per call (schema + server clamp)

## 1.5.0

- Temporarily removed public klines (superseded by 1.6.0)

## 1.4.0

- Expand package to Bitget/Binance-style layout: `README`, `COMPATIBILITY`, `docs/`, split Python modules
- `scripts/gofuel_cli.py` entry + `gofuel_client.py` + `gofuel_commands.py`
- `docs/commands.md` full flag book; `docs/python-integration.md` for embedding

## 1.3.0

- First Python CLI for external agents (`scripts/gofuel_cli.py`)
- SKILL / references / examples rewritten CLI-first (no default curl)

## 1.2.0

- On-chain / rankings / token security tools documented
