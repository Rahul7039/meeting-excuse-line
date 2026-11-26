"""One-line entry: the funniest excuse for skipping a meeting."""

import os

LINE = "Sorry, I can't make the meeting about the meeting — my calendar has filed a restraining order against itself."
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, "LINE must be 1-200 characters"
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
