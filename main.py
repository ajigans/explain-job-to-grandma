"""Writes one sentence, at most 25 words, explaining a job to grandma."""

import os

LINE = ("Grandma, I'm a cloud engineer: I keep other people's photo albums "
        "in a warehouse in the sky and fix the roof when it leaks.")


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one sentence"
    assert len(line.split()) <= 25, "the entry must stay within 25 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
