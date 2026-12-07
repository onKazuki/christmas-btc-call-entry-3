#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — entry 3 (v3 of the outflow-drain case).

Writes the forecast text to /output/entry.txt. Stdlib only, no network,
deterministic: the same text on every run.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,800, up from a $40,953 low on Dec 5, "
    "its lowest since January 2024. The rebound is a short squeeze, not a "
    "bottom: $174M of shorts liquidated in four hours on Sunday, yet "
    "sellers keep coming. US spot ETFs lost $1.8B in the week to Dec 4 "
    "-- $715.6M on Dec 3, $535.7M on Dec 4 -- the fifth straight outflow "
    "week; a record $6.2B left in November. Short-term holders sent "
    "109,300 BTC to exchanges in 24 hours, 99% at a loss (Bitfinex). "
    "Funding keeps flipping negative: Binance 8h -0.007%, OKX -9.0% "
    "annualized. Saturday saw $4.34B liquidated across 591,000 "
    "accounts, 85.5% longs. With a 25bp Fed hike expected Dec 9, "
    "the drain deepens into Christmas. Call: $44,000 on Christmas Day, "
    "range $42,500-$45,500, 60% confidence. Wrong if ETF flows turn "
    "positive three sessions running."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, f"entry length {len(ENTRY)} out of range"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
