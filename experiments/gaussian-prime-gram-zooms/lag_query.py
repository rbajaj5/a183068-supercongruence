"""Evaluate an individual lag for two rows, without expanding any determinant."""
import argparse
import mpmath as mp
from lag_inputs import SERIES, SCALES, load

def query(left,i,right,j,lag,digits=24):
    if min(i,j)<0 or max(i,j)>=len(SCALES) or digits<1:
        raise ValueError('Expected zoom indices 0..384 and a positive precision')
    r,H,p,a,b=load()
    x=SERIES.index(left)*385+i
    y=SERIES.index(right)*385+j
    overlap=H[x].multiply(H[y]).tocsr()
    # Extra digits absorb argument growth and modest cancellation. The
    # decimal output is a numerical approximation, not a certified interval.
    with mp.workdps(digits+len(str(abs(lag)))+25):
        def terms():
            for idx,h in zip(overlap.indices,overlap.data):
                u=mp.mpc(int(a[idx]),int(b[idx]))**4/int(p[idx])**2
                yield int(h)*mp.re(u**lag)/2
        split=mp.fsum(terms())
        full=split+(-1 if lag%2 else 1)*int(r[x])*int(r[y])
        def sd2(t):
            return int(H[t].power(2).sum())
        def report(label,c,v1,v2):
            den=mp.sqrt(v1*v2)/2
            print(label,'cov',mp.nstr(c,digits),'corr',mp.nstr(c/den,digits) if den else 'undefined')
        print(left,SCALES[i],right,SCALES[j],'lag',lag,'shared split primes',overlap.nnz)
        v1,v2=sd2(x),sd2(y)
        report('split',split,v1,v2)
        report('centered',full,v1+2*int(r[x])**2,v2+2*int(r[y])**2)
        return full,split

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('left',choices=SERIES)
    parser.add_argument('i',type=int)
    parser.add_argument('right',choices=SERIES)
    parser.add_argument('j',type=int)
    parser.add_argument('lag',type=int)
    parser.add_argument('--digits',type=int,default=24)
    query(**vars(parser.parse_args()))
