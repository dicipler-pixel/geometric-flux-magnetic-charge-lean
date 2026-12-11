# Q1: the flat two-torus has no unit spectral-flow wall

## Bottom line

**No nonzero spectral flow occurs for the stated two-dimensional family.**  Its
zero set in the holonomy torus is one point, not a wall.  Every loop avoiding
that point has spectral flow `0`, and a regular path through the point has two
oppositely signed analytic crossings, again of total spectral flow `0`.
The eta invariant is `0` under the standard eta-regularization.  Thus the model
does not furnish the programme's `Delta n = +/-1` tick.

This conclusion uses the spectrum asserted in the question.  There is also a
separate literal self-adjointness defect in the displayed differential
operator, documented in section 7.

## 1. Exact zero set

Write

```
r_mn(a,b) = sqrt((m+a)^2 + (n+b)^2),
lambda^+_mn = +2*pi*r_mn,       lambda^-_mn = -2*pi*r_mn.
```

Since a sum of two real squares vanishes only term by term,

```
r_mn(a,b) = 0  <==>  m+a = 0 and n+b = 0.
```

Consequently, in the covering plane,

```
Z_R2 = {(a,b) : some lambda^+/-_mn(a,b) = 0} = Z^2.
```

Indeed, at integral `(a,b)=(p,q)`, exactly `(m,n)=(-p,-q)` gives a zero
radius.  In the actual holonomy space `(R/Z)^2`, all these points identify, so

```
Z_(R/Z)^2 = {([0],[0])}.
```

In particular no nonintegral rational holonomy is a zero-mode wall.  The zero
set has codimension two, not one.  At the zero point precisely the two labels
`lambda^+_-p,-q` and `lambda^-_-p,-q` vanish, so the kernel multiplicity in the
stated two-spinor spectrum is `h=2`; away from it, `h=0`.

These assertions are Lean-checked by `radius_eq_zero_iff`,
`zeroSet_iff_integers`, and `zeroSet_on_unit_square` in
`.ultramath/smxj555vy/m1/flat_torus_q1.lean`.

## 2. Touching labels versus analytic crossing labels

For every fixed `(m,n)`, the labels printed in the programme satisfy

```
lambda^+_mn >= 0,       lambda^-_mn <= 0,
```

with equality only on the zero set.  Therefore **these particular signed
labels cannot change sign**.  The plus branch can onlytouch zero and become
positive again; the minus branch is its negative.

There is an important qualification.  At a degeneracy one may smoothly
relabel the actual eigenvectors.  In the conventional Hermitian realization,
a two-by-two Fourier block is (up to an irrelevant positive normalization)

```
H(a,b) = 2*pi*(a*sigma_1 + b*sigma_2),     spec H = {+2*pi*r, -2*pi*r}.
```

Along any line `(a,b)=t*(u,v)` through the origin, put `c=2*pi*sqrt(u^2+v^2)`.
Then `H=t*H(u,v)`, and the **analytic** eigenvalue branches are `+c*t` and
`-c*t`.  One goes from negative to positive and the other from positive to
negative.  Their crossing contributions are respectively `+1` and `-1`, so

```
SF = (+1) + (-1) = 0.
```

Equivalently, the derivative restricted to the two-dimensional kernel is
`H(u,v)`, whose signature is zero.  The radial labels `+c*|t|` and `-c*|t|`
also remain available as continuous, non-analytic labels; they touch rather
than cross.  Numerical diagonalization in `check_q1.py` verifies that there is
one positive and one negative central eigenvalue on both sides of `t=0`.

Hence the sentence "a branch cannot cross" is true only of the displayed
`+/-sqrt` labels.  It would be false if applied to every analytic eigenbranch.
This qualification does not rescue a tick: both descriptions give net flow
zero.

Lean checks the global sign bounds, exact opposite-pair relation, and the fact
that on a zero-avoiding path neither signed label even vanishes
(`eigPlus_nonneg`, `eigMinus_nonpos`, `eigMinus_eq_neg`,
`signed_labels_cannot_cross`).  The analytic central-block calculation is
checked numerically in section 3 of `check_q1.out`.

## 3. Spectral flow on loops

Let `c(t)` be any loop in `(R/Z)^2 \ {([0],[0])}`.  By section 1, no radius
vanishes at any time.  Thus every eigenvalue is nonzero throughout the loop.
No eigenvalue can cross zero, and

```
SF(c) = 0.
```

This applies to small loops surrounding the puncture and to loops winding
around either generator of the holonomy torus.  Winding cannot change that
conclusion: the zero set is still avoided at every time.  Section 4 of the
Python check samples a circle around the covering-space zero and finds minimum
absolute eigenvalue `1.256637061435917` in the truncated spectrum, with exact
opposite-pair symmetry.

For a regular transverse path that does pass through the isolated zero, use
section 2: the only local zero crossings are one upward and one downward, so
the net flow is again `0`.  All remaining Fourier blocks are uniformly away
from zero near the event.  Therefore this family supplies neither `SF=1` loops
nor `Delta n=+/-1` transverse wall crossings.

The APS difference supplies no additional content here: for endpoints in the
same zero-free family, the calculation below gives
`eta(final)-eta(initial)=0=2*SF`.

