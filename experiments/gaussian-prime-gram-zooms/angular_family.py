"""Exact harmonic-index moments for finite Gaussian-prime grid data.
After run_ising.sh. No harmonic cutoff or orientation resampling is required.
"""
import numpy as np
import pandas as pd
from scipy import sparse
from grids import s,N,J,sieve
from ising_data import MAPS

def collect(name,idx,norm):
    z=np.fromfile(name+'.bin.prec',np.clongdouble).astype('complex128')
    assert len(z)==N and 256*abs(z).max()+1<2**12.25
    x=np.maximum(abs(z.real),abs(z.imag))
    y=np.minimum(abs(z.real),abs(z.imag))
    axis=np.zeros(len(idx),bool)
    axis[3::4]=sieve(len(idx)-1)[3::4]
    r=[]; a=[]; counts=[]; ids=[]; ptr=[0]
    for scale in s:
        u=(scale*x+.5).astype('i')
        v=(scale*y+.5).astype('i')
        a.append(np.count_nonzero((v==0)&axis[u]))
        r.append(np.count_nonzero((u==1)&(v==1)))
        t=idx[u,v]
        q,w=np.unique(t[t>=0],return_counts=True)
        counts.append(w); ids.append(q); ptr.append(ptr[-1]+len(q))
    h=sparse.csr_matrix((np.concatenate(counts).astype(float),np.concatenate(ids),ptr),shape=(J,len(norm)))
    r=np.array(r,dtype=float)
    a=np.array(a,dtype=float)
    total=r+a+h.sum(axis=1).A1
    b=int(name.startswith(('later','third')))
    c=int(name[-1]=='P')
    with np.load('ising_'+('holdout' if name.startswith('third') else 'fields')+'.npz') as f:
        np.testing.assert_array_equal(total,f['hits'].reshape(len(MAPS),2,2,J)[0,b,c])
    return a,r,h,total

def run():
    L=int(np.ceil(2**12.25))+1
    idx=np.fromfile('grid-id.bin','i').reshape(L,L)
    with np.load('orbits.npz') as f:
        x,y,label=f['x'],f['y'],f['labels'].astype(bool)
    idx[x[~label],y[~label]]=-1
    x=x[label].astype('int64'); y=y[label].astype('int64')
    idx[x,y]=np.arange(len(x))
    norm=x*x+y*y
    assert np.unique(norm).size==len(x)
    cos4=1.-8.*x*x*y*y/(norm.astype(float)**2)
    rows=[]; eig=[]; vectors={}
    for cl in ('E','P'):
        for block,name in enumerate(['gram','later','third'],1):
            a,r,h,total=collect(name+cl,idx,norm)
            w2=h.power(2)
            ss=w2.sum(axis=1).A1
            var=r*r+.5*ss
            lag=-r*r+.5*(w2@cos4)
            cumul=-2*r**4-.375*h.power(4).sum(axis=1).A1
            split=h.sum(axis=1).A1
            def div(u,v):
                return np.divide(u,v,out=np.full_like(v,np.nan),where=v>0)
            alt=div(r*r,var)
            kurt=div(cumul,var**2)
            rho=div(lag,var)
            assert np.nanmin(kurt)>=-2-1e-10 and np.nanmax(kurt)<=0
            for j in range(J):
                rows.append((cl,block,s[j],int(total[j]),int(a[j]),int(r[j]),int(split[j]),
                             h.indptr[j+1]-h.indptr[j],var[j]/N**2,alt[j],rho[j],kurt[j]))
            g=(h@h.T).toarray()*.5
            np.testing.assert_allclose(g.diagonal(),.5*ss)
            # Keep the actual measure on the 385-point log zoom grid.
            ok=s>=2
            assert np.all(ss[ok]>0)
            equal=g[np.ix_(ok,ok)]/np.sqrt(np.outer(g.diagonal()[ok],g.diagonal()[ok]))
            for mode,C in [('centered',g+np.outer(r,r)),('split',g),('split_equal',equal)]:
                val,U=np.linalg.eigh(C)
                val=val[::-1];U=U[:,::-1]
                T=val.sum()
                assert val[-1]>-1e-10*T and val[0]>val[1]
                if block==1: vectors[mode]=U
                transfer=np.diag(vectors[mode].T@C@vectors[mode]).cumsum()/T
                optimum=val.cumsum()/T
                assert np.min(optimum-transfer)>-1e-10
                for rank in (1,2,3,4,8,16,32,64,128,len(C)):
                    if rank>len(C):continue
                    eig.append((cl,block,mode,rank,T if mode=='split_equal' else T/N**2, float(r@r)/T if mode=='centered' else 0.,
                                optimum[rank-1],transfer[rank-1],int(np.searchsorted(optimum,.95))+1))
            print(name+cl,'hits checked',len(total),'split norms seen',np.unique(h.indices).size,flush=True)
    pd.DataFrame(rows,columns=['cloud','block','zoom','hits','axis','ramified','split','distinct_split',
                                'variance','alternating_share','lag_one_correlation','excess_kurtosis']).to_csv(
        'angular_clouds.csv',index=False,float_format='%.13g')
    pd.DataFrame(eig,columns=['cloud','block','component','rank','trace','alternating_share','optimal_share',
                              'first_projector_share','rank_for_95pct']).to_csv('angular_allocation.csv',index=False,float_format='%.13g')
if __name__=='__main__':
    run()
