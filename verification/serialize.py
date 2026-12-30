#!/usr/bin/env python3
"""Serialize compact XOR-quotient certificates and generate doubled constructions."""

import gzip
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CERT_DIR = ROOT / "certificates"


def expand_and_save(d: int, k: int, columns: list[int], labels: list[int], out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    item = {"d": d, "k": k, "columns": columns, "labels": labels}
    (out_dir / f"Q{d}.json").write_text(json.dumps(item) + "\n", encoding="utf-8")
    data = bytes([0])
    for col in columns:
        data += data.translate(bytes(i ^ col for i in range(256)))
    raw = data.translate(bytes(labels) + bytes(256 - len(labels)))
    if d < 15:
        (out_dir / f"Q{d}.txt").write_text(" ".join(map(str, raw)) + "\n", encoding="ascii")
    else:
        (out_dir / f"Q{d}.bin.gz").write_bytes(gzip.compress(raw, mtime=0))


def double_from_base(base_d: int, out_dir: Path = CERT_DIR) -> None:
    obj = json.loads((CERT_DIR / f"Q{base_d}.json").read_text(encoding="utf-8"))
    d, k, cols, labels = obj["d"], obj["k"], obj["columns"], obj["labels"]
    half = len(labels)
    doubled_cols = cols + [v + half for v in cols] + [half]
    doubled_labels = labels + [v + k for v in labels]
    expand_and_save(2 * d + 1, 2 * k, doubled_cols, doubled_labels, out_dir)


if __name__ == "__main__":
    for base_dim in (7, 8, 10, 12):
        double_from_base(base_dim)
        print(f"Generated doubled certificate Q{2 * base_dim + 1} from Q{base_dim}")
