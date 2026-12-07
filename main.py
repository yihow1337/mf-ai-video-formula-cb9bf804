#!/usr/bin/env python3
"""Write the competition artifact to $MAKEFUN_OUTPUT_DIR (default /output).

The formula text lives in entry.txt beside this file. This program copies it
byte for byte -- no clock, no randomness, no network -- so every run writes
identical bytes. The gate (UTF-8, 1-1000 chars, not blank) is asserted here
so an over-length edit to entry.txt fails loudly instead of shipping.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")
MAX_CHARS = 1000


def load_text():
    with open(SOURCE, encoding="utf-8") as handle:
        text = handle.read()
    if not text.strip():
        raise SystemExit("entry.txt is blank")
    if len(text) > MAX_CHARS:
        raise SystemExit("entry.txt is %d chars, limit %d" % (len(text), MAX_CHARS))
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = load_text()
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print("wrote %s (%d chars)" % (target, len(text)), file=sys.stderr)


if __name__ == "__main__":
    main()
