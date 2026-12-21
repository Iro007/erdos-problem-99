"""Numerical checks for formal/Barrier.md. No optimality inference."""
from math import cos, sin, sqrt, pi, floor, isclose

h = sqrt(3)/2
for m in (51, 101, 501, 1001, 5001, 10001):
    R = 1/(2*sin(pi/m))
    r, s = R-1-1/R, 1+1/R**2
    D = 2*R*cos(pi/(2*m))
    n = m+floor(pi*r*r/(h*s*s))
    gap = D-2*sqrt(n*h/pi)
    assert R+r < D and gap > 0 and R-r > 1 and s > 1
    z = [R*complex(cos(2*pi*i/m),sin(2*pi*i/m)) for i in range(m)]
    v = [complex(cos(i),sin(2*i))+p/R for i,p in enumerate(z)]
    dot = lambda a,b: (a.conjugate()*b).real
    radial = sum(map(dot,z,v))
    for j in (1,(m-1)//2):
        total = sum(dot(z[i]-z[(i+j)%m],v[i]-v[(i+j)%m]) for i in range(m))
        assert isclose(total,4*sin(pi*j/m)**2*radial,rel_tol=1e-8)
    print(m,n,round(gap,7),round(gap-2*(1-h),7))
