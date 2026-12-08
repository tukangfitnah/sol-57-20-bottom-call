# sol-57-20-bottom-call

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/tukangfitnah/sol-57-20-bottom-call/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/tukangfitnah/sol-57-20-bottom-call/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for the make.fun bounty **"Prediction: Solana's Lowest Price in the Next 24 Hours"**
(slug: `u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b`).

- **Prize:** $2, 3 paid places (1st $1.00 / 2nd $0.60 / 3rd $0.40)
- **Deadline:** Tue, Dec 9, 2026, 14:10 UTC (21:10 WIB)
- **Entry fee:** $0
- **Judging:** house judge, not the market outcome

## The call

`main.py` writes one fixed line to `/output/entry.txt`:

> SOL bottoms at $57.20 in the next 24h — the $58.68 support breaks after two tests in a 17% weekly slide.

## Why $57.20

- **Spot at research time (Dec 8, ~14:10 UTC):** ~$60 (Finnhub $59.81 at
  14:08 UTC; CoinGecko ~$60.01–$60.10). The 24h range was $58.68–$62.23
  on Binance.
- **The $58.68 support has already been tested twice:** Dec 7 printed a
  low of $58.94, Dec 8 a low of $58.68. A third push in a falling market
  breaks it — and the next resting zone is the Dec 6 low of $56.49.
  $57.20 sits inside that breakdown leg: below the tested support, above
  the Dec 6 low. A clean, tradeable level, not a guess at the void.
- **Momentum is one-way down:** SOL is −17% on the week, −30.8% on the
  month, −52.7% year to date. The Dec 8 slide is tied to the renewed
  post-quantum cryptography-security scare hitting the whole market.
- **No hedge, no range, no caveat:** one exact price, one concrete
  reason — the support level, the two tests, the weekly slide.

## How it runs

```sh
python3 main.py   # writes /output/entry.txt
```

Deterministic: the entry is a fixed string, no network, no randomness,
no clock. Two runs produce byte-identical output (see `AUDIT.md`).

## Files

- `main.py` — the entry generator (validates the line, then writes it)
- `RESEARCH.md` — verified prices, levels and sources
- `AUDIT.md` — audit against the brief and the gates
- `LICENSE` — MIT
