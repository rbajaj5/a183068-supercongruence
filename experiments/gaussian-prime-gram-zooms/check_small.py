"""Independent numerical check for four split primes with Gauss-Jacobi quadrature."""
from csv import DictReader
from math import gamma,pi,prod,sqrt
import numpy as np
from scipy.special import roots_jacobi

def stick(weights,gap,order=12):
    # Integrate with successive independent beta variables on the simplex.
    n=len(weights)
    t=np.array(1.); f=np.array(1.)
    for i,w in enumerate(weights):
        nodes,probs=roots_jacobi(order,(n-i-1)/2,-.5)
        beta=(nodes+1)/2
        probs/=probs.sum()
        f=f[...,None]*probs/np.sqrt(1-gap*t[...,None]*beta/(2*w))
        t=t[...,None]*(1-beta)
    return f.sum()*(gap/(2*pi))**(n/2)/(gamma(n/2+1)*sqrt(prod(weights)))

def run():
    with open('small_deviation.csv') as f:
        for r in DictReader(f):
            w={int(p):int(v) for p,v in (t.split(':') for t in r['prime_weights'].split())}
            gap=sum(w.values())-int(r['ramified'])
            assert w[5]>5*gap and gap==int(r['gap'])
            if len(w)==4:
                v=stick(list(w.values()),gap)
                assert float(r['disagreement_lower'])*(1-1e-13)<=v<=float(r['disagreement_upper'])*(1+1e-13)
                print('Four-mode quadrature',r['block'],v)
if __name__=='__main__':
    run()
