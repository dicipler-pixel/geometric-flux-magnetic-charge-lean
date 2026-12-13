-- SPDX-License-Identifier: MIT
-- At the pole with e = 1, the absolute difference is 3/8.
import FluxCharge.Sharp

open MonopoleA3

example : |gS 1 1 - gS 0 1| ≤ (3 : ℝ) / 16 := by
  rw [gS_diff_attained (e := 1) (by norm_num)]
  norm_num [L]
