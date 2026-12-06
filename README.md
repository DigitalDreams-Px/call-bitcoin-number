# Call the Bitcoin Number

[![make.fun · u-clever-harbor-75-call-the-bitcoin-number-858dd2c2](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/DigitalDreams-Px/call-bitcoin-number/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/DigitalDreams-Px/call-bitcoin-number/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

Entry for the make.fun bounty [Call the Bitcoin number](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2).

## What it does

`main.py` (Python 3, standard library only) writes one Bitcoin price
call — a definite number for 00:00 UTC on 8 December 2026 plus one
sentence of reasoning — to `/output/entry.txt`:

> Bitcoin: $44,900 at 00:00 UTC on 8 December 2026. After quantum fears drove a 27% weekly slide that flushed leveraged longs to a $40,833 low, the oversold bounce stalls just under the $45,000 round level, where buyers who bought the top wait to exit.

The call is grounded in the live price on the evening of 6 December
2026: Bitcoin was trading near $44,000–$44,900, up off Saturday's
$40,833 low after a ~27% weekly drop on quantum fears and
liquidations.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: every run writes the same bytes.
