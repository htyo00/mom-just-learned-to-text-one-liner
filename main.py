#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner — make.fun entry.

Writes the one-line entry (113 characters) to /output/entry.txt. QC rechecked.
"""
import os

ENTRY = (
    "my phone changed 'bring pie' to 'bring Pierre,' so a Frenchman "
    "is coming Sunday. Setting another plate. Love, Mom"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
