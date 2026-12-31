"""Paired, directional zoom tails. The same control column acts on both blocks."""
import numpy as np
import pandas as pd
from scipy.stats import rankdata
from grids import names, N, s, J

CUTOFF=1.5
FRACTION=.05
COLS=('peak','top5_mean','excursion_area')

def upper_rank(samples):
    """Inclusive upper ranks. The observed column is ranked symmetrically."""
    return rankdata(-np.asarray(samples),method='max',axis=-1)

def min_rank_test(scores):
    """Re-rank best statistic-specific ranks, allowing arbitrary within-column dependence."""
    individual=upper_rank(scores)
    best=individual.min(axis=0)
    return individual, upper_rank(-best)

def statistics(u,valid):
    """Input rows are zooms, columns are joint draws. Invalid rows split runs."""
    x=np.maximum(np.where(valid[:,None],u,0),0.)
    assert valid.any()
    k=int(np.ceil(valid.sum()*FRACTION))
    peak=x.max(axis=0)
    tail=np.partition(x,-k,axis=0)[-k:].mean(axis=0)
    excess=np.maximum(x-CUTOFF,0)
    run=np.zeros(x.shape[1])
    best=np.zeros_like(run)
    for row in excess:
        run=np.where(row>0,run+row,0)
        best=np.maximum(best,run)
    return np.stack((peak,tail,best/32)),k

def support(u,valid,k):
    """Report the support of the observed statistic. A top-k set need not be contiguous."""
    x=np.maximum(np.where(valid,u,0),0.)
    peak=np.array([int(x.argmax())]) if x.max()>0 else np.array([],int)
    top=np.sort(np.argsort(-x,kind='stable')[:k])
    top=top[x[top]>0]
    ix=np.flatnonzero(x>CUTOFF)
    groups=np.split(ix,np.where(np.diff(ix)>1)[0]+1)
    best=max(groups,key=lambda z:float((x[z]-CUTOFF).sum()))
    return (peak,top,best)

def evaluate(model,units,kind,data,keep,sel,summary,detail,profile):
    scores=[]; descr=[]
    for i in sel:
        label=('E','P','timeE','timeP','E_minus_time','P_minus_time')[i]
        valid=keep[:,i].all(axis=0)
        for sign in (-1,1):
            direction='deficit' if sign<0 else 'excess'
            u=np.minimum(sign*data[0,i],sign*data[1,i])
            st,k=statistics(u,valid)
            scores.append(st)
            spans=support(u[:,0],valid,k)
            descr.append((label,direction,valid.sum(),k,spans))
            for j in np.flatnonzero(valid):
                profile.append((model,units,kind,label,direction,s[j],data[0,i,j,0],
                                data[1,i,j,0],max(0.,u[j,0])))
    # At every column repeat the search over BOTH signs and BOTH clouds.
    scores=np.stack(scores)
    mx=scores.max(axis=0)
    ranks,omni=min_rank_test(mx)
    size=mx.shape[1]
    summary.append((model,units,kind,size,*ranks[:,0],omni[0],omni[0]/size))
    for a,(label,direction,n,k,spans) in enumerate(descr):
        for j,metric in enumerate(COLS):
            y=scores[a,j]
            ix=spans[j]
            detail.append(dict(model=model,units=units,family=kind,cloud=label,direction=direction,
                          metric=metric,eligible=n,top_k=k,value=y[0],support=len(ix),
                          zoom_min=s[ix[0]] if ix.size else np.nan,zoom_max=s[ix[-1]] if ix.size else np.nan,
                          winning=bool(y[0]==mx[j,0]),rank_fixed=int(upper_rank(y)[0]),
                          rank_after_cloud_and_sign=int((mx[j]>=y[0]).sum()),size=size,
                          control_max_q95=np.quantile(mx[j,1:],.95)))
    return mx

def references():
    r=np.array([np.fromfile(f+'.bin.rot','<i4').reshape(256,J).T for f in names]).reshape(2,4,J,256)
    r=np.concatenate([r,r[:,:2]-r[:,2:]],axis=1)
    avg=r.mean(axis=-1)
    sd=r.std(axis=-1)
    good=(sd>0)&(np.concatenate([avg[:,:4],np.minimum(avg[:,:2],avg[:,2:4])],1)>=100)
    c=r-avg[...,None]
    yield 'rotation','pp',c*(100/N),good
    yield 'rotation','z',np.divide(c,sd[...,None],out=np.zeros_like(c),where=sd[...,None]>0),good
    for mode in ('base','fine','broad','sieved'):
        with np.load(mode+'.npz') as f:
            c=np.column_stack([f['actual'],f['draws']])-f['expectation'][:,None]
            sd=f['std']
            good=(sd>1e-7)&(f['moving']>=100)
            z=np.divide(c,sd[:,None],out=np.zeros_like(c),where=good[:,None])
            yield mode,'z',z.reshape(2,6,J,-1),good.reshape(2,6,J)

def analyze():
    summary=[];detail=[];profile=[];pools={}
    for model,units,data,keep in references():
        for kind,sel in [('Gram',[0,1]),('Gram_minus_time',[4,5])]:
            mx=evaluate(model,units,kind,data,keep,sel,summary,detail,profile)
            pools.setdefault(model,[]).append(mx)
    global_rows=[]
    for model,all_scores in pools.items():
        scores=np.vstack(all_scores)
        ranks,omni=min_rank_test(scores)
        global_rows.append((model,len(scores),scores.shape[1],ranks[:,0].min(),omni[0],omni[0]/scores.shape[1]))
    summary=pd.DataFrame(summary,columns=['model','units','family','size',*COLS,'omnibus_rank','omnibus_fraction'])
    summary.to_csv('tail_summary.csv',index=False)
    total=pd.DataFrame(global_rows,columns=['model','statistics','size','best_rank','omnibus_rank','omnibus_fraction'])
    total.to_csv('tail_joint.csv',index=False)
    details=pd.DataFrame(detail)
    details.to_csv('tail_details.csv',index=False,float_format='%.12g')
    traces=pd.DataFrame(profile,columns=['model','units','family','cloud','direction','zoom','first','later','shared'])
    traces.to_csv('tail_profiles.csv',index=False,float_format='%.12g')
    print(summary.to_string(index=False))
    print(total.to_string(index=False))
    print(details[details.winning & details.model.isin(['base','rotation']) & (details.family=='Gram')].to_string(index=False))

if __name__=='__main__':
    analyze()
