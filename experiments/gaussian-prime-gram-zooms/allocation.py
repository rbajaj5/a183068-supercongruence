"""Fit centered zoom directions on block one. Freeze them for block two.
Use a separate fit in every control, even with a common grid across blocks.
"""
import numpy as np
import pandas as pd
from scipy.fft import dct
from ising import gather,MODELS,FIELD,rotations,inclusive_rank,MAPS
from grids import s

def independent_chains(z):
    """Free ends. Every message is pointwise in grid, replicate and block.
    Only the zoom axis interacts. There is no path between training and test.
    """
    coupling=np.tanh(MODELS['zoom_only'][0])
    h=FIELD*z
    left=np.zeros_like(h)
    for j in range(1,len(h)):
        left[j]=np.arctanh(coupling*np.tanh(h[j-1]+left[j-1]))
    right=np.zeros_like(h[0])
    for j in range(len(h)-1,-1,-1):
        left[j]+=h[j]+right
        right=np.arctanh(coupling*np.tanh(h[j]+right))
    return np.tanh(left)

def project(x,y):
    """[replicate, zoom, geometry]. Cumulative shares through each real rank."""
    x=x-x.mean(axis=1,keepdims=True)
    y=y-y.mean(axis=1,keepdims=True)
    nx=np.linalg.norm(x,axis=(1,2),keepdims=True)
    ny=np.linalg.norm(y,axis=(1,2),keepdims=True)
    assert np.all(nx>0) and np.all(ny>0)
    x=x/nx; y=y/ny
    u,d,vh=np.linalg.svd(x,full_matrices=False)
    assert np.min(d[:,-1])>1e-10 and np.min(-np.diff(d,axis=1))>1e-10
    coeff=u.transpose(0,2,1)@y
    train=np.cumsum(d*d,axis=1)
    share=np.cumsum((coeff**2).sum(axis=2),axis=1)
    signed=np.cumsum((d[:,:,None]*vh*coeff).sum(axis=2),axis=1)
    smooth=dct(y,type=2,norm='ortho',axis=1)[:,1:len(MAPS)+1]
    smooth=np.cumsum((smooth**2).sum(axis=2),axis=1)
    assert np.all(share<=1+1e-10) and np.all(smooth<=1+1e-10)
    assert np.max(signed**2-train*share)<1e-10
    np.testing.assert_allclose(train[:,-1],1.,atol=1e-11)
    np.testing.assert_allclose(signed[:,-1],(x*y).sum(axis=(1,2)),atol=1e-11)
    return train,dict(transfer=share,signed=signed,smooth=smooth)

def compute(fields,units,reference):
    rows=[]; controls={}; ranks=[]
    # Leading projectors use only the first block. The second-block label
    # geometry has no influence on directions beyond the common zoom domain.
    for cloud,ii,z in gather(fields,units):
        print(reference,cloud,'length',len(ii),flush=True)
        for profile in ['zoom_only','raw']:
            m=independent_chains(z) if profile=='zoom_only' else z
            a=m.transpose(2,0,1,3)
            train,scores=project(a[...,0],a[...,1])
            for metric,curve in scores.items():
                for k,v in enumerate(curve.T):
                    rk=inclusive_rank(v)
                    rows.append(dict(reference=reference,cloud=cloud,profile=profile,metric=metric,
                                     rank=k+1,zooms=len(ii),lo=s[ii[0]],hi=s[ii[-1]],
                                     train_share=train[0,k] if metric!='smooth' else np.nan,
                                     score=v[0],control_median=np.median(v[1:]),
                                     control_q95=np.quantile(v[1:],.95),tail_rank=rk[0],size=len(v)))
                    ranks.append(rk)
                    controls[f'{reference}_{cloud}_{profile}_{metric}_{k+1}']=v
    return rows,controls,np.array(ranks)

def save(results,name):
    rows=[]; vals={}; ranks=[]
    for d,v,r in results:
        rows.extend(d); vals.update(v); ranks.append(r)
    r=np.vstack(ranks)
    best=r.min(axis=0)
    tab=pd.DataFrame(rows)
    tab['adjusted_rank']=(best[None,:]<=r[:,0,None]).sum(1)
    tab['adjusted_fraction']=tab.adjusted_rank/tab['size']
    # Also calibrate just the original transfer question over clouds and ranks.
    selected=(tab.profile=='zoom_only')&(tab.metric=='transfer')
    b=r[selected].min(axis=0)
    tab.loc[selected,'transfer_search_rank']=(b[None,:]<=r[selected,0,None]).sum(1)
    tab.to_csv('allocation_'+name+'.csv',index=False,float_format='%.13g')
    pd.DataFrame(dict(reference_index=np.arange(len(best)),min_rank=best,**vals)).to_csv(
        'allocation_'+name+'_controls.csv',index=False,float_format='%.17g')
    print(name,'main transfer rank',int((b<=b[0]).sum()),'all metrics',int((best<=best[0]).sum()),flush=True)
    print(tab[selected].nsmallest(3,'tail_rank').to_string(index=False),flush=True)
    print(tab.nsmallest(2,'tail_rank').to_string(index=False),flush=True)

def run():
    with np.load('ising_fields.npz') as f:
        save([compute(f,'z','matched')],'matched')
        rot=rotations(f['hits'])
    save([compute(rot,u,'rot_'+u) for u in ('pp','z')],'rotation')

if __name__=='__main__':
    run()
