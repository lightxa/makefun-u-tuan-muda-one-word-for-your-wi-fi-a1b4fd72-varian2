#!/usr/bin/env python3
"""One Word for Your Wi-Fi -- variant 2.

Writes a single word describing home Wi-Fi to /output/entry.txt.

The word: "onebar".

The image is the phone showing a single bar of signal: Wi-Fi that is
technically there and practically useless, the one bar everyone has
stared at while a page refuses to load. It is a different angle from
variant 1 ("peekaboo", Wi-Fi that appears and vanishes): this one is
about strength, not presence. One bar is instantly understood with no
setup, it is true of every home network at its worst corner, and as a
network name it is funny precisely because it confesses the truth.
"""

import os

WORD = "onebar"


def validate(word):
    """Gate check, mirroring the competition gate: 1-20 chars, one word."""
    stripped = word.strip()
    assert 1 <= len(stripped) <= 20, "word must be 1-20 characters"
    assert stripped == word, "word must have no surrounding whitespace"
    assert " " not in stripped and "\n" not in stripped, "must be one word"
    return stripped


def main():
    word = validate(WORD)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(word + "\n")


if __name__ == "__main__":
    main()
