"""Experiment 16: Chinese Remainder Theorem.

Solves x ≡ a_i (mod n_i) for pairwise-coprime n_i.
"""

from functools import reduce
from math import gcd


def egcd(a: int, b: int):
    if b == 0:
        return a, 1, 0
    g, x1, y1 = egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def modinv(a: int, m: int) -> int:
    g, x, _ = egcd(a % m, m)
    if g != 1:
        raise ValueError(f"{a} has no inverse mod {m}")
    return x % m


def crt(remainders: list[int], moduli: list[int]) -> int:
    # Verify pairwise coprimality.
    for i in range(len(moduli)):
        for j in range(i + 1, len(moduli)):
            if gcd(moduli[i], moduli[j]) != 1:
                raise ValueError(f"moduli {moduli[i]} and {moduli[j]} are not coprime")
    N = reduce(lambda a, b: a * b, moduli)
    x = 0
    for a, n in zip(remainders, moduli):
        Ni = N // n
        Mi = modinv(Ni, n)
        x = (x + a * Ni * Mi) % N
    return x


if __name__ == '__main__':
    # Classic Sun Tzu example.
    rs = [2, 3, 2]
    ns = [3, 5, 7]
    x = crt(rs, ns)
    N = ns[0] * ns[1] * ns[2]
    print(f"Solving x ≡ 2 (mod 3), x ≡ 3 (mod 5), x ≡ 2 (mod 7)")
    print(f"  x = {x}  (mod {N})")
    for r, n in zip(rs, ns):
        print(f"  check: {x} mod {n} = {x % n}  (expected {r})")

    # Larger example.
    rs2 = [1, 4, 6, 11]
    ns2 = [5, 7, 11, 13]
    x2 = crt(rs2, ns2)
    print(f"\nSolving x ≡ 1 (mod 5), 4 (mod 7), 6 (mod 11), 11 (mod 13)")
    print(f"  x = {x2}  (mod {5 * 7 * 11 * 13})")
    for r, n in zip(rs2, ns2):
        assert x2 % n == r
    print("  all congruences verified.")
