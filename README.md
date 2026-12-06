# GoFuel Market Skill

对外给 AI Agent / 自动化脚本用的只读行情工具包：永续最新价、K 线（单次最多 50 根）、信号、轨迹、新闻、鲸鱼异动、链上摘要、排名、代币安全。

能力来自 GoFuel 公网 **Agent CLI**；本仓库是知识 + Python CLI 包装层（对齐 Bitget Wallet Skill / Binance crypto-market-rank 的形态）。

## Design

| Principle | Description |
|-----------|-------------|
| Domain knowledge + tools | `references/` / `docs/` 写清何时用哪个命令；不是裸 API dump |
| Zero pip deps | `scripts/*.py` 仅用 Python 3.9+ 标准库 |
| CLI-first for agents | 智能体执行 `python3 scripts/gofuel_cli.py …`，不要手写 curl |
| Key from website | `GOFUEL_API_KEY` 在网站 Agent CLI 页创建；包内永不带真实 Key |

## Layout

```text
SKILL.md                 # Agent 入口说明
README.md                # 人类说明（本文件）
COMPATIBILITY.md         # 平台兼容
CHANGELOG.md
metadata.json
scripts/
  gofuel_cli.py          # 入口
  gofuel_client.py       # HTTP / invoke
  gofuel_commands.py     # 子命令与旗标
docs/
  commands.md            # 完整命令手册
  python-integration.md  # 嵌入自有 Python 的示例
references/              # Agent 按需加载的域知识（保持短）
examples/                # 人类 / CI 冒烟
```

## Quick start

```bash
# Copy/clone this skills/gofuel-market folder into your agent skills directory
export GOFUEL_API_KEY='gf_live_…'
export GOFUEL_CLI_URL='https://cli.<domain>'   # optional

python3 scripts/gofuel_cli.py get_health
python3 scripts/gofuel_cli.py get_ticker --symbol BTCUSDT
python3 scripts/gofuel_cli.py get_klines --symbol BTCUSDT --interval 1h --limit 50
python3 scripts/gofuel_cli.py list_signals --signal-type strategy --limit 10
```

Full flags: [`docs/commands.md`](docs/commands.md). Embed in your app: [`docs/python-integration.md`](docs/python-integration.md).

## License

See `LICENSE`.
