"""Analytic rotation-mean hit rate at selected zooms by circle-square intersections."""
from grids import names,N,sieve
import numpy as np
import pandas as pd

def angles(name,scale):
    r=scale*np.abs(np.fromfile(name+'.bin',dtype='<c16'))
    n=int(r.max()+1)
    primes=sieve(2*n*n)
    tot=0.
    for a in range(n+1):
        for b in range(a+1):
            if not (primes[a*a+b*b] if b else a%4==3 and primes[a]):continue
            d=np.hypot(a-.5,max(0,b-.5))
            u=np.hypot(a+.5,b+.5)
            v=r[(r>=d)&(r<=u)]
            if not len(v):continue
            lo=np.maximum(np.arccos(np.minimum(1,(a+.5)/v)),np.arcsin(np.minimum(1,max(0,b-.5)/v)))
            hi=np.minimum(np.arccos(np.minimum(1,(a-.5)/v)),np.arcsin(np.minimum(1,(b+.5)/v)))
            mass=(1 if a==b else 2)*np.maximum(0,hi-lo).sum()*2/np.pi
            tot+=mass
            out.append((name,scale,a,b,mass/N*100))
    return tot/N*100
out=[]
de=pd.read_csv('decomposition.csv')
ex=pd.read_csv('extrema.csv',float_precision='round_trip')
for name in names:
    v=2**(-.25) if name.endswith('P') else 2**(-30/32)
    rot=angles(name,v)
    h=de[de.cloud==name]
    assert abs(h.rotation_mean.sum()/2500-rot)<.005
    print(name, 'exact-angle mean %', round(rot,6), 'gap pp',round(h.hits.sum()/2500-rot,6))
    p=ex[ex.file==name+'.bin']
    row=p.loc[p.max_hits.idxmax()]
    print('at max fraction',row.max_frac,'continuous rotation %',angles(name,row.max_scale))
pd.DataFrame(out,columns=['cloud','scale','a','b','rotation_mean_pct']).to_csv('angular_means.csv',index=False)
