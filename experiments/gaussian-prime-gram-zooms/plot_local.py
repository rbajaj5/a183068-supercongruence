"""Show how strongly the reference law changes the scale profile."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

def run():
    d=pd.read_csv('local_profiles.csv')
    maxima=pd.read_csv('local_maxima.csv')
    summary=pd.read_csv('local_summary.csv')
    assert len(d)==2310 and len(maxima)==4000
    for (mode,side),g in maxima.groupby(['mode','side']):
        z=d[mode+'_z']
        ok=z.notna()
        np.testing.assert_allclose(z[ok],((d.raw-d[mode+'_mean'])/d[mode+'_sd'])[ok],atol=1e-7)
        v=abs(z) if side=='absolute' else z
        row=summary.loc[(summary['match']==mode)&(summary.side==side)&(summary.cloud=='both')].iloc[0]
        assert np.isclose(v.max(),g.maximum.iloc[0]) and np.isclose(v.max(),row.maximum)
        assert np.count_nonzero(g.maximum>=g.maximum.iloc[0]-1e-10)==row['rank']
        assert ok.sum()==row.eligible
    colors=['#124C72','#B24122','#087960']
    plt.rcParams.update({'font.size':10,'text.color':'#192f40','axes.labelcolor':'#192f40',
                         'axes.titleweight':'bold','axes.spines.top':False,'axes.spines.right':False})
    fig,ax=plt.subplots(2,2,figsize=(11.4,6.9),sharex=True,sharey='row')
    for i,(field,title) in enumerate([('harmonic_z','Harmonic law'),('base_z','Matched grid')]):
        for j,cl in enumerate(['E','P']):
            a=ax[i,j]
            for block,color in enumerate(colors,1):
                g=d[(d.cloud==cl)&(d.block==block)]
                a.plot(np.log2(g.zoom),g[field],color=color,lw=1.45,alpha=.91,label='Block '+str(block))
            a.axhline(0,lw=.85,color='#385267',zorder=0)
            a.set_axisbelow(True)
            a.grid(axis='y',color='#dfE6eb')
            a.set_xlim(-4,8.06)
            a.set_xticks([-4,-2,0,2,4,6,8],['1/16','1/4','1','4','16','64','256'])
            a.set_yticks([-1,0,2,4,6,8,10] if i==0 else [-4,-3,-2,-1,0,1,2])
            a.spines[['bottom','left']].set_color('#c0cbd3')
            if not i:a.set_title('Full sum   E' if not j else 'Prime sum   E₁',loc='left',pad=8)
            if not j:a.set_ylabel(title+'  (SD)',labelpad=9)
            if i:a.set_xlabel('Zoom factor',labelpad=6)
    fig.subplots_adjust(left=.081,right=.977,bottom=.16,top=.824,hspace=.185,wspace=.105)
    fig.text(.053,.938,'The same log determinant under two reference laws',weight='bold',fontsize=17)
    fig.text(.053,.889,'Harmonic 1 at each zoom, centered and scaled using the indicated reference law.',fontsize=11)
    fig.legend(*ax[0,0].get_legend_handles_labels(),loc='upper right',bbox_to_anchor=(.987,.94),frameon=False,ncol=3,columnspacing=1.4)
    fig.text(.053,.035,'Blank ranges have no split hits or insufficient variation under matching. Vertical scales differ by row.',fontsize=10)
    fig.savefig('local_comparison.png',dpi=166)
if __name__=='__main__':run()
