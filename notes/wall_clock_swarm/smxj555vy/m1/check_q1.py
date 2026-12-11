#!/usr/bin/env python3
"""Numerical checks for Q1.  The exact zero-set and sign proofs are in Lean."""
import numpy as np

np.set_printoptions(precision=8, suppress=True)
TAU = 2.0 * np.pi
SIGMA1 = np.array([[0, 1], [1, 0]], dtype=complex)
SIGMA2 = np.array([[0, -1j], [1j, 0]], dtype=complex)


def stated_block(a, b):
    """Hermitian zero-mode block having the programme's stated spectrum."""
    return TAU * (a * SIGMA1 + b * SIGMA2)


def literal_block(a, b):
    """The alpha/beta part of i*sigma*(d+alpha), for real alpha,beta."""
    return 1j * TAU * (a * SIGMA1 + b * SIGMA2)


def stated_eigenvalues(a, b, M=2):
    vals = []
    for m in range(-M, M + 1):
        for n in range(-M, M + 1):
            vals.extend(eigvalsh_checked(stated_block(m + a, n + b)))
    return np.sort(np.array(vals))


def eigvalsh_checked(block):
    defect = np.linalg.norm(block - block.conj().T)
    assert defect < 1e-12, defect
    return np.linalg.eigvalsh(block)


print("1. Literal real-alpha convention is not self-adjoint")
block = literal_block(0.2, -0.1)
print("   Hermitian defect ||D-D^*|| =", np.linalg.norm(block - block.conj().T))
print("   literal eigenvalues =", np.linalg.eigvals(block))
print("   claimed real magnitudes = +/-", TAU * np.hypot(0.2, -0.1))

print("\n2. Exact sign symmetry of the standard repaired/stated spectrum")
for a, b in [(0.17, -0.11), (0.0, 0.0), (1.0, -2.0), (-0.49, 0.5)]:
    values = stated_eigenvalues(a, b, M=2)
    pair_error = np.max(np.abs(values + values[::-1]))
    print(f"   (a,b)=({a:.2f},{b:.2f}): min|lambda|={np.min(np.abs(values)):.10g}, "
          f"max opposite-pair error={pair_error:.3g}")
    if (a, b) == (0.0, 0.0):
        print("   origin eigenvalues nearest zero:", values[np.argsort(np.abs(values))[:6]])

print("\n3. Radial labels touch; analytic labels cross in opposite directions")
A = stated_block(1.0, 0.0)
print("       t      +2pi*t      -2pi*t       numerical sorted eigenvalues")
for t in [-0.25, -0.10, 0.0, 0.10, 0.25]:
    numerical = np.linalg.eigvalsh(t * A)
    print(f"   {t:7.2f}   {TAU*t:10.6f}   {-TAU*t:10.6f}       {numerical}")
print("   Analytic slopes are +2pi and -2pi: crossing contributions +1 and -1.")
print("   Radial programme labels are +2pi*|t| >= 0 and -2pi*|t| <= 0.")
for t in [-0.25, -0.10, 0.10, 0.25]:
    values = np.linalg.eigvalsh(t * A)
    print(f"   t={t:5.2f}: positive eigenvalue count = {np.count_nonzero(values > 1e-12)}")

print("\n4. A noncontractible-looking zero-avoiding circle has no zero encounter")
# This circle surrounds the zero point in parameter space but never meets it.
theta = np.linspace(0, TAU, 401)
min_abs = np.inf
max_pair_error = 0.0
for t in theta:
    a, b = 0.2 * np.cos(t), 0.2 * np.sin(t)
    values = stated_eigenvalues(a, b, M=2)
    min_abs = min(min_abs, np.min(np.abs(values)))
    max_pair_error = max(max_pair_error, np.max(np.abs(values + values[::-1])))
print("   minimum |lambda| along loop =", min_abs)
print("   maximum opposite-pair error =", max_pair_error)
print("   no zero encounter => SF = 0; all eta pairs cancel => eta = 0")

print("\n5. Truncated eta(s) at s=3 (pair sum, not a conditionally ordered limit)")
for a, b in [(0.17, -0.11), (0.31, 0.22)]:
    values = stated_eigenvalues(a, b, M=3)
    nonzero = values[np.abs(values) > 1e-12]
    eta_s = np.sum(np.sign(nonzero) * np.abs(nonzero) ** (-3.0))
    print(f"   (a,b)=({a},{b}): truncated eta(3) = {eta_s:.17g}")
