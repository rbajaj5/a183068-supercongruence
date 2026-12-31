"""Validate three ways of counting, summarize benchmarks and adjust over the scan."""
from grids import names,N,s,J,B
import numpy as np
import pandas as pd
tags=['E','P','timeE','timeP','E_minus_time','P_minus_time']
period=['first','later']
sums=[]
def record(mode,band,stat,block,x,xx,axis,valid):
    # x and xx have dimensions cloud x scale x replicate. Replicate zero is observed.
    for family,sel in [('Gram',[0,1]),('all',[0,1,2,3,4,5]),('contrast',[4,5]),('E',[0]),('P',[1])]:
        v=np.abs(x[sel])
        v=np.where(valid[sel,:,None],v,-np.inf)
        i,j=np.unravel_index(v[:,:,0].argmax(),v.shape[:2])
        peaks=np.max(v,axis=(0,1))
        p=(peaks>=peaks[0]-1.e-10).mean()
        sums.append(dict(period=period[block],grid=mode,scope=band,metric=stat,family=family,cloud=tags[sel[i]],zoom_or_lower=axis[j],
                         score=x[sel[i],j,0],gap_pp=xx[sel[i],j,0],eligible_rows=valid[sel].sum(),reference_size=len(peaks),
                         rank_incl_observed=round(p*len(peaks)),tail_fraction=p,ref95=np.quantile(peaks[1:],.95)))
def longframe(scales):
    return pd.DataFrame(dict(period=np.repeat(period,6*len(scales)),cloud=np.tile(np.repeat(tags,len(scales)),2),scale=np.tile(scales,12)))

curves=longframe(s)
octs=longframe(2.**np.arange(-4,8))
octs.rename(columns={'scale':'lo'},inplace=True)
octs['hi']=2*octs['lo']
ext=pd.read_csv('extrema.csv',float_precision='round_trip')
R=np.array([np.fromfile(n+'.bin.rot','<i4').reshape(256,J).T for n in names])
assert np.array_equal(R[:,:,0].ravel(),np.load('orbits.npz')['raw'])
for name,r in zip(names,R):
    e=ext[ext.file==name+'.bin']
    assert np.array_equal(r[::32,0],np.r_[e.hits_lo.values,e.hits_hi.values[-1]])
    for i,(_,row) in enumerate(e.iterrows()):
        y=r[32*i:32*(i+1)+1,0]
        assert y.min()>=row.min_hits and y.max()<=row.max_hits
    z=np.fromfile(name+'.bin','<c16')
    # Direct check of first attained maximum via the crossing quotient convention.
    peak=e.loc[e.max_frac.idxmax()]
    a=np.abs(z.real); b=np.abs(z.imag)
    def quant(t):
        v=(t*peak.max_scale+.5).astype(int)
        with np.errstate(divide='ignore'):
            v-=((v-.5)/t>peak.max_scale)&(v>0)
            v+=((v+.5)/t<=peak.max_scale)&(t>0)
        return v
    a,b=quant(a),quant(b)
    from grids import sieve
    pp=sieve(int((a*a+b*b+a+b+4).max()))
    count=(((a*b>0)&pp[a*a+b*b])|((a*b==0)&pp[a+b]&((a+b)%4==3))).sum()
    assert count==peak.max_hits,(name,count,peak.max_hits)
R=R.reshape(2,4,J,256)
R=np.concatenate([R,R[:,:2]-R[:,2:]],1)
mu=R.mean(-1)
sd=R.std(-1)
D=(R-mu[...,None])/2500
Z=np.divide(D*2500,sd[...,None],out=np.zeros_like(D),where=sd[...,None]>0)
valid=(sd>0)&(np.concatenate([mu[:,:4],np.minimum(mu[:,:2],mu[:,2:4])],1)>=100)
curves['hits']=R[...,0].ravel()
curves['rate_pct']=curves.hits/2500
curves['rotation_mean_pct']=mu.ravel()/2500
curves['rotation_gap_pp']=D[...,0].ravel()
curves['rotation_z']=np.where(valid,Z[...,0],np.nan).ravel()
for i in (0,1):
    record('rotation','385 zooms','pp',i,D[i],D[i],s,np.ones((6,J),bool))
    record('rotation','385 zooms','z',i,Z[i],D[i],s,valid[i])
for band,df,axis in [('385 zooms',curves,s),('octave means',octs,2.**np.arange(-4,8))]:
    for mode in ['base','sieved','broad','fine']:
        prefix=('' if band=='385 zooms' else 'int-')+mode
        a=np.load(prefix+'.npz')
        rho=np.load(prefix+'-rho.npy')
        actual,expected,std,moving=[a[k] for k in ('actual','expectation','std','moving')]
        draws=a['draws']
        good=(std>1e-7)&(moving>=100)
        assert np.all(np.abs(rho[good])<=1+1.e-8)
        C=(np.column_stack([actual,draws])-expected[:,None])
        Z=np.divide(C,std[:,None],out=np.zeros_like(C),where=std[:,None]>1.e-7)
        # A single common permutation applies to both time blocks, both sums and all zooms.
        assert np.abs(Z[good,1:].mean(1)).max()<.25
        assert np.abs(Z[good,1:].std(1)-1).max()<.22
        df[mode+'_gap_pp']=C[:,0]/2500
        df[mode+'_sd_pp']=std/2500
        df[mode+'_z']=np.where(good,Z[:,0],np.nan)
        df[mode+'_rho']=rho
        df[mode+'_mobile_mass']=moving
        if mode=='base' and band=='385 zooms':
            df['matched_mean_pct']=df.rate_pct-df[mode+'_gap_pp']
        if mode=='base':
            df['base_q025_pp'],df['base_q975_pp']=np.quantile(C[:,1:],(.025,.975),axis=1)/2500
        D=C.reshape(2,6,len(axis),-1)/2500
        Z=Z.reshape(D.shape)
        good=good.reshape(D.shape[:3])
        for i in (0,1):
            record(mode,band,'z',i,Z[i],D[i],axis,good[i])
            record(mode,band,'pp',i,D[i],D[i],axis,np.ones_like(good[i],bool))
for x,fn in [(curves,'scales'),(octs,'octaves'),(pd.DataFrame(sums),'scan_summary')]:
    x.to_csv(fn+'.csv',index=False,float_format='%.12g')
print('All endpoints, direct counts, sampled extrema bounds, calculated maxima and null moment checks passed.')
df=pd.DataFrame(sums)
print(df[(df.family=='Gram')].to_string(index=False))
