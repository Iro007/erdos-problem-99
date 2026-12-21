import json, math as M
from pathlib import Path
R=1/M.sqrt(3)
a=M.pi/6
def q(t): return 1-M.sin(2*t)/(2*t)
for p in json.loads((Path(__file__).parent/'packings_data.json').read_text())['packings'].values():
    X=p['points']
    d=[M.dist(x,y) for i,x in enumerate(X) for y in X[:i]]
    n=len(X)
    B=M.pi*(max(d)/min(d)+2*R)**2/4-n*M.sqrt(3)/2
    for e in (.01,.05,.1):
        c=R**2*a*(q(a)-q(M.acos((1+e)/(2*R))))
        m=sum(x<=min(d)*(1+e) for x in d)
        assert B>=c*(6*n-2*m)-1e-9
    print(n,m,round(2*n-B/c,2))

# Centered triangular lattice hexagon, radius k lattice steps.
# Six sectors of k² elementary faces each. No other triangles below sqrt(3).
for k in (100,1000,10000):
    n=1+3*k*(k+1)
    B=M.pi*(k+R)**2-n*M.sqrt(3)/2
    lower=2*n-B/c
    assert lower<=6*k*k
    print('hexagon',n,lower,6*k*k)
# Instead use square-root scale tolerance and the universal minimizer bound.
for n in (10**6,10**8,10**10):
    e=100/M.sqrt(n)
    c=R**2*a*(q(a)-q(M.acos((1+e)/(2*R))))
    B=2*R*M.sqrt(M.pi*n*M.sqrt(3)/2)+M.pi*R**2
    print('minimizer bound per point',n,2-B/(n*c))
# Disk patch. Integer coordinates (i,j), norm squared i*i+i*j+j*j.
for k in (100,1000,10000):
    rows={}
    for j in range(-2*k,2*k+1):
        s=4*k*k-3*j*j
        if s>=0:
            r=M.isqrt(s)
            rows[j]=(-((r+j)//2),(r-j)//2)
    n=sum(v-u+1 for u,v in rows.values())
    T=0
    for j,(u,v) in rows.items():
        for t in (-1,1):
            if j+t in rows:
                x,y=rows[j+t]
                shift=int(t<0)
                T+=max(0,min(v-1,y-shift)-max(u,x-shift)+1)
    e=.1
    c=R**2*a*(q(a)-q(M.acos((1+e)/(2*R))))
    lower=2*n-(M.pi*(k+R)**2-n*M.sqrt(3)/2)/c
    assert 0<lower<=T
    print('disk',n,lower,T)

