"""Exact inversion of Gaussian split-prime determinants and the limiting log law.

Requires the arrays made by run.sh, run_tails.sh and run_ising.sh.
Represent rationals as signed prime exponents using the finite grid table.
"""
from collections import Counter
from heapq import heapify, heappush, heappop
import numpy as np
import pandas as pd
from scipy.special import zeta
from grids import s, J, sieve
from angular_family import collect

V0 = np.pi**2/12
TILT = 0.25
orders = np.arange(2, 39)
coeff = (1.-2.**(1-orders))*zeta(orders, 1)/orders

def bits(q):
    # For q <= .276 the omitted terms in the information sum are
    # <= 2*q**39/(1-q)/log(2) per mode.
    return q*q*np.polynomial.polynomial.polyval(q, (orders-1)*coeff)/np.log(2)

def small_factors(L):
    primes = np.flatnonzero(sieve(L))
    factors=[(), ()]
    for i in range(2,L+1):
        p=next(int(p) for p in primes if i%p==0)
        factors.append((p,)+factors[i//p])
    return factors

def encode(occupied, numerators):
    signature=Counter()
    for p, n in occupied.items():
        signature[p]-=n
        for q in numerators[p]: signature[q]+=n
    return {q:c for q,c in signature.items() if c}

def decode(signature, numerators):
    # The support of the original histogram is not an argument.
    remaining=Counter(signature)
    candidates=[-p for p,e in signature.items() if e<0]
    heapify(candidates)
    out={}
    while candidates:
        p=-heappop(candidates)
        h=-remaining[p]
        assert h>0
        out[p]=h
        del remaining[p]
        for q in numerators[p]:
            remaining[q]-=h
            if -h<=remaining[q]<0:  # just crossed zero
                heappush(candidates,-q)
    assert not any(remaining.values())
    return out

def stats(w):
    u,n=np.unique(w,return_counts=True)
    sd=np.sqrt(V0*(n@u**2))
    z=u/sd
    k3=1.5*zeta(3.,1)*(n@z**3)
    k4=5.25*zeta(4.,1)*(n@z**4)
    info=n@bits(TILT*z)
    assert info>TILT**2/(2*np.log(2))
    return sd,k3,k4,info

def run():
    L=int(np.ceil(2**12.25))+1
    idx=np.fromfile('grid-id.bin','i').reshape(L,L)
    with np.load('orbits.npz') as f:
        x,y,label=f['x'],f['y'],f['labels'].astype(bool)
    idx[x[~label],y[~label]]=-1
    x=x[label].astype('int64'); y=y[label].astype('int64')
    idx[x,y]=np.arange(len(x))
    norm=x*x+y*y
    # Identity at t=1 without trigonometry, checked independently via (x+iy)^4.
    tr=2*((x*x-y*y)**2-4*x*x*y*y)
    np.testing.assert_array_equal(2*norm**2-tr,(4*x*y)**2)
    assert np.all(4*x*y%norm!=0) and np.all(norm%4==1)
    f=small_factors(L)
    numerators={int(p):(2,2)+f[a]+f[b] for p,a,b in zip(norm,x,y)}
    assert len(numerators)==len(norm)
    # p=29 cancels the original p=5 denominator completely.
    assert encode({5:1,29:1},numerators)=={2:6,29:-1}
    assert decode({2:6,29:-1},numerators)=={5:1,29:1}
    log_abs=-np.log(4.*x*y/norm)
    rows=[]
    for cl in ('E','P'):
        for b,name in enumerate(['gram','later','third'],1):
            a,r,H,total=collect(name+cl,idx,norm)
            for j in range(J):
                sl=slice(H.indptr[j],H.indptr[j+1])
                ii=H.indices[sl]
                w=H.data[sl]
                occ=dict(zip(norm[ii].tolist(), w.astype(int).tolist()))
                signature=encode(occ,numerators)
                recovered=decode(signature,numerators)
                assert recovered==occ
                X=float(w@log_abs[ii])
                vals=np.array(list(signature.items()),float).reshape(-1,2)
                check=-float(np.log(vals[:,0])@vals[:,1])
                assert abs(X-check)<1e-7
                if occ:
                    sd,skew,excess,I=stats(w)
                    mx=int(w.max())
                    top=int(np.sum(w==mx))
                    maxp=int(norm[ii[w.argmax()]]) if top==1 else None
                else:
                    sd=skew=excess=I=maxp=None
                    mx=top=0
                rows.append((cl,b,s[j],int(w.sum()),len(occ),len(signature),
                             sum(v<0 for v in signature.values()),len(recovered),mx,top,maxp,
                             X,sd,skew,excess,I))
            print(cl,b,'verified',J,'scales',H.nnz,'split entries',flush=True)
    df=pd.DataFrame(rows,columns=['cloud','block','zoom','split_hits','split_norms','valuation_count',
                      'denominator_primes','decoded_norms','max_weight','max_ties','unique_leader_p',
                      'negative_half_log_det_k1','limit_sd','limit_skew','limit_excess','bits_at_quarter_sd'])
    df['unique_leader_p']=df.unique_leader_p.astype('Int64')
    df.to_csv('local_det.csv',index=False,float_format='%.13g')
if __name__=='__main__':
    run()
