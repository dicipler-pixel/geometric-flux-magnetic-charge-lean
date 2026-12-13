# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Jeromie Beasley
"""Numerical controls independent of the probability variance derivation."""
import numpy as np
from scipy.special import roots_legendre

def require(ok, why):
    if not ok:
        raise ValueError(why)

nodes, weights = roots_legendre(80)
def phases(z):
    """Gauss integration directly in Cartesian height from zero to z."""
    t = (nodes + 1)*z/2
    q = 1-t*t
    K = 108 + 72*q + 5*q*q
    B = 12 - 6*q - q*q
    f = 2*np.sqrt(3)
    return [-z/2 * (weights @ (np.sqrt(K)*(f+j*q)/((q+6+j*f)*B))) for j in (-1,1)]

def project(z,phi,j):
    phi=np.asarray(phi)
    q=1-z*z
    if j:
        h=np.array([(1+z)/2, np.sqrt(q/2), (1-z)/2])
        v=h*np.exp(1j*phi[...,None]*np.arange(3))
    else:
        l,r=phases(z)
        h=np.sqrt([q*(q+6-2*np.sqrt(3))/24, (12-6*q-q*q)/12, q*(q+6+2*np.sqrt(3))/24])
        v=h*np.exp(1j*(np.array([l,0,r])+phi[...,None]*np.array([-1,0,1])))
    require(np.max(abs(np.sum(abs(v)**2,axis=-1)-1))<3e-14,"norm")
    return v[..., :,None]*v.conj()[...,None,:]

def tr(P):
    return np.trace(P,axis1=-2,axis2=-1)

def numerical_qgt(t,p,j):
    P=lambda a,b:project(np.cos(a),b,j)
    h=.0004
    def diff(a,b):
        evaluate=lambda k:P(t+k*h*a,p+k*h*b)
        return (evaluate(-2)-8*evaluate(-1)+8*evaluate(1)-evaluate(2))/(12*h)
    X,Y=diff(1,0),diff(0,1)/np.sin(t)
    Z=P(t,p)
    return np.array([[tr(Z@a@b) for b in (X,Y)] for a in (X,Y)])

def triangulate(j,n):
    p=np.arange(2*n)*np.pi/n
    row=project(1.,p,j)
    phasesum=0.
    for z in np.cos(np.linspace(0,np.pi,n+1)[1:]):
        below=project(z,p,j)
        br=np.roll(below,-1,axis=0)
        for a,b,c in [(row,below,br),(row,br,np.roll(row,-1,axis=0))]:
            v=tr(a@b@c)
            require(np.min(abs(v))>.5,'near branch ambiguity')
            phasesum-=np.angle(v).sum()
        row=below
    return phasesum/(2*np.pi)

for j in [0,1]:
    for t in np.linspace(.05,np.pi-.05,45):
        for p in [.1,1.3,3.2,4.9]:
            Q=numerical_qgt(t,p,j)
            require(np.max(abs(Q.real-.5*np.eye(2)))<1e-8,'round metric')
            expected=-1 if j else -np.cos(t)/np.sqrt(3)
            require(abs(-2*Q[0,1].imag-expected)<1e-8,'curvature')
    print('PASS family',j,'180 orthonormal-frame tensor and curvature tests')
    for n in [16,32,64]:
        c=triangulate(j,n)
        require(abs(c+2*j)<1e-10,'flux')
        print('PASS',n,2*n,'normalized mesh flux',round(c))

def overlap(z1,z2,d,j):
    return tr(project(z1,0,j)@project(z2,d,j)).real

for z in [2-np.sqrt(3),np.sqrt(3)-2]:
    for d in np.linspace(.001,2*np.pi,100):
        require(abs(overlap(z,z,d,0)-overlap(z,z,d,1))<2e-14,'blind latitude')
    require(abs(overlap(z,-z,0,0)-overlap(z,-z,0,1))>1e-4,'cross latitude control')
print('PASS 200 same-circle blind tests and 2 cross-circle controls')
for j in (0,1):
    require(abs(overlap(1.,-1.,0,j)-(1-j))<1e-14,'opposite poles')
print('PASS opposite pole readings 1 and 0')
