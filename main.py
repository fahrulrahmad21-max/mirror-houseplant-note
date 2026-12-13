"""Bathroom-mirror note entry: one line, at most 140 characters."""

import os

OPENING = "You're not behind, you're a houseplant with deadlines:"
CARE = "water, sunlight, floss,"
RULE = "and stop reading emails in bed."


def build_entry() -> str:
    """Assemble the mirror note from its named parts."""
    return f"{OPENING} {CARE} {RULE}"


def main() -> None:
    entry = build_entry()
    assert entry.strip(), "entry must not be blank"
    assert 1 <= len(entry) <= 140, len(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
