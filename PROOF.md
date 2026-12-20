# Erdős Problem #99: Rigorous Partial Results, Triangle-Free Constructions, and Blocker Analysis

**Problem Statement ([Er94b], `erdosproblems.com/99`, `erdosproblemaday.com/problem/99`):**
> Let $A \subseteq \mathbb{R}^2$ be a set of $n$ points with minimum pairwise distance equal to $1$, chosen to minimise the diameter of $A$. If $n$ is sufficiently large, must there be three points in $A$ which form an equilateral triangle of side $1$?

**Prize:** \$100 for a counterexample, \$50 for a proof ([Er94b]).
**Status of the full conjecture:** **OPEN** (neither proved nor disproved for all sufficiently large $n$).

For any $n \ge 2$, let
$$D(n) := \min \left\{ \operatorname{diam}(A) : A \subset \mathbb{R}^2,\ |A| = n,\ \min_{\substack{p,q \in A \\ p \neq q}} \|p - q\| = 1 \right\}.$$
*(Existence of the minimum for every $n \ge 2$: setting $R_n := \sqrt{\frac{\sqrt{3}}{2\pi}\, n} + \frac{1}{\sqrt{3}}$, the explicit lattice subset constructed in the upper-bound proof of Theorem 1 shows that the infimum is at most $2R_n$. By translation invariance, we may fix $x_1 = 0$ and restrict to $n$-tuples $X = (x_1, \dots, x_n) \in (\overline{B(0, 2R_n)})^n$ satisfying $\min_{i < j} \|x_i - x_j\| = 1$ and $\operatorname{diam}(X) \le 2R_n$. Because $\min_{i < j} \|x_i - x_j\| = 1$ enforces distinctness ($|A| = n$) and both constraints are closed, this feasible set is non-empty and compact, and the continuous function $\operatorname{diam}(X)$ attains its minimum.)*

Given a finite set $A = \{x_1, \dots, x_n\} \subset \mathbb{R}^2$ with minimum pairwise distance $1$ and diameter $D = \operatorname{diam}(A)$, define:
- the **unit-distance graph** $U(A) = (A, E_U)$ with $E_U = \{ \{i,j\} : \|x_i - x_j\| = 1 \}$, and
- the **diameter graph** $M(A) = (A, E_M)$ with $E_M = \{ \{i,j\} : \|x_i - x_j\| = D \}$.

We also define $D_{\mathrm{lat}}(n)$ as the minimum diameter over all $n$-element subsets $A \subseteq \Lambda_{\triangle}$ of the unit triangular lattice $\Lambda_{\triangle} = \mathbb{Z}(1, 0) + \mathbb{Z}(\frac{1}{2}, \frac{\sqrt{3}}{2})$.

This document proves four self-contained partial theorems (Theorems 1–4), documents exact closed-form configurations for $n = 15$ and $n = 19$, records numerical stress/rank checks with full precision disclosures, and analyzes the two-sided obstruction preventing resolution of the asymptotic conjecture.

---

## Theorem 1 (Explicit Asymptotic Diameter Sandwich)

For every integer $n \ge 2$,
$$\sqrt{\frac{2\sqrt{3}}{\pi}(n - 1) + \frac{3}{4}} - \frac{\sqrt{3}}{2} \;\le\; D(n) \;\le\; \sqrt{\frac{2\sqrt{3}}{\pi}\, n} + \frac{2}{\sqrt{3}}.$$
In particular,
$$D(n) = \sqrt{\frac{2\sqrt{3}}{\pi}\, n} + O(1).$$

### Proof

**Upper bound.** Let $\Lambda_{\triangle} = \mathbb{Z} e_1 + \mathbb{Z} e_2$ with $e_1 = (1, 0)$ and $e_2 = (\frac{1}{2}, \frac{\sqrt{3}}{2})$. Every nonzero vector $a e_1 + b e_2 \in \Lambda_{\triangle}$ has squared norm $a^2 + ab + b^2 = (a + \frac{b}{2})^2 + \frac{3}{4} b^2 \ge 1$ (if $b = 0$ then $|a| \ge 1$; if $|b| = 1$ then $(a \pm \frac{1}{2})^2 + \frac{3}{4} \ge \frac{1}{4} + \frac{3}{4} = 1$; if $|b| \ge 2$ then $\frac{3}{4} b^2 \ge 3$), with equality attained by the $6$ nearest neighbors $\pm e_1, \pm e_2, \pm(e_1 - e_2)$. All other nonzero lattice vectors satisfy $a^2 + ab + b^2 \ge 3$ (the next smallest value after $1$, since $(a + \frac{b}{2})^2 + \frac{3}{4} b^2$ takes integer values and $a^2 + ab + b^2 \equiv 2 \pmod{3}$ is impossible as $a^2+ab+b^2 \equiv (a-b)^2 \equiv 0, 1 \pmod{3}$), so their perpendicular bisectors from $0$ lie at distance $\ge \frac{\sqrt{3}}{2} > \frac{1}{\sqrt{3}}$ from $0$.

