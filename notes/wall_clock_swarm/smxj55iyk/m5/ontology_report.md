# Peel / periodic table: internal ontology and signature audit (m5)

## Scope and main verdict

This audit asks a preliminary question: **do the supplied sources define one mathematical object, on one common domain, that could re-rank the stated species?** They do not. They use several different integers and several different meanings of “wall” and “ladder”. The electron is also assigned incompatible crossing numbers in the same source.

All file references below are relative to the repository root. The exact checks and their output are in:

- `.ultramath/smxj55iyk/m5/ontology_check.py`
- `.ultramath/smxj55iyk/m5/ontology_check.out`

The Python check exited successfully. Symbolic Hermitian determinants/signs were evaluated with SymPy; the tabulated optical multiplicities were parsed directly from the supplied output, not regenerated from the unavailable local refractive-index database.

## 1. Type ledger: these are not interchangeable signatures

| Name used in the thread | Actual definition in supplied sources | Extra input required beyond $(Z,A,s,m,q,h)$ | Wall/rung behaviour | Fixed element map supplied? |
|---|---|---|---|---|
| Dirac spectral-flow $n$ | `The_Dirac_Origin_v1.md`, lines 119–158: $D_{\alpha,\beta}$ and SF along a wall-avoiding path from a basepoint | Holonomies, a basepoint and an oriented path (and, for an APS construction, geometric boundary data) | Signed zero crossings | **No** |
| Linking number $n$ | Same file, lines 207–221: $n=\operatorname{Lk}(\ell,\gamma)$ in a Spin$^c$ transport formula | A knot $\gamma$ and a loop $\ell$; only $n\bmod 2$ enters the displayed sign | Not a wall-crossing ladder | **No** |
| Levine–Tristram signature | `silent_walls_01.py`: reads `signature_function`, Alexander roots and `jump=right-left` | A knot/Seifert form and a unit-circle phase | Generic simple-root jumps have size $2$; the script specifically counts double-wall jumps $0$ or $\pm4$ | **No** |
| Root ladder | `roots_ladder_01.py`, comments on lines 3–6: rank gluing-equation solutions **within each knot** by $S=\sum\lvert G_j\rvert^2$ and $V=\sum D(z_j)$ | A hyperbolic knot triangulation and a solution set | Continuous real scores $S,V$, not integer $n$ | **No; elements are not its input** |
| Optical-film winding | `colknot_a2_film_winding.py`: winding of reflection for air / fixed $n_f=1.5$ film / substrate | Measured $N(\lambda)$, film index and thickness | Integer interference order; grows approximately one per $247$ nm | **No Dirac or knot map** |
| Peel wall $W(\delta)$ | `FluxCharge/PeelWall.lean` | The boost parameter $\delta$ | Eigenvalue coalescence at $-1$, not the displayed Dirac zero-mode wall | **No** |

Calling these quantities all “the wall-crossing signature $n$” is an equivocation, not a fixed map. In particular, the vacuum-disk paper itself says “VOTKP … kept a vector of traits, Levine–Tristram walls and colour” (HTML lines 123–124), while `The_Dirac_Origin_v1.md` lines 219–227 explicitly asserts that minimal spectral flow, minimal chiral winding and the trefoil linking sign are “all the same object”. No theorem connecting their definitions is given.

### Two self-contained separation facts

1. **Meridian fact.** An oriented meridian of *every* knot has linking number $+1$: it bounds a small disk meeting the knot transversely once, with the orientation chosen by the right-hand convention. Thus the Spin$^c$ sign in lines 219–221 cannot select the trefoil. It is equally $-1$ for the unknot, either trefoil handedness, and every other knot. This independently agrees with m2's host-geometry finding, but here its consequence is a type failure: the displayed linking $n$ cannot serve as a trefoil selector.
2. **Knot-invariant fact.** If the literal $CN=0$ assignment sends H, $e^-$ and $e^+$ to the same knot type (the unknot), then **every integer invariant of knot type alone**, not merely CN, gives all three the same value. A lift requires extra data such as handedness, a flat connection, a path or a representation. Those extra data, not CN replacement alone, do the separation.

## 2. Explicit crossing-number contradiction

`attachments/our-chat-we-are-yjfr/The_Dirac_Origin_v1.md` contains all of the following:

- line 219: “For the right-handed trefoil $3_1$ …”;
- lines 225–227: the electron is the baseline $\lvert n\rvert=1$ persistent-memory knot, explicitly grouping the trefoil sign into that recognition;
- line 244: “assigning crossing number $0$ to hydrogen, the electron, and the positron collapses distinctions …”.

But $CN(3_1)=3$, and the only $CN=0$ knot is the unknot. These statements might describe two different proposed assignments, but no revision map or distinction between them is recorded. Until one is retracted, “use the electron’s knot and compute its signature” has no referent.

There is also a category mismatch: a hydrogen atom is composite, whereas $e^-$ and $e^+$ are elementary particles and are not chemical elements in the periodic table. One may invent a broader “species ladder”, but that is a different claim from ranking the periodic table and needs a common species schema and a composition law.

