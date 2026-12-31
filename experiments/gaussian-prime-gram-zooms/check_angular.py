"""Verify all sampled margins, then compare finite character paths to the limit."""
import numpy as np
import pandas as pd
from grids import J,s,N,sieve
from verify_cm import recover_trace
from math import comb

def run():
    table=pd.read_csv('angular_clouds.csv')
    intervals=pd.read_csv('alternation.csv',float_precision='round_trip')
    margins=np.fromfile('angular_margins.bin','i')
    np.testing.assert_array_equal(margins,table.ramified-table.split)
    np.testing.assert_array_equal(table.hits,table.axis+table.split+table.ramified)
    cols=['cloud','block']
    for key,g in table.groupby(cols,sort=False):
        a=intervals[(intervals.cloud==key[0])&(intervals.block==key[1])]
        lo=a.lo_inclusive.to_numpy()
        hi=a.hi_exclusive_except_256.to_numpy()
        assert lo[0]==1/16 and hi[-1]==256 and len(g)==J
        np.testing.assert_array_equal(hi[:-1],lo[1:])
        np.testing.assert_array_equal(np.sign(g.ramified-g.split),a.sign.to_numpy()[np.searchsorted(lo,s,side='right')-1])
    print('Point transitions',intervals.groupby(cols).events_swept.first().sum())
    K=4096
    k=np.arange(1,K+2)
    rows=[]
    for cl in ['E','P']:
        for block,prefix in enumerate(['gram','later','third'],1):
            z=np.fromfile(prefix+cl+'.bin.prec',np.clongdouble).astype(complex)
            for j in [98 if cl=='E' else 120,128,160,192,256,320,384]:
                a=(np.abs(z.real)*s[j]+.5).astype('i')
                b=(np.abs(z.imag)*s[j]+.5).astype('i')
                norm=a*a+b*b
                ok=(norm>2)&sieve(int(norm.max()))[norm]&(a>0)&(b>0)
                p,u,w=np.unique(norm[ok],return_index=True,return_counts=True)
                r=np.count_nonzero(norm==2)
                ref=table[(table.cloud==cl)&(table.block==block)].iloc[j]
                assert w.sum()==ref.split and r==ref.ramified
                phi=4*np.arctan2(b[ok][u],a[ok][u])
                # For the original E1 selection, reconstruct both angular modes
                # directly from the binomial ratios, then use the cosine recursion.
                trig=r*(-1.)**k
                for i in range(0,len(w),256):
                    trig+=w[i:i+256]@np.cos(phi[i:i+256,None]*k)
                if cl=='P' and block==1 and j==120:
                    assert list(zip(p,w))==[(5,11325),(13,8)] and r==49768
                    estimate=r*(-1.)**k
                    for prime,weight in zip(p,w):
                        prime=int(prime)
                        m=(prime-1)//4
                        R=comb(2*m,m)*pow(-4,-m,prime**2)%prime**2
                        c=recover_trace(prime,R)/(2*prime**2)
                        prev,cur=1.,c
                        for l in range(K+1):
                            estimate[l]+=weight*cur
                            prev,cur=cur,2*c*cur-prev
                    np.testing.assert_allclose(trig,estimate,atol=1e-6,rtol=0)
                flips=np.count_nonzero(trig[1:]*trig[:-1]<0)
                if r>w.sum(): assert flips==K
                assert min(abs(trig))>1e-7
                rows.append([cl,block,s[j],K,flips,flips/K,np.corrcoef(trig[1:],trig[:-1])[0,1],
                    ref.lag_one_correlation,np.arccos(ref.lag_one_correlation)/np.pi,min(abs(trig))])
    pd.DataFrame(rows,columns=['cloud','block','zoom','adjacent_pairs','flips','flip_fraction','finite_rho',
                  'limiting_rho','gaussian_flip_benchmark','min_abs_centered_count']).to_csv(
                  'angular_flips.csv',index=False,float_format='%.13g')
if __name__=='__main__':
    run()
