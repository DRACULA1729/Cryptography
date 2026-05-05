"""Experiment 6: SHA-1 / SHA-256 / SHA-512 hashing demo."""

import hashlib


def digests(data: bytes):
    return {
        'md5':     hashlib.md5(data).hexdigest(),
        'sha1':    hashlib.sha1(data).hexdigest(),
        'sha256':  hashlib.sha256(data).hexdigest(),
        'sha512':  hashlib.sha512(data).hexdigest(),
    }


if __name__ == '__main__':
    for sample in [b"Hello", b"hello", b"The quick brown fox jumps over the lazy dog"]:
        print(f"\ninput: {sample!r}")
        for algo, h in digests(sample).items():
            print(f"  {algo:7s} ({len(h)*4:>3} bits): {h}")

    # Avalanche: SHA-256 of two near-identical inputs.
    a = hashlib.sha256(b"Hello").digest()
    b = hashlib.sha256(b"Hella").digest()
    diff = sum(bin(x ^ y).count('1') for x, y in zip(a, b))
    print(f"\nsha256 bit difference Hello vs Hella: {diff}/256")