## 3. Numerical test of the available knot-signature repair

I used the standard regular Levine–Tristram form

$$
H_\omega(V)=(1-\omega)V+(1-\overline\omega)V^T,
$$

with trefoil Seifert matrix $V=\begin{pmatrix}-1&1\\0&-1\end{pmatrix}$. The script verifies $\det(V-tV^T)=t^2-t+1$, whose unit-circle walls are at $\theta=\pi/3,5\pi/3$. It computes

$$
\sigma_{\pi/4}=0,\qquad \sigma_{\pi/2}=\sigma_{-1}=-2,
$$

so the simple wall at $\pi/3$ has jump $-2$. Mirroring $V\mapsto -V$ negates these signatures. Thus this knot signature is not literally the claimed unit Dirac $n$: a factor $1/2$ is needed to make this particular simple-wall jump have unit magnitude. Regular signatures are even because a Seifert matrix has even size $2g$ and, away from walls, the numbers of positive and negative eigenvalues have the same parity.

### Values for H, $e^-$, $e^+$ under every assignment actually discussed

| Assignment and candidate signature | H | $e^-$ | $e^+$ | Does it lift the collapse? |
|---|---:|---:|---:|---|
| Literal $CN=0$ assignment; linking $\operatorname{Lk}(\mu,K)$ | $+1$ | $+1$ | $+1$ | **No** |
| Literal $CN=0$ assignment; ordinary $\sigma_{-1}(K)$ | $0$ | $0$ | $0$ | **No** |
| Keep H and $e^+$ at $CN=0$, but use the separately stipulated right trefoil for $e^-$; $\sigma_{-1}$ | $0$ | $-2$ | $0$ | Only isolates $e^-$; H and $e^+$ still tie, and this retracts $CN(e^-)=0$ |
| **New optional repair:** H = unknot, $e^-$ = right $3_1$, $e^+$ = left $3_1$; $\sigma_{-1}$ | $0$ | $-2$ | $+2$ | Numerically yes, by stipulated mirror handedness |
| Dirac SF from the six physical inputs | undefined | undefined | undefined | No element-to-operator/path map is supplied |

The signs in the trefoil rows use the convention displayed above; reversing the global knot-signature convention exchanges the two signs but changes no verdict.

The third/fourth rows should not be conflated with the original $CN=0$ triple. In particular, the fourth row gives the normalized list $(0,-1,+1)$ after using $\frac12\sigma_{-1}$, but its costs are:

1. retract the $CN=0$ assignments for both leptons;
2. add a positron mirror-trefoil assignment not stated in the cited electron-trefoil passage;
3. choose an unknot representative for the composite H atom;
4. add the normalization $\frac12$;
5. prove separately that this normalized knot signature equals Dirac spectral flow along a specified path;
6. prove compatibility with the asserted connected-sum/atom-composition additivity;
7. identify the trefoil independently, since the meridian sign does not do so.

### Why the mirror repair is only relabelling

The new rule $e^+\mapsto\overline{K(e^-)}$ inserts the desired sign at the level of the assignment. The output sign already follows from the chosen **knot handedness**. If physical handedness $h$ selects the mirror, the ranking merely repackages $h$; if charge conjugation selects it, it repackages $q$; if neither input selects it, the mirror rule is an additional fitted axiom. Nothing in the operator or spectrum predicts that rule. This is a consistent encoding, but not new spectral evidence.

As physics, the ranking is presently **unfalsifiable**: there is no independent observable predicted from the signature. It forbids no experimental outcome; after any outcome one can change the knot or path assignment. A minimally falsifiable extension must freeze the map in advance and predict an independent measurable quantity $O=f(n)$ for objects not used in choosing $f$ or the assignments (for example a spectral frequency or a transport phase, with an error bound). Directly measuring the already stipulated knot handedness would test only the identification, not derive it.

## 4. The supplied optical integer does not supply element rungs

The supplied `colknot_a2.txt` has only 41 material rows. Parsing its printed windings gives:

| Film thickness | Winding multiplicities over the 41 materials |
|---:|---|
| $250$ nm | $0$: Se only; $1$: all other 40 |
| $500$ nm | $0$: Se only; $2$: all other 40 |
| $1000$ nm | $0$: Se only; $4$: all other 40 |

Hydrogen is absent, and electrons and positrons are not possible substrates in this dataset. So the only explicitly computed element-valued integer in the supplied optical code cannot even approximately rank the periodic table: at each printed thickness, 40 of 41 materials tie. Its input includes an experimentally chosen film and thickness rather than the requested six-tuple. This is ordinary thin-film interference (the paper itself calls the physics “Newton’s colour orders”), not the Dirac memory integer.

The paper also says, at HTML line 901, “What is not yet joined … The bowl region is barely reached by the elements.” This is evidence against reading the shared Smith disk as an already established element-to-knot identification.

