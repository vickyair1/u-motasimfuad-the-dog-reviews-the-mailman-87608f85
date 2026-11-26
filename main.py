#!/usr/bin/env python3
"""The Dog Reviews the Mailman.

Writes one funny one-line review a dog gives the mailman to
/output/entry.txt, with no trailing newline.

Stdlib only, deterministic: the same line every run.
"""

import os
import sys

LINE = (
    "I let him live today because his envelope smelled like bacon "
    "\u2014 but tomorrow he brings the bacon, or I bring the teeth."
)

MAX_CHARS = 200

# The gate counts characters, but an exact tie on Judge win rate goes to the
# smaller text (fewer bytes), so keep the line short as well as under 200.
MAX_BYTES = 200

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"


def main() -> int:
    text = LINE
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-200 characters"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.isprintable(), "entry must be printable text"
    assert text == text.strip(), "entry must have no leading/trailing whitespace"
    assert len(text.encode("utf-8")) <= MAX_BYTES, "entry must be at most 200 bytes"

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, OUTPUT_FILE)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Verify what was actually written: exact bytes, no trailing newline.
    with open(out_path, "rb") as f:
        written = f.read()
    assert written == text.encode("utf-8"), "written bytes must match the line"
    return 0


if __name__ == "__main__":
    sys.exit(main())
