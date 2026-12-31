"""Independent finite quadrature and exact Gaussian-integer checks."""
from angular_noise import coefficients
import numpy as np
from itertools import combinations
import csv

def orthogonal_parts(r,w):
    # Eight uniform angles integrate all cosine polynomials up to degree six.
    u=np.cos(np.arange(8)*np.pi/4)
    X=np.meshgrid(np.array([-r,r]),*(v*u for v in w),indexing='ij')
    Z=sum(X)**3
    m=Z.ndim
    parts={():Z.mean()}
    total=np.zeros(4)
    for k in (1,2,3):
        for S in combinations(range(m),k):
            v=Z.mean(axis=tuple(i for i in range(m) if i not in S),keepdims=True)
            for l in range(k):
                for T in combinations(S,l): v=v-parts[T]
            parts[S]=v
            total[k]+=np.mean(v**2)
    np.testing.assert_allclose(Z,sum(parts.values()),atol=1e-9)
    np.testing.assert_allclose(total[2:]*16,coefficients(r,w),atol=1e-8)

def mul(x,y):
    a,b=x;c,d=y
    return (a*c-b*d,a*d+b*c)
def val(z,g):
    a,b=z;c,d=g
    N=c*c+d*d
    assert a or b
    v=0
    while (a*c+b*d)%N==0 and (b*c-a*d)%N==0:
        v+=1
        a,b=(a*c+b*d)//N,(b*c-a*d)//N
    return v
def poly(g,x,y):
    a,b=mul(g,g)
    c,d=mul((a,b),g)
    return x*a+y*c,x*b+y*d

def run():
    for r,w in [(1,[1,1]),(2,[3,4,5]),(0,[3,7]),(3,[11]),(0,[1,1,1,1])]:
        orthogonal_parts(r,w)
    checked=0
    with open('angular_chaos.csv') as f:
        for row in csv.DictReader(f):
            x,y=int(row['A2']),int(row['A3'])
            for g in ((1,1),(2,1),(3,0)):
                prev=(1,0)
                for r in (1,2,3):
                    z=mul(prev,g)
                    v=poly(z,x,y)
                    w=mul(mul(g,g),poly(prev,x,y))
                    diff=v[0]-w[0],v[1]-w[1]
                    if y:
                        assert val(diff,g)==3*r-1+val((y,0),g)
                        checked+=1
                    else: assert diff==(0,0)
                    prev=z
    print('Exact nonzero Gaussian valuation comparisons',checked)
if __name__=='__main__':
    run()
