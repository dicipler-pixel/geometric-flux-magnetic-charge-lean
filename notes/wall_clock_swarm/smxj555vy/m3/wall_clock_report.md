# The wall is not, by itself, a clock — measurement and prediction audit

## Outcome

The flat two-torus model supplies **no nonzero spectral-flow tick**.  The genuine
one-turn example is the scalar circle Dirac pump.  Even there, an integer per
cycle is topological, but a physical frequency is not: it depends on the time
drive and on the measured waveform.  Under transport at fixed speed `v` around
length `L`, every nonconstant periodic record has frequencies of the form
`ell*v/L`, not a size-invariant frequency.

Consequently P2's claimed size-invariant transport prediction and its proposed
size-only discrimination are refuted.  P3's “wall-count ratio” is not a numerical
prediction until the counts, drive and detector observable are independently
specified.  The static two-arm model does prove the P1 null, but the universal
experimental statement about every real open interferometer remains open.

No experiment was run here.  These are model calculations, source audit and
numerical/Lean checks, not measurements of an electron spectrum.

## 1. Q1 and Q2 context (checked against the swarm's formal reports)

### Q1 — definite answer: zeros exist, nonzero spectral flow does not

For the asserted spectrum

```
r_mn(a,b) = sqrt((m+a)^2+(n+b)^2),   lambda^+/-_mn = +/-2*pi*r_mn,
```

`r_mn=0` iff `m+a=n+b=0`.  The zero set is the lattice `Z^2` in the covering
plane and the **single point** `([0],[0])` in `(R/Z)^2`, of codimension two,
not a wall.  At that point the two spinor labels with `(m,n)=(-a,-b)` vanish,
so `h=2`; elsewhere `h=0`.

The printed labels satisfy `lambda^+ >= 0` and `lambda^- <= 0`, hence touch
rather than change sign.  More precisely, analytic central-block branches
through the degeneracy are `+c*t` and `-c*t`; they cross in **opposite**
directions, with signed contributions `+1` and `-1` and net spectral flow zero.
Thus neither the radial-label description nor the analytic-label description
rescues a unit tick.  Every loop avoiding the zero point has no zero eigenvalue
at any time, hence `SF=0` without qualification.

The spectrum at each fixed holonomy is exactly opposite-paired.  The eta sum is
absolutely convergent for `Re(s)>2` and cancels pair by pair there; analytic
continuation therefore gives `eta=0`, including at the kernel point because the
definition excludes zero modes.  In the source's later alternative definition
`n=(eta+h)/2`, the value `1` at the isolated point comes from `h=2`; it is a
kernel jump, not a unit of spectral flow.  The two uses of `n` must not be
identified.

These statements are proved in `.ultramath/smxj555vy/m1/flat_torus_q1.lean`
and `.ultramath/smxj555vy/m1/q1_report.md`, with kernel/numerical logs there.
That report also records a separate literal defect: with real `alpha,beta`, the
displayed differential expression has an anti-self-adjoint connection term;
the standard unitary-connection repair or the granted spectrum gives the same
no-flow conclusion.

### Q2 — where `SF=1` actually lives

Use the scalar circle operator

```
D_a = -i d/dx + 2*pi*a,       x in R/Z,
lambda_n(a) = 2*pi*(n+a),     n in Z.
```

On the loop `a=-1/2 -> +1/2`, whose endpoints differ by one full holonomy
turn and are gauge-equivalent, `lambda_0=2*pi*a` runs from negative to positive,
crossing once at `a=0`; all other modes stay on one side of zero.  Thus `SF=+1`.
Reversing the path gives `SF=-1`.  The wall is the codimension-one set `a in Z`
on the cover, equivalently the single zero-holonomy point in the one-dimensional
parameter circle.  This is the correct minimal model for “one crossing, one
signed unit”; it is not the stated two-torus family and has no knot crossing
number in its definition.

