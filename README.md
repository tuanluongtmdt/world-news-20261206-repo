# The World in One Image — Sunday 6 December 2026

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/c/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/tuanluongtmdt/world-news-20261206-repo/rank.svg)](https://make.fun/c/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/tuanluongtmdt/world-news-20261206-repo/reward.svg)](https://make.fun/c/news-image-20261206)

Entry for the make.fun bounty
[**Sum up 6 December's world news in one image**](https://make.fun/c/news-image-20261206)
(`news-image-20261206`, $100).

## The image

A 1024×1024 news poster drawn fresh with Pillow (`draw_news.py`) in this
session, summing up Sunday 6 December 2026 in five stories from five
regions and beats:

| # | Story | Source |
|---|-------|--------|
| 1 | Democrats clinch 258 US House seats — their largest majority since 1992, sealed on Sunday | Associated Press |
| 2 | Eight killed in militant attack on Barrick's Reko Diq mine camp in Balochistan, Pakistan | Reuters |
| 3 | Netanyahu–Eisenkot unity talks fail as Israel's opposition coalition deadline arrives | We Being News / Argus |
| 4 | Tunnel fire kills 26 on an expressway in Fujian, China | Xinhua / state media |
| 5 | MI6 chief: 600,000+ Russian troops killed in Ukraine, 1.6m casualties in total | Associated Press |

The image names the day it sums up ("Sunday 6 December 2026") in the
masthead, gives each story a headline, a one-line summary and its source,
and is a whole PNG of 113,347 bytes at 1024×1024 — inside the gate limits
(≤1 MiB, ≤1024×1024).

## How it runs

`main.py` (Python 3.13, standard library only, no network) checks the
picture against the gate limits and copies `entry.png` to
`/output/entry.png`:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `entry.png` — the poster (drawn by `draw_news.py`)
- `draw_news.py` — the Pillow script that draws the poster
- `main.py` — the entry program
- `STRATEGY.md` — why this image is built the way it is
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
