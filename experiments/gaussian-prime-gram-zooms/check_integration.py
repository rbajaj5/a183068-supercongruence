"""Independently check the continuum weights by inverting the preimage of a lattice cell."""
import numpy as np
from grids import names
orbits=np.load('orbits.npz')
x,y=orbits['x'],orbits['y']
errors=[]
rng=np.random.default_rng(20261231)
for name in names:
    v=np.fromfile(name+'.bin',dtype='<c16')
    a=np.maximum(abs(v.real),abs(v.imag))
    b=np.minimum(abs(v.real),abs(v.imag))
    nz=b>0
    a=a[nz]; b=b[nz]
    with open(name+'.bin.int','rb') as f:
        for j in range(12):
            lo=2.**(j-4); hi=2*lo
            m=np.fromfile(f,dtype='i',count=1)[0]
            h=np.fromfile(f,dtype='<f8',count=m)
            active=np.flatnonzero(h)
            if len(active)==0:
                assert np.hypot(1.5,.5)>=hi*abs(v).max() or not np.any((a*hi>=1.5)&(b*hi>=.5))
                continue
            for k in np.unique(np.r_[h.argmax(),rng.choice(active,size=2)]):
                l=np.maximum(lo,np.maximum((x[k]-.5)/a,(y[k]-.5)/b))
                u=np.minimum(hi,np.minimum((x[k]+.5)/a,(y[k]+.5)/b))
                expect=np.log2(np.maximum(1,u/l)).sum()
                errors.append(abs(h[k]-expect))
                assert np.isclose(h[k],expect,rtol=1.e-10,atol=1.e-9),(name,j,k,h[k],expect)
print('Independent interval-preimage checks',len(errors),'max absolute error in integrated counts',max(errors))
