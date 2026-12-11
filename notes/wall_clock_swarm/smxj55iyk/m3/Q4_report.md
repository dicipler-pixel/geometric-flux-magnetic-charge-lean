# Q4 — peel wall: exact calculation and the rung question

## Verdict

**The peel matrix does not supply the memory-ladder integer.** It has continuous spectral data, a square-root closing gap, divergent branch projectors/condition numbers, and one discrete Jordan defect at $\delta=0$. The precise conclusion is therefore **not** the false statement “every invariant is continuous”: the determinant is the integer constant $1$, and the Jordan/block-rank type jumps at the wall. What is absent is a nonconstant signed $\mathbb Z$-valued signature, a sequence of rungs, or any map from $(Z,A,\mathrm{spin},\mathrm{mass},\mathrm{charge},\mathrm{handedness})$ to such a signature.

There is also no direct identification with the programme's Dirac zero-mode wall: $\det W=1$, so no eigenvalue of $W$ is zero. The peel wall is coalescence at the eigenvalue $-1$, with a nonzero nilpotent $W(0)+I$.

## Evidence and exact conventions

The primary definition is `FluxCharge/PeelWall.lean`, especially `PeelWall.W`, `det_W`, `trace_W`, `discriminant`, `wall_matrix`, `wall_nonzero`, `wall_nilpotent`, `wall_frobNorm`, `projector_sq_limit`, and `kappa_limit`. On this run,

```text
lean ../../../FluxCharge/PeelWall.lean
```

returned exit status 0. Its complete output is saved in `peelwall_lean_audit.txt`; the axiom audit reports only `propext`, `Classical.choice`, and `Quot.sound`. Independent CAS and 100-decimal-digit numerical checks are in `peel_wall_check.py`, with unabridged output in `peel_wall_output.txt`. The script also reconstructs $W$ directly as $B_xB_yB_x^{-1}B_y^{-1}$, rather than assuming the repository's closed-form matrix.

For real boosts, use $-1/2<\delta<1/2$, so that $g^2=1/2+\delta\in(0,1)$ and $1-g^2\ne0$. Write

$$
a(\delta)=1-2g^2-g^4=-\delta^2-3\delta-\frac14,
\qquad (1-g^2)^2=\left(\frac12-\delta\right)^2.
$$

## 1. Trace, determinant, discriminant and eigenvalues

The exact formulas are

$$
\boxed{\operatorname{tr}W(\delta)
 =\frac{2a(\delta)}{(1/2-\delta)^2}
 =-2-\frac{32\delta}{(1-2\delta)^2}},
\qquad
\boxed{\det W(\delta)=1}.
$$

In particular $\operatorname{tr}W(0)=-2$, and $\operatorname{tr}W+2$ has sign $-\operatorname{sgn}\delta$. Since $W$ is $2\times2$ with determinant $1$,

$$
\det(W(\delta)+I)=\operatorname{tr}W(\delta)+2
=-\frac{32\delta}{(1-2\delta)^2}.
$$

Thus $W+I$ is nonsingular for every nonzero $\delta$ in the real-boost interval. At $\delta=0$ it is the nonzero rank-one nilpotent computed below. This gives the exact nonconstant integer invariant

$$
\operatorname{rank}(W(\delta)+I)=
\begin{cases}1,&\delta=0,\\2,&\delta\ne0.\end{cases}
$$

The characteristic discriminant is

$$
\boxed{D(\delta):=(\operatorname{tr}W)^2-4\det W
 =\frac{128\delta(1+2\delta)^2}{(1-2\delta)^4}}.
$$

The repository kernel-checks the trace, $\det W$, and $D$; the independent script obtains zero symbolic residuals for those and for $\det(W+I)$. Direct boost-product versus closed-form matrix errors are at the 100-digit working precision in the output for $\delta=-0.25,-0.01,0,0.01,0.25$.

With $T=\operatorname{tr}W$, the eigenvalues are $(T\pm\sqrt D)/2$, using a complex square root on the negative-discriminant side. Consequently:

* $0<\delta<1/2$: $D>0$, two distinct real reciprocal eigenvalues;
* $-1/2<\delta<0$: $D<0$, two distinct complex-conjugate eigenvalues of modulus $1$;
* $\delta=0$: $D=0$, the eigenvalue $-1$ has algebraic multiplicity $2$ and geometric multiplicity $1$.

