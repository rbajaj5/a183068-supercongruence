"""Rebuild from .bin.prec arrays by norm primality. Store sparse sufficient statistics."""
import csv, math, lzma, struct
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix

SCALES=np.exp2(np.arange(-128,257)/32)
SERIES=['gramE','laterE','thirdE','gramP','laterP','thirdP']
N=250000
ROWS=len(SCALES)*len(SERIES)
ART='lag_counts.xz'

def validate(r,H,p,a,b):
    assert len(r)==ROWS and H.shape==(ROWS,len(p)) and H.has_canonical_format
    assert np.all(H.data>0) and np.all(np.diff(p)>0) and np.all(p%4==1)
    assert np.all(a>b) and np.all(b>0) and np.array_equal(a*a+b*b,p)
    with open('angular_clouds.csv') as f:
        data=list(csv.DictReader(f))
    assert len(data)==ROWS
    for i,row in enumerate(data):
        assert SERIES[i//385][-1]==row['cloud'] and int(row['block'])==(i//385)%3+1
        assert math.isclose(float(row['zoom']),SCALES[i%385],rel_tol=1e-11)
    for key,arr in [('ramified',r),('split',H.sum(axis=1).A1),('distinct_split',np.diff(H.indptr))]:
        np.testing.assert_array_equal(arr,[int(d[key]) for d in data])
    return r,H,p,a,b

def load(path=ART):
    with lzma.open(path,'rb') as f:
        assert f.read(8)==b'GRAMLG01'
        n,z=struct.unpack('<II',f.read(8))
        def read(m):
            return np.frombuffer(f.read(4*m),dtype='<i4').astype(np.int64)
        r,a,b,ptr,col,h=map(read,[ROWS,n,n,ROWS+1,z,z])
        assert not f.read(1) and ptr[-1]==z
    H=csr_matrix((h,col,ptr),shape=(ROWS,n))
    return validate(r,H,a*a+b*b,a,b)

def build(path=ART):
    M=1<<25
    prime=np.ones(M,bool)
    prime[:2]=False
    for k in range(2,math.isqrt(M)+1):
        if prime[k]: prime[k*k::k]=False
    rep=np.zeros(M,dtype='i')
    r=[];ptr=[0];col=[];h=[]
    for name in SERIES:
        z=np.fromfile(name+'.bin.prec',np.clongdouble).astype(complex)
        assert len(z)==N and abs(z).max()*256+1<math.sqrt(M)
        x,y=np.abs(z.real),np.abs(z.imag)
        for s in SCALES:
            a,b=(s*x+.5).astype('i'),(s*y+.5).astype('i')
            p=a*a+b*b
            r.append(np.sum(p==2))
            good=(p>2)&prime[p]
            v=p[good]
            rep[v]=np.maximum(a[good],b[good])
            uq,c=np.unique(v,return_counts=True)
            col.append(uq);h.append(c);ptr.append(ptr[-1]+len(uq))
        print(name,ptr[-1],flush=True)
    p=np.flatnonzero(rep)
    a=rep[p].astype(np.int64)
    b=np.sqrt(p-a*a).astype(np.int64)
    col=np.searchsorted(p,np.concatenate(col))
    h=np.concatenate(h)
    H=csr_matrix((h,col,ptr),shape=(ROWS,len(p)))
    validate(np.array(r),H,p,a,b)
    with lzma.open(path,'wb',preset=3) as f:
        f.write(b'GRAMLG01'+struct.pack('<II',len(p),len(col)))
        for arr in [r,a,b,ptr,col,h]: f.write(np.array(arr,dtype='<i4').tobytes())
    _,H2,*_=load(path)
    assert (H!=H2).nnz==0
    print('Rows, primes, entries, bytes',ROWS,len(p),len(h),Path(path).stat().st_size)
    d=np.diff(H.tocsc().indptr).astype('int64')
    print('Rank one contributions',d@d)
if __name__=='__main__':build()
