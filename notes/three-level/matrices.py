# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Jeromie Beasley
"""Matrix and triangle check without the angular variance or endpoint formulas."""
import numpy as np

def require(ok, name):
    if not ok:
        raise ValueError(name)

def bands(z, phi, case):
    a,b = (1+z)**4,(1-z)**4
    c = a*b/(4*a+3*b)
    weights = np.array([[0,0,2],[0,4,0]])[case]
    u = np.sqrt([a,c,b]/np.float64(a+b+c))*np.exp(1j*np.asarray(phi)[...,None]*weights)
    proj = u[..., :, None]*u.conj()[..., None, :]
    y = (np.eye(3)-proj)[..., :, 1]
    E = y[..., :, None]*y.conj()[..., None, :]/np.sum(abs(y)**2,axis=-1)[...,None,None]
    return np.stack([proj,E,np.eye(3)-proj-E],axis=-3)

def tr(A):
    return np.trace(A,axis1=-2,axis2=-1)

def metric(z,p,j):
    h=1e-5
    a=(bands(z+h,p,j)[0]-bands(z-h,p,j)[0])/(2*h)
    b=(bands(z,p+h,j)[0]-bands(z,p-h,j)[0])/(2*h)
    return np.array([tr(a@a),tr(a@b),tr(b@b)]).real/2

def mesh(j,n):
    flux=np.zeros(3)
    smallest=1.
    angles=np.arange(2*n)*np.pi/n
    top=bands(1,angles,j)
    for z in np.cos(np.linspace(0,np.pi,n+1)[1:]):
        bottom=bands(z,angles,j)
        a,b=np.roll(top,-1,0),np.roll(bottom,-1,0)
        for x,y,w in [(top,bottom,b),(top,b,a)]:
            triple=tr(x@y@w)
            smallest=min(smallest,abs(triple).min())
            flux-=np.angle(triple).sum(axis=0)/(2*np.pi)
        top=bottom
    require(smallest>.5,"triangle modulus")
    require(np.max(abs(flux-np.array([[-2,0,2],[0,0,0]])[j]))<1e-10,"flux")
    return np.rint(flux).astype(int).tolist()

def quarter(z,j):
    a,b=bands(z,[0,np.pi/2],j)
    return tr(a[0]@b[0]).real

def run():
    for z in np.linspace(-.99,.99,51):
        for p in [.12,1.5,3.4,5.8]:
            for j in [0,1]:
                B=bands(z,p,j)
                require(np.max(abs(tr(B[:,None]@B[None,:])-np.eye(3)))<1e-12,'bands')
                H=B[1]+2*B[2]
                require(np.max(abs(np.linalg.eigvalsh(H)-np.arange(3)))<1e-12,'spectrum')
            require(np.max(abs(metric(z,p,0)-metric(z,p,1)))<1e-7,'metric')
    print('PASS 204 interior points, spectrum and lowest-band metric')
    for n in [24,48,96]:
        print('PASS mesh',n,2*n,mesh(0,n),mesh(1,n))
    # Independently bisect the signed quarter-turn overlap of the real W frames.
    lo,hi=-1.,1.
    for _ in range(65):
        z=(lo+hi)/2
        A,B=bands(z,[0,np.pi/2],0)
        if (A[0].diagonal().real@[1,1,-1])>0:
            hi=z
        else:
            lo=z
    t=(2/np.sqrt(3))**.25
    expected=(1-t)/(1+t)
    require(abs(z-expected)<1e-13,'optimal location')
    require(abs(quarter(z,0))<1e-13 and abs(quarter(z,1)-1)<1e-13,'contrast')
    require(quarter(-z,0)>1e-3 and quarter(0,0)>1e-3,'wrong latitude controls')
    print('PASS maximal contrast, z = %.12f, latitude = %.9f degrees'%(z,np.degrees(np.arcsin(z))))
    print('PASS opposite latitude and equator fail maximal contrast')

if __name__=='__main__':
    run()
