# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Jeromie Beasley
"""Exact stationary points and interval comparisons for the two-circle test."""
import sympy as s
if not __debug__:
    raise SystemExit("Run with assertions.")
r=s.sqrt(3)
a=2-r
q=1-a*a
x=s.Symbol('x',real=True)
A=1+3*a*a+q*(2*x+2*x*x-1)
M2=(a*q/4)**2*(1-x*x)*(1-x)**2*A*A
P=(1-x*x)*s.diff(A,x)-(1+2*x)*A
assert s.expand(P-(48-32*r)*(x+s.Rational(1,2))*(x*x+x/2-1+r/3))==0
assert s.expand(s.diff(M2,x)-2*(a*q/4)**2*(1-x)**2*A*P)==0
t=s.sqrt(153-48*r)/12
for u,lo,hi in [(0,17,18),(-s.Rational(1,2),14,15),(-s.Rational(1,4)+t,45,46),(-s.Rational(1,4)-t,7,8)]:
    m=s.simplify(M2.subs(x,u))
    assert s.Rational(lo,1000)**2 < m < s.Rational(hi,1000)**2
    if u!=0:
        assert s.simplify(P.subs(x,u))==0
    print('spacing in degrees, absolute imaginary trace',s.N(180*s.acos(u)/s.pi,12),s.N(s.sqrt(m),12))
assert s.simplify(M2.subs(x,0)-(194*r-336)**2)==0
assert s.simplify(M2.subs(x,s.Rational(1,2)))>s.Rational(44,1000)**2
print('PASS. A 60-degree step already exceeds 0.044.')
# Map two independent increments to real and imaginary parts of their unit-phase sum.
u,v=s.symbols("u v",nonzero=True)
w=1/(u*v)
J=s.Matrix([[u-w,v-w],[1/w-1/u,1/w-1/v]]).det()
assert s.cancel(J-(u-v)*(u-w)*(v-w)/(u*v*w))==0 or s.cancel(J+(u-v)*(u-w)*(v-w)/(u*v*w))==0
print('PASS Vandermonde Jacobian',s.cancel(J/((u-v)*(u-w)*(v-w))))
from math import pi,cos,acos,sqrt
import numpy as np
z=2-sqrt(3)
prob=np.array([(1+z)**2/4,(1-z*z)/2,(1-z)**2/4])
def K(d):
    return sum(prob[j]*np.exp(1j*d*j) for j in range(3))
def T(d,h):
    return (K(d)*K(h)*K(-d-h)).imag
d=acos(float(t)-.25)
best=abs(T(d,d))
assert abs(best-0.045765653202748)<1e-13
g=np.arange(720)*pi/360
mx=np.max(abs(T(g[:,None],g[None,:])))
assert mx<=best and mx>best-1e-6
print('PASS direct kernel on 518400 ordered spacings',round(mx,10),'60 degrees',round(T(pi/3,pi/3),12))
