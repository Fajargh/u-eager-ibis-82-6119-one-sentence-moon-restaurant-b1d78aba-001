#!/usr/bin/env python3
"""One-sentence Moon restaurant review.

Writes a single-sentence review of the Moon as a restaurant to
/output/entry.txt (creating /output if needed) and prints it.
Standard library only; deterministic output.
"""

import os

ENTRY = (
    # One sentence, one terminal period, no second sentence:
    # concrete Moon detail (crater room, freeze-dried menu, oxygen
    # surcharge on the bill), a critic's recommendation, and a single
    # comic idea — charging diners for the air — with the punchline
    # landing in the closing clause.
    "The dining room is a grey crater, the tasting menu arrives "
    "freeze-dried, and the bill carries a $400 oxygen surcharge "
    "\u2014 the only thing here that takes your breath away \u2014 "
    "so book only if you like dinner weightless and your wallet lighter."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
