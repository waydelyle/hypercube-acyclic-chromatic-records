# Four New Exact Acyclic Chromatic Numbers (Q_7, Q_8, Q_10, Q_12) and Four Improved Upper Bounds (Q_15, Q_17, Q_21, Q_25) for Hypercubes

**Author:** Wayde Lyle (Independent, Isle of Man; ORCID: `0009-0002-3379-4540`)
**Date:** 30 December 2026

## Abstract

We determine **four new exact acyclic vertex chromatic numbers** of hypercubes: `a(Q_7) = 5`, `a(Q_8) = 6`, `a(Q_10) = 7`, and `a(Q_12) = 8`. Each explicit vertex coloring is constructed on a linear binary XOR quotient of `Q_d`, expanded to the full hypercube, and exhaustively verified by independent direct edge and disjoint-set forest checks to have zero monochromatic edges and zero bichromatic cycles. Each of the four exact values matches the forest-counting lower bound `a(Q_d) >= floor(d/2) + 2` due to Fertin, Godard, and Raspaud (2003), providing four new exact confirmations of their 2003 candidate formula `floor(d/2) + 2`.

By proving and applying a doubling inequality `a(Q_{2d+1}) <= 2 a(Q_d)` to these four base witnesses, we further establish **four strictly improved upper bounds**: `a(Q_15) <= 10` (improving the corrected prior baseline `13`), `a(Q_17) <= 12` (improving the corrected prior baseline `15`), `a(Q_21) <= 14` (improving `16`), and `a(Q_25) <= 16` (improving `17`). All four doubled colorings, up to `Q_25` (`33,554,432` vertices and `419,430,400` edges), are verified directly on the full hypercube graph in C++20.

Combined with previously published results for `d in {3, 4, 5, 6, 13, 14}` (specifically `a(Q_5) = 4` and `a(Q_6) = 5` from Fertin, Godard, and Raspaud 2003, Table 1, and `a(Q_14) = 9` from Kirtisoglu 2026, Corollary 3.2), our constructions newly verify **Kirtisoglu's Conjecture 5.1(i)** (`a(Q_d) <= ceil(d/2) + 2`, `arXiv:2612.31272`) for the seven dimensions `d in {7, 8, 9, 10, 11, 12, 15}`, completing verification for **all dimensions `d <= 15`** (`3 <= d <= 15`). We explicitly note that `Q_17 <= 12`, `Q_21 <= 14`, and `Q_25 <= 16` each miss Kirtisoglu's conjectured bound `ceil(d/2) + 2` by `1` while strictly improving the sharpest prior published upper bounds. An independent constructive witness for `a(Q_5) = 4` is archived as a reproduction of the 2003 result (not a new record), and `a(Q_9) <= 7` and `a(Q_11) <= 8` are classified strictly as induced subcube restrictions of `Q_10` and `Q_12` rather than independent record constructions.

---

## 1. Definitions and Literature Context

Let `Q_d` denote the `d`-dimensional hypercube on vertex set `{0, 1}^d`, with an undirected edge between two binary strings whenever they differ in exactly one coordinate. A **proper acyclic vertex coloring** of `Q_d` with `k` colors is a map `c: {0, 1}^d -> {0, ..., k - 1}` such that:

1. No edge is monochromatic (`c(u) != c(v)` for every edge `{u, v}`); and
2. For every unordered pair of distinct colors `{i, j}`, the subgraph induced by `V_i U V_j` is acyclic (a forest, possibly with isolated vertices).

The **acyclic chromatic number** `a(Q_d)` (also written `chi_a(Q_d)`) is the minimum `k` admitting such a coloring. This vertex parameter satisfies `a(Q_d) <= chi_s(Q_d) <= chi_2(Q_d)`, where `chi_s` is the star chromatic number (forbidding bichromatic paths of length 3, `P_4`) and `chi_2` is the chromatic number of the graph square `Q_d^2` (distance-2 coloring).

### 1.1 Credit for Lower Bound, Exact Small Values, and Conjectures

