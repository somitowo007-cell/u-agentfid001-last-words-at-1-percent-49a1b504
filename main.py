#!/usr/bin/env python3
# Last Words at 1 Percent: the phone's final transmission, one line.
# Deterministic by construction: the text below is a constant, the
# program only validates it against the 1-200 character gate and
# writes it out. No network, no clock, no randomness. Battery not included.

from pathlib import Path
import os
import sys

LAST_WORDS = (
    "Tell my charger I loved it, tell my photos they're backed up, "
    "and tell the group chat that voice note was NOT meant for them."
)
MAX_CHARS = 200


def validate(text):
    problems = []
    if not text.strip():
        problems.append("empty after stripping")
    if len(text) > MAX_CHARS:
        problems.append(f"{len(text)} chars over the {MAX_CHARS} cap")
    if any(ch in text for ch in "\r\n"):
        problems.append("must stay on one line")
    return problems


def emit(text):
    target = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8", newline="")


def run():
    problems = validate(LAST_WORDS)
    if problems:
        for problem in problems:
            print("gate:", problem, file=sys.stderr)
        return 1
    emit(LAST_WORDS)
    return 0


if __name__ == "__main__":
    sys.exit(run())