Consequently, the Voronoi cell $H(0)$ is the regular hexagon determined by the $6$ nearest neighbors: it has area $\frac{\sqrt{3}}{2} = |\det(e_1, e_2)|$ and circumradius $\frac{1}{\sqrt{3}}$ (the circumradius of the unit equilateral triangle with vertices $0, e_1, e_2$). By translation invariance, the Voronoi cells $H(p)$ ($p \in \Lambda_{\triangle}$) are congruent closed regular hexagons that cover $\mathbb{R}^2$ and overlap only on their boundary edges (which have area $0$).

Set
$$R := \sqrt{\frac{\sqrt{3}}{2\pi}\, n} + \frac{1}{\sqrt{3}}, \qquad S := \Lambda_{\triangle} \cap \overline{B(0, R)}.$$
For every $x \in B(0, R - \frac{1}{\sqrt{3}})$, pick $p \in \Lambda_{\triangle}$ with $x \in H(p)$. Then
$$\|p\| \le \|x\| + \|p - x\| < \left(R - \frac{1}{\sqrt{3}}\right) + \frac{1}{\sqrt{3}} = R,$$
so $p \in S$. Thus $B(0, R - \frac{1}{\sqrt{3}}) \subseteq \bigcup_{p \in S} H(p)$. Comparing areas yields
$$\frac{\sqrt{3}}{2}\, |S| = \operatorname{Area}\!\left(\bigcup_{p \in S} H(p)\right) \ge \pi \left(R - \frac{1}{\sqrt{3}}\right)^2 = \frac{\sqrt{3}}{2}\, n,$$
so $|S| \ge n$. Moreover, for $n \ge 2$,
$$R \ge \sqrt{\frac{\sqrt{3}}{\pi}} + \frac{1}{\sqrt{3}} > 0.74 + 0.57 > 1,$$
so both $0$ and $e_1$ lie in $S$. Choose any $n$-element subset $A \subseteq S$ containing $\{0, e_1\}$. Then $\min_{p \neq q \in A} \|p - q\| = 1$ and $\operatorname{diam}(A) \le \operatorname{diam}(\overline{B(0, R)}) = 2R = \sqrt{\frac{2\sqrt{3}}{\pi}\, n} + \frac{2}{\sqrt{3}}$.

**Lower bound.** Let $A \subset \mathbb{R}^2$ satisfy $|A| = n \ge 2$, $\min_{p \neq q \in A} \|p - q\| = 1$, and $\operatorname{diam}(A) = D$. Let $K = \operatorname{conv}(A)$, a compact convex set with $\operatorname{diam}(K) = \operatorname{diam}(A) = D$ (since the convex function $(x,y) \mapsto \|x-y\|$ attains its maximum on $K \times K$ at extreme points of $K$, which belong to $A$).

We claim that
$$n \le \frac{2}{\sqrt{3}}\, \operatorname{Area}(K) + \frac{1}{2}\, \operatorname{Perim}(K) + 1.$$
- If $A$ is collinear, $K$ is a line segment of length $D$; ordering the $n$ points along it gives $D \ge n - 1$, so $n \le D + 1 = \frac{2}{\sqrt{3}} \cdot 0 + \frac{1}{2}(2D) + 1$ (counting both sides as $\operatorname{Perim}(K) = 2D$).
- If $A$ is not collinear, $K$ is a convex polygon with non-empty interior, and the inequality is **Oler's inequality** [Ol61].

Now bound $\operatorname{Area}(K)$ and $\operatorname{Perim}(K)$ in terms of $D$:
1. By **Bieberbach's isodiametric inequality**, $\operatorname{Area}(K) \le \frac{\pi}{4} D^2$.
2. For every angle $\theta \in [0, \pi)$, the orthogonal projection of $K$ onto a line of direction $(\cos\theta, \sin\theta)$ is an interval of length $w(\theta) \le \operatorname{diam}(K) = D$. By **Cauchy's perimeter formula**,
   $$\operatorname{Perim}(K) = \int_0^{\pi} w(\theta)\, d\theta \le \pi D.$$
   (This also holds for a line segment of length $D$, where $w(\theta) = D|\cos(\theta - \theta_0)|$ integrates to $2D = \operatorname{Perim}(K)$.)

Substituting into Oler's inequality gives
$$n \le \frac{2}{\sqrt{3}} \cdot \frac{\pi}{4} D^2 + \frac{\pi}{2} D + 1 = \frac{\pi}{2\sqrt{3}} D^2 + \frac{\pi}{2} D + 1.$$
Multiplying by $\frac{2\sqrt{3}}{\pi}$ yields $D^2 + \sqrt{3}\, D \ge \frac{2\sqrt{3}}{\pi}(n - 1)$, and completing the square gives
$$\left(D + \frac{\sqrt{3}}{2}\right)^2 \ge \frac{2\sqrt{3}}{\pi}(n - 1) + \frac{3}{4}.$$
Since $D + \frac{\sqrt{3}}{2} > 0$, taking square roots establishes
$$D \ge \sqrt{\frac{2\sqrt{3}}{\pi}(n - 1) + \frac{3}{4}} - \frac{\sqrt{3}}{2}. \qquad \square$$

