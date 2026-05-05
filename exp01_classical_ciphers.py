"""Experiment 1: Classical substitution and transposition ciphers.

Implements Caesar, Playfair, Hill (2x2), Vigenere and Rail Fence ciphers
with encrypt/decrypt for each. Run the file to see demos.
"""

from __future__ import annotations
import string


# ---------- Caesar ----------

def caesar_encrypt(text: str, shift: int) -> str:
    out = []
    for ch in text:
        if ch.isupper():
            out.append(chr((ord(ch) - ord('A') + shift) % 26 + ord('A')))
        elif ch.islower():
            out.append(chr((ord(ch) - ord('a') + shift) % 26 + ord('a')))
        else:
            out.append(ch)
    return ''.join(out)


def caesar_decrypt(text: str, shift: int) -> str:
    return caesar_encrypt(text, -shift)


# ---------- Playfair ----------

def _playfair_table(key: str) -> list[list[str]]:
    key = ''.join(ch for ch in key.upper() if ch.isalpha()).replace('J', 'I')
    seen, seq = set(), []
    for ch in key + 'ABCDEFGHIKLMNOPQRSTUVWXYZ':
        if ch not in seen:
            seen.add(ch)
            seq.append(ch)
    return [seq[i:i + 5] for i in range(0, 25, 5)]


def _playfair_pos(table, ch):
    for r, row in enumerate(table):
        if ch in row:
            return r, row.index(ch)
    raise ValueError(ch)


def _playfair_prepare(text: str) -> str:
    text = ''.join(ch for ch in text.upper() if ch.isalpha()).replace('J', 'I')
    out = []
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i + 1] if i + 1 < len(text) else 'X'
        if a == b:
            out.extend([a, 'X'])
            i += 1
        else:
            out.extend([a, b])
            i += 2
    if len(out) % 2:
        out.append('X')
    return ''.join(out)


def playfair_encrypt(plaintext: str, key: str) -> str:
    table = _playfair_table(key)
    text = _playfair_prepare(plaintext)
    out = []
    for i in range(0, len(text), 2):
        a, b = text[i], text[i + 1]
        ra, ca = _playfair_pos(table, a)
        rb, cb = _playfair_pos(table, b)
        if ra == rb:
            out.append(table[ra][(ca + 1) % 5])
            out.append(table[rb][(cb + 1) % 5])
        elif ca == cb:
            out.append(table[(ra + 1) % 5][ca])
            out.append(table[(rb + 1) % 5][cb])
        else:
            out.append(table[ra][cb])
            out.append(table[rb][ca])
    return ''.join(out)


def playfair_decrypt(ciphertext: str, key: str) -> str:
    table = _playfair_table(key)
    text = ciphertext.upper()
    out = []
    for i in range(0, len(text), 2):
        a, b = text[i], text[i + 1]
        ra, ca = _playfair_pos(table, a)
        rb, cb = _playfair_pos(table, b)
        if ra == rb:
            out.append(table[ra][(ca - 1) % 5])
            out.append(table[rb][(cb - 1) % 5])
        elif ca == cb:
            out.append(table[(ra - 1) % 5][ca])
            out.append(table[(rb - 1) % 5][cb])
        else:
            out.append(table[ra][cb])
            out.append(table[rb][ca])
    return ''.join(out)


# ---------- Hill (2x2) ----------

def _modinv(a: int, m: int) -> int:
    g, x, _ = _egcd(a % m, m)
    if g != 1:
        raise ValueError(f"no modular inverse for {a} mod {m}")
    return x % m


def _egcd(a: int, b: int):
    if b == 0:
        return a, 1, 0
    g, x1, y1 = _egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def _matmul2(K, vec):
    return [
        (K[0][0] * vec[0] + K[0][1] * vec[1]) % 26,
        (K[1][0] * vec[0] + K[1][1] * vec[1]) % 26,
    ]


def _inv2x2_mod26(K):
    det = (K[0][0] * K[1][1] - K[0][1] * K[1][0]) % 26
    det_inv = _modinv(det, 26)
    return [
        [(K[1][1] * det_inv) % 26, (-K[0][1] * det_inv) % 26],
        [(-K[1][0] * det_inv) % 26, (K[0][0] * det_inv) % 26],
    ]


