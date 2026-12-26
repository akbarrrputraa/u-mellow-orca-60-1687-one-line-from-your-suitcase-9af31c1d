"""One line from your suitcase after the trip.

Writes one original line (1-160 characters) to /output/entry.txt,
deterministically, with no input and no network.
"""

import os

LINE = "You sat on me to zip me, stuffed in fridge magnets for people you don't even like, and left me unopened by the door for a week."


def main() -> None:
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
