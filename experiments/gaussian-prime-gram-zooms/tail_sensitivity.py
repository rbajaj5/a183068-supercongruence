"""Recompute the 385-zoom analysis with improved Gram coordinates.

Keep the original uniform-time samples. Convert the extended Gram sums back
to binary64 before calling the original geometry and matched-grid programs.
"""
from pathlib import Path
import os, shutil, subprocess, sys, tempfile
import numpy as np
import pandas as pd
from grids import names, N, J

def main():
    home=Path(__file__).resolve().parent
    os.chdir(home)
    with tempfile.TemporaryDirectory(dir=home,prefix='recheck-') as tmp:
        d=Path(tmp)
        for part in ('grids.py','recurrent_tails.py','angular_tails.py','angular_means.csv','labels.so','rotate'):
            shutil.copy2(part,d/part)
        gram=[]
        for name in names:
            if 'time' in name:
                for suf in ('.bin','.bin.rot'): shutil.copy2(name+suf,d/(name+suf))
            else:
                a=np.fromfile(name+'.bin.prec',np.longdouble)
                assert a.size==2*N
                a.astype('<f8').tofile(d/(name+'.bin'))
                gram.append(name+'.bin')
        def run(*cmd):
            subprocess.run(cmd,cwd=d,check=True)
        run('./rotate',*gram)
        run(sys.executable,'grids.py')
        run(sys.executable,'recurrent_tails.py')
        run(sys.executable,'angular_tails.py')
        for filename in ('tail_summary','tail_joint','angular_tails'):
            shutil.copy2(d/(filename+'.csv'),'rechecked_'+filename+'.csv')
        stats=[]
        for filename in gram:
            suffix=filename+'.rot'
            delta=(np.fromfile(d/suffix,'<i4')-np.fromfile(suffix,'<i4')).reshape(256,J)
            stats.append((filename[:-4],int(np.count_nonzero(delta)),int(np.count_nonzero(delta[0])),
                          int(delta[0].sum()),int(np.abs(delta).max())))
        pd.DataFrame(stats,columns=['cloud','changed_counts','changed_axis_counts','axis_net_hits','max_abs_count_change']).to_csv('rotation_sensitivity.csv',index=False)
        for f in ('tail_summary','tail_joint'):
            a,b=(pd.read_csv(p+f+'.csv') for p in ('','rechecked_'))
            print(f,'maximum change in omnibus rank',abs(a.omnibus_rank-b.omnibus_rank).max())
if __name__=='__main__':
    main()
