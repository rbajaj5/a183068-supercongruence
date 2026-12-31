"""Orbit-histogram, matched-mask controls and standardized max scan."""
import numpy as np
from scipy import sparse
import ctypes as ct
from pathlib import Path
import time
N=250000
names=['gramE','gramP','timeE','timeP','laterE','laterP','nexttimeE','nexttimeP']
s=np.exp2(np.arange(-128,257)/32)
J=len(s)
B=999
def sieve(n):
    v=np.ones(n+1,bool)
    v[:2]=False
    for k in range(2,int(np.sqrt(n))+1):
        if v[k]:v[k*k::k]=False
    return v

def build():
    # Complete radial strata through 2**12.25, past every rounded observation.
    R=2**12.25
    L=int(np.ceil(R))
    grid=np.full((L+1,L+1),-1,np.int32)
    ax=np.zeros(L+1,bool)
    primes=sieve(int(R*R)+10)
    ax[3::4]=primes[3:L+1:4]
    xx=[]; yy=[]; k=0
    for a in range(2,L+1):
        b=np.arange(1+a%2,a,2,dtype=np.int32)
        b=b[(np.gcd(a,b)==1)&(a*a+b*b<R*R)]
        if not len(b): continue
        grid[a,b]=np.arange(k,k+len(b))
        k+=len(b)
        xx.append(np.full_like(b,a)); yy.append(b)
    grid.tofile("grid-id.bin")
    x=np.concatenate(xx); y=np.concatenate(yy)
    norm=x*x+y*y
    labels=primes[norm].astype('i')
    print('candidate orbits',len(x),'primes',labels.sum(),flush=True)
    rows=[]; raw=[]; fixed=[]
    for name in names:
        z=np.fromfile(name+'.bin','<c16')
        assert len(z)==N and abs(z).max()*s[-1]+1<R
        re=np.abs(z.real); im=np.abs(z.imag)
        X=np.maximum(re,im); Y=np.minimum(re,im)
        indptr=[0]; indices=[]; counts=[]
        for scale in s:
            a=(scale*X+0.5).astype('i'); b=(scale*Y+0.5).astype('i')
            j=grid[a,b]
            ix,q=np.unique(j[j>=0],return_counts=True)
            indices.append(ix); counts.append(q.astype('i')); indptr.append(indptr[-1]+len(q))
            fix=np.count_nonzero(((a==1)&(b==1))|((b==0)&ax[a]))
            fixed.append(fix)
            raw.append(fix+q@labels[ix])
        h=sparse.csr_matrix((np.concatenate(counts),np.concatenate(indices),indptr),shape=(J,k))
        rows.append(h)
        print(name,h.nnz,'elapsed',round(time.time()-T,1),flush=True)
    h=sparse.vstack(rows,format='csr')
    sparse.save_npz('hist.npz',h,compressed=False)
    np.savez('orbits.npz',x=x,y=y,labels=labels,raw=raw,fixed=fixed)

def contrasts(h,J):
    rows=[]
    for j in (0,4*J):
        rows.extend([h[j:j+4*J],h[j:j+2*J]-h[j+2*J:j+4*J]])
    return sparse.vstack(rows,format='csr')

