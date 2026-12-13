# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Jeromie Beasley
"""Exact circle algebra plus labeled projector words with independent phase offsets."""
import sympy as s
import numpy as np
if not __debug__:
    raise SystemExit("Enable assertions.")
r = s.sqrt(3)
a = 2-r
q = 1-a**2
p = [s.expand(t) for t in [q*(q+6-2*r)/24,(12-6*q-q**2)/12,q*(q+6+2*r)/24]]
def conic(z):
    return [s.expand(t) for t in [(1+z)**2/4,(1-z**2)/2,(1-z)**2/4]]
assert p == conic(-a) == conic(a)[::-1]
assert sum(p) == 1
def triangle(prob, shift):
    def k(j):
        return sum(t*s.I**((m+shift)*j) for m,t in enumerate(prob))
    return s.expand(k(1)**2*k(-2))
T = triangle(p,-1)
assert T == triangle(conic(-a),0) == s.conjugate(triangle(conic(a),0))
assert s.im(T) == 336-194*r and s.im(T)<0
assert s.re(T) == -194+112*r
assert s.simplify(s.im(T)/s.re(T)-r)==0
print("Global trace",T,"phase -2pi/3")
print("Conic north and south",s.conjugate(T),T)
rng = np.random.default_rng(9317)
def word(prob,shift,angles):
    # Fixed component phases on each circle, arbitrary local ray phases at each point.
    phase = rng.uniform(-3,3,3) + rng.uniform(-3,3,(len(angles),1))
    v = np.sqrt(np.array(prob,float))*np.exp(1j*(phase + angles[:,None]*(np.arange(3)+shift)))
    P = v[:,:,None]*v[:,None,:].conj()
    return np.trace(np.linalg.multi_dot(list(P)))
for length in range(2,11):
    for k in range(40):
        angles=rng.uniform(-np.pi,np.pi,length)
        g=word(p,-1,angles)
        n=word(conic(a),0,angles)
        h=word(conic(-a),0,angles)
        assert abs(g-h)<2e-14 and abs(g-n.conjugate())<2e-14
        assert abs(word(p,-1,angles[::-1])-g.conjugate())<2e-14
print('PASS 360 words of lengths 2 through 10 and reversed orders')
for sign in (1,-1):
    g=sign*s.im(T)
    assert g*g>0 and (-g)*g<0
assert s.im(T)*s.im(s.conjugate(T))<0
print('PASS common reversal preserves the sign product, single reversal flips it')
