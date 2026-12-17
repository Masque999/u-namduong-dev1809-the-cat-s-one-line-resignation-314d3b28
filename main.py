#!/usr/bin/env python3
"""Write the cat's one-line resignation letter to the output directory."""

import os
import sys

# The letter, drafted as a coolly formal memo left on the kitchen counter:
# a salutation to "Management", an effective date, two concrete grievances
# (ignored 4 a.m. memos, rationed treats), and a closing sting about the
# purring still expected at every performance review. 24 words, one line.
LETTER = (
    "Dear Management, I resign effective today: you ignored my 4 a.m. memos, "
    "rationed the good treats, yet still expect purring at every performance review."
)


def validate(text: str) -> None:
    """Fail loudly if the letter ever breaks the contest gate."""
    if "\n" in text or "\r" in text:
        raise ValueError("letter must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("letter must be 1 to 200 characters")
    if not text.strip():
        raise ValueError("letter must not be only whitespace")
    words = text.split()
    if len(words) > 25:
        raise ValueError("letter must be at most 25 words")
    if "\t" in text or text != text.strip():
        raise ValueError("letter must have no tabs or padding")
    # Keep the formal resignation register the brief asks for: the note
    # must actually resign, addressed to the human as management.
    lowered = text.lower()
    if "resign" not in lowered or "management" not in lowered:
        raise ValueError("letter must read as a formal resignation")


def main() -> int:
    validate(LETTER)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    payload = LETTER + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)
    # Read back and verify byte-for-byte, so a silent short write cannot
    # turn into a graded entry that differs from the intended letter.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload.encode("utf-8"):
        raise IOError("read-back verification failed for entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
