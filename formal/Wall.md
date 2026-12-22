# A necessary boundary clearance budget for problem 99

Assume a convex polygon K of diameter D has q unit sides and vertex
set W. Let A consist of W and finitely many interior points, with no
unit contacts other than the sides and minimum separation one. Assume
global minimum diameter among sets of its cardinality and assume
Threshold.Peels K (A.erase v) for every vertex v. These are conditional
hypotheses. See Vasily Psykovsky, DOI 10.5281/zenodo.25114621, Part III,
for the finite capacity argument and the ordered-wall criterion.

For each v write κ_v for its exterior turning angle. Let u_v be the
inward unit angle bisector and d_v = 2 sin(κ_v/2). Assume the ray
v+t u_v remains in K for some t>d_v (hence for all smaller positive t).
Assume all nonadjacent vertices are farther than 1+d_v from v.

Then there is an interior site y_v with

    0 < dist(v,y_v) - 1 ≤ d_v ≤ κ_v.

In particular the sum over the wall of the minimum interior excesses
is at most 2π. For each L>1 at least (1-1/L)q distinct wall-interior
pairs have distances in (1,1+2πL/q]. These are actual pairs, not
necessarily distinct interior endpoints.

Proof. After deleting v, every x in K must be within distance one of
a remaining site. Otherwise use the strict singleton {x} as the protected
set in Threshold.strip_contacts and peel the remaining sites. This
gives n strictly separated sites in K, contrary to critical_capacity.

For either neighbor w we have ⟨w-v,u_v⟩=sin(κ_v/2). Thus the squared
distance from v+t u_v to w is 1+t(t-d_v), greater than one for t>d_v.
For t sufficiently close to d_v from above, all nonadjacent vertices
are also farther than one by the finite strict margin and the triangle
inequality. Therefore some interior site lies within one of v+t u_v.
Its distance from v is at most 1+t. The minimum of the finitely many
interior distances is consequently at most 1+d_v, and is strictly
greater than one by hypothesis. Sum using total turning 2π and apply
the counting form of Markov's inequality.

This is a necessary condition, not an exclusion. Positive excesses
on a finite configuration have no uniform positive lower bound across
sizes. The Peels and ray hypotheses have not been derived here from
the original conjecture. The trigonometry and summation are informal.

## Removing the auxiliary geometric assumptions for a weaker conclusion

Suppose instead only that K is a strictly convex unit-sided polygon
(all interior angles less than π) with q≥4, all interior angles at
least π/2, and A is a global minimizer consisting of its vertices and
strictly separated interior sites with no contacts to the wall. Assume
no nonside wall contacts. Then at each vertex v there is some nonunit
pair incident to v with excess at most d_v. The other endpoint may be
another vertex. The sum of minimum nonunit excesses is at most 2π,
and at least (1-1/L)q/2 distinct such pairs meet the previous cutoff.

Indeed diam K equals diam A by convexity of the norm. Peeling after
deleting v is automatic. In any nonempty subset of the remaining
sites, choose an isolated site if present and any different anchor in
K. Otherwise choose an endpoint x of a path in the surviving cycle
with unique contact y, and use as anchor the other original neighbor
of x. The nonacute angle gives ⟨x-y,anchor-x⟩ ≥ 0 as required.

If the inward bisector reaches beyond d_v, the preceding proof works
with the minimum over all sites other than v and its two neighbors.
Otherwise it exits K through a nonincident edge at distance at most
d_v. At least one endpoint of this unit edge is not adjacent to v
because q≥4. That endpoint is at distance at most 1+d_v from v and
strictly beyond one. Counting an unordered pair at most twice proves
the claimed factor of one half.

## Why the bisector bound alone is insufficient

For large even q, use a regular unit q-gon of circumradius R and put
a site below the midpoint of every other side, on the radial line at
radius r = R cos(π/q) − √((1+q⁻²)²−1/4). The nearest two vertices
are the endpoints, at distance 1+q⁻². Neighboring sites are separated
by 2r sin(2π/q), tending to 2. Every vertex has a paired site.
For inward radial displacement t the squared distance to that site is
(1+q⁻²)² − 2t(R−r cos(π/q)) + t². At t = 2 sin(π/q) it is below
one for large q since R−r cos(π/q) tends to √3/2. At t=1 its limit
is 2−√3 < 1. Convexity covers the interval between. Thus the small
bisector moves are blocked even with positive excess at every vertex.
This sparse example is not claimed optimal or to satisfy full coverage.
See scripts/wall99.py for numerical controls including failure at q=12.
