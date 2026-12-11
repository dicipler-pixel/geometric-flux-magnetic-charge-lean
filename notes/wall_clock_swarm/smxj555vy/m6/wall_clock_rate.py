#!/usr/bin/env python3
"""Checks for the 1D holonomy pump and the claimed wall-clock rate.

The only dynamics assumed here are supplied explicitly: a(t) = a0 + q*t/T.
A closed spatial loop at fixed a has no time-dependent operator and hence no
spectral-flow events to count.
"""
from fractions import Fraction
import cmath
import math

TAU = 2.0 * math.pi


def eig(n: int, a: float) -> float:
    """Eigenvalue of -i d/dx + 2*pi*a in Fourier mode n on unit S^1."""
    return TAU * (n + a)


def crossing_modes(a0: float, a1: float, margin: int = 3):
    """All labelled modes n whose straight branch crosses zero on (a0,a1)."""
    lo = math.floor(min(-a0, -a1)) - margin
    hi = math.ceil(max(-a0, -a1)) + margin
    return [n for n in range(lo, hi + 1)
            if min(a0, a1) < -n < max(a0, a1)]


def signed_sf(a0: float, a1: float) -> int:
    """Signed zero crossings for a straight monotonic segment a0 -> a1."""
    if a0 == a1:
        return 0
    direction = 1 if a1 > a0 else -1
    return direction * len(crossing_modes(a0, a1))


print("1D PUMP: lambda_n(a) = 2*pi*(n+a)")
print("a values:", [-0.5, -0.25, 0.0, 0.25, 0.5])
for n in (-1, 0, 1):
    vals = [eig(n, a) for a in (-0.5, -0.25, 0.0, 0.25, 0.5)]
    print(f"  n={n:+d}: " + "  ".join(f"{x:+.9f}" for x in vals))
print("central branch signs at a=-1/2,0,+1/2:",
      [float(Fraction((-1 if eig(0, a) < 0 else 1) if eig(0, a) != 0 else 0, 1))
       for a in (-0.5, 0.0, 0.5)])
print("modes crossing on -1/2 < a < 1/2:", crossing_modes(-0.5, 0.5))
forward = signed_sf(-0.5, 0.5)
backward = signed_sf(0.5, -0.5)
print("signed SF for a=-1/2 -> +1/2:", forward)
print("signed SF for the reversed path a=+1/2 -> -1/2:", backward)
print("net SF for forward followed by reverse:", forward + backward)
assert (forward, backward, forward + backward) == (1, -1, 0)
for q in (-2, -1, 1, 2):
    a_start = 0.137
    a_end = a_start + q
    crossings = crossing_modes(a_start, a_end)
    flow = signed_sf(a_start, a_end)
    print(f"  monotonic full-turn drive q={q:+d}: crossings={len(crossings)}, signed SF={flow:+d}")
    assert flow == q

# The operator family is periodic up to unitary gauge equivalence. Check spectra
# numerically over a large common mode window (edges are intentionally omitted).
a0, a1 = -0.5, 0.5
N = 40
left = sorted(eig(n, a0) for n in range(-N + 1, N))
right = sorted(eig(n, a1) for n in range(-N, N + 1))
err = max(abs(x - y) for x, y in zip(left, right))
print("max endpoint spectral mismatch after mode relabelling:", err)
assert err < 1e-12

print("\nRATE: q wall crossings per lap, T=L/v, f=q*v/L")
v = 6.0
for q in (1, 2):
    for L in (1.0, 2.0, 4.0):
        print(f"  q={q}, v={v:g}, L={L:g}: rev={v/L:.6f} Hz, wall={q*v/L:.6f} Hz")
print("doubling L at fixed q,v: wall-rate ratio =",
      (1 * v / 4.0) / (1 * v / 2.0))
print("q=1 identity check max |q*v/L-v/L| =",
      max(abs(1 * v / L - v / L) for L in (0.1, 1.0, 10.0, 1e6)))
print("same q=1 for both knots: f4/f3 =", (1 * v / 2.0) / (1 * v / 2.0))
print("extra, unproved postulate q=CN would give f4/f3 =", 4 / 3)
print("CN calibration 3^(CN/2): f4/f3 =", 3 ** ((4 - 3) / 2),
      "; sqrt(3) =", math.sqrt(3))

# A count rate is not automatically a Fourier line. Repeat two delta-like
# events per period T at offsets 0,T/4. Their mean rate is 2/T, but the Fourier
# coefficient of the periodic event train at harmonic 2 is exactly zero.
print("\nCOUNT RATE IS NOT AUTOMATICALLY A LINE")
offsets = (0.0, 0.25)  # fractions of the lap period T
print("events per lap:", len(offsets), "; mean event rate = 2/T")
for harmonic in (1, 2, 3, 4):
    coefficient = sum(cmath.exp(-2j * math.pi * harmonic * u) for u in offsets)
    print(f"  event-train Fourier coefficient at {harmonic}/T:",
          f"{coefficient.real:+.12f}{coefficient.imag:+.12f}i",
          f" modulus={abs(coefficient):.12f}")
print("Exact obstruction at 2/T: 1 + exp(-2*pi*i*2*(1/4)) = 0")
assert abs(sum(cmath.exp(-2j * math.pi * 2 * u) for u in offsets)) < 1e-12
