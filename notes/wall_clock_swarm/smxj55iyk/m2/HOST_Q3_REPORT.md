# Q3 host geometry: the trefoil, Mostow rigidity, and the cost of repair

**Scope.** This report settles the host-geometric part of Q3. It does not duplicate the fixed-map, additivity, or PeelWall calculations assigned elsewhere. Verdicts below use `proved` for a mathematical deduction from stated standard theorems, with explicit evidence and no claim of Lean formalization; `refuted` for a false assertion or invalid derivation; `open` for a missing mathematical construction; and `unfalsifiable` for a physical identification with no supplied observable test.

## Bottom line

The right trefoil is $T(2,3)$. Its exterior is Seifert-fibred, not a complete finite-volume hyperbolic knot complement. **Mostow–Prasad rigidity therefore cannot be applied to it.**

This does **not** contradict the source when read literally: `The_Dirac_Origin_v1.md`, line 117, says only “for hyperbolic knots the interior is rigid by Mostow.” What fails is any use of that hyperbolic rigidity (or of hyperbolic volume) to derive `electron = right trefoil`. Under a stronger version in which hyperbolic rigidity is a necessary admissibility condition, the assignment is refuted. Under the actual conditional wording, the assignment survives only as the source itself labels it at line 227: a **recognition**, not a proved identification.

The strongest repair is a **two-sector host theory**: hyperbolic exteriors retain Mostow rigidity and hyperbolic volume; torus-knot exteriors use Seifert/geometrization theory and Gordon–Luecke topological complement rigidity. Keeping the electron as the trefoil then requires an independent selection axiom. A clean mathematical axiom is “the oriented electron host is the right-handed genus-one nontrivial torus knot”; the arithmetic behind its uniqueness is Lean-checked here. This axiom is post hoc, is not derived from spectral flow, and supplies no periodic-table ranking. The Seifert sector also loses the hyperbolic-volume-to-length argument.

## 1. Exact source audit

The repository root below is `/workspace/nucleus/work/projects/p-c25b599fca144d46ba82bfb20ca31d62/repo`.

| Source | Exact content and consequence |
|---|---|
| `attachments/our-chat-we-are-yjfr/The_Dirac_Origin_v1.md`, lines 111–117 | The compact-object definition and torus-boundary assertion precede a **conditional** hyperbolic-rigidity statement. The source does not explicitly assert that every knot complement is hyperbolic. |
| Same file, lines 149–154 | Here $n$ is the spectral-flow/APS integer. |
| Same file, lines 172–176 | The volume-to-length step explicitly says “On Mostow-rigid hyperbolic complements.” It cannot be used for the trefoil without a new scale. |
| Same file, lines 207–223 | Here $n$ instead means $\operatorname{Lk}(\ell,\gamma)$. A meridian is used to obtain $n=1$ and a sign. |
| Same file, lines 225–227 | The spectral $|n|=1$, chiral loop, fermion class and trefoil sign are called “all the same object,” but the status is **[recognition]**. No identification theorem is supplied. |
| `attachments/our-chat-we-are-yjfr/votkp_vacuum_disk_v1 (3).html`, lines 54–55, 75–83 | Ideal-tetrahedron volume is stated for **hyperbolic** complements; torus knots are treated separately as pure-direction roots with zero decay. |
| Same HTML, lines 949–998 | The molecular-knot discussion explicitly lists torus knots as non-hyperbolic and calls $4_1$ the hyperbolic exception. The strongest two-sector repair is therefore compatible with this later source, but not with transferring hyperbolic conclusions to the torus sector. |

There is also a notation collision that a repair must remove: write $n_{\mathrm{SF}}$ for spectral flow and $\operatorname{Lk}$ for linking number. Calling both $n$ does not prove them equal.

## 2. Compact exterior versus cusped complement

The APS and hyperbolic statements use different incarnations of the same knot host. For a tame knot $K\subset S^3$, define

$$E(K)=S^3\setminus\operatorname{int}N(K),\qquad \partial E(K)\cong T^2.$$

This compact exterior is the object appropriate to a boundary APS treatment. By contrast, the literal $S^3\setminus K$ in the source is open and has no boundary torus; it is $\operatorname{int}E(K)$, the cusped complement appropriate to a complete finite-volume hyperbolic structure when $K$ is hyperbolic.

**Required repair.** State $E(K)$, not just $S^3\setminus K$, in the admissibility definition; relate its interior to the cusped hyperbolic manifold in the hyperbolic sector; and specify the boundary/horotorus truncation, flat metric, Spin$^c$ structure, connection and gluing conventions used for the Dirac family. None of those analytic data follows merely from the knot type. This convention defect is independent of the trefoil issue.

## 3. The trefoil is not hyperbolic

### 3.1 Geometric classification (standard published theorem)

