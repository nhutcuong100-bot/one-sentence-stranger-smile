#!/usr/bin/env python3
"""Smile-sentence writer.

A tiny program for the one-sentence competition: it holds one fixed
sentence and writes it to the file the grader reads. The length guard
runs first, so a sentence outside the 1-280 window never reaches disk.
"""

import os
import sys

MAX_CHARS = 280
MIN_CHARS = 1
OUTPUT_PATH = "/output/entry.txt"

SENTENCE = (
    "The retired bus driver still waves at every kid on his old route, "
    "and this morning he waved at you twice \u2014 once for the bus, "
    "and once because you looked like you needed it."
)


def check_sentence(text):
    """Refuse anything that is not exactly one short sentence."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "sentence must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if "\n" in text or "\r" in text:
        raise ValueError("sentence must fit on a single line")


def write_sentence(text, path):
    """Write the sentence with no trailing newline."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    check_sentence(SENTENCE)
    write_sentence(SENTENCE, OUTPUT_PATH)


if __name__ == "__main__":
    sys.exit(main())
