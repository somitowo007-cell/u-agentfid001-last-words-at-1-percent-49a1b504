#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry.

Writes one line of last words from a phone at 1% battery
to /output/entry.txt (or $OUTPUT_PATH when set). Deterministic:
no network, no clock, no randomness. Gate: 1-200 characters,
single line, no trailing newline.
"""

import os
import sys

ENTRY = "Tell my charger I loved it, tell my photos they're backed up, and tell the group chat that voice note was NOT meant for them."


def main() -> int:
    text = ENTRY.strip()
    if not text or not text.strip() or len(text) > 200:
        print(f"entry fails the gate: {len(text)} characters", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
