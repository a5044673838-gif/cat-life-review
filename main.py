#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line -- the review a cat would write about its human's
life choices -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3 standard library only.
"""

import os

ENTRY = (
    "You moved cities for a promotion, then blew the raise on a couch "
    "I claimed in five minutes. I've never made a bad decision."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 199, f"entry length {len(text)} out of range 1..199"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must have no leading/trailing whitespace"
    assert text.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)  # no trailing newline: the entry is the line itself


if __name__ == "__main__":
    main()


















