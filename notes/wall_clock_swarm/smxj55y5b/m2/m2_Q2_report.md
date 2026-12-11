# Q2: universal meridian transport and knot-dependent replacements for “one tick”

**Member:** m2, direction d1 (knot invariants).

## Bottom line

The determinant-transport sign for a meridian is **knot-independent**. With the
orientation convention `Lk(mu,K)=+1`, its linking number is 1 for the unknot,
the trefoil, and every other knot. Consequently `(-1)^Lk` is -1 for every
knot. The extra frame term must also be tracked: the full sign is
`(-1)^(w(mu)+1)`, not necessarily -1 unless `w(mu)=0 mod 2`.

The ordinary knot signature supplies a genuinely knot-dependent integer,
`abs(sigma(K))/2`, with values **1, 0, 1** for `3_1`, `4_1`, `5_2`.
It therefore answers the narrow numerical question in the affirmative for the
trefoil and figure-eight, but **5_2 immediately refutes uniqueness of the
trefoil or of an electron identification**.

The **full Levine–Tristram signature function** is the strongest surviving
candidate for an algebraic wall/jump analogue. Its walls are unit-circle
Alexander roots, and its regular values and jumps split into integer units
after division by two. The trefoil and `5_2` each have one upper-half-circle
jump of size -2, but at different angles. This is a knot-invariant statement,
not a theorem about spectral flow, time, or an electron.

Complex volume is recorded geometric data, not an integer count. It does not
supply a “one tick” repair, and hyperbolic complex volume cannot be assigned
to the non-hyperbolic trefoil complement.

## Evidence labels used below

- **[LEAN]** kernel-checked in `TransportParityZ.lean`; the run transcript
  prints no `sorryAx`.
- **[PY-EXACT]** exact SymPy determinant/eigenvalue/root/rank checks in
  `knot_invariants.py`, with output retained.
- **[PY-NUM]** direct NumPy Hermitian-eigenvalue checks at regular points.
- **[STANDARD]** a standard topological argument stated explicitly here, not a
  Lean formalization of knot theory.
- **[RECORDED]** supplied data only. SnapPy is absent and was not installed;
  complex volumes were not recomputed.
- **[INTERPRETATION]** the proposed wall/tick analogy, not a physical theorem.

## 1. Universality of meridian transport

The source at `attachments/our-chat-we-are-yjfr/The_Dirac_Origin_v1.md`,
sections 4.1–4.2, gives
`T(l)=(-1)^(w(l)+Lk(l,K))` and then takes a trefoil meridian as its example.

**Proof of the linking-number claim [STANDARD].** Let `N(K)` be a tubular
neighborhood of a knot K. An oriented meridian `mu` bounds a meridional disk
`D` in `N(K)`. By the definition of a meridian and the chosen orientation, D
meets K transversely once with intersection sign +1. Linking number is the
signed intersection of K with any such spanning surface, hence

```
Lk(mu,K) = I(D,K) = +1.
```

No crossing number or knot type enters this calculation. Reversing the
meridian changes +1 to -1 but leaves its class modulo two unchanged. In
particular, the unknot and trefoil give exactly the same determinant phase.
Thus any claim that this sign singles out the trefoil is refuted.

For a general loop with integral linking number n, the determinant holonomy
sees only `n mod 2`. **[LEAN]** verifies all-integer periodicity

```
phaseZ(n+2k) = phaseZ(n),     phaseZ(n) = (-1)^n  (integer power),
phaseZ(1) = phaseZ(-1) = -1,
parityClassZ(n+2) = parityClassZ(n) in ZMod 2.
```

This proves two-periodicity including negative linking numbers. The topology
of the meridian is not Lean-formalized; only the arithmetic part is.

The full spinor sign also contains w. For a meridian,

```
T(mu) = (-1)^(w(mu)+1).
```

It is -1 in a frame with even meridional winding and +1 in one with odd
winding. A spin structure or trivialization with the required frame convention
must therefore be specified before section 4.2's unqualified `psi -> -psi` is
valid. That convention is additional data, not trefoil topology.

## 2. Signature: the requested values, and the 5_2 obstruction

For a Seifert matrix V, define the Levine–Tristram Hermitian form and the
ordinary signature by

