"""Reconstruct Jerby's sums using the definition in arXiv:2610.21952."""
import numpy as np
import scipy.special as sp
import mpmath as mp

N = 250000

def gram(index):
    x = (np.asarray(index, dtype=float) + .125)
    t = 2*np.pi * x / sp.lambertw(x/np.e).real
    for _ in range(3):
        w = 0.25 + 0.5j*t
        theta = sp.loggamma(w).imag - .5*t*np.log(np.pi)
        t -= (theta-np.pi*index) / (.5*(sp.digamma(w).real-np.log(np.pi)))
    return t

def sums(t):
    m = np.floor(np.sqrt(t/(2*np.pi))).astype(int)
    prime=np.ones(1+m.max(), bool)
    prime[:2]=False
    for k in range(2,int(np.sqrt(len(prime)))+1):
        if prime[k]: prime[k*k::k]=False
    ef=np.zeros_like(t, dtype=complex)
    ep=np.zeros_like(t, dtype=complex)
    assert np.all(np.diff(m)>=0)
    for k in range(1,len(prime)):
        i=m.searchsorted(k)
        val=np.exp((1j*np.log(float(k)))*t[i:])/np.sqrt(float(k))
        ef[i:]+=val
        if prime[k]: ep[i:]+=val
    return ef,ep

def validate(t,e,p,start):
    mp.mp.dps=40
    mx=0
    for j in [0,1,2,10,100,1000,12345,124999,249999]:
        g=mp.grampoint(start+j)
        assert abs(float(g)-t[j])<3e-10
        full=0j
        sub=0j
        for k in range(1,1+int(mp.sqrt(g/(2*mp.pi)))):
            d=mp.exp(1j*mp.log(k)*g)/mp.sqrt(k)
            full+=d
            if k>1 and all(k%d for d in range(2,k)): sub+=d
        mx=max(mx, abs(e[j]-complex(full)),abs(p[j]-complex(sub)))
    print('9 high precision spot checks, maximum complex error',mx)
    assert mx<1e-8

def save(name,ef,ep):
    for label,v in [('E',ef),('P',ep)]:
        print(name,label, 'end',v[-1], 'Rmax', np.max(np.abs(v)), 'mean',np.mean(v))
        v.astype('<c16').tofile(name+label+'.bin')

if __name__=='__main__':
    g=gram(np.arange(1,2*N+1))
    print('Gram boundaries',g[0],g[N-1],g[-1])
    assert np.min(abs(np.sqrt(g/(2*np.pi))-np.rint(np.sqrt(g/(2*np.pi)))))>1e-11
    for j,name in enumerate(['gram','later']):
        t=g[j*N:(j+1)*N]
        a,b=sums(t)
        validate(t,a,b,1+j*N)
        save(name,a,b)
        left=0 if j==0 else g[N-1]
        u=left+(np.arange(N)+0.5)*(t[-1]-left)/N
        save(['time','nexttime'][j],*sums(u))
