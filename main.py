"""Prove I live here — one excuse line for a late arrival at work."""

import os

LINE = (
    "Sorry I'm late: my smart lock updated overnight, forgot my face, "
    "and made me prove I live here to my own front door."
)


def main():
    # Gate guard: the sealed scorer accepts 1-140 UTF-8 characters.
    assert 1 <= len(LINE) <= 140
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
