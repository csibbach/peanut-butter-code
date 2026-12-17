"""Decode warf/grr/Pancake text back into the hidden message.

Usage: python decode.py "waRF WaRf wARf GRr ..."
"""

import sys

from pbcode import BITS, code_to_char


def bits_to_text(bits: list[int]) -> str:
    out = []
    # Read whole 5-bit groups; a leftover partial group is padding.
    for i in range(0, len(bits) - BITS + 1, BITS):
        code = int("".join(map(str, bits[i : i + BITS])), 2)
        out.append(code_to_char(code))
    return "".join(out)


def decode(ciphertext: str) -> str:
    result = []
    bits: list[int] = []
    for token in ciphertext.split():
        word = "".join(c for c in token if c.isalpha())
        if not word:
            continue
        if word.lower() == "pancake":
            result.append(bits_to_text(bits))
            result.append("PANCAKE")
            bits = []
        else:
            bits.extend(1 if c.isupper() else 0 for c in word)
    result.append(bits_to_text(bits))
    return "".join(result)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit('Usage: python decode.py "CIPHERTEXT"')
    print(decode(" ".join(sys.argv[1:])))
