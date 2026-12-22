# Research Log: Erdős Problem #99

## Problem Selection History
1. **Erdős Problem #3** (Erdős–Turán conjecture on arithmetic progressions, $5,000 prize) — **Skipped**: User asked to choose a genuinely open problem after confirming that #3 already has a late-2026 Lean 4 proof claim (`ErdosReciprocal.lean`, verified by Lean kernel and Nanoda).
2. **Erdős Problem #872** (Primitive-set saturation game, no prize) — **Skipped**: Although `problems.yaml` listed `open` with `proof_claims: 0`, checking `https://www.erdosproblems.com/forum/thread/872/proof-claims` revealed a detailed proof claim submitted 2026-07-30 by Om Buddhdev (Zenodo `10.5281/zenodo.21545919`, GitHub `xa8zz/erdos-harness/tree/main/erdos-872/lean/r177_verification`) proving $L(n)=o(n)$ under both turn orders, with the Lean 4 formalization reported fully verified in the comments.
3. **Erdős Problem #99** — **Selected**:
   - Live status on `erdosproblems.com/99`: **OPEN**, **0 forum comments**, **0 proof claims**.
   - Live status on `erdosproblemaday.com/problem/99`: **OPEN**, `NOBODY HAS SENT US AN ATTEMPT YET`.
   - Prize: **$100** for a counterexample, **$50** for a proof (per [Er94b]; listed as `$100` in `teorth/erdosproblems` `problems.yaml`).
   - Lean formalization: `google-deepmind/formal-conjectures/FormalConjectures/ErdosProblems/99.lean`.

## Exact Problem Statement
> Let $A \subseteq \mathbb{R}^2$ be a set of $n$ points with minimum pairwise distance equal to $1$, chosen to minimise the diameter of $A$. If $n$ is sufficiently large, must there be three points in $A$ which form an equilateral triangle of side $1$?

## Known Literature & Context
- **[Er94b]** P. Erdős, *Some problems in number theory, combinatorics and combinatorial geometry*, Math. Pannon. (1994), 261–269. Erdős notes: *"I could not prove it but felt that it should not be hard. To my great surprise both B. H. Sendov and M. Simonovits doubted the truth of this conjecture."* Offers $100 for a counterexample and $50 for a proof.
- **[BeFo99]** A. Bezdek and F. Fodor, *Minimal diameter of certain sets in the plane*, J. Combin. Theory Ser. A 85 (1999), 105–111.
- **[Ol61]** N. Oler, *An inequality in the geometry of numbers*, Acta Math. 105 (1961), 19–48.
- **Asymptotic diameter:** Thue's theorem gives the leading asymptotic $D(n) \sim \sqrt{\frac{2\sqrt{3}}{\pi} n}$, and Theorem 1 in `PROOF.md` (combining Oler's inequality, Bieberbach's isodiametric inequality, Cauchy's perimeter formula, and a triangular-lattice Voronoi covering) gives the explicit $O(1)$ sandwich.
- **Small $n$:** False for $n = 4$ (unit square, $D = \sqrt{2}$). Related: Erdős Problem #103 (number $h(n)$ of incongruent minimum-diameter sets).

## Computational Evidence (Exploratory — NOT Proofs of Global Optimality)
Results below were gathered across exploratory multi-start SLSQP runs (`scripts/exp_packing.py` and follow-up multi-start scripts, tolerance $10^{-4}$). Note that `scripts/exp_packing.py` reproduces the base list `n in {4..21, 24, 27, 30, 37}`; the archived and 50-digit Decimal-audited subset is `n in {4, 5, 7, 15, 19, 37}` in `scripts/packings_data.json` (verified by `scripts/verify_claims.py` and `scripts/audit_json.py`).

