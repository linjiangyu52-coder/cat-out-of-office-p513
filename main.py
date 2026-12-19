#!/usr/bin/env python3
"""Cat's Out-of-Office entry for make.fun.

The human went on vacation and left the cat in charge of the inbox.
This program writes the cat's one-line out-of-office auto-reply to
/output/entry.txt, after checking it against the competition gate:
UTF-8 text, a single line, between 1 and 200 characters.
"""

import os
import sys

# The joke: the cat has not merely taken over the house, it has
# reclassified the returning owner as staff who must knock.
LINE = (
    "Out of office: my human is on vacation, so I've changed the locks "
    "and the Wi-Fi password — when he returns, he and your email can "
    "knock and wait outside like the rest of the staff."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    """Raise ValueError if the line would fail the competition gate."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if "vacation" not in line:
        raise ValueError("entry must mention the owner's vacation")


def main() -> int:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
