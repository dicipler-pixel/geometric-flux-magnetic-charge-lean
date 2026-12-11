# The literal operator is ill-posed; the repaired wall clock still fails

## Outcome

**Q1 has two distinct answers which must not be conflated.** For the operator
exactly as printed, with real holonomies, standard self-adjoint spectral flow
and the real APS eta invariant are **undefined**, because the operator is not
even symmetric away from zero holonomy. Its asserted real spectrum is false,
not merely unproved. After the strongest standard self-adjoint repair (or if
one simply grants the listed spectrum), the answer is a definite **no**: there
are no codimension-one zero-mode walls and no path in that flat two-torus family
with nonzero net spectral flow. Generic eta is exactly zero.

The genuine unit pump is instead the scalar Dirac operator on a circle with a
full U(1) holonomy turn. There one eigenvalue crosses zero once, with SF = +1;
reversing the pump gives SF = -1. The protected object is the integer SF (or
winding) per turn/lap, **not a frequency**. At fixed speed `v` and loop length
`L`, a one-crossing-per-lap clock has `f=v/L`, exactly the well/revolution law,
so P2 does not distinguish the two readings and size-invariance is false.

## 1. Literal operator: an exact counterexample before spectral flow

Use the conventions implicit in the claimed spectrum:
`T^2=(R/Z)^2`, standard Pauli matrices, the complex `L^2` inner product, and
periodic Fourier modes `exp(2*pi*i*(m*x+n*y))`. Put

```
A = alpha + 2*pi*i*m,    B = beta + 2*pi*i*n,
D_mn = i*(A*sigma_1+B*sigma_2)
     = [[0, i*A+B], [i*A-B, 0]].
```

Direct multiplication gives

```
D_mn^2 = -(A^2+B^2)*I.
```

For real `alpha,beta`, the symbol is Hermitian exactly when
`Re A = Re B = 0`, i.e. `alpha=beta=0`. Equivalently, integration by parts gives
on the full operator

```
D^dagger - D = -2*i*(alpha*sigma_1+beta*sigma_2).
```

Thus the constant terms are anti-self-adjoint; changing only the overall sign
of the prefactor `i` does not repair this. Since the operator is not symmetric
on smooth periodic spinors, no domain/extension subtlety can rescue the claim.

The zero Fourier mode is already decisive:

```
D_00 = i*(alpha*sigma_1+beta*sigma_2) = -D_00^dagger,
spec(D_00) = {+i*sqrt(alpha^2+beta^2), -i*sqrt(alpha^2+beta^2)}.
```

The programme instead claims
`{+2*pi*sqrt(alpha^2+beta^2), -2*pi*sqrt(alpha^2+beta^2)}`.
At `(alpha,beta,m,n)=(0.2,0,0,0)`, the numerical script obtains
`{-0.2*i,+0.2*i}` and Hermitian defect `0.4`, versus the claimed real numbers
`+/-1.25663706143592`. Generic nonzero modes have genuinely complex, not merely
imaginary, eigenvalues. The programme's real-valued `sign(lambda)` and its real
eta expression therefore do not apply.

There is also a holonomy-class failure. `D_(0,0)` is self-adjoint but `D_(1,0)`
is not, so they cannot be unitarily equivalent even though `[1]=[0]` in `R/Z`.
Unitary equivalence preserves self-adjointness. In the displayed formula the
constant shift is `1` whereas the Fourier derivative shift is `2*pi`, so integer
mode relabelling cannot identify them.

### Kernel and numerical evidence

`.ultramath/smxj555vy/m4/LiteralDirac.lean` was accepted by Lean 4.35.0. It proves:

* `lit_sq`: the exact square above;
* `lit_hermitian_iff`: Hermitian iff both real parts vanish;
* `literal_zero_mode_not_hermitian`: failure for every nonzero real alpha;
* `corr_hermitian` and `corr_sq`: the repaired block below is Hermitian and has
  the claimed square.

`#print axioms` reports only `propext`, `Classical.choice`, and `Quot.sound` for
all five theorems. There is no `sorry`, `admit`, `native_decide`, new axiom, or
`sorryAx`. Compiler output is in `LiteralDirac.out`.

`.ultramath/smxj555vy/m4/literal_operator.py` carries out the independent
SymPy matrix calculation and numerical comparisons. Captured output is
`literal_operator.out`; the command exited zero with all assertions passed.

## 2. The strongest repair, and why it still has no wall

A self-adjoint operator with exactly the claimed spectrum on `(R/Z)^2` is

```
C_(alpha,beta) = sigma_1*(-i*d_x+2*pi*alpha)
                  + sigma_2*(-i*d_y+2*pi*beta).
```

