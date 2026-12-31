"""Repeat the frozen full-sum rank-one test on indices 500001 through 750000."""
import ctypes as ct
import numpy as np
import pandas as pd
from grids import s,J,sieve
from ising import MAPS,inclusive_rank
from ising_data import histograms,resample
from allocation import project,independent_chains

def extended():
    # One more complete quarter-octave band to include stretched points.
    cutoff=2**25
    L=int(np.ceil(np.sqrt(cutoff)))+1
    grid=np.full((L,L),-1,'i')
    X=[]; Y=[]; k=0
    for a in range(2,L):
        b=np.arange(1+a%2,a,2,dtype='i')
        b=b[(np.gcd(a,b)==1)&(a*a+b*b<cutoff)]
        if not len(b): continue
        X.append(np.full_like(b,a)); Y.append(b)
        grid[a,b]=np.arange(k,k+len(b))
        k+=len(b)
    x,y=np.concatenate(X),np.concatenate(Y)
    labels=sieve(cutoff)[x*x+y*y].astype('i')
    lib=ct.CDLL('./ising_hist.so')
    h,fixed=histograms(lib,len(labels),['gramE','gramP','thirdE','thirdP'],grid,cutoff)
    hits=h@labels+fixed
    del grid
    np.savez('ising_holdout.npz',hits=hits,**resample(h,labels,x,y,lib,seed=6138601))

def check():
    rows=[]; results={}; profiles=[]
    with np.load('ising_fields.npz') as prev, np.load('ising_holdout.npz') as new:
        shape=(len(MAPS),2,2,J)
        for k in ('hits','mass','expected','std'):
            np.testing.assert_allclose(new[k].reshape(shape)[:,0],prev[k].reshape(shape)[:,0],atol=1e-8)
        obs=new['counts'].reshape(shape+(-1,))
        np.testing.assert_array_equal(obs[:,0,:,:,0],prev['counts'].reshape(shape+(-1,))[:,0,:,:,0])
        std=new['std'].reshape(shape)
        mu=new['expected'].reshape(shape)
        mass=new['mass'].reshape(shape)
        # The original common domain is frozen, including its two endpoints.
        for c,(cloud,start) in enumerate([('E',144),('P',191)]):
            assert (std[:,:,c,start:]>1e-7).all() and (mass[:,:,c,start:]>=100).all()
            z=((obs[:,:,c,start:]-mu[:,:,c,start:,None])/std[:,:,c,start:,None]).transpose(2,0,3,1)
            spin=independent_chains(z)
            for j in range(len(z)):
                for g,name in enumerate(MAPS):
                    profiles.append((cloud,name,s[j+start],z[j,g,0,0],z[j,g,0,1],spin[j,g,0,0],spin[j,g,0,1]))
            for label,m in [('zoom_only',spin),('raw',z)]:
                a=m.transpose(2,0,1,3)
                train,scores=project(a[...,0],a[...,1])
                discovery=pd.read_csv('allocation_matched.csv')
                saved=discovery[(discovery.profile==label)&(discovery.cloud==cloud)&(discovery.metric=='transfer')]
                np.testing.assert_allclose(train[0],saved.train_share,atol=1e-10)
                for metric,rank in [('transfer',1),('smooth',3)]:
                    v=scores[metric][:,rank-1]
                    key=f'{cloud}_{label}_{metric}'
                    results[key]=v
                    rows.append(dict(cloud=cloud,profile=label,metric=metric,rank=rank,score=v[0],
                        control_median=np.median(v[1:]),control_q95=np.quantile(v[1:],.95),
                        tail_rank=inclusive_rank(v)[0],size=len(v)))
    ranks=np.array([inclusive_rank(v) for v in results.values()])
    out=pd.DataFrame(rows)
    out['adjusted_rank']=(ranks.min(0)[None,:]<=ranks[:,0,None]).sum(1)
    print(out.to_string(index=False))
    out.to_csv('holdout.csv',index=False,float_format='%.13g')
    pd.DataFrame(dict(reference_index=np.arange(len(v)),**results)).to_csv('holdout_controls.csv',index=False,float_format='%.17g')
    pd.DataFrame(profiles,columns=['cloud','geometry','scale','first_z','third_z','first_spin','third_spin']).to_csv(
        'holdout_profiles.csv',index=False,float_format='%.13g')

if __name__=='__main__':
    extended()
    check()
