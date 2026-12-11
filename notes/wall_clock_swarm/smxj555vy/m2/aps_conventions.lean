import Mathlib

/-!
Exact algebra for the APS counterexample in `aps_counterexample.py`.

The scalar circle family has branches `branch j t = j + t`.  On
`-1 < t < 0`, analytic continuation gives `etaNeg t = -1 - 2t`; on
`0 < t < 1`, it gives `etaPos t = 1 - 2t`.  These Hurwitz-zeta evaluations
are checked separately in the Python script.  Lean checks the crossing,
periodic endpoint comparison, and the algebraic conclusions below.
-/

namespace APSConventions

noncomputable section

/-- Eigenvalue branches of `(2πi)⁻¹d/dx + t` on `ℝ/ℤ`. -/
def branch (j : ℤ) (t : ℝ) : ℝ := (j : ℝ) + t

/-- Eta on `-1 < t < 0`, obtained from the two Hurwitz zeta values. -/
def etaNeg (t : ℝ) : ℝ := -1 - 2 * t

/-- Eta on `0 < t < 1`, obtained from the two Hurwitz zeta values. -/
def etaPos (t : ℝ) : ℝ := 1 - 2 * t

/-- The reduced eta invariant, before reduction modulo integers. -/
def reducedEta (eta : ℝ) (h : ℕ) : ℝ := (eta + (h : ℝ)) / 2

/-- On `[-1/4,3/4]`, the only zero of any labelled circle branch is `(0,0)`. -/
theorem unique_circle_zero {j : ℤ} {t : ℝ}
    (htlo : (-1 / 4 : ℝ) ≤ t) (hthi : t ≤ (3 / 4 : ℝ))
    (hz : branch j t = 0) : j = 0 ∧ t = 0 := by
  have hjt : (j : ℝ) = -t := by
    dsimp [branch] at hz
    linarith
  have hj_lower : (-1 : ℝ) < (j : ℝ) := by linarith
  have hj_upper : (j : ℝ) < (1 : ℝ) := by linarith
  have hj_lower' : (-1 : ℤ) < j := by exact_mod_cast hj_lower
  have hj_upper' : j < (1 : ℤ) := by exact_mod_cast hj_upper
  have hj : j = 0 := by omega
  subst j
  constructor
  · rfl
  · dsimp [branch] at hz
    norm_num at hz ⊢
    exact hz

/-- The distinguished branch crosses upwards from the initial to final point. -/
theorem branch_changes_from_negative_to_positive :
    branch 0 (-1 / 4 : ℝ) < 0 ∧ branch 0 (0 : ℝ) = 0 ∧
      0 < branch 0 (3 / 4 : ℝ) := by
  norm_num [branch]

/-- In the full formula, the simplified eta-only APS assertion would predict
zero spectral flow for this path, although the actual spectral flow is one. -/
theorem eta_only_APS_fails :
    etaPos (3 / 4 : ℝ) - etaNeg (-1 / 4 : ℝ) = 0 ∧
      etaPos (3 / 4 : ℝ) - etaNeg (-1 / 4 : ℝ) ≠ 2 * (1 : ℝ) := by
  norm_num [etaNeg, etaPos]

/-- For epsilon on either side of the unique crossing, the one-sided
eta jump is `2 - 4 epsilon`, tending to `2`.  This local fact is distinct
from the false eta-only formula for arbitrary path endpoints. -/
theorem local_crossing_eta_jump (epsilon : ℝ) :
    etaPos epsilon - etaNeg (-epsilon) = 2 - 4 * epsilon := by
  dsimp [etaNeg, etaPos]
  ring

/-- The same periodic endpoint comparison can be stated as equality of eta. -/
theorem periodic_endpoint_eta :
    etaNeg (-1 / 4 : ℝ) = etaPos (3 / 4 : ℝ) := by
  norm_num [etaNeg, etaPos]

/-- At holonomy `1/4`, the ordinary and reduced eta values are respectively
`1/2` and `1/4`; in particular reduced eta is not an integer. -/
theorem reduced_eta_is_not_integer :
    ¬ ∃ k : ℤ, reducedEta (etaPos (1 / 4 : ℝ)) 0 = (k : ℝ) := by
  rintro ⟨k, hk⟩
  norm_num [reducedEta, etaPos] at hk
  rcases lt_trichotomy k 0 with hkneg | hkzero | hkpos
  · have hk_le : k ≤ -1 := by omega
    have hk_le_real : (k : ℝ) ≤ (-1 : ℝ) := by exact_mod_cast hk_le
    linarith
  · subst k
    norm_num at hk
  · have hk_ge : 1 ≤ k := by omega
    have hk_ge_real : (1 : ℝ) ≤ (k : ℝ) := by exact_mod_cast hk_ge
    linarith

/-- For the displayed symmetric flat-torus spectrum, eta is zero.  The unique
wall has kernel dimension two.  Reduced eta at the wall is a kernel count,
not a spectral-flow unit. -/
theorem torus_reduced_eta_values :
    reducedEta 0 0 = (0 : ℝ) ∧ reducedEta 0 2 = (1 : ℝ) := by
  norm_num [reducedEta]

/-- The ordinary eta difference across the flat-torus degeneracy is zero, not
the `2` demanded by one unit of asymmetric spectral flow. -/
theorem torus_eta_difference_is_zero :
    (0 : ℝ) - 0 = 0 ∧ (0 : ℝ) - 0 ≠ 2 * (1 : ℝ) := by
  norm_num

end

end APSConventions
