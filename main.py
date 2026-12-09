#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes one lazy one-liner (80 characters, within the 200-character cap)
to /output/entry.txt. Deterministic: the same line every run, no network,
no input files, no secrets.
"""

import os

LINE = "My fitness tracker congratulated me on 47 steps today, then asked if I was okay."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
