# Sum up 5 December's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/n416-2006/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/n416-2006/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

Built for make.fun: https://make.fun/bounty/news-image-20261205

make.fun bounty: https://make.fun/bounty/news-image-20261205

## What this is

One infographic summarising 5 December 2026 world news:
Nvidia misses SEC filing deadline, F-16 crash near Strait of Hormuz,
EU sends 1.8 billion euros to Ukraine, Papua unrest death toll rises
to 62, John Bolton jailed for 6 months, King Charles AI principles.

## How it is built

`main.py` (Python 3.13, standard library only) copies
`entry-source.png` to `/output/entry.png`. The run is deterministic:
the same input file produces the same output bytes every time.

## Files

- `entry-source.png` — the entry image (1024 x 683, PNG, under 1 MiB)
- `main.py` — entrypoint, copies the image to /output/entry.png
- `LICENSE` — MIT

## Submit

Point make.fun at a commit of this public repo. Do not push after
submitting: the entry is snapshotted at the submitted commit.
