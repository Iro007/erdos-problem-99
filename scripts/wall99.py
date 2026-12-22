"""Check a local obstruction for the bisector test, not global optimality."""
from math import sin, cos, pi, sqrt, hypot
for q in (12, 20, 50, 100, 1000, 10000):
    a = pi/q
    R = 1/(2*sin(a))
    d = 2*sin(a)
    gap = 1/q**2
    r = R*cos(a)-sqrt((1+gap)**2-0.25)
    # Choose every other side and place a blocker on its inward perpendicular.
    # All distances reduce to these cases by rotational and mirror symmetry.
    def dist(t):
        return hypot((R-t)*cos(a)-r,(R-t)*sin(a))
    assert 0 < r < R*cos(a)
    if q == 12:
        assert 2*r*sin(2*a)<1
        print(q, "excluded: interior sites too close")
        continue
    assert 2*r*sin(2*a)>1
    assert abs(dist(0)-(1+gap)) < 1e-10
    assert dist(d)<1 and dist(1)<1
    assert q*gap < 2*pi
    print(q, gap, dist(d), dist(1))
