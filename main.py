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


def validate_line(line: str) -> str | None:
    """Return an error message if `line` breaks the competition gate.

    The gate's exact rule: the entry must be valid UTF-8 text of
    1-240 characters and not whitespace-only. Returns None when valid.
    """
    try:
        data = line.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"line is not valid UTF-8 text: {exc}"
    try:
        decoded = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        return f"line is not valid UTF-8 text: {exc}"
    if decoded != line:
        return "line is not valid UTF-8 text: round-trip mismatch"
    if not 1 <= len(line) <= 240:
        return f"line is {len(line)} chars, must be 1-240"
    if not line.strip():
        return "line must not be only whitespace"
    return None


def main() -> int:
    error = validate_line(MOON_LINE)
    if error is not None:
        print(f"invalid entry line: {error}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    data = MOON_LINE.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(data)
    print(f"wrote {len(data)} bytes to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
