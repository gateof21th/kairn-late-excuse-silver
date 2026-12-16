"""Write the one-line excuse for being late to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late — my neighbor's toddler hid my shoe in his toy oven, "
    "and the ransom was two fruit snacks."
)


def main() -> None:
    # Competition gate: UTF-8 text of 1 to 140 characters, one line.
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
