"""Audit numerical error tails and unrotated Gaussian-prime cell assignments.

Run python3 precision.py in this directory after generating the four Gram
clouds. This driver builds a temporary C++17 helper and leaves native binary
long-double pairs in <cloud>.bin.prec, and 500000 times in gram_times.bin.prec.
Only the CSV summaries are intended for version control.
"""
from pathlib import Path
import csv
import os
import subprocess
import tempfile
import mpmath as mp
import numpy as np

N=250000
THRESH=3e-10
WINDOW=2e-12
CLOUDS=('gramE','gramP','laterE','laterP')
GRID=np.exp2(np.arange(-128,257)/32)


def build_and_run():
    env=dict(os.environ)
    env['OMP_NUM_THREADS']=str(min(4,int(env.get('OMP_NUM_THREADS','4'))))
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'precision'
        subprocess.run([env.get('CXX','g++'),'-O3','-std=c++17','-ffp-contract=off',
                        '-fopenmp','precision.cpp','-o',str(exe)],check=True)
        params=' '.join([str(np.dtype(np.longdouble).itemsize)]+[format(v,'.17g') for v in GRID])
        subprocess.run([str(exe)],input=params+'\n',text=True,check=True,env=env)


def mpreal(x):
    # Avoid rounding long double via a Python float.
    a,b=x.as_integer_ratio()
    return mp.mpf(a)/b


def mpcomplex(x):
    return mp.mpc(mpreal(x.real),mpreal(x.imag))


def recalc(n,terms):
    t=mp.grampoint(int(n))
    m=int(mp.sqrt(t/(2*mp.pi)))
    full=mp.mpc(0)
    sub=mp.mpc(0)
    for k in range(1,m+1):
        logk,amp,prime=terms[k]
        v=mp.exp(mp.j*t*logk)*amp
        full+=v
        if prime: sub+=v
    return t,full,sub


def mp_cell(x):
    return int(mp.sign(x)*mp.floor(abs(x)+mp.mpf('.5')))


def summary():
    mp.mp.dps=50
    terms={k:(mp.log(k),1/mp.sqrt(k),k>1 and all(k%d for d in range(2,k)))
           for k in range(1,257)}
    times=np.fromfile('gram_times.bin.prec',np.longdouble)
    assert len(times)==2*N and times[0]>23 and np.all(np.diff(times)>0)
    with open('precision_boundaries.csv',newline='') as f:
        events=list(csv.DictReader(f))
    checks=[]
    summaries=[]
    for name in CLOUDS:
        w=np.fromfile(name+'.bin','<c16')
        r=np.fromfile(name+'.bin.prec',np.clongdouble)
        assert len(w)==len(r)==N and np.isfinite(r).all()
        err=np.abs(r-w)
        offset=1 if name.startswith('gram') else N+1
        cloud_events=[e for e in events if e['cloud']==name]
        boundary={}
        for e in cloud_events:
            boundary.setdefault(int(e['n'])-offset,[]).append(e)
        worst=np.argsort(err)[-10:]
        close=np.flatnonzero(np.abs(err-THRESH)<=WINDOW)
        # Include both the original spot checks and the observed error tails.
        sample={0,1,2,10,100,1000,12345,124999,249999}
        ids=sorted(sample | set(worst) | set(close) | set(boundary))
        adjusted=int(np.sum(err>THRESH))
        for k in ids:
            n=int(k+offset)
            t,full,sub=recalc(n,terms)
            ref=full if name.endswith('E') else sub
            terr=abs(mpreal(times[n-1])-t)
            secondary=abs(mpcomplex(r[k])-ref)
            primary=abs(mpcomplex(w[k])-ref)
            assert terr<mp.mpf('2e-13') and secondary<mp.mpf('2e-12'), (name,n,terr,secondary)
            adjusted+=int(primary>mp.mpf('3e-10'))-int(err[k]>THRESH)
            for e in boundary.get(k,()):
                scale=mp.power(2,mp.mpf(e['log2_numerator_over_32'])/32)
                cell=(mp_cell(scale*ref.real),mp_cell(scale*ref.imag))
                assert cell==(int(e['ref_x']),int(e['ref_y'])),(name,n,e,cell)
            why='|'.join(q for q,u in [('spot',sample),('top10',worst),('boundary',boundary),
                                        ('threshold',close)] if k in u)
            checks.append(dict(cloud=name,n=n,reason=why,gram_ext_vs_mp=float(terr),
                               complex_ext_vs_mp=float(secondary),complex_double_vs_mp=float(primary)))
        p=np.quantile(err,[.5,.9,.99,.999,.9999])
        row=dict(cloud=name,samples=N,median=p[0],q90=p[1],q99=p[2],q999=p[3],q9999=p[4],
                 expected_shortfall_99=np.sort(err)[-N//100:].mean(),max=err.max(),
                 worst_n=int(err.argmax()+offset),above_3e_10_ext=int(np.sum(err>THRESH)),
                 above_3e_10_refined=adjusted,checks_mp=len(ids),zoom_comparisons=N*len(GRID),
                 cell_changes=sum((e['old_x'],e['old_y'])!=(e['ref_x'],e['ref_y'])
                                  for e in cloud_events),
                 hit_changes=sum(e['old_hit']!=e['ref_hit'] for e in cloud_events))
        summaries.append(row)
        print(name, 'max',float(row['max']), 'worst index',row['worst_n'],
              'above threshold (extended, refined)', row['above_3e_10_ext'],adjusted,
              'cell and hit changes',row['cell_changes'],row['hit_changes'],flush=True)
    for target,rows in [('precision_tails.csv',summaries),('precision_checks.csv',checks)]:
        with open(target,'w',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
            writer.writeheader()
            writer.writerows(rows)
    print('50-digit checks',len(checks),'at',len({v['n'] for v in checks}),'distinct n')
    print('maximum extended vs mpmath discrepancy',max(v['complex_ext_vs_mp'] for v in checks))


if __name__=='__main__':
    build_and_run()
    summary()
