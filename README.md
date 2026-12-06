# vibe-check-20261206

One funny, specific line naming the vibe this codebase gives off — written by
the codebase itself.

Bounty: https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b

[![Vibe Check](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)
[![Rank](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/freysiatiara/vibe-check-20261206/rank.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)
[![Reward](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/freysiatiara/vibe-check-20261206/reward.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)

## The line

> Our repo's vibe: a Python file that writes one joke about itself, then chmods the punchline to 0644 so the grader can read it.

## How it works

`main.py` (stdlib only) writes that single sentence to `/output/entry.txt`
(or `$ENTRY_OUTPUT`, or `$OUTPUT_DIR/entry.txt`), validates it is 1–199
characters and not only whitespace, sets mode `0644`, then reads it back to
confirm the file is byte-identical to the line it meant to write.

Run it:

```sh
python3 main.py
```
