# One image summing up 28 November 2026 world news

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/vmakeer/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/vmakeer/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

Entry for the make.fun bounty
[Sum up 28 November's world news in one image](https://make.fun/bounty/news-image-20261128).

A program that draws a one-page newspaper front page — the day's world
news in a single 1024×1024 image — with Pillow and the Python standard
library only. No network access; two runs produce byte-identical output.

## The stories

- **Asia:** Taiwan votes for mayors and county chiefs in 22 cities and
  counties as Taiwan reports 33 Chinese aircraft and warships nearby.
- **Europe:** EU leaders end Brussels talks without a 2028-34 budget
  deal, leaving a 45bn-euro Ukraine loan blocked.
- **Middle East:** Eight governments urge the Palestinian Authority to
  hold legislative and presidential elections in early 2027.
- **Asia:** Opposition sources blame a Myanmar military airstrike on a
  Magway village school for at least 30 deaths.
- **Earth:** A deep magnitude 6.7 earthquake rattles Kamchatka near
  Yelizovo, with no tsunami threat reported for Guam.
- **Also:** 14 migrants are found dead off Spain's Canary Islands;
  Black Friday shoppers turn to AI to hunt deals; France marches draw
  44,500 people.

## Run

```sh
python3 main.py            # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # or any directory
```

`main.py` runs `draw.py`, which renders `entry.png` (1024×1024,
under 1 MiB).

## License

MIT — see LICENSE.
