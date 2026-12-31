"""Evaluate the restricted second tensor factor and compare every matrix entry."""
import csv, ctypes as ct, math, pathlib, subprocess, tempfile, os
import numpy as np
from lag_inputs import load, SERIES, SCALES, N, ROWS

LAGS=(0,1,2,3,4,5,6,7,8,12,16,31,64,127,256,1024)

def join(a,b,p):
    # The two eigenvalues of an occupied split orbit are exact conjugates.
    # Key by the rational complex value, without testing prime labels.
    re=(a*a-b*b)**2-4*a*a*b*b
    im=4*a*b*(a*a-b*b)
    den=p*p
    assert np.all(im>0) and np.all(np.gcd(abs(re),den)==1)
    # Store the conjugate side in the opposite order.
    index={(int(x),int(y),int(d)):j for j,(x,y,d) in enumerate(zip(re[::-1],-im[::-1],den[::-1]))}
    assert len(index)==len(p)
    mate=np.array([index[int(x),-int(y),int(d)] for x,y,d in zip(re,im,den)],dtype='i')
    np.testing.assert_array_equal(p[::-1][mate],p)
    u=(re.astype(np.clongdouble)+1j*im.astype(np.longdouble))/den
    # Repeated squaring, including inverse powers by conjugation.
    def pow_signed(z,d):
        if d<0: z,d=np.conj(z),-d
        w=np.ones_like(z)
        while d:
            if d&1: w*=z
            z=z*z
            d>>=1
        return w
    table=[]
    for d in LAGS:
        z=pow_signed(u,d)
        np.testing.assert_allclose(pow_signed(u,-d),z.conj(),atol=1e-16,rtol=0)
        table.append(2*z.real)
    return mate,np.ascontiguousarray(np.array(table).T[::-1],dtype='d')

def kernel(lib,name,arrays,lo,hi):
    fn=getattr(lib,name)
    fn.argtypes=[ct.c_int]*4+[ct.c_void_p]*(len(arrays)+1)
    fn.restype=None
    assert all(x.flags.c_contiguous for x in arrays)
    assert all(x.dtype==dt for x,dt in zip(arrays,['i','i','int64','i','i','int64']))
    assert len(LAGS)<=32 and arrays[-1].dtype==np.float64
    assert arrays[-1].shape[1]==len(LAGS)
    out=np.zeros((hi-lo,ROWS,len(LAGS)))
    fn(lo,hi,ROWS,len(LAGS),*[x.ctypes.data for x in arrays],out.ctypes.data)
    return out

def cell(x):
    if not np.isfinite(x):return ''
    return format(x,'.13g')

def run(lib):
    r,H,p,a,b=load()
    print('histograms',H.shape,H.nnz,flush=True)
    mate,trace=join(a,b,p)
    C=H[:,::-1].tocsc()
    D=H.tocsc()
    assert mate.dtype==np.int32 and C.has_sorted_indices and H.has_sorted_indices
    phi=4.*np.arctan2(b,a)
    weights=np.ascontiguousarray(.5*np.cos(phi[:,None]*np.array(LAGS)))
    assert weights.shape==trace.shape==(len(p),len(LAGS))
    left=[H.indptr,H.indices,H.data]
    proj=left+[C.indptr,C.indices,C.data,mate,trace]
    real=left+[D.indptr,D.indices,D.data,weights]
    ss=H.power(2).sum(axis=1).A1*.5
    sd=np.sqrt(ss+r*r)
    split_sd=np.sqrt(ss)
    with open('angular_clouds.csv') as f: ref=list(csv.DictReader(f))
    np.testing.assert_allclose(sd**2/N**2,[float(d['variance']) for d in ref],atol=2e-14,rtol=1e-11)
    prior=np.array([float(v['lag_one_correlation'] or 'nan') for v in ref])
    errs=np.zeros((len(LAGS),4))
    diag=np.zeros((len(LAGS),ROWS,4))
    both=np.zeros((len(LAGS),ROWS//2,4))
    for lo in range(0,ROWS,48):
        hi=min(ROWS,lo+48)
        G=kernel(lib,'ghosts',proj,lo,hi)
        A=kernel(lib,'contract',real,lo,hi)
        R=np.outer(r[lo:hi],r)
        den=np.outer(sd[lo:hi],sd)
        den0=np.outer(split_sd[lo:hi],split_sd)
        den[den==0]=np.nan
        den0[den0==0]=np.nan
        ii=np.arange(lo,hi)
        jj=ii[ii<ROWS//2]
        for k,d in enumerate(LAGS):
            split=G[:,:,k]*.25
            direct=np.ascontiguousarray(A[:,:,k])
            signed=(-1 if d%2 else 1)*R
            full=split+signed
            err0=abs(split-direct)
            err=abs(full-(direct+signed))
            z=full/den
            z0=split/den0
            delta0=abs(z0-direct/den0)
            delta=abs(z-(direct+signed)/den)
            def peak(x):return np.max(x,initial=0,where=np.isfinite(x))
            assert np.isfinite(split).all() and np.isfinite(direct).all()
            assert peak(abs(z))<=1+1e-12 and peak(abs(z0))<=1+1e-12
            errs[k]=np.maximum(errs[k],[peak(err0),peak(err),peak(delta0),peak(delta)])
            for u,v in enumerate((full,split,z,z0)):
                diag[k,ii,u]=v[ii-lo,ii]
                both[k,jj,u]=v[jj-lo,jj+ROWS//2]
        del G,A
        if lo%384==0 or hi==ROWS:print('rows checked',hi,'max errors',errs.max(axis=0),flush=True)
    assert np.all(errs[0]==0) and np.max(errs[:,:2])<.001 and np.max(errs[:,2:])<1e-10
    np.testing.assert_allclose(prior,diag[LAGS.index(1),:,2],atol=2e-12,rtol=0,equal_nan=True)
    np.testing.assert_array_equal(diag[0,:,0],ss+r*r)
    rows=[];summary=[];cross=[]
    for k,d in enumerate(LAGS):
        summary.append((d,ROWS*ROWS,int((sd>0).sum()**2),int((ss>0).sum()**2),
            *map(cell,errs[k]),cell(np.nanmin(diag[k,:,2])),cell(np.nanmax(diag[k,:,2]))))
        for i in range(ROWS):
            rows.append((SERIES[i//385],i%385,d,*map(cell,diag[k,i])))
        for j in range(385):
            for block in range(3):
                i=block*385+j
                cross.append((block+1,j,d,*map(cell,both[k,i])))
    for name,header,records in [
        ('lag_summary','lag ordered_pairs full_defined split_defined split_abs_error full_abs_error split_corr_error full_corr_error min_full_self_corr max_full_self_corr',summary),
        ('lag_auto','series zoom_index lag full_cov split_cov full_corr split_corr',rows),
        ('lag_cross','block zoom_index lag full_cov split_cov full_corr split_corr',cross)]:
        with open(name+'.csv','w',newline='') as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow(header.split())
            w.writerows(records)

if __name__=='__main__':
    with tempfile.TemporaryDirectory() as d:
        lib=str(pathlib.Path(d)/'kernel.so')
        subprocess.run([os.getenv('CXX','g++'),'-std=c++17','-O3','-fopenmp',
            '-ffp-contract=off','-march=native','-shared','-fPIC','lag_kernel.cpp','-o',lib],check=True)
        run(ct.CDLL(lib))
