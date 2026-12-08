#!/usr/bin/env python3
"""GASLIGHT - a one-line memecoin pitch.

Entry for make.fun's "One-Line Memecoin Pitch" bounty: invent a memecoin
that does not exist and sell it in a single funny sentence, delivered with
a completely straight face. Running this program writes the pitch to
/output/entry.txt, where the sealed scorer and the judge read it.
"""

import os

COIN = "GASLIGHT"
PITCH = (
    "the only token whose whitepaper rewrites itself every time "
    "you read it, then swears it never said that."
)
ENTRY = COIN + ": " + PITCH

# The sealed gate accepts UTF-8 text of 1 to 160 characters; fail loudly
# here rather than hand the scorer an entry it must mark invalid.
assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
