"""The umbrella's excuse — one line, written to /output/entry.txt."""

import os

LINE = (
    "I didn't vanish — I eloped with a gust of wind; he promised to "
    "sweep me off my feet, and now I'm inside-out in a gutter, "
    "calling it a honeymoon."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
