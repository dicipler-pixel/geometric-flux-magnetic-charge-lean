# SPDX-License-Identifier: MIT
"""Independent symbolic identities and matrix-level checks. Requires SymPy and NumPy."""
if not __debug__:
    raise SystemExit("Run without Python optimization so assertions execute.")
import numpy as np
import sympy as s

a,b=s.symbols('a b', positive=True)
c=a*b/(4*a+3*b)
q=s.Matrix([a,c,b])/(a+b+c)
w0=s.Matrix([0,0,2])
w1=s.Matrix([0,4,0])
def var(w): return (q.dot(w.multiply_elementwise(w))-q.dot(w)**2).factor()
assert s.simplify(var(w0)-var(w1)) == 0
print("Three levels, symbolic shared azimuthal metric:",var(w0))
assert s.simplify( (q.dot(w0)-q.dot(w1)).subs(a,0) - (q.dot(w0)-q.dot(w1)).subs(b,0))==2
assert s.simplify(4*q[0]*q[2] - 16*q[0]*q[1]-12*q[1]*q[2])==0
def three(t,p,j):
    z=np.cos(t); A=(1+z)**4;B=(1-z)**4
    vec=np.sqrt([A,A*B/(4*A+3*B),B])*np.exp(1j*p*np.array([[0,0,2],[0,4,0]][j]))
    v=vec/np.linalg.norm(vec)
    P=np.outer(v,v.conj())
    w=(np.eye(3)-P)[:,1]
    E=np.outer(w,w.conj())/np.vdot(w,w)
    G=np.eye(3)-P-E
    return np.array([P,E,G])
def four(t,p,j):
    n=np.array([[np.cos(t),np.sin(t)*np.exp(-1j*p)],[np.sin(t)*np.exp(1j*p),-np.cos(t)]])
    P=(np.eye(2)-n)*.5
    pair=[P,np.eye(2)-P]
    return np.array([np.kron(x,y.conj() if j else y) for x in pair for y in pair])
def Q(f,t,p,j):
    h=2e-5
    P=f(t,p,j)
    dt=(f(t+h,p,j)-f(t-h,p,j))/(2*h)
    dp=(f(t,p+h,j)-f(t,p-h,j))/(2*h)
    return np.array([[np.trace(P@x@y,axis1=-2,axis2=-1) for y in [dt,dp]] for x in [dt,dp]])
def overlaps(X,Y):return np.einsum('aij,bji->ab',X,Y)
def flux(f,j,m=60):
    # Oriented triangle sum with polar repetitions contributing zero phase
    res=np.zeros(len(f(0,0,j)))
    minimum=1.
    ring=lambda t: np.array([f(t,p,j) for p in np.arange(2*m)*np.pi/m])
    x=ring(0)
    for t in np.linspace(0,np.pi,m+1)[1:]:
        y=ring(t)
        u,v=np.roll(x,-1,axis=0),np.roll(y,-1,axis=0)
        for A,B,C in [(x,y,v),(x,v,u)]:
            r=np.trace(A@B@C,axis1=-2,axis2=-1)
            minimum=min(minimum,np.min(abs(r)))
            res-=np.sum(np.angle(r),axis=0)/(2*np.pi)
        x=y
    assert minimum>.5
    return res
rng=np.random.default_rng(1729)
for f,N in [(three,3),(four,4)]:
    gerr,overlaperr,lowererr=0.,0.,0.
    for _ in range(100):
        t,p,r,s0=rng.uniform([.03,0.,.03,0.],[np.pi-.03,2*np.pi,np.pi-.03,2*np.pi])
        for j in (0,1):
            X=f(t,p,j)
            assert np.allclose(np.sum(X,axis=0),np.eye(N),atol=1.e-12)
            assert np.max(abs(overlaps(X,X)-np.eye(N)))<1e-12
            assert np.max(abs(np.linalg.eigvalsh(np.einsum('a,aij->ij',np.arange(N),X))-np.arange(N)))<1e-12
        dg=(Q(f,t,p,0)-Q(f,t,p,1)).real
        gerr=max(gerr,np.max(abs(dg[:,:,:1] if N==3 else dg)))
        err=abs(overlaps(f(t,p,0),f(r,s0,0))-overlaps(f(t,p,1),f(r,s0,1)))
        overlaperr=max(overlaperr,np.max(err))
        lowererr=max(lowererr,err[0,0])
    print(N,'levels. Sampled metric max discrepancy on claimed bands',gerr)
    print('All-band, lower-only max pair discrepancies',overlaperr,lowererr)
    assert gerr<1.e-7
    if N==4: assert overlaperr<1.e-12
    else: assert lowererr>.05
    for j in (0,1):
        C=flux(f,j)
        print('case',j,'all oriented fluxes',C)
        assert np.isclose(C[0],(2 if N==4 else -2)*(1-j),atol=1e-9)
        assert abs(C.sum())<1e-9
        if N==4:assert np.allclose(C,[2,0,0,-2] if not j else [0,2,-2,0],atol=1e-9)
print('PASS')
for j,expect in enumerate([-1j/8,1/8]):
    X,Y,Z=(four(t,p,j)[0] for t,p in [(np.pi/2,0),(np.pi/2,np.pi/2),(0.,0)])
    result=np.trace(X@Y@Z)
    print('Lowest-band oriented triple, case',j,result)
    assert abs(result-expect)<1.e-12
print('Triple control passed')
