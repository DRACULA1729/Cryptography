"""Experiment 2: DES encryption/decryption.

Uses pycryptodome (Crypto.Cipher.DES) for the production-grade implementation
and verifies against the classic DES test vector.

Install: pip install pycryptodome
"""

from Crypto.Cipher import DES


def des_ecb_encrypt(key: bytes, plaintext: bytes) -> bytes:
    assert len(key) == 8 and len(plaintext) % 8 == 0
    return DES.new(key, DES.MODE_ECB).encrypt(plaintext)


def des_ecb_decrypt(key: bytes, ciphertext: bytes) -> bytes:
    assert len(key) == 8 and len(ciphertext) % 8 == 0
    return DES.new(key, DES.MODE_ECB).decrypt(ciphertext)


if __name__ == '__main__':
    # Classic DES test vector.
    key = bytes.fromhex('133457799BBCDFF1')
    pt = bytes.fromhex('0123456789ABCDEF')
    expected = bytes.fromhex('85E813540F0AB405')

    ct = des_ecb_encrypt(key, pt)
    print(f"key       : {key.hex().upper()}")
    print(f"plaintext : {pt.hex().upper()}")
    print(f"ciphertext: {ct.hex().upper()}")
    print(f"expected  : {expected.hex().upper()}")
    print(f"match     : {ct == expected}")

    rt = des_ecb_decrypt(key, ct)
    print(f"decrypt   : {rt.hex().upper()}")
    print(f"roundtrip : {rt == pt}")

    # Avalanche demo: flip one bit in plaintext.
    pt2 = bytes.fromhex('0123456789ABCDEE')   # last byte F -> E
    ct2 = des_ecb_encrypt(key, pt2)
    diff_bits = bin(int.from_bytes(ct, 'big') ^ int.from_bytes(ct2, 'big')).count('1')
    print(f"\navalanche : flipped 1 plaintext bit -> {diff_bits}/64 ciphertext bits changed")
