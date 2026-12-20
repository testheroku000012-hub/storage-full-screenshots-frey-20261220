"""4,000 Screenshots of the Warning: a self-incriminating bug line.

Blind QA ranked this storage-full loop first: the reporter filled the
phone with screenshots of the very warning they are complaining about,
and the concrete 4,000 lands the turn on the last few words.
Stdlib only.
"""

import os

LINE = (
    "BUG: App says storage full, but I only saved 4,000 screenshots "
    "of the storage-full warning."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