---

## Theorem 2 (Planarity, Euler Edge Bound, and Degree Bound)

Let $A \subset \mathbb{R}^2$ have $|A| = n \ge 3$ and $\min_{p \neq q \in A} \|p - q\| \ge 1$. Then:
1. The straight-line drawing of $U(A)$ in $\mathbb{R}^2$ is **planar**.
2. If $U(A)$ is triangle-free (i.e., $A$ contains no unit equilateral triangle), then $|E_U| \le 2n - 4$.
3. If $U(A)$ is triangle-free, then $\Delta(U(A)) \le 5$.

### Proof

**(1) Planarity.** First, no vertex $c \in A \setminus \{a, b\}$ can lie in the open segment $(a,b)$ for an edge $\{a,b\} \in E_U$, since otherwise $1 = \|a - b\| = \|a - c\| + \|c - b\| \ge 2$.

Second, two distinct edges $\{a,b\}, \{a,d\} \in E_U$ sharing an endpoint $a$ cannot intersect at any point $x \neq a$: otherwise the unit vectors $b - a$ and $d - a$ would both be positively proportional to $x - a$, forcing $b - a = d - a$ and hence $b = d$, contradiction.

Third, suppose two edges $\{a,b\}, \{c,d\} \in E_U$ with $a,b,c,d \in A$ pairwise distinct intersect at a point $x$. By the first paragraph, $x$ lies in both open segments $(a,b)$ and $(c,d)$. If $a,b,c,d$ were collinear, then relabeling so $a$ precedes $b$ and $c$ precedes $d$ along the line, the overlap $(a,b) \cap (c,d) \neq \emptyset$ forces either $c \in (a,b)$ or $a \in (c,d)$ (since $a \neq c$), contradicting the first paragraph. Hence $a,x,c$ are non-collinear and $b,x,d$ are non-collinear. By the strict triangle inequality,
$$\|a - c\| < \|a - x\| + \|x - c\|, \qquad \|b - d\| < \|b - x\| + \|x - d\|.$$
Adding these yields
$$2 \le \|a - c\| + \|b - d\| < \big(\|a - x\| + \|x - b\|\big) + \big(\|c - x\| + \|x - d\|\big) = \|a - b\| + \|c - d\| = 2,$$
a contradiction. Thus the straight-line drawing of $U(A)$ is planar.

**(2) Edge bound.** Suppose $U(A)$ is triangle-free. Note that $U(A)$ is simple. Consider any connected component $H$ on $v$ vertices with $e$ edges:
- If $v \ge 3$ and $H$ is a tree, then $e = v - 1 \le 2v - 4$.
- If $v \ge 3$ and $H$ contains a cycle, consider a planar embedding of $H$ with $f$ faces. Every face boundary walk has length $\ge 4$: length $0$ is impossible since $v \ge 3$ and $H$ is connected; length $1$ is impossible since $H$ has no loops; length $2$ would consist of a single bridge traversed twice ($u$–$v$–$u$), forcing that edge to form a disconnected $K_2$ component (since no other edge can leave either $u$ or $v$ into that face without lengthening the walk), contradicting connectivity and $v \ge 3$; and length $3$ in a simple graph cannot backtrack (a closed walk of length $3$ cannot repeat a vertex without using a loop), so it must be a $3$-cycle (triangle), forbidden by hypothesis. Double-counting edge-face incidences gives $2e \ge 4f$, and Euler's formula $v - e + f = 2$ gives $e \le 2v - 4$.
- If $v = 2$, $e \le 1$; if $v = 1$, $e = 0$.

Decompose $U(A)$ into connected components with $k$ components of size $\ge 3$, $p$ of size $2$, and $q$ of size $1$. Summing gives
$$|E_U| \le \left(2 \sum_{v_i \ge 3} v_i - 4k\right) + p = 2n - (4k + 3p + 2q).$$
If $k \ge 1$, then $4k + 3p + 2q \ge 4$. If $k = 0$, then $2p + q = n \ge 3$; checking cases ($p = 0 \Rightarrow q \ge 3 \Rightarrow 2q \ge 6$; $p = 1 \Rightarrow q \ge 1 \Rightarrow 3p + 2q \ge 5$; $p \ge 2 \Rightarrow 3p \ge 6$) yields $4k + 3p + 2q \ge 4$. Thus $|E_U| \le 2n - 4$.

