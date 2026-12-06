# Signal tools

Load this file before signal commands. Run via `python3 scripts/gofuel_cli.py …`.

## list_signals

Simple:

```bash
python3 scripts/gofuel_cli.py list_signals --signal-type strategy --min-score 60 --limit 20
```

With server-side filters (preferred for chip-style conditions):

```bash
python3 scripts/gofuel_cli.py list_signals --args '{
  "signal_type": "strategy",
  "min_score": 60,
  "limit": 20,
  "filters": { "change": "up" }
}'
```

`signal_type`: `strategy` | `high_rebound` | `high_rebound_watch` | `surge_consolidation`.

Response items are slim summaries (`symbol`, `signal_type`, `score`, `accumulator_score`, `decision`, `change_pct`, `price`, `price_jump_count_5m`, `onchain_bound`, `consecutive`, `as_of`). `consecutive` carries bar counts (`consecutive_up_15m`, `ha_consecutive_up_1h`, …) for fast list scanning. Do not invent client-side filters — send them in `filters`. Speed / money flow / whale / onchain summary live on `get_signal_metrics`.

## get_signal

```bash
python3 scripts/gofuel_cli.py get_signal --symbol ETHUSDT --signal-type strategy
```

Same slim fields as `list_signals` for one symbol (includes `consecutive`). Does not include speed/money-flow metrics.

## get_signal_metrics

```bash
python3 scripts/gofuel_cli.py get_signal_metrics --symbol ETHUSDT --signal-type strategy
```

Returns `symbol` / `signal_type` / `as_of` / `metrics` only (speed / money flow / whale / onchain …). Consecutive bars stay on `list_signals` / `get_signal`.

## list_signal_filter_preset_results

Runs the website-saved filter presets for the API Key's account and returns each preset's `list_signals` hits.

```bash
python3 scripts/gofuel_cli.py list_signal_filter_preset_results --limit 20
python3 scripts/gofuel_cli.py list_signal_filter_preset_results --preset-id <uuid> --limit 20
```

Each item has `preset_id`, `name`, `signal_type`, mapped `filters`, and `result` (same slim fields as `list_signals`). Trajectory-view presets return `supported=false` with `missing=use_list_trajectories`.
