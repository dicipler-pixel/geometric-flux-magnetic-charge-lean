# SPDX-License-Identifier: MIT
"""Independent polynomial certificates for the four rational slacks."""
import sympy as s
if not __debug__:
    raise SystemExit('Run without Python optimization.')
t,e,x = s.symbols('t e x')
L = 1+e
D = L**2+L*(t+e)+(t+e)**2
R,S = 9*t*(t+e)/D,D/L**3
for name,q in [('R',R),('S',S)]:
    delta = q-q.subs(e,0)
    for m in [-1,1]:
        num,den = s.fraction(s.cancel((3*e/L+m*delta)/e))
        # Denominator strictly positive even at the origin.
        assert den.subs({t:0,e:0})>0 and min(s.Poly(den,t,e).coeffs())>0
        # x=t/(1-t) bijects [0,1) with the nonnegative half-line.
        deg = s.degree(num,t)
        transformed = s.Poly(s.cancel(num.subs(t,x/(1+x))*(1+x)**deg),x,e)
        assert min(transformed.coeffs())>0
        assert s.cancel(delta.subs(t,1)+3*e/L)==0
        print(name,m,'minimum nonzero coefficient',min(transformed.coeffs()),'terms',len(transformed.terms()))
    assert abs(delta.subs({t:1,e:1}))/4==s.Rational(3,8)>s.Rational(3,16)
assert (R-R.subs(e,0)).subs({t:s.Rational(1,10),e:1})>0
assert abs((S-S.subs(e,0)).subs({t:2,e:1}))>s.Rational(3,2)
print('PASS. Both half-bounds, radial monotonicity and enlarged interval refuted.')