**(3) Maximum degree bound.** Suppose some vertex $p \in A$ has $d \ge 6$ neighbors $q_1, \dots, q_d$ in $U(A)$, listed in counterclockwise cyclic order around $p$ (distinct unit neighbors sit at distinct angles). Let $\theta_i \in (0, 2\pi)$ be the counterclockwise angle from $q_i - p$ to $q_{i+1} - p$ (indices mod $d$), with $\sum_{i=1}^d \theta_i = 2\pi$. If $\theta_i \in (0, \pi]$, the law of cosines gives
$$1 \le \|q_i - q_{i+1}\|^2 = 2 - 2\cos\theta_i \implies \cos\theta_i \le \frac{1}{2} \implies \theta_i \ge \frac{\pi}{3},$$
with equality iff $\|q_i - q_{i+1}\| = 1$ (forming a unit equilateral triangle $\{p, q_i, q_{i+1}\}$). If $\theta_i > \pi$, trivially $\theta_i > \frac{\pi}{3}$. Thus $2\pi = \sum_{i=1}^d \theta_i \ge \frac{\pi}{3} d$, forcing $d \le 6$; if $d = 6$, equality holds for every $i$, producing $6$ unit equilateral triangles sharing $p$. Hence, if $U(A)$ is triangle-free, $\Delta(U(A)) \le 5$. $\square$

---

## Theorem 3 (KKT Equilibrium Stress, MFCQ, and Exact Farkas Triangle-Locking Criterion)

Let $A = \{x_1, \dots, x_n\} \subset \mathbb{R}^2$ ($n \ge 2$) satisfy $\min_{i \neq j} \|x_i - x_j\| = 1$ and $D = \operatorname{diam}(A) \ge 1$. Write $a_e \in \mathbb{R}^{2n}$ for the vector defined by $a_e^\top v = (x_i - x_j) \cdot (v_i - v_j)$ for each unordered pair $e = \{i,j\}$ and $v = (v_1, \dots, v_n) \in (\mathbb{R}^2)^n$.

1. **(Equilibrium stress via MFCQ + KKT):** If $A$ is a **local minimizer** of $\operatorname{diam}(X)$ over all $X \in (\mathbb{R}^2)^n$ with $\|x_i - x_j\| \ge 1$ ($1 \le i < j \le n$), then there exist multipliers $\omega \in \mathbb{R}_{\ge 0}^{E_U}$ and $\mu \in \mathbb{R}_{\ge 0}^{E_M}$ such that
   $$\sum_{e \in E_M} \mu_e = 1, \qquad \sum_{e \in E_U} \omega_e = D^2,$$
   and for every vertex $i \in \{1, \dots, n\}$,
   $$\sum_{j:\,\{i,j\} \in E_U} \omega_{ij}(x_i - x_j) = \sum_{j:\,\{i,j\} \in E_M} \mu_{ij}(x_i - x_j).$$
   In particular, both $E_U^+ := \{e \in E_U : \omega_e > 0\}$ and $E_M^+ := \{e \in E_M : \mu_e > 0\}$ are non-empty (so $\min_{i \neq j} \|x_i - x_j\| = 1$ holds automatically at any local minimizer).

2. **(Interior stressed vertices):** Let $V(U^+) \subseteq A$ and $V(M^+) \subseteq A$ be the sets of vertices incident to at least one edge of $E_U^+$ and $E_M^+$, respectively. Under the equilibrium equations of part (1), every vertex $i \in V(U^+) \setminus V(M^+)$ lies in the relative interior of $\operatorname{conv}(N_{U^+}(i))$, and satisfies $\deg_{U^+}(i) \ge 2$. If $\deg_{U^+}(i) = 2$, its two neighbors in $U^+$ are collinear with $x_i$ on opposite sides, each at distance $1$ from $x_i$ (hence at distance $2$ from each other).

3. **(Exact Farkas Triangle-Locking Criterion):** *(Valid for any $A$ with $\min_{i \neq j} \|x_i - x_j\| = 1$ and $D \ge 1$, without assuming local minimality.)* Let $T$ be a unit equilateral triangle in $U(A)$ with edge set $E(T) \subseteq E_U$. The following are equivalent:
   - **(i)** There is **no** first-order feasible perturbation $v \in (\mathbb{R}^2)^n$ satisfying
     $$a_e^\top v \ge 0 \;\;(\forall e \in E_U), \qquad a_e^\top v \le 0 \;\;(\forall e \in E_M), \qquad \sum_{e \in E(T)} a_e^\top v > 0.$$
   - **(ii)** There exists a normalized equilibrium stress $(\bar{\omega}, \bar{\mu})$ satisfying the equations and normalization of part (1) such that $\bar{\omega}_e > 0$ for **all three** edges $e \in E(T)$.

### Proof

**(1) MFCQ and KKT.** The point $(X, D^2) \in \mathbb{R}^{2n} \times \mathbb{R}$ is a local minimizer of the smooth nonlinear program
$$\min_{(Y, t) \in \mathbb{R}^{2n} \times \mathbb{R}} t \quad \text{s.t.} \quad g_{ij}(Y, t) := 1 - \|y_i - y_j\|^2 \le 0, \quad h_{ij}(Y, t) := \|y_i - y_j\|^2 - t \le 0 \quad (1 \le i < j \le n).$$
Indeed, for any feasible $(Y, t)$ near $(X, D^2)$, $\|y_i - y_j\| \ge 1$ for all $i < j$ and $t \ge \operatorname{diam}(Y)^2 \ge \operatorname{diam}(X)^2 = D^2$.

