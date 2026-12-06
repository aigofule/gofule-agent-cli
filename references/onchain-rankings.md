# On-chain, rankings & token security

All three tools read cached server-side data. They never proxy a live upstream call.

## get_onchain_summary

```bash
python3 scripts/gofuel_cli.py get_onchain_summary --symbol ETHUSDT
```

Returns holders, liquidity, top-10 concentration, risk level and `observed_at`.

If the token has no cached on-chain snapshot, the payload is:

```json
{ "symbol": "ETHUSDT", "available": false, "missing": "no_onchain_snapshot" }
```

Treat `available=false` as "unknown". Do not report zero holders or zero liquidity.

## list_crypto_rankings

```bash
python3 scripts/gofuel_cli.py list_crypto_rankings --exchange binance --limit 50
```

Returns the latest cached rank snapshot (`rank`, `symbol`, `price`, `change_pct`) plus `snapshot_at`. Empty `items` means no snapshot has been cached yet — say so instead of inventing a ranking.

## get_token_security

```bash
python3 scripts/gofuel_cli.py get_token_security --symbol ETHUSDT
```

Returns a **normalized** security summary: `high_risk`, risk/warn counts, buy/sell tax, honeypot/proxy/mint/freeze flags, and a short `flags` list of stable codes (`honeypot`, `mintable`, …). No upstream tip text is included.

Missing cache:

```json
{ "symbol": "ETHUSDT", "available": false, "missing": "no_token_security_snapshot" }
```

This tool has an extra per-Key sublimit (20/min). Prefer it when the user asks about contract safety; use `get_onchain_summary` for holders/liquidity.
