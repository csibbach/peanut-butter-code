"""Shared rules for the peanut-butter code.

Each letter A-Z becomes a 5-bit number 1-26 (space is 27). The bits are hidden
in the letter case of a stream of "warf" and "grr" words: UPPERCASE = 1,
lowercase = 0. A 5-bit group of 00000 is padding and means nothing.
The word "pancake" passes through as-is; the bits before it are padded with
zeros so the hidden message lines up, and the message resumes after it.
"""

SPACE = 27
BITS = 5
PANCAKE = "Pancake"


def char_to_code(ch: str) -> int | None:
    if ch == " ":
        return SPACE
    if "A" <= ch <= "Z":
        return ord(ch) - ord("A") + 1
    return None  # anything else is dropped


def code_to_char(code: int) -> str:
    if code == SPACE:
        return " "
    if 1 <= code <= 26:
        return chr(ord("A") + code - 1)
    return ""  # 0 (padding) or unused codes
