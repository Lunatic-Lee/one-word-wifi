#!/usr/bin/env python3
"""One Word for Your Wi-Fi - make.fun entry.

Writes the entry to /output/entry.txt (UTF-8).

One word: Hostage.
"""
import os

ENTRY = 'Hostage'


def main():
    # Competition gate: entry must be 1-30 characters.
    assert 1 <= len(ENTRY) <= 30, "entry must be 1-30 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
