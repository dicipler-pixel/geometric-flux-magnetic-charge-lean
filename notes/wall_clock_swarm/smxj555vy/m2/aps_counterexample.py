#!/usr/bin/env python3
"""Exact/numerical checks of the APS conventions used by the wall programme.

The self-adjoint model here is the scalar family on x in R/Z:
    D_t = (2*pi*i)^(-1) d/dx + t,  lambda_j(t) = j + t,  j in Z.
This is the -i d/dx+t model on R/(2*pi*Z), with holonomy phase 2*pi*t.
No claim is made that this is the (chirally symmetric) flat 2-torus family.
"""
from fractions import Fraction
import mpmath as mp

mp.mp.dps = 40


def eta_circle(r, s=0):
    """Analytic eta function for r=t mod 1 in (0,1)."""
    r = mp.mpf(r)
    assert 0 < r < 1
    # positive levels: r, 1+r, ...; negative-level magnitudes: 1-r, 2-r, ...
    return mp.zeta(s, r) - mp.zeta(s, 1-r)


def exact_eta_circle(r: Fraction) -> Fraction:
    """zeta_H(0,a)=1/2-a, hence eta=1-2r for 0<r<1."""
    assert 0 < r < 1
    return 1 - 2*r


print("1. Hurwitz-zeta check of eta(r)=1-2r, 0<r<1")
for r_text in ("0.25", "0.5", "0.75", "0.9"):
    r = mp.mpf(r_text)
    print(f"r={r_text}: numerical={mp.nstr(eta_circle(r), 24)}, "
          f"formula={mp.nstr(1-2*r, 24)}")
print("Convergence of the analytically continued value at r=1/4:")
for s_text in ("2", "1", "0.1", "0.001", "0"):
    s = mp.mpf(s_text)
    print(f"  s={s_text:>5}: {mp.nstr(eta_circle(mp.mpf('0.25'), s), 28)}")

print("\n2. A full periodic pump contradicts eta(final)-eta(initial)=2 SF")
eps = Fraction(1, 4)
t0, t1 = -eps, 1-eps
# lambda_j(t)=0 exactly when t=-j.  In [-1/4,3/4], the only integer
# value of -j in the interval is 0, so the only crossing is (j,t)=(0,0).
roots = [(j, -j) for j in range(-100, 101) if t0 <= -j <= t1]
assert roots == [(0, 0)]
eta0 = exact_eta_circle(t0 % 1)
eta1 = exact_eta_circle(t1 % 1)
sf = 1  # lambda_0(t)=t changes from negative to positive at t=0.
print(f"path: t in [{t0}, {t1}], zero crossings (j,t): {roots}")
print(f"lambda_0(initial)={float(t0)}, lambda_0(crossing)=0, "
      f"lambda_0(final)={float(t1)}: SF={sf}")
print(f"initial fractional holonomy r={t0 % 1}; final r={t1 % 1}")
print("The spectra at the endpoints are identical by j -> j+1.")
print(f"eta(initial)={eta0}, eta(final)={eta1}, difference={eta1-eta0}")
print(f"But 2 SF={2*sf}; therefore the asserted identity fails. Full APS needs K={sf}.")
near = Fraction(1, 1000)
eta_left = exact_eta_circle((-near) % 1)
eta_right = exact_eta_circle(near)
print(f"Local one-sided values at t=-+1/1000: left={eta_left}, right={eta_right}")
print(f"Their jump is {eta_right-eta_left}; the exact formula is 2-4*eps, tending to 2.")

print("\n3. Eta and reduced eta are not integer spectral-flow counts")
r = Fraction(1, 4)
eta = exact_eta_circle(r)
h = 0
xi = Fraction(eta + h, 2)
print(f"At r={r}: eta={eta}, h={h}, xi=(eta+h)/2={xi}; neither eta nor xi is an integer.")

print("\n4. Reduced eta at the flat 2-torus degeneracy counts kernel, not SF")
# For the displayed symmetric torus spectrum eta=0 at every holonomy.
# Away from the unique degeneracy h=0.  At it the (m,n)=(0,0) Pauli block
# has a two-dimensional kernel, so h=2.
eta_away, eta_wall = 0, 0
xi_away = Fraction(eta_away + 0, 2)
xi_wall = Fraction(eta_wall + 2, 2)
print(f"away: eta={eta_away}, h=0, xi={xi_away}")
print(f"wall: eta={eta_wall}, h=2, xi={xi_wall}")
print("Crossing and returning to a generic point gives xi=0 again; eta difference=0.")
print("The wall value xi=1 is a zero-mode correction, not evidence for |SF|=1.")

print("\n5. Reversal is allowed and negates spectral flow")
# Reverse parameterization: u -> gamma(1-u).  The same crossing is traversed
# downwards.  Endpoints again have equal eta because they are the same two
# invertible operators in the opposite order.
sf_reverse = -sf
print(f"forward SF={sf}; reverse SF={sf_reverse}; concatenated SF={sf+sf_reverse}")
print(f"reverse endpoint eta difference={eta0-eta1}; 2 SF(reverse)={2*sf_reverse}")
print("No topological obstruction to reversal follows from APS or zero crossings.")
print("A positive closed holonomy loop starts and ends at the same operator C;")
print("the rule C1<C2 iff some path has positive SF would therefore imply C<C.")
