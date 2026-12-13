# SPDX-License-Identifier: MIT
"""Exact rational-function checks on examples. No inference from examples to classification."""
if not __debug__:
    raise SystemExit("Run without Python optimization so assertions execute.")
from sympy import symbols, binomial, Matrix, expand, simplify, I, Rational, pi, cos
import sympy as s
z,w,u,t=symbols("z w u t")  # formal z, conjugate z, u, conjugate u
for n in range(1,7):
    vals=[]
    for k in range(n+1):
        j=n-k
        K=sum(binomial(k,a)*binomial(j,b)*(w*u)**a*(z*t)**b for a in range(k+1) for b in range(j+1))
        assert expand(K-(1+w*u)**k*(1+z*t)**j)==0
        assert expand(K*K.xreplace({w:z,z:w,t:u,u:t})-((1+w*u)*(1+z*t))**n)==0
        d=(k+1)*(j+1)
        C=n-2*k
        assert C*C==(n+2)**2-4*d
        phase=Rational(-C,4*n)  # units of pi
        assert abs(phase)<=Rational(1,4)
        vals.append((C,d,phase))
    print(n, vals)
    assert len(set(v[-1] for v in vals))==n+1
# Explicit finite interpolation: N=2, radii 1,2,3,4,5. Use nine rational unit phases by Cayley map.
r=s.symbols("r",real=True)
roots=[(1+I*m)/(1-I*m) for m in range(-4,5)]
# A complex Vandermonde times diagonal. Distinct phases give invertible Fourier sampling.
assert len(set(map(s.simplify,roots)))==9
assert Matrix([[i**(2*a) for a in range(5)] for i in range(1,6)]).det()!=0
print("Distinct azimuths and radial interpolation checks passed")
# Right angle triangle alias in N=4
assert s.exp(I*pi)==s.exp(-I*pi)
print("N=4 right-angle triple cannot distinguish +4 from -4")
from math import pi,tan,hypot,sqrt,exp,sin
for n in [1,2,3,8,16,100,1000,10000]:
    beta=pi/(4*n)
    t=tan(beta)
    amp=(hypot(1,t)/(1+t)**2)**n
    sep=min(amp*(sin((c+2)*beta)-sin(c*beta)) for c in range(-n,n,2))
    assert amp>=exp(-2) and n*sep>=pi*exp(-2)/(2*sqrt(2))
    print("N, amplitude, N times minimum imaginary separation",n,amp,n*sep)