The eigenvalue, crossing and relabelling checks are kernel-verified in
`.ultramath/smxj555vy/m6/WallClock.lean`; numerical signs and forward/reverse
flow are in `.ultramath/smxj555vy/m6/wall_clock_rate.out.txt`.

## 2. A spectral line needs a time-dependent observable

The following three quantities are routinely conflated by the symbol `f`:

* `R_ev`: a **mean event rate**, crossings per second;
* `q=sum_j Delta n_j`: signed spectral flow **per lap**, an integer, not Hz;
* `F_line`: a frequency with a nonzero Fourier coefficient in a **specified
  detector record**.

They are not interchangeable.  For a direct detector check, take a standard
ideal two-arm intensity record

```
I(t) = |a + b*exp(i*phi(t))|^2
     = A + B*cos(phi(t)+phi0),
```

where `A=|a|^2+|b|^2`, and real `A,B,phi0` are fixed constants in the simplified
record.  A static DC phase gives `I(t)=A+B*cos(phi0)`, exactly constant in time.
Closed geometry changes the static interference value but does not create a
nonzero-frequency Fourier line.  Nor can a parameter-independent operator
spectrum determine a detector power spectrum: no function of physical time or
coupling to the electron has been supplied.

This static calculation supports P1 in the explicit ideal model.  It does not
prove a universal experimental nonexistence theorem: driven fields, nonstationary
states and detector signals can have ac components, and “protected” plus a noise
floor/search bandwidth must be operationally fixed for a laboratory null.

## 3. The strongest defensible transport replacement

Assume, now explicitly as an additional measurement model:

1. transport advances a physical lap angle linearly, `theta(t)=2*pi*nu*t`, with
   `nu=v/L` laps per second;
2. one lap gives `q` full holonomy turns and the detected phase is `phi=q*theta`;
3. `q` is the signed integer winding (`q=SF` in the minimal pump).

Then

```
I(t) = A + B*cos(2*pi*q*nu*t + phi0),
F_line = |q|*nu = |q|*v/L              (q != 0).
```

The exact positive-frequency line and its amplitude were recovered by FFT for
`q=1,-1,2` and three loop lengths in `measurement_clock_output.txt`.  The core
rate identities are independently kernel-checked in `ClockAlgebra.lean`.

More generally, any nonconstant `T`-periodic detector record can only have lines
at harmonics `ell/T`, `ell` an integer; some coefficients may vanish.  The mean
number of events does not choose the harmonic.  Exact counterexample computed in
my script: impulses at offsets `0,T/4` in each period have mean event rate `2/T`,
but

```
T*c_ell = 1 + exp(-2*pi*i*ell/4),
T*c_1 = 1-i,   T*c_2 = 0,   T*c_3 = 1+i,   T*c_4 = 2.
```

There is a nonzero line at `1/T`, none at the mean event rate `2/T`.  Therefore
the programme's bare definition `f=(wall crossings)/t` is at most a mean event
rate, not yet a prediction of a protected spectral line.

### Correct protected statement

Under the explicit linear-angle/sinusoidal-detector assumptions above, the
protected statement is

```
Delta(phi per lap) = 2*pi*q, q in Z,
F_line/nu = |q| in Z.
```

The integer per lap, not the numerical frequency, is topology-protected.  For a
generic periodic observable, replace `|q|` by the harmonic `ell` of whichever
Fourier coefficient is nonzero; existence of a particular harmonic is not
guaranteed by wall counts.  The identification `q=SF` with a physical electron
phase is itself an added coupling assumption, not a consequence of spectral
flow.

## 4. P2 — the discriminator fails

At fixed `q,v`,

```
F_line(L) = |q|*v/L,   F_line(2*L) = F_line(L)/2.
```

`ClockAlgebra.lean` proves `sfRate_transport`, `sfRate_double_length`, and
`sfRate_one_eq_well`; Python confirms the doubling test numerically.  In the
minimal pump `q=1`, so the “wall” frequency is literally the “well” frequency
`v/L`.  Looking for different `L`-dependence cannot distinguish them.  A harmonic
`q != 1` can distinguish their normalized frequencies, but that is integer-ratio
locking, not size invariance.

