"""Render directly from the tables in the repository."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import PercentFormatter
import pandas as pd
from ising_data import MAPS
ink='#152e45'
muted='#4f6478'
teal='#00796e'
blue='#235ea2'
rust='#b94529'
gray='#b2c3d1'
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','text.color':ink,
                     'axes.labelcolor':muted,'xtick.color':muted,'ytick.color':muted,
                     'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,
                     'axes.spines.bottom':False,'axes.titlesize':13,'axes.titleweight':'bold',
                     'axes.titlecolor':ink,'xtick.major.size':0,'ytick.major.size':0})
fig=plt.figure(figsize=(13.3,9.3),facecolor='white')
fig.text(.035,.947,'Which patterns survive a change of grid?',weight='bold',fontsize=21)
fig.text(.035,.906,'Nine cell rules   /   385 sampled zooms   /   Three successive blocks of 250,000 Gram points',color=muted,fontsize=12)
a=fig.add_axes([.131,.56,.331,.258])
b=fig.add_axes([.555,.56,.41,.258])
c=fig.add_axes([.131,.128,.331,.254])
d=fig.add_axes([.555,.128,.41,.254])
def title(ax,head,cap):
    ax.text(0,1.17,head,transform=ax.transAxes,fontsize=13,weight='bold',va='bottom')
    ax.text(0,1.05,cap,transform=ax.transAxes,fontsize=9.6,color=muted,va='bottom')
title(a,'A    The full sum can change sign','Hit rate minus rotation mean, in percentage points')
q=pd.read_csv('ising_coarse.csv')
for cloud,col,dy in [('E',blue,-.14),('P',teal,.14)]:
    g=q[q.cloud==cloud].pivot(index='geometry',columns='period',values='gap_pp').loc[MAPS]
    y=np.arange(9)+dy
    a.hlines(y,g['first'],g['later'],color=col,lw=1)
    a.scatter(g['first'],y,color=col,s=23,zorder=5)
    a.scatter(g['later'],y,facecolor='white',edgecolor=col,lw=1.3,s=23,zorder=6)
a.set_yticks(range(9),['Center','x + ¼','x − ¼','y + ¼','y − ¼','Stretch x','Stretch y','Metric +','Metric −'])
a.set_ylim(8.5,-.5)
a.set_xticks([-8,-6,-4,-2,0,2])
a.axvline(0,lw=1,color=muted)
a.grid(axis='x',alpha=.25)
a.set_axisbelow(True)
a.text(0,-.21,'E at 0.522×',transform=a.transAxes,color=blue,weight='bold')
a.text(.275,-.21,'E₁ at 0.841×',transform=a.transAxes,color=teal,weight='bold')
a.text(.59,-.21,'● first    ○ second',transform=a.transAxes,color=muted)
title(b,'B    A shared deficit across one doubling','E₁ minus its rotation mean across 18 grid and block pairs, in points')
p=pd.read_csv('ising_rot_pp_profiles.csv')
w=p[(p.cloud=='P')&(p.scale<=4)].groupby('scale').pp.agg(['min','median','max'])
b.axvspan(.557193,1.114387,color='#fde7cb',alpha=.93)
b.fill_between(w.index,w['min'],w['max'],color='#a2d8d0',alpha=.85)
b.plot(w.index,w['median'],color=teal,lw=2.3)
b.axhline(0,lw=.9,color=muted)
b.set_xscale('log',base=2)
b.set_xticks([.25,.5,1,2,4],['¼×','½×','1×','2×','4×'])
b.set_xlim(.25,4)
b.set_ylim(-5.3,2.0)
b.set_yticks([-5,-4,-3,-2,-1,0,1,2])
b.grid(axis='y',alpha=.17)
b.text(.788,1.07,'0.557–1.114×',ha='center',weight='bold',color='#925222',fontsize=9)
b.text(0,-.21,'Band shows the range. The dark line is the median.',transform=b.transAxes,color=muted)
title(c,'C    How much do more modes add?','Full sum E, share of centered variation in block two')
t=pd.read_csv('allocation_matched.csv')
m=t[(t.cloud=='E')&(t.profile=='zoom_only')&(t.metric=='transfer')]
x=m['rank']
ctrl=pd.read_csv('allocation_matched_controls.csv').filter(regex='^matched_E_zoom_only_transfer_').to_numpy()[1:]
c.fill_between(x,*np.quantile(ctrl,[.05,.95],axis=0),color='#dfe8f1')
c.plot(x,m.control_median,color=muted,ls='--',lw=1.6)
c.plot(x,m.score,color=blue,marker='o',lw=2,ms=5)
c.annotate('74.1%',xy=(1,.741),xytext=(1,.864),fontsize=11,weight='bold',color=blue)
c.set_xticks(x)
c.set_ylim(0,1)
c.yaxis.set_major_formatter(PercentFormatter(1))
c.set_xlabel('Number of modes fitted on the first block',labelpad=7)
c.grid(axis='y',alpha=.2)
c.text(0,-.317,'Band and dashes show the controls’ middle 90% and median.',transform=c.transAxes,color=muted,fontsize=9.3)
title(d,'D    The first mode on a third block','Variation captured by the same first-block direction')
h=pd.read_csv('holdout.csv')
y=np.array([3.4,2.6,1.,.2])
for i,(tab,cloud,col) in enumerate([(t,'E',blue),(h,'E',blue),(t,'P',teal),(h,'P',teal)]):
    r=tab[(tab.cloud==cloud)&(tab.metric=='transfer')&(tab['rank']==1)&(tab.profile=='zoom_only')].iloc[0]
    d.plot([r.control_median,r.score],[y[i]]*2,lw=2,color=gray)
    d.scatter(r.control_median,y[i],s=57,color=muted,zorder=3,marker='|',lw=2.1)
    d.scatter(r.score,y[i],s=60,color=col,zorder=5)
    d.text(r.score+.035,y[i],f'{r.score:.1%}',va='center',color=col,weight='bold')
d.set_yticks(y,['E  ·  2','E  ·  3','E₁  ·  2','E₁  ·  3'])
d.set_ylim(-.4,4.)
d.set_xlim(0,1.)
d.xaxis.set_major_formatter(PercentFormatter(1))
d.set_xlabel('Share of centered variation after smoothing',labelpad=7)
d.grid(axis='x',alpha=.23)
d.text(0,-.317,'Dots show the observed shares. Vertical marks show control medians.',transform=d.transAxes,color=muted,fontsize=9.3)
fig.savefig('ising.png',dpi=155)
