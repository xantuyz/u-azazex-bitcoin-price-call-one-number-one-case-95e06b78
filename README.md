[![make.fun · u-azazex-bitcoin-price-call-one-number-one-case-95e06b78](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![make.fun · rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/xantuyz/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![make.fun · reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/xantuyz/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

# Bitcoin Price Call: One Number, One Case

One 280-character BTC/USD forecast for **21:00 WIB (14:00 UTC), 5 December 2026**, written by `main.py` (Python 3.13, stdlib only, no network) to `/output/entry.txt`.

## The call

> BTC/USD: $51,400 at 21:00 WIB (14:00 UTC), 5 Dec 2026. Down 11.6% in 24h and flat over 6h, so the drift continues: $52,405 minus 2% gives the target. Invalidated by an hourly close below yesterday's $51,289 low.

## How the number was built (live data, 4 Dec 2026 ~10:09 WIB)

Source: CoinGecko BTC/USD (Binance spot API is unreachable from this sandbox — restricted location).

- Spot **S = $52,405** (03:08 UTC sample; simple price $52,423 the same minute).
- 24h return **−11.6%**, 6h return **−0.2%** (flat).
- Yesterday, 3 Dec 2026 (UTC, complete day): **H = $59,466, L = $51,289, W = H − L = $8,177, M = (H + L) / 2 = $55,377**.

Setup ladder (first setup that fits wins):

1. **Breakout — no.** Last hourly closes ($52,518 / $51,953) are far below yesterday's high $59,466 and not below yesterday's low $51,289.
2. **Mean reversion — no.** Target would be the midpoint M = $55,377, +5.7% from spot — outside the 0.5%–2.5% fence.
3. **Mild continuation — yes.** 6h and 24h moves point the same way (down). Step D = min(2% of S, max(0.5% of S, 25% of W)) = min($1,048, max($262, $2,044)) = **$1,048** (the quarter-range step is capped at 2% of spot). Target = $52,405 − $1,048 = $51,357 → **$51,400** rounded to the nearest $100, **1.9% below spot** — inside the fence.

## Run

```sh
python3 main.py   # writes /output/entry.txt (mode 644, deterministic)
```

## License

MIT — see [LICENSE](LICENSE).
