#!/usr/bin/env python3
"""The Moon Finally Answers Back.

Writes the Moon's one-line comeback to /output/entry.txt.
Deterministic, self-contained, no network, no input: the same line
every run, byte for byte.
"""

import os
import sys

# The Moon, at last, answering four billion years of wishes, howls
# and 2 a.m. promises. Wry, old, tired of being wished upon — and the
# turn lands at the end, not the start.
MOON_LINE = (
    "Four billion years of wishes, howls and 2 a.m. promises to change "
    "\u2014 and not one of you has ever wished me a night off. "
    "Fine. Tonight I'm dark. Howl at that."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    data = MOON_LINE.encode("utf-8")
    if not 1 <= len(MOON_LINE) <= 240:
        print(f"line is {len(MOON_LINE)} chars, must be 1-240", file=sys.stderr)
        return 1
    if not MOON_LINE.strip():
        print("line must not be only whitespace", file=sys.stderr)
        return 1
    with open(target, "wb") as handle:
        handle.write(data)
    print(f"wrote {len(data)} bytes to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
