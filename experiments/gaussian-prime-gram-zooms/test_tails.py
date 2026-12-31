"""Small deterministic tests of the statistical and angular algorithms."""
import unittest
import numpy as np
from angular_tails import arcs, weighted_es, L
from recurrent_tails import statistics, support, min_rank_test
from grids import sieve

class Tails(unittest.TestCase):
    def test_split_atom(self):
        self.assertAlmostEqual(weighted_es(np.array([10.,-3.,-1.]),np.array([.9,.02,.08])), -1.8)

    def test_boundary_break_and_negative_tail(self):
        d=np.array([-2.,-4.,-7.,-3.,-3.,-1.5,5.,0.])
        ok=np.array([1,1,0,1,1,1,1,1],bool)
        values,k=statistics((-d)[:,None],ok)
        # First run and second run have equal area. Use first as deterministic tie-break.
        np.testing.assert_allclose(values[:,0],[4.,4.,3./32])
        np.testing.assert_array_equal(support(-d,ok,k)[2],[0,1])
        # With opposite signs in the two blocks, neither direction replicates.
        v,_=statistics(np.minimum(-d,d)[:,None],ok)
        np.testing.assert_array_equal(v,np.zeros((3,1)))

    def test_rank_symmetry(self):
        a=np.array([[1,1,2,2,3],[3,3,1,1,1],[2,1,2,1,1]])
        ind,joint=min_rank_test(a)
        np.testing.assert_array_equal(ind[0],[5,5,3,3,1])
        np.testing.assert_array_equal(joint,[4,4,4,5,1])
        p=[4,1,3,2,0]
        np.testing.assert_array_equal(min_rank_test(a[:,p])[1],joint[p])
        np.testing.assert_array_equal(min_rank_test(np.ones((3,4)))[1],[4,4,4,4])

    def test_angles(self):
        rng=np.random.default_rng(29)
        z=np.r_[0j,3+0j,1+1j,2+1j,2j,5j,rng.normal(size=58)+1j*rng.normal(size=58)]
        prime=sieve(2000)
        for scale in (.0625,.8,1.,2.1):
            edges,counts=arcs(z,scale)
            self.assertEqual(edges[0],0.)
            self.assertEqual(edges[-1],L)
            self.assertTrue((np.diff(edges)>0).all())
            angles=rng.uniform(0,L,1000)
            pos=z[None,:]*scale*np.exp(1j*angles[:,None])
            a=np.rint(abs(pos.real)).astype(int)
            b=np.rint(abs(pos.imag)).astype(int)
            h=np.where(a*b,prime[a*a+b*b],prime[a+b]&((a+b)%4==3)).sum(axis=1)
            np.testing.assert_array_equal(counts[np.searchsorted(edges,angles)-1],h)

if __name__=='__main__':
    unittest.main()
