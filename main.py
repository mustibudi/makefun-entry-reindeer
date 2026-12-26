"""One line introducing Santa's backup reindeer."""

import os

ENTRY = (
    "Meet Blister, who arrived in 2019 after Santa misread 'Blitzen' "
    "on the roster and has been too polite to leave."
)
OUTPUT = "/output/entry.txt"


def main() -> None:
    # One line, 160 characters at most, per the brief.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(OUTPUT, 0o644)


if __name__ == "__main__":
    main()