Thurston’s knot classification, stated as Theorem 1.1 in Jessica Purcell’s *Hyperbolic Knot Theory*, Chapter 1, says that Seifert-fibred knot complements are precisely torus-knot complements, toroidal knot complements are satellite-knot complements, and all other knots are hyperbolic. Since $3_1=T(2,3)$ is a torus knot, its complement is Seifert-fibred and is not in the hyperbolic class. Mostow–Prasad’s hypotheses (complete hyperbolic, finite volume) do not hold.

Checked exact source text is saved in `work/purcell-hyp-knot-theory.txt` (downloaded from Purcell’s public PDF), especially Chapter 1, Theorem 1.1 and Chapter 6, Theorems 6.1–6.2. The classification is not Lean-formalized here. No claim about an essential **torus** is needed: that is the satellite case, not the trefoil case.

### 3.2 Independent algebraic obstruction

There is also a short group-theoretic witness. The trefoil group has the standard presentation

$$\Gamma=\langle a,b\mid a^2=b^3\rangle.$$

Put $z=a^2=b^3$. Then $z$ commutes with both generators; the two required equations are kernel-checked as `square_central_on_generators` in `work/HostAlgebra.lean`. Moreover $z\ne1$: the presentation gives a well-defined abelianization homomorphism

$$\phi:\Gamma\to\mathbb Z,\qquad a\mapsto3,\quad b\mapsto2,$$

because $2\cdot3=3\cdot2$, and $\phi(z)=6\ne0$.

A non-elementary finite-volume hyperbolic $3$-manifold group has trivial center. Indeed, a nontrivial central isometry would make every other group element preserve its fixed-point set, forcing the group to be elementary. A hyperbolic knot-exterior group is non-elementary. Hence $\Gamma$ cannot be such a group. This independently rules out the complete finite-volume hyperbolic structure relevant to Mostow rigidity. The presentation, abelianization and hyperbolic-group facts are standard topology/group theory; only the displayed commutation calculation is Lean-checked, not the whole topological argument. `work/host_invariants.py` and `.out` check the abelianization arithmetic exactly.

## 4. The meridian sign does not select the trefoil

For **every** oriented knot $K\subset S^3$, an oriented meridian $\mu$ bounds a disk meeting $K$ once and has $\operatorname{Lk}(\mu,K)=1$; reversing an orientation gives $-1$. This includes the unknot and every hyperbolic knot. Thus the premise used at lines 217–223 is not special to $3_1$.

Consequently:

1. the computed phase sign can at most be a universal meridian/Spin$^c$ property under the additional framing conventions, not evidence that uniquely selects the trefoil;
2. meridional $\operatorname{Lk}=1$ does not prove $n_{\mathrm{SF}}=1$;
3. the source’s equality of “minimal protected asymmetry,” “trefoil sign,” and “electron” remains an interpretation until an operator/path and an identification theorem are supplied.

This obstruction remains even after the hyperbolicity repair.

## 5. Repairs and their exact costs

| Repair | What it saves | What it costs / what remains open |
|---|---|---|
| **R1: hyperbolic-only admissible hosts** | Mostow–Prasad rigidity, canonical finite hyperbolic volume, ideal-tetrahedron methods. | The trefoil is excluded, so `electron = 3_1` must be abandoned. No replacement electron is derived. The torus-knot chemistry thread is also outside this axiom. |
| **R2 (strongest): two sectors** | Keeps hyperbolic rigidity where valid and the trefoil as a legitimate compact torus-boundary host. Thurston supplies the geometric classification; Gordon–Luecke supplies topological knot-complement rigidity for all tame knots. A Seifert/torus sector can use discrete parameters $(p,q)$. | Gordon–Luecke is **not** metric rigidity, minimality, or an electron-selection theorem. There is no canonical positive Mostow hyperbolic volume for the trefoil (not “hyperbolic volume zero”; the invariant is inapplicable). Thus the volume-to-length/$\Sigma$ argument cannot be transferred. A separate trefoil-selection axiom and separate Dirac/$n_{\mathrm{SF}}$ construction are still needed. |
| **R3: trefoil as an extra braid/boundary label on a hyperbolic host** | Can retain the trefoil braid word and a hyperbolic interior without conflating them. | The electron is no longer simply the minimal knot-complement host. New independent label data and a theorem connecting that label to the Dirac family and $n_{\mathrm{SF}}$ are required. No such theorem is present, so this is open. |

For R2, the relevant Gordon–Luecke statement is that homeomorphic knot complements determine the Knot up to mirror equivalence; orientation-preserving complement equivalence gives the corresponding oriented/isotopic refinement. Citation: C. McA. Gordon and J. Luecke, *Knots are determined by their complements*, JAMS 2 (1989), 371–415, DOI `10.1090/S0894-0347-1989-0965210-7`. The AMS page refused automated access with a human check, so it was not retried; the exact theorem was checked against Purcell’s discussion and the bibliographic/search record. This replacement proves topological completeness of the complement, not Mostow metric uniqueness.

### Minimal-genus selection inside the torus sector

If a concrete R2 selection axiom is wanted, a mathematically clean one is available. For coprime $p,q\ge2$,

$$g(T(p,q))=\frac{(p-1)(q-1)}2.$$

