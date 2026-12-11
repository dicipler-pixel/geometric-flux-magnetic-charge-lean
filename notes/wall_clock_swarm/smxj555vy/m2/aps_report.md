# APS conventions, the integer $n$, and a closed-path counterexample

## Result

The identity in *The Dirac Origin* §3.2,
$$\eta(D_1)-\eta(D_0)=2\,SF,$$
is not a correct consequence of APS for a path of flat boundary connections.
There is an exact, invertible-endpoint, closed-spectrum counterexample with
$SF=1$ and equal endpoint eta invariants.  The source's own later formula
(§3.3), $SF=\tfrac12(\eta_1-\eta_0)+K$, is the appropriate form: the example
has $K=1$.  Consequently, neither a wall tick nor an arrow of time follows
from the eta formula as written.

Three different objects called `$n$' in the programme must be separated:

| Object | Belongs to | Value |
|---|---|---|
| $SF(\gamma)$ | an oriented path $\gamma$ of self-adjoint operators | integer (with standard hypotheses) |
| $\xi(D)=(\eta(D)+h(D))/2$ | one operator; $h=\dim\ker D$ | generally real (also considered modulo $\mathbb Z$) |
| $\operatorname{Ind}(\mathcal D_W)$ | an elliptic APS problem on $W$ | integer |

Only the first and third are automatically integers.  Replacing $SF$ by
$\xi$, or an index by $\eta$, changes the claim.

## 1. Exact circle calculation

On $\mathbb R/\mathbb Z$, define
$$D_t=\frac{1}{2\pi i}\frac{d}{dx}+t,\qquad
\lambda_j(t)=j+t,\quad j\in\mathbb Z.$$
This is self-adjoint on its usual Sobolev domain and is the scalar Dirac
operator with holonomy phase $2\pi t$.  It is equivalent to $-i\,d/dx+t$ on
$\mathbb R/(2\pi\mathbb Z)$.  For $0<r<1$, spectral periodicity and the
Hurwitz zeta function give
$$
\begin{aligned}
\eta(s;r)
 &=\sum_{j=0}^{\infty}(j+r)^{-s}
   -\sum_{j=1}^{\infty}(j-r)^{-s}\\
 &=\zeta_H(s,r)-\zeta_H(s,1-r),\\
 \eta(0;r)&=(\tfrac12-r)-(\tfrac12-(1-r))=1-2r.
\end{aligned}
$$
At integral $t$, the nonzero spectrum consists of the pairs $\pm1,\pm2,\ldots$,
so $\eta=0$.  The ordinary sum is convergent only for $\operatorname{Re}s>1$;
`$\lim_{s\to0+}$' must therefore mean analytic continuation, not a numerical
limit of bare finite truncations.  The function has cancelling Hurwitz-zeta
poles at $s=1$, which explains the `nan` printed there by the numerical check.

Now take the periodic holonomy path (closed modulo gauge)
$$-\frac14\le t\le\frac34.$$
Both endpoints are invertible.  The equation $j+t=0$ has exactly one solution
on this interval, $(j,t)=(0,0)$, and $\lambda_0(t)=t$ crosses upwards.  Hence
$$SF=+1.$$
The endpoint spectra are
$$\{j-\tfrac14:j\in\mathbb Z\}\quad\text{and}\quad
\{j+\tfrac34:j\in\mathbb Z\},$$
which are identical by $j\mapsto j+1$.  More explicitly, both fractional
holonomies are $r=3/4$, so
$$\eta(D_{-1/4})=\eta(D_{3/4})=-\frac12.$$
Therefore
$$0=\eta(D_{3/4})-\eta(D_{-1/4})\ne2=2\,SF.$$
This does not depend on a convention for endpoint zero modes: both endpoint
kernels are zero.  Reversing the orientation convention for spectral flow only
replaces $+1$ by $-1$ and does not repair the zero left-hand side.

The associated connection on the parameter cylinder is
$$A=2\pi i\,t\,dx,\qquad F_A=2\pi i\,dt\wedge dx.$$
Thus every fixed-$t$ slice is flat while the connection on the cylinder is not.
`Flat boundary connections' does **not** justify setting the bulk/index term
$K$ to zero.  On closing the parameter interval by the large gauge
transformation, this is the winding term that survives when endpoint eta
invariants agree.

The programme's own fuller equation assigns $K=1$ here.  In an independent
standard reference, Auckly's equation (10) for the twisted signature setting
writes spectral flow using **both** a Chern–Simons difference and
$\tfrac12(\rho_1-\rho_0-h_1-h_0)$, not an eta difference alone:
https://arxiv.org/html/math/9712222#S0.Ex10 .  Numerical factors and kernel
conventions are operator-dependent; the essential missing feature is the
separate bulk/Chern–Simons/index term.

There is a valid **local** remnant of the claim.  At one simple upward
crossing, the one-sided circle eta values approach $-1$ and $+1$, so their
jump is $2$.  More generally, an isolated simple crossing changes the low-mode
contribution by $2$ times its sign, with any smooth variation and the bulk term
kept separately.  This local statement cannot be promoted to arbitrary path
endpoints or a full loop.  It also does not describe paired branches
$\pm|\lambda(t)|$: those have no net sign crossing and no ordinary eta jump.

## 2. Eta and reduced eta are not the protected integer

At $t=r=1/4$, the calculation above gives
$$\eta=\frac12,\qquad h=0,\qquad \xi=\frac{\eta+h}{2}=\frac14.$$
Thus the definition $n(D)=(\eta(D)+h(D))/2$ does **not** define a generally
integer-valued function.  An actual APS index is integral because it is an
index, not because reduced eta is integral.  `Index closure' cannot repair
this equivocation.

