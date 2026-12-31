"""Static overview for the replication package."""
import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D
from grids import sieve
navy='#152F46';muted='#4B6476';teal='#007C78';red='#BB4238';sea='#ABDCD7';light='#DDE7ED'
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'text.color':navy,'axes.labelcolor':muted,
                     'xtick.color':muted,'ytick.color':muted,'axes.edgecolor':light,'axes.spines.top':False,'axes.spines.right':False})
d=pd.read_csv('scales.csv')
b=pd.read_csv('octaves.csv')
fig=plt.figure(figsize=(12,10.3))
fig.text(.065,.951,'Gram clouds on a Gaussian-prime grid',fontsize=23,weight='bold')
fig.text(.065,.919,'Each shaded square rounds to a Gaussian prime. The red dots show the first 250,000 Gram samples per cloud.',fontsize=11,color=muted)
prime=sieve(500)
for i,(label,tag,x0,r) in enumerate([('Full sum  E','E',3,6.05),('Prime sum  E₁','P',0,3.66)]):
    xleft=.075+i*.493
    sub=d[(d.period=='first')&(d.cloud==tag)]
    peak=sub.loc[sub.rotation_gap_pp.abs().idxmax()]
    scale=peak.scale
    z=np.fromfile('gram'+tag+'.bin','<c16')*scale
    fig.text(xleft,.871,f'{label}     /     {scale:.3f}×',fontsize=14,weight='bold')
    ax=fig.add_axes([xleft,.506,.365,.342])
    ax.set_aspect('equal')
    ax.set(xlim=(x0-1.18*r,x0+1.18*r),ylim=(-r,r))
    for x in range(-11,12):
        for y in range(-8,9):
            if (prime[x*x+y*y] if x*y else ((abs(x+y)%4==3) and prime[abs(x+y)])):
                ax.add_patch(Rectangle((x-.5,y-.5),1,1,facecolor=sea,alpha=.65,lw=0))
                ax.plot(x,y,'+',color=teal,ms=6,mew=1.2,zorder=4)
    ax.axvline(0,color=muted,alpha=.42,lw=.7)
    ax.axhline(0,color=muted,alpha=.42,lw=.7)
    ax.scatter(z.real,z.imag,s=.6,color=red,alpha=.125,linewidth=0,rasterized=True)
    ax.set_xlabel('Scaled real part'); ax.set_ylabel('Scaled imaginary part')
    for spine in ax.spines.values():spine.set_visible(True)
    ax.tick_params(length=0,pad=5)
    fig.text(xleft,.43,f'{peak.rate_pct:.2f}% hit rate    /    {peak.rotation_mean_pct:.2f}% rotation mean',fontsize=11,color=navy)
fig.text(.075,.35,'Orientation effect',fontsize=14,weight='bold')
fig.text(.075,.323,'Hit rate minus the mean over 256 orientations',color=muted)
fig.text(.568,.35,'Prime-label effect',fontsize=14,weight='bold')
fig.text(.568,.323,'Mean excess over matched grids, by doubling interval',color=muted)
for i in (0,1):
    left=.075+i*.493
    a=fig.add_axes([left,.126,.375,.17])
    a.axhline(0,c=muted,lw=.85,zorder=0)
    a.grid(axis='y',c=light,lw=.6,zorder=0)
    a.set_axisbelow(True)
    for tag,color,mark in [('E',teal,'o'),('P',red,'s')]:
        if not i:
            sub=d[(d.period=='first')&(d.cloud==tag)]
            pk=sub.loc[sub.rotation_gap_pp.abs().idxmax()]
            a.plot(np.log2(sub.scale),sub.rotation_gap_pp,color=color,lw=1.45)
            a.scatter(np.log2(pk.scale),pk.rotation_gap_pp,color=color,s=32,marker=mark)
        else:
            sub=b[(b.period=='first')&(b.cloud==tag)]
            sub=sub[sub.base_z.notna()]
            a.plot(np.log2(sub.lo)+.5,sub.base_gap_pp,color=color,lw=1.55,marker=mark,ms=5)
    if not i:
        a.set_xticks([-4,-2,0,2,4,6,8],['1/16','1/4','1','4','16','64','256'])
        a.set(xlim=(-4.08,8.08),ylim=(-4.9,1.8),ylabel='Percentage points',xlabel='Zoom multiplier')
    else:
        a.set_xticks([0,2,4,6,8],['1','4','16','64','256'])
        a.set(xlim=(-.1,8.12),ylim=(-.108,.085),ylabel='Percentage points',xlabel='Zoom interval boundaries')
    a.tick_params(length=0,pad=5)
fig.legend(handles=[Line2D([0],[0],color=teal,marker='o',label='Full sum'),Line2D([0],[0],color=red,marker='s',label='Prime sum')],loc='lower left',bbox_to_anchor=(.065,.019),ncol=2,frameon=False)
fig.text(.395,.04,'Right panel includes intervals with enough interchangeable sites for the test.',fontsize=9.5,color=muted)
fig.savefig('overview.png',dpi=170)
