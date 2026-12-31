"""Compare the exact harmonic moments with finite sign counts."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import pandas as pd
import numpy as np
ink='#172e45'; muted='#536678'; blue='#245ca0'; green='#00786b'; orange='#9f491f'
plt.rcParams.update({'font.size':10,'text.color':ink,'axes.labelcolor':muted,
                     'xtick.color':muted,'ytick.color':muted,'xtick.major.size':0,'ytick.major.size':0,
                     **{'axes.spines.'+k:False for k in ['top','bottom','left','right']}})
data=pd.read_csv('angular_clouds.csv')
flips=pd.read_csv('angular_flips.csv')
fig=plt.figure(figsize=(12,6.45),facecolor='white')
fig.text(.048,.925,'From forced alternation to almost even sign counts',weight='bold',fontsize=20)
fig.text(.048,.87,'The index k advances through Gaussian Hecke characters. Each cloud and zoom stays fixed while k changes.',fontsize=11,color=muted)
a=fig.add_axes([.073,.24,.397,.47]); b=fig.add_axes([.565,.24,.4,.47])
for ax,title,cap in [(a,'Variance from the 1 + i orbit','Exact share in the harmonic-index limit'),(b,'Consecutive harmonics with opposite signs','First 4,096 pairs after subtracting the axis count')]:
    ax.text(0,1.19,title,transform=ax.transAxes,weight='bold',fontsize=13)
    ax.text(0,1.085,cap,transform=ax.transAxes,color=muted,fontsize=10)
    ax.set_xscale('log',base=2)
    ax.yaxis.set_major_formatter(PercentFormatter(1))
    ax.grid(axis='y',color='#dde5ec',lw=.8)
    ax.set_axisbelow(True)
    ax.set_xlabel('Zoom',labelpad=8)
a.set_xlim(.25,256);a.set_ylim(-.02,1.05)
a.set_xticks([.25,1,4,16,64,256],['¼×','1×','4×','16×','64×','256×'])
b.set_xlim(.46,300);b.set_ylim(.42,1.04)
b.set_yticks([.5,.6,.7,.8,.9,1])
b.set_xticks([.5,1,2,4,16,64,256],['½×','1×','2×','4×','16×','64×','256×'])
b.axhline(.5,color='#6c8091',ls='--',lw=1)
for cl,col in [('E',blue),('P',green)]:
    g=data[data.cloud==cl].pivot(index='zoom',columns='block',values='alternating_share')
    a.fill_between(g.index,g.min(axis=1),g.max(axis=1),color=col,alpha=.22)
    a.plot(g.index,g[1],color=col,lw=2.2)
    for i in [3,2,1]:
        f=flips[(flips.cloud==cl)&(flips.block==i)]
        if i==1: b.plot(f.zoom,f.flip_fraction,color=col,lw=1.5,zorder=3)
        b.scatter(f.zoom,f.flip_fraction,color=col,s=35 if i==1 else 14,alpha=1 if i==1 else .42,zorder=4,marker='o' if cl=='E' else 'D')
a.scatter([.840896],[.97476257],s=38,color=green,zorder=5)
a.annotate('97.48% at 0.841×',(.840896,.97476257),(3, .90),color=green,weight='bold',arrowprops=dict(arrowstyle='-',color=green))
b.text(4.5,.975,'All three blocks alternate\nat the coarse reference zooms.',fontsize=9.4,va='top',color=muted)
fig.text(.073,.077,'●  E     Full sum',color=blue,weight='bold',fontsize=10.5)
fig.text(.255,.077,'◆  E₁     Prime sum',color=green,weight='bold',fontsize=10.5)
fig.text(.48,.077,'Lines show block one. Shading and faint dots include blocks two and three.',fontsize=9.7,color=muted)
fig.savefig('angular_family.png',dpi=160)
