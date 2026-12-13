# SPDX-License-Identifier: MIT
"""Symbolic controls for Builder.md. Run with Python and SymPy."""
if not __debug__:
    raise SystemExit("Run without Python optimization so assertions execute.")
import sympy as s
t,z,e=s.symbols('t z e',real=True)
L=1+e
D=L**2+L*(t+e)+(t+e)**2
S=D/L**3
R=9*t*(t+e)/D
B=((z**2+e)/L)**s.Rational(3,2)
def check(x):
    assert s.cancel(x)==0, x
check((1-B**2)-(1-z*z)*S.subs(t,z*z))
check(s.diff(B,z)**2-(R*S).subs(t,z*z))
check(S.subs(e,0)-(1+t+t*t))
check((R*S).subs(e,0)-9*t*t)
for q in (R,S):
    check(q.subs(t,1)-3/L)
    check(q.subs(t,1).subs(e,0)-q.subs(t,1)-3*e/L)
check(R.subs(t,0))
Knum, remainder=s.div(s.expand(9*t*(t+e)*L**3-D**2),1-t,t)
assert remainder==0
K=Knum/(D*L**3)
check((1-t)*K-(R-S))
for q in (R,S,K):
    diff=s.cancel((q-q.subs(e,0))/e)
    den=s.factor(s.denom(diff))
    assert s.denom(s.cancel(D*D.subs(e,0)*L**3/den)) in (1,-1)
    print('Difference divided by e, denominator:',den)
print('PASS. Global metric expressions and endpoint controls.')
# Concrete finite transcript. Complex chart w=x+iy and v=a+ib.
x,y,a,b=s.symbols('x y a b',real=True)
pts=[(1,2,1),(-1,0,2)]
f=s.Integer(1)
vprod=s.Integer(1)
for X,Y,m in pts:
    rad=(x-X)**2+(y-Y)**2
    f*= (rad/(1+rad))**m
    u=(1-X*a+Y*b)**2+(X*b+Y*a)**2
    vprod*= (u/(u+a*a+b*b))**m
for X,Y,m in pts:
    for i in range(2*m):
        for j in range(2*m-i):
            assert s.diff(f,x,i,y,j).subs({x:X,y:Y})==0
num,den=s.fraction(s.cancel(1-vprod))
assert s.rem(num,a*a+b*b,a)==0
assert den.subs({a:0,b:0})!=0
print('PASS. Two sample jets and removable source pole in a finite example.')
p=(t+e)/L
check(S-(1+p+p*p)/L)
check(R-9*t*p/(L*(1+p+p*p)))
check(s.diff(S,e)+3*p*p/L**2)
print('PASS. Identities for the exact real supremum distance.')
