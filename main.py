#!/usr/bin/env python3
"""Write the entry line for the phone-battery bounty.

The battery, down to its last 3%, delivers its verdict on the choices
that got it there. One line, written as UTF-8 text.
"""

import os

ENTRY = (
    "3% left. You skipped the charger at lunch for 40 minutes of a "
    "stranger alphabetizing his fridge. We both made choices."
)


def main() -> None:
    # Gate guard: the line must stay within 1-200 chars and 25 words.
    assert 1 <= len(ENTRY) <= 200
    assert len(ENTRY.split()) <= 25
    out = os.environ.get("ENTRY_OUT") or "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
