# Four New Exact Acyclic Chromatic Numbers (Q_7, Q_8, Q_10, Q_12) and Four Improved Upper Bounds (Q_15, Q_17, Q_21, Q_25) for Hypercubes

Exhaustively verified explicit vertex colorings establishing **four new exact acyclic chromatic numbers** of hypercubes:

- **`a(Q_7) = 5`** (prior upper baseline `8`, gain `-3`)
- **`a(Q_8) = 6`** (prior upper baseline `8`, gain `-2`)
- **`a(Q_10) = 7`** (prior upper baseline `8`, gain `-1`)
- **`a(Q_12) = 8`** (prior upper baseline `9`, gain `-1`)

Each of these four exact colorings attains the forest-counting lower bound `a(Q_d) >= floor(d/2) + 2` due to **Fertin, Godard, and Raspaud (2003)** and provides four new exact confirmations of their 2003 candidate formula `floor(d/2) + 2`.

Applying a deterministic doubling lemma (`a(Q_{2d+1}) <= 2 a(Q_d)`) to the four base witnesses produces **four strictly improved upper bounds**:

- **`a(Q_15) <= 10`** (corrected prior baseline `13`, gain `-3`)
- **`a(Q_17) <= 12`** (corrected prior baseline `15`, gain `-3`; misses Kirtisoglu Conjecture 5.1(i) target `11` by `1`)
- **`a(Q_21) <= 14`** (prior baseline `16`, gain `-2`; misses Kirtisoglu Conjecture 5.1(i) target `13` by `1`)
- **`a(Q_25) <= 16`** (prior baseline `17`, gain `-1`; misses Kirtisoglu Conjecture 5.1(i) target `15` by `1`)

Together with previously published exact values for `d in {3, 4, 5, 6, 14}` (including **`a(Q_5) = 4`** and **`a(Q_6) = 5`** established by Fertin, Godard, and Raspaud 2003, Table 1, p. 5) and the subcube restriction `a(Q_13) <= 9`, these witnesses **newly verify Kirtisoglu's Conjecture 5.1(i)** (`a(Q_d) <= ceil(d/2) + 2`, `arXiv:2612.31272`) for the seven dimensions `d in {7, 8, 9, 10, 11, 12, 15}`, **completing verification for all dimensions `d <= 15`** (`3 <= d <= 15`).

![Acyclic chromatic numbers of hypercubes Q_3 to Q_25](figures/bounds_overview.png)

## Summary of Verified Bounds and Classifications

All values below count vertex colors for the acyclic chromatic number `a(Q_d)` (proper vertex coloring with no bichromatic cycle).

| Cube | Vertices | Edges | Lower Bound `floor(d/2)+2` | Prior Upper Baseline | Verified `k` | Gain | Conj. 5.1(i) `ceil(d/2)+2` | Classification |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `Q_5` | 32 | 80 | 4 | **4** | 4 | 0 | 5 (known) | Independent constructive reproduction of Fertin-Godard-Raspaud (2003, Table 1); **not a new record** |
| **`Q_7`** | 128 | 448 | 5 | 8 | **5** | **-3** | 6 (newly verified) | **New exact value (1 of 4)** |
| **`Q_8`** | 256 | 1,024 | 6 | 8 | **6** | **-2** | 6 (newly verified) | **New exact value (2 of 4)** |
| `Q_9` | 512 | 2,304 | 6 | 8 | 7 | -1 | 7 (newly verified) | **Induced subcube restriction of `Q_10`** (archived quotient witness; not a separate record) |
| **`Q_10`** | 1,024 | 5,120 | 7 | 8 | **7** | **-1** | 7 (newly verified) | **New exact value (3 of 4)** |
| `Q_11` | 2,048 | 11,264 | 7 | 9 | 8 | -1 | 8 (newly verified) | **Induced subcube restriction of `Q_12`** (also doubles 2003 `Q_5 = 4`; not a separate record) |
| **`Q_12`** | 4,096 | 24,576 | 8 | 9 | **8** | **-1** | 8 (newly verified) | **New exact value (4 of 4)** |
| **`Q_15`** | 32,768 | 245,760 | 9 | **13** | **10** | **-3** | 10 (newly verified) | **New improved upper bound (1 of 4)**; doubled from `Q_7` |
| **`Q_17`** | 131,072 | 1,114,112 | 10 | **15** | **12** | **-3** | 11 (**misses by +1**) | **New improved upper bound (2 of 4)**; doubled from `Q_8` |
| **`Q_21`** | 2,097,152 | 22,020,096 | 12 | 16 | **14** | **-2** | 13 (**misses by +1**) | **New improved upper bound (3 of 4)**; doubled from `Q_10` |
| **`Q_25`** | 33,554,432 | 419,430,400 | 14 | 17 | **16** | **-1** | 15 (**misses by +1**) | **New improved upper bound (4 of 4)**; doubled from `Q_12` |

