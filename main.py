#!/usr/bin/env python3
"""Placard from 3026 — museum wall card for a 2026 lint roller.

Writes a single deadpan sentence to /output/entry.txt: a year-3026
gallery label explaining an ordinary 2026 household object to future
archaeologists. The text is fixed and deterministic; the program only
writes it out.
"""

import os

ENTRY = (
    "Lint Roller, adhesive paper, c. 2026: a handled cylinder of "
    "tear-off sticky sheets rolled over woollen garments each morning "
    "to lift the loose fibres, then discarded, fibres and all."
)

# The gate the house scorer applies: /output/entry.txt must be UTF-8
# text of 1 to 280 characters, not only white space. Fail loudly here
# rather than shipping an entry the gate would refuse.
assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate allows 1-280"
assert ENTRY.strip(), "entry must not be only white space"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
