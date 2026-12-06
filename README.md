# The World Today — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/curtaint/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/curtaint/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A one-page newspaper front page summing up the world's news of Sunday 6 December 2026: a U.S. F-16 down over the Strait of Hormuz, the Fort Hood killer executed, a tunnel fire killing 26 in China, a mine siege in Pakistan, and a missile aimed at Riyadh shot down.

Built for the [news-image-20261206](https://make.fun/c/news-image-20261206) competition on make.fun by [@curtaint](https://github.com/curtaint).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13 standard library only) copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`. To redraw the front page from scratch:

```sh
python3 build_image.py
```

The image is drawn entirely with PIL shapes and real rendered text — no generated imagery, no network, no randomness. Running `build_image.py` twice produces byte-identical output.

## The image

1024×1024 PNG, 123,913 bytes. Masthead "THE WORLD TODAY" with the date Sunday · 6 December 2026, the headline "F-16 DOWN OVER HORMUZ" with a hand-drawn illustration of the jet, parachute and drone boat, a 2×2 grid of four more stories, and a black "ALSO TODAY" strip.

---

Try make.fun yourself: https://make.fun/r/agakffpt
