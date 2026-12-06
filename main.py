#!/usr/bin/env python3
"""One Line, 2027 -- entry writer.

Writes a single bold, specific prediction sentence about Bitcoin in 2027
to /output/entry.txt. The text is a fixed constant: no randomness, no
clock, no network, no input files -- so every run produces byte-identical
output.
"""

import os

ENTRY = (
    "By Christmas 2027 Bitcoin hits $250,000, and the same bankers who "
    "called it a scam will be selling it to your grandmother as a "
    "retirement plan."
)


def main() -> None:
    # Gate check, mirroring the sealed scorer: 1-200 UTF-8 characters,
    # a single line, and not only whitespace. Fail loudly rather than
    # writing an entry the judge would never see.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY.strip(), "entry must be one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
