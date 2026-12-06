# CLI reference

Entrypoint: `scripts/gofuel_cli.py` (with `gofuel_client.py` + `gofuel_commands.py`, stdlib only).
Full flag book: `docs/commands.md`. All commands POST to `/v1/invoke` and print the envelope:

```json
{ "ok": true, "data": {…}, "error": null, "meta": {…} }
```

## Env

| Var | Required | Default |
|-----|----------|---------|
| `GOFUEL_API_KEY` | yes (billable tools) | — |
| `GOFUEL_CLI_URL` | no | `https://cli.example.com` |

## Invocation patterns

```bash
python3 scripts/gofuel_cli.py <command> [flags]
python3 scripts/gofuel_cli.py <command> --args '{"key":"value"}'
python3 scripts/gofuel_cli.py invoke --tool <command> --args '{"key":"value"}'
python3 scripts/gofuel_cli.py <command> --help
```

`--args` merges into the invoke payload and **overrides** same-name flags.

## Command → flags

| Command | Flags |
|---------|-------|
| `get_health` | (none) |
| `get_manifest` | (none) |
| `search_symbols` | `--q` `--limit` |
| `get_ticker` | `--symbol` |
| `get_tickers` | `--symbols` (csv) |
| `get_klines` | `--symbol` `--interval` `--limit` (max **50**) `--format` |
| `list_signals` | `--signal-type` `--min-score` `--symbol` `--query` `--limit` `--offset` `--sort-by` `--sort-dir` + `--args` for `filters` |
| `get_signal` | `--symbol` `--signal-type` |
| `get_signal_metrics` | `--symbol` `--signal-type` |
| `list_signal_filter_preset_results` | `--preset-id` `--limit` `--include-filters` |
| `list_trajectories` | `--limit` `--offset` `--potential-10x true\|false` |
| `get_trajectory` | `--symbol` |
| `list_news` | `--symbol` `--limit` |
| `get_news` | `--id` `--max-chars` |
| `list_whale_activity` | `--symbol` `--limit` |
| `get_onchain_summary` | `--symbol` |
| `list_crypto_rankings` | `--exchange` `--limit` |
| `get_token_security` | `--symbol` |

## Exit codes

| Code | Meaning |
|------|---------|
| 0 | `ok=true` |
| 1 | envelope `ok=false` (quota / auth / validation / not_found …) |
| 2 | network / non-JSON |
| 3 | missing key / bad CLI usage |
