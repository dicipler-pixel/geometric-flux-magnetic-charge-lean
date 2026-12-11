"""Distinguish self-adjoint spectral flow from chiral off-diagonal winding.

This is only the local two-by-two Fourier block near the zero.  It does not
assert an index for the infinite full torus operator.
"""
import numpy as np

N = 4096
theta = 2*np.pi*np.arange(N)/N
# H(theta) = -2*pi*(cos(theta)*sigma1 + sin(theta)*sigma2)
# Lower-left off-diagonal entry is q(theta) = -2*pi*exp(i*theta).
q = -2*np.pi*np.exp(1j*theta)
phase_steps = np.angle(np.roll(q, -1)/q)
winding = phase_steps.sum()/(2*np.pi)

max_eigenvalue_deviation = 0.0
min_absolute_eigenvalue = np.inf
for angle in theta[::64]:
    H = -2*np.pi*np.array([[0, np.cos(angle)-1j*np.sin(angle)],
                           [np.cos(angle)+1j*np.sin(angle), 0]])
    ev = np.linalg.eigvalsh(H)
    max_eigenvalue_deviation = max(
        max_eigenvalue_deviation, float(np.max(np.abs(ev-[-2*np.pi, 2*np.pi]))))
    min_absolute_eigenvalue = min(min_absolute_eigenvalue, float(np.min(np.abs(ev))))

print(f"samples = {N}; eigenvalue checks = {len(theta[::64])}")
print(f"winding of lower-left q = {winding:.16f}")
print(f"max eigenvalue deviation from +/-2*pi = {max_eigenvalue_deviation:.3e}")
print(f"minimum absolute eigenvalue on loop = {min_absolute_eigenvalue:.16f}")
print("No eigenvalue reaches zero on this closed loop, so self-adjoint spectral flow = 0.")
print("The nonzero integer here is the winding of the chiral off-diagonal symbol,")
print("not spectral flow and not an eta jump. Its sign depends on orientation conventions.")
