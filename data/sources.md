# Literature Baselines and Prior-Art Sources

All bounds in this repository refer to the **acyclic vertex chromatic number** `a(Q_d)` (also denoted `chi_a(Q_d)`): the minimum number of vertex colors in a proper coloring of the `d`-dimensional hypercube `Q_d` such that every pair of color classes induces an acyclic subgraph (a forest). This is distinct from the acyclic chromatic index `a'(Q_d)` (edge colorings) and is bounded above by the star chromatic number `chi_s(Q_d)` (which forbids bichromatic paths of length 3, `P_4`) and by the distance-2 chromatic number `chi_2(Q_d)` (proper coloring of the graph square `Q_d^2`).

## 1. Primary Literature Sources

1. **Fertin, G., Godard, E., and Raspaud, A. (2003).** *Acyclic and k-distance coloring of the grid.* Information Processing Letters, 87(1), 51-58. Preprint available on HAL: <https://hal.science/hal-00307787v1/document>.
   - **Lower bound (Proposition 1 and Theorem 4):** Establishes the forest-counting lower bound `a(Q_d) >= floor(d/2) + 2` for hypercubes (denoted `H_d`).
   - **Exact small-dimension table (Table 1, paper p. 5 / HAL PDF p. 6):** Reports exact values `a(Q_d) = 2, 3, 4, 4, 4, 5` for `d = 1, 2, 3, 4, 5, 6`, obtained by exhaustive computer search. In particular, **`a(Q_5) = 4` and `a(Q_6) = 5` were already established in 2003**. Note that the HAL PDF has a garbled embedded text layer in Table 1, so visual inspection of the rendered page (p. 6 of the PDF) is required to read the table accurately.
   - **Conjecture / open question (Conclusion):** Asks for the exact value of `a(Q_d)` and identifies `floor(d/2) + 2` as a strong candidate. Our four new exact values (`a(Q_7) = 5`, `a(Q_8) = 6`, `a(Q_10) = 7`, `a(Q_12) = 8`) directly support this 2003 candidate formula.

2. **Jamison, R. E., and Matthews, G. L. (2008).** *On the acyclic chromatic number of Hamming graphs.* Graphs and Combinatorics, 24(4), 349-360. DOI: `10.1007/s00373-008-0798-4`. Preprint: <https://personal.math.vt.edu/gmatthews/acham.pdf>.
   - **Table 3 (p. 10):** Lists exact values and intervals for `a(Q_d)`: `a(Q_2) = 3`, `a(Q_3) = a(Q_4) = 4`, `a(Q_6) = 5`, `a(Q_7) in [5, 8]`, `a(Q_8), a(Q_9) in [6, 8]`, `a(Q_10) in [7, 8]`, `a(Q_11) in [7, 11]`, `a(Q_12), a(Q_13) in [8, 11]`, `a(Q_14) in [9, 11]`. (Table 3 omits `d = 5`, which was already determined in Fertin, Godard, and Raspaud 2003.)
   - **Table 2 and Theorem 6:** Gives `a(Q_30) = 17` and `a(Q_d) <= 16` for `16 <= d <= 22`.
   - **Theorems 2 and 4 (Cartesian product bound):** For Hamming products, `a(G x H) <= AC(chi_2(G), chi_2(H))`. Combined with Kokkala and Ostergard (2018), this yields the corrected prior baseline `a(Q_15) <= 13`.

3. **Kokkala, J. I., and Ostergard, P. R. J. (2018).** *The chromatic number of the square of the 8-cube.* Mathematics of Computation, 87(313), 2551-2561. Preprint: <https://acris.aalto.fi/ws/portalfiles/portal/21690960/ELEC_kokkala_et_al_cubecolor_MathematicsOfComputation.pdf>.
   - Establishes `chi_2(Q_8) = 13` (alongside `chi_2(Q_7) = 8`) and cites Lauri's construction giving `chi_2(Q_9) <= 14`.
   - **Baseline derivation for `Q_15`:** With `chi_2(Q_7) = 8` and `chi_2(Q_8) = 13`, Jamison and Matthews (2008) Theorem 4 gives `a(Q_15) = a(Q_7 x Q_8) <= AC(8, 13)`, and Theorem 2 with `N = 13` and `alpha(13) = 12 >= 8` yields `AC(8, 13) <= 13`. Thus the sharpest prior baseline is `a(Q_15) <= 13` (not 14).
   - **Baseline derivation for `Q_17` and `Q_18`:** Combining `chi_2(Q_8) = 13` and `chi_2(Q_9) <= 14` with Kirtisoglu (2026) Theorem 2.4 gives `a(Q_17) = a(Q_8 x Q_9) <= 14 + 1 = 15` (not 16) and `a(Q_18) = a(Q_9 x Q_9) <= 14 + 1 = 15` (not 16).

