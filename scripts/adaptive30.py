"""Exact arithmetic checks for adaptive30.md. Run with Python 3."""
from fractions import Fraction as F
from itertools import product

cut = F(9,25)
a2 = F(3,4)
assert (cut + F(1,2))**2 < a2
assert 2*cut-cut**2 > F(3,4)**2
assert (1+cut)**2 < 4*a2
assert F(3,4)**2 < a2
# Every finite sign string has at most one more rise than fall.
for n in range(1,15):
    for signs in product([0,1], repeat=n):
        changes = [b-a for a,b in zip(signs, signs[1:])]
        assert changes.count(1) <= changes.count(-1)+1
print("adaptive30: exact inequalities and finite sign checks passed")
