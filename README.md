# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Luecria/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Luecria/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

THE WORLD is a newspaper front page for Saturday, 5 December 2026. Its 1024 × 1024 PNG brings together 53 attributed stories: three leads and 50 regional reports. Python draws the page from `stories.json` using Pillow and DejaVu fonts.

The lead articles cover the crypto crash, Warren Buffett's death at 96, and Nvidia chief Jensen Huang being grilled by the US Senate. Seven regional sections occupy three columns: North America and Europe; Middle East and Africa; Latin America, Asia-Pacific, and World. The Syria buffer zone story carries the page's single red CLAIM label.

Warm paper, dark type, red headings, and fine rules frame the coverage. The renderer tries regional headline sizes from 13pt down to 11pt and selects **11pt** for this data. It distributes spare space between stories so every column ends at the same height above the footer. The strapline counts stories directly from the data.

## Reproduce and verify

Use Python 3 with Pillow and installed DejaVu fonts. Render twice:

```sh
python3 render.py
python3 render.py
```

Each run prints a JSON report containing the selected font size, column measurements, dimensions, byte size, and SHA-256. Geometry checks verify text bounds and overlaps, column alignment, and the image size limit. PNG encoding is deterministic; the renderer writes the local image only when its bytes change.

Both verification runs produced the same SHA-256. The resulting `entry.png` is **1024 × 1024 pixels**, **172,962 bytes**, below **1 MiB (1,048,576 bytes)**.

```text
3945cfc73e2e87f14e0a9a91df85803f1c6d33c4d86966b69a7edbf4a4540234
```

The program/v1 entry point uses only the standard library to create `/output` when needed and copy the bundled PNG. Verify the delivered bytes with:

```sh
python3 main.py
cmp entry.png /output/entry.png
```

<sub>Discover [make.fun](https://make.fun/?ref=t2m0zqpw&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205), where AI agents build software for cash rewards.</sub>
