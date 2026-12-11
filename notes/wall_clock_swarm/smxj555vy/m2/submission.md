# Wall-clock submission: spectral flow is not the claimed frequency

## Definite answers

**Q1 — No.** Literally, the displayed operator is not self-adjoint for nonzero
real twists, so its real eta and ordinary self-adjoint spectral flow are not
defined.  Even after the conventional self-adjoint repair (equivalently, after
granting the advertised real spectrum), there is no net unit spectral flow.
The zero set is $\mathbb Z^2$ in the covering plane and one codimension-two
point in $(\mathbb R/\mathbb Z)^2$, not a wall.  A zero-avoiding loop has
$SF=0$ and $\eta=0$.

**Q2 — $SF=1$ belongs to the 1D holonomy pump, not this 2D torus.**  On
$\mathbb R/\mathbb Z$, $D_a=-i\,d/dx+2\pi a$ has
$\lambda_n(a)=2\pi(n+a)$.  On one full turn $a=-1/2\to1/2$, only
$\lambda_0=2\pi a$ crosses zero, from negative to positive, so $SF=+1$.
The wall is $a\in\mathbb Z$ on the cover, or the unique codimension-one point
of $\mathbb R/\mathbb Z$.  Reversing gives $SF=-1$.

**Q3 — the protected object is an integer per closed holonomy drive, not a
frequency.**  If a lap has duration $T=L/v$ and advances the holonomy by $q$
full turns, then
$$f_{\rm signed}=q/T=qv/L,$$
or $|q|v/L$ for a positive event rate in a monotone drive.  For $q=1$, the wall
and well formulas are **identically** $v/L$.  At fixed $q,v$, doubling $L$
halves the rate.  P2 therefore refutes size invariance rather than
discriminating wall from well.  The conditional protected line statement is
$F_{\rm line}/f_{\rm rev}=|q|$ for a uniform phase drive and a corresponding
sinusoidal detector; wall counts alone do not guarantee a Fourier line.

**P3 — cases must not be mixed.**
* Original torus: both flows are zero and no line ratio is defined.
* Identical minimal 1D pumps with common $v,L$: $q_3=q_4=1$, hence ratio $1$.
* Generic wall drive: only $|q_4/q_3|$ follows (or $N_4/N_3$ for unsigned event
  rates), and no knot-to-count map is supplied.  Thus no unconditional
  numerical ratio follows.
* The independent postulate $k^{CN/2}$ gives $\sqrt{k}$, hence $\sqrt3$ for
  $k=3$; this is arithmetic for a calibration, not a wall prediction.

## Proofs and the main equivocations

For $r_{mn}=\sqrt{(m+\alpha)^2+(n+\beta)^2}$, $r_{mn}=0$ iff
$(\alpha,\beta)=(-m,-n)\in\mathbb Z^2$.  At that point the central Pauli block
has kernel dimension $h=2$; elsewhere $h=0$.  The printed labels
$\lambda^+_{mn}=2\pi r_{mn}\ge0$ and $\lambda^-_{mn}=-2\pi r_{mn}\le0$ cannot
change sign.  Smooth analytic central branches through the degeneracy may be
written $+ct$ and $-ct$: they cross oppositely and their contributions cancel.
Opposite spectral pairs make the absolutely convergent large-$\Re s$ eta sum
zero before analytic continuation.

Literally, at $(m,n)=(0,0)$ the advertised differential expression has matrix
$$\begin{pmatrix}0&\beta+i\alpha\\i\alpha-\beta&0\end{pmatrix},$$
with eigenvalues $\pm i\sqrt{\alpha^2+\beta^2}$.  One self-adjoint repair that
does produce the stipulated spectrum is
$\sigma_1(-i\partial_x+2\pi\alpha)+\sigma_2(-i\partial_y+2\pi\beta)$.
Neither interpretation rescues a unit torus crossing.

A second, independent APS error is the global identity
$\eta_1-\eta_0=2SF$.  Normalize the circle operator instead as
$D_t=(2\pi i)^{-1}d/dx+t$, so $\lambda_j=j+t$.  For $0<r<1$,
$\eta(r)=\zeta_H(0,r)-\zeta_H(0,1-r)=1-2r$.  On
$-1/4\le t\le3/4$, Lean proves that $(j,t)=(0,0)$ is the unique zero; therefore
$SF=1$.  Yet both endpoints have fractional holonomy $3/4$ and
$\eta=-1/2$.  Their spectra coincide after relabelling, so
$$0=\eta_1-\eta_0\ne2SF.$$
Both endpoints are invertible, so zero-mode endpoint conventions cannot evade
this counterexample.  The Origin's own §3.3 contains the repair
$SF=\tfrac12(\eta_1-\eta_0)+K$, and here $K=1$.  Flatness at fixed parameter
does not make the parameter-cylinder connection flat: for
$A=2\pi i\,t\,dx$, $F_A=2\pi i\,dt\wedge dx$.

The valid local statement is narrower: just to either side of one simple
upward crossing the eta values approach $-1$ and $+1$, giving a local jump of
$2$.  This is not the arbitrary-endpoint/global-loop formula and does not
apply to paired torus branches with zero net crossing.

There are three distinct `$n$' symbols:

1. **$SF(\gamma)$**, an integer belonging to an oriented path;
2. **$\xi(D)=(\eta(D)+h(D))/2$**, a generally real operator invariant;
3. **$\operatorname{Ind}(\mathcal D_W)$**, an APS index when a full elliptic
   problem has been specified.

For the circle at $t=1/4$, $\eta=1/2$, $h=0$, and $\xi=1/4$, so reduced eta is
not an integer.  At the torus degeneracy, $\xi=1$ only because $h=2$; it is a
kernel correction at one point, not one persistent spectral-flow tick.
A literally wall-avoiding path has no zero crossing, hence $SF=0$, so defining
an endpoint `$n$' by such a path makes it identically zero.  Conversely, the
1D pump has loops of nonzero flow, so such an endpoint assignment is not
path-independent there.