The zero of $D$ at the wall is simple: $D(\delta)=128\delta(1+O(\delta))$.

## 2. The wall matrix and what has Frobenius norm $8$

At $\delta=0$, $g^2=1/2$, $a=-1/4$, and the denominator is $1/4$. Thus

$$
\boxed{W(0)=
\begin{pmatrix}
-1+4i & -2\sqrt2(1+i)\\
-2\sqrt2(1-i) & -1-4i
\end{pmatrix}}.
$$

Define $N=W(0)+I$. Then

$$
N=
\begin{pmatrix}
4i & -2\sqrt2(1+i)\\
-2\sqrt2(1-i) & -4i
\end{pmatrix},
\qquad N\ne0,\quad N^2=0,\quad \operatorname{rank}N=1,
$$

and

$$
\boxed{\|N\|_F^2=64,\qquad \|N\|_F=8.}
$$

This proves the single size-two Jordan block at $-1$. **The number $8$ is not the norm of a rank-one spectral projector.** A nonzero nilpotent $N$ is not idempotent ($N^2=0\ne N$), and a defective $2\times2$ matrix has no pair of complementary rank-one $P_+$ and $P_-$ splitting two eigenlines. (The full Riesz projector for the whole singleton spectrum $\{-1\}$ is $I$, but this does not split the two nearby branches and is not the Lean file's `PplusSpectral`.)

The Lean limits are one-sided, on `nhdsWithin 0 (Set.Ioi 0)`. Its totalized formula `spectralProjector A 0` must not be interpreted as a valid branch projector at the wall.

## 3. Exact projector, eigenvector conditioning and gap for $\delta>0$

Let $s=\sqrt D$, $\lambda_\pm=T/2\pm s/2$, and use the actual Lean plus projector

$$
P_+=\frac{W-\lambda_-I}{s}
   =s^{-1}\left(W-\frac{T-s}{2}I\right).
$$

For this rank-one projector put $F=\|P_+\|_F^2$. If $V$ has the two **unit Euclidean right eigenvectors** as columns and $c=|\langle v_+,v_-\rangle|$, then the same conventions as `PeelWall.lean` give

$$
c^2=1-F^{-1},\qquad
\kappa_2(V)=\sqrt{\frac{1+c}{1-c}}=(1+c)\sqrt F.
$$

Direct expansion of the matrix entries gives the exact identities

$$
\boxed{F(\delta)=\frac{1+2\delta}{2\delta}=1+\frac1{2\delta}},
\qquad
\boxed{c(\delta)=(1+2\delta)^{-1/2}},
$$

and hence

$$
\boxed{\kappa_2(V)^2=\frac{1+\delta+\sqrt{1+2\delta}}{\delta}},
\qquad 0<\delta<\frac12.
$$

For readers using “eigenvalue condition number” to mean conditioning of an individual simple eigenvalue, rather than of the whole eigenvector basis, the rank-one spectral projector has equal spectral and Frobenius norms, so $\|P_+\|_2=\sqrt F$ has the same square-root divergence (with the corresponding constant $1/\sqrt2$ below).

The eigenvalue separation, which is the spectral gap in the Lean/paper convention, is

$$
\boxed{|\lambda_+-\lambda_-|=\sqrt{D}
 =8\sqrt{2\delta}\,\frac{1+2\delta}{(1-2\delta)^2}},
\qquad 0<\delta<\frac12.
$$

On $-1/2<\delta<0$ the eigenvalue distance is $\sqrt{-D}$, obtained by replacing $\sqrt{2\delta}$ with $\sqrt{-2\delta}$ in the displayed positive-side formula. In either side's small-parameter regime it is asymptotic to $8\sqrt{2|\delta|}$; at the wall it is exactly zero.

The verified limits are

$$
\boxed{\delta F\to\frac12,\qquad
\sqrt\delta\,\|P_+\|_F\to\frac1{\sqrt2},\qquad
\sqrt\delta\,\kappa_2(V)\to\sqrt2,}
$$

and $\sqrt{D/\delta}\to8\sqrt2$. The repository proves these limits; the script also proves the stronger exact $F,c,\kappa$ identities symbolically and checks them against independently constructed eigenvectors/projectors. At $10^{-2},10^{-4},\ldots,10^{-40}$ the tabulated scaled limits converge to $0.51,0.5001,\ldots$; $0.714142842854,0.707177488329,\ldots$; and $1.42124962404,1.41428426952,\ldots$ respectively. The output includes the expected limits to 15 digits.

Therefore **neither $\|P_+\|_F$ nor $\kappa_2(V)$ has a finite value at the wall**: both diverge like $\delta^{-1/2}$. The finite norm $8$ belongs only to the unnormalised nilpotent $N$.

## 4. Discrete data versus rungs

`PeelDiscrete.lean` was accepted by Lean 4.35.0 (output in `PeelDiscrete-lean.log`, again with only the three standard axioms):

```lean
theorem no_nonconstant_integer_rung_on_peel_interval
    {f : ℝ → ℤ}
    (hf : ContinuousOn f (Set.Ioo (-1 / 2) (1 / 2)))
    {x y : ℝ}
    (hx : x ∈ Set.Ioo (-1 / 2) (1 / 2))
    (hy : y ∈ Set.Ioo (-1 / 2) (1 / 2)) : f x = f y
```

This establishes the connectedness argument directly: **every continuous integer-valued function on the entire real-boost interval is constant.** It does not follow that all algebraic data are continuous. In fact:

| Quantity | Behaviour | Rung content |
|---|---|---|
| $\det W$ | constantly $1$ | integer but no variation or ranking |
| $D$ and eigenvalue distance | vanish continuously, with square-root gap | no integer output |
| $\operatorname{rank}(W+I)$ | drops from $2$ off the wall to $1$ at $\delta=0$ | binary local defect detector |
| Jordan type nearby | $(1,1)$ off the wall, $(2)$ at the wall | discrete wall type, not a sequence of rungs |
| $\|P_+\|_F,\kappa_2(V)$ | diverge as $\delta\to0^+$ | continuous/divergent scalars, not integers |

One can also encode $\operatorname{sgn}D\in\{-1,0,1\}$, but that merely repackages the sign of $\delta$; it is not a signed crossing count.

No spectral-flow sign is defined by these data. There is no oriented path $\delta(t)$, no family of Dirac zero crossings, and no rule assigning signed multiplicities. Moreover $\det W=1$ rules out zero eigenvalues altogether, so a discriminant sign flip at a $-1$ Jordan wall cannot silently be renamed a zero-mode spectral crossing.

### Minimum additional structure needed

A defensible repair must add, independently of the known periodic table:

1. a fixed map from peel parameters (or an element's predeclared data) to a Dirac/operator family;
2. an oriented path and walls of that operator, with a proved rule assigning $\Delta n\in\mathbb Z$ (including sign and multiplicity);
3. either multiple walls/an indexed topological invariant to obtain more than a binary Jordan detector, and a fixed element-to-input map;
4. a proof relating the $-1$ monodromy wall to the relevant zero-mode wall, if that identification is intended.

That extra object could in principle be a spectral-flow/index theorem; it is **not present in the peel calculation itself**. Merely choosing $n$ after inspecting the periodic table would be calibration, not a derivation.

## Claim-by-claim status

| Claim | Status | Evidence |
|---|---|---|
| Trace, determinant, discriminant and $W(0)$ formulas above | **proved** | Repository Lean rechecked on this run; zero CAS residuals |
| $W(0)+I$ is nonzero square-zero, rank one, with $\|W(0)+I\|_F=8$ | **proved** | Lean `wall_*`; independent symbolic rank/norm computation |
| A rank-one plus/minus spectral projector exists at $\delta=0$ | **refuted** | Eigenvalue $-1$: algebraic multiplicity $2$, geometric multiplicity $1$ |
| Exact $F,c,\kappa_2(V)$ formulas and their square-root laws | **proved** | `peel_wall_check.py` / `peel_wall_output.txt`; one-sided limit laws also in Lean |
| Every peel invariant is continuous in $\delta$ | **refuted** | Rank and Jordan type jump at exactly $\delta=0$ |
| The peel construction supplies a nonconstant continuous $\mathbb Z$-valued rung label | **refuted** | Standalone Lean connectedness theorem |
| The peel construction nevertheless supplies the programme's spectral-flow ladder | **refuted** | Only an isolated Jordan defect is constructed; $\det W=1$ excludes zero eigenvalues |
| A spectral-flow ladder can be added by an external fixed Dirac/path/index construction | **open** | Requires the four additional inputs above; not tested or asserted as existing |
