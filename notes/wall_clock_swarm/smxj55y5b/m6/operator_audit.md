# Operator, eta, and spectral-flow audit

## Scope and verdict

This audits the mathematical prerequisites in *The Dirac Origin* §§3.2–3.3. It does not rely on the HTML result tables. The source formula is analyzed literally first, and then under its minimal self-adjoint repair.

The main verdict is definite:

1. **As written, the operator is not self-adjoint for real holonomies and does not have the stated spectrum.** Thus ordinary self-adjoint spectral flow and eta are not defined for the displayed object.
2. **After the minimal repair $\alpha,\beta\mapsto2\pi i\alpha,2\pi i\beta$, the stated symmetric spectrum follows.** But that spectrum gives $\eta=0$, has only one zero locus in holonomy space (not rational walls), and a paired crossing has net spectral flow zero.
3. Consequently, **“one paired crossing gives $\Delta\eta=2$, hence $SF=1$ and persistent $|n|=1$” is refuted for the programme's own flat chiral model.** The claim that must be withdrawn is the literal $SF=1$ / one-wall / one-tick identification, not the $SF=0$ conclusion for this chiral family.
4. A different integer does survive locally: the winding of the chiral off-diagonal symbol around the zero in the two-dimensional holonomy plane. It can equal $1$ while self-adjoint $SF=0$. Renaming this degree “spectral flow” would be false, and neither this degree nor $SF$ supplies an electron identification or a clock rate.

All matrix calculations below are reproduced by exact SymPy arithmetic in `operator_check.py` (output `operator_check.out.txt`). The central non-Hermitian/chiral counterexample and the integrality arithmetic are also accepted by Lean in `operator_check.lean`; `operator_check_lean.out.txt` records exit 0 and dependence only on `propext`, `Classical.choice`, and `Quot.sound`, with no `sorryAx`. The winding calculation is reproduced by `winding_check.py` and `winding_check.out.txt`.

## 1. The displayed operator fails literally

Use the circumference normalization compatible with the source's factor $2\pi$: $x,y\in\mathbb R/\mathbb Z$, with Fourier modes

$$e_{m,n}(x,y)=e^{2\pi i(mx+ny)},\qquad (m,n)\in\mathbb Z^2.$$

Other circumference normalizations merely rescale the calculation and do not fix the adjoint problem. The standard Pauli matrices are Hermitian and satisfy $\sigma_j^2=I$ and $\{\sigma_1,\sigma_2\}=0$. Let

$$D^{\rm lit}_{\alpha,\beta}
 =i\sigma_1(\partial_x+\alpha)+i\sigma_2(\partial_y+\beta),
 \qquad \alpha,\beta\in\mathbb R.$$

On ordinary periodic $L^2$ spinors, $(i\sigma_j\partial)^\dagger=i\sigma_j\partial$, whereas $(i\sigma_j\alpha)^\dagger=-i\sigma_j\alpha$. Hence

$$\boxed{(D^{\rm lit})^\dagger-D^{\rm lit}
 =-2i(\alpha\sigma_1+\beta\sigma_2).}$$

So $D^{\rm lit}$ is not self-adjoint unless $\alpha=\beta=0$.

More explicitly, its Fourier block is

$$H^{\rm lit}_{m,n}
 =i\big[(2\pi im+\alpha)\sigma_1+(2\pi in+\beta)\sigma_2\big],$$

from which

$$H^{\rm lit}-(H^{\rm lit})^\dagger
 =2i(\alpha\sigma_1+\beta\sigma_2),$$

and

$$(H^{\rm lit}_{m,n})^2
 =-\big[(2\pi im+\alpha)^2+(2\pi in+\beta)^2\big]I.$$

This square is generally non-real and is not $4\pi^2[(m+\alpha)^2+(n+\beta)^2]I$.

### Exact counterexample

At $(m,n)=(0,0)$ and $(\alpha,\beta)=(1,0)$,

