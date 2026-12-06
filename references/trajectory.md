# Trajectory tools

Trajectory is a stage-score summary for a coin's potential path — **not** price candles. For price history use `get_klines` (max 50 bars).

## list_trajectories

```bash
python3 scripts/gofuel_cli.py list_trajectories --limit 20
python3 scripts/gofuel_cli.py list_trajectories --potential-10x true --limit 20
```

## get_trajectory

```bash
python3 scripts/gofuel_cli.py get_trajectory --symbol XXXUSDT
```
