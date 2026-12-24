# Adaptive witnesses on a flat wall at 30 degrees

Let a = √3/2. Put wall points at (i,0) for integer i. Tile the integers by singles and adjacent pairs. A single i places a witness at (i+s_i,√(1−s_i²)), |s_i| ≤ 1/2, with nondecreasing offsets within each run of singles. A pair i,i+1 places one witness at (i+1/2,a). Use a translated triangular lattice whose horizontal rows have spacing √3 within a row, vertical increment 1/2 and successive horizontal shift a. Index rows by y_k = 1+a−δ+k/2, 0 ≤ δ < 1/2. Keep any subset of positive-height lattice points at distance >1 from the wall and ≥1 from witnesses.

**Claim.** In a horizontal interval of length H, count wall, witnesses and retained sites up to height Y, divide by H and subtract Y/a. Average this quantity over Y in [3,3.5]. Its limsup as H tends to infinity is at most 1−a, uniformly in translations and covers, even when chosen jointly. This upper bound is attained for δ=0 by taking all singles with offset 1/2 and all rows k≥0. This is a flat model only.

**Proof.** Give each pair two labels +1/2, −1/2 representing the same center. Class zero as positive. With m pair starts in the interval, there are H−m+O(1) witnesses and at most m+O(1) negative-to-positive transitions, since positive-to-negative transitions occur only within pairs. Endpoint errors below are bounded independently of the cover.

Rows k≤−2 above the wall lie in its closed unit disks. Counting all rows k≥1 gives, after averaging and subtraction, −(y_1−1/4)/a + O(1/H), since the fractional part of 2(Y−y_1) averages to 1/2. Including wall and witnesses leaves
1−5/(2√3)+2δ/√3−m/H+O(1/H).

A survivor on row −1 must be between successive distinct witness centers with horizontal distance at least a from each, because vertical separation is at most 1/2. The bounding labels i,i+1 (last of left center, first of right) therefore differ in offset by at least 2a−1>1/2. They form a negative-to-positive transition and the survivor is within 1−a of i+1/2.

For 0<δ≤9/25 mark row 0 sites within δ of any i+1/2. Survival forces a negative-to-positive transition there. Indeed for label i with offset s≥0 the squared distance to the site is convex in s (its nonlinear term is −2y_0√(1−s²)). At the endpoints it is bounded respectively by
(1/2+δ)²+(a−δ)² < 1 and δ²+(1−δ)² < 1,
using 9/25 < a−1/2. Reflection handles the right label. At δ=0 mark nothing.

For 9/25<δ<1/2 mark the whole row 0. The required horizontal clearance from each witness is at least r=√(2δ−δ²)>3/4. As for row −1 each survivor forces a transition and lies within 1−r of its midpoint.

In either case each transition accounts for at most one survivor among marked sites and row −1 combined. The windows are shorter than √3, and across rows the minimum horizontal displacement a exceeds 9/25+1−a. Unmarked row 0 sites number at most (1−2δ)H/√3+o(H) by uniform distribution of multiples of √3 modulo one. Uniformity in shift and interval follows by bracketing intervals on a fixed fine grid and then refining it. Adding these counts cancels m/H and 2δ/√3 and gives the claim. In the equality example the first retained row is exactly one vertical unit above the witnesses and row −1 is blocked. ∎

For δ>9/25 the unmarked count is zero, so its stated upper bound is automatic. See [arithmetic checks](scripts/adaptive30.py). The finite sign tests illustrate the telescoping argument only.

Context: [Erdős #99](https://www.erdosproblems.com/99) asks whether every sufficiently large minimum-diameter configuration with minimum separation one contains a unit equilateral triangle. This lemma bounds one possible boundary contribution. It provides no reduction from arbitrary minimizers to this geometry. The witness model is motivated by the protected replacement literature on #99.

Ignacio Rosales. AI-assisted research and adversarial checking with Codex (GPT-6). No claim of priority or external verification.
Model reference: Vasily Psykovsky, *Protected Replacement and Mixed-Witness Exclusion in Planar Minimum-Diameter Packings*, v1, section 6 (reserved DOI 10.5281/zenodo.25085872).
