#!/usr/bin/env python3
"""Verify compact XOR-quotient certificates and confirm 100% match to explicit expansions."""

import gzip
import json
import sys
from functools import reduce
from operator import xor
from pathlib import Path


def require(condition: bool, reason: str) -> None:
    if not condition:
        raise ValueError(reason)


def verify_certificate(json_path: Path) -> None:
    obj = json.loads(json_path.read_text(encoding="utf-8"))
    d, k, cols, labels = (obj[key] for key in ("d", "k", "columns", "labels"))
    n = len(labels)

    require(json_path.stem == f"Q{d}" and 1 <= d <= 25 and 2 <= k <= 16, "header")
    require(all(type(val) is int for val in cols + labels + [k, d]), "noninteger")
    require(
        n in (32, 64, 128)
        and len(cols) == len(set(cols)) == d
        and min(cols) > 0
        and max(cols) < n,
        "generators",
    )
    require(set(labels) == set(range(k)), "palette")

    links: dict[tuple[int, int], tuple[int, int]] = {}

    def find_root(node: tuple[int, int]) -> tuple[int, int]:
        while node in links:
            node = links[node]
        return node

    total_edges = 0
    for i, color_a in enumerate(labels):
        for col in cols:
            j = i ^ col
            if i < j:
                color_b = labels[j]
                require(color_a != color_b, "improper")
                rx = find_root((i, color_b))
                ry = find_root((j, color_a))
                require(rx != ry, "cycle")
                links[rx] = ry
                total_edges += 1

    require(2 * total_edges == d * n, "edge count")

    if d < 15:
        explicit = bytes(map(int, json_path.with_suffix(".txt").read_text(encoding="ascii").split()))
    else:
        explicit = gzip.decompress(json_path.with_suffix(".bin.gz").read_bytes())

    require(len(explicit) == (1 << d), "length")

    def block_table(chunk: list[int]) -> list[int]:
        return [
            reduce(xor, (v for bit, v in enumerate(chunk) if (idx >> bit) & 1), 0)
            for idx in range(1 << len(chunk))
        ]

    lo, mid, hi, top = [block_table(cols[s : s + 8]) for s in (0, 8, 16, 24)]
    expected_blocks = {h: bytes(labels[h ^ v] for v in lo) for h in range(n)}
    offset = 0
    for u in top:
        for v in hi:
            for w in mid:
                require(
                    explicit[offset : offset + len(lo)] == expected_blocks[u ^ v ^ w],
                    "corrupt expansion",
                )
                offset += len(lo)
    require(offset == len(explicit), "indexing")
    print(
        f"PASS quotient Q{d} k={k} quotient_V={n} quotient_E={total_edges} "
        f"cycles=0 explicit_bytes={len(explicit)}"
    )


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Usage: verify_quotient.py <certificates/Q*.json> [...]", file=sys.stderr)
        return 2
    for name in argv[1:]:
        verify_certificate(Path(name))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
