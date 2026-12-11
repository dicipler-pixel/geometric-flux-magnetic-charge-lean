import Mathlib

open Real

/-- Eigenvalues of the scalar Dirac operator `-i d/dx + 2*pi*a`
on the unit circle, in the Fourier mode `exp (2*pi*i*n*x)`. -/
noncomputable def eig (n : ℤ) (a : ℝ) : ℝ := 2 * π * ((n : ℝ) + a)

/-- Revolution frequency of a drive at speed `v` around a loop of length `L`. -/
noncomputable def revRate (v L : ℝ) : ℝ := v / L

/-- Crossing count per unit time, when there are `q` crossings per lap. -/
noncomputable def wallRate (q v L : ℝ) : ℝ := q * revRate v L

theorem eig_zero_iff (n : ℤ) (a : ℝ) :
    eig n a = 0 ↔ a = -(n : ℝ) := by
  unfold eig
  have hpi : (2 * π : ℝ) ≠ 0 := by positivity
  constructor
  · intro h
    rcases mul_eq_zero.mp h with h' | h'
    · exact (hpi h').elim
    · linarith
  · intro h
    rw [h]
    ring

/-- Advancing the holonomy by one full turn relabels the spectrum by one mode. -/
theorem eig_turn_relabels (n : ℤ) (a : ℝ) :
    eig n (a + 1) = eig (n + 1) a := by
  simp [eig]
  ring

/-- The central branch crosses from negative to positive on a full-turn loop
from `-1/2` to `1/2`; it does not merely touch zero. -/
theorem central_branch_crosses :
    eig 0 (-1 / 2) < 0 ∧ eig 0 0 = 0 ∧ eig 0 (1 / 2) > 0 := by
  have hp := Real.pi_pos
  have h (a : ℝ) : eig 0 a = 2 * π * a := by simp [eig]
  simp only [h]
  constructor
  · nlinarith
  · constructor
    · ring
    · nlinarith

/-- The wall formula is the revolution rate multiplied by the integer count. -/
theorem wallRate_eq_mul_rev (q v L : ℝ) :
    wallRate q v L = q * (v / L) := rfl

/-- In particular, for one crossing per lap the wall and well formulas coincide. -/
theorem wallRate_one (v L : ℝ) :
    wallRate 1 v L = revRate v L := by
  simp [wallRate]

/-- At fixed `q` and `v`, multiplying the loop size by `c` divides the rate by `c`. -/
theorem wallRate_scales_inversely (q v L c : ℝ) :
    wallRate q v (c * L) = c⁻¹ * wallRate q v L := by
  simp only [wallRate, revRate, div_eq_mul_inv, mul_inv_rev]
  ring

/-- With the same loop and drive, the knot ratio is only the ratio of the
crossing counts. No crossing-number formula is assumed here. -/
theorem knot_ratio_is_count_ratio (q3 q4 v L : ℝ)
    (hq3 : q3 ≠ 0) (hv : v ≠ 0) (hL : L ≠ 0) :
    wallRate q4 v L / wallRate q3 v L = q4 / q3 := by
  unfold wallRate revRate
  field_simp [hq3, hv, hL]

#print axioms eig_zero_iff
#print axioms eig_turn_relabels
#print axioms central_branch_crosses
#print axioms wallRate_one
#print axioms wallRate_scales_inversely
#print axioms knot_ratio_is_count_ratio