The active constraints at $(X, D^2)$ are $g_e$ ($e \in E_U$) and $h_e$ ($e \in E_M$), with no equality constraints. To verify **MFCQ**, evaluate at the direction $(v, \tau) = (X, 3D^2)$:
- For every $e = \{i,j\} \in E_U$: $\nabla g_e(X, D^2) \cdot (X, 3D^2) = -2\|x_i - x_j\|^2 = -2 < 0$.
- For every $e = \{i,j\} \in E_M$: $\nabla h_e(X, D^2) \cdot (X, 3D^2) = 2\|x_i - x_j\|^2 - 3D^2 = -D^2 < 0$ (since $D \ge 1$).

By the KKT theorem, there exist $\omega_e \ge 0$ ($e \in E_U$) and $\mu_e \ge 0$ ($e \in E_M$) satisfying
$$\nabla_{(Y,t)} t + \sum_{e \in E_U} \omega_e \nabla g_e(X, D^2) + \sum_{e \in E_M} \mu_e \nabla h_e(X, D^2) = 0.$$
The $t$-coordinate gives $1 - \sum_{e \in E_M} \mu_e = 0$, so $\sum_{e \in E_M} \mu_e = 1$. Since $\nabla_Y g_e = -2a_e$ and $\nabla_Y h_e = 2a_e$, the $Y$-coordinate (divided by $2$) gives $\sum_{e \in E_U} \omega_e a_e = \sum_{e \in E_M} \mu_e a_e$, whose $i$-th $2$-vector block is
$$\sum_{j:\,\{i,j\} \in E_U} \omega_{ij}(x_i - x_j) = \sum_{j:\,\{i,j\} \in E_M} \mu_{ij}(x_i - x_j).$$
Taking the inner product with $X$ and using $a_e^\top X = \|x_i - x_j\|^2$ yields
$$\sum_{e \in E_U} \omega_e = \sum_{e \in E_U} \omega_e \cdot 1^2 = \sum_{e \in E_M} \mu_e \cdot D^2 = D^2 \ge 1 > 0.$$
Thus both $E_U^+$ and $E_M^+$ are non-empty.

**(2) Interior stressed vertices.** For $i \in V(U^+) \setminus V(M^+)$, $\sum_{j \in N_{U^+}(i)} \omega_{ij}(x_j - x_i) = 0$ with all $\omega_{ij} > 0$. Setting $W = \sum_{j \in N_{U^+}(i)} \omega_{ij} > 0$ expresses $x_i = \sum_{j \in N_{U^+}(i)} (\omega_{ij}/W) x_j$ as a strictly positive convex combination of $\{x_j : j \in N_{U^+}(i)\}$, so $x_i$ lies in the relative interior of $\operatorname{conv}(N_{U^+}(i))$. Since $x_j \neq x_i$ for all $j \in N_{U^+}(i)$, $\deg_{U^+}(i) \ge 2$. When $\deg_{U^+}(i) = 2$ with neighbors $j, k$, the equation $\omega_{ij}(x_j - x_i) + \omega_{ik}(x_k - x_i) = 0$ with $\|x_j - x_i\| = \|x_k - x_i\| = 1$ forces $\omega_{ij} = \omega_{ik}$ and $x_j - x_i = -(x_k - x_i)$, hence $\|x_j - x_k\| = 2$.

**(3) Exact Farkas Triangle-Locking Criterion.** Set $c_T := \sum_{e \in E(T)} a_e$, and let $B$ be the matrix with rows $-a_e^\top$ ($e \in E_U$) and $+a_e^\top$ ($e \in E_M$). Condition (i) states that $\{v \in \mathbb{R}^{2n} : Bv \le 0,\ c_T^\top v > 0\} = \emptyset$. By **Farkas' Lemma**, this holds iff there exist $\tilde{\omega} \in \mathbb{R}_{\ge 0}^{E_U}$ and $\mu \in \mathbb{R}_{\ge 0}^{E_M}$ with $B^\top(\tilde{\omega}, \mu) = c_T$, i.e.,
$$\sum_{e \in E_U} \omega_e a_e = \sum_{e \in E_M} \mu_e a_e, \qquad \omega_e := \tilde{\omega}_e + \mathbf{1}_{e \in E(T)}.$$
- **(i) $\Rightarrow$ (ii):** Inner product with $X$ gives $D^2 \sum_{e \in E_M} \mu_e = \sum_{e \in E_U} \omega_e \ge 3 > 0$, so $S := \sum_{e \in E_M} \mu_e > 0$. Setting $\bar{\omega} = \omega/S$ and $\bar{\mu} = \mu/S$ gives a normalized equilibrium stress with $\bar{\omega}_e \ge 1/S > 0$ for all $e \in E(T)$.
- **(ii) $\Rightarrow$ (i):** Given $(\bar{\omega}, \bar{\mu})$ with $\lambda := \min_{e \in E(T)} \bar{\omega}_e > 0$, set $\tilde{\omega}_e := \bar{\omega}_e/\lambda - \mathbf{1}_{e \in E(T)} \ge 0$ and $\mu_e := \bar{\mu}_e/\lambda \ge 0$. Then $B^\top(\tilde{\omega}, \mu) = c_T$, establishing (i) by Farkas' Lemma. $\square$

