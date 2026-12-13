# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Jeromie Beasley
"""Exact checks for the three-level metric example. Python 3 and SymPy."""
import sympy as s

def check(label, expression):
    if s.factor(expression) != 0:
        raise ValueError(label + " failed: " + str(expression))
    print("PASS", label)

z, x, t = s.symbols('z x t', real=True)
a, b = (1+z)**4, (1-z)**4
D = 4*a + 3*b
c = a*b/D
p = [u/(a+b+c) for u in (a,c,b)]
W, V = (0,0,2), (0,4,0)
def mean(w):
    return sum(v*i for v,i in zip(p,w))
def variance(w):
    return sum(v*i**2 for v,i in zip(p,w))-mean(w)**2
def flux(w):
    return mean(w).subs(z,1)-mean(w).subs(z,-1)
check('equal angular metric',variance(W)-variance(V))
check('oriented flux W = -2',flux(W)+2)
check('oriented flux V = 0',flux(V))
# x is cos(d). The i,j term has phase (w_i - w_j)*d.
def transition(w):
    q = [r.subs(z,0) for r in p]
    return sum(q[i]*q[j]*s.chebyshevt(abs(w[i]-w[j]),x)
               for i in range(3) for j in range(3))
gap = transition(V)-transition(W)
check('V minus W overlap probability = 224/225 sin(d)^4',
      gap-s.Rational(224,225)*(1-x*x)**2)
check('quarter turn W = 1/225',transition(W).subs(x,0)-s.Rational(1,225))
check('quarter turn V = 1',transition(V).subs(x,0)-1)
# Chart transition. t = exp(i phi), rho = sin(theta), so x+iy = rho*t.
r2=1-z*z
check('north W component 2', r2*t**2*(1-z)/(1+z)-(1-z)**2*t**2)
check('south W component 0', r2/t**2*(1+z)/(1-z)-(1+z)**2/t**2)
check('south W component 1 times sqrt(D)', r2/t**2*r2-r2**2/t**2)
check('global V component 1 times sqrt(D)',r2**2*t**4-(1-z)**2*(1+z)**2*t**4)
if s.factor((variance(W)-variance((0,3,0))).subs(z,0)) == 0:
    raise ValueError('changed weight escaped')
print('PASS negative control: weight 3 breaks the equality at the equator')

# Use a real indeterminate x = cos(d) and the full double sum, now for all z.
def probability(w):
    return sum(p[i]*p[j]*s.chebyshevt(abs(w[i]-w[j]),x)
               for i in range(3) for j in range(3))

check("normalization",sum(p)-1)
check("contrast on every latitude",
      probability(V)-probability(W)-4*p[2]*(1-p[2])*(1-x*x)**2)
check("half turn has zero contrast",gap.subs(x,-1))
for weight, expected in [(W,113),(V,169)]:
    check("eighth turn numerator " + str(expected),
          225*transition(weight).subs(x,s.sqrt(2)/2)-expected)

r = s.symbols("r",positive=True)
# b/a=r. Solve the resulting probability equation independently.
pr = r/(1+r+r/(4+3*r))
check("maximizing equation",2*pr-1-(3*r**2-4)/(3*r**2+8*r+4))
check("positive root gives half",pr.subs(r,2/s.sqrt(3))-s.Rational(1,2))
u = s.symbols("u",positive=True)
check("latitude inversion",(b/a).subs(z,(1-u)/(1+u))-u**4)
check("at maximum V returns",probability(V).subs(x,0)-1)
check("at maximum W amplitude squared",probability(W).subs(x,0)-(1-2*p[2])**2)