Holding `nu` fixed while changing `L` can of course hold the line fixed, but then
`v=nu*L` is being changed.  That is a choice of external drive, not topological
frequency protection.  The corrected experiment should measure `F_line/nu`
while pre-registering whether `v` or `nu` is held fixed.  Its possible protected
signal is an integer ratio; its raw line is expected to scale as `1/L` at fixed
`v`.

The source itself states size invariance in
`notes/Session_Record_Wall_Clock_v1.md:72-82`, then supplies the refuting repair
at lines `139-141`: crossings per second may be ticks/lap times laps/second,
which restores the well's `L`-dependence.

Finally, “topology” has changed meaning: knot isotopy/crossing number, the
homotopy class of a holonomy loop, and openness/closedness of a laboratory path
are distinct.  Only the latter two enter the replacement calculation.

## 5. P3 — no numerical wall-count prediction as stated

Let `q3,q4` be signed phase windings per lap and `N3,N4` unsigned event counts.
At a common lap rate `nu`, the explicit sinusoidal model predicts

```
F4/F3 = |q4/q3|,
```

whereas mean event rates satisfy `R4/R3=N4/N3`.  These need not agree: for
crossings `(-1,+1,+1)`, `q=1` but `N=3`; for `(-1,+1)`, `q=0` but `N=2`.
The second example shows that two events per lap need not imply a phase line at
all.  Signed spectral flow and unsigned wall-crossing count are separate symbols.

Model-specific answers are:

* **Original two-torus:** `q3=q4=0` (and no clock line); the ratio is undefined.
* **Same minimal one-holonomy-turn pump for both loops:** `q3=q4=1`, so the
  conditional line-rate ratio is **1**.  Knot type and crossing number do not
  enter this model.
* **Generic knot-dependent wall model:** no ratio follows until `q3,q4` (or
  `N3,N4` for mean rates), the drive and the waveform are supplied.
* **Extra unproved postulate `q=CN`:** would give `4/3`; it is not derived anywhere
  in the checked sources and must not be substituted silently.

Accordingly, “a ratio set by wall counts instead” is not a falsifiable numerical
P3 prediction.  The session record itself leaves figure-eight wall counts open
at `notes/Session_Record_Wall_Clock_v1.md:120-122`.

The separate calibration arithmetic is exact but not evidence for a physical
law.  `k^(4/2)/k^(3/2)=sqrt(k)`, so the task's base-`3` postulate gives
`sqrt(3)` and, if `f3=14.14 Hz`, `f4=24.4911984 Hz`.  But the complete formula in
`The_Dirac_Origin_v1.md:35-39` contains both `3^(CN/2)` and `9^(CN/2)`.  Applied
consistently to both knots, its ratio is `sqrt(27)=3*sqrt(3)`, giving
`73.4735953 Hz`, not `sqrt(3)`.  The same source labels the scaling and 14.14 Hz
calibrations at lines `45-55`.  SymPy checked these ratios in my output.

The VOTKP scripts do not fill the missing map.  `silent_walls_01.py:1-30` studies
**double unit-circle Alexander roots and Levine–Tristram signature jumps**, with
an explicit `mult==2` filter.  Those signature walls are not Dirac holonomy zero
modes.  `roots_ladder_02.py` studies hyperbolic tetrahedron/gluing solutions and
volume laws.  Neither produces `q3,q4`, `N3,N4`, a time drive or an electron
intensity record.

## 6. “One irreversible tick of memory” is not established

The one-dimensional pump is oriented: forward flow is `+1`, reverse flow is `-1`,
and forward followed by reverse has net zero.  A positive line frequency uses
`|q|` and discards this orientation.  No memory state, irreversibility criterion,
or detector transition is defined in the source model, so “each tick is an
irreversible unit of memory” remains a conjecture, not a derived prediction.
The supplied numerical output explicitly verifies the reverse-flow signs.

## 7. Claim-by-claim verdict table

