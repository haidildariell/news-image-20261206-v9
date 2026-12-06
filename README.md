# Sum up 6 December 2026's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/c/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/haidildariell/news-image-20261206-v9/rank.svg)](https://make.fun/c/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/haidildariell/news-image-20261206-v9/reward.svg)](https://make.fun/c/news-image-20261206)

A one-page light-paper newspaper that sums up the world news of
**Sunday 6 December 2026**: 34 dated stories, a hero row of four drawn
scenes, a day-in-numbers strip, a "Sunday in UTC" timeline, a numbered
world map with a Middle East zoom, and a DATE CHECK footer that names
other-day news kept out of the paper.

## How it works

`main.py` (Python 3, standard library only) draws the whole page and
writes `/output/entry.png` (1024x1024 PNG, under 1 MiB). It runs with no
network and reads only its own repository files. Text is drawn from the
2-bit bitmap font atlas in `font_data.py` (DejaVu Sans glyphs rendered
once at build time); no system font is read at grading time.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Sources

Every story happened, or was first reported, on 6 December 2026:
Reuters, AP, The New York Times, Al Jazeera, AFP, UKMTO, IEC Gambia,
Formula 1, TNT Sports. Claims are labelled CLAIM; partial counts are
labelled REPORTED; the DATE CHECK footer lists the near-miss other-day
items that were kept out.