4. **Kirtisoglu, A. (2026).** *Acyclic and star colorings of hypercubes, grids and tori.* arXiv:2612.31272v1 (18 December 2026). <https://arxiv.org/abs/2612.31272>.
   - **Equation (1):** Restates `floor(d/2) + 2 <= chi_a(Q_d) <= chi_s(Q_d) <= d + 1` for `d >= 2` and credits the candidate formula `floor(d/2) + 2` to Fertin, Godard, and Raspaud (2003).
   - **Theorem 2.4 and Corollary 3.2:** Proves `a(Q_d) = d/2 + 2` for `d = 2^(r+1) - 2`, yielding exact values `a(Q_6) = 5`, `a(Q_14) = 9`, `a(Q_30) = 17` (and by subcube restriction, `a(Q_11), a(Q_12), a(Q_13) <= 9` and `a(Q_25) <= 17`).
   - **Corollary 3.3:** Gives star coloring bounds `chi_s(Q_8), chi_s(Q_9) <= 8` and `chi_s(Q_23) <= 16` (restricting to `a(Q_21) <= 16`).
   - **Conjecture 5.1(i) (p. 9):** Conjectures that `a(Q_d) <= ceil(d/2) + 2` for every `d >= 3`. Prior to our constructions, Conjecture 5.1(i) held for `d in {3, 4, 5, 6, 13, 14}` (and `d = 2^(r+1) - 3, 2^(r+1) - 2`). Our witnesses newly verify Conjecture 5.1(i) for the seven dimensions `d in {7, 8, 9, 10, 11, 12, 15}`, completing all `d <= 15`. Note that our doubled bounds `a(Q_17) <= 12`, `a(Q_21) <= 14`, and `a(Q_25) <= 16` strictly improve prior upper bounds but each miss Conjecture 5.1(i) (`11, 13, 15`) by 1.

5. **Related Context Checked and Excluded:**
   - **Fertin, G., Raspaud, A., and Reed, B. (2004).** *Star coloring of graphs.* Journal of Graph Theory, 47(3), 163-182. <https://hal.science/hal-00307788/document>. Focuses on star coloring rather than new exact acyclic values for `d >= 7`.
   - **Thakyudeen and Jayalalitha (2026).** <https://ir.vistas.ac.in/id/eprint/25375/>. Theorem 3.1 claims a lower bound `n + 1` by assuming all neighbors of a vertex must receive distinct colors, which is invalid for acyclic coloring and contradicts the known `a(Q_6) = 5`; excluded.

## 2. Public Prior-Art & Open-Problem Registry Checks

Searches across arXiv (`math.CO` and `cs.DM`), Semantic Scholar citations of Jamison-Matthews (2008), HAL, Zenodo, OEIS, MathWorld, MathOverflow, Mathematics Stack Exchange, and public GitHub repositories identified no prior publication or explicit witness for `a(Q_7) = 5`, `a(Q_8) = 6`, `a(Q_10) = 7`, `a(Q_12) = 8`, or the improved upper bounds `a(Q_15) <= 10`, `a(Q_17) <= 12`, `a(Q_21) <= 14`, `a(Q_25) <= 16`.

In particular, Kirtisoglu's Conjecture 5.1(i) is tracked as Question Q133 in the public Proof Index (`Matthew-Eucaristo/math-problems`, `docs/explore/q133.html`). A live pre-publication check of `q133.html` and the repository commit history is recorded with its exact UTC timestamp in `README.md` and `paper/MANUSCRIPT.md`. As with all literature searches, public catalogs cannot exhaustively rule out unindexed, private, or concurrent work.
