"""Experiment 13: Huffman coding — build tree, encode, decode."""

import heapq
from collections import Counter
from dataclasses import dataclass, field
from typing import Optional


@dataclass(order=True)
class Node:
    freq: int
    seq: int                                  # tie-breaker for heap stability
    symbol: Optional[str] = field(default=None, compare=False)
    left:  'Optional[Node]' = field(default=None, compare=False)
    right: 'Optional[Node]' = field(default=None, compare=False)


def build_tree(text: str) -> Node:
    counts = Counter(text)
    heap = [Node(freq=f, seq=i, symbol=s) for i, (s, f) in enumerate(counts.items())]
    heapq.heapify(heap)
    seq = len(heap)
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        heapq.heappush(heap, Node(freq=a.freq + b.freq, seq=seq, left=a, right=b))
        seq += 1
    return heap[0]


def make_codebook(root: Node) -> dict[str, str]:
    codes: dict[str, str] = {}

    def walk(n: Node, prefix: str):
        if n.symbol is not None:
            codes[n.symbol] = prefix or '0'    # single-symbol edge case
            return
        walk(n.left,  prefix + '0')
        walk(n.right, prefix + '1')

    walk(root, '')
    return codes


def encode(text: str, codes: dict[str, str]) -> str:
    return ''.join(codes[c] for c in text)


def decode(bits: str, root: Node) -> str:
    out, node = [], root
    for b in bits:
        node = node.left if b == '0' else node.right
        if node.symbol is not None:
            out.append(node.symbol)
            node = root
    return ''.join(out)


if __name__ == '__main__':
    text = "this is an example of huffman coding"
    root = build_tree(text)
    codes = make_codebook(root)

    print("Codebook (sorted by code length):")
    for sym, code in sorted(codes.items(), key=lambda x: (len(x[1]), x[1])):
        print(f"  {sym!r:6s} -> {code}")

    encoded = encode(text, codes)
    decoded = decode(encoded, root)

    print(f"\noriginal length      : {len(text) * 8} bits  ({len(text)} chars * 8)")
    print(f"compressed length    : {len(encoded)} bits")
    print(f"compression ratio    : {len(encoded) / (len(text) * 8):.2%}")
    print(f"decoded == original  : {decoded == text}")
    print(f"\nencoded (first 80 bits): {encoded[:80]}...")
