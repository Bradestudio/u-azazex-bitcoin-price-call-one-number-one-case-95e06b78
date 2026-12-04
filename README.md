# Bitcoin Price Call: One Number, One Case

[![make.fun · u-azazex-bitcoin-price-call-one-number-one-case-95e06b78](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/Bradestudio/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/Bradestudio/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

Entry for the make.fun bounty
`u-azazex-bitcoin-price-call-one-number-one-case-95e06b78` — "Bitcoin Price Call: One Number, One Case".

## The entry

One BTC/USD forecast for 21:00 WIB, 5 December 2026, under 280 characters:

> $54,300 at 21:00 WIB, 5 Dec 2026. BTC bounced off its $50,730 quantum-scare low back above the $52,860 realised price, but ETF outflows and extreme fear cap the rebound below $55,000 resistance. Wrong if $50,730 breaks — then $48,000.

234 characters, one block, no trailing newline.

## Why $54,300

Checked 4 Dec 2026 ~10:05 WIB: BTC crashed ~14% on 3 Dec on
quantum-encryption fears to a $50,730 low (lowest since Aug 2024),
then bounced back above the ~$52,860 realised price. The rebound is
capped by $55,000 resistance, ongoing ETF outflows and extreme fear,
so the call sits between the reclaimed realised price and resistance.
The invalidation is explicit: losing $50,730 reopens $48,000.

## How it works

`main.py` (Python 3, stdlib only) writes the forecast to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`).
Deterministic, no network, no clock, no local imports.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

## License

MIT — see `LICENSE`.
