"""Rigorous probability brackets conditional on the six computed histograms.
Run after run_angular.sh has created alternation.csv. No rare-event sampling.
"""
import csv, math
from fractions import Fraction as F
from decimal import Decimal,localcontext
import numpy as np
from grids import sieve

def atan_bounds(d):
    s=sum(F((-1)**k,(2*k+1)*d**(2*k+1)) for k in range(60))
    return s,s+F(1,121*d**121)
a,b=atan_bounds(5)
c,d=atan_bounds(239)
PI=(16*a-4*d,16*b-4*c)

def rising(x,j):
    return math.prod((x+i for i in range(j)),start=F(1))

def root_bounds(x):
    den=10**92
    lo=math.isqrt((x.numerator*den**2)//x.denominator)
    return F(lo,den),F(lo+1,den)

def fmt(x,upper):
    with localcontext() as ctx:
        ctx.prec=14
        ctx.rounding='ROUND_CEILING' if upper else 'ROUND_FLOOR'
        return format(Decimal(x.numerator)/Decimal(x.denominator),'E')

def bracket(w,gap,L):
    n=len(w)
    z=sorted([F(gap,2*h) for h in w],reverse=True)
    assert n>=2 and 0<z[0]<=1 and z[1]<1
    # Constant factor squared. Squaring handles the odd-dimensional gamma.
    def leading_sq(pi):
        gamma2=(rising(F(1,2),(n+1)//2)**2*pi if n%2 else math.factorial(n//2)**2)
        return gap**n/((2*pi)**n*gamma2*math.prod(w))
    low=root_bounds(leading_sq(PI[1]))[0]
    high=root_bounds(leading_sq(PI[0]))[1]
    assert low>0
    if L is None:
        assert z[0]<1
        return low,high/root_bounds(1-z[0])[0]
    poly=[F(1)]+[F(0)]*(2*L)
    for v in z:
        a=[F(1)]
        for j in range(1,2*L+1):
            a.append(a[-1]*v*F((2*j-1)**2,4*j))
        poly=[sum(a[j]*poly[k-j] for j in range(k+1)) for k in range(2*L+1)]
    correction=sum(a/rising(F(n+2,2),j) for j,a in enumerate(poly))
    remainder=F(n,n-1)/(1-z[1])*(z[0]**(L+1)*rising(F(1,2),L+1)/rising(F(n,2),L+1)+z[1]**(L+1))
    return low*correction,high*(correction+remainder)

def repo_bound(n,delta):
    return min(delta/(1+delta),(1-1/(n+delta))**n)

def run():
    with open('alternation.csv') as f:
        events=list(csv.DictReader(f))
    rows=[]
    for cloud in ('E','P'):
        for block,prefix in enumerate(['gram','later','third'],1):
            e=next(v for v in events if v['cloud']==cloud and int(v['block'])==block and int(v['sign'])<0)
            l,h=float(e['lo_inclusive']),float(e['hi_exclusive_except_256'])
            scale=l+min(1e-8,(h-l)/2)
            z=np.abs(np.fromfile(prefix+cloud+'.bin.prec',np.longdouble).astype('d')).reshape(-1,2)
            y=z*scale
            margin=np.min(abs(y-np.floor(y)-.5))
            assert margin>1e-12 and y.max()<100
            x,b=(y+.5).astype('i').T
            norm=x*x+b*b
            good=(x>0)&(b>0)&(norm>2)&sieve(int(norm.max()))[norm]
            p,w=np.unique(norm[good],return_counts=True)
            w=list(map(int,w))
            ram=int(np.sum(norm==2))
            gap=sum(w)-ram
            assert gap==-int(e['margin_at_lo']) and gap>0
            # Form four independent sums by isolating the three largest weights.
            groups=sorted(w,reverse=True)
            groups=groups[:3]+[sum(groups[3:])]
            assert min(groups)>0
            delta=F(ram,max(groups))
            bound=repo_bound(4,delta)
            L=40 if min(w)*2==gap else (24 if min(w)==1 else 12)
            lo,hi=bracket(w,gap,L)
            assert hi-lo<lo*F(1,10**7) and hi<1-bound
            if 2*min(w)>gap:
                l0,h0=bracket(w,gap,None)
                assert l0<=lo and hi<h0
            rows.append(dict(cloud=cloud,block=block,zoom=repr(scale),boundary_margin=margin,
                ramified=ram,split=sum(w),gap=gap,n=len(p),prime_weights=' '.join(f'{q}:{j}' for q,j in zip(p,w)),
                largest_group=max(groups),repo_agreement_bound=str(bound),degree=2*L,
                disagreement_lower=fmt(lo,False),disagreement_upper=fmt(hi,True)))
            print(cloud,block,scale,gap,len(w),round(float(bound),6),fmt(lo,False),fmt(hi,True),flush=True)
    with open('small_deviation.csv','w') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
if __name__=='__main__':
    run()