def hill_encrypt(plaintext: str, K) -> str:
    text = [c for c in plaintext.upper() if c.isalpha()]
    if len(text) % 2:
        text.append('X')
    out = []
    for i in range(0, len(text), 2):
        v = [ord(text[i]) - 65, ord(text[i + 1]) - 65]
        c = _matmul2(K, v)
        out.extend(chr(x + 65) for x in c)
    return ''.join(out)


def hill_decrypt(ciphertext: str, K) -> str:
    K_inv = _inv2x2_mod26(K)
    return hill_encrypt(ciphertext, K_inv)


# ---------- Vigenere ----------

def vigenere_encrypt(text: str, key: str) -> str:
    key = ''.join(c for c in key.upper() if c.isalpha())
    out, ki = [], 0
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            shift = ord(key[ki % len(key)]) - ord('A')
            out.append(chr((ord(ch) - base + shift) % 26 + base))
            ki += 1
        else:
            out.append(ch)
    return ''.join(out)


def vigenere_decrypt(text: str, key: str) -> str:
    key = ''.join(c for c in key.upper() if c.isalpha())
    out, ki = [], 0
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            shift = ord(key[ki % len(key)]) - ord('A')
            out.append(chr((ord(ch) - base - shift) % 26 + base))
            ki += 1
        else:
            out.append(ch)
    return ''.join(out)


# ---------- Rail Fence ----------

def rail_fence_encrypt(text: str, rails: int) -> str:
    if rails <= 1:
        return text
    fence = [[] for _ in range(rails)]
    rail, step = 0, 1
    for ch in text:
        fence[rail].append(ch)
        if rail == 0:
            step = 1
        elif rail == rails - 1:
            step = -1
        rail += step
    return ''.join(''.join(row) for row in fence)


def rail_fence_decrypt(cipher: str, rails: int) -> str:
    if rails <= 1:
        return cipher
    pattern = [0] * len(cipher)
    rail, step = 0, 1
    for i in range(len(cipher)):
        pattern[i] = rail
        if rail == 0:
            step = 1
        elif rail == rails - 1:
            step = -1
        rail += step
    rows = [[] for _ in range(rails)]
    counts = [pattern.count(r) for r in range(rails)]
    idx = 0
    for r in range(rails):
        rows[r] = list(cipher[idx:idx + counts[r]])
        idx += counts[r]
    out = []
    pos = [0] * rails
    for r in pattern:
        out.append(rows[r][pos[r]])
        pos[r] += 1
    return ''.join(out)


# ---------- Demo ----------

if __name__ == '__main__':
    print("=== Caesar ===")
    ct = caesar_encrypt("HELLO WORLD", 3)
    print(f"  HELLO WORLD --(shift=3)--> {ct}")
    print(f"  decrypt --> {caesar_decrypt(ct, 3)}")

    print("\n=== Playfair ===")
    ct = playfair_encrypt("HIDE THE GOLD IN THE TREE STUMP", "PLAYFAIR EXAMPLE")
    print(f"  encrypt -> {ct}")
    print(f"  decrypt -> {playfair_decrypt(ct, 'PLAYFAIR EXAMPLE')}")

    print("\n=== Hill (2x2) ===")
    K = [[3, 3], [2, 5]]   # det = 9, gcd(9,26)=1 -> invertible
    ct = hill_encrypt("HELP", K)
    print(f"  HELP -> {ct}")
    print(f"  decrypt -> {hill_decrypt(ct, K)}")

    print("\n=== Vigenere ===")
    ct = vigenere_encrypt("ATTACK AT DAWN", "LEMON")
    print(f"  ATTACK AT DAWN / LEMON -> {ct}")
    print(f"  decrypt -> {vigenere_decrypt(ct, 'LEMON')}")

    print("\n=== Rail Fence ===")
    ct = rail_fence_encrypt("WE ARE DISCOVERED FLEE AT ONCE", 3)
    print(f"  encrypt -> {ct}")
    print(f"  decrypt -> {rail_fence_decrypt(ct, 3)}")
