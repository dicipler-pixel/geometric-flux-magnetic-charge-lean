"""Exact checks of the displayed torus operator and its minimal repair.

Coordinates are on (R/Z)^2, so periodic Fourier modes are exp(2*pi*i*(m*x+n*y)).
All calculations use SymPy exact arithmetic (no floating-point tolerances).
"""
import sympy as sp

I = sp.I
pi = sp.pi
s1 = sp.Matrix([[0, 1], [1, 0]])
s2 = sp.Matrix([[0, -I], [I, 0]])
s3 = sp.Matrix([[1, 0], [0, -1]])
m, n, alpha, beta = sp.symbols("m n alpha beta", real=True)


def fourier_original(mval, nval, aval=alpha, bval=beta):
    """Matrix of i*s1*(d_x+alpha)+i*s2*(d_y+beta) on one Fourier mode."""
    a = 2*pi*I*mval + aval
    b = 2*pi*I*nval + bval
    return I*a*s1 + I*b*s2


def fourier_repaired(mval, nval, aval=alpha, bval=beta):
    """Matrix after replacing alpha,beta by 2*pi*i*alpha,2*pi*i*beta."""
    return -2*pi*((mval+aval)*s1 + (nval+bval)*s2)


def dagger(a):
    return a.conjugate().T


H = fourier_original(m, n)
Hr = fourier_repaired(m, n)
a = 2*pi*I*m + alpha
b = 2*pi*I*n + beta
r2 = (m+alpha)**2 + (n+beta)**2

print("=== 1. Displayed operator, as written ===")
print("H(m,n) =")
sp.pprint(H)
print("H - H^dagger =")
sp.pprint(sp.simplify(H-dagger(H)))
print("expected 2*i*(alpha*s1+beta*s2) =")
sp.pprint(2*I*(alpha*s1+beta*s2))
print("H^2 + ((2*pi*i*m+alpha)^2+(2*pi*i*n+beta)^2)*Id =")
sp.pprint(sp.simplify(H**2 + (a**2+b**2)*sp.eye(2)))

H100 = fourier_original(0, 0, 1, 0)
print("At m=n=0, alpha=1, beta=0: H =")
sp.pprint(H100)
print("eigenvalues =", H100.eigenvals())
print("claimed first eigenvalue pair would be", [-2*pi, 2*pi])
print("H^2 at this point =", H100**2)

print("\n=== 2. Minimal self-adjoint repair ===")
print("Hr - Hr^dagger =", sp.simplify(Hr-dagger(Hr)))
print("Hr^2 - 4*pi^2*((m+alpha)^2+(n+beta)^2)*Id =")
sp.pprint(sp.simplify(Hr**2-4*pi**2*r2*sp.eye(2)))
print("eigenvalues at m=1,n=-2,alpha=1/7,beta=-1/5 =")
example = fourier_repaired(1, -2, sp.Rational(1, 7), -sp.Rational(1, 5))
sp.pprint(example.eigenvals())
print("claimed radius squared at this example =", sp.simplify(r2.subs({m:1,n:-2,alpha:sp.Rational(1,7),beta:-sp.Rational(1,5)})))
print("chirality {sigma3,Hr} =", sp.simplify(s3*Hr+Hr*s3))

print("\n=== 3. Zero locus of the repaired spectrum ===")
print("A zero requires m+alpha=0 AND n+beta=0 for integers m,n.")
print("Hence alpha and beta must both be integers; on (R/Z)^2 this is only (0,0).")
for aval,bval in [(sp.Rational(1,2),0),(sp.Rational(1,3),sp.Rational(2,3)),(0,0)]:
    # Minimize over a finite window large enough to include the nearest integer pair.
    vals = []
    for mi in range(-3,4):
        for ni in range(-3,4):
            vals.append(((mi+aval)**2+(ni+bval)**2,mi,ni))
    best = min(vals, key=lambda x: float(x[0]))
    print(f"alpha={aval}, beta={bval}: nearest (m,n)=({best[1]},{best[2]}), min r^2={sp.simplify(best[0])}")
print("At alpha=beta=m=n=0, repaired Fourier matrix =", fourier_repaired(0,0,0,0))
print("Therefore the zero Fourier block has kernel dimension 2; every other block there is nonzero.")

print("\n=== 4. Eta consequence of the repaired symmetric spectrum ===")
print("For r != 0 the block has one eigenvalue +2*pi*r and one -2*pi*r.")
print("Thus each block contributes sign(lambda)*abs(lambda)^(-s) + sign(-lambda)*abs(-lambda)^(-s) = 0.")
print("At r=0 the two zero eigenvalues are omitted from the displayed eta sum.")
print("So eta(D_{alpha,beta})=0 for every holonomy under the repaired symmetric spectrum.")
print("Consequently the source's displayed generic-endpoint formula eta1-eta0=2*SF forces SF=0.")

print("\n=== 5. The alleged single paired crossing, computed exactly ===")
t = sp.symbols("t", real=True)
path = fourier_repaired(0, 0, t, 0)
v_up = sp.Matrix([1, -1])   # eigenvalue +2*pi*t: upward crossing at t=0
v_down = sp.Matrix([1, 1])  # eigenvalue -2*pi*t: downward crossing at t=0
print("The zero-mode block on alpha=t,beta=0 is Hr(t) =")
sp.pprint(path)
print("Hr(t)*[1,-1] - (2*pi*t)*[1,-1] =", sp.simplify(path*v_up-2*pi*t*v_up))
print("Hr(t)*[1,1] - (-2*pi*t)*[1,1] =", sp.simplify(path*v_down+2*pi*t*v_down))
print("Signed spectral flow = (+1 for +2*pi*t) + (-1 for -2*pi*t) = 0.")
print("Unsigned zero-crossing count = 2; net spectral flow = 0.")
print("For t != 0, the +/- pair makes eta=0; so eta(final)-eta(initial)=0, not 2.")
print("At t=0, h=2; away from t=0, h=0. Hence (eta+h)/2 is 1 only at the isolated singular point, 0 on both sides.")
