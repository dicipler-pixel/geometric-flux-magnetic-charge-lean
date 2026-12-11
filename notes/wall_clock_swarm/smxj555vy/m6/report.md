# The wall is not, by itself, a clock

## Bottom line

The stated two-torus spectrum supplies **no unit spectral-flow wall**. A genuine
unit crossing exists for the scalar Dirac operator on a circle, but only after
specifying a time-dependent holonomy drive. For physical transport at speed
`v` around a loop of length `L`, the resulting crossing rate is

```
f_wall = q v / L,
```

where `q` is the integer holonomy winding per lap and the drive is monotone.
For the minimal drive `q=1`, this is *identically* the proposed well frequency
`v/L`. Thus P2 does
not discriminate between the two pictures, and its claimed raw-frequency size
invariance is false in this model. The protected quantity is the integer `q`,
or conditionally the normalized rate `f/f_rev`, not the absolute frequency.

No knot-to-`q` map is given. Consequently the wall formula gives only
`f4/f3=q4/q3` for equal `v,L`; it gives no numerical trefoil/figure-eight
prediction.

## Evidence labels and reproducibility

* **[L]** `WallClock.lean`, checked by `lean WallClock.lean` (exit 0).
  Captured output: `WallClock.lean.out.txt` and combined `verification.out`.
  The `#print axioms` output has no `sorryAx`; there is no `sorry`, `admit`,
  `native_decide`, or new axiom.
* **[N]** `wall_clock_rate.py`, run with Python 3 (exit 0). Captured output:
  `wall_clock_rate.out.txt` and combined `verification.out`. These are model
  calculations, not measurements of an interferometer.
* **[S]** Direct inspection of the supplied sources, cited below.
* Q1 is summarized for context. Its exact supporting Lean development and
  numerics are m1's `.ultramath/smxj555vy/m1/flat_torus_q1.lean`,
  `q1_report.md`, and `check_q1.out`; I read the argument and output.

All empirical claims without experimental data are marked **open**, rather
than being presented as numerical refutations of nature.

## 1. Q1: the stipulated two-dimensional spectrum has no wall tick

Grant the real spectrum printed in the question:

```
r_mn(a,b) = sqrt((m+a)^2+(n+b)^2),
lambda^+_mn = +2*pi*r_mn,  lambda^-_mn = -2*pi*r_mn.
```

A radius vanishes iff `m+a=n+b=0`. Hence the zero set in the covering plane is
exactly `Z^2`, and in the holonomy torus `(R/Z)^2` it is the single point
`([0],[0])`, of codimension two. It is not a codimension-one wall, rational or
otherwise.

On any zero-avoiding path no eigenvalue vanishes, so SF is zero. The printed
radial labels satisfy `lambda^+>=0` and `lambda^-<=0`, so they cannot change
sign. At the central degeneracy one may instead choose analytic branches
`+c*t` and `-c*t`; they cross in opposite directions, contributing `+1` and
`-1`, again with net SF zero. The eta summands occur in exact opposite pairs;
for `Re(s)>2` the lattice sum is absolutely convergent and vanishes, so its
analytic continuation is zero. These facts prove **Q1 = no** for the stated
family [m1 Lean, analytic proof, and numerics].

Therefore `Delta n=+/-1` at a transverse two-torus wall, the path-defined
integer `n=SF`, and the claimed minimal `|n|=1` are false **of this model**.
Changing `n` to `(eta+dim ker)/2` would discuss a different quantity at the
kernel point, not recover spectral flow. This conclusion is independent of the
separate literal-self-adjointness issue in the displayed differential
operator.

## 2. Q2: the genuine 1D crossing and its wall

Take `x in R/Z`, `a in R`, and

```
D_a = -i d/dx + 2*pi*a,   psi(x+1)=psi(x).
```

Equivalently, use `D=-i d/dx` on the twisted domain
`psi(x+1)=exp(2*pi*i*a)*psi(x)`. Fourier modes give

```
psi_n(x)=exp(2*pi*i*n*x),   lambda_n(a)=2*pi*(n+a),  n in Z.
```

Zeroes of branch `n` occur exactly at `a=-n` [L: `eig_zero_iff`]. Thus the
wall in the covering parameter line is `Z`; in the holonomy circle `R/Z` it is
one point `[0]`, which *is* codimension one there.

Use the full-turn path `a(t)=-1/2+t`, `0<=t<=1`. The central eigenvalue is

```
lambda_0(a(t))=2*pi*(t-1/2),
```

