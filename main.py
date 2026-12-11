#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes one original line - a laptop's last words at 1% battery -
to /output/entry.txt. Deterministic: the same line on every run.
"""

import os

LINE = "One percent. The charger is under your bed. It has been there all week."


def validate(text):
    """Mirror the bounty gate: 1-120 chars, one line, not only whitespace."""
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1-120 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read it back and confirm the file holds exactly the line we wrote.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("entry.txt does not match the line")


if __name__ == "__main__":
    main()