$$H^{\rm lit}_{0,0}=i\sigma_1=
 \begin{pmatrix}0&i\\i&0\end{pmatrix}.$$

It has eigenvalues $i$ and $-i$, not $2\pi$ and $-2\pi$. Lean proves all of the following without adding axioms:

- `badBlock_not_hermitian`: $(i\sigma_1)^\dagger\ne i\sigma_1$;
- `badBlock_sq`: $(i\sigma_1)^2=-I$;
- `badBlock_has_eigenvalue_i`: $i\sigma_1(1,1)^T=i(1,1)^T$;
- `badBlock_chiral`: $\sigma_3(i\sigma_1)+(i\sigma_1)\sigma_3=0$.

The last point matters: **checking $\{\Gamma,D\}=0$ does not check self-adjointness and cannot by itself validate a real spectrum or a spectral-flow calculation.**

This example also refutes the assertion that the literal operator depends only on the holonomy class. The values $\alpha=1$ and $\alpha=0$ are the same point of $\mathbb R/\mathbb Z$, but their constant Fourier blocks are respectively $i\sigma_1$ and $0$.

## 2. Minimal self-adjoint repair

For a flat $U(1)$ connection with real dimensionless holonomies, the connection coefficients must be imaginary. On the unit torus define instead

$$\boxed{D^{\rm sa}_{\alpha,\beta}
 =i\sigma_1(\partial_x+2\pi i\alpha)
 +i\sigma_2(\partial_y+2\pi i\beta).}$$

Equivalently, retain the literal notation $\partial+\widetilde\alpha$ but set $\widetilde\alpha=2\pi i\alpha$; the symbol $\widetilde\alpha$ is then not a real holonomy.

The repaired Fourier block is

$$H^{\rm sa}_{m,n}
 =-2\pi\big[(m+\alpha)\sigma_1+(n+\beta)\sigma_2\big].$$

Exact arithmetic checks

$$(H^{\rm sa})^\dagger=H^{\rm sa},\qquad
 (H^{\rm sa}_{m,n})^2=4\pi^2r_{m,n}^2I,$$

where

$$r_{m,n}=\sqrt{(m+\alpha)^2+(n+\beta)^2}\ge0.$$

Thus the eigenvalues in that block are exactly $+2\pi r_{m,n}$ and $-2\pi r_{m,n}$. This proves the source's displayed spectrum **for the repaired operator only**. The script's rational example has $r^2=7529/1225$ and exact eigenvalues $\pm2\sqrt{7529}\pi/35$.

Gauge periodicity is also restored. If $U_{\alpha,\beta}=e^{2\pi i(\alpha x+\beta y)}$, then

$$D^{\rm sa}_{\alpha,\beta}=U_{\alpha,\beta}^{-1}D^{\rm sa}_{0,0}U_{\alpha,\beta}.$$

Since $U_{\alpha+1,\beta}=U_{\alpha,\beta}e^{2\pi ix}$ and multiplication by $e^{2\pi ix}$ preserves the periodic domain, $D^{\rm sa}_{\alpha+1,\beta}$ is unitarily equivalent to $D^{\rm sa}_{\alpha,\beta}$. The same argument applies to $\beta$.

Also $\{\sigma_3,D^{\rm sa}\}=0$, so the repair retains the chiral-pairing statement.

## 3. Zero locus, eta, and the alleged wall invariant

### 3.1 There are no rational zero-mode walls in this exact spectrum

For the integer Fourier lattice stated in the source,

$$2\pi r_{m,n}=0
 \iff m+\alpha=0\ \text{and}\ n+\beta=0.$$

Since $m,n\in\mathbb Z$, this forces $\alpha,\beta\in\mathbb Z$. Thus

$$\boxed{\{(\alpha,\beta)\in(\mathbb R/\mathbb Z)^2:\ker D^{\rm sa}_{\alpha,\beta}\ne0\}=\{(0,0)\}.}$$

