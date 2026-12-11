# Q1/Q3: the proposed wall-crossing re-rank is not defined, and the supplied spectrum refutes it

**Scope.** This is the report for direction d2 (fixed map, spectral-flow well-definedness, and the CN-zero separation).  Q2's additivity theorem and Q4's peel matrix calculation belong to other directions.  The final section is the builder-phase strongest repair.

## Verdict table

| Claim under test | Status | Reason and evidence |
|---|---|---|
| The printed $D_{\alpha,\beta}$ is a self-adjoint operator with the displayed real spectrum | **refuted** | For real holonomy, $D^\dagger-D=-2i(\alpha\sigma_1+\beta\sigma_2)$. Lean checks the constant Fourier block is skew-adjoint; `spectral_audit.out` gives imaginary eigenvalues $\pm i\alpha$ at $(\alpha,\beta)=(1/10,0)$, rather than $\pm2\pi/10$. |
| The programme supplies a fixed map $(Z,A,\mathrm{spin},\mathrm{mass},\mathrm{charge},\mathrm{handedness})\mapsto$ an operator or oriented spectral path | **unfalsifiable as a ranking** | No such map occurs in the supplied Dirac source or VOTKP implementation audit. The only Dirac inputs are $(\alpha,\beta)$ and, for spectral flow, a path. Without this map, an observed element ordering can always be accommodated by choosing inputs later; no element observation is forbidden. This is a source audit, not a claim that no future map can ever be invented. |
| Even after the standard self-adjoint repair, $n$ is a nontrivial integer function of the holonomy point with rational zero-mode walls | **refuted** | The displayed spectrum has a zero only at $(\alpha,\beta)=(0,0)\pmod{\mathbb Z^2}$. This is one point, not codimension-one walls. Exact matrix identities are in the Lean file and script. |
| One transverse crossing of this zero locus gives $\Delta n=\pm1$ | **refuted for the supplied family** | On $\alpha=t,\beta=0$, the two analytic eigenbranches in the zero block are $-2\pi t$ and $+2\pi t$. Their signed slopes cancel, so generic-endpoint spectral flow is zero. Both sides have the same $n$. |
| The operator-valued signature lifts the H/$e^-$/$e^+$ collapse, or ranks the periodic table | **refuted** | With $n_h=(\eta+h)/2$, the range is only $\{0,1\}$: $0$ away from the sole zero, $1$ at it. With the earlier $n_\eta=\eta-\eta_{\rm bulk}$, the value is $-\eta_{\rm bulk}$ at every holonomy for a fixed bulk term. Neither gives three distinct values; the first gives at most two rungs for the entire table. |
| Charge/holonomy reversal gives opposite values to $e^-$ and $e^+$ | **refuted** | Reindexing $(m,n)\mapsto(-m,-n)$ shows the spectrum is unchanged by $(\alpha,\beta)\mapsto(-\alpha,-\beta)$. Hence $h,\eta,n_h$ are unchanged. Reversing a *path orientation* can change SF's sign, but that is precisely an extra handedness/path choice, not a point signature. |
| Replacing the trefoil host by a hyperbolic knot would by itself repair this spectral ranking | **refuted** | No knot $\gamma$ occurs in the displayed boundary spectrum. At the same metric, Spin$^c$ data and holonomy, every host gives the same calculation. A host-specific result requires a fixed knot-to-connection/metric/bulk map. The separate Mostow/Seifert-fibre audit is outside this report. |
| A genuine integer spectral-flow ladder exists after repair | **proved for a minimal replacement model** | On $S^1$, $D_t=-i\,d/dx+t$ has eigenvalues $m+t$ and unit flow. With basepoint $t_0=1/2$, its oriented straight-path count is $N(t)=\lfloor t\rfloor$. Descending through an integer gives $\Delta N=-1$. See `circle_repair.py` and output. It is not a repair of the $T^2$ point function and supplies no element map. |

## 1. The operator as printed is not self-adjoint

The source defines
$$
D_{\alpha,\beta}=i\sigma_1(\partial_x+\alpha)+i\sigma_2(\partial_y+\beta),
\qquad (\alpha,\beta)\in(\mathbb R/\mathbb Z)^2.
$$
Integration by parts makes $i\sigma_j\partial_j$ self-adjoint, while multiplication by $i\alpha\sigma_1+i\beta\sigma_2$ is skew-adjoint for real $\alpha,\beta$. Thus
$$
D_{\alpha,\beta}^\dagger-D_{\alpha,\beta}
=-2i(\alpha\sigma_1+\beta\sigma_2).
$$
Already on the constant Fourier mode, the block is
$$
M(\alpha,\beta)=i\alpha\sigma_1+i\beta\sigma_2
=\begin{pmatrix}0&\beta+i\alpha\\-\beta+i\alpha&0\end{pmatrix},
\qquad M^\dagger=-M,
$$
with $M^2=-(\alpha^2+\beta^2)I$. At $\alpha=1/10,\beta=0$, its eigenvalues are $\pm i/10$, not the real $\pm2\pi/10$ asserted by the displayed spectrum.

