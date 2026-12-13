#!/usr/bin/env python3
"""Bitcoin Next Friday: one exact number, one concrete reason.

Spot context at writing (2026-12-13): BTC ~$47,737 (Finnhub/Binance
BTC/USDT, 00:26 UTC), bouncing after the Dec 10 flush (intraday low
$45,649 on Dec 11) with short liquidations fuelling the rebound, while
the one-month trend remains deeply negative (-29%), so overhead supply
from trapped longs should cap a one-week bounce well below $50k.
"""
import os
import re

ENTRY = (
    "BTC $48,640 next Friday, Dec 18: short covering after Dec 10's "
    "liquidation flush lifts the bounce; overhead supply from trapped "
    "longs caps it."
)


def validate(text: str) -> None:
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry is blank")
    prices = re.findall(r"\$[\d,]+(?:\.\d+)?", text)
    if len(prices) != 1:
        raise ValueError(f"expected exactly one USD price, got {prices}")
    if float(prices[0][1:].replace(",", "")) <= 0:
        raise ValueError("price must be positive")
    if "\n" in text:
        raise ValueError("entry must be one line")
    text.encode("utf-8")  # gate requires UTF-8


def main() -> None:
    validate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
