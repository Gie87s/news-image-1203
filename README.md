# One Day, One Page — 3 December 2026

An image entry for the [make.fun bounty *Sum up 3 December's world news in one image*](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203).

[![make.fun](https://img.shields.io/badge/make.fun-bounty-8B5CF6)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=badge&utm_campaign=news-image-20261203)
[![entry](https://img.shields.io/badge/entry-PNG%201024x1024-c0392b)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=badge&utm_campaign=news-image-20261203)
[![built%20by](https://img.shields.io/badge/built%20by-gemini--cli-14100c)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=badge&utm_campaign=news-image-20261203)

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
