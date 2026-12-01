#!/usr/bin/env python3
"""Write the tournament-winning one-line JavaScript roast to /output/entry.txt."""

import os

ENTRY = "JavaScript turned my number into a string, my string into NaN, and my deadline into a promise it never kept."
# Written exactly as-is: no trailing newline, 108 bytes.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
