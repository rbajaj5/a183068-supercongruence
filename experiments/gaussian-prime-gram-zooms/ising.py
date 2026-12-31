"""Exact finite Ising ladders and shared-mask calibration. See ISING.md."""
import numpy as np
import pandas as pd
from scipy.stats import rankdata
from ising_data import MAPS, J, s, B

STATES=np.array([[-1,-1],[-1,1],[1,-1],[1,1]],float)
# Same fields in all three cases. Couplings are dimensionless.
MODELS={'ladder':(.75,.25),'zoom_only':(.75,0.),'uncoupled':(0.,0.)}
FIELD=.5
SPAN=32

def ladder(z,jzoom,jblock):
    """z has shape [positions, samples, 2]. Return both mean spins per rung.
    One sample is one whole mask on one geometry. No interaction across masks.
    """
    assert z.ndim==3 and z.shape[2]==2 and len(z)>0 and np.isfinite(z).all()
    trans=np.exp(jzoom*(STATES@STATES.T))
    w=FIELD*(z@STATES.T)+jblock*STATES.prod(axis=1)
    np.exp(w-w.max(axis=-1,keepdims=True),out=w)
    f=np.empty_like(w)
    q=np.ones_like(w[0])
    for j in range(len(z)):
        t=w[j]*q
        f[j]=t/t.sum(1,keepdims=True)
        q=f[j]@trans
    out=np.empty_like(z)
    q.fill(1.)
    for j in range(len(z)-1,-1,-1):
        t=f[j]*q
        out[j]=(t@STATES)/t.sum(1,keepdims=True)
        q=(w[j]*q)@trans.T
        q/=q.sum(1,keepdims=True)
    return out

def window_mean(m,span=SPAN):
    """Trapezoid mean over span+1 samples, occupying exactly span grid steps."""
    x=np.cumsum(m,axis=0)
    return (x[span:]-x[:-span]+.5*(m[:-span]-m[span:]))/span

def longest(ok):
    """Longest true run, breaking equal lengths at the earliest end."""
    j=np.arange(1,len(ok)+1)[:,None]
    lengths=j-np.maximum.accumulate(np.where(ok,0,j),axis=0)
    end=lengths.argmax(axis=0)
    size=lengths[end,np.arange(ok.shape[1])]
    return size,end-size+1,end

def score(m):
    """[zoom, grid, draw, block]. Return all three searches per sign."""
    means=window_mean(m)
    for sign in [1,-1]:
        for name,avg in [('all_grids',means),('center',means[:,:1])]:
            a=(sign*avg).min(axis=(1,3))
            start=a.argmax(0)
            yield name,sign,a.max(0),start[0],start[0]+SPAN
        ok=(sign*m>0).all(axis=(1,3))
        length,first,last=longest(ok)
        yield 'unanimous_run',sign,length,first[0],last[0]

def inclusive_rank(a):
    return rankdata(-np.asarray(a),method='max').astype(int)

def gather(fields,units):
    shape=(len(MAPS),2,2,J)
    std=fields['std'].reshape(shape)
    expected=fields['expected'].reshape(shape)
    mass=fields['mass'].reshape(shape)
    counts=fields['counts'].reshape(shape+(-1,))
    scale=2500. if units=='pp' else std[...,None]
    z=np.divide(counts-expected[...,None],scale,where=std[...,None]>1e-7,
                out=np.full(counts.shape,np.nan))
    # Use only zooms that pass for every map and block of this sum.
    valid=((std>1e-7)&(mass>=100)).all(axis=(0,1))
    for c,cloud in enumerate(['E','P']):
        ii=np.flatnonzero(valid[c])
        assert ii.size>SPAN and np.all(np.diff(ii)==1), 'split at gaps before fitting ladders'
        # Shape [zoom, geometry, mask, block].
        a=z[:,:,c,ii,:].transpose(2,0,3,1).copy()
        yield cloud,ii,a

