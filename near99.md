# A quantitative near-triangle estimate for problem 99

Write R=1/√3, a=π/6, h=√3/2, f(t)=t−sin(2t)/2, q(t)=f(t)/t with q(0)=0.
For 0<e≤0.1 set b=acos((1+e)/(2R)), c=R² a(q(a)−q(b)).
For any n≥3 planar points of separation at least one and diameter D, put
B=π(D+2R)²/4−nh. There are at least

    2n−B/c

distinct triples with all sides in [1,1+e].

Proof. Around each point take a disk of radius R, retaining its Voronoi portion.
A neighbor at distance d<2R cuts off a cap of half-angle t=acos(d/(2R))≤a
and area R² f(t). Cap interiors have disjoint angular intervals. Indeed a ray
in two open intervals would end on the circle strictly within distance R of
two neighbors. Of the three centers seen from that endpoint two have angular
separation at most 120 degrees, thus distance strictly below one by the cosine
law (a coincident endpoint also contradicts separation).

Consequently the half-angles sum to at most π. The function q increases
strictly since f(0)=0 and f' is strictly increasing on [0,a]. If k neighbors are within 1+e,
their half-angles sum to at most ka. Total removed area is therefore at most
R²(πq(b)+ka(q(a)−q(b))). Since πR²(1−q(a))=h, retained area is at least
h+c(6−k). Summing and applying the planar isodiametric inequality to the union
gives B≥c(6n−2m), where m counts pairs within 1+e.

These m segments form a plane graph. At a crossing the convex quadrilateral
has an angle ≥90 degrees, forcing a diagonal of length at least √2.
No segment contains a third center. For each connected component of order
s≥3 with l edges, counting face boundary walks gives at least 2l−4s+8
triangular faces (every other walk has length ≥4). A length-one walk would require a loop and a length-two face would require parallel edges or an isolated edge component (both endpoints of the bridge have degree one). Each triangular cycle encloses only one bounded triangular face at most, by uniqueness of its interior. Discard the outer face
to avoid double counting. Components of order one or two trivially supply
at least 2l−4s triples. Summation proves the assertion.

For a minimizer D≤2√(nh/π) by averaging translates of the unit triangular
lattice over a fundamental cell inside a disk of area nh (expected count n).
Thus B≤2R√(πnh)+πR². Since c/e tends to R² a q'(a)/(2R sin a)>0,
even e=K/√n yields linearly many triples for sufficiently large fixed K and sufficiently large n (n≥100K² for the tolerance restriction).

Barrier. For arbitrarily small positive δ a rhombic lattice with unit
generators at angle π/3+δ has only four unit neighbors and no unit triangles (color by parity of the sum of lattice coordinates).
Indeed opposite-sign nonzero coefficients of absolute values i,j give
squared norm (i−j)²+2ij(1−cos(angle))>1, and same signs are immediate
for δ<π/6. Translation averaging gives the same diameter upper bound with
h replaced by sin(π/3+δ), arbitrarily close to the original bound for each n.
Thus even the averaged bound with any positive slack cannot force exactness.
This does not show global optimality of those patches.

## Scope and reproducibility

Ignacio Rosales • 20 December 2026 • AI-assisted research note

The question is whether every minimum-diameter unit-separated set for all
sufficiently large n contains a triple with all distances exactly one.
Here the tolerance is positive. The proof uses the classical planar
isodiametric inequality. In the averaging step we translate the lattice
uniformly modulo its fundamental cell and count points inside a fixed disk.
If more than n occur, keep any n for the separation-at-least-one problem, whose minimizer necessarily has minimum one by scaling.

Run `python scripts/near99.py` from the repository root with Python 3.10+.
The final disk experiment counts horizontal unit bases and their two
possible apices by intersecting integer row intervals. Each elementary
triangle has exactly one such base. Floating point comparisons are checks
only. No claim of priority or of global optimality for the test sets is made.

- [Problem and prize listing](https://erdosproblemaday.com/problem/99)
- [Related work on stresses and rigidity](https://doi.org/10.5281/zenodo.22768362)


