#!/usr/bin/env python3
"""Numerical checks for the Spin^c transport-law audit.

Geometric model (analytic, not fitted): on a knot exterior X, let eta be a
closed 1-form dual to the oriented meridian, so integral_ell eta = Lk(ell,gamma).
Put A_a = 2*pi*a*eta. Then dA_a = 0 for every real a, while
integral_ell A_a = 2*pi*a*Lk(ell,gamma). The script evaluates the resulting
U(1) full and half holonomies. It does not construct eta numerically.
"""
import cmath
import math

TOL = 2.0e-12


def close(z, w, tol=TOL):
    return abs(z - w) < tol


def full_holonomy(a, n):
    """exp(i * integral A_a) for a loop with Lk = n."""
    return cmath.exp(2j * math.pi * a * n)


def half_holonomy(a, n):
    """The determinant square-root factor exp(i * integral A_a / 2)."""
    return cmath.exp(1j * math.pi * a * n)


def advertised_sign(w, n):
    return (-1) ** ((w + n) % 2)


print("FLAT-CONNECTION FAMILY: A_a = 2*pi*a*eta, d eta = 0")
print("All rows have F = dA_a = 0 and hence [F/(2*pi)] = 0.")
print("For a meridian n = Lk(mu,gamma) = +1 (fixed orientation):")
print("   a     Re half     Im half      Re full     Im full    advertised sign (w=0)")
for a in (0.0, 0.25, 0.5, 1.0, 1.5, 2.0):
    h = half_holonomy(a, 1)
    H = full_holonomy(a, 1)
    print(f"{a:5.2f}  {h.real:10.6f}  {h.imag:10.6f}  {H.real:11.6f}  {H.imag:10.6f}    {advertised_sign(0, 1):+d}")
    assert close(H, full_holonomy(a + 1.0, 1))

print("\nDECISIVE COUNTEREXAMPLES (same Lk=1, same F=0, same advertised sign):")
for a in (0.0, 1.0):
    print(f"a={a:.0f}: half holonomy = {half_holonomy(a, 1):.6f}")
assert close(half_holonomy(0.0, 1), 1.0)
assert close(half_holonomy(1.0, 1), -1.0)
assert not close(half_holonomy(0.5, 1), -1.0)
print("a=0 refutes an obligatory -1; a=0.5 also gives a non-sign phase i.")

print("\nFACTORIZATION/LARGE-GAUGE CHECK:")
print("For n odd, A_a -> A_(a+1) leaves full holonomy fixed but negates its square root.")
for a in (0.0, 0.2, 0.7):
    for n in (-3, -1, 1, 3, 5):
        assert close(full_holonomy(a + 1, n), full_holonomy(a, n))
        assert close(half_holonomy(a + 1, n), -half_holonomy(a, n))
print("PASS: a compatible spin lift/frame bit must compensate this square-root sign;")
print("      a fixed geometric w alone cannot make the displayed factors separately gauge invariant.")

print("\nPURE PARITY ARITHMETIC (conditionally on the advertised a=1 law):")
for w in (0, 1):
    for n in range(-8, 9):
        assert advertised_sign(w, n + 2) == advertised_sign(w, n)
        assert advertised_sign(w, -n) == advertised_sign(w, n)
print("PASS: sign(w,n+2)=sign(w,n) and sign(w,-n)=sign(w,n).")
print("Meridian n=+1 or -1 therefore gives exactly the same sign for fixed w.")
for knot in ("unknot", "trefoil", "figure-eight", "5_2", "any other knot"):
    print(f"{knot:16s}: meridian parity 1; net sign w=0 -> {advertised_sign(0, 1):+d}; w=1 -> {advertised_sign(1, 1):+d}")
print("The knot labels are illustrative: this table checks parity, not knot geometry.")

print("\nFRAME-DATA CHECK:")
for n in range(-4, 5):
    for w in (0, 1):
        assert advertised_sign(1 - w, n) == -advertised_sign(w, n)
print("PASS: replacing w by w+1 mod 2 flips the displayed product.")
print("Thus w is essential data, not something supplied by Lk or by the knot.")

print("\nALL ASSERTIONS PASSED")