Additional induced subcube corollaries of the four doubled witnesses (not counted as separate records): `a(Q_16) <= 12` (from `Q_17`, vs prior `14`), `a(Q_18), a(Q_19), a(Q_20) <= 14` (from `Q_21`, vs prior `15` for `Q_18` and `16` for `Q_19, Q_20`), and `a(Q_24) <= 16` (from `Q_25`, vs prior `17`).

### Reference Baseline Notes

- **`Q_5` baseline (`4`):** Established by Fertin, Godard, and Raspaud (2003, *Information Processing Letters* 87:51-58, Table 1, p. 5; HAL PDF p. 6: `a(H_d) = 2, 3, 4, 4, 4, 5` for `d = 1..6`). Our `Q_5` certificate is preserved strictly as an independent constructive reproduction.
- **`Q_15` baseline (`13`):** Kokkala and Ostergard (2018) give `chi_2(Q_8) = 13` and `chi_2(Q_7) = 8`. Jamison and Matthews (2008, Theorems 2 and 4) yield `a(Q_7 x Q_8) <= AC(8, 13) <= 13`.
- **`Q_17` baseline (`15`):** Using Lauri's 14-coloring (`chi_2(Q_9) <= 14`, cited in Kokkala and Ostergard 2018) with Kirtisoglu (2026, Theorem 2.4) on `Q_8 x Q_9` gives `14 + 1 = 15` (and likewise `a(Q_18) <= 15` on `Q_9 x Q_9`).
- **Other baselines:** `Q_7..Q_10` from Jamison and Matthews (2008, Table 3); `Q_11, Q_12` from restricting Kirtisoglu (2026, Corollary 3.2, `a(Q_14) = 9`); `Q_21` from Jamison and Matthews (2008, Theorem 6) and restricting Kirtisoglu (2026, Corollary 3.3, `chi_s(Q_23) <= 16`); `Q_25` from restricting `a(Q_30) = 17`.

## Structural Audit of `Q_12` and Pairwise Forest Saturation

![Q_12 induced forest edge matrix and pairwise saturation across the four new exact witnesses](figures/q12_forest_matrix.png)

## Live Prior-Art Check

Immediately prior to publication, the public Proof Index tracker for Kirtisoglu Conjecture 5.1(i) (Question Q133) was checked live:

- **Checked UTC timestamp:** `2026-12-30T05:52:14Z`
- **Source URL:** `https://raw.githubusercontent.com/Matthew-Eucaristo/math-problems/main/docs/explore/q133.html`
- **Recorded status:** `Open here` ("No complete answer is recorded here.")
- **Latest `Matthew-Eucaristo/math-problems` commit observed:** `2a45230359c7` (`2026-12-29T23:34:38Z`, "Publish 447 reading prompts separately from the index and update Q363")

## Quick Independent Verification

Requires Python 3 (standard library only), `gzip`, and a C++20 compiler (`clang++` or `g++`). Every single vertex and edge up to `Q_25` (`33,554,432` vertices, `419,430,400` edges) is verified directly on the full hypercube without trusting any lifting or quotient proof, followed by hostile negative controls:

```sh
./verification/run_verification.sh
```

Verify file integrity against the manifest:

```sh
shasum -a 256 -c SHA256SUMS
```

## Repository Structure

- [paper/MANUSCRIPT.md](paper/MANUSCRIPT.md): Complete technical manuscript with proofs of the lower bound, quotient lifting, doubling lemma, baseline derivations, and verification methodology.
- [certificates/](certificates/): Compact XOR-quotient JSON certificates (`Q{d}.json`) and explicit full-cube colorings (`Q{d}.txt` for `d <= 12`, `Q{d}.bin.gz` for `d >= 15`) for all 11 hypercubes (`Q_5` through `Q_25`).
- [data/records.csv](data/records.csv): Machine-readable summary of bounds, corrected baselines, gains, and Conjecture 5.1(i) status.
- [data/dead_end_ledger.csv](data/dead_end_ledger.csv): Full 55-row computational search ledger (including failed searches and controls) with corrected reference baselines.
- [data/pairs.csv](data/pairs.csv): Pairwise induced forest edge and component counts for `Q_5` through `Q_12`.
- [data/sources.md](data/sources.md): Detailed bibliography, baseline derivations, and prior-art provenance.
- [verification/](verification/): Standalone C++20 direct full-graph DSU verifier (`verify_full.cpp`), Python quotient/expansion checker (`verify_quotient.py`), Python bit-tuple leaf-stripping checker (`verify_small.py`), hostile negative control suite (`negative_controls.py`), quotient search solvers (`search.cpp`, `tabu.cpp`), serializer (`serialize.py`), and `run_verification.sh`.
- [figures/](figures/): Publication PNG figures and reproducible generator script (`generate_figures.py`).
- [SHA256SUMS](SHA256SUMS): SHA-256 integrity manifest for all repository files.

## Citation and License

Licensed under the [MIT License](LICENSE). Author: Wayde Lyle (ORCID: [0009-0002-3379-4540](https://orcid.org/0009-0002-3379-4540)).
