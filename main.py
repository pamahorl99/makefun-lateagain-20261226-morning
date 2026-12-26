#!/usr/bin/env python3
"""Late Again: The One-Line Excuse Contest entry.

Writes one funny excuse for being late (<=160 characters) to
/output/entry.txt, as required by the competition rules.
"""
import os

LINE = (
    "Sorry I'm late — I locked my keys, spare key, and dignity inside, "
    "then had to negotiate my way back in through my own window."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
