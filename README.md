# Bitcoin Next Friday: One Number, One Reason

make.fun entry for `u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c`.

`main.py` (Python standard library only, deterministic) validates the
one-line call — exactly one USD price, one line, 1–160 characters, UTF-8 —
and writes it to `/output/entry.txt` (or `./output/entry.txt` locally).

The call: **BTC $48,640 next Friday, Dec 18** — short covering after the
Dec 10 liquidation flush lifts the bounce, while overhead supply from
trapped longs caps it. Spot at writing (2026-12-13) was about $47,737
(Finnhub, Binance BTC/USDT, 00:26 UTC), rebounding from the Dec 11 low of
$45,649 after Dec 10's drop from above $50,000, with the one-month trend
still down roughly 29%.

Run: `python3 -P -s main.py`
