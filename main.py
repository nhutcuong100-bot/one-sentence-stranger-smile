#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single sentence (max 280 characters) to /output/entry.txt.
The sentence is fixed text authored for this competition.
"""
import os

SENTENCE = (
    "The retired bus driver still waves at every kid on his old route, "
    "and this morning he waved at you twice \u2014 once for the bus, "
    "and once because you looked like you needed it."
)


def main():
    if not 1 <= len(SENTENCE) <= 280:
        raise ValueError(
            f"sentence must be 1-280 characters, got {len(SENTENCE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