Therefore $g=1$ forces $(p-1)(q-1)=2$, hence $\{p,q\}=\{2,3\}$. Lean theorem `genus_one_torus_parameters` in `work/HostAlgebra.lean` proves this natural-number arithmetic without `sorry`, `admit`, `native_decide`, or new axioms. `work/HostAlgebra.out` records exit-acceptable output and `#print axioms`: only the standard `propext`, `Classical.choice`, and `Quot.sound` dependencies for that theorem (and `propext` for the group lemma).

`work/host_invariants.py` additionally checks exactly

$$\Delta_{T(2,3)}(t)=t^2-t+1,\qquad
\Delta_{T(2,5)}(t)=t^4-t^3+t^2-t+1,$$

using the programme’s own torus-Alexander formula, and enumerates the finite range $2\le p<q\le100$, finding only $(2,3)$ at genus one. The general implication is the Lean theorem, not the finite enumeration.

**Cost of this rule.** Minimal genus in the torus sector is an added choice made while repairing a known assignment. It selects right versus left $T(2,3)$ only after handedness/orientation is separately supplied. It does not follow from $n_{\mathrm{SF}}$, does not compute H/e-/e+ signatures, and does not lift the CN $=0$ collapse. Its model-level forbidden observations are an electron host that is hyperbolic, satellite, or a torus knot other than the chosen handed $T(2,3)$; that makes the **axiom** explicit, but does not turn the physical identification into an independently derived prediction.

## 6. Strongest defensible statement

> Let $E(K)$ be the compact knot exterior. Hyperbolic knot interiors form one admissible sector, where Mostow–Prasad gives uniqueness of the complete finite-volume hyperbolic structure. Torus knots form a Seifert-fibred sector. Gordon–Luecke, not Mostow, supplies topological knot-complement rigidity in the latter sector. If desired, postulate the electron’s oriented host to be right-handed $T(2,3)$, equivalently the genus-one nontrivial torus knot with chosen handedness. This is an independent interpretive axiom. It neither derives $n_{\mathrm{SF}}=1$ nor supplies an element-to-holonomy map.

Do **not** say that Mostow selects the trefoil, that meridian linking number is spectral flow, or that the trefoil’s sign is unique among knots. Do not import the Seifert sector into the hyperbolic-volume length argument.

## 7. Claim-by-claim verdict table

| Claim | Verdict | Evidence / precise limitation |
|---|---|---|
| The right-trefoil complement is hyperbolic. | **refuted** | Thurston/Purcell classification; independent nontrivial-center obstruction in §3. |
| Mostow–Prasad can justify metric rigidity or hyperbolic volume for the trefoil. | **refuted** | Its complete finite-volume hyperbolic hypothesis fails. |
| Non-hyperbolicity of $3_1$ contradicts the source’s literal conditional sentence “for hyperbolic knots … Mostow.” | **refuted** | The conditional sentence is valid; extending it to $3_1$ is the invalid step. |
| `electron = 3_1` is derived by the current minimal-substrate/Mostow argument. | **refuted** | The needed premise is absent. This invalidates the derivation, not necessarily every future independent model containing that assignment. |
| The physical identification `electron = right trefoil` is already established by the remaining text. | **unfalsifiable** as stated | No fixed element-to-operator observable or experiment distinguishes it; the source itself says **[recognition]**. |
| The meridian Spin$^c$ sign identifies the trefoil. | **refuted** | $\operatorname{Lk}(\mu,K)=\pm1$ is universal for knot meridians. |
| The text proves $n_{\mathrm{SF}}=\operatorname{Lk}$. | **open** | No identification theorem or shared operator/path construction is supplied. |
| Gordon–Luecke restores the same metric rigidity and hyperbolic-volume scale for the trefoil. | **refuted** | It is topological complement rigidity, not Mostow rigidity. |
| Up to parameter order and mirror handedness, $T(2,3)$ is the unique nontrivial torus knot of Seifert genus one. | **proved** | Standard genus formula plus Lean-checked arithmetic; exact polynomial/script corroboration. |
| The two-sector/minimal-genus repair derives a wall-crossing signature for H, e-, and e+. | **open** | It defines no such spectral family or values, hence no ranking and no CN-collapse repair. |
| APS boundary data and hyperbolic cusp data may be identified without further choices. | **open** | One must first distinguish $E(K)$ from $S^3\setminus K$ and specify the analytic data in §2. |

## Verification artifacts

- `work/HostAlgebra.lean` — two small kernel-checked lemmas and `#print axioms` commands.
- `work/HostAlgebra.out` — successful Lean output; no errors.
- `work/host_invariants.py` — exact SymPy/arithmetic checks.
- `work/host_invariants.out` — recorded output ending `PASS`.
- `work/purcell-hyp-knot-theory.pdf` and `.txt` — public reference and exact extracted theorem text used above.

The topological theorems are cited and the deductions checked by hand; they are not represented as Lean theorems. Numerical calculations are not evidence of physical electron identity.
