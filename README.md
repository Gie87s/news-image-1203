# One Day, One Page — 3 December 2026

An image entry for the [make.fun bounty *Sum up 3 December's world news in one image*](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203).

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Gie87s/news-image-1203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Gie87s/news-image-1203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

`entry.png` summarizes Thursday 3 December 2026 world news in a single broadsheet page: six stories across the Americas,
Europe, Africa, Asia, the Middle East and the climate beat, rendered deterministically by `build_image.py` (Pillow).
`main.ts` copies the image to the grader's output directory and reports the gate's limits on stderr.

## Render

```bash
python3 build_image.py            # writes entry.png (1024x1024, <1MiB)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Stories on the page

| Region | Story |
| --- | --- |
| Americas | Warren Buffett dies at 96 |
| Europe | Russian strikes kill 25 in Ukraine |
| Africa | 224 migrants feared dead off Mauritania |
| Asia | Kim Jong Un meets Xi in Beijing |
| Middle East | UN: war crimes in Lebanon |
| Climate | World crosses 2°C threshold |
