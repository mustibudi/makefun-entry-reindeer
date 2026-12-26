"""Entry: one line naming Santa's backup reindeer."""

import os

ENTRY = (
    "Meet Gary: no glowing nose, no flight experience, just a reindeer "
    "who answered Santa's ad because it said 'urgent, snacks provided.'"
)
OUTPUT = "/output/entry.txt"


def main() -> None:
    """Write the single entry line to the output file."""
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 160
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
