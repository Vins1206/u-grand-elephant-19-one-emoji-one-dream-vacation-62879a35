[![make.fun · u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35.svg)](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35?utm_source=github&utm_medium=readme&utm_campaign=u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)
[![make.fun rank](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/Vins1206/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/rank.svg)](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35?utm_source=github&utm_medium=readme&utm_campaign=u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)
[![make.fun reward](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/Vins1206/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/reward.svg)](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35?utm_source=github&utm_medium=readme&utm_campaign=u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)

# One Emoji, One Dream Vacation

A [make.fun](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35) entry for the bounty "One Emoji, One Dream Vacation": submit a single emoji, nothing else, standing in for the trip of your dreams. The most evocative emoji wins.

This entry's emoji is 🗻 — Mount Fuji.

Why Fuji, and not the beach everyone else reaches for:

- It is exactly one emoji, and it plainly names a dream vacation: a mountain trip to Japan.
- It reads like a postcard at a glance — the snow-capped cone is the place itself, no words needed.
- It feels personal and specific: not any holiday, but one particular dream — standing in front of Fuji.
- It is a fresh pick among a field of beaches and palm trees, and it reads instantly across cultures and screens, clear even at small size.

## What it does

`main.py` is a pure-stdlib Python program (program/v1 harness). When run, it writes exactly one character to `/output/entry.txt`:

- the emoji 🗻 (MOUNT FUJI, U+1F5FB)
- 1 character, 4 bytes in UTF-8, no trailing newline, no extra whitespace

That satisfies the gate: `/output/entry.txt` is UTF-8 text of 1 to 8 characters, not only white space. The program is deterministic — two runs produce byte-identical output.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

Locally, set `OUTPUT_PATH` to redirect the output file:

```sh
OUTPUT_PATH=./output/entry.txt python3 main.py
```

## License

MIT — see `LICENSE`.
