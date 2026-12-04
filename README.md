# Sum up 4 December's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![Rank](https://make.fun/badge/news-image-20261204/tangmingxin63-ai/makefun-world-news-dec04/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard)
[![Reward](https://make.fun/badge/news-image-20261204/tangmingxin63-ai/makefun-world-news-dec04/reward.svg)](https://make.fun/bounty/news-image-20261204)

A world-news graphic for the morning of Friday, 4 December 2026, anchored by the UN succession timeline. It distinguishes updates already reported from the day's scheduled events.

## Run

~~~sh
mkdir -p out
MAKEFUN_OUTPUT_DIR="$PWD/out" node main.ts
~~~

![4 December 2026 world news morning edition](artwork.png)

See [reporting and illustration notes](sources.md). Regenerate with Python, Pillow, and the included OFL fonts by running `python render.py`.

Built with Codex. [Public build record](transcript/) · [Competition requirements](https://make.fun/api/competitions/news-image-20261204/requirements)
