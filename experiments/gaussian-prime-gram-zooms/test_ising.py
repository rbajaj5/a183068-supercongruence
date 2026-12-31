"""Small exhaustive checks for the grid maps, transfer matrices and allocation."""
import itertools,unittest,ctypes as ct
import numpy as np
from ising import ladder,FIELD,STATES,window_mean,inclusive_rank,longest,score
from allocation import independent_chains,project

class Checks(unittest.TestCase):
    def test_exact(self):
        z=np.random.default_rng(42).normal(size=(5,3,2))
        paths=STATES[np.array(list(itertools.product(range(4),repeat=len(z))))]
        for jz,jb in ((.75,.25),(.75,0.),(0.,0.)):
            spins=ladder(z,jz,jb)
            for i,series in enumerate(z.transpose(1,0,2)):
                logw=FIELD*(paths*series).sum((1,2))
                logw+=jb*paths.prod(-1).sum(1)+jz*(paths[:,1:]*paths[:,:-1]).sum((1,2))
                brute=np.average(paths,axis=0,weights=np.exp(logw-logw.max()))
                np.testing.assert_allclose(brute,spins[:,i],atol=2e-14)
        np.testing.assert_allclose(ladder(z,0.,0.),np.tanh(FIELD*z),atol=2e-14)
        np.testing.assert_allclose(ladder(z,.75,0.),independent_chains(z),atol=2e-14)
        a=independent_chains(z)
        z[...,1]+=100
        np.testing.assert_array_equal(a[...,0],independent_chains(z)[...,0])

    def test_window(self):
        m=np.arange(34,dtype=float)[:,None,None,None]+np.zeros((34,9,2,2))
        np.testing.assert_allclose(window_mean(m)[:,0,0,0],[16,17])
        m[0,1,:,0]=111
        m[1,2,:,1]=-11
        np.testing.assert_allclose(list(score(m))[0][2],[17-6/32]*2)
        np.testing.assert_array_equal(inclusive_rank([9,8,8,1]),[1,3,3,4])
        size,lo,hi=longest(np.array([[1,0],[1,0],[0,0],[1,0],[1,0]],bool))
        self.assertEqual((size[0],lo[0],hi[0]),(2,0,1))
        self.assertEqual(size[1],0)

    def test_cells(self):
        f=ct.CDLL('./ising_hist.so').cells
        f.argtypes=[ct.c_int,ct.c_int,ct.c_void_p,ct.c_void_p]
        f.restype=None
        def assign(g,points):
            out=np.empty_like(points,dtype='i')
            f(g,len(points),points.ctypes.data,out.ctypes.data)
            return out
        q=np.random.default_rng(111).uniform(-20,20,(3000,2))
        turn=[0,4,3,1,2,6,5,8,7]
        rot=np.array([[0.,1.],[-1.,0.]])
        for g,h in enumerate(turn):
            np.testing.assert_array_equal(assign(g,q@rot),assign(h,q)@rot)
        for g,rho in [(7,.5),(8,-.5)]:
            def cost(w):
                u,v=(q-w).T
                return u*u+v*v+2*rho*u*v
            value=cost(assign(g,q))
            for step in itertools.product(range(-2,3),repeat=2):
                self.assertTrue(np.all(value<=cost(np.rint(q)+step)+1e-14))

    def test_transfer(self):
        x=np.random.default_rng(43).normal(size=(4,45,9))
        train,v=project(x,-x)
        np.testing.assert_allclose(v['transfer'],train,atol=1e-12)
        np.testing.assert_allclose(v['signed'],-train,atol=1e-12)
        y=np.random.default_rng(543).normal(size=x.shape)
        a,w=project(x,y)
        np.testing.assert_array_equal(a,train)
        for i in range(len(x)):
            t=x[i]-x[i].mean(0)
            l=y[i]-y[i].mean(0)
            modes=np.linalg.eigh(t@t.T)[1][:,::-1]
            for k in range(1,10):
                expected=np.linalg.norm(modes[:,:k].T@l)**2/np.linalg.norm(l)**2
                self.assertAlmostEqual(expected,w['transfer'][i,k-1],places=11)

if __name__=='__main__':
    unittest.main()
