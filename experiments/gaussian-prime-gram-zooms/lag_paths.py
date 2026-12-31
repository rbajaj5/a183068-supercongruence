"""Finite harmonic paths versus limiting covariance, with no wraparound."""
from lag_inputs import load, SCALES, SERIES
from lag_scan import LAGS
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def paths(K=4096):
    r,H,p,a,b=load()
    phi=4*np.arctan2(b,a)
    n=K+max(LAGS)
    B=np.empty((len(r),n))
    A=H.astype(float)
    for i in range(0,n,96):
        k=np.arange(i+1,min(i+96,n)+1)
        C=np.cos(phi[:,None]*k)
        B[:,i:i+len(k)]=A@C+r[:,None]*np.where(k%2,-1,1)
    V=r*r+H.power(2).sum(axis=1).A1/2
    valid=V>0
    assert np.max(np.abs(B[~valid]))==0
    prior=pd.read_csv('angular_flips.csv')
    for z in prior.itertuples():
        name=SERIES[(0 if z.cloud=='E' else 3)+int(z.block)-1]
        j=np.argmin(abs(SCALES-z.zoom))
        assert abs(SCALES[j]-z.zoom)<1e-8
        row=B[SERIES.index(name)*385+j]
        assert np.count_nonzero(row[:K]*row[1:K+1]<0)==z.flips
    return B,V

def compare(B,V):
    valid=V>0
    profile=pd.read_csv('lag_auto.csv')
    out=[]
    for d in LAGS:
        goal=profile.loc[profile.lag==d,'full_corr'].to_numpy()
        assert np.array_equal(np.isfinite(goal),valid)
        for k in (256,4096):
            sample=np.einsum('ij,ij->i',B[:,:k],B[:,d:d+k])
            est=np.divide(sample,k*V,out=np.full(len(V),np.nan),where=valid)
            gap=abs(goal-est)
            for name in SERIES+['all']:
                sl=slice(None) if name=='all' else slice(SERIES.index(name)*385,(SERIES.index(name)+1)*385)
                v=gap[sl]
                ix=np.nanargmax(v)+(sl.start or 0)
                out.append([name,d,k,np.isfinite(v).sum(),np.nanmedian(v),np.nanquantile(v,.95),
                            gap[ix],SERIES[ix//385],ix%385,goal[ix],est[ix]])
    df=pd.DataFrame(out,columns=['series','lag','K','defined','median_abs_gap','p95_abs_gap',
         'max_abs_gap','worst_series','worst_zoom_index','worst_limit','worst_finite'])
    df.to_csv('lag_paths.csv',index=False,float_format='%.12g')
    print(df[df.series=='all'].to_string(index=False))

def plot():
    data=pd.read_csv('lag_auto.csv')
    fig,axes=plt.subplots(2,2,figsize=(11.5,7),sharex=True,sharey=True)
    colors=['#194F80','#B74924','#087761']
    for i,col in enumerate(['full_corr','split_corr']):
        for j,name in enumerate(['gramE','gramP']):
            ax=axes[i,j]
            ax.axhline(0,lw=.7,color='#3E5366')
            for d,c in zip([1,2,8],colors):
                v=data[(data.series==name)&(data.lag==d)]
                ax.plot((v.zoom_index-128)/32,v[col],label='Lag '+str(d),color=c,lw=1.7)
            ax.set_yticks([-1,-.5,0,.5,1])
            ax.grid(axis='y',alpha=.2)
            ax.set_xlim(-4,8)
            ax.set_ylim(-1.06,1.06)
            ax.set_xticks(range(-4,9,2),['1/16','1/4','1','4','16','64','256'])
            ax.spines[['right','top']].set_visible(False)
            ax.spines[['left','bottom']].set_color('#aabbc7')
            if not j: ax.set_ylabel(['Centered correlation','Split-only correlation'][i])
            if not i: ax.set_title(['Full sum   E','Prime sum   E₁'][j],loc='left',weight='bold')
            if i: ax.set_xlabel('Zoom factor')
    fig.subplots_adjust(left=.09,right=.97,bottom=.16,top=.81,wspace=.1,hspace=.18)
    fig.text(.056,.93,'How harmonic lag changes the correlation',fontsize=18,weight='bold',color='#18344d')
    fig.text(.056,.88,'First Gram block  ·  385 zooms  ·  Limiting correlations over harmonic index',fontsize=11)
    fig.legend(*axes[0,0].get_legend_handles_labels(),loc='upper right',bbox_to_anchor=(.985,.963),frameon=False,ncol=3)
    fig.text(.056,.034,'The upper row includes the alternating term from 1 + i. The lower row removes it. Blank ranges have zero variance.',fontsize=10)
    fig.savefig('lag_profile.png',dpi=155)

if __name__=='__main__':
    compare(*paths())
    plot()
