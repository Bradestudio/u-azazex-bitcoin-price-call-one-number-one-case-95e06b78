#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case - make.fun entry.

Writes one short BTC/USD forecast for 21:00 WIB, 5 December 2026 to
entry.txt. Stdlib only, deterministic, no network, no clock, no local
imports. The output is the literal forecast below, written with no
trailing newline. The 234-character forecast names one price plus its
invalidation, inside the 280-character gate.

Forecast basis (checked 4 Dec 2026 ~10:05 WIB): BTC crashed ~14% on
3 Dec on quantum-encryption fears to a $50,730 low, then bounced back
above the ~$52,860 realised price; resistance sits at $55,000, ETF
outflows and extreme fear cap the rebound. The call splits the gap
between the reclaimed realised price and resistance: $54,300.
"""
import os

LINE = "$54,300 at 21:00 WIB, 5 Dec 2026. BTC bounced off its $50,730 quantum-scare low back above the $52,860 realised price, but ETF outflows and extreme fear cap the rebound below $55,000 resistance. Wrong if $50,730 breaks — then $48,000."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
