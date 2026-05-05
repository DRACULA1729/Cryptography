"""Experiment 5: MD5 hashing — properties demo."""

import hashlib


def md5_hex(data: bytes) -> str:
    return hashlib.md5(data).hexdigest()


if __name__ == '__main__':
    samples = [b"", b"Hello", b"hello", b"Hello!", b"Hella",
               b"The quick brown fox jumps over the lazy dog",
               b"The quick brown fox jumps over the lazy dog."]
    for s in samples:
        print(f"  md5({s!r:60s}) = {md5_hex(s)}")

    # Avalanche measurement: count bit differences for a 1-char change.
    a = md5_hex(b"Hello")
    b = md5_hex(b"Hella")
    diff = bin(int(a, 16) ^ int(b, 16)).count('1')
    print(f"\nbit difference between md5('Hello') and md5('Hella'): {diff}/128")

    # Determinism: hashing the same input twice yields the same digest.
    print(f"determinism: {md5_hex(b'same') == md5_hex(b'same')}")