## 4. Eta is exactly zero

For fixed holonomy, each nonzero radius occurs once with each sign and with
exactly the same absolute magnitude.  For an eta summand of weight
`w=|lambda|^-s`,

```
sign(lambda)*w + sign(-lambda)*w = 0.
```

Lean checks this algebraic identity as `eta_pair_cancels`.  For `Re(s)>2` the
two-dimensional lattice sum converges absolutely, because the terms have size
of order `(m^2+n^2)^(-s/2)`.  One may therefore pair all the summands without
changing the sum.  The eta function is identically zero in that convergent
half-plane, and its analytic continuation is identically zero.  In the standard
eta-regularized sense,

```
eta(D_a,b) = 0       for every (a,b),
```

including the zero-mode point, since the definition in the question excludes
zero eigenvalues.  The literal expression `lim_{s->0+}` needs a summation or
analytic-continuation prescription because the unpaired lattice sum is not
absolutely convergent for small `s`; the standard prescription gives zero, as
does any fixed `(+,-)` pairing.

The numerical script reports truncated `eta(3)` values `-1.06e-16` and
`3.20e-18`; these are floating-point diagonalization residuals.  The proof of
zero is the exact pair cancellation, not those small numbers.

If one instead introduces the different expression `n=(eta+h)/2`, it equals
`1` at the isolated point because `h=2`, and `0` elsewhere.  That is a kernel
jump, **not** a spectral-flow unit.  Using `n` for both `SF` and `(eta+h)/2`
would be the exact symbol equivocation.  The path-defined `n=SF` in this model
is identically zero.

## 5. Claim-by-claim Q1 verdicts

| Claim about the stated `D_(alpha,beta)` | Verdict | Evidence |
|---|---|---|
| There are codimension-one zero-mode walls. | refuted | `Z=Z^2` in the cover and one point in `(R/Z)^2`; exact Lean proof. |
| Every nonintegral rational holonomy can lie on a rational zero wall. | refuted | The same exact zero-set equation. |
| The printed `+2*pi*r` / `-2*pi*r` labels change sign at zero. | refuted | They are globally nonnegative/nonpositive; Lean proof. |
| No analytic eigenvalue branch crosses zero. | refuted | Central analytic branches are `+c*t` and `-c*t`; explicit calculation and numerics. |
| Such an analytic crossing gives one net unit of SF. | refuted | The paired analytic crossings have opposite signs, total `0`. |
| A loop avoiding the zero set has nonzero SF. | refuted | No eigenvalue vanishes anywhere on such a loop. |
| Generic `eta(D)` is zero. | proved | Exact opposite pairs; absolute convergence for `Re(s)>2`, then analytic continuation. |
| `n=SF` realizes minimal nonzero protected asymmetry `|n|=1`. | refuted | For this family the path-defined value is always `0`; `(eta+h)/2` at the kernel point is a different quantity. |
| APS proves that this family has a nonzero tick. | refuted | Here APS only yields the compatible identity `0=2*0`. |
| The literal real-`alpha` displayed operator is self-adjoint with the stated real spectrum. | refuted | Its zero-momentum block is anti-Hermitian with imaginary eigenvalues; direct calculation and numerics. |

"Refuted" above concerns the claimed implication for this operator, not the
general APS or spectral-flow theory.

## 6. Reproducibility

* Exact Lean file: `.ultramath/smxj555vy/m1/flat_torus_q1.lean`.
  Command: `lean flat_torus_q1.lean` from the member directory.  It exits `0`
  with no diagnostics and contains no `sorry`, `admit`, `native_decide`, or new
  axioms.
* Numerical file: `.ultramath/smxj555vy/m1/check_q1.py`.
  Captured output: `.ultramath/smxj555vy/m1/check_q1.out`.
  Command: `python3 check_q1.py`.  It exits `0`.
* Combined command log: `.ultramath/smxj555vy/m1/verification.log`.

The Lean development deliberately proves finite algebraic facts rather than
claiming a formalization of infinite-dimensional spectral flow.  The spectral
flow and analytic-continuation statements above are ordinary self-contained
mathematical proofs; numerics is supporting evidence, not their proof.

## 7. Literal operator caveat

Taken literally with **real** `(alpha,beta)`, the term
`i*sigma_1*(d/dx+alpha)+i*sigma_2*(d/dy+beta)` is not self-adjoint: real
multiplication by `alpha` is self-adjoint, and multiplication by `i*sigma`
makes that contribution anti-self-adjoint.  For example, its zero-momentum
block in the normalization used above is

```
D_literal = 2*pi*i*(a*sigma_1+b*sigma_2),
D_literal^* = -D_literal,
spec(D_literal) = {+2*pi*i*r, -2*pi*i*r}.
```

The script measures a nonzero Hermitian defect and these imaginary
eigenvalues.  The usual flat-unitary-connection repair is
`d/dx+i*alpha` (equivalently intermediates with an anti-Hermitian connection
coefficient).  Without that repair, the asserted real spectrum, eta invariant,
and self-adjoint spectral flow are not even defined as claimed.  With the repair
(or simply granting the stated spectrum), sections 1--5 still give the stronger
conclusion: **no wall tick and no nonzero net spectral flow**.