Equivalently, replace each `i*sigma_j*(d_j+...)` by the covariant expression
`-i*sigma_j*(d_j+2*pi*i*holonomy_j)`. On a Fourier mode,

```
C_mn = 2*pi*((m+alpha)*sigma_1+(n+beta)*sigma_2),
C_mn^2 = 4*pi^2*((m+alpha)^2+(n+beta)^2)*I,
```

so `lambda^+/-_mn = +/-2*pi*r_mn`, where
`r_mn=sqrt((m+alpha)^2+(n+beta)^2)`. This repair also restores mod-one gauge
periodicity. All conclusions below use this repair or, equivalently, the listed
real spectrum; they are not assertions of self-adjoint spectral flow for the
literal ill-posed operator.

For real quantities, `r_mn=0` iff `m+alpha=0` and `n+beta=0`. Hence the zero set
is `Z^2` in the covering plane and the **single point** `([0],[0])` in the
holonomy torus. It has codimension two, not one. At that point only the
`(+,-)` pair from one central Fourier block vanishes, so `h=dim ker C=2`.
Away from it every eigenvalue is nonzero.

Consequently every zero-avoiding path has no zero encounter at all and SF=0.
This includes loops winding around a generator of the holonomy torus: winding
does not create a zero encounter.

The printed radial labels also satisfy `+2*pi*r>=0` and `-2*pi*r<=0`, so those
labels can only touch zero, not change sign. There is a necessary qualification:
smooth analytic relabelling through the central degeneracy is allowed. On a
line `(alpha,beta)=t*(u,v)`, the central block has analytic branches
`+c*t` and `-c*t`, with `c=2*pi*sqrt(u^2+v^2)`. These two branches do cross,
but with opposite signs. Their contributions are `+1` and `-1`, so even a path
through the isolated degeneracy has net SF=0. “No analytic branch crosses” would
be false; “no net unit spectral flow” remains true.

For fixed holonomy, each nonzero magnitude occurs exactly once with each sign.
For `Re(s)>2`, absolute convergence permits pair cancellation in the eta sum,
and analytic continuation then gives `eta=0`. Numerical regularization in the
cross-check is consistent with this but is not the proof.

The later formula `xi=(eta+h)/2` gives `xi=1` at the isolated zero (because
`h=2`) and zero elsewhere. Calling both this kernel-corrected value and SF by
`n` is the exact equivocation. That isolated value is not a crossing tick. If
`n` means SF along a wall-avoiding path, it is identically zero for this family.

The simplified APS formula `eta(final)-eta(initial)=2*SF` is also not a general
flat-connection identity. In the one-dimensional periodic pump below, endpoint
spectra and eta values coincide while SF=1, so the displayed left side is zero
and the right side is two. A full APS/spectral-flow formula needs the additional
integer term `K`; flatness of the boundary connection does not make `K=0` on the
parameter cylinder. In the repaired flat torus both sides happen to be zero,
which supplies no tick.

## 3. Q2: where a real unit crossing lives

On `S^1=R/Z`, take the scalar self-adjoint family

```
D_a = -i*d/dx + 2*pi*a,        lambda_k(a)=2*pi*(k+a),  k in Z.
```

The physical twist is `Phi=2*pi*a`. After one full turn `a -> a+1`, the family
is gauge-periodic and `lambda_k(a+1)=lambda_(k+1)(a)`. On the centered lift
`-1/2 < a < 1/2`, only the `k=0` branch vanishes:

```
lambda_0(-1/2)=-pi,  lambda_0(0)=0,  lambda_0(+1/2)=+pi.
```

Thus the centered full-period path has exactly one upward crossing and SF=+1.
The wall is `a in Z` on the cover, equivalently the single zero-mode point in
the holonomy circle for the corresponding shifted mode; the unit information is
the noncontractible full U(1) turn and signed crossing, not the two-dimensional
flat-torus geometry. Reversing the same path gives SF=-1, and forward followed
by reverse gives zero. Therefore the crossing is not an irreversible memory
unit, and no arrow of time follows from SF alone.

**Model assignment.** The symmetric real spectrum and eta=0 statements belong
to the *repaired* flat torus. A single nonzero signed crossing and SF=1 over a
full holonomy turn belong to the *1D circle pump*. Neither model supplies the
claimed wall-based irreversibility. The literal printed 2D differential
operator supports none of the real-eta/self-adjoint-SF assertions until repaired.

## 4. Q3: count per lap is not frequency

Assume explicitly that a physical lap has duration `T=L/v` and advances the
holonomy through `q` full signed turns. Then `q=SF per lap in Z`, and the mean
signed crossing rate is