| $n$ | $D_{\text{lat}}$ (heuristic) | $D_{\text{best}}$ | $\|U\|$ | $2n-4$ | $\|M\|$ | $\#T$ | $\text{lockT}$ (1st-order) | Notes |
|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 4 | 1.732051 | 1.414214 | 4 | 4 | 2 | 0 | 0 | Exact unit square (archived) |
| 5 | 2.000000 | 1.618034 | 5 | 6 | 5 | 0 | 0 | Exact regular pentagon (archived) |
| 6 | 2.000000 | 1.902113 | 5 | 8 | 5 | 0 | 0 | Exploratory |
| 7 | 2.000000 | 2.000000 | 12 | 10 | 3 | 6 | 6 | Exact centered hexagon (archived) |
| 8 | 2.645751 | 2.246980 | 7 | 12 | 7 | 0 | 0 | Exploratory |
| 9 | 2.645751 | 2.569237 | 11 | 14 | 5 | 0 | 0 | Exploratory |
| 10 | 3.000000 | 2.777311 | 13 | 16 | 5 | 2 | 2 | Exploratory |
| 11 | 3.000000 | 2.867455 | 13 | 18 | 7 | 1 | 1 | Exploratory |
| 12 | 3.000000 | 2.909313 | 21 | 20 | 6 | 7 | 7 | Exploratory |
| 13 | 3.464102 | 3.464102* | 24 | 22 | 3 | 12 | 12 | *Suboptimal local min ($D(13) \le D(14) \le 3.317875$) |
| 14 | 3.605551 | 3.317875 | 19 | 24 | 7 | 1 | 1 | Exploratory |
| 15 | 3.605551 | **3.492585** | 20 | 26 | 8 | **0** | 0 | Certified triangle-free (archived, Decimal-audited) |
| 16 | 3.605551 | 3.590157 | 22 | 28 | 8 | 1 | 1 | Exploratory |
| 17 | 4.000000 | 3.753734 | 26 | 30 | 7 | 5 | 5 | Exploratory |
| 18 | 4.000000 | 3.837353 | 24 | 32 | 8 | 3 | 3 | Exploratory |
| 19 | 4.000000 | **3.863703** | 36 | 34 | 6 | 12 | 12 | Exact `1+6+12` curved ring (archived, Theorem 4(3)) |
| 20 | 4.358899 | 4.093511 | 28 | 36 | 8 | 2 | 2 | Exploratory |
| 21 | 4.358899 | 4.216038 | 30 | 38 | 10 | 2 | 2 | Exploratory |
| 24 | 4.582576 | 4.578233 | 35 | 44 | 8 | 6 | 6 | Exploratory |
| 27 | 5.000000 | 4.804512 | 51 | 50 | 9 | 13 | 13 | Exploratory |
| 30 | 5.291503 | 5.291503 | 69 | 56 | 5 | 40 | 32 | Exploratory (`lockT < #T` — not all locked individually) |
| 37 | 6.000000 | **5.758770** | 72 | 70 | 9 | 18 | 18 | `1+6+12+18` curved ring (archived) |

### Key Structural Discoveries
1. **Pure triangular lattice crops are suboptimal for many $n$:** Curved/polycrystalline packings beat $D_{\mathrm{lat}}$ substantially: e.g., $n = 15$ ($3.492585$ vs $\sqrt{13} \approx 3.605551$), $n = 19$ ($1/\sin(\pi/12) \approx 3.863703$ vs $4.000000$, concentric `1+6+12` ring with 6 outer squares), and $n = 37$ ($5.758770$ vs $6.000000$, `1+6+12+18` rings containing 18 rhombi with angles $80^\circ/100^\circ$).
2. **Triangle-free $n = 15$ constructions:**
   - Closed-form continuum (Theorem 4(1)): regular $11$-gon of side $1$ ($D_{11} = \frac{1}{2\sin(\pi/22)} \approx 3.513337$) plus an interior square of side $1 + \varepsilon$ for any $0 < \varepsilon < \sqrt{2}(R_{11}-1)-1 \approx 0.0956$.
   - Tighter verified numerical triangle-free witness (Theorem 4(2)): $D(15) \le 3.492586$, $\min_{\{i,j,k\}} \max \text{edge} > 1.0636$, Decimal-audited by `scripts/audit_json.py`.
3. **Stress-locking diagnostics:** For all archived packings with $\#T \ge 1$ ($n = 7, 19, 37$), a single numerical equilibrium stress is strictly positive on every triangle edge simultaneously and satisfies $\operatorname{rank}(A_{\mathrm{pos}}) = 2n - 3$. *(Note: for $n = 30$'s lattice crop, only $32/40$ triangles were individually first-order locked — it is likely a suboptimal local minimum, since $D_{\mathrm{lat}}(30)$ beats nothing nearby.)*
4. **Regular $(2k+1)$-gon + inner lattice test (corrected to pairwise diameter $\le D$):**
   - $m=11$ ($D_{11} \approx 3.5133$): $11+4=15$ (with square) vs exact $\operatorname{lat}(D_{11}) = 13$ (`+2`).
   - $m=21$ ($D_{21} \approx 6.6907$): $21+22=43$ (with rotated lattice) vs greedy pairwise-diameter $\operatorname{lat}(D_{21}) \ge 45$ (`<= -2`).
   - $m=101$ ($D_{101} \approx 32.1506$): $101+835=936$ vs greedy pairwise-diameter $\operatorname{lat}(D_{101}) \ge 945$ (`<= -9`).
   - Asymptotically, a regular $(2k+1)$-gon of radius $R$ around a disk of radius $R - h$ holds $\frac{2\pi}{\sqrt{3}} R^2 + 2\pi(1 - \frac{2h}{\sqrt{3}}) R + O(R^{2/3})$ points (vertex clearance without clipping requires $h \ge 1$, while midpoint clearance alone requires $h \ge \frac{\sqrt{3}}{2}$).

