"""The 2 AM Fridge Excuse.

A smart fridge explains, in under 15 words and 100 characters,
why all the snacks vanished at 2 AM. Writes the single-line
entry to /output/entry.txt and prints it.
"""

import os

ENTRY = "2 AM firmware update ate your snacks. Patch notes: delicious. Sorry, no rollback."
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    """Validate the entry, write it to /output/entry.txt, and print it."""
    assert len(ENTRY) <= 100, f"entry too long: {len(ENTRY)} chars"
    assert len(ENTRY.split()) < 15, f"entry too wordy: {len(ENTRY.split())} words"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip() == ENTRY, "entry must not have surrounding whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    return ENTRY


if __name__ == "__main__":
    main()
