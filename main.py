#!/usr/bin/env python3
"""The Funniest Gym Excuse entry.

Writes a single original funny excuse for skipping the gym today to
/output/entry.txt: one line, 129 characters, pure ASCII. The joke is a
mini-story with the payoff on the last words: the narrator drove all
the way to the gym, sat in the parking lot, and then reclassified the
walk back to the car as the workout itself.
"""

import os

LINE = "I drove all the way to the gym, sat in the parking lot for twenty minutes, and decided the walk back to my car counted as cardio."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
