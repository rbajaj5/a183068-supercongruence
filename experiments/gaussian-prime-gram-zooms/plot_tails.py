"""Plot shared deficits and the empirical survival curves of numerical errors."""
import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt

ink='#1C334B'; muted='#50697A'; teal='#00766F'; rust='#BB422E'; neutral='#DAE3E8'
mpl.rcParams.update({'text.color':ink,'axes.labelcolor':ink,'axes.edgecolor':neutral,
                     'xtick.color':muted,'ytick.color':muted,'axes.spines.top':False,
                     'axes.spines.right':False,'font.size':10})
fig,(ax,bx)=plt.subplots(1,2,figsize=(12.8,5.3))
fig.subplots_adjust(left=.078,right=.974,wspace=.30,top=.73,bottom=.21)
fig.text(.04,.907,'Recurring deficits and numerical precision',weight='bold',fontsize=20)
fig.text(.04,.842,'Both panels use the same 500,000 Gram points. Each measures a different tail.',fontsize=11,color=muted)
t=pd.read_csv('tail_profiles.csv')
for label,c in [('E',teal),('P',rust)]:
    title='Full sum' if label=='E' else 'Prime sum'
    part=t[(t.model=='rotation')&(t.units=='pp')&(t.family=='Gram')&(t.cloud==label)&(t.direction=='deficit')]
    zoom=np.log2(part.zoom.values)
    y=part.shared.values
    ax.plot(zoom,y,color=c,linewidth=2,label=title)
    ax.fill_between(zoom,np.minimum(y,1.5),y,alpha=.115,color=c)
    for key,style in [('gram','-'),('later','--')]:
        f=key+label
        z0=np.fromfile(f+'.bin','<c16')
        z1=np.fromfile(f+'.bin.prec',np.clongdouble)
        err=np.sort(np.abs(z0-z1).astype(float))
        cuts=np.geomspace(1e-11,err.max(),700)
        n=len(err)-np.searchsorted(err,cuts,side='left')
        bx.plot(cuts,n/len(err),color=c,ls=style,lw=1.85,label=title+(' · first' if key=='gram' else ' · later'))
        bx.scatter(err[-1],1/len(err),color=c,s=12,zorder=4)
ax.axhline(1.5,ls=':',lw=1.2,c=muted)
ax.text(2.2,1.62,'1.5-point threshold',color=muted,fontsize=9)
ax.set_title('Smaller deficit across both blocks',loc='left',fontsize=13,pad=12,weight='bold')
ax.set_xticks([-4,-2,0,2,4,6,8],['1/16','1/4','1','4','16','64','256'])
ax.set(xlim=(-4,8),ylim=(-.07,4.6),xlabel='Zoom multiplier',ylabel='Deficit relative to rotations (percentage points)')
ax.legend(frameon=False,loc='upper right')
bx.set_title('Share of complex values above each error level',loc='left',fontsize=13,pad=12,weight='bold')
bx.set_xscale('log');bx.set_yscale('log')
bx.set(xlim=(1.e-11,5.e-9),ylim=(2e-6,1.2),xlabel='Absolute difference from extended precision',ylabel='Fraction at or above threshold')
bx.axvline(3e-10,color=muted,ls=':',lw=1.2)
bx.text(2.4e-10,6e-6,'Spot-check threshold',rotation=90,fontsize=9,va='bottom',ha='right',color=muted)
bx.legend(frameon=False,loc='lower left',fontsize=9)
for x in [ax,bx]:
    x.tick_params(which='both',length=0,pad=6)
    x.set_axisbelow(True)
    x.grid(axis='y',color=neutral,lw=.65)
fig.text(.078,.05,'Shading marks deficits above the threshold at sampled zooms.',color=muted,fontsize=9)
fig.text(.586,.05,'Each curve covers 250,000 complex values.',color=muted,fontsize=9)
fig.savefig('tails.png',dpi=170)