```
f_wall = q/T = q*v/L.
```

A positive spectral-line frequency uses `|q|`. If an observable interferometer
phase advances by `2*pi*q` per lap, then

```
I(t)=A+B*cos(2*pi*q*(v/L)*t+phi_0),
```

so its fundamental line is at `|q|*v/L`; other periodic observables can put
weight only at harmonics of the revolution rate `1/T=v/L`. A static closed AB
loop has constant phase and no nonzero-frequency line at all, so closure alone
does not imply a clock.

For `|q|=1`, `f_wall=v/L=f_rev`: the wall and well readings are exactly the same
formula. At fixed `q,v`, changing `L` to `c*L` multiplies the frequency by
`1/c`. Neither reading is size-invariant. Size invariance could be imposed by
choosing `v(L)` proportional to `L` (or holding `T` fixed), but that is additional
dynamics, not topological protection.

The correct protected statement is:

> For a fixed closed holonomy path, SF per turn (equivalently the integer winding
> `q=Delta Phi/(2*pi)` for the monotone pump) is invariant under zero-avoiding
> deformation and orientation-negated on reversal. For periodic transport, any
> phase-derived line is locked to an integer multiple of the *dynamical*
> revolution rate `v/L`; the integer is protected, while the revolution rate is
> not.

Even mean event rate and Fourier-line frequency are not interchangeable. Two
impulses per period at offsets `0,T/4` have mean rate `2/T`, but the exact
Fourier coefficient at `2/T` is `1+exp(-2*pi*i*2/4)=0`; that event train has no
line at its mean event rate. An observable waveform and event timing are extra
assumptions.

### P2 and P3 decisions

* **P2:** a size-invariant line is refuted under the stated fixed-speed transport
  drive; both surviving formulas scale as `1/L`. The experiment cannot
  discriminate wall counts from revolution for one crossing per lap because they
  are algebraically identical. If `q=0`, no phase line is predicted at all.
* **P3:** with common `L,v` and nonzero signed counts,
  `f4/f3=|q4/q3|`. With unsigned event counts `N_j=sum |Delta n_j|`, the mean
  event-rate ratio would instead be `N4/N3`; signed and unsigned counts must not
  be conflated. No knot-to-`q` or knot-to-`N` map is specified, so **there is no
  numerical wall-count prediction for `f4/f3`**. Two identical minimal pumps
  give ratio `1`. An extra unproved postulate `q=CN` would give `4/3`, not
  `sqrt(3)`. At common `L,v` every integer-count ratio is rational, whereas
  `sqrt(3)` is irrational.
* The boundary formula contains only the boundary metric, spin structure and
  holonomies, not crossing number or the knot interior. Trefoil and figure-eight
  complements can be given the same flat boundary data, yielding exactly the
  same spectrum and common-path SF. An intrinsic CN-dependent ratio therefore
  does not follow; a new knot-to-boundary/drive rule would be required.
* For reference only, the stipulated CN calibration `k^(CN/2)` with `k=3`
  gives `3^(4/2)/3^(3/2)=sqrt(3)`. This arithmetic does not derive the rule from
  either Dirac model.

## 5. Claim-by-claim verdicts

“Proved” below means proved within the explicitly stated model. No laboratory
experiment was performed.