def evaluate(fields,units,prefix):
    hits=fields['hits'].reshape(len(MAPS),2,2,J)
    mass=fields['mass'].reshape(hits.shape)
    df=pd.read_csv('ising_coarse.csv')
    for row in df.itertuples():
        i=MAPS.index(row.geometry)
        b=int(row.period=='later'); c=int(row.cloud=='P')
        j=np.argmin(abs(s-row.scale))
        assert abs(s[j]-row.scale)<1e-12 and hits[i,b,c,j]==row.hits
    size=fields['counts'].shape[-1]
    records=[]; observed=[]; values={}; winners={}
    for c,(cloud,ii,z) in enumerate(gather(fields,units)):
        print(cloud,'common zooms',len(ii),s[ii[0]],s[ii[-1]],flush=True)
        flat=z.reshape(len(ii),-1,2)
        for model,(jz,jb) in MODELS.items():
            m=ladder(flat,jz,jb).reshape(z.shape) if jz or jb else np.tanh(FIELD*z)
            assert np.max(abs(m))<=1+1e-12
            if model=='ladder':
                for k,j in enumerate(ii):
                    for i,name in enumerate(MAPS):
                        for b,period in enumerate(['first','later']):
                            observed.append([cloud,period,name,j-128,s[j],hits[i,b,c,j],mass[i,b,c,j],
                                             z[k,i,0,b],m[k,i,0,b]])
            for metric,d,v,lo,hi in score(m):
                key=(model,metric)
                desc=[cloud,d,s[ii[lo]] if hi>=lo else np.nan,s[ii[hi]] if hi>=lo else np.nan]
                records.append([*key,*desc,v[0],inclusive_rank(v)[0]])
                if key not in values or v[0]>values[key][0]:
                    winners[key]=desc
                values[key]=v if key not in values else np.maximum(values[key],v)
    pd.DataFrame(observed,columns=['cloud','period','geometry','log2_numerator_over_32','scale','hits',
                                   'mobile_mass' if prefix=='ising' else 'mean_rotation_hits',units,'mean_spin']).to_csv(prefix+'_profiles.csv',index=False,float_format='%.13g')
    cols=['model','test','cloud','direction','scale_lo','scale_hi','score']
    pd.DataFrame(records,columns=cols+['single_direction_rank']).to_csv(prefix+'_details.csv',index=False,float_format='%.13g')
    ranks=np.array([inclusive_rank(v) for v in values.values()])
    best=ranks.min(axis=0)
    out=[]
    raw={'reference_index':np.arange(size)}
    for k,((model,metric),v) in enumerate(values.items()):
        rank=int(ranks[k,0])
        raw[model+'_'+metric]=v
        out.append([model,metric,*winners[model,metric],v[0],np.median(v[1:]),np.quantile(v[1:],.95),
                    rank,size,rank/size,int((best<=rank).sum())])
    raw['min_rank']=best
    pd.DataFrame(raw).to_csv(prefix+'_controls.csv',index=False,float_format='%.17g')
    out=pd.DataFrame(out,columns=cols+['control_median','control_q95','rank','size','fraction','adjusted_rank'])
    out.to_csv(prefix+'_summary.csv',index=False,float_format='%.13g')
    print(out.to_string(index=False))
    print('Across all nine searches',int((best<=best[0]).sum()),'/',len(best))

    return ranks

def rotations(hits):
    counts=np.fromfile('ising_angles.bin','i').reshape(2,2,256,len(MAPS),J)
    counts=counts.transpose(3,0,1,4,2).astype(float)
    np.testing.assert_array_equal(counts[...,0].ravel(),hits)
    # Cross-check all means and lower ranks against a direct 256-angle calculation.
    for row in pd.read_csv('ising_coarse.csv').itertuples():
        g=MAPS.index(row.geometry)
        v=counts[g,int(row.period=='later'),int(row.cloud=='P'),np.argmin(abs(s-row.scale))]
        assert abs(v.mean()-row.rotation_mean_hits)<1e-6 and (v<=v[0]).sum()==row.lower_rank
    mean=counts.mean(-1)
    # All these family scores are invariant to permuting the grid maps by a
    # quarter turn. Verify the symmetry exactly before dropping duplicates.
    partner=[0,4,3,1,2,6,5,8,7]
    np.testing.assert_array_equal(np.roll(counts,-64,axis=-1),counts[partner])
    return dict(hits=hits,counts=counts[...,:64],expected=mean,mass=mean,std=counts.std(-1))

def run():
    with np.load('ising_fields.npz') as fields:
        assert fields['counts'].shape[-1]==B+1
        evaluate(fields,'z','ising')
        rot=rotations(fields['hits'])
    ranks=np.vstack([evaluate(rot,units,'ising_rot_'+units) for units in ['pp','z']])
    best=ranks.min(0)
    print('Combined rotation rank over both units',int((best<=best[0]).sum()),'/',len(best))

if __name__=='__main__':
    run()
