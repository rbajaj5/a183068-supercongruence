"""Product noise on the limiting angular family. See HECKE.md and NOISE.md."""
import numpy as np
import pandas as pd
from grids import s,J,sieve
from math import acos,pi,sqrt

def weights(z,scale):
    a=(scale*np.abs(z.real)+.5).astype('i')
    b=(scale*np.abs(z.imag)+.5).astype('i')
    v=a*a+b*b
    ram=int(np.count_nonzero(v==2))
    p,w=np.unique(v[(a>0)&(b>0)&(v>2)&sieve(int(v.max()))[v]],return_counts=True)
    return ram,w

def coefficients(ram,w):
    # Sixteen times the two relevant variance components. Python integers
    # prevent overflow in the sixth-degree expressions.
    d0=2*ram**2
    d=[int(h)**2 for h in w]
    D=d0+sum(d)
    A2=9*sum(t*t*(D-t) for t in d)
    one=two=three=0
    for t in [d0]+d:
        three+=t*two
        two+=t*one
        one+=t
    A3=72*three
    assert A2>=0 and A3>=0
    return A2,A3

def resampling(ram,w,rng,n=16384):
    # Paired experiments at .01 and .10 use nested resampling masks.
    eps=[.01,.10]
    changed=[0,0]
    for j in range(0,n,128):
        length=min(128,n-j)
        a=(1-2*rng.integers(0,2,length))*ram
        b=(1-2*rng.integers(0,2,length))*ram
        u=rng.random(length)
        y=np.cos(rng.random((length,len(w)))*(2*pi))*w
        z=np.cos(rng.random(y.shape)*(2*pi))*w
        m=rng.random(y.shape)
        sign=a+y.sum(1)>0
        for k,e in enumerate(eps):
            other=np.where(u<e,b,a)+np.where(m<e,z,y).sum(1)
            changed[k]+=int(np.count_nonzero(sign!=(other>0)))
    for e,count in zip(eps,changed):
        p=count/n
        yield e,n,count,p,sqrt(p*(1-p)/n),acos(1-e)/pi

def run():
    ref=pd.read_csv('angular_clouds.csv')
    rows=[]; sims=[]
    rng=np.random.default_rng(621045)
    for code in ['E','P']:
        for block,prefix in enumerate(('gram','later','third'),1):
            points=np.fromfile(prefix+code+'.bin.prec',np.clongdouble).astype(complex)
            tab=ref[(ref.cloud==code)&(ref.block==block)].reset_index(drop=True)
            assert len(tab)==J
            for j,scale in enumerate(s):
                ram,w=weights(points,scale)
                v=tab.iloc[j]
                assert ram==v.ramified and sum(w)==v.split and len(w)==v.distinct_split
                A2,A3=coefficients(ram,w)
                c=1/(3+v.excess_kurtosis) if v.variance else np.nan
                rows.append((code,block,scale,ram,int(w.sum()),c,A2,A3,A2/(A2+A3) if A2+A3 else np.nan))
                if block in (1,3) and code=='P' and j in [120,160,256,384]:
                    for record in resampling(ram,w,rng):
                        sims.append((code,block,scale,*record))
            print(prefix+code,flush=True)
    pd.DataFrame(rows,columns=['cloud','block','zoom','ramified','split','first_level_bound','A2','A3',
                               'second_level_share']).to_csv('angular_chaos.csv',index=False,float_format='%.13g')
    pd.DataFrame(sims,columns=['cloud','block','zoom','resample_probability','trials','sign_changes',
                               'change_fraction','mc_se','gaussian_benchmark']).to_csv(
                               'angular_noise.csv',index=False,float_format='%.13g')

if __name__=='__main__':
    run()
