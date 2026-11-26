#!/usr/bin/env python3
"""Rename the Planet - one funny new name for Mars, plus the why.

Writes a single line (106 characters) to /output/entry.txt.
Pure standard library; no network, no secrets, deterministic.
"""

import os

LINE = "Rename Mars The Landlord \u2014 it charges rent in red dust, keeps your deposit, and never once fixes the thin air."


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
