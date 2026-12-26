"""One line introducing Santa's backup reindeer."""

import os

ENTRY = (
    "Meet Gary, Santa's backup: no flight hours, a borrowed harness "
    "two sizes small, and he only applied because the ad said "
    "'urgent — snacks provided.'"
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
