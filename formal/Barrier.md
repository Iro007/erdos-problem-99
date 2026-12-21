# Limits of the first-order criterion for Erdős 99

For infinitely many n there are unit-separated triangle-free examples
(no unit equilateral triangle) satisfying the no-motion conclusion of
the first-order test and having diameter

    2 sqrt(n h / π) + 2(1-h) + O(1/√n),    h = √3/2.

This is an obstruction to that test, not a counterexample to #99.
Here is an elementary construction, with no priority claim.

Take odd m ≥ 11 tending to infinity. Put a regular unit-side m-gon at the
origin, of circumradius R = 1/(2 sin(π/m)). Set r = R-1-1/R and
s = 1+1/R². Add exactly floor(π r²/(h s²)) sites from a translate
of the triangular lattice of spacing s inside the closed radius-r disk.
Discard any excess sites. A translate with at least this count exists by integrating its site count over a fundamental
cell and dividing by the cell area h s².

The only contacts are consecutive polygon vertices: interior distances
are at least s, and mixed distances at least R-r>1. The diameter is
D = 2R cos(π/(2m)), realized exactly on the polygon chords of step
k=(m-1)/2 for large m, since 2R-D = O(1/R) and every other pair
involving an interior point has distance at most R+r.
Indeed the chord 2R sin(πj/m) strictly increases over 1 ≤ j ≤ k, using the shorter cyclic separation j. The contact graph is a cycle and isolated vertices, hence triangle-free.

Write p_i for the polygon vertices, v_i for any proposed velocities,
and use indices modulo m. Reindexing gives for j=1,k

    Σ_i ⟨p_i-p_{i+j},v_i-v_{i+j}⟩
       = Σ_i ⟨2p_i-p_{i+j}-p_{i-j},v_i⟩
       = 4 sin²(π j/m) Σ_i ⟨p_i,v_i⟩.

The same scalar sum therefore controls both signs. Nonnegative
derivatives on all contacts rule out strictly negative derivatives
on all diameter pairs, regardless of the interior velocities.

Finally m=2πR+O(1/R), so n=m+floor(π r²/(h s²)) equals
πR²/h - 2π(1-h)R/h + O(1). Taking the square root gives the
displayed estimate. Since 2(1-h)>0, translation averaging at unit
spacing gives a strictly better competitor for large m. A subset of
n sites with minimum above one may be scaled down. Thus global
optimality is genuinely missing. This argument only concerns first
derivatives; it makes no claim of local minimality or rigidity against
other motions.
