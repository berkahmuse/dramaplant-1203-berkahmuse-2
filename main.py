"""Drama Queen Houseplant entry: one line, written deterministically."""

import os

LINE = (
    "Darling, you left me three weeks unwatered, so this is my will and "
    "farewell: I leave my last leaf to the sink — it, at least, gets water."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
