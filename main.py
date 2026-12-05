# SPDX-License-Identifier: MIT
"""Bitcoin Closing Price on 7 December — deterministic price-call entry.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt: exactly one exact
Bitcoin price in USD for the Binance BTC/USDT daily close on 7 December
2026, plus one sentence of concrete reasoning naming the level behind it.

The call is computed, not typed in: it is the 23.6% Fibonacci retracement
of the 3-5 December 2026 selloff, measured from the Binance BTC/USDT
intraday low of $40,832.87 (5 Dec) back up toward the $59,639.82 high
(3 Dec). That retracement lands just under the $45,500 prior daily close
(4 Dec), which flipped from support to resistance — so the relief bounce
from the capitulation low stalls there.

Inputs are the market levels observed on 6 December 2026, frozen in this
file: the graded sandbox has no network and no input data, so the program
is fully deterministic — the same bytes on every run, with no clock,
randomness, environment or file read beyond the output directory.
"""

import os
import sys

# Binance BTC/USDT levels observed 6 December 2026 (UTC), frozen inputs.
SELLOFF_HIGH_USD = 59639.82   # 3 Dec 2026 intraday high
CAPITULATION_LOW_USD = 40832.87  # 5 Dec 2026 intraday low
PRIOR_CLOSE_USD = 45500        # 4 Dec 2026 daily close, now resistance
FIB_RETRACEMENT = 0.236        # 23.6% retracement of the selloff


def forecast_close() -> int:
    """23.6% retracement of the $59,640 -> $40,833 selloff, to the dollar."""
    level = CAPITULATION_LOW_USD + FIB_RETRACEMENT * (
        SELLOFF_HIGH_USD - CAPITULATION_LOW_USD
    )
    return round(level)


def build_text(price_usd: int) -> str:
    return (
        f"Bitcoin closes 7 December at ${price_usd:,}: "
        "the relief bounce from the $40,833 capitulation low reaches "
        "the 23.6% Fibonacci retracement of the $59,640-$40,833 selloff, "
        "just under the $45,500 prior close turned resistance."
    )


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    price = forecast_close()
    text = build_text(price)
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= 240):
        print(f"entry text is {len(text)} chars, must be 1-240", file=sys.stderr)
        return 1
    if text.count("$") < 1:
        print("entry text has no price", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt ({len(encoded)} bytes): {text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