| Claim | Status | Exact reason / qualification |
|---|---|---|
| Literal real-holonomy `D` is self-adjoint with the claimed real spectrum. | **refuted** | Kernel-checked Hermitian criterion and square; explicit imaginary-eigenvalue counterexample. Standard eta/SF are undefined before repair. |
| Literal `D` depends only on holonomy class in `(R/Z)^2`. | **refuted** | `D_(0,0)` is self-adjoint and `D_(1,0)` is not, forbidding unitary equivalence. |
| Repaired flat 2-torus has rational codimension-one zero walls. | **refuted** | Zero set is `Z^2` on the cover and one point on the torus. |
| Repaired 2-torus has a path/loop with nonzero net SF. | **refuted** | Zero-avoiding paths have no encounters; central analytic crossings pair with opposite signs. |
| The printed `+/-sqrt` labels themselves change sign. | **refuted** | They have fixed global sign; analytic relabels cross only as a cancelling pair. |
| Generic eta is zero for the repaired/stated symmetric spectrum. | **proved** | Exact opposite-pair cancellation, absolute convergence for `Re(s)>2`, continuation. |
| This 2-torus realizes minimal protected `|n|=1` as path SF. | **refuted** | Path SF is always zero; `(eta+h)/2=1` at the degeneracy is a different kernel-count quantity. |
| `eta(final)-eta(initial)=2*SF` is a general flat-limit identity. | **refuted** | Periodic circle pump: eta difference 0, SF 1; full formula needs `K=1`. |
| A full 1D holonomy turn exhibits one genuine unit SF crossing. | **proved** | Exact affine spectrum and one central sign change; endpoints gauge-equivalent. |
| One crossing is irreversible memory / forbids reversal. | **refuted** | Smooth reverse exists and has opposite SF; forward+reverse has SF 0. |
| Topology protects a size-invariant tick frequency at fixed `v`. | **refuted** | `f=|q|v/L`; only the integer `q` is topological. |
| P2 discriminates wall ticks from the well for one tick/lap. | **refuted** | The formulas coincide: `q=1` gives `f=f_rev=v/L`. |
| Mean crossing rate automatically locates a Fourier line. | **refuted** | Two events at `0,T/4`: mean rate `2/T`, zero Fourier coefficient there. |
| P1 follows as an experimental prediction from the static operator alone. | **unfalsifiable** | No detector observable, time drive, sensitivity or line criterion is specified. A static open or closed phase gives no line, but this does not settle laboratory electron physics. |
| Universal empirical absence of any stable open-path electron line. | **open** | Not tested here; the model supplies no general no-go theorem for all interferometers. |
| The boundary Dirac formula intrinsically distinguishes trefoil from figure-eight. | **refuted** | Identical boundary data give unitarily equivalent operators despite CN 3 versus 4. |
| P3 wall counting presently predicts a definite numerical `f4/f3`. | **unfalsifiable** | Counts are not assigned independently. Conditionally it is `|q4/q3|` (signed) or `N4/N3` (unsigned); arbitrary after-the-fact counts can fit anything rational. |
| CN-scaling `sqrt(3)` follows from the stated Dirac operator. | **refuted** | CN is absent from the operator. It follows only from the separate stipulated `k=3` calibration. |
| Additivity under gluing follows from the displayed boundary spectrum alone. | **unfalsifiable** | No gluing maps, bulk indices, eta corrections, or definition of the glued path invariant are supplied. |
| Closed-system total SF is an integer. | **proved** | True by definition of SF, but tautological and not a frequency or irreversibility prediction. |

The 14.14 Hz value is additionally described as a **calibration point, not an
emergent constant** in the supplied `The_Dirac_Origin_v1.md` (lines 39 and 51),
so it cannot be quoted as a derivation from this operator.

## 6. Reproduction and independently re-run swarm evidence

My primary commands, run from `.ultramath/smxj555vy/m4/`:

```text
lean LiteralDirac.lean                  # exit 0; output LiteralDirac.out
python3 literal_operator.py            # exit 0; output literal_operator.out
```

For the integrated Q1--Q3 table I read and independently re-ran the indicated
swarm artifacts, rather than relying on board summaries. All commands exited
zero; the captured outputs below are in my own member directory:

| Result checked | Source artifact | My captured re-run |
|---|---|---|
| Torus zero set/signs/eta and analytic pair | `../m1/flat_torus_q1.lean`, `../m1/check_q1.py` | `crosscheck_q1_lean.out`, `crosscheck_q1_python.out` |
| APS counterexample and reduced-eta distinction | `../m2/aps_conventions.lean`, `../m2/aps_counterexample.py` | `crosscheck_aps_lean.out`, `crosscheck_aps_python.out` |
| Static/driven detector and event-train Fourier model | `../m3/measurement_clock.py` | `crosscheck_measurement_python.out` |
| Knot independence at equal boundary data | `../m5/knot_blindness.lean`, `../m5/knot_blindness.py` | `crosscheck_knot_lean.out`, `crosscheck_knot_python.out` |
| Circle pump, rate, size scaling and count ratio | `../m6/WallClock.lean`, `../m6/wall_clock_rate.py` | `crosscheck_wallclock_lean.out`, `crosscheck_wallclock_python.out` |

Selected independently reproduced numerical results: the pump has crossing
modes `[0]`, forward SF `1`, reverse SF `-1`; doubling `L` at fixed `q,v` halves
the clock rate; equal-holonomy CN=3/CN=4 spectral arrays differ by exactly zero;
static open and closed detector models both have zero non-DC amplitude. FFT
checks of driven records locate lines at exactly `|q|v/L`.

Primary source excerpts read at
`attachments/our-chat-we-are-yjfr/The_Dirac_Origin_v1.md`, especially lines
121--154. Its self-adjointness/spectrum assertions are the ones refuted in
section 1. The extracted VOTKP scripts are irrelevant to the matrix-level
counterexample: they do not repair its differential-operator definition or
provide a detector/drive model.
