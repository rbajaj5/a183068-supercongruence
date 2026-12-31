"""Continuous orientation tails at fixed scales by a sweep of cell-arc endpoints."""
import numpy as np
import pandas as pd
from grids import N, J, s, sieve

L = np.pi/2

def arcs(z, scale):
    """Partition the angle modulo a quarter-turn. Boundary ties have zero mass."""
    r = scale*np.abs(z)
    phi = np.angle(z) % L
    m = int(np.ceil(r.max()+1))
    prime = sieve(2*m*m)
    starts, stops = [], []
    for a in range(m+1):
        for b in range(m+1):
            if not (prime[a*a+b*b] if a*b else (a+b)%4==3 and prime[a+b]):
                continue
            lo_x, lo_y = max(a-.5,0), max(b-.5,0)
            which = (r>np.hypot(lo_x,lo_y)) & (r<np.hypot(a+.5,b+.5))
            v = r[which]
            if not v.size: continue
            lo = np.maximum(np.arccos(np.minimum(1,(a+.5)/v)),np.arcsin(np.minimum(1,lo_y/v)))
            hi = np.minimum(np.arccos(np.minimum(1,lo_x/v)),np.arcsin(np.minimum(1,(b+.5)/v)))
            good = hi>lo
            d = phi[which][good]
            starts.append((lo[good]-d)%L)
            stops.append((hi[good]-d)%L)
    if not starts:
        return np.array([0.,L]),np.zeros(1,dtype=int)
    a,b = np.concatenate(starts),np.concatenate(stops)
    init = int(np.sum(a>b))
    x = np.r_[0.,a,b,L]
    delta = np.r_[init,np.ones(len(a),int),-np.ones(len(b),int),-init]
    order = np.argsort(x)
    x = x[order]
    new = np.r_[True,x[1:]!=x[:-1]]
    count = np.cumsum(delta[order])[np.r_[new[1:],True]]
    assert count[-1]==0 and count.min()>=0 and count.max()<=len(z)
    return x[new], count[:-1]

def weighted_es(y,w,alpha=.05):
    """Average of the lowest alpha of a discrete law, splitting the boundary atom."""
    ix = np.argsort(y)
    before = np.r_[0.,np.cumsum(w[ix])[:-1]]
    take = np.minimum(w[ix],np.maximum(alpha-before,0))
    return take@y[ix]/alpha

def sweep(label, j):
    scale=s[j]
    series=[name+label for name in ['gram','later','time','nexttime']]
    curves=[]
    for name in series:
        z=np.fromfile(name+'.bin','<c16')
        assert z.size==N
        x,h=arcs(z,scale)
        observed=np.fromfile(name+'.bin.rot','<i4').reshape(256,J)[:,j]
        at=np.searchsorted(x,np.arange(256)*L/256,side='right')-1
        np.testing.assert_array_equal(h[at],observed)
        angles=pd.read_csv('angular_means.csv')
        mean=angles[(angles.cloud==name)&np.isclose(angles.scale,scale)].rotation_mean_pct.sum()
        np.testing.assert_allclose(np.diff(x)@h/L*100/N,mean,rtol=0,atol=1e-9)
        curves.append((x,h))
    for family in ('Gram','Gram_minus_time'):
        used=curves[:2] if family=='Gram' else curves
        full=np.unique(np.concatenate([x for x,_ in used]))
        w=np.diff(full)/L
        v=np.array([h[np.searchsorted(x,full[:-1],side='right')-1] for x,h in used])
        if family!='Gram': v=v[:2]-v[2:]
        # Combine all intervals with identical count pairs, preserving angular mass.
        stride=int(v[1].max()-v[1].min()+1)
        key=(v[0]-v[0].min())*stride+(v[1]-v[1].min())
        keys,inv=np.unique(key,return_inverse=True)
        mass=np.bincount(inv,weights=w)
        pp=np.array([keys//stride+v[0].min(),keys%stride+v[1].min()])*100/N
        mu=pp@mass
        obs=v[:,0]*100/N
        assert abs(mass.sum()-1)<2e-10
        rows=[('first',pp[0]-mu[0],obs[0]-mu[0]),('later',pp[1]-mu[1],obs[1]-mu[1]),
              ('larger_gap',np.max(pp-mu[:,None],axis=0),max(obs-mu))]
        for which,y,y0 in rows:
            low=mass[y<=y0+1e-10].sum()
            strict=mass[y<y0-1e-10].sum()
            high=mass[y>=y0-1e-10].sum()
            yield dict(family=family,cloud=label,scale=scale,series=which,gap_pp=y0,
                       lower_mass=low,strict_lower_mass=strict,upper_mass=high,
                       abs_tail_mass=mass[abs(y)>=abs(y0)-1e-10].sum(),
                       lower_es05_pp=weighted_es(y,mass),upper_es05_pp=-weighted_es(-y,mass),
                       min_pp=y.min(),max_pp=y.max(),lower_degrees=90*low,
                       distinct_intervals=len(w))
if __name__=='__main__':
    out=pd.DataFrame([r for label,j in [('E',98),('P',120)] for r in sweep(label,j)])
    out.to_csv('angular_tails.csv',index=False,float_format='%.12g')
    print(out[['family','cloud','series','gap_pp','lower_mass','strict_lower_mass','lower_degrees','lower_es05_pp','min_pp']].to_string(index=False))
