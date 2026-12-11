import Mathlib

/-!
# Additivity of a three-constituent integer signature

A constituent vector is `(protons, neutrons, electrons)`. The only algebraic
assumption on the signature is that it is an additive-monoid homomorphism to
the integers. The theorems below concern exactly that algebraic assumption;
they do not assert that physical atom assembly is the programme's gluing.
-/

namespace PeelAdditivity

abbrev Constituents := ℕ × ℕ × ℕ

def protons (c : Constituents) : ℕ := c.1
def neutrons (c : Constituents) : ℕ := c.2.1
def electrons (c : Constituents) : ℕ := c.2.2

def Z (c : Constituents) : ℕ := protons c
def A (c : Constituents) : ℕ := protons c + neutrons c
def Neutral (c : Constituents) : Prop := electrons c = protons c
/-- Net electric charge in units of the elementary charge. -/
def netCharge (c : Constituents) : ℤ := protons c - electrons c

def basisP : Constituents := (1, 0, 0)
def basisN : Constituents := (0, 1, 0)
def basisE : Constituents := (0, 0, 1)

lemma decompose (c : Constituents) :
    c = protons c • basisP + neutrons c • basisN + electrons c • basisE := by
  apply Prod.ext
  · simp [protons, basisP, basisN, basisE]
  · apply Prod.ext <;> simp [neutrons, electrons, basisP, basisN, basisE]

/-- Every additive integer signature is the fixed integer-linear combination
of its values on one proton, one neutron and one electron. -/
theorem signature_eq (n : Constituents →+ ℤ) (c : Constituents) :
    n c = protons c • n basisP + neutrons c • n basisN +
      electrons c • n basisE := by
  conv_lhs => rw [decompose c]
  simp only [map_add, map_nsmul]

/-- Additive signatures of possibly ionized composites are determined by
`Z`, `A`, and electron number (equivalently, by `Z`, `A`, and net charge). -/
theorem eq_of_Z_A_electrons_eq (n : Constituents →+ ℤ)
    {c d : Constituents} (hZ : Z c = Z d) (hA : A c = A d)
    (hE : electrons c = electrons d) : n c = n d := by
  have hP : protons c = protons d := hZ
  have hN : neutrons c = neutrons d := by
    dsimp [A, protons] at hA
    dsimp [protons] at hP
    omega
  have hcd : c = d := by
    apply Prod.ext hP
    exact Prod.ext hN hE
  rw [hcd]

/-- Coordinate form for ions: the signature is a function of `Z`, `A`, and
net charge, not generally of `Z` and `A` alone. -/
theorem signature_Z_A_charge (n : Constituents →+ ℤ) (c : Constituents) :
    n c = (Z c : ℤ) * n basisP + ((A c : ℤ) - (Z c : ℤ)) * n basisN +
      ((Z c : ℤ) - netCharge c) * n basisE := by
  rw [signature_eq]
  simp only [nsmul_eq_mul, Z, A, netCharge, protons, neutrons, electrons]
  push_cast
  ring

theorem eq_of_Z_A_charge_eq (n : Constituents →+ ℤ)
    {c d : Constituents} (hZ : Z c = Z d) (hA : A c = A d)
    (hQ : netCharge c = netCharge d) : n c = n d := by
  rw [signature_Z_A_charge n c, signature_Z_A_charge n d, hZ, hA, hQ]

/-- For neutral atoms, electron number is proton number. Consequently an
additive three-constituent signature cannot distinguish neutral atoms with the
same atomic number and mass number, regardless of any other element data. -/
theorem neutral_eq_of_Z_A_eq (n : Constituents →+ ℤ)
    {c d : Constituents} (hc : Neutral c) (hd : Neutral d)
    (hZ : Z c = Z d) (hA : A c = A d) : n c = n d := by
  apply eq_of_Z_A_electrons_eq n hZ hA
  exact hc.trans (hZ.trans hd.symm)

/-- The neutral-atom formula, with integer coefficients and natural-number
scalar multiplication interpreted in the additive group `ℤ`. -/
theorem neutral_signature_formula (n : Constituents →+ ℤ) (c : Constituents)
    (hc : Neutral c) :
    n c = protons c • (n basisP + n basisE) + neutrons c • n basisN := by
  rw [signature_eq]
  simp only [protons, neutrons, electrons]
  change c.2.2 = c.1 at hc
  rw [hc, nsmul_add]
  abel

/-- Additivity alone does **not** imply dependence on `(Z,A)` for ions.
The electron-count signature separates singly ionized hydrogen `(1,0,0)`
from neutral hydrogen `(1,0,1)`, although both have `Z = A = 1`. -/
def electronCount : Constituents →+ ℤ where
  toFun c := electrons c
  map_zero' := rfl
  map_add' _ _ := by simp [electrons]

example : electronCount (1, 0, 0) ≠ electronCount (1, 0, 1) := by decide
example : Z (1, 0, 0) = Z (1, 0, 1) := rfl
example : A (1, 0, 0) = A (1, 0, 1) := rfl

/-- An independent additive label enlarges the data and defeats the
counts-only conclusion. This is still additive on the *full* data. -/
def electronCountPlusLabel : (Constituents × ℤ) →+ ℤ where
  toFun x := electrons x.1 + x.2
  map_zero' := rfl
  map_add' _ _ := by
    simp [electrons]
    ring

example : electronCountPlusLabel ((1, 0, 1), 0) ≠
    electronCountPlusLabel ((1, 0, 1), 1) := by decide

/-- A finite-order direct-summand label cannot contribute to any additive
integer signature: integer torsion is trivial. -/
theorem torsion_label_vanishes {M : Type*} [AddMonoid M] (n : M →+ ℤ)
    {m : M} {k : ℕ} (hk : k ≠ 0) (hm : k • m = 0) : n m = 0 := by
  have h : k • n m = 0 := by
    rw [← map_nsmul, hm, map_zero]
  have hmul : (k : ℤ) * n m = 0 := by simpa [nsmul_eq_mul] using h
  exact (mul_eq_zero.mp hmul).resolve_left (Nat.cast_ne_zero.mpr hk)

#print axioms PeelAdditivity.signature_eq
#print axioms PeelAdditivity.signature_Z_A_charge
#print axioms PeelAdditivity.eq_of_Z_A_electrons_eq
#print axioms PeelAdditivity.eq_of_Z_A_charge_eq
#print axioms PeelAdditivity.neutral_eq_of_Z_A_eq
#print axioms PeelAdditivity.neutral_signature_formula
#print axioms PeelAdditivity.torsion_label_vanishes

end PeelAdditivity
