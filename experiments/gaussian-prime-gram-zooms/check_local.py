"""Check the finite inversion, Haar integrals and CSV independently."""
from fractions import Fraction as F
from itertools import product
from math import pi, sqrt, log, exp
from collections import Counter
from scipy.integrate import quad
from scipy.special import gammaln, digamma
import numpy as np
import pandas as pd
from local_det import decode, bits, V0, TILT

def trial(n):
    powers=Counter()
    for p in range(2,41):
        while n%p==0:
            powers[p]+=1
            n//=p
    assert n==1
    return powers

def test():
    sites=[(2,1),(3,2),(4,1),(5,2),(6,1)]
    nums={a*a+b*b:tuple(trial(4*a*b).elements()) for a,b in sites}
    for weights in product(range(4),repeat=len(sites)):
        D=F(1)
        for (a,b),n in zip(sites,weights):
            p=a*a+b*b
            D*=(2-2*F(a**4-6*a*a*b*b+b**4,p*p))**n
        ex=trial(D.numerator)
        ex.subtract(trial(D.denominator))
        assert all(k%2==0 for k in ex.values())
        found=decode({p:k//2 for p,k in ex.items() if k},nums)
        assert found=={p:h for p,h in zip(nums,weights) if h}
    # Independent integral and log-gamma evaluations of the information.
    for q in [.002,.05,.2,TILT/sqrt(V0)]:
        k=gammaln(1-q)-2*gammaln(1-q/2)
        j=q*(digamma(1-q/2)-digamma(1-q))-k
        assert abs(j/log(2)-bits(q))<2e-14
        def likelihood(t):
            return -q*log(2*np.sin(pi*t/2))-k
        for f,goal in [(lambda t:exp(likelihood(t)),1.),
                       (lambda t:exp(likelihood(t))*likelihood(t),j)]:
            v,e=quad(f,0.,1.,epsabs=1e-11,epsrel=1e-11,limit=200)
            assert abs(v-goal)<1e-9 and e<1e-9
    df=pd.read_csv('local_det.csv')
    ref=pd.read_csv('angular_clouds.csv')
    assert len(df)==6*385
    for a,b in [('cloud','cloud'),('block','block'),('zoom','zoom'),('split_hits','split'),
                ('split_norms','distinct_split'),('decoded_norms','distinct_split')]:
        np.testing.assert_array_equal(df[a],ref[b])
    np.testing.assert_allclose(df.limit_sd.fillna(0)**2,
            (ref.variance*250000**2-ref.ramified**2)*(2*V0),rtol=2e-9,atol=.003)
    valid=df.split_norms>0
    assert df.bits_at_quarter_sd.isna().equals(~valid)
    assert (df.loc[valid,'limit_excess']>0).all()
    assert (df.loc[valid,'limit_excess']<=8.40000001).all()
    assert (df.denominator_primes<=df.split_norms).all()
    assert (df.loc[valid,'bits_at_quarter_sd']>TILT**2/(2*log(2))).all()
    print('1024 exact rational round trips, four Haar checks and all 2310 table rows passed.')
    print('Nonempty, prime entries, hidden, rows with cancellation, unique maximum')
    print(sum(valid),sum(df.split_norms),sum(df.split_norms-df.denominator_primes),
          sum(df.denominator_primes<df.split_norms),sum(df.max_ties==1))
if __name__=='__main__':
    test()
