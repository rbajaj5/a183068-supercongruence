"""Compare the log determinant with matched grids at the same 2,310 zooms."""
import numpy as np
import pandas as pd
import ctypes as ct
from scipy import sparse
from grids import B,J,s
from ising_data import I,P,ptr

def hist(L,n):
    grid=np.fromfile('grid-id.bin','i').reshape(L,L)
    counts=[]
    ids=[]
    ends=[0]
    for cl in ('E','P'):
        for name in ('gram','later','third'):
            z=np.fromfile(name+cl+'.bin.prec',np.clongdouble).astype(complex)
            x=np.maximum(abs(z.real),abs(z.imag))
            y=np.minimum(abs(z.real),abs(z.imag))
            for scale in s:
                t=grid[(x*scale+.5).astype('i'),(y*scale+.5).astype('i')]
                u,w=np.unique(t[t>=0],return_counts=True)
                ids.append(u)
                counts.append(w.astype('i'))
                ends.append(ends[-1]+len(u))
    return sparse.csr_matrix((np.concatenate(counts),np.concatenate(ids),ends),shape=(6*J,n))

def controls(h,x,y,labels,mode):
    norm=x*x+y*y
    if mode=='base':
        group=(6*np.floor(2*np.log2(norm))+np.floor(24/np.pi*np.arctan2(y,x))).astype('i')
    else:
        assert mode=='fine'
        group=(12*np.floor(8*np.log2(norm))+np.floor(48/np.pi*np.arctan2(y,x))).astype('i')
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
    mass=np.asarray(a.sum(axis=1)).ravel()
    weight=-np.log(4.*x*y/norm)
    a=a.multiply(weight[active]).tocsr()
    binmap=sparse.csr_matrix((np.ones(len(g)),(np.arange(len(g)),g)),shape=(len(g),len(m)))
    t=a@binmap
    mean=t@p
    c=p*(1-p)/np.maximum(1,m-1)
    variance=a.power(2)@((c*m)[g])-t.power(2)@c
    assert variance.min()>-1e-6
    sd=np.sqrt(np.maximum(0,variance))
    values=np.empty((a.shape[0],B+1))
    values[:,0]=a@labels[active]
    urn=ct.CDLL('./labels.so').urn
    urn.argtypes=[I]*4+[P]*2
    urn.restype=None
    seed=615211 if mode=='base' else 32610017
    for start in range(0,B,64):
        n=min(B-start,64)
        draw=np.empty((len(g),n),'f')
        urn(seed+10001*start,n,len(g),len(groups),*ptr(groups,draw))
        values[:,1+start:1+start+n]=a@draw.astype(float)
    use=(mass>=100)&(sd>1e-7)
    z=np.full_like(values,np.nan)
    z[use]=(values[use]-mean[use,None])/sd[use,None]
    assert np.all(np.abs(z[use,1:].mean(1))<.22)
    fixed=h@(labels*weight)-values[:,0]
    return mean+fixed,sd,mass,z

def run():
    L=int(np.ceil(2**12.25))+1
    with np.load('orbits.npz') as f:
        x,y,labels=(f[key] for key in ('x','y','labels'))
    h=hist(L,len(x))
    print('candidate entries',h.nnz,flush=True)
    df=pd.read_csv('local_det.csv')
    np.testing.assert_array_equal(h@labels,df.split_hits)
    X=h@(-np.log(4.*x*y/(x*x+y*y))*labels)
    np.testing.assert_allclose(X,df.negative_half_log_det_k1,atol=1e-7,rtol=0)
    detail=df[['cloud','block','zoom']].copy()
    detail['raw']=X
    detail['harmonic_z']=X/df.limit_sd
    out=[]
    maxima=[]
    for mode in ('base','fine'):
        mean,sd,mass,z=controls(h,x,y,labels,mode)
        detail[mode+'_mean']=mean
        detail[mode+'_sd']=sd
        detail[mode+'_mass']=mass
        detail[mode+'_z']=z[:,0]
        for i in [0,1,2,3,4,5,6]:
            sub=np.arange(i*J,(i+1)*J) if i<6 else np.arange(len(df))
            cl,block=(df.cloud[sub[0]],df.block[sub[0]]) if i<6 else ('both',0)
            for side,v in [('positive',z),('absolute',abs(z))]:
                m=np.nanmax(v[sub],axis=0)
                ref=sub[np.nanargmax(v[sub,0])]
                rank=1+np.sum(m[1:]>=m[0]-1e-10)
                out.append((mode,cl,block,side,np.isfinite(v[sub,0]).sum(),m[0],df.zoom[ref],rank,len(m)))
                if i==6:
                    maxima.append(pd.DataFrame(dict(mode=mode,side=side,draw=np.arange(len(m)),maximum=m)))
            if i==6: print(out[-2:],flush=True)
    detail.to_csv('local_profiles.csv',index=False,float_format='%.13g')
    pd.DataFrame(out,columns=['match','cloud','block','side','eligible','maximum','zoom','rank','reference']).to_csv(
        'local_summary.csv',index=False,float_format='%.13g')
    pd.concat(maxima).to_csv('local_maxima.csv',index=False,float_format='%.13g')
if __name__=='__main__':
    run()