This is one isolated point, not a collection of rational codimension-one walls. Lean's `zero_mode_requires_integral_holonomies` checks the required integrality step. Exact scans in the SymPy output give examples of rational points with strictly positive gaps:

- $(\alpha,\beta)=(1/2,0)$: $\min r^2=1/4$;
- $(\alpha,\beta)=(1/3,2/3)$: $\min r^2=2/9$;
- $(\alpha,\beta)=(0,0)$: $\min r^2=0$.

At the zero point only the block $m=n=0$ vanishes, so

$$h(\alpha,\beta):=\dim\ker D^{\rm sa}_{\alpha,\beta}
 =\begin{cases}2,&(\alpha,\beta)=(0,0)\pmod{\mathbb Z^2},\\0,&\text{otherwise}.\end{cases}$$

Other spin-structure boundary conditions shift the Fourier lattice and can move this point, but do not turn it into rational walls. A different wall geometry requires a new operator or a new spectrum.

### 3.2 Eta vanishes at every holonomy

For $r_{m,n}\ne0$, the two eigenvalue contributions to the eta sum cancel exactly:

$$\operatorname{sign}(2\pi r)|2\pi r|^{-s}
 +\operatorname{sign}(-2\pi r)|-2\pi r|^{-s}=0.$$

Pairing blocks gives absolute convergence for $\operatorname{Re}s$ sufficiently large, so the eta function is identically zero where it converges and its analytic continuation is zero. At the zero point the zero eigenvalues are omitted from the source's eta sum, so they do not change this result. Therefore

$$\boxed{\eta(D^{\rm sa}_{\alpha,\beta})=0\quad\text{for every }\alpha,\beta.}$$

This has three immediate consequences.

- No choice of a *constant* $\eta_{\rm bulk}$ subtraction can create dependent jumps between nonsingular holonomy classes.
- For endpoints away from zero, the programme's displayed formula $\eta_1-\eta_0=2SF$ gives $0=2SF$, hence $SF=0$.
- The alternative expression $\frac12(\eta+h)$ is $0$ at every nonsingular point and $1$ only at the isolated zero point. It is not a monotone accumulated integer along a path.

This is not an allegation that every conceivable APS formula is wrong. It is a proof that the stated spectrum and the stated use of APS cannot simultaneously yield the advertised nonzero wall-dependent $n$. Kernel corrections, conventions, and a specified bulk index must be stated explicitly; none can turn $\eta_1-\eta_0$ into $2$ at nonsingular endpoints of this symmetric family.

### 3.3 Direct chiral proof that net spectral flow is zero

The zero-flow conclusion can also be obtained without relying on the source's APS normalization. Consider a differentiable self-adjoint family $H_t$ with regular endpoints and a fixed grading $\Gamma=\Gamma^*=\Gamma^{-1}$ satisfying $\Gamma H_t+H_t\Gamma=0$. At a nondegenerate first-order crossing $t_*$, let $K=\ker H_{t_*}$, let $P$ project to $K$, and define the self-adjoint crossing form $B=P\dot H_{t_*}P$. The crossing contribution to spectral flow is the signature of $B$. Chirality preserves $K$, and differentiating the anticommutator gives

$$B\Gamma+\Gamma B=0\quad\text{on }K.$$

Thus $Bu=\lambda u$ implies $B(\Gamma u)=-\lambda(\Gamma u)$. The positive and negative eigenvalues of $B$ pair exactly, so its signature is zero. After a sufficiently small symmetry-preserving interior perturbation that makes crossings nondegenerate while fixing the regular endpoints, every crossing contributes zero; spectral-flow homotopy invariance then gives zero for the original path. Therefore a fixed chiral self-adjoint family has zero net spectral flow. The explicit flat-torus crossing in §4 verifies this argument directly in the model at issue.

This also identifies the precise logical error: **chiral spectral pairing does not turn one pair of opposite signed crossings into one unit of net spectral flow.** A separate chiral index or symbol winding may be nonzero, but that is a different object.

## 4. Exact paired-crossing counterexample

