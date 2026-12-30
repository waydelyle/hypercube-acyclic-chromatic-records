#!/usr/bin/env python3
"""Independent explicit Boolean-cube verifier using leaf-stripping and P4 enumeration.

Usage: python3 verify_small.py <acyclic|star> <d> <k> <coloring_file>
"""

import itertools as it
import sys
from collections import Counter, defaultdict


def check_coloring(mode: str, d: int, k: int, filename: str) -> list[tuple[int, int, int, int]]:
    if mode not in ("star", "acyclic") or not (1 <= d <= 20 and 2 <= k <= (1 << d)):
        raise ValueError("invalid parameters")
    with open(filename, encoding="ascii") as handle:
        labels = handle.read().split()
    if len(labels) != (1 << d) or set(labels) != set(map(str, range(k))):
        raise ValueError("wrong length, noncanonical token or wrong palette")

    verts = list(it.product("01", repeat=d))
    col = dict(zip(verts, map(int, labels)))
    nbr: dict[tuple[str, ...], list[tuple[str, ...]]] = {v: [] for v in verts}
    groups: dict[tuple[int, int], list[tuple[tuple[str, ...], tuple[str, ...]]]] = defaultdict(list)

    for v in verts:
        for i, bit in enumerate(v):
            if bit == "1":
                continue
            w = v[:i] + ("1",) + v[i + 1 :]
            if col[v] == col[w]:
                raise ValueError(f"monochromatic edge {(v, w)}")
            nbr[v].append(w)
            nbr[w].append(v)
            pair = (col[v], col[w]) if col[v] < col[w] else (col[w], col[v])
            groups[pair].append((v, w))

    if not all(len(ns) == d for ns in nbr.values()):
        raise ValueError("degree mismatch")

    paths = 0
    if mode == "star":
        for a in verts:
            for b in nbr[a]:
                for c in nbr[b]:
                    if c == a:
                        continue
                    for e in nbr[c]:
                        if e in (a, b):
                            continue
                        paths += 1
                        if col[a] == col[c] and col[b] == col[e]:
                            raise ValueError(
                                "alternating P4 " + str(["".join(v) for v in (a, b, c, e)])
                            )
        if paths != (1 << d) * d * (d - 1) ** 2:
            raise ValueError("path count mismatch")

    counts = Counter(col.values())
    rows: list[tuple[int, int, int, int]] = []
    for i, j in it.combinations(range(k), 2):
        adj = {v: set() for v in verts if col[v] in (i, j)}
        edge_count = len(groups[(i, j)])
        for a, b in groups[(i, j)]:
            adj[a].add(b)
            adj[b].add(a)
        leaves = [v for v in adj if len(adj[v]) <= 1]
        while leaves:
            v = leaves.pop()
            for u in adj.pop(v):
                adj[u].remove(v)
                if len(adj[u]) == 1:
                    leaves.append(u)
        if adj:
            raise ValueError(f"bichromatic cycle in {i},{j} residual vertices={len(adj)}")
        rows.append((i, j, edge_count, counts[i] + counts[j] - edge_count))

    total_edges = sum(row[2] for row in rows)
    if total_edges != d * (1 << (d - 1)):
        raise ValueError("edge count mismatch")

    star_suffix = f" directed_P4={paths} alternating=0" if mode == "star" else ""
    print(
        f"PASS {mode} Q{d} k={k} V={len(verts)} E={total_edges} "
        f"pairs={len(rows)} cyclic=0{star_suffix} "
        f"sizes={[counts[i] for i in range(k)]}"
    )
    return rows


if __name__ == "__main__":
    try:
        _, mode_arg, d_arg, k_arg, path_arg = sys.argv
        check_coloring(mode_arg, int(d_arg), int(k_arg), path_arg)
    except (OSError, ValueError) as exc:
        sys.exit(f"REJECT {exc}")
