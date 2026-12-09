"""Describe Your Cat in One Line.

Writes one line, at most 200 characters, to /output/entry.txt:
a description of one particular cat through its looks, habits
and crimes. One torn ear and a white chin; a toy mouse found
drowned in the water bowl every night; the bedside glass drunk
from instead; and a wet-pawed 4:40 chest-sit to check the
owner noticed the body.
"""

import os

LINE = (
    "One torn ear, white chin: every night she drowns her toy "
    "mouse in the water bowl, drinks from my bedside glass "
    "instead, and at 4:40 sits on my chest, wet-pawed, to "
    "check I noticed the body."
)

MAX_CHARS = 200


def validate(line):
    """Mirror the sealed gate: UTF-8 text, 1 to 200 characters,
    not only white space, on a single line."""
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if line != line.strip():
        raise ValueError("entry must carry no padding white space")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 200 characters")
    line.encode("utf-8")
    return line


def main():
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
