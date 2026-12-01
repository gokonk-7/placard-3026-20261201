#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one single sentence of museum wall-card copy to /output/entry.txt:
a straight-faced year-3026 gallery label for an ordinary 2026 household
object, the wooden clothes peg.
"""

import os

# The placard: one sentence, deadpan museum voice, one ordinary object.
ENTRY = (
    "A wooden clothes peg, two slats of beech pinched shut by a rusting "
    "steel coil, with which a household clamped sopping laundry to a line "
    "and entrusted it to the weather, replacing the peg only when the "
    "spring failed or the wood split between the fingers."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