*(Remark: A single normalized equilibrium stress $(\bar{\omega}, \bar{\mu})$ strictly positive on every edge in $\bigcup_T E(T)$ satisfies Theorem 3(3) for every individual unit equilateral triangle $T$ simultaneously — and conversely, averaging per-triangle stresses produces such a single stress.)*

---

## Theorem 4 (Triangle-Free Upper Bounds for $n = 15$ and Exact `1+6+12` Packing for $n = 19$)

1. **(Closed-form triangle-free continuum for $n = 15$):** Let $R_{11} = \frac{1}{2\sin(\pi/11)} \approx 1.77473277$ and $\varepsilon_{\max} = \sqrt{2}(R_{11} - 1) - 1 \approx 0.09563759 > 0$. For every $\varepsilon \in (0, \varepsilon_{\max})$, the $15$-point set $A_\varepsilon = P_{11} \cup Q_\varepsilon$ consisting of a regular $11$-gon $P_{11}$ of side length $1$ centered at the origin and a square $Q_\varepsilon$ of side length $1 + \varepsilon$ centered at the origin (in any orientation) satisfies:
   - $|A_\varepsilon| = 15$ and $\min_{x \neq y \in A_\varepsilon} \|x - y\| = 1$,
   - $\operatorname{diam}(A_\varepsilon) = D_{11} := \frac{1}{2\sin(\pi/22)} \approx 3.51333709$, and
   - $U(A_\varepsilon) \cong C_{11} \sqcup \overline{K_4}$, which is **triangle-free** (girth $11 > 3$).

   Hence $D(15) \le \frac{1}{2\sin(\pi/22)} \approx 3.51333709$ (beating $D_{\mathrm{lat}}(15) = \sqrt{13} \approx 3.60555128$ by $> 0.0922$; note $\max \{|S| : S \subseteq \Lambda_{\triangle},\ \operatorname{diam}^2(S) \le 12\} = 13$ while the value $13$ achieves size $16$ by finite clique search inside the Jung ball of radius $2$).

2. **(Tighter verified numerical triangle-free witness for $n = 15$):** The explicit $15$-point configuration in `scripts/packings_data.json` (verified in 50-digit exact `Decimal.from_float` arithmetic by `scripts/audit_json.py`) satisfies:
   - $\min_{x \neq y} \|x - y\| = 1.00000000000100012\ldots \ge 1 + 10^{-12}$,
   - $\operatorname{diam}(A) = 3.492584959867515\ldots \le 3.4925850$,
   - after rescaling by $(\min d)^{-1}$ (so that exact $\min d = 1$), $\operatorname{diam} < 3.4925851 < 3.492586$, and
   - $\min_{\{i,j,k\}} \max(\|x_i-x_j\|, \|x_j-x_k\|, \|x_i-x_k\|) > 1.0636$ (attained at triple `(2, 7, 8)`).

   Hence $D(15) \le 3.492586$, and this witness contains no unit equilateral triangle even after arbitrary per-point Euclidean displacements of norm $\le 0.03$ (since $1.0636 - 2(0.03) = 1.0036 > 1$).

   *(Note on tolerances: on the raw IEEE-754 floats for $n = 15$, the exact graph counts are $|E_U| = 0$ and $|E_M| = 1$; with extraction tolerance $10^{-4}$ used in the table below, both counts are $|E_U| = 20$ and $|E_M| = 8$.)*

3. **(Exact closed-form `1 + 6 + 12` packing for $n = 19$):** Let $R_{12} = \frac{1}{2\sin(\pi/12)} = \frac{\sqrt{6}+\sqrt{2}}{2} \approx 1.93185165$. Place $1$ point at the origin, $6$ points at $(\cos\frac{k\pi}{3}, \sin\frac{k\pi}{3})$ ($0 \le k \le 5$), and $12$ points at $R_{12}(\cos(\frac{\pi}{12} + \frac{m\pi}{6}), \sin(\frac{\pi}{12} + \frac{m\pi}{6}))$ ($0 \le m \le 11$). Since $R_{12}\sin(\frac{\pi}{12}) = \frac{1}{2}$ and $R_{12}\cos(\frac{\pi}{12}) - 1 = \frac{\cot(\pi/12)}{2} - 1 = \frac{\sqrt{3}}{2}$, each inner vertex sits at exact distance $\sqrt{(\frac{\sqrt{3}}{2})^2 + (\frac{1}{2})^2} = 1$ from its two flanking outer vertices, all other inter-ring distances are strictly $> 1$, and the outer $12$-gon has side length $1$ and diameter $2R_{12} = \frac{1}{\sin(\pi/12)} = \sqrt{6} + \sqrt{2} \approx 3.86370331$. Hence $D(19) \le \sqrt{6} + \sqrt{2} < 4 = D_{\mathrm{lat}}(19)$.

