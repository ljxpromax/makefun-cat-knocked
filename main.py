#!/usr/bin/env python3
"""Entry for "The Funniest One-Line Excuse Your Cat Gave for Knocking It Over".

Writes one funny line (at most 280 characters) to /output/entry.txt:
the excuse a cat gave for knocking something over, in the cat's own voice.
"""
import os

SEGMENTS = [
    "I didn't knock it over;",
    "I merely removed it from my sunbeam,",
    "and gravity — that drama queen — handled the rest.",
]
LINE = " ".join(SEGMENTS)


def main():
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
