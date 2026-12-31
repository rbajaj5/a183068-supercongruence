"""Categorial agreement, prime-free parts, and exact Gaussian eñe products."""
from itertools import product
from fractions import Fraction
from math import comb, isqrt
import csv
from functools import lru_cache

def R(x,y): return ('/',x,y)
def L(x,y): return ('left',x,y)
lex={'a':R('sg','noun'),'an':R('sg','noun'),'two':R('pl','nouns'),
     'shtuka':'noun','shtukas':'nouns','eñe_product':'noun','eñe_products':'nouns',
     'legs':'nouns','polynomials':'nouns','with':R(L('sg','sg'),'pl'),
     'of':R(L('sg','sg'),'pl'),'is':L('sg',R('S','adj')),
     'are':L('pl',R('S','adj')),'mentioned':'adj'}

def parses(words):
    @lru_cache(None)
    def chart(i,j):
        if j==i+1: return {lex[words[i]]}
        out=set()
        for k in range(i+1,j):
            for a,b in product(chart(i,k),chart(k,j)):
                if isinstance(a,tuple) and a[0]=='/' and a[2]==b: out.add(a[1])
                if isinstance(b,tuple) and b[0]=='left' and b[1]==a: out.add(b[2])
        return out
    return 'S' in chart(0,len(words))

def digits(n,p):
    w=[]
    while n:
        n,r=divmod(n,p)
        w.append(r)
    return w[::-1]

def reversed_test(first,second_reversed):
    stack=list(first)
    while stack and stack[-1]==0: stack.pop()
    skip=True
    for a in second_reversed:
        if skip and not a: continue
        skip=False
        if not stack or stack.pop()!=a: return False
    return not stack

def part(m,p):
    while m%p==0:m//=p
    return m

def arithmetic(p):
    m=(p-1)//4
    residue=comb(2*m,m)*pow(-4,-m,p*p)%(p*p)
    t=pow(residue,4,p*p)
    y=t+((2*p*p-t)*pow(p*p,-1,64)%64)*p*p
    if y>2*p*p:y-=64*p*p
    assert abs(y)<=2*p*p
    tr=[2,Fraction(y,p*p)]
    for _ in range(9):
        tr.append(tr[1]*tr[-1]-tr[-2])
    a,b=next((isqrt(p-b*b),b) for b in range(1,isqrt(p)+1)
             if isqrt(p-b*b)**2+b*b==p)
    def power(k):
        x,y=1,0
        for _ in range(4*k):x,y=x*a-y*b,y*a+x*b
        return x,y
    for k,l in product(range(1,6),repeat=2):
        x,y=power(k)
        a1,b1=power(l)
        # Direct eigenvalue products give two conjugate pairs. Compare
        # coefficients of their quartic with the trace-recurrence side.
        u=Fraction(2*(x*a1-y*b1),p**(2*(k+l)))
        v=Fraction(2*(x*a1+y*b1),p**(2*(k+l)))
        m,n=tr[k+l],tr[abs(k-l)]
        assert [1,-u-v,2+u*v,-u-v,1]==[1,-m-n,2+m*n,-m-n,1]
        assert (u==2)+(v==2)==int(k==l)

def run():
    for subject,verb in [('two shtukas','are'),('a shtuka with two legs','is'),
                         ('two eñe_products','are'),('an eñe_product of two polynomials','is')]:
        for v in ('is','are'):
            assert parses((subject+' '+v+' mentioned').split())==(v==verb)
    print('8 agreement checks')
    for p in [2,3,5]:
        for m,n in product(range(1,257),repeat=2):
            w,v=digits(m,p),digits(n,p)
            assert reversed_test(w,v[::-1])==(part(m,p)==part(n,p))
        for d,j,u in product(range(1,25),range(1,65),range(1,49)):
            if u%p==0:continue
            v=part(d,p)
            assert (part(d*j,p)==u)==(u%v==0 and part(j,p)==u//v)
    print('196608 digit pairs and prime-free projection tests passed')
    with open('cm_checks.csv') as f:
        primes=sorted({int(row['p']) for row in csv.DictReader(f)})
    assert len(primes)==609
    for p in primes: arithmetic(p)
    print('15225 exact eñe products')
    h={5:11325,13:8}
    order=2*sum(n*n for n in h.values())
    print('Order at 1',order,'split variance',order/4)
    with open('angular_clouds.csv') as f:
        row=next(row for row in csv.DictReader(f) if row['cloud']=='P' and row['block']=='1'
                 and abs(float(row['zoom'])-2**(-.25))<1e-10)
    assert sum(h.values())==int(row['split'])
    assert abs((int(row['ramified'])**2+order/4)/250000**2-float(row['variance']))<1e-13

if __name__=='__main__':run()
