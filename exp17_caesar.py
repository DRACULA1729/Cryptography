"""Experiment 17: Caesar cipher — standalone implementation with brute force."""

import argparse
import string


ENGLISH_FREQ = {
    'E': .1270, 'T': .0906, 'A': .0817, 'O': .0751, 'I': .0697, 'N': .0675,
    'S': .0633, 'H': .0609, 'R': .0599, 'D': .0425, 'L': .0403, 'C': .0278,
    'U': .0276, 'M': .0241, 'W': .0236, 'F': .0223, 'G': .0202, 'Y': .0197,
    'P': .0193, 'B': .0129, 'V': .0098, 'K': .0077, 'J': .0015, 'X': .0015,
    'Q': .0010, 'Z': .0007,
}


def caesar(text: str, shift: int) -> str:
    out = []
    for ch in text:
        if ch.isupper():
            out.append(chr((ord(ch) - 65 + shift) % 26 + 65))
        elif ch.islower():
            out.append(chr((ord(ch) - 97 + shift) % 26 + 97))
        else:
            out.append(ch)
    return ''.join(out)


def chi_squared(text: str) -> float:
    text = ''.join(c for c in text.upper() if c.isalpha())
    if not text:
        return float('inf')
    n = len(text)
    score = 0.0
    for letter in string.ascii_uppercase:
        observed = text.count(letter)
        expected = ENGLISH_FREQ[letter] * n
        score += (observed - expected) ** 2 / max(expected, 1e-9)
    return score


def brute_force(ciphertext: str, top: int = 3):
    candidates = []
    for shift in range(26):
        candidate = caesar(ciphertext, -shift)
        candidates.append((chi_squared(candidate), shift, candidate))
    candidates.sort(key=lambda t: t[0])
    return candidates[:top]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Caesar cipher tool")
    parser.add_argument('action', choices=['encrypt', 'decrypt', 'break'])
    parser.add_argument('text', nargs='?')
    parser.add_argument('--shift', type=int, default=3)
    args = parser.parse_args()

    if args.action == 'break':
        text = args.text or input("ciphertext: ")
        print("Top candidates (ranked by chi-squared vs English):")
        for score, shift, plain in brute_force(text):
            print(f"  shift={shift:2d}  chi2={score:7.2f}  -> {plain}")
    else:
        text = args.text or input(f"text to {args.action}: ")
        s = args.shift if args.action == 'encrypt' else -args.shift
        print(caesar(text, s))
