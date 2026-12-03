# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/minhvo7332/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/minhvo7332/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A one-image summary of Thursday 3 December 2026's world news: 33 stories across 6 continents — 3 leads, 20 grid stories, 10 wire items — plus an 8-marker world map, drawn deterministically with Pillow as a 1024×1024 PNG.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=vtp8qmbj&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>

## The image

- Masthead names the day: **THURSDAY 3 DECEMBER 2026**.
- **3 leads** (New York, Miami, Geneva), **20 grid stories**, **10 wire items**, and an **8-marker world map** — 33 stories in total, 6 continents.
- Every story was first reported on Thursday 3 December 2026 in some time zone. Nothing from 1–2 December is presented as 3 December news.

## Build

```sh
python3 draw_frontpage.py   # writes entry.png (deterministic)
python3 main.py             # copies entry.png to /output/entry.png
```

`main.py` checks the PNG magic and the 1 MiB cap and leaves the output at mode 0644. No network, no clock, no randomness: three runs of `draw_frontpage.py` produce byte-identical output (sha256 `14675080728486ebe8db832e2fddd8136d7abe116aeca999475b1ba47aee6d5e`).

## Verification (v1)

- `draw_frontpage.py` × 3: byte-identical. `main.py` × 3 (separate out dirs): byte-identical, mode 0644, PNG magic OK, 1024×1024, 154,968 bytes.
- `grade-local`: refused for program/v1 news-image (no dev grade for this type) — verified by determinism instead.
- Cover pixel check: modal-free; 8 map markers + 20 numbered grid cells; dense frame (empty well under 40%); largest text 46px.
- v1 is a probe: the day was young at 00:00 UTC and most 3 Dec news breaks later (US daytime). A v2/v3 with the full day's news may replace it before the deadline.
