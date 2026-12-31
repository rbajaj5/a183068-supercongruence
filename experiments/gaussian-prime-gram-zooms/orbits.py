from grids import *
import pandas as pd
def parts(z,v):
    ang=np.arange(256)*(np.pi/2)/256
    h=np.zeros((256, int((np.max(abs(z))*v+1)**2)+2),int)
    for i,theta in enumerate(ang):
        zz=z*np.exp(1j*theta)
        nn=(v*np.abs(zz.real)+.5).astype(int)**2+(v*np.abs(zz.imag)+.5).astype(int)**2
        h[i]=np.bincount(nn,minlength=h.shape[1])
    mask=sieve(h.shape[1]-1)
    for p in range(3,int(np.sqrt(len(mask)))+1,4):
        if (p*p<len(mask)) and mask[p]:mask[p*p]=True
    return h,mask

if __name__=='__main__':
    rows=[]
    for name in names:
        z=np.fromfile(name+'.bin',dtype='<c16')
        sc=2**(-.25) if name.endswith('P') else 2**(-30/32)
        h,mask=parts(z,sc)
        print(name,sc,'hit,rot,excess',h[0,mask].sum()/2500,h[:,mask].sum(1).mean()/2500,(h[0,mask].sum()-h[:,mask].sum(1).mean())/2500)
        for k in np.flatnonzero(mask&(h.sum(0)>0)):
            print('norm', k, 'hit %',h[0,k]/2500,'rot %', h[:,k].mean()/2500,'excess pp',(h[0,k]-h[:,k].mean())/2500)
            rows.append((name,sc,k,h[0,k],h[:,k].mean(),(h[0,k]-h[:,k].mean())/2500))
    pd.DataFrame(rows,columns=['cloud','zoom','norm','hits','rotation_mean','gap_pp']).to_csv('decomposition.csv',index=False)