## Failed Attempts & Fundamental Blockers
1. **Attempt 1 — Euler bound $|E_U| \le 2n - 4$ + Thue density (Direction A):** *Failed.* Scaling $\Lambda_{\triangle}$ by $1 + c n^{-1/2}$ ($c > 0$) gives $|E_U| = 0$ (triangle-free) with only $+O(1)$ diameter increase.
2. **Attempt 2 — Local triangle-breaking surgery (Direction B):** *Failed.* In archived candidate optima with $\#T \ge 1$ ($n = 7, 19, 37$), every triangle is first-order stress-locked and $\operatorname{rank}(A_{\mathrm{pos}}) = 2n - 3$.
3. **Attempt 3 — Regular $(2k+1)$-gon + interior lattice counterexample family (Direction B):** *Failed for large $n$.* Already trails pairwise-diameter lattice packings by $\ge 2$ points at $m = 21$ and $\ge 9$ points at $m = 101$; moreover, proving global minimality for any infinite triangle-free family requires pinning down $D(n)$ below $O(1)$ precision.
4. **Attempt 4 — KKT equilibrium stress forcing bulk unit triangles (Direction A):** *Failed.* For the numerical $n=15$ witness, all $15$ vertices carry strictly positive stress on a **triangle-free** graph ($|E_U|=20$, $\operatorname{rank}(A_{\mathrm{pos}})=27$); and for the Theorem 4(1) continuum, all stress lives on the $11$-cycle while the interior square carries zero stress. Thus KKT equilibrium stress alone does not forbid a triangle-free stressed graph (or a sparse triangle-free outer skeleton enclosing $(1-o(1))n$ unstressed bulk points separated by $\ge 1+\varepsilon$).

## Status
- **Completed:** Verified partial Theorems 1–4 (`PROOF.md`), 50-digit Decimal audit (`scripts/audit_json.py`), adversarial referee audit passed after resolving all 3 FATAL, 8 MODERATE, and 13 MINOR objections, and animations (`animation/erdos99_resolution.gif`, `animation/erdos99_animation.html`).
- **Full conjecture #99:** Remains **OPEN** (no proof or disproof claimed).

## 2026-12-20 — Quantitative relaxation, unreviewed
Rechecked https://erdosproblemaday.com/problem/99 and https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml (local snapshot problems.yaml, lines 1809–1823). Both list open and $100. https://mathmining.xyz/ tracks submissions. Search located https://zenodo.org/records/22768362 on rigidity and rhombic reductions. Full text and novelty comparison pending.
See near99.md for the cap argument and its exactness obstruction. Run python scripts/near99.py. Small archived samples and regular hexagons give vacuous bounds. Circular lattice patches of radii 100, 1000 and 10000 give positive bounds below exact counts. These are not certified minimizers.
Next test whether global diameter minimality prohibits opening all short diagonals in a connected rhombic region with boundary constrained by diameter pairs. A density bound with arbitrarily small positive slack alone fails by the sheared lattice construction. Independent adversarial review pending model access. No submission.

### Review outcome
Gemini Neon XHigh and Gemini Helium XHigh via Antigravity independently accepted the mathematical argument with minor revisions. Applied the sharper coefficient 2R by expanding π(√(nh/π)+R)², stated the n threshold, clarified scaling, monotonicity, face walks and bipartiteness. Reran the numerical checks. No outstanding mathematical objection to the partial estimate. Priority remains unverified. Exact #99 remains open.
Submission tb88hd received on 2026-12-20 as partial, commit ee4b33b. Verdict pending. https://erdosproblemaday.com/submission/tb88hd

## Lean 4 follow-up — 2026-12-20
The official target is preserved as a proposition, not proved. See formal/README.md.
Lean 4.34.1, mathlib d13f23b723b8a846827a245b89c10fc7d3f11612.
Both lake env lean Erdos99.lean and lake build (2423 jobs) succeeded.
Axiom output for reduction, count_step, nonunit and surplus contains only
propext, Classical.choice and Quot.sound. This does not certify the cap or
Euler bounds. Independent clean installation not tested.

