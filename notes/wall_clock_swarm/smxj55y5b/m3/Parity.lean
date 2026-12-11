import Mathlib

/-- The U(1) phase e^(i*pi*k), specialized to the unit `(-1)^k`.
    Transport depends only on the linking number modulo two. -/
theorem negOne_zpow_add_two (k : ℤ) :
    (-1 : ℂ) ^ (k + 2) = (-1 : ℂ) ^ k := by
  rw [zpow_add₀ (by norm_num : (-1 : ℂ) ≠ 0)]
  norm_num

theorem negOne_zpow_two_mul (j : ℤ) :
    (-1 : ℂ) ^ (2*j) = 1 := by
  rw [zpow_mul]
  norm_num

/-- Reversing either oriented curve changes k to -k but does not change
    the parity-only transport sign. -/
theorem negOne_zpow_neg (k : ℤ) :
    (-1 : ℂ) ^ (-k) = (-1 : ℂ) ^ k := by
  rw [zpow_neg]
  have hsquare : ((-1 : ℂ) ^ k) * ((-1 : ℂ) ^ k) = 1 := by
    rw [← zpow_add₀ (by norm_num : (-1 : ℂ) ≠ 0)]
    simpa [two_mul] using negOne_zpow_two_mul k
  exact inv_eq_of_mul_eq_one_right hsquare

/-- The phase does distinguish odd from even, but nothing finer. -/
theorem negOne_zpow_add_even (k j : ℤ) :
    (-1 : ℂ) ^ (k + 2*j) = (-1 : ℂ) ^ k := by
  rw [zpow_add₀ (by norm_num : (-1 : ℂ) ≠ 0), negOne_zpow_two_mul, mul_one]
