"""A minimal genuine spectral-flow ladder, and the cost of using it.

Reference for the standard example: Vafa--Witten, Eigenvalues of the Dirac
Operator, §3, https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/BFb0084581/chapter12.pdf
The displayed calculation is independently checked with SymPy.
"""
import math
import sympy as sp

t = sp.symbols("t", real=True)
print("D_t = -i d/dx + t on S^1, eigenfunctions exp(i*m*x), eigenvalues m+t.")
print("Every analytic eigenbranch has slope +1, so increasing t crosses one mode upward at each integer.")
print("Choose basepoint t0=1/2. Straight-path SF is")
print("N(t)= floor(t) for t not in Z: integers strictly between 1/2 and t are counted with orientation.")
for tv in [sp.Rational(-5,2), sp.Rational(-3,2), sp.Rational(-1,2), sp.Rational(1,4),
           sp.Rational(3,4), sp.Rational(5,4), sp.Rational(9,4)]:
    # Independent signed integer count, rather than evaluating floor in the test loop.
    if tv > sp.Rational(1,2):
        crossings = [k for k in range(-10,11) if sp.Rational(1,2) < k < tv]
        N = len(crossings)
    else:
        crossings = [k for k in range(-10,11) if tv < k < sp.Rational(1,2)]
        N = -len(crossings)
    assert N == math.floor(tv)
    print(f"t={str(tv):>4}: signed integers crossed={crossings}, N={N}, floor(t)={math.floor(tv)}")
print("Peeling by one rung is decreasing t across one integer: Delta N=-1.")
print("But D_(t+1)=exp(-i*x) D_t exp(i*x), so the operator on holonomy space R/Z is unchanged while N(t+1)=N(t)+1.")
print("Therefore N lives on the universal-cover/path history, not on a point of R/Z.")
print("In centred coordinate u=t-1/2, N(u)=floor(u+1/2), hence N(-u)=-N(u) away from walls.")
for uv in [sp.Rational(-7,4), sp.Rational(-3,4), sp.Rational(-1,4),
           sp.Rational(1,4), sp.Rational(3,4), sp.Rational(7,4)]:
    assert math.floor(uv+sp.Rational(1,2)) == -math.floor(-uv+sp.Rational(1,2))
print("Centred antisymmetry checked on six generic points; using it for e+/e- would require assigning opposite u values.")

print("\nEta check on 0<t<1 (positive branch m>=0, negative branch m<=-1):")
eta = sp.simplify(sp.zeta(0,t)-sp.zeta(0,1-t))
print("eta(t)=zeta(0,t)-zeta(0,1-t)=", eta)
print("This nonconstant eta contrasts with eta=0 for the symmetric T^2 spectrum.")
print("COST: this working example uses S^1 and a chosen basepoint/oriented lift; it does not repair the T^2 point function or provide an element-to-t map.")