The standard repair that yields the source's normalization is
$$
D^{\rm rep}_{\alpha,\beta}
=i\sigma_1(\partial_x+2\pi i\alpha)+i\sigma_2(\partial_y+2\pi i\beta).
$$
On $e^{2\pi i(mx+ny)}$, its block is $R(x,y)=-x\sigma_1-y\sigma_2$ with $x=2\pi(m+\alpha)$ and $y=2\pi(n+\beta)$. Lean verifies
$$
R^\dagger=R,\qquad R^2=(x^2+y^2)I.
$$
Consequently the repaired eigenvalues are $\pm\sqrt{x^2+y^2}$, which is the displayed real spectrum up to the chosen $2\pi$ convention. All subsequent negative results **grant this repair**; they do not depend on the typo in the printed operator.

## 2. The exact spectrum destroys the claimed wall structure

Ignore the irrelevant overall $2\pi$ factor. A zero requires, for some integers $m,n$,
$$
m+\alpha=0,\qquad n+\beta=0.
$$
Since $\alpha,\beta$ are real, this says $\alpha=-m$ and $\beta=-n$. In $(\mathbb R/\mathbb Z)^2$, the **only** zero-locus point is $(0,0)$; rational values such as $(1/2,0)$ or $(1/2,1/2)$ have no zero. The zero has codimension two, not one, so the alleged rational walls do not exist for this family.

For the periodic Fourier basis used in the source, exactly one $(m,n)$ block vanishes at $(0,0)$. That block is the $2\times2$ zero matrix, hence $h=\dim\ker D=2$. Elsewhere $h=0$. Every nonzero eigenvalue has its exact negative partner in the same block, so the eta series and its analytic continuation vanish at every point: $\eta=0$.

This forces a dichotomy between the two inequivalent definitions in the source.

1. **Point/APS formula introduced later:** $n_h=(\eta+h)/2$. Then
   $$
   n_h(\alpha,\beta)=
   \begin{cases}
   1,&(\alpha,\beta)=(0,0)\pmod{\mathbb Z^2},\\
   0&\text{otherwise}.
   \end{cases}
   $$
   This is a binary spike, not a signed ladder.
2. **Earlier bulk-subtracted formula:** $n_\eta=\eta-\eta_{\rm bulk}$. For fixed bulk data this equals $-\eta_{\rm bulk}$ at every holonomy. If $\eta_{\rm bulk}$ is instead allowed to vary by element, that element-dependent bulk map is another input that must be fixed before testing.

For any generic endpoints, the source's own flat-limit assertion $\eta_1-\eta_0=2SF$ also gives $SF=0$, because both eta invariants vanish. This calculation is conditional on that asserted formula; no stronger claim about every conceivable bulk gauge path is needed here.

### A direct crossing calculation

Take $\alpha=t,\beta=0$ through the sole zero, with generic endpoints on either side. The $(m,n)=(0,0)$ repaired block is $-2\pi t\sigma_1$. Lean verifies eigenvectors $(1,1)$ and $(1,-1)$ with analytic eigenvalues
$$
\lambda_-(t)=-2\pi t,\qquad \lambda_+(t)=+2\pi t.
$$
Their signed zero-crossing slopes are $-2\pi$ and $+2\pi$, whose sum is zero. Meanwhile $n_h=0$ at both $t=-1/10$ and $t=+1/10$, with the isolated value $n_h=1$ only at $t=0$. This is not a one-rung jump $\Delta n=\pm1$ across a wall.

## 3. Q1: what is missing, and what observation would falsify a candidate

A fixed map must specify, before consulting the periodic table, at least
$$
F:(Z,A,\mathrm{spin},\mathrm{mass},\mathrm{charge},\mathrm{handedness})
\longmapsto
(\text{host, metric, Spin}^c\text{ data, connection, oriented path or lift}).
$$
The supplied Dirac text specifies only a connection family $D_{\alpha,\beta}$; the VOTKP scripts use knot polynomials, measured optical constants and Levine--Tristram signatures, not this map. No assignment of H, $e^-$ or $e^+$ to $\alpha,\beta$ or to a path is given. The source search is documented here as a negative source audit, not dressed up as an impossibility theorem.

Therefore the current proposed **ranking** is unfalsifiable: it forbids no periodic-table ordering because the missing inputs can be selected after seeing that ordering. A ranking that uses the repaired **point formula**, by contrast, is falsifiable and immediately refuted as a full ranking: any assertion of three or more pairwise distinct $n_h$ rungs is impossible because its range has two values.