| Exact claim | Status | Reason/evidence |
|---|---|---|
| Q1: `D_(alpha,beta)` has zero modes. | proved | Zero set `Z^2` on the cover, one point on the holonomy torus; `h=2` there. |
| Q1: it has a codimension-one unit-SF wall or a zero-avoiding loop with nonzero SF. | refuted | Zero set is codimension two; printed labels touch, analytic crossings cancel; `eta=0`, `SF=0`. |
| Q2: scalar `S^1` holonomy pump has one genuine crossing and `SF=1` per full turn. | proved | `lambda_0=2*pi*a`; all other modes avoid zero on the chosen loop; Lean/numerics. |
| `eta(final)-eta(initial)=2*SF` proves a torus tick. | refuted | In the torus family both sides are zero; no tick follows. |
| P1 static ideal two-arm record has no intrinsic ac line, at 14.14 Hz or elsewhere. | proved (model only) | Constant-intensity proof and zero positive FFT amplitudes, open and closed. |
| P1 as a universal statement about every real free open-path interferometer. | open | Requires detector, state, drive, sensitivity and noise-floor specification; no experiment run. |
| 14.14 Hz is an emergent prediction of the stated Dirac operator. | refuted | Source itself calls it a tuned calibration; no such frequency scale or time map is in the model. |
| P2 transport wall law implies a size-invariant frequency at fixed `v`. | refuted | `F=|q|v/L`; Lean and FFT, including doubling `L`. |
| P2 size scaling distinguishes wall from well. | refuted | At `q=1` the formulas are identical; both scale as `1/L`. |
| The replacement protects an integer per lap, not `f` itself. | proved (conditional model) | `q in Z`; line normalized by revolution rate is integer in the sinusoidal model. |
| Bare mean crossing rate necessarily equals a Fourier-line frequency. | refuted | Two-event train has mean rate `2/T` and exactly zero coefficient at `2/T`. |
| Unsigned crossing rate always equals signed spectral-flow rate. | refuted | `N=sum|Delta n|`, `q=sum Delta n`; explicit cancellation examples. |
| P3 base-`3` calibration arithmetic gives `sqrt(3)`. | proved (arithmetic only) | `sqrt(3^(4-3))`; it remains a calibration, not a Dirac prediction. |
| P3 complete Origin two-factor chain gives `sqrt(3)`. | refuted | It gives `sqrt(27)=3*sqrt(3)`. |
| P3 wall/closure law supplies a numerical `f4/f3`. | unfalsifiable as stated | No independent wall counts/windings or observable map; ratios can be chosen after data. |
| P3 in the identical minimal 1D pumps, at common drive. | proved, conditional | Ratio `1`; crossing number is absent from the model. |
| Every wall tick is physically irreversible memory. | unfalsifiable as stated | No memory observable/criterion; the mathematical pump reverses with `SF -> -SF`. |
| Knot crossing number sets torus wall count. | refuted for the stated operator | Knot/CN is not an argument of `D_(alpha,beta)`, whose zero set is the same single point for every knot. |

## 8. Reproducibility of this member's measurement checks

* `measurement_clock.py` — static/dynamic FFT, exact event-train coefficients,
  signed/unsigned examples and CN ratios.
* `measurement_clock_output.txt` — captured successful output ending
  `ALL ASSERTIONS PASSED`.
  Run from this directory: `python3 measurement_clock.py`.
* `ClockAlgebra.lean` — transport rate, inverse-size scaling, unit-winding
  identity, static-record constancy, signed/unsigned examples.  No `sorry`,
  `admit`, `native_decide` or new axioms.
* `ClockAlgebra_output.txt` — successful axiom audit; only standard
  `propext`, `Classical.choice`, `Quot.sound`.  Run: `lean ClockAlgebra.lean`.

All commands above were run and exited zero.  Q1/Q2 supporting files and their
own checks are listed in sections 1 and 2.  Numerical agreement is used only to
illustrate formulas; the zero set, crossing count, intensity transforms and rate
identities have exact proofs stated above.
