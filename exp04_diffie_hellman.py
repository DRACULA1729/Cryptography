"""Experiment 4: Diffie-Hellman key exchange.

Demonstrates the protocol with small textbook parameters and a
larger 2048-bit MODP group from RFC 3526.
"""

import secrets


def dh_party_secret(p: int, g: int, bits: int = 256) -> tuple[int, int]:
    """Pick a private exponent and return (private, public)."""
    private = secrets.randbits(bits) % (p - 2) + 2
    public = pow(g, private, p)
    return private, public


def dh_shared(other_public: int, my_private: int, p: int) -> int:
    return pow(other_public, my_private, p)


# RFC 3526 - 2048-bit MODP group (prime p, generator g=2)
RFC3526_2048_HEX = """
FFFFFFFF FFFFFFFF C90FDAA2 2168C234 C4C6628B 80DC1CD1
29024E08 8A67CC74 020BBEA6 3B139B22 514A0879 8E3404DD
EF9519B3 CD3A431B 302B0A6D F25F1437 4FE1356D 6D51C245
E485B576 625E7EC6 F44C42E9 A637ED6B 0BFF5CB6 F406B7ED
EE386BFB 5A899FA5 AE9F2411 7C4B1FE6 49286651 ECE45B3D
C2007CB8 A163BF05 98DA4836 1C55D39A 69163FA8 FD24CF5F
83655D23 DCA3AD96 1C62F356 208552BB 9ED52907 7096966D
670C354E 4ABC9804 F1746C08 CA18217C 32905E46 2E36CE3B
E39E772C 180E8603 9B2783A2 EC07A28F B5C55DF0 6F4C52C9
DE2BCBF6 95581718 3995497C EA956AE5 15D22618 98FA0510
15728E5A 8AACAA68 FFFFFFFF FFFFFFFF
"""
RFC3526_2048_P = int(RFC3526_2048_HEX.replace(' ', '').replace('\n', ''), 16)
RFC3526_2048_G = 2


if __name__ == '__main__':
    print("=== Toy parameters (p=23, g=5) ===")
    p, g = 23, 5
    a, A = 6, pow(g, 6, p)
    b, B = 15, pow(g, 15, p)
    s_alice = pow(B, a, p)
    s_bob = pow(A, b, p)
    print(f"  Alice: a={a}, A=g^a mod p = {A}")
    print(f"  Bob  : b={b}, B=g^b mod p = {B}")
    print(f"  Shared (Alice): {s_alice}")
    print(f"  Shared (Bob)  : {s_bob}")
    print(f"  Match         : {s_alice == s_bob}")

    print("\n=== RFC 3526 2048-bit group ===")
    a_priv, A_pub = dh_party_secret(RFC3526_2048_P, RFC3526_2048_G)
    b_priv, B_pub = dh_party_secret(RFC3526_2048_P, RFC3526_2048_G)
    s_a = dh_shared(B_pub, a_priv, RFC3526_2048_P)
    s_b = dh_shared(A_pub, b_priv, RFC3526_2048_P)
    print(f"  Public A (first 16 hex): {hex(A_pub)[:18]}...")
    print(f"  Public B (first 16 hex): {hex(B_pub)[:18]}...")
    print(f"  Shared match           : {s_a == s_b}")
    print(f"  Shared bit length      : {s_a.bit_length()}")
