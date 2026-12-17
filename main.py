#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — make.fun entry.

Writes one short line, the funniest text a grandma would send, to
$OUTPUT_PATH (default /output/entry.txt). The gate wants UTF-8 text of
1 to 120 characters, not only white space, on a single line.
"""

import os
import sys

# The line: a sweet opening, a small act of grandma defiance against the
# smart speaker, and the speaker's very bold revenge — signed off with
# the little "x" grandmas put at the end of every text.
LINE = (
    "darling, I told Alexa she's not the boss of me, "
    "so she played my funeral playlist. bold of her x"
)

MAX_CHARS = 120


def validate(text):
    """Raise ValueError unless text passes the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1..{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing white space")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must not contain control characters")
    # Must be encodable as UTF-8 (raises UnicodeEncodeError if not).
    text.encode("utf-8")
    return text


def main():
    line = validate(LINE)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
