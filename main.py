#!/usr/bin/env python3
"""Call the Bitcoin number (v2).

Writes one definite Bitcoin price call for 00:00 UTC on 8 December 2026
plus one sentence of reasoning to /output/entry.txt.

Grounded in fresh CoinGecko data fetched 2026-12-06 ~17:47 +08:
- BTC $44,254, 24h change -0.48%, 24h volume $68.8B
- 24h range: low $41,195, high $44,750 (bounce +7.4% off the low)
- 7d: $58,596 -> $44,250, -24.5%
"""

import os

ENTRY = (
    "Bitcoin trades at $43,000 at 00:00 UTC on 8 December. "
    "The +7.4% bounce off the $41,195 low stalled at $44,750 resistance, and "
    "with the 7-day slide still -24.5% from $58,596 and no catalyst before "
    "Monday, thin weekend liquidity fades the rally toward mid-range."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