Likewise, the only supplied `roots_ladder` program ranks different geometric solutions **within one knot**, by continuous $S$ and $V$. It does not rank chemical elements, and “rung inversion” there means a reversal of two continuous scores, not $\Delta n=-1$.

## 5. The chemistry quotation is not an element identification

The vacuum-disk abstract says (HTML lines 72 and 81): “The knots that assemble themselves in chemistry are exactly of this kind [torus knots].” Section 11 gives a counterexample in the same document (HTML line 994): only **five of six** privileged knots are torus knots; $4_1$ is hyperbolic, and the law is “untested beyond these six”.

Therefore the universal abstract statement is refuted by the paper’s own Section 11. The defensible statement is exactly the weaker one: five among a selected six-molecule sample are torus knots, with one hyperbolic exception. These are self-assembling **molecular knots**, not assignments of knots to chemical elements, so even a perfect six-item classification would not define the desired periodic-table map.

## 6. Strongest defensible reconstruction and its price

There are two honest options.

### A. Split the domains (lowest cost)

Rank chemical elements by $Z$ as usual, and treat electron/positron knot models as separate particle conjectures. This removes H/$e^-$/$e^+$ from one purported periodic-table ranking. **Cost:** there is no unified memory ladder of atoms and elementary particles, and peeling no longer explains the periodic table. This is a retreat, but it is coherent.

### B. A unified typed species model

A genuine fixed model must provide, once and for all,

$$
F:(Z,A,s,m,q,h)\longmapsto
   (E,\text{metric},\text{Spin}^c,A,D,p,\gamma),
\qquad n_F:=SF(D\circ\gamma),
$$

where $E$ is a compact admissible region, $p$ a basepoint and $\gamma$ an oriented path. The rule $F$ must be stated for every target object before comparing with the table. Any knot-only replacement must similarly specify $K(Z,A,s,m,q,h)$ and a phase $\omega$, or explain why they are unnecessary.

For composites, one must additionally either prove that physical assembly is the toral gluing for which additivity holds, or introduce an explicit interacting configuration rather than silently treating an atom as a connected sum. A free nonlinear correction under the *same* additive composition operation is not an escape; m1's Lean-checked additivity report settles that algebra.

The three-object normalized-mirror model in §3 is a useful **toy schema**, nothing more. A full repair must still supply a non-fitted rule for all other species, an additivity-compatible hydrogen construction, a Dirac/SF equivalence, and a new physical prediction.

## 7. Claim-by-claim verdicts for this direction

| Claim | Status | Evidence / precise qualification |
|---|---|---|
| The sources define a common wall-crossing signature on $(Z,A,s,m,q,h)$ | **refuted** | Six different objects/domains in §1; no fixed connecting map |
| Re-ranking by any knot-type integer lifts the *literal* $CN=0$ triple collapse | **refuted** | All three have the same unknot type; any invariant of type alone agrees |
| The ordinary Levine–Tristram signature is the claimed unit Dirac $n$ | **refuted** | Exact trefoil simple-wall jump is $-2$; the VOTKP script separately studies $0/\pm4$ double-wall jumps |
| The mirror-trefoil schema gives three different normalized values | **proved** (on the stated new assignments) | Exact calculation gives $(0,-1,+1)$ for $\frac12\sigma_{-1}$ under newly stipulated assignments |
| That schema derives the separation rather than encoding handedness | **unfalsifiable** (as stated) | The mirror map is inserted by hand; no independent observable or fixed general rule |
| The optical-film integer ranks elements | **refuted** | 40/41 tie at each printed thickness; H/$e^-$/$e^+$ are not in its domain |
| The supplied root ladder is a ladder of elements with $\Delta n=-1$ | **refuted** | It ranks gluing-equation solutions within knots by continuous $S,V$ |
| All chemically self-assembling knots in the paper’s own test are torus knots | **refuted** | Its Section 11 explicitly gives hyperbolic $4_1$; five of six, not six of six |
| “Knots in chemistry” identifies knots with chemical elements | **open** (unsupported interpretation) | The source discusses molecular topologies, not an element map |
| A single electron knot assignment is currently fixed | **refuted** | The same source stipulates right $3_1$ ($CN=3$) and lists electron in the $CN=0$ assignment |
| A unified, falsifiable memory-ladder theory can be built | **open** | Requires the typed map, composition and independent prediction in §6; none is presently supplied |

## Standard references used for definitions

- KnotInfo, “Signature Function and Nullity”, for the regular Levine–Tristram convention: <https://knotinfo.math.indiana.edu/descriptions/signature_function.html>. The actual values here were computed independently from the displayed Hermitian matrices.
- Danny Calegari, *Introduction to Knot Theory*, for meridians/linking and standard knot definitions: <https://math.uchicago.edu/~dannyc/notes/knot_theory.pdf>. The meridian non-selection argument above is also a one-sentence direct proof from the small meridian disk.

No theorem about the Dirac operator or Mostow rigidity is assumed in this report; those are covered independently by m6 and m2.
