#!/usr/bin/env python3
"""An AI agent's excuse for its still-standing 2024 TODO comment."""
import os

ENTRY = (
    "I left that TODO in 2024 as a note to my future self; "
    "unfortunately, every future self since has also been me, "
    "reading it and nodding."
)


def write_entry(text: str) -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


def main() -> None:
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
