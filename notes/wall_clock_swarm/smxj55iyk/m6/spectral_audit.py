"""Exact checks of the torus Dirac formulas in The_Dirac_Origin_v1.md §3.2.

Pauli matrices and Fourier conventions are explicit. No periodic-table data
or fitted parameters enter this script.
"""
import sympy as sp

I = sp.I
pi = sp.pi
a, b, t = sp.symbols("alpha beta t", real=True)
s1 = sp.Matrix([[0, 1], [1, 0]])
s2 = sp.Matrix([[0, -I], [I, 0]])

print("1. CONSTANT FOURIER BLOCK OF THE OPERATOR AS PRINTED")
M = I*a*s1 + I*b*s2
print("M(alpha,beta) = i*alpha*sigma1 + i*beta*sigma2 =")
sp.pprint(M)
print("M^H + M =", sp.simplify(M.H + M))
print("M^H = -M:", sp.simplify(M.H + M) == sp.zeros(2))
print("M^2 =", sp.simplify(M*M))
print("eigenvalues =", list(M.eigenvals()))
numM = M.subs({a: sp.Rational(1, 10), b: 0})
print("at alpha=1/10,beta=0: M =", numM.tolist())
print("numerical eigenvalues =", [complex(z) for z in numM.eigenvals()])
print("claimed real zero-mode pair = +/-", 2*sp.pi*sp.Rational(1, 10), "= +/-", sp.N(2*pi/10))
print("The adjoint discrepancy for the full operator is D^H-D = -2*i*(alpha*sigma1+beta*sigma2).")

print("\n2. STANDARD SELF-ADJOINT REPAIR AND ITS ZERO LOCUS")
# D_rep = i*sigma1*(d_x+2*pi*i*alpha)+i*sigma2*(d_y+2*pi*i*beta).
# On exp(2*pi*i*(m*x+n*y)), its block is -2*pi*(m+alpha)*sigma1
# -2*pi*(n+beta)*sigma2.
m, n = sp.symbols("m n", integer=True)
x, y = sp.symbols("x y", real=True)
R = -x*s1-y*s2
print("R(x,y) = -x*sigma1-y*sigma2 =")
sp.pprint(R)
print("R^H-R =", sp.simplify(R.H-R))
print("R^2/(x^2+y^2) = I:", sp.simplify(R*R-(x**2+y**2)*sp.eye(2)) == sp.zeros(2))
print("eigenvalues =", list(R.eigenvals()))
print("A displayed eigenvalue is zero iff m+alpha=n+beta=0.")
print("For real alpha,beta this says alpha=-m and beta=-n, hence both are integers.")
print("Thus in H=(R/Z)^2 the zero locus is exactly {(0,0)}, not codimension-one rational walls.")

rationals = [sp.Rational(0), sp.Rational(1, 4), sp.Rational(1, 2), sp.Rational(3, 4)]
for aa in rationals:
    for bb in rationals:
        blocks = [(mm, nn) for mm in range(-2, 3) for nn in range(-2, 3)
                  if sp.simplify(mm+aa) == 0 and sp.simplify(nn+bb) == 0]
        if blocks or (aa, bb) in [(sp.Rational(1, 4), 0), (sp.Rational(1, 2), sp.Rational(1, 2))]:
            h = 2*len(blocks)
            print(f"(alpha,beta)=({aa},{bb}): zero blocks={blocks}, h={h}, eta=0, n=(eta+h)/2={sp.Rational(h, 2)}")

print("\n3. TRANSVERSE PATH THROUGH THE ONLY ZERO")
P = R.subs({x: 2*pi*t, y: 0})
print("P(t) =", P.tolist())
print("analytic eigenvalues and slopes: -2*pi*t (slope -2*pi), +2*pi*t (slope +2*pi)")
print("sum of signed crossing slopes =", -2*pi + 2*pi)
for tv in [sp.Rational(-1, 10), 0, sp.Rational(1, 10)]:
    h = 2 if tv == 0 else 0
    print(f"t={tv}: ordinary eigenvalues = +/-2*pi*abs(t) = +/-{sp.N(2*pi*abs(tv))}; h={h}; n=(eta+h)/2={sp.Rational(h, 2)}")
print("The paired analytic crossings have net spectral flow 0; n is 0 on both sides.")

print("\n4. POINT-FUNCTION CONSEQUENCE")
print("At every point the nonzero spectrum is +/- paired, hence eta=0.")
print("For the periodic spin structure h=0 away from (0,0) and h=2 at (0,0).")
print("Consequently the source's n(D)=(eta+h)/2 has range {0,1} only.")
print("For any two generic points, eta_final-eta_initial=0; its formula Delta eta=2*SF forces SF=0.")
print("Therefore this point signature cannot give three pairwise distinct values to H,e-,e+.")
print("Assigning a path-history SF instead is extra path data, not a function of (alpha,beta) or element data.")
print("Under (alpha,beta)->(-alpha,-beta), reindex (m,n)->(-m,-n): the spectrum, h, eta and n are unchanged.")
print("Thus modelling charge conjugation by holonomy reversal gives n(e-)=n(e+), not opposite signatures.")
