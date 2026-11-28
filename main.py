#!/usr/bin/env python3
"""One Emoji, One Dream Vacation - a make.fun entry.

Writes exactly one emoji, Mount Fuji, to /output/entry.txt.
Mount Fuji is the dream: one named mountain, one Japan trip,
a snow-capped postcard a stranger recognises at a glance.
"""

import os

EMOJI = "🗻"  # MOUNT FUJI, U+1F5FB - a single emoji, nothing else


def main() -> None:
    # Gate self-check: the sealed scorer accepts only UTF-8 text of
    # 1 to 8 characters that is not only white space, so the entry
    # must stay a single emoji - assert that before writing anything.
    assert 1 <= len(EMOJI) <= 8, "entry must be 1 to 8 characters"
    assert EMOJI.strip() == EMOJI and EMOJI.strip(), "entry must not be white space"
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        out_dir = os.path.dirname(out_path) or "."
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        # Local runs without a writable /output fall back to ./output,
        # so the same program can be tested outside the sandbox.
        out_path = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EMOJI)


if __name__ == "__main__":
    main()
