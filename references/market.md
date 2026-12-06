# Market tools

Load this file before market commands. Run via `python3 scripts/gofuel_cli.py …`.

## search_symbols

```bash
python3 scripts/gofuel_cli.py search_symbols --q btc --limit 5
```

Use when the user-given coin name is ambiguous. Returns canonical `symbol` values.

## get_ticker

```bash
python3 scripts/gofuel_cli.py get_ticker --symbol BTCUSDT
```

## get_tickers

```bash
python3 scripts/gofuel_cli.py get_tickers --symbols BTCUSDT,ETHUSDT
```

Max 20 symbols.

## get_klines

```bash
python3 scripts/gofuel_cli.py get_klines --symbol BTCUSDT --interval 1h --limit 50
python3 scripts/gofuel_cli.py get_klines --symbol BTCUSDT --interval 1h --limit 50 --format compact
```

Intervals: `5m,15m,1h,4h,1d,1w,1month`.

**Hard cap: `limit` max 50** (default 50). Larger values are clamped server-side. Prefer `--format compact` when you need denser rows.
