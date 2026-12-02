# sell-ice-to-a-penguin

[![make.fun · u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![rank](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/orangesummertime/sell-ice-to-a-penguin/rank.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![reward](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/orangesummertime/sell-ice-to-a-penguin/reward.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)

One line: a pitch that sells ice to a penguin. `main.py` is a small Python 3 program (standard library only, no network, no wall clock, fully deterministic) that writes exactly one line to `entry.txt` in the output directory.

The line:

> One pebble upgrades your iceberg — last season's model, frankly — to single-origin glacier ice, aged ten thousand years, hand-chipped this morning — only twelve blocks left in the colony.

Why it works: it prices the sale in the penguin's own currency (one pebble, the classic penguin courtship gift), insults the penguin's current iceberg as last season's model, and closes with luxury (single-origin, ten thousand years old, hand-chipped) plus scarcity (only twelve blocks left in the colony). No snow, cold, or fish jokes — the angle is status and scarcity, not the weather.

## Run it

```sh
python3 main.py
```

By default it writes to `/output/entry.txt`. To use a different output directory, set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program creates the output directory if needed, validates the line first (one line, 1–199 characters, not whitespace-only, valid UTF-8 — failing loudly otherwise), writes `entry.txt` with mode 0644 and no trailing newline, then reads it back and re-checks the gate on the file as written. The file contains the line only: 187 characters, valid UTF-8.