```
A_K(omega) = (1-omega)V + (1-conjugate(omega))V^T,  |omega|=1,
sigma_omega(K) = signature A_K(omega),
sigma(K) = sigma_-1(K) = signature(V+V^T).
```

KnotInfo gives these standard formulas at

- https://knotinfo.org/descriptions/signature.html
- https://knotinfo.org/descriptions/signature_function.html

KnotInfo's individual records independently corroborate the named-knot inputs:
`3_1` has signature -2 and jump vector `[[1/3,[0,-1,-2],1]]`; `4_1` has
signature 0 and function `[0]`; `5_2` has signature -2 and jump vector
`[[0.2300534562,[0,-1,-2],1]]`. The listed Seifert matrices for `3_1` and
`5_2` differ from the choices below only by transpose and/or the basis-sign
congruence `diag(1,-1)`, which preserves these forms' signatures. The records
also label `3_1` a non-hyperbolic torus knot. URLs (with knot names changed in
the final query parameter) are:

- https://knotinfo.org/results.php?searchmode=singleknot&desktopmode=0&mobilemode=0&submittype=singleknot&singleknot=3_1
- https://knotinfo.org/results.php?searchmode=singleknot&desktopmode=0&mobilemode=0&submittype=singleknot&singleknot=4_1
- https://knotinfo.org/results.php?searchmode=singleknot&desktopmode=0&mobilemode=0&submittype=singleknot&singleknot=5_2

The computation uses the standard genus-one Seifert matrices below, in the
orientation for which `sigma(3_1)=-2`. **[PY-EXACT]** computed the
polynomials, symmetric eigenvalues and signatures directly:

| knot | Seifert matrix V | Delta(t)=det(V-tV^T)/t | eigenvalues(V+V^T) | sigma | abs(sigma)/2 |
|---|---|---|---|---:|---:|
| 3_1 | `[[-1,1],[0,-1]]` | `t-1+t^-1` | `-1,-3` | -2 | 1 |
| 4_1 | `[[1,0],[-1,-1]]` | `-t+3-t^-1` | `-sqrt(5),+sqrt(5)` | 0 | 0 |
| 5_2 | `[[-1,1],[0,-2]]` | `2t-3+2t^-1` | `-3-sqrt(2),-3+sqrt(2)` | -2 | 1 |

Every determinant equals 1 at t=1. Ambient mirroring negates `V+V^T`, so it
negates the signature. Hence the nonzero signatures independently prove that
the presented trefoil and `5_2` are chiral. Signature zero alone does not prove
amphichirality; for `4_1`, amphichirality is a supplied/standard fact, not an
inference from this zero.

Ordinary knot signature is even: a symmetrized Seifert form for a knot has even
size and is nonsingular, so if it has p positive and q negative eigenvalues,
then p+q is even and p-q is even. Therefore sigma/2 is integral. The absolute
value discards chirality; signed sigma/2 is the sharper oriented invariant.

**Verdict on the narrow proposal.** `abs(sigma)/2` does give one for the
trefoil and zero for figure-eight. But the table is an explicit counterexample
to using that one to select the trefoil: `5_2` also gives one. There is no
provided theorem equating this signature unit with a crossing of the stated
boundary Dirac family.

## 3. Levine–Tristram jumps: a real wall/jump structure

Write `omega=exp(pi i u)` with `0<u<=1`. **[PY-EXACT]** gives the following
unit-circle Alexander roots. Conjugate roots are understood; “one jump” below
means one on the upper arc, not one on the whole circle.

- **3_1:** roots `exp(+/- pi i/3)`. At the upper root, A has rank one and
  trace -2.
- **5_2:** roots `(3 +/- i sqrt(7))/4`, with cosine 3/4. At the upper root, A
  has rank one and trace -3/2.
- **4_1:** roots `(3 +/- sqrt(5))/2`, real reciprocal roots not on the unit
  circle.

The signature cannot jump except where A degenerates, and constancy between
such roots is standard. **[PY-NUM]** directly diagonalized A on both sides of
each root and at u=1. Together with the exact root/rank computations this
yields

```
sigma_u(3_1) =  0  for 0<u<1/3,
               -1  at u=1/3,
               -2  for 1/3<u<=1;

u0 = acos(3/4)/pi = 0.2300534561626159 ...,
sigma_u(5_2) =  0  for 0<u<u0,
               -1  at u=u0,
               -2  for u0<u<=1;

sigma_u(4_1) =  0  for 0<u<=1.
```

