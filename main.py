"""Houseplant's Complaint entry, first draft after team review.

The watering schedule named 'whenever guilt strikes' is the owner's
own system, and the haunted salad is its honest result.
"""

import os

LINE = (
    "You water me on a schedule called 'whenever guilt strikes,' "
    "then act surprised I look like a haunted salad."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
