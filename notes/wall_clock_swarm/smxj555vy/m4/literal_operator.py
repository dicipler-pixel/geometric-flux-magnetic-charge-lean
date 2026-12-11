"""Exact and numerical checks of the Dirac operator as literally printed.

Coordinates are on R/Z and Fourier modes are exp(2*pi*I*(m*x+n*y)).
No input files or third-party numerical results are used.
"""
import sympy as sp

I = sp.I
pi = sp.pi
alpha, beta = sp.symbols("alpha beta", real=True)
m, n = sp.symbols("m n", integer=True)
sigma1 = sp.Matrix([[0, 1], [1, 0]])
sigma2 = sp.Matrix([[0, -I], [I, 0]])


def literal_symbol(a, b, p, q):
    A = a + 2*pi*I*p
    B = b + 2*pi*I*q
    return sp.simplify(I*(A*sigma1 + B*sigma2))


def claimed_pair(a, b, p, q):
    r = 2*pi*sp.sqrt((p+a)**2 + (q+b)**2)
    return sp.Matrix([r, -r])


def corrected_symbol(a, b, p, q):
    # sigma1*(-i*d_x + 2*pi*a) + sigma2*(-i*d_y + 2*pi*b)
    return 2*pi*((p+a)*sigma1 + (q+b)*sigma2)


def max_abs(values):
    return max(abs(complex(v)) for v in values)


print("GENERAL LITERAL FOURIER SYMBOL")
D = literal_symbol(alpha, beta, m, n)
print("D_mn =", D)
print("D_mn^2 =", sp.simplify(D*D))
print("D_mn^* - D_mn =", sp.simplify(D.H - D))

print("\nMODE (0,0): HERMITICITY FAILURE AND EIGENVALUES")
D00 = literal_symbol(alpha, beta, 0, 0)
print("D_00 =", D00)
print("D_00^* - D_00 =", sp.simplify(D00.H - D00))
print("D_00 eigenvalues =", list(D00.eigenvals()))

samples = [(0.2, 0.0, 0, 0), (0.2, 0.3, 0, 0),
           (0.2, 0.0, 1, 0), (0.2, 0.3, -2, 5)]
print("\nNUMERIC: literal eigenvalues versus the programme's claimed real pair")
for a, b, p, q in samples:
    M = literal_symbol(a, b, p, q)
    ev = list(M.evalf().eigenvals())
    claim = list(claimed_pair(a, b, p, q).evalf())
    herm_residual = max_abs((M.H-M).evalf())
    pair_error = min(max(abs(complex(ev[0]-claim[0])), abs(complex(ev[1]-claim[1]))),
                     max(abs(complex(ev[0]-claim[1])), abs(complex(ev[1]-claim[0]))))
    print(f"(a,b,m,n)=({a},{b},{p},{q}): eig={ev}; claimed={claim}; "
          f"||D*-D||max={herm_residual:.6g}; best_pair_error={pair_error:.6g}")

print("\nCORRECTED SELF-ADJOINT OPERATOR: sigma_j*(-i*d_j + 2*pi*holonomy)")
C = corrected_symbol(alpha, beta, m, n)
print("C_mn^* - C_mn =", sp.simplify(C.H-C))
print("C_mn^2 =", sp.simplify(C*C))
worst_corrected = 0.0
worst_corrected_herm = 0.0
for a, b, p, q in samples + [(0.7, -0.4, 2, -3)]:
    M = corrected_symbol(a, b, p, q).evalf()
    ev = sorted([complex(z) for z in M.eigenvals()], key=lambda z: z.real)
    claim = sorted([complex(z) for z in claimed_pair(a, b, p, q).evalf()], key=lambda z: z.real)
    error = max(abs(ev[j]-claim[j]) for j in range(2))
    worst_corrected = max(worst_corrected, error)
    worst_corrected_herm = max(worst_corrected_herm, max_abs(M.H-M))
    print(f"(a,b,m,n)=({a},{b},{p},{q}): eig={ev}; claimed={claim}; error={error:.3g}")
print(f"SUMMARY: worst corrected Hermitian residual={worst_corrected_herm:.3g}; "
      f"worst corrected eigenvalue error={worst_corrected:.3g}")
assert worst_corrected_herm < 1e-10
assert worst_corrected < 1e-10