### Proof of Part (1)

For two vertices of $P_{11} = \{R_{11}(\cos\frac{2\pi k}{11}, \sin\frac{2\pi k}{11}) : 0 \le k \le 10\}$ with index difference $j \in \{1, \dots, 10\}$, the Euclidean distance is $d_j = 2R_{11}\sin(\frac{\pi j}{11}) = \frac{\sin(\pi j/11)}{\sin(\pi/11)}$. By $\sin(\pi - x) = \sin x$ and strict monotonicity of $\sin$ on $[0, \pi/2]$, $\sin(\pi j/11) > \sin(\pi/11)$ for all $2 \le j \le 9$, so the minimum $d_1 = d_{10} = 1$ is attained exclusively along the $11$-cycle $C_{11}$, and the maximum is attained at $j \in \{5, 6\}$:
$$D_{11} := \frac{\sin(5\pi/11)}{\sin(\pi/11)} = \frac{\cos(\pi/22)}{2\sin(\pi/22)\cos(\pi/22)} = \frac{1}{2\sin(\pi/22)}.$$

Using $\sin x < x$ ($x > 0$) and $\pi < 3.15$, we have $\sin(\pi/11) < 3.15/11 < 0.2864$, so $R_{11} > 1/0.5728 > 1.7458 > 1.7072 > 1 + 1/\sqrt{2}$, proving $\varepsilon_{\max} = \sqrt{2}(R_{11}-1) - 1 > 0$.

For any $\varepsilon \in (0, \varepsilon_{\max})$, every $q \in Q_\varepsilon$ satisfies $\|q\| = \frac{1+\varepsilon}{\sqrt{2}} < R_{11} - 1$. Therefore:
- Distinct $q_1, q_2 \in Q_\varepsilon$ satisfy $1 < 1 + \varepsilon \le \|q_1 - q_2\| \le \sqrt{2}(1 + \varepsilon) < 2R_{11} - 2$.
- Any $p \in P_{11}$ and $q \in Q_\varepsilon$ satisfy $\|p - q\| \ge R_{11} - \|q\| > 1$ (in particular $P_{11} \cap Q_\varepsilon = \emptyset$, so $|A_\varepsilon| = 15$) and $\|p - q\| \le R_{11} + \|q\| < 2R_{11} - 1$.
- Using $1 - \cos x = 2\sin^2(x/2) \le x^2/2$ and $\sin x \ge x - x^3/6 > 0$ for $x = \pi/11$:
  $$2R_{11} - D_{11} = \frac{1 - \cos(\pi/22)}{\sin(\pi/11)} \le \frac{(\pi/22)^2 / 2}{\pi/11 - (\pi/11)^3/6} = \frac{\pi/88}{1 - \pi^2/726} < \frac{0.036}{0.98} < 1,$$
  so $2R_{11} - 2 < 2R_{11} - 1 < D_{11}$.

Hence all pairwise distances lie in $[1, D_{11}]$, $U(A_\varepsilon) \cong C_{11} \sqcup \overline{K_4}$ (triangle-free since $\operatorname{girth}(C_{11}) = 11 > 3$), and $\operatorname{diam}(A_\varepsilon) = D_{11}$. $\square$

---

## Numerical Equilibrium Stress & Rank Diagnostics (`scripts/verify_claims.py`, `scripts/audit_json.py`)

For $n \in \{4, 5, 7, 15, 19, 37\}$, the scripts extract near-unit and near-diameter edges with tolerance $10^{-4}$ (and explicitly flag that these are **numerical** approximate KKT solutions rather than exact interval-arithmetic rigidity proofs). Independent SVD confirms $\operatorname{rank}(A_{\mathrm{pos}}) = 2n - 3$ on the positively stressed edges for all six configurations, and for $n \in \{7, 19, 37\}$ a single numerical stress is strictly positive on every triangle edge simultaneously.

| $n$ | Configuration | $D$ | $D_{\mathrm{lat}}$ | Oler LB | $|E_U|$* | $|E_M|$* | $\#T$* | $\sum \bar{\omega}_e - D^2$ | $\min_{e \in \bigcup E(T)} \bar{\omega}_e$ | $\operatorname{rank}(A_{\mathrm{pos}})$ | KKT eq. residual |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | Unit square (exact) | 1.414214 | 1.732051 | 1.14842 | 4 | 2 | 0 | $-4.44 \times 10^{-16}$ | — | $5/5$ | $0.00$ |
| 5 | Regular pentagon | 1.618034 | 2.000000 | 1.40568 | 5 | 5 | 0 | $+4.44 \times 10^{-16}$ | — | $7/7$ | $2.78 \times 10^{-16}$ |
| 7 | Centered hexagon (exact) | 2.000000 | 2.000000 | 1.84800 | 12 | 3 | 6 | $-4.89 \times 10^{-15}$ | 0.333333 | $11/11$ | $9.71 \times 10^{-16}$ |
| 15 | Certified triangle-free | 3.492585 | 3.605551 | 3.15731 | 20 | 8 | 0 | $-2.45 \times 10^{-11}$ | — | $27/27$ | $1.78 \times 10^{-15}$ |
| 19 | `1+6+12` curved ring | 3.863703 | 4.000000 | 3.67246 | 36 | 6 | 12 | $-3.55 \times 10^{-15}$ | 0.375904 | $35/35$ | $5.44 \times 10^{-15}$ |
| 37 | `1+6+12+18` curved ring | 5.758770 | 6.000000 | 5.49367 | 72 | 9 | 18 | $-6.67 \times 10^{-11}$ | 0.340464 | $71/71$ | $3.58 \times 10^{-14}$ |

