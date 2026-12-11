#!/usr/bin/env python3
"""Recompute Alexander polynomials and Levine--Tristram signatures.

The three genus-one Seifert matrices are standard choices, in the orientation
for which sigma(3_1) = sigma(5_2) = -2. Only numpy and sympy are required.
No complex-volume computation is performed here (SnapPy is unavailable).
"""
import cmath
import math
import numpy as np
import sympy as sp

t = sp.symbols("t")

# V maps to det(V - t V^T), whose Laurent normalization is det(V-tV^T)/t.
KNOTS = {
    "3_1": sp.Matrix([[-1, 1], [0, -1]]),
    "4_1": sp.Matrix([[1, 0], [-1, -1]]),
    "5_2": sp.Matrix([[-1, 1], [0, -2]]),
}
EXPECTED_LAURENT = {
    "3_1": t - 1 + 1/t,
    "4_1": -t + 3 - 1/t,
    "5_2": 2*t - 3 + 2/t,
}


def exact_signature_from_eigenvalues(eigenvalues):
    return sum(1 if x > 0 else -1 if x < 0 else 0 for x in eigenvalues)


def lt_matrix_numeric(V, theta):
    """(1-w)V + (1-conjugate(w))V^T with w=exp(i theta)."""
    w = cmath.exp(1j*theta)
    vn = np.array(V.tolist(), dtype=complex)
    return (1-w)*vn + (1-w.conjugate())*vn.T


def lt_signature_numeric(V, theta):
    a = lt_matrix_numeric(V, theta)
    assert np.max(np.abs(a-a.conj().T)) < 1e-12
    ev = np.linalg.eigvalsh(a)
    return int(np.sum(ev > 1e-9)-np.sum(ev < -1e-9)), ev


for name, V in KNOTS.items():
    print("="*72)
    print(name, " Seifert matrix V =", V.tolist())
    alex = sp.expand((V-t*V.T).det())
    laurent = sp.expand(alex/t)
    assert sp.simplify(laurent-EXPECTED_LAURENT[name]) == 0
    print("det(V-t V^T) =", alex, "; Delta(t) = det/t =", laurent,
          "; Delta(1) =", sp.simplify(laurent.subs(t, 1)))

    S = V+V.T
    sev_expanded = [ev for ev, multiplicity in S.eigenvals().items()
                    for _ in range(multiplicity)]
    sig = exact_signature_from_eigenvalues(sev_expanded)
    print("V+V^T =", S.tolist(), "; eigenvalues =", sev_expanded,
          "; signature =", sig, "; |signature|/2 =", abs(sig)//2)
    # Reversing the ambient orientation negates the symmetrized Seifert form.
    mirror_sig = exact_signature_from_eigenvalues([-x for x in sev_expanded])
    assert mirror_sig == -sig
    print("mirror signature =", mirror_sig, "(nonzero signature obstructs amphichirality)")

    print("Alexander roots:")
    for r in sp.solve(sp.Eq(alex, 0), t):
        modulus_sq = sp.simplify(sp.expand_complex(r*sp.conjugate(r)))
        print("  ", r, "; |root|^2 =", modulus_sq)

    if name == "3_1":
        roots = [sp.Rational(1, 2)+sp.sqrt(3)*sp.I/2]
        root_description = "omega = exp(i pi/3), theta/pi = 1/3"
    elif name == "5_2":
        roots = [sp.Rational(3, 4)+sp.sqrt(7)*sp.I/4]
        root_description = "omega = (3+i sqrt(7))/4, cos(theta) = 3/4"
        print("upper jump theta/pi =", math.acos(0.75)/math.pi)
    else:
        roots = []
        root_description = "no Alexander roots on the unit circle; no LT jumps"
    print(root_description)

    for r in roots:
        w = r
        A = (1-w)*V+(1-sp.conjugate(w))*V.T
        detA = sp.simplify(A.det())
        trA = sp.simplify(sp.expand_complex(A.trace()))
        rankA = A.rank()
        assert detA == 0 and rankA == 1 and trA < 0
        # Rank one and negative trace imply one negative and one zero eigenvalue.
        print("  at root: det(A)=0, rank(A)=1, tr(A)=", trA,
              ", hence sigma_omega at the root = -1")

    if name == "3_1":
        sample_parameters = [0.01, 0.30, 0.34, 0.50, 1.0]
        expected = [0, 0, -2, -2, -2]
    elif name == "5_2":
        u = math.acos(0.75)/math.pi
        sample_parameters = [0.01, u-0.001, u+0.001, 0.50, 1.0]
        expected = [0, 0, -2, -2, -2]
    else:
        sample_parameters = [0.01, 0.25, 0.50, 0.75, 1.0]
        expected = [0, 0, 0, 0, 0]
    print("LT samples with omega=exp(i theta), listed by theta/pi:")
    actual = []
    for u in sample_parameters:
        signature, ev = lt_signature_numeric(V, math.pi*u)
        actual.append(signature)
        print("  theta/pi = %.12f  sigma = %+d  eigenvalues = %s" %
              (u, signature, np.array2string(ev, precision=8)))
    assert actual == expected
    if name == "4_1":
        print("LT function is identically zero at these regular points; exact root check gives no jumps.")

print("="*72)
print("SUMMARY: (sigma, |sigma|/2, number of upper-half-circle jumps)")
print("  3_1: (-2, 1, 1)")
print("  4_1: ( 0, 0, 0)")
print("  5_2: (-2, 1, 1)")
print("All exact determinant, Alexander-normalization, root-rank and sample-signature assertions passed.")
print("SnapPy unavailable; Vol+iCS values are recorded inputs, not recomputed.")
print("Recorded: 4_1 (Vol, CS) = (2.0298832, 0); 5_2 = (2.8281221, -3.0241284).")
print("These noninteger values do not supply an integer one-tick invariant.")
