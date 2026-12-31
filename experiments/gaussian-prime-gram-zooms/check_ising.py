"""Validate ranks directly from the public CSVs, plus third-block spot checks."""
import numpy as np
import pandas as pd
import mpmath as mp
from scipy.stats import rankdata
from allocation import independent_chains

def verify_csv():
    rotation=[]
    for pre in ('ising','ising_rot_pp','ising_rot_z','allocation_matched','allocation_rotation','holdout'):
        ising=pre.startswith('ising')
        t=pd.read_csv(pre+('_summary' if ising else '')+'.csv')
        raw=pd.read_csv(pre+'_controls.csv',float_precision='round_trip')
        np.testing.assert_array_equal(raw.reference_index,np.arange(len(raw)))
        ranks=[]
        for r in t.itertuples():
            if ising: name=r.model+'_'+r.test
            elif pre=='holdout': name='_'.join((r.cloud,r.profile,r.metric))
            else: name='_'.join((r.reference,r.cloud,r.profile,r.metric,str(r.rank)))
            v=raw[name].to_numpy()
            assert np.isclose(v[0],r.score) and len(v)==r.size
            assert np.isclose(np.median(v[1:]),r.control_median)
            rk=rankdata(-v,method='max')
            assert rk[0]==(r.rank if ising else r.tail_rank)==int((v>=v[0]).sum())
            ranks.append(rk)
        ranks=np.array(ranks)
        best=ranks.min(axis=0)
        np.testing.assert_array_equal((best[None,:]<=ranks[:,0,None]).sum(1),t.adjusted_rank)
        if 'min_rank' in raw: np.testing.assert_array_equal(best,raw.min_rank)
        if pre.startswith('ising_rot_'): rotation.append(best)
        if pre.startswith('allocation'):
            ix=t.transfer_search_rank.notna()
            sub=ranks[ix].min(axis=0)
            np.testing.assert_array_equal((sub[None,:]<=ranks[ix,0,None]).sum(1),t.loc[ix,'transfer_search_rank'])
        print(pre,'best rank after accounting for the search',int((best<=best[0]).sum()),'/',len(best))
    v=np.min(rotation,axis=0)
    print('Both rotation units combined',int((v<=v[0]).sum()),'/',len(v))

def check_third():
    # Verify that the same first direction was used for both later blocks.
    from allocation import project
    m=pd.read_csv('ising_profiles.csv')
    q=pd.read_csv('holdout_profiles.csv')
    tests=pd.read_csv('holdout.csv')
    for cloud in ('E','P'):
        a=q[q.cloud==cloud]
        X,Y=[a.pivot(index='scale',columns='geometry',values=k).values for k in ('first_z','third_z')]
        prev=m[(m.cloud==cloud)&(m.period=='first')].pivot(index='scale',columns='geometry',values='z')
        np.testing.assert_allclose(prev.values,X,atol=1e-9)
        for label,fn in [('raw',lambda v:v),('zoom_only',independent_chains)]:
            _,scores=project(fn(X)[None],fn(Y)[None])
            for t in tests[(tests.cloud==cloud)&(tests.profile==label)].itertuples():
                np.testing.assert_allclose(scores[t.metric][0,t.rank-1],t.score,atol=1e-10)
    with mp.workdps(40):
        pts=np.array([np.fromfile('third'+c+'.bin.prec',np.clongdouble) for c in ('E','P')])
        for i in (0,1,32145,85464,124999,175133,249999):
            t=mp.grampoint(500001+i)
            v=[mp.exp(1j*t*mp.log(k))/mp.sqrt(k) for k in range(1,1+int(mp.sqrt(t/(2*mp.pi))))]
            out=[sum(v),sum(d for k,d in enumerate(v,1) if k>1 and all(k%d for d in range(2,1+int(k**.5))))]
            np.testing.assert_allclose(pts[:,i],np.array(out,dtype=complex),atol=3e-12,rtol=0)

if __name__=='__main__':
    verify_csv()
    check_third()
