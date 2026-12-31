"""Audit the published profiles via the trace recurrence, without compiling C++."""
import numpy as np
import pandas as pd
from lag_inputs import load, ROWS, SERIES
from lag_scan import LAGS

def run():
    r,H,p,a,b=load()
    summary=pd.read_csv('lag_summary.csv')
    assert list(summary.lag)==list(LAGS)
    assert (summary.ordered_pairs==ROWS*ROWS).all()
    assert (summary[['full_corr_error','split_corr_error']].to_numpy()<1e-10).all()
    assert (summary[['full_abs_error','split_abs_error']].to_numpy()<.001).all()
    # Start with exact int64 numerators. The normalized recurrence uses long double.
    c=(p*p-8*a*a*b*b).astype(np.longdouble)/(p*p)
    vals={0:np.ones(len(p)),1:c}
    x,y=vals[0],vals[1]
    for j in range(2,max(LAGS)+1):
        x,y=y,2*c*y-x
        if j in LAGS:vals[j]=y
    basis=np.ascontiguousarray(np.stack([vals[j]*.5 for j in LAGS],axis=1),dtype=float)
    split=H.power(2).sum(axis=1).A1*.5
    var=split+r*r
    assert (summary.full_defined==np.count_nonzero(var)**2).all()
    assert (summary.split_defined==np.count_nonzero(split)**2).all()
    for typ in ['auto','cross']:
        df=pd.read_csv('lag_'+typ+'.csv')
        if typ=='auto':
            i=np.arange(ROWS)
            t=i.copy()
            assert df.series.to_list()==np.repeat(SERIES,385).tolist()*len(LAGS)
        else:
            i=np.arange(ROWS//2).reshape(3,-1).T.ravel()
            t=i+ROWS//2
            assert df.block.to_list()==(i//385+1).tolist()*len(LAGS)
        assert df.zoom_index.to_list()==(i%385).tolist()*len(LAGS)
        assert df.lag.to_list()==np.repeat(LAGS,len(i)).tolist()
        S=(H[i].multiply(H[t])@basis)
        full=S+(r[i]*r[t])[:,None]*(-1)**np.array(LAGS)
        for name,arr,v in [('full',full,var),('split',S,split)]:
            norm=np.sqrt(v[i]*v[t])[:,None]
            norm[norm==0]=np.nan
            goal=arr/norm
            np.testing.assert_allclose(df[name+'_cov'],arr.T.ravel(),rtol=1e-11,atol=2e-5)
            np.testing.assert_allclose(df[name+'_corr'],goal.T.ravel(),rtol=0,atol=2e-10,equal_nan=True)
        print('Recurrence agrees with all',len(df),typ,'rows.')

if __name__=='__main__':run()