Take the path $\alpha=t$, $\beta=0$, for $|t|<1/2$. Only the $(m,n)=(0,0)$ block crosses zero. That block is

$$H^{\rm sa}(t)=-2\pi t\sigma_1
 =\begin{pmatrix}0&-2\pi t\\-2\pi t&0\end{pmatrix}.$$

The exact eigenvectors and analytic eigenvalue branches are

$$H(t)\begin{pmatrix}1\\-1\end{pmatrix}
 =(+2\pi t)\begin{pmatrix}1\\-1\end{pmatrix},\qquad
 H(t)\begin{pmatrix}1\\1\end{pmatrix}
 =(-2\pi t)\begin{pmatrix}1\\1\end{pmatrix}.$$

At $t=0$, the first branch crosses upward and contributes $+1$ to net spectral flow; the second crosses downward and contributes $-1$. All other Fourier blocks remain nonzero. Hence

$$\boxed{SF=(+1)+(-1)=0.}$$

The quantities that the programme conflates have the following values:

| Quantity | Before crossing | At crossing | After crossing |
|---|---:|---:|---:|
| $\eta$ | $0$ | $0$ | $0$ |
| $h$ | $0$ | $2$ | $0$ |
| $(\eta+h)/2$ | $0$ | $1$ | $0$ |
| cumulative unsigned branch crossings | $0$ | $2$ | $2$ |
| net spectral flow | $0$ | convention at an endpoint degeneracy | $0$ |

For regular endpoints on opposite sides, $\eta_{\rm final}-\eta_{\rm initial}=0$, not $2$. The value $(\eta+h)/2=1$ exists only at the degeneracy and goes back to $0$; it is a kernel spike, not persistent accumulated asymmetry. Counting only one member of the pair, taking an absolute unsigned crossing count, or assigning $+1$ to both branches is not the standard net spectral flow and breaks the claimed eta identity.

This exact counterexample refutes the source sentence “The smallest nonzero spectral flow is a single paired crossing, $\Delta\eta=2$.” A non-chiral one-dimensional example $H(t)=t$ can indeed have $\Delta\eta=2$ and $SF=1$, but it is not the paired chiral model asserted here.

## 5. Strongest local mathematical repair: chiral-symbol degree

There is a legitimate unit integer nearby, but it is not spectral flow. Consider the same two-by-two block on a small positively oriented circle around $(\alpha,\beta)=(0,0)$:

$$H(\theta)=-2\pi(\cos\theta\,\sigma_1+\sin\theta\,\sigma_2)
 =\begin{pmatrix}
 0&-2\pi e^{-i\theta}\\
 -2\pi e^{i\theta}&0
 \end{pmatrix}.$$

Its lower-left chiral symbol is

$$q(\theta)=-2\pi e^{i\theta},$$

which has winding number $+1$ (the sign changes if the orientation or off-diagonal convention changes). Meanwhile,

$$\operatorname{spec}H(\theta)=\{-2\pi,+2\pi\}$$

at every $\theta$, so no eigenvalue crosses zero and self-adjoint spectral flow along this closed loop is $0$.

`winding_check.py` evaluates the phase sum with 4096 samples and checks the spectrum at 64 equally spaced angles. Its output is:

```text
winding of lower-left q = 0.9999999999999999
max eigenvalue deviation from +/-2*pi = 8.882e-16
minimum absolute eigenvalue on loop = 6.2831853071795853
```

Thus a defensible local statement is:

> **Proved (local two-band model).** The isolated zero has chiral-symbol degree of absolute value $1$, while the self-adjoint family has spectral flow $0$.

The degree is the winding of the off-diagonal symbol on an enclosing loop in the two-dimensional parameter plane. This calculation alone does not define an index for the infinite full torus operator; that extension is **open**.

### Cost of the repair

Two different repair strategies must not be mixed:

