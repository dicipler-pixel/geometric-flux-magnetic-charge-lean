import Mathlib

/-!
Small algebraic checks used by the host-geometry report.
These are not a formalization of 3-manifold topology.
-/

/-- The only torus-knot parameters with Seifert genus one are (2,3) and (3,2).
We use the standard genus formula g(T(p,q)) = (p-1)(q-1)/2 as input. -/
theorem genus_one_torus_parameters {p q : ℕ} (hp : 2 ≤ p) (hq : 2 ≤ q)
    (h : (p - 1) * (q - 1) = 2) :
    (p = 2 ∧ q = 3) ∨ (p = 3 ∧ q = 2) := by
  have hp_pos : 0 < p - 1 := by omega
  have hq_pos : 0 < q - 1 := by omega
  have hp_dvd : p - 1 ∣ 2 := ⟨q - 1, h.symm⟩
  have hq_dvd : q - 1 ∣ 2 := ⟨p - 1, by simpa [Nat.mul_comm] using h.symm⟩
  have hp_le : p ≤ 3 := by
    have := Nat.le_of_dvd (by omega) hp_dvd
    omega
  have hq_le : q ≤ 3 := by
    have := Nat.le_of_dvd (by omega) hq_dvd
    omega
  interval_cases p <;> interval_cases q <;> omega

/-- In any group, if a²=b³ then a² commutes with both generators.
Applied to the standard trefoil-group presentation, this exhibits its
central regular-fibre class; nontriviality is a topological/group fact,
not asserted by this lemma. -/
theorem square_central_on_generators {G : Type*} [Group G] {a b : G}
    (h : a ^ 2 = b ^ 3) :
    a ^ 2 * a = a * a ^ 2 ∧ a ^ 2 * b = b * a ^ 2 := by
  constructor
  · simp [pow_succ, mul_assoc]
  · rw [h]
    simp [pow_succ, mul_assoc]

#print axioms genus_one_torus_parameters
#print axioms square_central_on_generators