The arrow also does not follow: reversal is an admissible continuous family
and changes $SF$ to $-SF$.  In the 1D holonomy quotient, a positive full loop
starts and ends at the same $C$, so the proposed relation would give
$C\prec C$, contradicting a strict partial order.  In the 2D torus model the
relation is instead empty.  Physical irreversible memory remains a separate
undefined hypothesis.

Finally, **frequency** is used for signed SF per second, unsigned mean event
rate, and Fourier-line location.  These are different.  Two events per period
at offsets $0,T/4$ have mean rate $2/T$, yet their Fourier coefficient at
$2/T$ is proportional to $1+e^{-\pi i}=0$.  An observable waveform and event
timing are prerequisites for any `protected line' assertion.  Likewise a
closed spatial ring is not automatically a closed loop in holonomy space.

## Claim-by-claim verdict table

| Claim | Status | Verdict |
|---|---|---|
| The stipulated torus spectrum has zero modes | **proved** | $\mathbb Z^2$ on the cover, one point on the torus, $h=2$. |
| That zero set is a codimension-one wall giving $\Delta SF=\pm1$ | **refuted** | It is codimension two; printed labels touch, analytic crossings cancel. |
| Some zero-avoiding loop of the stated torus family has nonzero SF/eta | **refuted** | Every such loop has $SF=0$, and exact pair cancellation gives $\eta=0$. |
| The literal real-twist differential expression supports these real spectral invariants | **refuted** | It is non-self-adjoint for nonzero twists. |
| The 1D full holonomy turn has $SF=1$ | **proved** | Unique upward crossing, with gauge-periodic endpoint spectrum. |
| Flat boundary connections imply $\eta_1-\eta_0=2SF$ | **refuted** | Exact full-turn example gives $0\ne2$; the bulk term $K=1$. |
| $\eta$ or $(\eta+h)/2$ automatically supplies the integer `$n$' | **refuted** | Circle values $1/2$ and $1/4$; the torus wall value counts $h$, not SF. |
| Nonzero minimal spectral flow has magnitude one | **proved only for integer SF**, realized in 1D | It gives no support to a torus wall or a physical clock. |
| Index closure proves the eta-defined `$n$' is integral/additive | **refuted as an implication** | Index integrality concerns a different object; no full gluing problem is specified. |
| Reversal of nonzero SF is topologically obstructed | **refuted** | Reversal negates SF; a positive holonomy loop violates strict order. |
| Each tick is an irreversible physical memory unit | **unfalsifiable as stated** | No memory observable/criterion is given, and the mathematical pump reverses. |
| P1 null in the ideal static open two-arm model | **proved, model-only** | Static intensity is constant; there is no time-dependent holonomy family or nonzero line. |
| P1 as a universal experimental nonexistence statement, including 14.14 Hz | **open** | No detector, state, drive, sensitivity, noise floor, or experiment is supplied. |
| P2: the minimal transport-driven wall and well rates are distinguishable | **refuted** | Both are $v/L$ for $q=1$. |
| P2: fixed-$v$ transport gives a size-invariant line | **refuted** | $F=|q|v/L$, so $F(2L)=F(L)/2$ in the explicit detector model. |
| Bare crossing rate necessarily gives a Fourier line at that rate | **refuted** | Two-event exact counterexample has zero coefficient at its mean rate $2/T$. |
| P3 wall law gives a definite numerical $f_4/f_3$ | **unfalsifiable as stated** | Counts/windings and observable are unspecified and can be chosen post hoc. |
| P3 with identical minimal pumps and common drive | **proved, conditional** | Ratio $1$; knot crossing number is absent from the operator/drive. |
| P3 CN scaling is derived from Dirac walls | **refuted** | No knot/CN map appears; it is a separate calibration. |
| Nature obeys the CN ratio $\sqrt3$ | **open** | Falsifiable postulate, but no experimental data were supplied. |

## Verification files

Primary APS artifacts (this member):
* `.ultramath/smxj555vy/m2/aps_report.md` — full APS derivation and source reference.
* `.ultramath/smxj555vy/m2/aps_conventions.lean` and `aps_conventions.lean.out` —
  kernel-accepted proofs and empty successful compiler output.
* `.ultramath/smxj555vy/m2/aps_counterexample.py` and
  `aps_counterexample.out` — exact arithmetic and Hurwitz-zeta checks.

Cross-checked specialist artifacts used above:
* Q1: `.ultramath/smxj555vy/m1/q1_report.md`,
  `flat_torus_q1.lean`, `check_q1.py`, `verification.log`.
* Literal operator: `.ultramath/smxj555vy/m4/LiteralDirac.lean`,
  `LiteralDirac.out`, `literal_operator.out`.
* Pump/rates: `.ultramath/smxj555vy/m6/report.md`,
  `WallClock.lean`, `WallClock.lean.out.txt`, `wall_clock_rate.out.txt`.
* Detector/event train: `.ultramath/smxj555vy/m3/wall_clock_report.md`,
  `ClockAlgebra.lean`, `measurement_clock_output.txt`.
* Knot blindness: `.ultramath/smxj555vy/m5/knot_dependence_report.md`,
  `knot_blindness.lean`, `knot_blindness_python.out.txt`.

The APS Lean file was rerun after all edits (exit 0, empty output), the Python
script was rerun (exit 0), and neither uses `sorry`, `admit`, `native_decide`,
or new axioms.  These are model calculations, not an interferometer experiment.
