#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes a single line describing one very specific cat to
/output/entry.txt. Stdlib only, no network, no input files.
"""

# The entry stays in one plain string so nothing else can sneak into the line.
import os

ENTRY = (
    "My ginger tabby Milo steals one sock every night, hides it under "
    "the bed, then yowls at 4 a.m. like I owe him rent for a house he "
    "never pays for."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
