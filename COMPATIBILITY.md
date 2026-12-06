# Platform Compatibility

Any AI agent that can **read files + execute Python 3 + reach the public CLI host** can use this skill.

## Requirements

| Need | Notes |
|------|-------|
| Python | 3.9+ on `PATH` as `python3` |
| Network | Outbound HTTPS to `GOFUEL_CLI_URL` |
| Env | `GOFUEL_API_KEY` from the website Agent CLI page |
| Optional | `GOFUEL_CLI_URL` if not using `metadata.json` default |

No `pip install`. No Node. No local database.

## Install paths

| Path | How |
|------|-----|
| Git / monorepo | Point the agent at this `skills/gofuel-market` folder |
| Manual copy | Copy the folder into the agent host’s skills directory |

## How agents should call

1. Read `SKILL.md`
2. Load the matching `references/*.md` (and `docs/commands.md` when unsure about flags)
3. Run:

```bash
python3 scripts/gofuel_cli.py <command> [flags]
```

4. Parse stdout JSON envelope; branch on `ok` / `error.code`

## Known-good patterns

| Runtime | Status | Notes |
|---------|--------|-------|
| Cursor Agent / Claude-style coding agents | Supported | File read + shell |
| OpenClaw / similar skill hosts | Supported | Drop skill folder under `skills/` |
| Manus / computer-use agents | Supported | Clone/unpack, set env, run Python |
| Pure chat UIs with no shell | Not supported | Use MCP (`/v1/mcp`) or raw HTTP instead |

## MCP alternative

If the host cannot run local Python, configure MCP against `{GOFUEL_CLI_URL}/v1/mcp` with the same Bearer key. Tool names match this CLI’s subcommands.