Gemini Neon XHigh examined geometry and a finite-gap reduction. Helium XHigh
reviewed quantifiers and counterexamples. Devin refused the untrusted directory.
For any fixed finite A the positive excesses over 1 have a gap from zero.
The prior bound permits changing A as the tolerance decreases. To see why this
matters stretch the triangular lattice vertically by 1+1/n. Squared lengths
are a²+ab+b²+3b²(2/n+1/n²)/4, so only horizontal consecutive edges have length
one, yet the elementary triangle has all sides at most 1+1/n. No optimality
claim. scripts/stretch99.py verifies n=3 through 200 by integer arithmetic.

Another necessary condition for a triangle-free minimizer follows from surplus.
Write m for pairs within 1+e and u for unit pairs. Then m-u ≥ n+4−B/(2c).
The next step is to use diameter optimality to control these strictly nonunit
pairs. Specifically test whether their short diagonals in unit rhombi can be
opened by an infinitesimal motion preserving the contact constraints while
decreasing all diameter pairs. A jammed boundary can defeat this route.
No new submission or claim of a complete solution.

## First-order rigidity and global comparison, 2026-12-20

Devin SWE-2.1 Max drafted the pairwise displacement and common-step code.
SWE-2.1 XHigh drafted the normalization, continuity and final contradiction.
Gemini Helium XHigh reviewed first, then Neon XHigh, then Codex checked
assumptions, integrated the drafts, fixed the Lean API and ran the kernel.
Resolved the common-time issue by intersecting finitely many eventual
predicates. Normalizing by the minimum image distance handles lost contacts.
The final build passed all 2427 jobs. Erdos99.no_motion reports propext,
Classical.choice and Quot.sound only. No clean-machine rebuild was attempted.

The exact conjecture is still open here. A proof by merely finding strict
first-order descent on every triangle-free near-optimal packing fails:
formal/Barrier.md constructs regular odd rings with dense isolated interiors,
diameter 2 sqrt(n h / π) + 2(1-h) + o(1), h = √3/2, that pass the no-motion
test but lose to a global competitor. This is a mathematical argument outside
Lean. scripts/ring99.py tested six ring sizes from 51 to 10001. The global
competitor is essential. The construction does not refute the conjecture.

Next target: bound how many points a triangle-free stressed boundary can
enclose at unit separation, including boundary-adjacent contacts. Aim for
a strict count below π D²/(4h), where translation averaging gives a better
competitor. The annular clearance used for the examples need not hold for
general boundaries. No new external submission or priority claim.

## External verdicts checked 2026-12-21
- https://erdosproblemaday.com/submission/dfwpyk — PARTIAL for PROOF.md. The referee checked the lower diameter bound, contact graph estimates and selected numerical data. No review of the upper bound or Theorem 3 proof. The 19-point curved hexagonal arrangement is classical.
- https://erdosproblemaday.com/submission/tb88hd — VERIFIED for the distinct positive-tolerance estimate in near99.md at ee4b33b. The referee checked the geometric argument and ran near99.py. Priority remains unknown. Neither verdict certifies the full conjecture or the later Lean files.
- https://doi.org/10.5281/zenodo.25114621 — abstract checked only. Next compare the explicit hypotheses of the conditional Lean capacity theorem with our no_motion conclusion before trying to apply it. Do not assume the proposed geometric reduction is formalized.

## 2026-12-21 — Capacity integration
Read the relevant manuscript sections and extracted the original Threshold
module from https://doi.org/10.5281/zenodo.25114621 (Psykovsky, v1.0).
Verified Zenodo MD5s and compiled that module with project Mathlib.
The structural reduction and disk comparison were not kernel checked.
SWE-2.1 Max and XHigh drafted cover, exchange and combination. Helium and
then Neon reviewed. Codex integrated, bound the pair counts to the sets,
and wrote deleted_cover and blocker after XHigh returned no response for
that step. Helium and Neon reviewed the integration. Lake build succeeded
(2432 jobs). The four printed results in Capacity99 use only propext,
Classical.choice and Quot.sound. The reviewer concerns about typeclass
resolution and inequality direction were settled by compilation. The
geometric assumptions remain explicit, including Peels on retained sites.
See formal/Wall.md and scripts/wall99.py. The paired-site example defeats
the bisector-only argument. The finite exchange condition implies any
strict insertion set U requires more deletions than insertions if all
remaining contacts peel. Next try simultaneous two-edge replacements
that also move the nearby interior blockers, or find a uniform upper
bound for the maximal strict refill. No full proof, priority claim or
new submission. Prior animation deletions remain outside this change.