so it goes from `-pi` through zero at `t=1/2` to `+pi` [L:
`central_branch_crosses`; N: signs `-1,0,+1`]. No other mode crosses in the
open interval. With SF signed positive for an upward crossing, **SF=+1**.
The endpoint operators have the same spectrum after `n -> n+1` [L:
`eig_turn_relabels`; N: mismatch `0.0`] and are unitarily gauge equivalent.

Reversing the path gives SF `-1`; forward then reverse gives `0` [N, including
`q=-2,-1,+1,+2`]. Therefore a crossing is **not an intrinsically irreversible
unit of memory**. Its integer is orientation-sensitive.

The 1D model supports the crossing and full-turn SF statements only. It does
not supply the two-torus rational walls, knot additivity, or knot-derived
frequency. A static circle at fixed `a` has no time-dependent family and no
wall events; a spatial ring is not automatically a closed path in holonomy
space.

## 3. Q3: what sets the rate

### Required dynamics

Introduce a continuous phase lift `Phi(t)=2*pi*(a(t)-a(0))`. For a periodic
operator drive of lap duration `T`, the closure and winding statement is

```
Phi(t+T)-Phi(t)=2*pi*q,   q in Z.
```

Here `q=deg[a:S^1->S^1]`. For a monotone drive, the number of wall events per
lap is `|q|`, and SF per lap is `q`. This winding integer is the correct
protected statement: it is invariant under continuous deformations of the
closed drive (with the usual invertible-endpoint convention for SF). Physical
ring closure alone does not imply this parameter-space closure.

### Transport calculation [L and N]

For physical transport at phase speed `v>0`,

```
T=L/v,     f_rev=1/T=v/L.
```

For a monotone drive with nonnegative winding `q`, the mean crossing rate is

```
f_wall=q/T=q*v/L=q*f_rev.
```

Lean proves this identity, the minimal-drive identity
`f_wall(q=1)=f_rev`, and `f_wall(q,v,cL)=c^{-1}f_wall(q,v,L)`
(`wallRate_eq_mul_rev`, `wallRate_one`, `wallRate_scales_inversely`).
Numerically, doubling `L` at fixed `q,v` halves the rate [N].

Consequences:

1. **Well versus wall:** for the minimal protected unit `q=1`, the two
   calculations are exactly the same, not competing predictions. P2 cannot
   decide between them.
2. **Size dependence:** at fixed `q,v`, the raw rate moves as `1/L`. Holding
   the line fixed would require an extra drive adjustment such as `v` growing
   proportionally to `L`; it does not follow from topology.
3. **Correct protected statement:** `q` ticks (or signed SF units) per lap,
   equivalently phase winding `2*pi*q` per closed drive. For an ideal uniform
   tick generator with a nonzero corresponding signal coefficient, this gives
   the conditional rate lock `f/f_rev=q`. It does not make `f` itself
   size-invariant.
4. If the drive backtracks, unsigned wall-crossing count and signed SF rate
   differ. Calling both `f` is another equivocation.

### Mean event rate is not automatically a Fourier-line frequency [N]

This is a logical counterexample, not an interferometer simulation. Repeat two
ideal events per lap at offsets `0` and `T/4`. The mean event rate is `2/T`,
but the event-train Fourier coefficient at `2/T` is proportional to

```
1 + exp(-2*pi*i*2*(1/4)) = 0.
```

The script finds modulus `0.0` at harmonic 2, while other harmonics are
nonzero. Thus even in a driven model, counting walls does not by itself prove
a protected line at the mean crossing rate; an observable, coupling, event
timing, and signal model are also required.

## 4. P3: the knot-ratio decision

For two monotone drives with the same `v` and `L`, Lean proves

```
f4/f3 = q4/q3,                              q3 != 0
```

(`knot_ratio_is_count_ratio`). Without equal drives, the ratio also contains
`(v4/L4)/(v3/L3)`. The replacement 1D operator has no knot argument, and no
supplied source defines `q(K)` for this Dirac family. Therefore **the
wall-count law as stated has no numerical prediction for `f4/f3`**.

Explicit alternatives prevent a hidden postulate:

* Identical one-turn drives: `q3=q4=1`, hence `f4/f3=1`.
* Extra, unproved assumption `q=CN`: ratio `4/3` [N], not `sqrt(3)`.
* Original two-torus spectrum: no wall clock for either knot, so no such line
  ratio is defined.

