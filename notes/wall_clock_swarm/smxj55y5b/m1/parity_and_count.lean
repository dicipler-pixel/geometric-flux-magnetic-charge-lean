import Mathlib

/-- Transport through the same sign twice is trivial, including arbitrary integer winding. -/
theorem sign_shift_two (n : ℤ) :
    (-1 : ℝ) ^ (n + 2) = (-1 : ℝ) ^ n := by
  rw [zpow_add₀ (by norm_num : (-1 : ℝ) ≠ 0)]
  norm_num

/-- An oriented count can reverse; forward followed by reverse cancels. -/
theorem count_forward_reverse (sf : ℤ) : sf + (-sf) = 0 := by
  exact add_neg_cancel sf

/-- Two traversals of a loop with one transported sign return the identity. -/
example : (-1 : ℝ) * (-1 : ℝ) = 1 := by norm_num

#print axioms sign_shift_two
#print axioms count_forward_reverse
