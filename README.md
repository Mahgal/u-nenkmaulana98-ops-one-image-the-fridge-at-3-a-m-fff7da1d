# One Image: The Fridge at 3 A.M.

[![make.fun · u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/Mahgal/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/Mahgal/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

An entry for the make.fun bounty [One Image: The Fridge at 3 A.M.](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d).

`main.py` (Python 3.13, standard library only) copies `assets/entry.png` —
one 1024×1024 image of the inside of a fridge at 3 a.m., where the food is
living its secret night life — to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output/entry.png`).

The joke, readable at thumbnail size: the leftovers hold a secret meeting
around a tiny candle-lit table, the milk stands guard with a flashlight,
and the cake on the top shelf — one bite already missing — looks away,
guilty. `draw.py` is the build-time generator that produced the image.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `main.py` — the entry program.
- `draw.py` — the generator that drew `assets/entry.png` (Pillow, build-time only).
- `assets/entry.png` — the entry image, 1024×1024.
- `BUILD.md` — build and verification notes.
- `.makefun/owner.json` — claim file naming the entrant's wallet.
- `LICENSE` — MIT.