def matched(mode='base',integrated=False,corr_only=False):
    J=12 if integrated else len(s)
    data=np.load('orbits.npz')
    x,y,labels=(data[v] for v in ['x','y','labels'])
    norm=x*x+y*y
    mask=np.ones(len(x),bool)
    if mode=='sieved':
        for p in (5,13,17): mask&=(norm%p!=0)
    if integrated:
        parts=[]
        for name in names:
            with open(name+'.bin.int','rb') as f:
                for j in range(12):
                    u=int(np.fromfile(f,dtype='<i4',count=1)[0])
                    arr=np.fromfile(f,dtype='<f8',count=u)
                    assert len(arr)==u and np.all(arr>=0) and arr.sum()<=N+1e-6
                    idx=np.flatnonzero(arr>0).astype('i')
                    parts.append(sparse.csr_matrix((arr[idx],idx,[0,len(idx)]),shape=(1,len(x))))
                assert not f.read(1)
        h=sparse.vstack(parts,format='csr')
        del parts
    else:
        h=sparse.load_npz('hist.npz')
    # Six angle sectors and four radial bands per octave.
    rad=np.floor(2*np.log2(norm)).astype('i')
    ang=np.floor(24/np.pi*np.arctan2(y,x)).astype('i')
    if mode=='broad':
        rad//=2; ang//=2
    if mode=='fine':
        rad=np.floor(8*np.log2(norm)).astype('i')
        ang=np.floor(48/np.pi*np.arctan2(y,x)).astype('i')
    group=(12 if mode=='fine' else 6)*rad+ang
    m=np.bincount(group[mask])
    k=np.bincount(group[mask],weights=labels[mask]).astype(int)
    mix=(k>0)&(k<m)
    p=k/np.maximum(m,1)
    active=(np.bincount(h.indices,minlength=len(x))>0)&mask&mix[group]
    active=np.flatnonzero(active)
    active=active[np.argsort(group[active],kind='stable')]
    g=group[active]; freq=np.bincount(g,minlength=len(m))
    urn=np.cumsum(freq)-freq
    groups=np.ascontiguousarray(np.stack([urn,freq,m,k],axis=1)[freq>0],dtype='i')
    print(mode,'active',len(g), 'variable strata',len(groups),'elapsed',round(time.time()-T,1),flush=True)
    h=h[:,active].tocsr()
    moving=np.asarray(h.sum(axis=1)).ravel().reshape(2,4,J)
    moving=np.concatenate([moving,np.minimum(moving[:,:2],moving[:,2:])],axis=1).ravel()
    h=contrasts(h,J).astype('d')
    t=h@sparse.csr_matrix((np.ones(len(g)),(np.arange(len(g)),g)),shape=(len(g),len(m)))
    expectation=t@p
    varcoef=p*(1-p)/np.maximum(1,m-1)
    variance=h.power(2)@((varcoef*m)[g])-t.power(2)@varcoef
    std=np.sqrt(np.maximum(variance,0))
    actual=h@labels[active]
    # Within-stratum Pearson, over all sites in mixed strata touched in this row.
    binmap=sparse.csr_matrix((np.ones(len(g)),(np.arange(len(g)),g)),shape=(len(g),len(m)))
    touched=(abs(h)@binmap).astype(bool)
    hss=np.asarray(h.power(2).sum(1)).ravel()-t.power(2)@(1/np.maximum(m,1))
    pss=touched@(k*(1-p))
    den=np.sqrt(np.maximum(hss,0)*pss)
    corr=np.divide(actual-expectation,den,out=np.full_like(den,np.nan),where=den>1e-7)
    assert np.nanmax(abs(corr))<=1+1e-8
    prefix=('int-' if integrated else '')+mode
    np.save(prefix+'-rho.npy',corr)
    if corr_only:
        r=np.load(prefix+'.npz')
        for key,v in [('actual',actual),('expectation',expectation),('std',std)]:
            assert np.allclose(r[key],v)
        return
    if not integrated: assert np.allclose(actual,np.rint(actual))
    # Exact integer dot products for these counts in binary32, |sum|<=500000.
    if not integrated: h=h.astype('f')
    draws=np.empty((12*J,B),dtype='d' if integrated else 'f')
    fun=ct.CDLL('./labels.so').urn
    fun.argtypes=[ct.c_int,ct.c_int,ct.c_int,ct.c_int,ct.c_void_p,ct.c_void_p]
    fun.restype=None
    for l in range(0,B,128):
        width=min(B-l,128)
        z=np.empty((len(g),width),'f')
        fun(736021+10001*l,width,len(g),len(groups),groups.ctypes.data,z.ctypes.data)
        draws[:,l:l+width]=h@z
        del z
    np.savez_compressed(('int-' if integrated else '')+mode+'.npz',actual=actual,expectation=expectation,std=std,moving=moving,draws=draws)
    print(mode, 'done',round(time.time()-T,1),flush=True)
if __name__=='__main__':
    T=time.time()
    import sys
    integrated='--integrated' in sys.argv
    corr_only='--corr-only' in sys.argv
    if not integrated and not corr_only: build()
    for mode in ('base','sieved','broad','fine'):matched(mode,integrated,corr_only)