*\*Extracted with tolerance $10^{-4}$ for numerical analysis. For $n = 15$ and $n = 37$, the stored floats are scaled upward by $1 + 10^{-12}$ so $\min d > 1$ strictly, which produces the $\sim 10^{-11}$ gap in $\sum \bar{\omega}_e - D^2$. Global optimality of $D(n)$ is not claimed for $n = 15, 19, 37$; exact closed-form configurations establish rigorous upper bounds for $n = 4, 5, 7, 15, 19$, and exact 50-digit Decimal arithmetic certifies $D(15) \le 3.492586$.*

---

## Section 5: Formal Blocker Analysis for the Full Asymptotic Conjecture

1. **Obstruction to a Proof (YES for all large $n$):**
   - **Soft vs. exact distances:** Theorem 1 determines $D(n)$ only up to an additive $O(1)$ term (asymptotic gap $\frac{2}{\sqrt{3}} + \frac{\sqrt{3}}{2} \approx 2.0207$, corresponding to $O(\sqrt{n})$ area slack). Scaling $\Lambda_{\triangle}$ by $1 + c n^{-1/2}$ ($c > 0$) yields $|E_U| = 0$ (strictly triangle-free) while changing diameter by only $+O(1)$ — illustrating heuristically why **no density, Euler (Theorem 2), or KKT equilibrium-stress bound (Theorem 3) alone rules out exact separation $\ge 1 + \varepsilon$ across the bulk** inside a sparse, triangle-free stressed boundary skeleton.
   - **Non-optimality of pure lattice crops:** Verified constructions prove that pure lattice crops are strictly suboptimal for $n = 4, 5, 6, 8, 9, 15, 19$ (and numerically for $n = 37$, saving $0.2412$ over $D_{\mathrm{lat}}(37) = 6$, and others in `RESEARCH.md`). Thus any proof cannot assume global minimizers are subsets of $\Lambda_{\triangle}$.

2. **Obstruction to a Disproof (NO for infinitely many $n$):**
   - **Global optimality certification gap:** Exhibiting a triangle-free family $\{A_n\}_{n \in S}$ for an infinite set $S \subset \mathbb{N}$ requires proving $D(n) \ge \operatorname{diam}(A_n)$ for all $n \in S$, whereas the $O(1)$ term in $D(n) - \sqrt{\frac{2\sqrt{3}}{\pi} n}$ is unknown.
   - **Failure of odd-polygon + lattice family for large $n$:** Placing a regular $(2k+1)$-gon of side $1$ (radius $R$) around a triangular-lattice disk of radius $R - h$ yields $\frac{2\pi}{\sqrt{3}} R^2 + 2\pi(1 - \frac{2h}{\sqrt{3}}) R + O(R^{2/3})$ points (with vertex clearance requiring $h \ge 1$, while midpoint clearance alone requires $h \ge \frac{\sqrt{3}}{2}$). At $m = 21$ ($D_{21} \approx 6.6907$), greedy lattice packing with pairwise diameter $\le D_{21}$ already reaches $\ge 45$ points (vs $43$ for the `21-gon + 22` crop); at $m = 101$ ($D_{101} \approx 32.1506$), it reaches $\ge 945$ points (vs $936$, deficit $\le -9$).
   - **Failure of first-order triangle-breaking surgery:** In our LP experiments (`RESEARCH.md`), candidate optima with $\#T \ge 1$ had all unit equilateral triangles first-order stress-locked (`lockT = #T`), ruling out naive first-order perturbation schemes (second-order flexes are additionally constrained whenever $\operatorname{rank}(A_{\mathrm{pos}}) = 2n - 3$, as checked numerically for $n = 7, 19, 37$).

---

## References
- **[Er94b]** P. Erdős, *Some problems in number theory, combinatorics and combinatorial geometry*, Math. Pannon. 5 (1994), 261–269.
- **[BeFo99]** A. Bezdek and F. Fodor, *Minimal diameter of certain sets in the plane*, J. Combin. Theory Ser. A 85 (1999), 105–111.
- **[Ol61]** N. Oler, *An inequality in the geometry of numbers*, Acta Math. 105 (1961), 19–48.
- **Formal Conjectures (Google DeepMind):** `FormalConjectures/ErdosProblems/99.lean`.
