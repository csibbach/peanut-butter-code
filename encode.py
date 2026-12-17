"""Encode a message as warf/grr/Pancake text.

Usage: python encode.py "GIVE ME HAM"
"""

import random
import re
import sys

from pbcode import BITS, PANCAKE, char_to_code


def message_to_bits(text: str) -> list[int]:
    bits = []
    for ch in text:
        code = char_to_code(ch)
        if code is not None:
            bits.extend(int(b) for b in format(code, f"0{BITS}b"))
    return bits


WARF_CHANCE = 0.8  # "warf" 4 times in 5, "grr" otherwise


def random_word(remaining: int) -> str:
    """Pick the next word for `remaining` bits still to hide."""
    if remaining >= 4 and random.random() < WARF_CHANCE:
        return "warf"
    # "grr" (2-10 r's). Fewer than 4 bits left: the shortest "grr" pads the end.
    # Otherwise keep it no longer than the bits left, so it never adds padding.
    longest = max(3, min(11, remaining))
    return "g" + "r" * (random.randint(3, longest) - 1)


def bits_to_words(bits: list[int]) -> list[str]:
    """Spread bits across random words; the last word is padded with 0s."""
    words = []
    i = 0
    while i < len(bits):
        word = random_word(len(bits) - i)
        chunk = bits[i : i + len(word)]
        chunk += [0] * (len(word) - len(chunk))  # zero padding
        words.append("".join(c.upper() if b else c for c, b in zip(word, chunk)))
        i += len(word)
    return words


def encode(message: str) -> str:
    # Normalize: uppercase, collapse whitespace.
    message = " ".join(message.upper().split())
    # Split around "PANCAKE"; each piece is encoded separately.
    pieces = re.split(r"PANCAKE", message)
    words = []
    for n, piece in enumerate(pieces):
        words += bits_to_words(message_to_bits(piece))
        if n < len(pieces) - 1:
            words.append(PANCAKE)
    return " ".join(words)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit('Usage: python encode.py "YOUR MESSAGE"')
    print(encode(sys.argv[1]))
