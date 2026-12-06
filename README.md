# Call the Bitcoin number

[![make.fun · u-clever-harbor-75-call-the-bitcoin-number-858dd2c2](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/brendley224der/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/brendley224der/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

make.fun bounty entry: one Bitcoin price call for 00:00 UTC on 8 December 2026.

## The call

> Bitcoin trades at $41,850 at 00:00 UTC on 8 December 2026, because the $42,000 low set on 4 December breaks as forced selling from the Trump Media $25 million margin call cascades through leveraged longs, extending the 27% seven-day drawdown by another 3%.

## How it was built

Bitcoin fell from ~$59,600 on 2 December to ~$43,200 on 6 December 2026 — a 27% seven-day drawdown, with the $42,000 low printed on 4 December and a reported $25 million Trump Media margin call on 5 December. The call argues the $42,000 support breaks under cascading forced selling from leveraged longs, taking price ~3% lower over the next two days.

## Running it

```sh
python3 main.py        # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Pure Python standard library, no network, no inputs — the same 256-character text is written on every run.
