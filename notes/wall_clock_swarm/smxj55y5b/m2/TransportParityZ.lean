import Mathlib

/-- Determinant-holonomy phase for every integer linking number, including negative orientation. -/
noncomputable def phaseZ (n : ℤ) : ℂ := (-1 : ℂ) ^ n

theorem phaseZ_add_two (n : ℤ) : phaseZ (n + 2) = phaseZ n := by
  unfold phaseZ
  rw [zpow_add₀ (by norm_num : (-1 : ℂ) ≠ 0)]
  norm_num

theorem phaseZ_add_two_mul (n k : ℤ) : phaseZ (n + 2*k) = phaseZ n := by
  unfold phaseZ
  rw [zpow_add₀ (by norm_num : (-1 : ℂ) ≠ 0), zpow_mul]
  norm_num

theorem meridian_phaseZ : phaseZ 1 = -1 := by
  norm_num [phaseZ]

theorem reverse_meridian_phaseZ : phaseZ (-1) = -1 := by
  norm_num [phaseZ]

/-- Integral linking information survives integrally before this separate mod-2 reduction. -/
def parityClassZ (n : ℤ) : ZMod 2 := n

theorem parityClassZ_add_two (n : ℤ) : parityClassZ (n + 2) = parityClassZ n := by
  simp only [parityClassZ, Int.cast_add, Int.cast_ofNat]
  rw [show (2 : ZMod 2) = 0 by decide, add_zero]

#print axioms phaseZ_add_two
#print axioms phaseZ_add_two_mul
#print axioms meridian_phaseZ
#print axioms reverse_meridian_phaseZ
#print axioms parityClassZ_add_two
