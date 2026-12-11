import Mathlib

/-- The determinant-holonomy phase for nonnegative integer linking number. -/
def phase (n : ℕ) : ℂ := (-1) ^ n

theorem phase_add_two (n : ℕ) : phase (n + 2) = phase n := by
  simp [phase, pow_add]

theorem phase_add_two_mul (n k : ℕ) : phase (n + 2*k) = phase n := by
  induction k with
  | zero => simp
  | succ k ih =>
      rw [Nat.mul_succ, ← Nat.add_assoc, phase_add_two]
      exact ih

/-- Meridian linking +1 gives the determinant phase -1. -/
theorem meridian_phase : phase 1 = -1 := by
  norm_num [phase]

/-- Loops whose linking numbers differ by two have identical determinant phases. -/
example : phase 3 = phase 1 := by norm_num [phase]
example : phase 2 = 1 := by norm_num [phase]

/-- The integral linking class is reduced to a class modulo two by parity. -/
def parityClass (n : ℤ) : ZMod 2 := n

theorem parityClass_add_two (n : ℤ) : parityClass (n + 2) = parityClass n := by
  simp only [parityClass, Int.cast_add, Int.cast_ofNat]
  rw [show (2 : ZMod 2) = 0 by decide, add_zero]

theorem meridian_parity_nonzero : parityClass 1 ≠ 0 := by
  decide

#print axioms phase_add_two
#print axioms phase_add_two_mul
#print axioms meridian_phase
#print axioms parityClass_add_two
#print axioms meridian_parity_nonzero
