"""Euler-number cross-checks and one extra split prime from arXiv:1212.3602."""
from math import comb
from csv import DictWriter
from verify_cm import gaussian,root,valuation,recover_trace,split_primes

def euler_test(limit):
    # Coefficients of sech(x), using cosh(x) sech(x)=1.
    E=[1]
    for n in range(2,limit+1,2):
        E.append(-sum(comb(n,2*j)*v for j,v in enumerate(E)))
    tested=0
    for p in split_primes(limit+3):
        q=p
        while q-q//p-2<=limit:
            n=q-q//p-2
            h=sum(pow(j,-2,q) for j in range(1,(q-1)//4+1) if j%p)
            assert (h-4*E[n//2])%q==0
            q*=p
            tested+=1
    return tested

def special(p):
    # We only need three O(p) sums to cover level two.
    assert p%4==1 and all(p%d for d in range(2,1+int(p**.5)))
    a,b=gaussian(p)
    t=(p-1)//4
    m=p*p
    h2=h3=0
    top=bottom=1
    prec=p**5
    for j in range(1,t+1):
        u=pow(j,-1,m)
        h2+=u*u
        h3+=u*u*u
        top=top*(j+t)%prec
        bottom=bottom*j%prec
    # Across all nonzero residues pair j with p-j.
    full=2*sum(pow(j,-2,m)+p*pow(j,-3,p) for j in range(1,2*t+1))%m
    h2%=m; h3%=p
    H=(t*full+h2-2*t*p*h3)%m
    R=top*pow(bottom,-1,prec)*pow(-4,-t,prec)%prec
    u=root(p,a,5)
    assert h2%p==0 and H%p==0
    assert valuation((R-u)%prec,p)==3 and valuation(H,p)==1
    assert recover_trace(p,R)==2*(a**4-6*a*a*b*b+b**4)
    return dict(p=p,a=a,b=b,H2_t_mod_p2=h2,H3_t_mod_p=h3,H2_p_mod_p2=full,
                H2_level2_mod_p2=H,level2_quotient=H//p,
                R1_mod_p5=R,unit_mod_p5=u,level1_v=valuation((R-u)%prec,p))

if __name__=='__main__':
    print('Independent Euler comparisons',euler_test(512))
    cases=[special(p) for p in (149,241,2946901)]
    assert [v['H2_level2_mod_p2'] for v in cases[:2]]==[4321,10363]
    with open('euler_check.csv','w') as f:
        w=DictWriter(f,fieldnames=list(cases[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(cases)
    print(cases)
