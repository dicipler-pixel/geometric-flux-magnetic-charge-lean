# SPDX-License-Identifier: MIT
"""Symbolic checks of metric limits, equatorial jets, and slope of height. Python + SymPy."""
if not __debug__:
    raise SystemExit("Run without Python optimization so assertions execute.")
import sympy as s
z,e=s.symbols('z e',real=True,positive=True)
q,b=z**2+e,1+e
for m in (3,5,7,9):
  S=sum(b**(m-1-j)*q**j for j in range(m))
  h=(q/b)**s.Rational(m,2)
  D=m*m*z**2*q**(m-2)/S
  F=S/b**m
  assert s.cancel(s.diff(h,z)**2*(1-z**2)/(1-h*h)-D)==0
  assert s.cancel((1-h*h)/(1-z**2)-F)==0
  assert s.cancel(D.subs(e,0)-m*m*z**(2*m-2)*(1-z**2)/(1-z**(2*m)))==0
  assert s.cancel(F.subs(e,0)-(1-z**(2*m))/(1-z**2))==0
  assert s.simplify((D-F).subs(z,1))==0
  print('m',m,'frame and endpoint cancellation passed')
  if m==3:
    print('4g dz^2 correction',s.factor((D-F)/(1-z**2)))
    print('height fourth jet at equator',s.factor(s.diff(h,z,4).subs(z,0)))
    assert s.simplify(s.diff(h,z,4).subs(z,0)-9/(s.sqrt(e)*b**s.Rational(3,2)))==0
old=9*e*z**4/(4*(1+z**2+z**4)*(z**6+e))
print('old polar metric fourth derivative at equator',s.diff(old,z,4).subs(z,0))
assert s.diff(old,z,4).subs(z,0)==54
print('PASS')
