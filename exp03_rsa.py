"""Experiment 3: RSA key generation, encryption and decryption.

Pure-Python with small primes for clarity, plus a demo that generates
real-sized primes using sympy/secrets if available.
"""

import math
import secrets


def egcd(a: int, b: int):
    if b == 0:
        return a, 1, 0
    g, x1, y1 = egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def modinv(a: int, m: int) -> int:
    g, x, _ = egcd(a % m, m)
    if g != 1:
        raise ValueError(f"no inverse: gcd({a}, {m}) = {g}")
    return x % m


def is_probable_prime(n: int, k: int = 20) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for _ in range(k):
        a = secrets.randbelow(n - 3) + 2
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def gen_prime(bits: int) -> int:
    while True:
        n = secrets.randbits(bits) | (1 << bits - 1) | 1
        if is_probable_prime(n):
            return n


def rsa_keygen(bits: int = 512):
    p = gen_prime(bits // 2)
    q = gen_prime(bits // 2)
    while q == p:
        q = gen_prime(bits // 2)
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 65537
    if math.gcd(e, phi) != 1:
        raise RuntimeError("regenerate primes")
    d = modinv(e, phi)
    return (n, e), (n, d)


def rsa_encrypt(pub, m: int) -> int:
    n, e = pub
    return pow(m, e, n)


def rsa_decrypt(priv, c: int) -> int:
    n, d = priv
    return pow(c, d, n)


if __name__ == '__main__':
    # Textbook small example.
    p, q = 61, 53
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 17
    d = modinv(e, phi)
    print(f"p={p}, q={q}, n={n}, phi={phi}, e={e}, d={d}")
    m = 65
    c = pow(m, e, n)
    m2 = pow(c, d, n)
    print(f"m={m}  ->  c={c}  ->  m'={m2}  (match: {m == m2})")

    print("\n=== Generating real-size keys (512-bit) ===")
    pub, priv = rsa_keygen(512)
    msg = int.from_bytes(b"hello rsa", 'big')
    c = rsa_encrypt(pub, msg)
    rt = rsa_decrypt(priv, c)
    recovered = rt.to_bytes((rt.bit_length() + 7) // 8, 'big')
    print(f"recovered : {recovered}")
    print(f"roundtrip : {recovered == b'hello rsa'}")
