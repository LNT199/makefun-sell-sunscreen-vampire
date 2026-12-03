#!/usr/bin/env python3
"""Sell sunscreen to a vampire — a one-line pitch."""

import os

ENTRY = "Your route starts at 9 a.m., every porch faces east, and the dogs already know your name. One bottle and you're the mailman — not the missing-persons poster."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