A future candidate becomes checkable only by publishing $F$ and its path convention first. Its forbidden observation is then explicit: an independently computed or measured wall signature different from the published integer, including equality where the published ranking predicts inequality. Changing $F$, the basepoint, the bulk subtraction or the path after seeing the result is a new candidate, not a successful test of the old one.

## 4. Q3: manifestations of the CN=0 collapse

There are no uniquely determined triple values until $F$ is supplied. The exhaustive possibilities for the supplied point signature are:

| Definition | Signature values available to each of H, $e^-$, $e^+$ | Three-way separation? |
|---|---|---|
| $n_h=(\eta+h)/2$ | $0$ at any generic assigned holonomy, $1$ at $(0,0)$ | No: only $\{0,1\}$ |
| $n_\eta=\eta-\eta_{\rm bulk}$ | the same fixed $-\eta_{\rm bulk}$ at every assigned holonomy | No |
| Path SF | no value without an oriented path from a basepoint | Undefined, not a point invariant |

Moreover, if opposite charge is modelled by $(\alpha,\beta)\mapsto(-\alpha,-\beta)$, the spectrum is invariant: the summand at $(m,n)$ is sent to the summand at $(-m,-n)$, with the $\pm$ labels reversed. Thus $n_h(e^-)=n_h(e^+)$ under that rule. Obtaining opposite signs by reversing an oriented path merely puts handedness in by hand and abandons $n(\alpha,\beta)$ as a point function.

Finally, the boundary formula contains no knot variable. A different host, hyperbolic or Seifert-fibred, does not alter it unless a new rule changes the connection, metric, spin structure, boundary truncation or bulk term. Therefore the separate host-geometry repair cannot rescue the re-rank on its own.

## 5. Builder phase: the smallest genuine ladder and its cost

The standard circle example has
$$
D_t=-i\frac{d}{dx}+t,\qquad \lambda_m(t)=m+t,\quad m\in\mathbb Z.
$$
Each analytic branch has slope $+1$, so travelling upward through an integer moves one mode across zero. Choose basepoint $t_0=1/2$ and count signed integers between it and a generic $t\in\mathbb R$. The script checks by an independent enumeration that
$$
N(t)=\lfloor t\rfloor.
$$
Thus decreasing $t$ through an integer gives exactly one downward rung, $\Delta N=-1$. In centred coordinates $u=t-1/2$,
$$
N(u)=\left\lfloor u+\frac12\right\rfloor,\qquad N(-u)=-N(u)
$$
away from walls. Opposite assignments $u\mapsto-u$ could encode opposite signatures, but those assignments would be extra charge/handedness input, not a prediction of the periodic table. On $0<t<1$, the script also computes $\eta(t)=\zeta(0,t)-\zeta(0,1-t)=1-2t$, showing the essential contrast with the identically zero eta invariant of the symmetric $T^2$ spectrum.

The cost is exact:

* this model uses $S^1$, not the claimed $T^2$ boundary family;
* $D_{t+1}=e^{-ix}D_te^{ix}$ is gauge equivalent to $D_t$, while $N(t+1)=N(t)+1$, so $N$ lives on a universal-cover lift/oriented path history, not on $\mathbb R/\mathbb Z$;
* a replacement $T^2$ family with nonzero flow would still need a basepoint/orientation convention and a proof of its crossing multiplicities;
* a fixed element-to-parameter map remains an additional axiom and must make a priori, forbidden predictions;
* retaining additive direct-sum/gluing signatures does not evade the separate Q2 additivity obstruction.

The standard source for the circle example is Vafa--Witten, *Eigenvalues of the Dirac Operator*, section 3, [MPIM scan](https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/BFb0084581/chapter12.pdf), inspected during this audit. The formulas used above were independently recomputed rather than inferred from the snippet.

## Evidence files and commands

All paths below are relative to the repository root.

* `.ultramath/smxj55iyk/m6/TorusDiracAudit.lean` — finite-block matrix identities and both analytic crossing branches.
* `.ultramath/smxj55iyk/m6/TorusDiracAudit.out` — `lean TorusDiracAudit.lean`, exit code 0, warnings only; no `sorry`, `admit`, `native_decide` or new axioms.
* `.ultramath/smxj55iyk/m6/spectral_audit.py` and `.ultramath/smxj55iyk/m6/spectral_audit.out` — exact SymPy adjoint, square, zero-locus, crossing and range checks, plus the numeric $1/10$ example.
* `.ultramath/smxj55iyk/m6/circle_repair.py` and `.ultramath/smxj55iyk/m6/circle_repair.out` — independently enumerated floor/signed-crossing formula, antisymmetry and eta calculation.

The matrix proofs cover all Fourier blocks; the infinite-dimensional functional-analytic formalization of spectral flow was **not** done in Lean. The crossing and binary-range conclusions follow directly from the displayed exact spectrum and kernel dimensions, which were checked symbolically and, for the blocks, kernel-checked. No alternative unprovided operator family is claimed to have been ruled out.
