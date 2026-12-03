#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes one short Bitcoin price forecast for the close of 6 December 2026
(the day after entries close, 5 Dec 2026 14:20 UTC) to /output/entry.txt.

Deterministic and offline: the forecast is grounded in the live market as of
3 Dec 2026 ~14:50 UTC (BTC ~$52,300, -12% on the day, day low $50,855,
2 Dec close $59,696) and baked into the program, so the grading sandbox
(which has no network) reproduces it byte for byte.
"""

import os

FORECAST = (
    "Bitcoin closes 6 Dec at $53,800. Today's 12% flush to $50,855 cleared "
    "leveraged longs and $50,000 held; oversold flushes typically win back a "
    "third of the drop \u2014 about $2,900 off the low \u2014 landing near $53,800, "
    "with $55,000 capping it. Wrong if $50,000 breaks: then $48,000."
)


def main() -> None:
    # The gate requires 1-280 chars of non-blank UTF-8 text; fail loudly
    # here rather than shipping an invalid entry.
    assert 1 <= len(FORECAST) <= 280, f"forecast is {len(FORECAST)} chars"
    assert FORECAST.strip(), "forecast must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORECAST)
    print(f"Wrote {len(FORECAST)} chars to {path}")


if __name__ == "__main__":
    main()
