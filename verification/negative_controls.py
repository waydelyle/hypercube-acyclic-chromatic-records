#!/usr/bin/env python3
"""Hostile negative control suite for both Python and C++20 full-graph verifiers."""

import json
import subprocess
import sys
import tempfile
from collections import deque
from pathlib import Path

from verify_quotient import verify_certificate
from verify_small import check_coloring

ROOT = Path(__file__).resolve().parent.parent
CERT_DIR = ROOT / "certificates"
VER_DIR = ROOT / "verification"


def expect_small_reject(mode: str, d: int, k: int, path: Path, expected_substr: str) -> None:
    try:
        check_coloring(mode, d, k, str(path))
    except ValueError as exc:
        if expected_substr not in str(exc):
            raise AssertionError(f"Expected '{expected_substr}' in error, got: {exc}") from exc
        print(f"EXPECTED REJECT (small {mode} Q{d}): {exc}")
        return
    raise AssertionError(f"Invalid coloring was wrongly accepted: {mode} Q{d} {path}")


def expect_cpp_reject(binary: Path, d: int, k: int, data: bytes, expected_rc: int, label: str) -> None:
    res = subprocess.run(
        [str(binary), str(d), str(k)],
        input=data,
        capture_output=True,
        check=False,
    )
    if res.returncode != expected_rc:
        raise AssertionError(
            f"{label}: expected rc={expected_rc}, got rc={res.returncode}, "
            f"stdout={res.stdout.decode()}, stderr={res.stderr.decode()}"
        )
    msg = res.stderr.decode().strip()
    print(f"EXPECTED REJECT (C++20 {label}, rc={res.returncode}): {msg}")


def load_txt_bytes(d: int) -> bytearray:
    vals = [int(tok) for tok in (CERT_DIR / f"Q{d}.txt").read_text(encoding="ascii").split()]
    return bytearray(vals)


def find_proper_single_site_mutation(d: int, k: int, cols: bytearray) -> tuple[int, int, int] | None:
    n = 1 << d
    for v in range(n):
        used = {cols[v]} | {cols[v ^ (1 << bit)] for bit in range(d)}
        free = sorted(set(range(k)) - used)
        if free:
            return (v, cols[v], free[0])
    return None


def kempe_swap_component(d: int, cols: bytearray, c1: int, c2: int) -> bytearray:
    """Swap colors (c1 <-> c2) on one connected component of G[V_c1 U V_c2], preserving properness."""
    n = 1 << d
    start = next(v for v in range(n) if cols[v] in (c1, c2))
    comp = {start}
    q = deque([start])
    while q:
        u = q.popleft()
        for bit in range(d):
            w = u ^ (1 << bit)
            if w not in comp and cols[w] in (c1, c2):
                comp.add(w)
                q.append(w)
    mutated = bytearray(cols)
    for u in comp:
        mutated[u] = c2 if mutated[u] == c1 else c1
    return mutated


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: negative_controls.py <path_to_compiled_verify_full>", file=sys.stderr)
        return 2
    verify_full_bin = Path(argv[1])

    # 1. Positive and negative star controls on Q6
    check_coloring("star", 6, 6, str(VER_DIR / "control_Q6_star.txt"))
    check_coloring("acyclic", 6, 6, str(VER_DIR / "corrupt_Q6_star.txt"))
    expect_small_reject("star", 6, 6, VER_DIR / "corrupt_Q6_star.txt", "alternating P4")

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)

        # 2. Synthetic Q2 structural corruptions
        bad_file = tmp / "bad.txt"
        for text, expected in [
            ("0 1 1", "wrong length"),
            ("0 1 1 2", "palette"),
            ("0 0 1 1", "monochromatic"),
            ("0 1 1 0", "cycle"),
        ]:
            bad_file.write_text(text + "\n", encoding="ascii")
            expect_small_reject("acyclic", 2, 2, bad_file, expected)

        # C++20 synthetic rejections
        expect_cpp_reject(verify_full_bin, 2, 2, bytes([0, 1, 1]), 3, "Q2 truncated input")
        expect_cpp_reject(verify_full_bin, 2, 2, bytes([0, 1, 1, 2]), 4, "Q2 out-of-range color")
        expect_cpp_reject(verify_full_bin, 2, 2, bytes([0, 0, 1, 1]), 6, "Q2 monochromatic edge")
        expect_cpp_reject(verify_full_bin, 2, 2, bytes([0, 1, 1, 0]), 7, "Q2 bichromatic 4-cycle")

        # 3. Hostile single-vertex monochromatic edge injections on Q5, Q7, Q8, Q12
        for d, k in [(5, 4), (7, 5), (8, 6), (12, 8)]:
            mut = load_txt_bytes(d)
            mut[0] = mut[1]  # Force monochromatic edge (0, 1)
            expect_cpp_reject(verify_full_bin, d, k, bytes(mut), 6, f"Q{d} mono edge (0,1)")

        # 4. Hostile proper bichromatic cycle injections (mono_edges == 0) on Q5, Q7, Q8, Q12
        for d, k in [(5, 4), (7, 5), (8, 6), (12, 8)]:
            base = load_txt_bytes(d)
            single = find_proper_single_site_mutation(d, k, base)
            if single is not None:
                v, old_c, new_c = single
                mut = bytearray(base)
                mut[v] = new_c
                label = f"Q{d} proper 1-site recolor v={v} ({old_c}->{new_c})"
            else:
                # Vertex color-saturated (e.g., Q5 and Q12): apply single-component Kempe swap (0 <-> 1)
                mut = kempe_swap_component(d, base, 0, 1)
                label = f"Q{d} proper single-component Kempe swap (0<->1)"
            mut_txt = tmp / f"Q{d}_cycle.txt"
            mut_txt.write_text(" ".join(map(str, mut)) + "\n", encoding="ascii")
            expect_small_reject("acyclic", d, k, mut_txt, "bichromatic cycle")
            expect_cpp_reject(verify_full_bin, d, k, bytes(mut), 7, label)

        # 5. Quotient verifier hostile controls (duplicate column and corrupted expansion byte)
        q7_obj = json.loads((CERT_DIR / "Q7.json").read_text(encoding="utf-8"))
        dup_json = tmp / "Q7.json"
        dup_obj = dict(q7_obj, columns=[1, 1, 4, 8, 16, 32, 12])
        dup_json.write_text(json.dumps(dup_obj) + "\n", encoding="utf-8")
        (tmp / "Q7.txt").write_text((CERT_DIR / "Q7.txt").read_text(encoding="ascii"), encoding="ascii")
        try:
            verify_certificate(dup_json)
            raise AssertionError("Duplicate column certificate was wrongly accepted")
        except ValueError as exc:
            print(f"EXPECTED REJECT (quotient duplicate column): {exc}")

        # Valid JSON with corrupted expansion byte
        dup_json.write_text(json.dumps(q7_obj) + "\n", encoding="utf-8")
        corrupt_vals = load_txt_bytes(7)
        corrupt_vals[0] = (corrupt_vals[0] + 1) % 5
        (tmp / "Q7.txt").write_text(" ".join(map(str, corrupt_vals)) + "\n", encoding="ascii")
        try:
            verify_certificate(dup_json)
            raise AssertionError("Corrupt expansion was wrongly accepted")
        except ValueError as exc:
            print(f"EXPECTED REJECT (quotient corrupt expansion): {exc}")

    print("ALL HOSTILE NEGATIVE CONTROLS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
