"""Exact checks for the arithmetic/polynomial side of the Q3 host report.
No hyperbolicity claim is inferred numerically here.
"""
import math
import sympy as sp

t = sp.Symbol("t")


def torus_alexander(p: int, q: int) -> sp.Expr:
    """Standard Alexander polynomial formula, up to multiplication by +/-t^k."""
    return sp.cancel((t ** (p * q) - 1) * (t - 1) /
                     ((t ** p - 1) * (t ** q - 1)))


print("Torusknot Alexander polynomials (unnormalized representative):")
for p, q in [(2, 3), (2, 5), (3, 4)]:
    delta = sp.expand(torus_alexander(p, q))
    genus = sp.Rational((p - 1) * (q - 1), 2)
    print(f"  T({p},{q}): Delta={delta}; genus={genus}")

assert sp.expand(torus_alexander(2, 3) - (t**2 - t + 1)) == 0
assert sp.expand(torus_alexander(2, 5) -
                 (t**4 - t**3 + t**2 - t + 1)) == 0

minimal = []
for p in range(2, 101):
    for q in range(p + 1, 101):
        if math.gcd(p, q) == 1 and (p - 1) * (q - 1) == 2:
            minimal.append((p, q))
print("Coprime 2 <= p < q <= 100 with genus 1:", minimal)
assert minimal == [(2, 3)]

# The standard trefoil-group presentation is <a,b | a^2=b^3>.
# Its abelianization admits a -> 3, b -> 2 in Z because the relation holds.
a_image = 3
b_image = 2
print("Trefoil group abelianization check: 2*a =", 2 * a_image,
      ", 3*b =", 3 * b_image, ", central z=a^2=b^3 maps to", 2 * a_image)
assert 2 * a_image == 3 * b_image == 6
print("Thus z has nonzero image in Z and is nontrivial; commutation with a,b is Lean-checked.")

print("PASS: exact polynomial, finite arithmetic, and abelianization checks")