- **Fertin, Godard, and Raspaud (2003)** (*Information Processing Letters* 87:51-58, <https://hal.science/hal-00307787v1/document>):
  - Prove the forest-counting lower bound `a(Q_d) >= floor(d/2) + 2` (Proposition 1 and Theorem 4).
  - Determine by exhaustive computer search the exact values `a(Q_d) = 2, 3, 4, 4, 4, 5` for `d = 1, 2, 3, 4, 5, 6` (Table 1, p. 5; HAL PDF p. 6). In particular, **`a(Q_5) = 4`** and **`a(Q_6) = 5`** date to 2003.
  - Pose the open question of determining `a(Q_d)` in general and suggest `floor(d/2) + 2` as a strong candidate (Conclusion).
- **Jamison and Matthews (2008)** (*Graphs and Combinatorics* 24:349-360):
  - Publish Table 3 listing exact values and intervals for `d <= 14`: `a(Q_7) in [5, 8]`, `a(Q_8), a(Q_9) in [6, 8]`, `a(Q_10) in [7, 8]`, `a(Q_11) in [7, 11]`, `a(Q_12), a(Q_13) in [8, 11]`, `a(Q_14) in [9, 11]`, together with `a(Q_30) = 17` (Table 2), `a(Q_d) <= 16` for `16 <= d <= 22` (Theorem 6), and Cartesian product bounds `a(G x H) <= AC(chi_2(G), chi_2(H))` (Theorems 2 and 4). (Table 3 omits `d = 5`.)
- **Kokkala and Ostergard (2018)** (*Mathematics of Computation* 87:2551-2561):
  - Prove `chi_2(Q_8) = 13` (alongside `chi_2(Q_7) = 8`) and cite Lauri's 14-coloring giving `chi_2(Q_9) <= 14`.
- **Kirtisoglu (2026)** (`arXiv:2612.31272v1`, 18 December 2026):
  - Proves `a(Q_d) = d/2 + 2` for `d = 2^(r+1) - 2` (Corollary 3.2, giving `a(Q_6) = 5`, `a(Q_14) = 9`, `a(Q_30) = 17`), proves product bound Theorem 2.4 (`chi_s(G x H) <= max(chi_2(G), chi_2(H)) + 1`), obtains `chi_s(Q_8), chi_s(Q_9) <= 8` and `chi_s(Q_23) <= 16` (Corollary 3.3), credits the candidate `floor(d/2) + 2` to Fertin, Godard, and Raspaud (2003), and states **Conjecture 5.1(i)**: `a(Q_d) <= ceil(d/2) + 2` for every `d >= 3`.

---

## 2. Main Results and Corrected Baselines

### 2.1 Derivation of Sharpest Prior Upper Baselines

To ensure fair comparison against the sharpest reproducible published bounds:

1. **`Q_5` (prior baseline `4`):** Known exact since Fertin, Godard, and Raspaud (2003, Table 1, p. 5). Our `Q_5` 4-coloring is strictly an independent constructive reproduction and is excluded from the new record count.
2. **`Q_15` (prior baseline `13`):** Combining `chi_2(Q_7) = 8` and `chi_2(Q_8) = 13` (Kokkala and Ostergard 2018) with Jamison and Matthews (2008) Theorem 4 gives `a(Q_15) = a(Q_7 x Q_8) <= AC(8, 13)`. By Jamison and Matthews Theorem 2 with `N = 13` and `alpha(13) = 12 >= 8`, we have `AC(8, 13) <= 13`. Our witness `a(Q_15) <= 10` improves this corrected baseline by `3`.
3. **`Q_17` (prior baseline `15`) and `Q_18` (prior baseline `15`):** Using `chi_2(Q_8) = 13` and Lauri's `chi_2(Q_9) <= 14` (cited in Kokkala and Ostergard 2018) in Kirtisoglu (2026) Theorem 2.4 yields `a(Q_17) = a(Q_8 x Q_9) <= 14 + 1 = 15` and `a(Q_18) = a(Q_9 x Q_9) <= 14 + 1 = 15`. Our witness `a(Q_17) <= 12` improves the corrected `Q_17` baseline by `3` (and restricting `Q_21 <= 14` gives `a(Q_18) <= 14`, improving `15` by `1`).
4. **`Q_7, Q_8, Q_9, Q_10` (prior baseline `8`):** Jamison and Matthews (2008, Table 3).
5. **`Q_11, Q_12` (prior baseline `9`):** Subcube restriction of `a(Q_14) = 9` (Kirtisoglu 2026, Corollary 3.2).
6. **`Q_21` (prior baseline `16`):** Jamison and Matthews (2008, Theorem 6) and restriction of `chi_s(Q_23) <= 16` (Kirtisoglu 2026, Corollary 3.3).
7. **`Q_25` (prior baseline `17`):** Subcube restriction of `a(Q_30) = 17` (Jamison and Matthews 2008, Table 2; Kirtisoglu 2026, Corollary 3.2).

### 2.2 Complete Results Table

| Cube | Vertices `2^d` | Edges `d * 2^(d-1)` | Lower Bound `floor(d/2)+2` | Prior Upper | Verified `k` | Gain | Conj. 5.1(i) Target | Classification |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `Q_5` | 32 | 80 | 4 | 4 | 4 | 0 | 5 | Reproduction of FGR (2003) Table 1 (not new) |
| `Q_7` | 128 | 448 | 5 | 8 | **5** | -3 | 6 | **New exact value (1 of 4)** |
| `Q_8` | 256 | 1,024 | 6 | 8 | **6** | -2 | 6 | **New exact value (2 of 4)** |
| `Q_9` | 512 | 2,304 | 6 | 8 | 7 | -1 | 7 | Induced subcube restriction of `Q_10` (not separate record) |
| `Q_10` | 1,024 | 5,120 | 7 | 8 | **7** | -1 | 7 | **New exact value (3 of 4)** |
| `Q_11` | 2,048 | 11,264 | 7 | 9 | 8 | -1 | 8 | Induced subcube restriction of `Q_12` (not separate record) |
| `Q_12` | 4,096 | 24,576 | 8 | 9 | **8** | -1 | 8 | **New exact value (4 of 4)** |
| `Q_15` | 32,768 | 245,760 | 9 | 13 | **10** | -3 | 10 | **New upper bound (1 of 4)**; doubled from `Q_7` |
| `Q_17` | 131,072 | 1,114,112 | 10 | 15 | **12** | -3 | 11 | **New upper bound (2 of 4)**; doubled from `Q_8`; misses Conj. 5.1(i) by `+1` |
| `Q_21` | 2,097,152 | 22,020,096 | 12 | 16 | **14** | -2 | 13 | **New upper bound (3 of 4)**; doubled from `Q_10`; misses Conj. 5.1(i) by `+1` |
| `Q_25` | 33,554,432 | 419,430,400 | 14 | 17 | **16** | -1 | 15 | **New upper bound (4 of 4)**; doubled from `Q_12`; misses Conj. 5.1(i) by `+1` |

### 2.3 Exact Verification Scope of Kirtisoglu Conjecture 5.1(i)

Conjecture 5.1(i) of Kirtisoglu (`arXiv:2612.31272`, p. 9) asserts `a(Q_d) <= ceil(d/2) + 2` for all `d >= 3`.

- **Previously known cases in `d <= 15`:** `d in {3, 4, 5, 6, 13, 14}` (using `a(Q_3) = a(Q_4) = a(Q_5) = 4`, `a(Q_6) = 5` from Fertin, Godard, and Raspaud 2003, `a(Q_14) = 9` from Kirtisoglu 2026 Corollary 3.2, and `a(Q_13) <= 9` by subcube restriction of `Q_14`).
- **Newly verified cases (7 dimensions):** `d = 7` (`5 <= 6`), `d = 8` (`6 <= 6`), `d = 9` (`7 <= 7`, via restriction of `Q_10`), `d = 10` (`7 <= 7`), `d = 11` (`8 <= 8`, via restriction of `Q_12`), `d = 12` (`8 <= 8`), and `d = 15` (`10 <= 10`, via doubling `Q_7`).
- **Combined verified range:** **All dimensions `3 <= d <= 15`** (every `d <= 15`).
- **Higher dimensions (`d = 17, 21, 25`):** Our doubled witnesses establish `a(Q_17) <= 12`, `a(Q_21) <= 14`, and `a(Q_25) <= 16`. Each strictly improves the best prior upper bound (`15, 16, 17`), but each **misses Conjecture 5.1(i) (`11, 13, 15`) by `1`**. Thus Conjecture 5.1(i) remains open for `d = 16` (`ceil(16/2) + 2 = 10` vs our restriction `<= 12`) and `d >= 17` outside the infinite family `d in {2^(r+1) - 3, 2^(r+1) - 2}`.

### 2.4 Classification of `Q_9` and `Q_11`

Because fixing one coordinate embeds `Q_{d-1}` as an induced subgraph of `Q_d`, any proper acyclic coloring of `Q_d` restricts to one of `Q_{d-1}` with at most the same number of colors (`a(Q_{d-1}) <= a(Q_d)`). Accordingly, `a(Q_9) <= 7` follows directly from our `Q_10` 7-coloring, and `a(Q_11) <= 8` follows directly from our `Q_12` 8-coloring (and also from applying the doubling lemma below to Fertin, Godard, and Raspaud's 2003 `a(Q_5) = 4` bound). Although compact direct quotient witnesses `certificates/Q9.{json,txt}` and `certificates/Q11.{json,txt}` are archived and verified alongside the other certificates, `Q_9 <= 7` and `Q_11 <= 8` are explicitly classified as **induced subcube restrictions** and are not counted as separate record constructions.

---

## 3. Proofs

### 3.1 Forest-Counting Lower Bound (Fertin, Godard, and Raspaud 2003)

**Theorem 1 (Fertin, Godard, and Raspaud 2003, Proposition 1 & Theorem 4).** *For every `d >= 1`, `a(Q_d) >= floor(d/2) + 2`.*

*Proof.* Let `c` be a proper acyclic vertex coloring of `Q_d` with `m` nonempty color classes `V_0, ..., V_{m-1}` of sizes `n_i = |V_i| >= 1` satisfying `sum_{i=0}^{m-1} n_i = 2^d`. Since `d >= 1`, `Q_d` contains an edge, so `m >= 2` and `C(m, 2) = m(m - 1)/2 >= 1`. For each unordered pair `{i, j}` (`0 <= i < j < m`), the induced subgraph `H_{i,j} = Q_d[V_i U V_j]` is a forest on `n_i + n_j >= 2` vertices, so it has at least one connected component and therefore satisfies `|E(H_{i,j})| <= n_i + n_j - 1`. Because `c` is proper, every edge of `Q_d` belongs to a unique `H_{i,j}`. Summing over all `C(m, 2)` pairs gives

```
d * 2^(d-1) = sum_{0 <= i < j < m} |E(H_{i,j})|
            <= sum_{0 <= i < j < m} (n_i + n_j - 1)
            = (m - 1) * 2^d - m(m - 1)/2
            < (m - 1) * 2^d.
```

Dividing by `2^d > 0` yields `m - 1 > d/2`, i.e., `m > d/2 + 1`. Because `m` is an integer, `m >= floor(d/2) + 2`. QED.

Explicit infeasibility checks for `k - 1` colors on the four new exact dimensions:
- `Q_7` (`k - 1 = 4`): `|E(Q_7)| = 448 > 3 * 128 - 6 = 378`, so `a(Q_7) >= 5`.
- `Q_8` (`k - 1 = 5`): `|E(Q_8)| = 1,024 > 4 * 256 - 10 = 1,014`, so `a(Q_8) >= 6`.
- `Q_10` (`k - 1 = 6`): `|E(Q_10)| = 5,120 > 5 * 1,024 - 15 = 5,105`, so `a(Q_10) >= 7`.
- `Q_12` (`k - 1 = 7`): `|E(Q_12)| = 24,576 > 6 * 4,096 - 21 = 24,555`, so `a(Q_12) >= 8`.

Matching our verified witnesses yields `a(Q_7) = 5`, `a(Q_8) = 6`, `a(Q_10) = 7`, and `a(Q_12) = 8`.

### 3.2 Linear Binary XOR Quotient Lifting

Each compact witness in `certificates/Q{d}.json` specifies a rank `r` (with `N = 2^r in {32, 64, 128}`), `d` **distinct nonzero** binary columns `g_0, ..., g_{d-1} in {1, ..., N - 1}`, and a label table `L: {0, ..., N - 1} -> {0, ..., k - 1}`. Define the linear map `phi: {0, 1}^d -> {0, ..., N - 1}` by

```
phi(x_0, ..., x_{d-1}) = XOR_{j : x_j = 1} g_j,
```

and color vertex `x in Q_d` by `c(x) = L(phi(x))`. Because the columns `g_j` are distinct and nonzero, `phi` is a graph covering map from `Q_d` onto the Cayley graph `Gamma = Cay(Z_2^r, {g_0, ..., g_{d-1}})`: at every vertex `x in Q_d`, `phi` maps the `d` incident edges bijectively onto the `d` incident edges of `phi(x)` in `Gamma`. Consequently, any proper acyclic coloring `L` of `Gamma` lifts to a proper acyclic coloring `c = L o phi` of `Q_d` (a simple bichromatic cycle in `Q_d` would project under `phi` to a non-backtracking closed walk in a two-color forest of `Gamma`, which is impossible).

Crucially, our verification suite does **not** rely on this lifting argument: `verification/verify_full.cpp` expands every coloring and directly audits every vertex and edge of `Q_d` itself.

### 3.3 Doubling Lemma (`a(Q_{2d+1}) <= 2 a(Q_d)`)

**Lemma 2.** *For every `d >= 1`, `a(Q_{2d+1}) <= 2 a(Q_d)`.*

*Proof.* Let `f: {0, 1}^d -> {0, ..., k - 1}` be a proper acyclic `k`-coloring of `Q_d`. Write a vertex of `Q_{2d+1}` as `(x, y, z)` with `x, y in {0, 1}^d` and `z in {0, 1}`, and define a `2k`-coloring `F` by

```
F(x, y, z) = ( f(x XOR y), parity(y) XOR z ) in {0, ..., k - 1} x {0, 1},
```

where `parity(y) = sum_i y_i mod 2`.
- **Properness:** Flipping `z` preserves `x XOR y` and flips the second component. Flipping coordinate `i` of `x` or `y` flips coordinate `i` of `x XOR y`, which changes `f(x XOR y)` because `f` is proper.
- **Acyclicity:** Consider any simple bichromatic cycle `C` in `Q_{2d+1}` using two colors `(a, p)` and `(b, q)`:
  - If `a = b`, then `p != q`; the only edges between `(a, 0)` and `(a, 1)` are `z`-flip edges, which form an induced matching and cannot contain a cycle.
  - If `a != b`, then every edge of `C` flips a coordinate of `x` or `y` (never `z`, since `z`-flips preserve the first color). Projecting `C` under `(x, y, z) -> x XOR y` yields a closed walk `W` in the two-color forest `Q_d[f^{-1}(a) U f^{-1}(b)]`. Any closed walk of positive length in a forest must contain an immediate reversal: two consecutive edges of `C` that flip the same coordinate `i` of `x XOR y`. Because `C` is a simple cycle in `Q_{2d+1}`, it cannot traverse the same edge twice, so one of the two consecutive steps must flip `x_i` and the other must flip `y_i`. Over those two steps, `parity(y) XOR z` changes by `1 mod 2`, contradicting the requirement that the vertices two steps apart along an alternating bichromatic cycle have identical color `(a, p)` (or `(b, q)`).

Hence `F` is a proper acyclic `2k`-coloring of `Q_{2d+1}`. QED.

Applying Lemma 2 to our four exact base witnesses `Q_7 (k=5)`, `Q_8 (k=6)`, `Q_10 (k=7)`, and `Q_12 (k=8)` produces the four improved upper-bound certificates `Q_15 (k=10)`, `Q_17 (k=12)`, `Q_21 (k=14)`, and `Q_25 (k=16)`.

---

## 4. Computational Methodology and Exhaustive Verification

### 4.1 Quotient Search and Search Ledger

Base witnesses were discovered using simulated annealing (`verification/search.cpp`) and bitset tabu search (`verification/tabu.cpp`) minimizing improper edges and pairwise cycle rank on `N = 32` or `N = 64` XOR quotients. All 55 search, serialization, and control runs (including all failed heuristic and restricted SAT attempts) are preserved in `data/dead_end_ledger.csv` with corrected reference baselines. Only zero-energy witnesses enter verification.

### 4.2 Independent Multi-Layer Verification

To eliminate single-implementation bias and avoid trusting quotient lifting or solver diagnostics, three independent verification layers are packaged and executed by `./verification/run_verification.sh`:

1. **Quotient & Expansion Checker (`verification/verify_quotient.py`):** Validates distinct nonzero columns, palette completeness, quotient-graph acyclicity via DSU, and 100% byte-by-byte match against each explicit `.txt` or `.bin.gz` full coloring.
2. **Explicit Bit-Tuple Leaf-Stripping Checker (`verification/verify_small.py`):** Builds `Q_d` directly on `{0, 1}^d` for `d <= 12`, verifies properness on every edge, and iteratively peels degree-`<= 1` vertices from every color pair to confirm zero cyclic core.
3. **Standalone C++20 Direct Full-Graph DSU Verifier (`verification/verify_full.cpp`):** Reads raw explicit color bytes for every vertex `v in {0, ..., 2^d - 1}`, checks exact input length and palette coverage, verifies zero monochromatic edges in a dedicated full-edge pass, and verifies zero bichromatic cycles across all `C(k, 2)` pairs via union-find across all 11 hypercubes through `Q_25` (`V = 33,554,432`, `E = 419,430,400`, `120` color pairs).

### 4.3 Hostile Negative Controls (`verification/negative_controls.py`)

Both the Python and C++20 verifiers are tested against hostile corruptions:

- Positive star control on `Q_6` (`k = 6`, all `9,600` directed `P_4` paths verified) and single-site corruption `v = 0: 4 -> 5` (valid acyclic coloring, strictly rejected as star coloring for alternating `P_4`).
- Synthetic `Q_2` corruptions: truncated input, out-of-range color, monochromatic edge, and bichromatic 4-cycle.
- Single-vertex monochromatic edge injections on `Q_5, Q_7, Q_8, Q_12` (all rejected with exit code 6).
- Strict proper (`mono_edges = 0`) bichromatic cycle injections on `Q_7` (`v = 7: 4 -> 1`), `Q_8` (`v = 1: 5 -> 2`), and color-saturated `Q_5` and `Q_12` (via single-component Kempe swaps `(0 <-> 1)` preserving strict properness), all strictly rejected by both Python leaf-stripping and C++20 DSU (exit code 7).
- Quotient certificate corruptions (duplicate generator column and single-byte expansion flip), both rejected by `verify_quotient.py`.

---

## 5. Live Prior-Art Verification

Public catalogs (arXiv, Semantic Scholar, HAL, Zenodo, OEIS, MathWorld, MathOverflow, Mathematics Stack Exchange, and GitHub) were checked for prior occurrences of these bounds (details in `data/sources.md`). Immediately prior to publication, the public Proof Index entry for Kirtisoglu Conjecture 5.1(i) (`Q133`) was re-checked live:

- **UTC timestamp:** `2026-12-30T05:52:14Z`
- **URL:** `https://raw.githubusercontent.com/Matthew-Eucaristo/math-problems/main/docs/explore/q133.html`
- **Status:** `Open here` ("No complete answer is recorded here.")
- **Latest `Matthew-Eucaristo/math-problems` commit:** `2a45230359c7` (`2026-12-29T23:34:38Z`)

As with any public literature survey, unindexed, private, or concurrent unpublished work cannot be exhaustively ruled out.

---

## References

1. Fertin, G., Godard, E., and Raspaud, A. (2003). Acyclic and k-distance coloring of the grid. *Information Processing Letters*, 87(1), 51-58. <https://hal.science/hal-00307787v1/document>
2. Jamison, R. E., and Matthews, G. L. (2008). On the acyclic chromatic number of Hamming graphs. *Graphs and Combinatorics*, 24(4), 349-360. DOI: `10.1007/s00373-008-0798-4`. <https://personal.math.vt.edu/gmatthews/acham.pdf>
3. Kokkala, J. I., and Ostergard, P. R. J. (2018). The chromatic number of the square of the 8-cube. *Mathematics of Computation*, 87(313), 2551-2561. <https://acris.aalto.fi/ws/portalfiles/portal/21690960/ELEC_kokkala_et_al_cubecolor_MathematicsOfComputation.pdf>
4. Kirtisoglu, A. (2026). Acyclic and star colorings of hypercubes, grids and tori. *arXiv preprint* `arXiv:2612.31272v1` (18 December 2026). <https://arxiv.org/abs/2612.31272>
