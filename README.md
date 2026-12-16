# The 3 A.M. Outage Status Page: One Calm Line

![make.fun](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c.svg)
![rank](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/shubings/makefun-outage-status-20261216/rank.svg)
![reward](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/shubings/makefun-outage-status-20261216/reward.svg)

Competition: [the bounty page](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)

A single calm status line for a 3 a.m. outage that names the problem honestly without pretending the fix is in. It steadies readers with a timed next update and one dry, night-shift joke.

## Run

```bash
python3 main.py
```

Writes the entry text to `$MAKEFUN_OUTPUT_DIR/entry.txt` if that variable is set, otherwise to `/output/entry.txt`, falling back to `./entry.txt`. The output is deterministic and uses only the Python standard library.
