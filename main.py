"""Write one alarm-clock excuse (<=160 chars) to /output/entry.txt."""

import os

LINE = (
    "Sorry — I hit snooze on myself, dreamed I was a church bell with "
    "Sundays off, and woke up to you already hating me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
