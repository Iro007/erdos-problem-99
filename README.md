# Erdős Problem #99 — Partial Theorems, Triangle-Free Constructions & Blocker Analysis

Investigation of **Erdős Problem #99** ([erdosproblems.com/99](https://www.erdosproblems.com/99), [erdosproblemaday.com/problem/99](https://erdosproblemaday.com/problem/99)):

> Let $A \subseteq \mathbb{R}^2$ be a set of $n$ points with minimum pairwise distance equal to $1$, chosen to minimise the diameter of $A$. If $n$ is sufficiently large, must there be three points in $A$ which form an equilateral triangle of side $1$?

- **Prize:** $100 for a counterexample / $50 for a proof ([Er94b]).
- **Status of the full conjecture:** **OPEN** (this repository does **not** claim to settle the full asymptotic conjecture; it presents verified partial theorems, explicit triangle-free constructions, numerical stress-locking certificates, and a formal two-sided blocker analysis).

## Contents

- [PROOF.md](PROOF.md) — Self-contained proofs of Theorems 1–4 and Section 5 blocker analysis:
  - **Theorem 1:** Explicit asymptotic diameter sandwich for all $n \ge 2$ via Oler's inequality, Bieberbach's isodiametric inequality, Cauchy's perimeter formula, and a triangular-lattice Voronoi covering.
  - **Theorem 2:** Planarity, Euler edge bound $|E(U)| \le 2n - 4$, and maximum degree bound $\Delta(U) \le 5$ for triangle-free unit-distance graphs.
  - **Theorem 3:** MFCQ + KKT equilibrium stress characterization, interior vertex convex-hull property, and exact Farkas triangle-locking criterion.
  - **Theorem 4:** Closed-form triangle-free continuum for $n = 15$ ($C_{11} \sqcup \overline{K_4}$, $D_{11} = \frac{1}{2\sin(\pi/22)} \approx 3.513337$) plus a tighter certified triangle-free numerical packing ($D(15) \le 3.492586$, strictly beating $D_{\mathrm{lat}}(15) = \sqrt{13} \approx 3.605551$).
- [RESEARCH.md](RESEARCH.md) — Selection history (why #3 and #872 were skipped), full computational tables ($n = 4\text{--}37, 43$), failed attempts, and obstructions.
- `scripts/exp_packing.py` — Multi-start SLSQP minimax diameter optimizer and HiGHS LP rigidity/triangle-locking test.
- `scripts/verify_claims.py` — Reproducible verification script exporting `scripts/packings_data.json` and dual equilibrium stress diagnostics.
- `scripts/audit_json.py` — Standalone read-only 50-digit `Decimal` and SVD `rank(A_pos) = 2n - 3` audit of `scripts/packings_data.json`.
- `scripts/make_animation.py` — Generates both animations below.
- `animation/erdos99_resolution.gif` — Multi-scene animated overview.
- `animation/erdos99_animation.html` — Standalone interactive offline HTML5 Canvas explorer.

## Reproduction

```bash
python scripts/exp_packing.py
python scripts/verify_claims.py
python scripts/audit_json.py
python scripts/make_animation.py
```

## Animation

![Erdős Problem #99 Overview](animation/erdos99_resolution.gif)

Open `animation/erdos99_animation.html` in any browser to interactively inspect $n \in \{4, 5, 7, 15, 19, 37\}$, toggle unit edges $U(A)$, diameter chords $M(A)$, unit equilateral triangles, KKT stress widths, and watch the continuous rotation of the interior square inside the regular $11$-gon for $n = 15$.

## Author

Ignacio Rosales (`irosales1090.ir@gmail.com`)
