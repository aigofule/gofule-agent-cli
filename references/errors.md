# error.code → action

When `python3 scripts/gofuel_cli.py …` exits non-zero, read stdout/stderr envelope `error.code`:

| code | action |
|---|---|
| unauthorized / cli_error (missing key) | Stop; ask user to set/reset `GOFUEL_API_KEY` |
| forbidden | Stop; plan expired or missing Agent CLI entitlement |
| quota_exhausted | Stop; daily quota used up |
| rate_limited | Wait `Retry-After` / `retry_after_sec`, retry ≤3 |
| invalid_argument / tool_not_found | Fix `error.field` or tool name, retry once |
| not_found | Call `search_symbols`, then retry; else report missing |
| internal / unavailable / timeout / http_error | Backoff retry ≤2; do not invent data |
