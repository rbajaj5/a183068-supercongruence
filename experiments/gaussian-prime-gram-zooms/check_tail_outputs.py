"""Validate table relationships and produce corrected axis-aligned hit counts."""
from pathlib import Path
import numpy as np
import pandas as pd
from grids import J,N,s

def verify():
    events=pd.read_csv('precision_boundaries.csv')
    counts=pd.read_csv('precision_tails.csv')
    rates=pd.read_csv('scales.csv')
    check=pd.read_csv('precision_checks.csv')
    assert len(check)==counts.checks_mp.sum() and check.complex_ext_vs_mp.max()<2e-12
    assert counts.samples.sum()==4*N and counts.zoom_comparisons.sum()==4*N*J
    revised=[]
    sensitivity=pd.read_csv('rotation_sensitivity.csv').set_index('cloud')
    for key,period in [('gram','first'),('later','later')]:
        for label in ('E','P'):
            name=key+label
            orig=rates[(rates.period==period)&(rates.cloud==label)]
            np.testing.assert_allclose(orig.scale,s)
            dx=np.zeros(J,int)
            for row in events[events.cloud==name].itertuples():
                j=int(row.log2_numerator_over_32)+128
                assert abs(s[j]-row.scale)<1e-10
                dx[j]+=row.ref_hit-row.old_hit
            assert sensitivity.loc[name,'changed_axis_counts']==np.count_nonzero(dx)
            assert sensitivity.loc[name,'axis_net_hits']==dx.sum()
            for j,h in enumerate(orig.hits):
                revised.append((period,label,s[j],h,dx[j],h+dx[j],(h+dx[j])*100/N))
    pd.DataFrame(revised,columns=['period','cloud','scale','original_hits','delta','audited_hits','audited_pct']).to_csv(
        'audited_gram_hits.csv',index=False,float_format='%.12g')
    inv=pd.read_csv('inverse_all.csv')
    assert inv.iloc[-1].cloud=='all' and len(inv)==97
    for col in ('orbits','positive_union','both_zero','forward_only','inverse_only','gt_1e_8'):
        assert inv[col].iloc[:-1].sum()==inv[col].iat[-1]
    assert (inv.positive_union+inv.both_zero==inv.orbits).all()
    assert inv.forward_only.sum()==inv.inverse_only.sum()==inv.gt_1e_8.sum()==0
    for pre in ('','rechecked_'):
        q=pd.read_csv(pre+'angular_tails.csv')
        assert len(q)==12
        np.testing.assert_allclose(q.strict_lower_mass+q.upper_mass,1,atol=1e-10)
        np.testing.assert_allclose(q.lower_mass*90,q.lower_degrees,atol=1e-9)
        for section in ('summary','joint'):
            a=pd.read_csv(pre+'tail_'+section+'.csv')
            assert ((a.omnibus_rank>=1)&(a.omnibus_rank<=a['size'])).all()
            np.testing.assert_allclose(a.omnibus_rank/a['size'],a.omnibus_fraction)
    print('Validated angular measures, rank denominators, inverse support and all Gram count corrections.')
if __name__=='__main__':
    verify()