So both `3_1` and `5_2` have one upper-arc jump of size -2, or one normalized
unit of -1 after division by two; their wall locations differ. Figure-eight
has no jump. The exact output also records signatures at singular points;
those should not be confused with the one-sided regular values.

**Strongest defensible salvage [INTERPRETATION grounded in the computation].**
The full function `sigma_u/2` (at regular u), together with its wall
locations, is an integer-valued knot-invariant step function. It distinguishes
all three tested knots and has a literal algebraic wall/jump structure. It can
be *called* a one-wall/one-unit trefoil invariant by convention. Nothing in
its definition makes one jump an irreversible physical tick, nor does it
identify the count with spectral flow or the electron. Signature functions
are also not complete knot invariants, so even the full function cannot
single out the trefoil among all knots.

## 4. Complex volume and Chern–Simons

The following are **[RECORDED]** values supplied in the task and repeated in
the extracted VOTKP source. They were not recomputed:

| knot | Vol | CS | what it establishes here |
|---|---:|---:|---|
| 4_1 | 2.0298832 | 0 | consistent with the recorded amphichirality |
| 5_2 | 2.8281221 | -3.0241284 | knot/chirality-dependent complex geometric data |

These are not integers, and CS is defined only up to its stated normalization
and period. Neither Vol nor CS supplies a canonical “one.” A nonzero CS can
obstruct amphichirality, just as nonzero signature can, but that is a different
statement from counting one wall. The trefoil complement is a torus-knot
complement, not a hyperbolic knot complement **[STANDARD]**, so this
hyperbolic complex-volume comparison does not even apply uniformly to all
three knots. Trefoil chirality is instead established above by signature
reversal under mirroring.

## 5. Claim-by-claim Q2 verdict

| claim | status | exact verdict |
|---|---|---|
| `Lk(mu,K)=1` for every oriented knot meridian | **proved** | One positive intersection with a meridional disk, independent of K; orientation reversal gives -1 but the same parity. |
| Meridian determinant transport is `-1` | **proved** | The determinant factor is `-1` for every knot. Full spinor transport is `-1` only with even frame winding. |
| This sign singles out the trefoil | **refuted** | The unknot and every other knot have the same meridian determinant phase. |
| `abs(sigma)/2` is knot-dependent and gives `1,0,1` on `3_1,4_1,5_2` | **proved** | Exact Seifert-matrix computation and retained output. |
| `abs(sigma)/2=1` uniquely identifies the trefoil | **refuted** | `5_2` has the same value and is a different knot. |
| `abs(sigma)/2=1` identifies the electron | **unfalsifiable** | No map from this knot label to an electron observable or measurement is defined. |
| Full Levine–Tristram data supplies a knot-dependent wall/jump candidate | **proved** | One normalized upper-arc jump for `3_1` and `5_2`, at distinct angles; none for `4_1`. This verdict concerns topology, not physics. |
| A Levine–Tristram jump is one irreversible physical tick | **unfalsifiable** | Missing: a map from its angle parameter to physical time, plus a predicted transition rule and measurable tick observable. |
| `Vol+i CS` supplies an integer one-tick replacement | **refuted** | Recorded values are noninteger geometric invariants, with a period/convention for CS, and hyperbolic volume does not apply to the trefoil complement. |

## Reproduction and files

Run from `.ultramath/smxj55y5b/m2/`:

```
python3 knot_invariants.py
lean TransportParityZ.lean
```

Exact paths:

- `.ultramath/smxj55y5b/m2/knot_invariants.py`
- `.ultramath/smxj55y5b/m2/knot_invariants_output.txt`
- `.ultramath/smxj55y5b/m2/TransportParityZ.lean`
- `.ultramath/smxj55y5b/m2/TransportParityZ_output.txt`
- `.ultramath/smxj55y5b/m2/m2_Q2_report.md`

The successful Python transcript ends with the summary `(-2,1,1), (0,0,0),
(-2,1,1)` for `(sigma,abs(sigma)/2,jump count)` and reports all assertions
passed. The successful Lean run prints five theorem axiom lists, none with
`sorryAx`. Complex-volume values remain explicitly un-recomputed.
