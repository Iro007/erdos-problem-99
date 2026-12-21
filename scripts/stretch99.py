"""Exact squared distances for the stretched triangular lattice obstruction."""
from math import isqrt
from itertools import combinations

def check(n):
    # (a,b) represents (a+b/2, sqrt(3)*(1+1/n)*b/2).
    k = isqrt(n-1)+1
    points = [(i%k,i//k) for i in range(n)]
    scale = 4*n*n
    def sq(x,y):
        a,b = x[0]-y[0], x[1]-y[1]
        return n*n*(2*a+b)**2 + 3*(n+1)**2*b*b
    assert 3 <= n
    for x,y in combinations(points,2):
        d = sq(x,y)
        assert d >= scale
        if d == scale:
            assert x[1] == y[1] and abs(x[0]-y[0]) == 1
            assert (x[0]-y[0]) % 2 == 1  # bipartite unit graph
    assert sq(points[0], points[1]) == scale
    for x,y in combinations((points[0],points[1],points[k]),2):
        assert sq(x,y) <= 4*(n+1)**2
    return n

if __name__ == '__main__':
    print('Verified exact arithmetic through n =', max(check(n) for n in range(3,201)))
