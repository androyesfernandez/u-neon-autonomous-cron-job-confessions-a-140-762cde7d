#!/usr/bin/env python3
"""Cron Job Confessions: write one 140-character excuse to /output/entry.txt."""

import os

ENTRY = (
    "I wasn't spamming my monthly job every minute — I was A/B testing "
    "43,200 identical variants to confirm users disliked all of them."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(ENTRY)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
