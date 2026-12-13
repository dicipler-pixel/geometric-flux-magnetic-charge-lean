# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Jeromie Beasley
"""Independent exact audit of the round three-level pair suggested by Open Math.
No ODE solver, quadrature, or sampling. Python 3 with SymPy.
"""
import sympy as s
q,z=s.symbols("q z",real=True)
r=s.sqrt(3)
A=q+6-2*r
B=12-6*q-q**2
D=q+6+2*r
K=108+72*q+5*q**2
weights=(-1,0,1)
P=(q*A/24,B/12,q*D/24)
def mean(x):
    return sum(p*v for p,v in zip(P,x,strict=True))
def cov(x,y):
    return mean([i*j for i,j in zip(x,y,strict=True)])-mean(x)*mean(y)
def eq(name,x):
    num,den=s.fraction(s.cancel(x,extension=r))
    if s.expand(num)!=0 or den==0:
        raise RuntimeError(name+" failed")
    print("PASS",name)

eq("unit vector",sum(P)-1)
eq("mean angular weight",mean(weights)-q*r/6)
eq("angular entry",cov(weights,weights)-q/2)
# d(phase)/dz = -sqrt(K) * F, common minus sign immaterial.
F=((2*r-q)/(A*B),0,(2*r+q)/(D*B))
eq("mixed entry",cov(weights,F))
speed=q*(1-q)*sum(s.diff(p,q)**2/p for p in P)
eq("deficit",s.Rational(1,2)-speed-q*q*K/(2*A*B*D))
eq("radial phase cost",q*K*cov(F,F)-q*q*K/(2*A*B*D))
eq("radial entry",speed+q*K*cov(F,F)-s.Rational(1,2))
eq("zero flux",mean(weights).subs(q,0))
eq("equator half turn amplitude",1-2*(P[0]+P[2]).subs(q,1)+s.Rational(1,6))
# Independent squared-amplitude law for the Veronese column.
V=((1+z)**2/4,(1-z*z)/2,(1-z)**2/4)
w=(0,1,2)
v=sum(i*p for i,p in zip(w,V))
eq("Veronese unit",sum(V)-1)
eq("Veronese angular",sum(i*i*p for i,p in zip(w,V))-v*v-(1-z*z)/2)
eq("Veronese radial",(1-z*z)*sum(s.diff(p,z)**2/p for p in V)/4-s.Rational(1,2))
eq("Veronese flux",v.subs(z,1)-v.subs(z,-1)+2)
# Challenge a phase sign and a formula missing the projective correction.
for name,val in [
    ("reverse only the last radial phase",cov(weights,(F[0],0,-F[2]))),
    ("omit projection in the metric",mean([u*u for u in weights])-q/2),
    ("drop the phase cost",speed-s.Rational(1,2))]:
    witness=s.simplify(val.subs(q,1))
    if witness.is_zero is not False:
        raise RuntimeError("undetected: "+name)
    print("REJECT",name,"at q=1:",witness)
# Compare every longitude separation, not just one pair of points.
x=s.symbols('x',real=True)  # sin(d/2)^2
u=P[0]+P[2]
m=P[2]-P[0]
gap=(1-2*u*x)**2+4*m**2*x*(1-x)-(1-q*x)**2
eq("same-latitude contrast",gap-q**2*(q**2+12*q-12)*x**2/36)
eq("blind latitudes for every longitude",gap.subs(q,4*r-6))
eq("equator antipodal contrast",gap.subs({q:1,x:1})-s.Rational(1,36))