The CN postulate `3^(CN/2)` algebraically gives
`3^((4-3)/2)=sqrt(3)=1.7320508075688772` [N]. But the supplied Origin source
itself calls this scaling “a postulate, not a derivation,” and 14.14 Hz “a
calibration point, not an emergent constant”
(`The_Dirac_Origin_v1.md`, lines 45--55). It is not a consequence of wall
counting. `silent_walls_01.py` studies double Alexander roots and
Levine--Tristram signature jumps, while `roots_ladder_02.py` studies hyperbolic
gluing solutions; neither supplies a Dirac wall count `q(K)` or a frequency
[S]. No measurements were supplied, so the physical CN law remains open.

## 5. Strongest defensible reconstruction

A defensible wall-clock statement is:

> For a periodic, continuously deformed family of scalar circle Dirac
> operators whose holonomy loop has degree `q`, the spectral flow per period
> is the homotopy-protected integer `q`. If that period is generated by
> transport at speed `v` around length `L`, any idealized mean tick rate is
> `|q|v/L`; an actual spectral line additionally requires a specified signal
> with a nonzero Fourier coefficient.

This reconstruction is useful precisely because it distinguishes invariant
**count per lap** from noninvariant **frequency**. It does not predict a
universal electron-clock rate, an absolute ring frequency, irreversibility, or
a knot ratio.

The supplied electron-braiding source actually assigns its tick to
Zitterbewegung, `omega_Zit=2mc^2/hbar`
(`electron_braiding_all_v1 (1).html`, line 129), and its spinor-placement
companion says chiral pairing kills SF (`spinor_knot_placement_v1.html`, lines
139--140). Those are different mechanisms and cannot be cited as evidence for
a torus-wall frequency [S].

## 6. Claim-by-claim verdict table

| Claim | Status | Exact verdict/evidence |
|---|---|---|
| Q1: the stated torus has zero-mode walls giving SF `+/-1`. | **refuted** | Zero set is one point mod `Z^2`; zero-avoiding SF is `0`; central analytic crossings cancel [m1 L/N, proof above]. |
| Q1: `eta` is nonzero in this spectrum. | **refuted** | Exact opposite-pair cancellation and analytic continuation give `eta=0` [m1 L/N]. |
| Q2: a full 1D holonomy turn has one genuine crossing and SF `1`. | **proved** | `lambda_n=2*pi(n+a)`; exact zero set, central sign change, endpoint relabelling [L/N]. |
| Each wall tick is intrinsically irreversible. | **refuted** | Reversal gives SF `-1`; forward--reverse gives `0` [N]. |
| A static spatial ring by itself generates a wall rate. | **refuted** | No time-dependent holonomy family exists until a drive is added; this is a model prerequisite, not an empirical claim. |
| P2: wall and well readings give distinguishable minimal rates. | **refuted** | Both equal `v/L` when `q=1` [L/N]. |
| P2: the transport-driven wall line is raw-frequency size-invariant. | **refuted** | `f=q v/L`; scaling `L` by `c` divides `f` by `c` [L/N]. |
| Protected integer winding per closed drive exists in the 1D model. | **proved** | `q=deg(a)` and SF per full turn; monotone examples `q=-2,-1,1,2` [L/N]. |
| A mean wall-crossing rate automatically implies a spectral line at that rate. | **refuted** | Two events per period at `0,T/4`: mean `2/T`, zero harmonic-2 coefficient [N]. |
| P3: the wall law gives a definite numerical `f4/f3`. | **unfalsifiable** | Only `q4/q3` follows; `q3,q4` are unspecified. Add `q=CN` to obtain the testable but unproved ratio `4/3`; identical minimal drives give `1` [L/N]. |
| P3: the CN formula is derived from the Dirac walls. | **refuted** | It is an independent calibration postulate in the source; no knot-to-wall map exists [S]. |
| P3: nature obeys the CN ratio `sqrt(3)`. | **open** | A falsifiable postulate, but no experiment or data were supplied. |
| P1: an open interferometer has no stable protected wall-generated line. | **open** | The wall mechanism supplies no open-path clock, but no detector/signal model or data can settle the broad empirical assertion. |
| Existence of any 14.14 Hz physical resonance. | **open** | 14.14 Hz is explicitly a calibration in the source, not a derived wall prediction [S]. |

The exact symbol doing the central equivocation is **`f`**: it is variously an
unsigned mean crossing rate, a signed spectral-flow rate, a Fourier-line
frequency, and (elsewhere in the sources) an angular Zitterbewegung rate.
The phrase **“closed path”** likewise switches between a spatial orbit and a
closed holonomy drive. Neither identification is automatic.
