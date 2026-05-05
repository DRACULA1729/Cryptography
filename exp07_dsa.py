"""Experiment 7: DSA / DSS digital signatures.

Uses the `cryptography` package (Hazmat layer) for production-quality DSA.

Install: pip install cryptography
"""

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import dsa
from cryptography.exceptions import InvalidSignature


def generate_keypair(key_size: int = 2048):
    private_key = dsa.generate_private_key(key_size=key_size)
    return private_key, private_key.public_key()


def sign(private_key, message: bytes) -> bytes:
    return private_key.sign(message, hashes.SHA256())


def verify(public_key, signature: bytes, message: bytes) -> bool:
    try:
        public_key.verify(signature, message, hashes.SHA256())
        return True
    except InvalidSignature:
        return False


if __name__ == '__main__':
    priv, pub = generate_keypair()
    nums = priv.private_numbers()
    pn = nums.public_numbers
    print(f"DSA parameters: p bits = {pn.parameter_numbers.p.bit_length()}, "
          f"q bits = {pn.parameter_numbers.q.bit_length()}")

    msg = b"This is the message that I want to sign with DSS."
    sig = sign(priv, msg)
    print(f"\nmessage   : {msg}")
    print(f"signature : {sig.hex()[:60]}... ({len(sig)} bytes, DER-encoded)")
    print(f"verify ok : {verify(pub, sig, msg)}")

    tampered = b"This is the message that I want to sign with dss."
    print(f"verify (tampered message): {verify(pub, sig, tampered)}")
