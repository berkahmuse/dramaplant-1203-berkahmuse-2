"""Drama Queen Houseplant entry: one line, written deterministically.

Fixer revision: gate check and byte-exact readback added below.
"""

import os

LINE = (
    "Darling, you left me three weeks unwatered, so this is my will and "
    "farewell: I leave my last leaf to the sink — it, at least, gets water."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(LINE.encode("utf-8"))
    with open("/output/entry.txt", "rb") as fh:
        assert fh.read() == LINE.encode("utf-8")


if __name__ == "__main__":
    main()
