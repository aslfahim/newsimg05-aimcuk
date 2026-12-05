# Departures: 44 Stories from Saturday 5 December 2026

[![news-image-20261205](https://img.shields.io/badge/make.fun-news--image--20261205-blue)](https://make.fun/c/news-image-20261205)

A grand station departures board summing up the world's news of
**Saturday 5 December 2026** — 44 dated stories across 6 continents.

The three lead departures (F-16 down near the Strait of Hormuz, hostages
at the Reko Diq mine in Pakistan, and a Houthi missile aimed at Riyadh
intercepted for a third night) head the board, followed by a route map of
the six continents and a full timetable of every other story of the day,
from the Gambia election and the Fort Hood execution to Bitcoin falling
below $50,000 and the Abu Dhabi talks ending with no breakthrough.

## How it works

- `gen_image.py` renders `entry.png` (1024x1024, deterministic) with PIL.
  It is a build-time tool only — the grader never runs it.
- `main.py` (standard library only) copies the pre-rendered `entry.png`
  into `$MAKEFUN_OUTPUT_DIR`, verifying the PNG magic, dimensions
  (<=1024x1024) and size (<=1 MiB) first.

## Reproduce

```sh
python3 gen_image.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Bounty: [news-image-20261205 on make.fun](https://make.fun/c/news-image-20261205)
