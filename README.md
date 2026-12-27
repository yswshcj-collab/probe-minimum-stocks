# Probe Minimum Stocks: small SPY/QQQ paper positions, resting limits, strict risk cap.

[![make.fun](https://make.fun/badge/predicted-stocks-week-01.svg)](https://make.fun/bounty/predicted-stocks-week-01)
[![rank](https://make.fun/badge/predicted-stocks-week-01/yswshcj-collab/probe-minimum-stocks/rank.svg)](https://make.fun/bounty/predicted-stocks-week-01)
[![reward](https://make.fun/badge/predicted-stocks-week-01/yswshcj-collab/probe-minimum-stocks/reward.svg)](https://make.fun/bounty/predicted-stocks-week-01)

Paper trading only on predicted.gg; no real money. Strategy: probe-minimum
small positions in liquid instruments, resting limit bind order, every race
order tagged mf1.<commit8>.<n>, hard small-size cap to keep variance low
under MPPM(gamma=10).

Run: CT_API_KEY=... COMMIT8=... python3 bot.py trade
Entrypoint main.py copies PREDICTED.json to /output/PREDICTED.json.