1. **Preserve literal nonzero self-adjoint spectral flow.** Replace the fixed chiral family by a genuinely non-chiral, self-adjoint family (or change dimensions/framework), specify the path and APS/kernel terms, and recompute everything. The cost is that the verified $\{\Gamma,D\}=0$ premise and the derived $SF=0$ statement no longer apply to the replacement family.
2. **Preserve chirality and the unit integer.** Reinterpret “one” as the local chiral-symbol degree above, not as spectral flow or an eta jump. The cost is abandoning the equations $n=SF$, one crossing $=$ one tick, and the stated APS derivation of persistent memory. An additional theorem relating this degree to knot data and an independent dynamical map to an electron and a frequency would still be required.

Neither repair establishes “electron” or $2mc^2/\hbar$. In particular, $SF=0$ for this boundary family does **not** logically imply that a physical electron clock has zero rate; there is no supplied dimensionful dynamical identification between this dimensionless path count and a frequency. The invalid inference is the unproved clock identification, not a theorem that physical time vanishes.

## 6. Claim-by-claim verdict table

Statuses use the required categories. “Proved” means proved for the explicitly stated scope; it does not imply any broader physical identification.

| Claim | Status | Exact reason / surviving statement |
|---|---|---|
| The literal $D_{\alpha,\beta}$ is self-adjoint for real holonomies | **refuted** | $D^\dagger-D=-2i(\alpha\sigma_1+\beta\sigma_2)$; exact `i*sigma_1` counterexample checked by SymPy and Lean. |
| The literal operator has eigenvalues $\pm2\pi\sqrt{(m+\alpha)^2+(n+\beta)^2}$ | **refuted** | At the constant block with $\alpha=1,\beta=0$, eigenvalues are $\pm i$. |
| $\{\Gamma,D\}=0$ proves self-adjointness or a usable real spectrum | **refuted** | The same non-Hermitian counterexample has zero anticommutator with $\sigma_3$ (Lean). |
| The repaired operator has the stated spectrum and gauge periodicity | **proved** | Exact Hermitian/square calculation and periodic unitary gauge equivalence in §2. |
| The repaired flat family has rational zero-mode walls | **refuted** | Its zero locus for the stated integer Fourier lattice is only $(0,0)\in(\mathbb R/\mathbb Z)^2$. |
| Eta differences can supply nonzero wall jumps in the repaired family | **refuted** | Exact $\pm$ cancellation gives $\eta=0$ at every holonomy. |
| A paired crossing gives $\Delta\eta=2$ and net $SF=1$ | **refuted** | Analytic branches $\pm2\pi t$ give one upward and one downward crossing: $SF=0$, $\Delta\eta=0$. |
| $(\eta+h)/2$ is a persistent accumulated wall invariant here | **refuted** | It is $0\to1\to0$ across the isolated degeneracy, not a retained integer. |
| The chiral model can simultaneously have fixed $\Gamma$, the stated symmetric spectrum, the source's eta formula, and nonzero $SF$ | **refuted** | Those premises force $SF=0$; the direct crossing-form argument and exact path independently confirm it. |
| A local unit integer survives after repair | **proved** | In the stated local two-band scope, the chiral off-diagonal symbol has winding $+1$ on an enclosing circle while self-adjoint $SF=0$. |
| The local winding extends to a global index of the infinite operator | **open** | No regularization/global index theorem is supplied or checked here. |
| The repaired degree or $SF$ identifies the electron or a tick rate | **unfalsifiable** | As currently specified, no map from either integer to an electron observable or dimensionful rate is given; this is an interpretation, not a computation. |
| Literal $SF=1$ can coexist with the audited chiral $SF=0$ result | **refuted** | Withdraw literal $SF=1$ / one-wall / one-tick for this model. A physical zero tick rate does not follow. |

## Reproduction

From `.ultramath/smxj55y5b/m6/`:

```bash
python3 operator_check.py
python3 winding_check.py
lean operator_check.lean
```

The recorded outputs are respectively `operator_check.out.txt`, `winding_check.out.txt`, and `operator_check_lean.out.txt`. Environment versions are in `verification_session.txt`.
