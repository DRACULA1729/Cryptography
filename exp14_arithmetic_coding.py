"""Experiment 14: Arithmetic coding.

Uses fractions.Fraction so the interval arithmetic is exact and you can
display the final interval as a precise rational number.
"""

import math
from collections import Counter
from fractions import Fraction


def cumulative(probs: dict[str, Fraction]) -> dict[str, tuple[Fraction, Fraction]]:
    table, lo = {}, Fraction(0)
    for sym, p in probs.items():
        table[sym] = (lo, lo + p)
        lo += p
    return table


def encode(message: str, probs: dict[str, Fraction]):
    table = cumulative(probs)
    low, high = Fraction(0), Fraction(1)
    for sym in message:
        s_low, s_high = table[sym]
        width = high - low
        high = low + width * s_high
        low = low + width * s_low
    return low, high


def midpoint_binary(low: Fraction, high: Fraction, max_bits: int = 64) -> str:
    """Binary expansion of any number inside [low, high). Stops as soon as
    the prefix uniquely identifies a number in the interval."""
    bits, lo, hi = [], Fraction(0), Fraction(1)
    for _ in range(max_bits):
        mid = (lo + hi) / 2
        if low >= mid:
            bits.append('1')
            lo = mid
        elif high <= mid:
            bits.append('0')
            hi = mid
        else:
            # Both halves overlap [low, high) — append '1' so result lies in [mid, hi)
            # which is fully inside [low, high) once we are this deep.
            if mid < high and mid >= low:
                bits.append('1')
                return ''.join(bits)
            bits.append('0')
            hi = mid
    return ''.join(bits)


def decode(low: Fraction, length: int, probs: dict[str, Fraction]) -> str:
    table = cumulative(probs)
    out, value = [], low
    cur_low, cur_high = Fraction(0), Fraction(1)
    for _ in range(length):
        width = cur_high - cur_low
        scaled = (value - cur_low) / width
        for sym, (s_low, s_high) in table.items():
            if s_low <= scaled < s_high:
                out.append(sym)
                cur_high = cur_low + width * s_high
                cur_low = cur_low + width * s_low
                break
    return ''.join(out)


if __name__ == '__main__':
    # Build probabilities from the message itself.
    message = "BANANA"
    counts = Counter(message)
    total = sum(counts.values())
    probs = {sym: Fraction(c, total) for sym, c in sorted(counts.items())}

    print("Probability table:")
    for s, p in probs.items():
        print(f"  P({s}) = {p}  ({float(p):.4f})")

    low, high = encode(message, probs)
    print(f"\nMessage: {message!r}")
    print(f"Final interval: [{low}, {high})")
    print(f"As floats     : [{float(low):.10f}, {float(high):.10f})")
    print(f"Width         : {float(high - low):.10e}")
    print(f"Entropy bound (-log2 width): {-math.log2(float(high - low)):.4f} bits")

    bits = midpoint_binary(low, high)
    print(f"Binary code   : {bits}  ({len(bits)} bits)")

    decoded = decode(low, len(message), probs)
    print(f"Decoded       : {decoded!r}")
    print(f"Roundtrip ok  : {decoded == message}")

    # Classic worked example: P(X)=0.66, P(Y)=0.34 from the manual.
    print("\n--- Manual example: P(X)=0.66, P(Y)=0.34 ---")
    p2 = {'X': Fraction(66, 100), 'Y': Fraction(34, 100)}
    lo2, hi2 = encode("XYX", p2)
    print(f"Interval for 'XYX': [{float(lo2):.6f}, {float(hi2):.6f})")
