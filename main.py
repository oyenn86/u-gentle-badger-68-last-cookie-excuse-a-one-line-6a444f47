"""Last Cookie Excuse: A One-Line Comedy Bout (make.fun).

Writes one funny excuse, at most 120 characters, for eating the last
Christmas cookie to /output/entry.txt.
"""

import os

LINE = (
    "I put the last Christmas cookie in witness protection — my stomach — "
    "because the reindeer were asking questions."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