The genuine existence statement behind `minimal nonzero $|n|=1$' is weaker
but correct: a nonzero integer has magnitude at least one, and the circle
family realizes $|SF|=1$.  It is a statement about the circle holonomy pump,
not evidence that the flat 2-torus has a wall tick.

For the intended symmetric real spectrum of the corrected flat-torus operator,
$$\lambda_{m,n}^{\pm}=\pm2\pi\sqrt{(m+\alpha)^2+(n+\beta)^2},$$
pair cancellation gives $\eta=0$ at every holonomy.  Away from the unique
degeneracy, $h=0$ and $\xi=0$.  At $(\alpha,\beta)=(0,0)$ modulo integers,
the central Pauli block has $h=2$, so $\xi=1$ **at that point**.  Passing
through it to another generic point returns $\xi$ to zero and has ordinary
eta difference zero.  This solitary value is a kernel-dimension correction,
not a persistent spectral-flow unit, not $\Delta\eta=2$, and not a measured
frequency.

## 3. Path dependence and the proposed arrow

There is also a direct problem with the definition
$n(\alpha,\beta):=SF$ along a *wall-avoiding* path from a basepoint:

* Spectral flow belongs to a path, not solely to its endpoint operator.
* If no operator on a continuous path has a zero eigenvalue, there are no
  zero crossings and its spectral flow is zero.  The literal wall-avoiding
  definition therefore makes $n$ identically zero, so it cannot also gain
  $\pm1$ on a crossing.
* To make an endpoint assignment path-independent in a larger model, all
  closed loops based at the basepoint must have zero spectral flow.  The
  circle pump violates exactly that condition.

The claimed topological irreversibility is false as mathematics.  Reversing
a path reverses the sign of every crossing, so
$$SF(\gamma^{-1})=-SF(\gamma).$$
Nothing obstructs this continuous reversed path.  Moreover, a positive circle
holonomy loop starts and ends at the same operator $C$.  The proposed rule
`$C_1\prec C_2$ iff some path has $\Delta n>0$' consequently gives
$C\prec C$, not a strict partial order.  In the flat 2-torus model all such
numbers instead vanish, giving an empty order.  Physical irreversibility is
therefore an additional interpretation requiring a separate dynamical model,
not an APS conclusion.

## 4. Verdicts

| Programme assertion | Verdict | Exact reason |
|---|---|---|
| $\eta$ is a genuine spectral-asymmetry invariant | proved, after analytic continuation | The circle calculation and symmetric-pair cancellation use the standard definition. |
| Flatness gives $\eta_1-\eta_0=2SF$ | **refuted** | Circle pump: $SF=1$, eta difference $0$; $F_{tx}\ne0$ on the cylinder. |
| $n(\alpha,\beta)=SF$ along a wall-avoiding path is a nontrivial endpoint integer | **refuted** | Such a path has $SF=0$; generally $SF$ is path-dependent. |
| $n=\eta(D)-\eta_{\rm bulk}$ is integer | **refuted** | With zero bulk reference, the circle gives $n=1/2$ at $r=1/4$. |
| $n(D)=(\eta+h)/2$ is integer | **refuted** | Circle example gives $\xi=1/4$. |
| Minimal nonzero protected spectral flow has $|SF|=1$ | **proved only for integer SF**, with the circle as realization | It says nothing in favour of the 2-torus wall model. |
| $\xi=1$ at the flat-torus degeneracy demonstrates one tick | **refuted** | It is $h/2=2/2$ at one point; ordinary eta and SF are zero. |
| Index closure makes the preceding eta quantities integers | **refuted** | Index integrality is a different statement. |
| Reversal of nonzero SF is topologically obstructed | **refuted** | Reversal gives $-SF$; positive closed loops violate strict partial order in the pump. |
| A physical irreversible memory/clock follows | **unfalsifiable as stated** | No physical state, observable, or dynamics is specified; mathematically the asserted implication fails. |

## Verification artifacts

* `aps_counterexample.py`: exact rational arithmetic and mpmath Hurwitz-zeta checks.
* `aps_counterexample.out`: complete output, including $SF=1$, equal endpoint
  eta values, $\xi=1/4$, torus $\xi$ values, and reversal.
* `aps_conventions.lean`: standalone Lean proofs of uniqueness of the circle
  zero, its upward sign change, the eta-only counterexample algebra, periodic
  endpoint eta equality, nonintegrality of reduced eta, and the torus
  reduced-eta arithmetic.  The two Hurwitz evaluations used as definitions
  are independently checked by the script.
* `aps_conventions.lean.out`: empty successful `lean aps_conventions.lean`
  output (Lean 4.35.0).  No `sorry`, `admit`, `native_decide`, or new axiom.

Local primary-source locations: `The_Dirac_Origin_v1.md` lines 131–154 state
respectively the symmetric spectrum, the eta-only assertion, the endpoint/path
definition, and the later formula containing $K$.
