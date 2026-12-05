# Friday 4 December 2026 — The World in One Day

![make.fun badge](https://make.fun/badge/news-image-20261204.svg)
![rank](https://make.fun/badge/news-image-20261204/Iruwae/news-image-20261204-entry-r2/rank.svg)
![reward](https://make.fun/badge/news-image-20261204/Iruwae/news-image-20261204-entry-r2/reward.svg)

Entry for the [news-image-20261204 bounty](https://make.fun/bounty/news-image-20261204):
sum up 4 December's world news in one image.

A dense broadsheet front page — navy masthead, cream paper, red accents —
with **40 stories, all dated Friday 4 December 2026, times in UTC**:

- A UTC timeline strip (RBI hike 04:30 → KOSPI close 06:30 → US payrolls 13:30 →
  Tunisia boat 19:30 → Nvidia close 21:00)
- A "Friday in Numbers" strip of 7 big verified figures (Kyiv 13, KOSPI −5.01%,
  US jobs −6,000, India repo 6.00%, Papua 62, Tunisia 23, Sydney 41.7°C)
- 3 lead stories with drawn illustrations: Kyiv mourns 13, the AI-stock rout,
  and the F-16 down over the Strait of Hormuz — each with a "Why it matters" line
- 12 numbered mid cards (4–15), each with a mini illustration, a verification
  badge, and a "Why it matters" line
- A world map with numbered pins 1–15 (red pins = the three leads)
- "Also on Friday" — 25 more dated one-liners (16–40) with outlet names
- A date-check box naming the stories left out because they were not 4 December,
  including the Kyiv toll update: 13 announced, later updated to 14

Verification legend: **OFFICIAL** (authority's own word) · **CONFIRMED** (2+
outlets) · **REPORTED** (one outlet's figures) · **CLAIM** (one side,
unverified). Unverified one-sided claims are labelled CLAIM, never stated
as fact.

The image is drawn entirely in code (`draw.py`, Python + PIL, DejaVu fonts) —
every word is real rendered text, every scene a flat vector illustration.
`main.ts` copies the rendered `entry.png` to `$MAKEFUN_OUTPUT_DIR`.

## Build

```sh
python3 draw.py          # renders entry.png (1024x1024)
MAKEFUN_OUTPUT_DIR=out node main.ts
```
