"""Jointly resample prime labels across grid geometries, blocks, sums and zooms."""
from pathlib import Path
import ctypes as ct
from tempfile import TemporaryDirectory
import time
import numpy as np
from scipy import sparse
from grids import B, N, J, s, sieve

MAPS=['center','x_plus','x_minus','y_plus','y_minus','stretch_x','stretch_y','metric_plus','metric_minus']
SOURCES=['gramE','gramP','laterE','laterP']
I=ct.c_int
P=ct.c_void_p

def ptr(*arrays):
    for a in arrays:
        assert a.flags.c_contiguous
        yield a.ctypes.data

def histograms(lib,K,sources=SOURCES,grid=None,cutoff=int(np.ceil(2**24.5))):
    z=np.stack([np.fromfile(name+'.bin.prec',dtype=np.longdouble).astype('d').reshape(N,2)
                for name in sources])
    L=int(np.ceil(np.sqrt(cutoff)))+1
    if grid is None:
        grid=np.fromfile('grid-id.bin','i').reshape(L,L)
    assert grid.shape==(L,L) and grid.dtype==np.int32 and len(sources)==4
    axis=np.zeros(L,np.uint8)
    axis[3::4]=sieve(L-1)[3::4]
    lib.histogram.argtypes=[I]*5+[P]*4+[ct.c_char_p]
    lib.histogram.restype=None
    with TemporaryDirectory(dir='.') as d:
        lib.histogram(N,J,L,K,cutoff,*ptr(s,z,grid,axis),(d+'/').encode())
        fixed=[]; lengths=[]; ix=[]; val=[]
        for r in range(4*len(MAPS)):
            a=np.fromfile(Path(d)/f'{r}.bin','i')
            p=0
            for j in range(J):
                nn,f=a[p:p+2]; p+=2
                lengths.append(nn); fixed.append(f)
                ix.append(a[p:p+nn]); p+=nn
                val.append(a[p:p+nn]); p+=nn
            assert p==len(a)
    h=sparse.csr_matrix((np.concatenate(val),np.concatenate(ix),np.cumsum([0]+lengths,dtype='i')),
                        shape=(len(fixed),K))
    return h,np.array(fixed,dtype='i')

def resample(h,labels,x,y,lib,seed=5138601):
    # Same complete universe and base law as grids.py. Take the union of
    # occupied sites before drawing a single mask across all nine geometries.
    group=(6*np.floor(2*np.log2(x*x+y*y))+np.floor(24/np.pi*np.arctan2(y,x))).astype('i')
    m=np.bincount(group)
    k=np.bincount(group,weights=labels).astype('i')
    p=k/np.maximum(m,1)
    active=np.flatnonzero((np.bincount(h.indices,minlength=len(x))>0)&((k>0)&(k<m))[group])
    active=active[np.argsort(group[active],kind='stable')]
    g=group[active]
    freq=np.bincount(g,minlength=len(m))
    groups=np.ascontiguousarray(np.stack([np.cumsum(freq)-freq,freq,m,k],axis=1)[freq>0],dtype='i')
    a=h[:,active].tocsr()
    a.sort_indices()
    print('Movable occupied orbits',len(g),'strata',len(groups),'nnz',a.nnz,flush=True)
    mass=np.asarray(a.sum(axis=1)).ravel()
    binmap=sparse.csr_matrix((np.ones(len(g)),(np.arange(len(g)),g)),shape=(len(g),len(m)))
    t=a@binmap
    expected=t@p
    c=p*(1-p)/np.maximum(1,m-1)
    variance=a.astype('d').power(2)@((c*m)[g])-t.power(2)@c
    assert variance.min()>-1e-5
    std=np.sqrt(np.maximum(0,variance))
    counts=np.empty((a.shape[0],B+1),'i')
    counts[:,0]=a@labels[active]
    urn=ct.CDLL('./labels.so').urn
    urn.argtypes=[I]*4+[P]*2
    urn.restype=None
    lib.product.argtypes=[I]*2+[P]*5
    lib.product.restype=None
    assert all(arr.dtype==np.int32 for arr in (a.indptr,a.indices,a.data))
    for start in range(0,B,128):
        width=min(B-start,128)
        draw=np.empty((len(g),width),'f')
        urn(seed+10001*start,width,len(g),len(groups),*ptr(groups,draw))
        out=np.empty((a.shape[0],width),'f')
        lib.product(a.shape[0],width,*ptr(a.indptr,a.indices,a.data,draw,out))
        if not start:
            np.testing.assert_array_equal(out[:,:2],a@draw[:,:2])
        counts[:,1+start:1+start+width]=out
        print('Finished controls',start+width,flush=True)
        del draw
    return dict(counts=counts,expected=expected,std=std,mass=mass)

def main():
    t=time.time()
    lib=ct.CDLL('./ising_hist.so')
    with np.load('orbits.npz') as f:
        x,y,labels=(f[w] for w in ('x','y','labels'))
    h,fixed=histograms(lib,len(labels))
    hits=h@labels+fixed
    print('Histograms',h.nnz,round(time.time()-t,1),flush=True)
    import pandas as pd
    audited=pd.read_csv('audited_gram_hits.csv')
    np.testing.assert_array_equal(hits[:4*J],audited.audited_hits)
    np.savez('ising_fields.npz',hits=hits,**resample(h,labels,x,y,lib))
    print('Elapsed',round(time.time()-t,1),flush=True)

if __name__=='__main__':
    main()
