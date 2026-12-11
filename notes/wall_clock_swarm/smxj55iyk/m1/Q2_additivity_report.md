# Q2 — the additivity obstruction

## Verdict

**The obstruction is proved for neutral atoms, under one explicit modelling premise: the atom's glued object, and hence its signature, is determined by its proton/neutron/electron count vector, and atom assembly is the componentwise gluing operation on those vectors.** Under that premise no spin, mass, handedness, binding energy, or other data can make the wall-crossing signature `n` differ between neutral atoms with the same `(Z,A)`. The unrestricted assertion for ions is false: charge (equivalently electron number) is a third independent coordinate.

The programme source states additivity specifically for knot complements “glued along compatible tori” (`attachments/our-chat-we-are-yjfr/The_Dirac_Origin_v1.md`, Part III, §3.3, line 151). It does not there prove that physical atom formation is that operation. The algebraic theorem below must not be used without this bridge.

## 1. Lean-checked theorem

The file `.ultramath/smxj55iyk/m1/Additivity.lean` models the count vector as

```text
c = (P,N,E) : ℕ × ℕ × ℕ,
Z(c) = P,  A(c) = P+N,  q(c) = (P:ℤ)-E,
```

and an additive signature as `n : (ℕ × ℕ × ℕ) →+ ℤ`. The definition `→+` includes both `n(0)=0` and `n(c+d)=n(c)+n(d)`; it does not silently assume linearity.

Let

```text
p = n(1,0,0),  ν = n(0,1,0),  ε = n(0,0,1).
```

The checked theorem `signature_eq` says

```text
n(P,N,E) = P p + N ν + E ε.
```

Here multiplication by a natural number means repeated addition in `ℤ`, so all coefficients and values are integers. No values of `p`, `ν`, or `ε` are chosen by the theorem.

For a **neutral** atom, `P=E=Z` and `N=A-Z`. The checked theorem `neutral_eq_of_Z_A_eq` proves that two neutral count vectors with equal `Z` and `A` have equal signatures. The equivalent formula, checked by `neutral_signature_formula`, is

```text
n = Z(p+ε) + (A-Z)ν = ν A + (p+ε-ν)Z.             (1)
```

Consequently `n` contains no coordinate beyond `(Z,A)` on this neutral-atom model. Declaring that `n` also depends on spin, mass, or handedness contradicts the premise that it is a function of the count vector; it does not provide a counterexample.

For a possibly ionized composite, the checked theorems `signature_Z_A_charge` and `eq_of_Z_A_charge_eq` give

```text
n = p Z + ν(A-Z) + ε(Z-q)
  = ν A + (p+ε-ν)Z - ε q.                         (2)
```

Dependence on `(Z,A,E)` is equivalent to dependence on `(Z,A,q)`. This is charge information already present in the element data, not a new separation mechanism.

### Reproduction and kernel audit

Executed from `.ultramath/smxj55iyk/m1/`:

```bash
lean Additivity.lean 2>&1 | tee additivity-lean.log
```

Final run exited `0`. `.ultramath/smxj55iyk/m1/additivity-lean.log` records only these standard axioms in the theorem audits: `propext`, `Quot.sound`, and, for `torsion_label_vanishes`, `Classical.choice`. It records no `sorryAx`. The file has no `sorry`, `admit`, `native_decide`, or new axiom.

## 2. The qualifications are countermodels, not loopholes in the proof

### Ions: `(Z,A)` alone is insufficient

The checked definition `electronCount` is the additive map `n(P,N,E)=E`. Lean verifies

```text
n(1,0,0) ≠ n(1,0,1),  Z(1,0,0)=Z(1,0,1)=1,
A(1,0,0)=A(1,0,1)=1.
```

These are `H+` and neutral `H` in the count model. Thus the broad claim “additivity always implies a function of `(Z,A)` alone” is **refuted**. It becomes true after imposing neutrality or fixed charge.

### Independent extra data: enlarge the monoid, not the coefficients

The checked additive map `electronCountPlusLabel` on `(P,N,E,s) : (ℕ×ℕ×ℕ)×ℤ` is `E+s`. It distinguishes two inputs with the same neutral `(P,N,E)=(1,0,1)` but labels `s=0` and `s=1`. Hence additivity on **full** data does not imply count-only dependence if the signature genuinely depends on an independent additive coordinate.

This does **not** give a non-additive `n` under gluing. It gives a different, larger free additive monoid. To use it physically, one must specify the new coordinate and its fixed Dirac/spectral-flow operator map. Calling an arbitrary fitted label `s` a wall-crossing signature is not evidence.

There is also a restriction on finite extra sectors. The checked theorem `torsion_label_vanishes` proves that if `k>0` and `k • m = 0`, then every additive integer hom sends `m` to `0`. A separate finite-order (`ℤ/k`-like) additive label therefore cannot shift `n`. This statement concerns a direct additive sector; distinct constituent *types* with the same shadow counts can still be independent free generators, at the cost of explicitly enlarging the constituent model.

## 3. Exactly which non-additive escape is compatible with the axioms

Let `#` denote the compatible toral gluing for which the programme asserts

```text
n(X # Y) = n(X) + n(Y).
```

There are only the following possibilities.

1. **Physical atom assembly is `#`, and the count vector determines the glued object.** Then there is no non-additive escape. The theorem forces equations (1)–(2). A proposed binding correction `B(P,N,E)` cannot rescue the ranking. If `n=L+B` with `L` the linear constituent term and `n` is additive under `#`, then `B` is also additive; on the free count monoid it is itself linear and merely changes `p,ν,ε`. Quadratic or cross-particle binding terms are incompatible with this interpretation of `#`.

2. **Physical assembly is a different operation `⨂`.** Then a nonlinear law `n(X⨂Y) ≠ n(X)+n(Y)` is logically compatible with the stated `#` axiom, because the axiom says nothing about `⨂`. The cost is decisive: additivity can no longer be used to calculate atomic signatures. One must give the interacting composite Dirac operator, its holonomy path/basepoint convention, and compute its spectral flow. One must also prove separately whatever `#` additivity is retained. Merely adding an “interaction” or “binding” word supplies none of these.

3. **Enlarge the independently generated data.** Additional constituent species or additive quantum numbers permit weights beyond `(Z,A,q)`, but `n` remains additive on the enlarged gluing monoid. This is not non-additivity. If the extra coordinate is fixed by `(Z,A,q)`, substitution collapses it again; if it is independent, its operator definition and values are new theory, not consequences of wall-crossing additivity.

4. **Use a different, non-additive ranking invariant.** This is compatible with the existence of an additive `n`, but that invariant is not the wall-crossing signature `n`. It cannot be presented as a repair obtained from spectral-flow additivity.

Index closure supplies no fifth escape: if every `n_i` is already an integer, every finite total `Σn_i` is automatically an integer. It imposes no nonlinear correction.

## 4. What the result does and does not predict

Additivity alone does **not** determine `p`, `ν`, `ε`, nor prove that equation (1) reproduces the observed ordering by `Z`. Choosing those coefficients after inspecting the periodic table would be a fit, not a prediction. Once the coefficients and the physical-gluing premise are fixed, the claim is falsifiable: a single reproducible pair of neutral composites with equal `(Z,A)` but different spectral-flow `n` refutes it, as does any observed failure of componentwise gluing additivity. Equation (1) forbids exactly those observations.

For charged systems, equal `(Z,A)` but unequal `n` is allowed and therefore is not a refutation unless charge/electron number is also equal. Equal `(Z,A,q)` is the correct charged test.

## Claim-by-claim status

| Claim | Status | Evidence / reason |
|---|---|---|
| Additive `n` on the free `(P,N,E)` gluing monoid is integer-linear in the counts. | **proved** | `signature_eq`, Lean exit 0. |
| Neutral atoms with equal `(Z,A)` cannot be separated by this `n`, even by citing spin/mass/handedness while retaining the count-only map. | **proved** | `neutral_eq_of_Z_A_eq`; equation (1). |
| The same `(Z,A)`-only conclusion holds for ions of arbitrary charge. | **refuted** | Checked electron-count counterexample; equation (2) needs `q`. |
| Full-data additivity forces count-only dependence even when independent extra coordinates enter `n`. | **refuted** | Checked `electronCountPlusLabel` countermodel. |
| A separate finite-order additive sector can shift integer `n`. | **refuted** | `torsion_label_vanishes`. |
| A nonlinear binding term can coexist with atom assembly being the same free componentwise `#` operation. | **refuted** | Additive correction is additive, hence linear by `signature_eq`. |
| Physical atom assembly is the compatible toral gluing `#`. | **open** | Modelling bridge not established in the cited source; requires an explicit operator/composite construction. |
| Non-additivity under a *different* physical composition operation is logically compatible with `#`-additivity. | **proved (conditional logical statement)** | The axiom does not quantify over that operation; no physical existence or operator map is thereby proved. |
| Additivity by itself derives the periodic ranking or its three coefficients. | **refuted** | The theorem leaves arbitrary integer weights; no coefficient map is supplied by additivity. |

**Bottom line.** For neutral composite atoms, the proposed re-ranking by additive wall-crossing signature cannot lift degeneracies at fixed `(Z,A)`. The strongest defensible escape is to abandon the identification of physical binding with the gluing operation and construct a new interacting spectral-flow calculation; that is additional theory, not a consequence of the current axioms.
