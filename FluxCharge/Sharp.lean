-- SPDX-License-Identifier: MIT
-- Jeromie Beasley research project. GPT certificate design and Open Math Lean development.
import Mathlib

/-!
# A3: the sharp *difference* bounds for the pole discrepancy

A2 proved `R,S <= 3/L`, which does not bound `R(e,t) - R(0,t)` or
`S(e,t) - S(0,t)`: two quantities each bounded by `3/L` can differ by `3/L`.
This file proves the needed difference bounds

  `|R(e,t) - R(0,t)| <= 3e/L`,   `|S(e,t) - S(0,t)| <= 3e/L`

for `e > 0`, `0 <= t <= 1`, with equality at `t = 1`; and the same with the
factor `1/4` for `g = (4g)/4`.  The rational definitions are

  `D = L^2 + L(t+e) + (t+e)^2`, `R = 9t(t+e)/D`, `S = D/L^3`, `L = 1+e`.

All four slacks `3e/L ± (R(e,t)-R(0,t))` and `3e/L ± (S(e,t)-S(0,t))` are
cleared of their positive denominators.  Writing `u = 1-t >= 0`, the `R`
numerators are `3e*(PRp + u)` and `3e*(1-t)*(PRm + t^2*(2+u))`; the `S`
numerators are `e*PSp` and `e*(1-t)*PSm`.  Every `P` is a polynomial with
nonnegative coefficients on the stated domain, so the certificates are
`ring` identities followed by `positivity`.

This is a standalone algebraic file.  It does not derive `R,S` from `n_h`,
does not prove the pole normal form, and does not touch the degree/Chern
results.  The sphere-level interpretation requires a separate argument.
-/

namespace MonopoleA3

noncomputable section

/-- `L = 1 + e`. -/
def L (e : ℝ) : ℝ := 1 + e

/-- `D = L^2 + L(t+e) + (t+e)^2`. -/
def D (e t : ℝ) : ℝ := L e ^ 2 + L e * (t + e) + (t + e) ^ 2

/-- `R = 9t(t+e)/D`, the round-frame radial entry of `4g`. -/
def R (e t : ℝ) : ℝ := 9 * t * (t + e) / D e t

/-- `S = D/L^3`, the reduced round-frame azimuthal entry of `4g`. -/
def S (e t : ℝ) : ℝ := D e t / (L e) ^ 3

/-- The round-frame radial entry of `g = (4g)/4`. -/
def gR (e t : ℝ) : ℝ := R e t / 4

/-- The round-frame azimuthal entry of `g = (4g)/4`. -/
def gS (e t : ℝ) : ℝ := S e t / 4

/-- `u = 1 - t`, the nonnegative complementary endpoint variable. -/
def u (t : ℝ) : ℝ := 1 - t

/-- Positive part of the cleared `R` upper numerator. -/
def PRp (e t : ℝ) : ℝ :=
  12 * e ^ 2 * t ^ 2 + 3 * e ^ 2 * t + 3 * e ^ 2 + 9 * e * t ^ 3 +
    21 * e * t ^ 2 + 3 * e * t + 3 * e + t ^ 4 + 8 * t ^ 3 + 9 * t ^ 2

/-- Positive part of the cleared `R` lower numerator. -/
def PRm (e t : ℝ) : ℝ :=
  6 * e ^ 2 * t + 3 * e ^ 2 + 3 * e * t ^ 2 + 12 * e * t + 3 * e + 6 * t + 1

/-- Positive part of the cleared `S` upper numerator. -/
def PSp (e t : ℝ) : ℝ :=
  e ^ 2 * t ^ 2 + e ^ 2 * t + 4 * e ^ 2 + 3 * e * t ^ 2 + 3 * e * t + 6 * e +
    3 * t ^ 2 + 3

/-- Positive part of the cleared `S` lower numerator. -/
def PSm (e t : ℝ) : ℝ :=
  e ^ 2 * t + 2 * e ^ 2 + 3 * e * t + 6 * e + 3 * t + 3

theorem L_pos {e : ℝ} (he : 0 < e) : 0 < L e := by
  unfold L
  linarith

theorem u_nonneg {t : ℝ} (ht : t ≤ 1) : 0 ≤ u t := by
  unfold u
  linarith

theorem D_pos {e t : ℝ} (he : 0 < e) (ht : 0 ≤ t) : 0 < D e t := by
  unfold D
  have hL : 0 < L e := L_pos he
  have ha : 0 < t + e := by linarith
  have h1 : 0 < (L e) ^ 2 := pow_pos hL 2
  have h2 : 0 < L e * (t + e) := mul_pos hL ha
  have h3 : 0 < (t + e) ^ 2 := pow_pos ha 2
  linarith

theorem D0_pos {t : ℝ} (ht : 0 ≤ t) : 0 < D 0 t := by
  unfold D L
  nlinarith [sq_nonneg t, ht]

theorem PRp_nonneg {e t : ℝ} (he : 0 < e) (ht : 0 ≤ t) : 0 ≤ PRp e t := by
  unfold PRp
  positivity

theorem PRm_nonneg {e t : ℝ} (he : 0 < e) (ht : 0 ≤ t) : 0 ≤ PRm e t := by
  unfold PRm
  positivity

theorem PSp_nonneg {e t : ℝ} (he : 0 < e) (ht : 0 ≤ t) : 0 ≤ PSp e t := by
  unfold PSp
  positivity

theorem PSm_nonneg {e t : ℝ} (he : 0 < e) (ht : 0 ≤ t) : 0 ≤ PSm e t := by
  unfold PSm
  positivity

/-- The cleared `R` upper numerator: `3e*(PRp + u)`. -/
theorem R_num_upper (e t : ℝ) :
    3 * e * D e t * D 0 t - 9 * L e * t * ((t + e) * D 0 t - t * D e t) =
      3 * e * (PRp e t + u t) := by
  unfold D L PRp u
  ring

/-- The cleared `R` lower numerator: `3e*(1-t)*(PRm + t^2*(2+u))`. -/
theorem R_num_lower (e t : ℝ) :
    3 * e * D e t * D 0 t + 9 * L e * t * ((t + e) * D 0 t - t * D e t) =
      3 * e * (1 - t) * (PRm e t + t ^ 2 * (2 + u t)) := by
  unfold D L PRm u
  ring

/-- The cleared `S` upper numerator: `e*PSp`. -/
theorem S_num_upper (e t : ℝ) :
    3 * e * (L e) ^ 2 - (D e t - (L e) ^ 3 * D 0 t) = e * PSp e t := by
  unfold D L PSp
  ring

/-- The cleared `S` lower numerator: `e*(1-t)*PSm`. -/
theorem S_num_lower (e t : ℝ) :
    3 * e * (L e) ^ 2 + (D e t - (L e) ^ 3 * D 0 t) =
      e * (1 - t) * PSm e t := by
  unfold D L PSm
  ring

/-- First slack: `3e/L - (R(e,t) - R(0,t)) >= 0`. -/
theorem R_upper_slack {e t : ℝ} (he : 0 < e) (ht0 : 0 ≤ t) (ht1 : t ≤ 1) :
    0 ≤ 3 * e / L e - (R e t - R 0 t) := by
  have hL : 0 < L e := L_pos he
  have hD : 0 < D e t := D_pos he ht0
  have hD0 : 0 < D 0 t := D0_pos ht0
  have hnum : 0 ≤
      3 * e * D e t * D 0 t - 9 * L e * t * ((t + e) * D 0 t - t * D e t) := by
    rw [R_num_upper e t]
    have hu : 0 ≤ u t := u_nonneg ht1
    have hp : 0 ≤ PRp e t := PRp_nonneg he ht0
    have h3e : 0 ≤ 3 * e := by positivity
    exact mul_nonneg h3e (add_nonneg hp hu)
  have hEq : 3 * e / L e - (R e t - R 0 t) =
      (3 * e * D e t * D 0 t - 9 * L e * t * ((t + e) * D 0 t - t * D e t)) /
        (L e * D e t * D 0 t) := by
    unfold R
    field_simp [hL.ne', hD.ne', hD0.ne']
    ring
  rw [hEq]
  exact div_nonneg hnum (le_of_lt (mul_pos (mul_pos hL hD) hD0))

/-- Second slack: `3e/L + (R(e,t) - R(0,t)) >= 0`. -/
theorem R_lower_slack {e t : ℝ} (he : 0 < e) (ht0 : 0 ≤ t) (ht1 : t ≤ 1) :
    0 ≤ 3 * e / L e + (R e t - R 0 t) := by
  have hL : 0 < L e := L_pos he
  have hD : 0 < D e t := D_pos he ht0
  have hD0 : 0 < D 0 t := D0_pos ht0
  have hnum : 0 ≤
      3 * e * D e t * D 0 t + 9 * L e * t * ((t + e) * D 0 t - t * D e t) := by
    rw [R_num_lower e t]
    have hu : 0 ≤ u t := u_nonneg ht1
    have hp : 0 ≤ PRm e t := PRm_nonneg he ht0
    have ht2 : 0 ≤ t ^ 2 := sq_nonneg t
    have h2u : 0 ≤ 2 + u t := by linarith
    have hsum : 0 ≤ PRm e t + t ^ 2 * (2 + u t) :=
      add_nonneg hp (mul_nonneg ht2 h2u)
    have h1t : 0 ≤ 1 - t := by linarith
    have h3e : 0 ≤ 3 * e := by positivity
    exact mul_nonneg (mul_nonneg h3e h1t) hsum
  have hEq : 3 * e / L e + (R e t - R 0 t) =
      (3 * e * D e t * D 0 t + 9 * L e * t * ((t + e) * D 0 t - t * D e t)) /
        (L e * D e t * D 0 t) := by
    unfold R
    field_simp [hL.ne', hD.ne', hD0.ne']
    ring
  rw [hEq]
  exact div_nonneg hnum (le_of_lt (mul_pos (mul_pos hL hD) hD0))

/-- Third slack: `3e/L - (S(e,t) - S(0,t)) >= 0`. -/
theorem S_upper_slack {e t : ℝ} (he : 0 < e) (ht0 : 0 ≤ t) (ht1 : t ≤ 1) :
    0 ≤ 3 * e / L e - (S e t - S 0 t) := by
  have hL : 0 < L e := L_pos he
  have hnum : 0 ≤ 3 * e * (L e) ^ 2 - (D e t - (L e) ^ 3 * D 0 t) := by
    rw [S_num_upper e t]
    have hp : 0 ≤ PSp e t := PSp_nonneg he ht0
    have he0 : 0 ≤ e := le_of_lt he
    exact mul_nonneg he0 hp
  have hEq : 3 * e / L e - (S e t - S 0 t) =
      (3 * e * (L e) ^ 2 - (D e t - (L e) ^ 3 * D 0 t)) / (L e) ^ 3 := by
    unfold S D L
    field_simp [hL.ne']
    ring
  rw [hEq]
  exact div_nonneg hnum (le_of_lt (pow_pos hL 3))

/-- Fourth slack: `3e/L + (S(e,t) - S(0,t)) >= 0`. -/
theorem S_lower_slack {e t : ℝ} (he : 0 < e) (ht0 : 0 ≤ t) (ht1 : t ≤ 1) :
    0 ≤ 3 * e / L e + (S e t - S 0 t) := by
  have hL : 0 < L e := L_pos he
  have hnum : 0 ≤ 3 * e * (L e) ^ 2 + (D e t - (L e) ^ 3 * D 0 t) := by
    rw [S_num_lower e t]
    have hp : 0 ≤ PSm e t := PSm_nonneg he ht0
    have h1t : 0 ≤ 1 - t := by linarith
    have he0 : 0 ≤ e := le_of_lt he
    exact mul_nonneg (mul_nonneg he0 h1t) hp
  have hEq : 3 * e / L e + (S e t - S 0 t) =
      (3 * e * (L e) ^ 2 + (D e t - (L e) ^ 3 * D 0 t)) / (L e) ^ 3 := by
    unfold S D L
    field_simp [hL.ne']
    ring
  rw [hEq]
  exact div_nonneg hnum (le_of_lt (pow_pos hL 3))

/-- The `4g` radial difference bound. -/
theorem R_diff_abs_le {e t : ℝ} (he : 0 < e) (ht0 : 0 ≤ t) (ht1 : t ≤ 1) :
    |R e t - R 0 t| ≤ 3 * e / L e := by
  rw [abs_le]
  constructor
  · have h := R_lower_slack (e := e) (t := t) he ht0 ht1
    linarith
  · have h := R_upper_slack (e := e) (t := t) he ht0 ht1
    linarith

/-- The `4g` angular difference bound. -/
theorem S_diff_abs_le {e t : ℝ} (he : 0 < e) (ht0 : 0 ≤ t) (ht1 : t ≤ 1) :
    |S e t - S 0 t| ≤ 3 * e / L e := by
  rw [abs_le]
  constructor
  · have h := S_lower_slack (e := e) (t := t) he ht0 ht1
    linarith
  · have h := S_upper_slack (e := e) (t := t) he ht0 ht1
    linarith

/-- The `g` radial difference bound: factor `1/4`. -/
theorem gR_diff_abs_le {e t : ℝ} (he : 0 < e) (ht0 : 0 ≤ t) (ht1 : t ≤ 1) :
    |gR e t - gR 0 t| ≤ 3 * e / (4 * L e) := by
  unfold gR
  have h := R_diff_abs_le (e := e) (t := t) he ht0 ht1
  have hEq : R e t / 4 - R 0 t / 4 = (R e t - R 0 t) / 4 := by ring
  rw [hEq, abs_div]
  norm_num
  have hL : 0 < L e := L_pos he
  have h4 : (3 * e / L e) / 4 = 3 * e / (4 * L e) := by
    field_simp [hL.ne']
  linarith

/-- The `g` angular difference bound: factor `1/4`. -/
theorem gS_diff_abs_le {e t : ℝ} (he : 0 < e) (ht0 : 0 ≤ t) (ht1 : t ≤ 1) :
    |gS e t - gS 0 t| ≤ 3 * e / (4 * L e) := by
  unfold gS
  have h := S_diff_abs_le (e := e) (t := t) he ht0 ht1
  have hEq : S e t / 4 - S 0 t / 4 = (S e t - S 0 t) / 4 := by ring
  rw [hEq, abs_div]
  norm_num
  have hL : 0 < L e := L_pos he
  have h4 : (3 * e / L e) / 4 = 3 * e / (4 * L e) := by
    field_simp [hL.ne']
  linarith

theorem R_zero_one : R 0 1 = 3 := by
  unfold R D L
  norm_num

theorem R_one_one {e : ℝ} (he : 0 < e) : R e 1 = 3 / L e := by
  unfold R D L
  have h : (1 + e) ≠ 0 := by linarith
  field_simp [h]
  ring

theorem S_zero_one : S 0 1 = 3 := by
  unfold S D L
  norm_num

theorem S_one_one {e : ℝ} (he : 0 < e) : S e 1 = 3 / L e := by
  unfold S D L
  have h : (1 + e) ≠ 0 := by linarith
  field_simp [h]
  ring

/-- Equality at `t = 1`, `4g` radial. -/
theorem R_diff_attained {e : ℝ} (he : 0 < e) :
    |R e 1 - R 0 1| = 3 * e / L e := by
  rw [R_zero_one, R_one_one he]
  have hdiff : (3 : ℝ) / L e - 3 = -(3 * e / L e) := by
    unfold L
    have h : (1 + e) ≠ 0 := by linarith
    field_simp [h]
    ring
  rw [hdiff, abs_neg]
  have hL : 0 < L e := L_pos he
  have h3e : 0 ≤ 3 * e := by positivity
  have hnonneg : 0 ≤ 3 * e / L e := div_nonneg h3e (le_of_lt hL)
  rw [abs_of_nonneg hnonneg]

/-- Equality at `t = 1`, `4g` angular. -/
theorem S_diff_attained {e : ℝ} (he : 0 < e) :
    |S e 1 - S 0 1| = 3 * e / L e := by
  rw [S_zero_one, S_one_one he]
  have hdiff : (3 : ℝ) / L e - 3 = -(3 * e / L e) := by
    unfold L
    have h : (1 + e) ≠ 0 := by linarith
    field_simp [h]
    ring
  rw [hdiff, abs_neg]
  have hL : 0 < L e := L_pos he
  have h3e : 0 ≤ 3 * e := by positivity
  have hnonneg : 0 ≤ 3 * e / L e := div_nonneg h3e (le_of_lt hL)
  rw [abs_of_nonneg hnonneg]

/-- Equality at `t = 1`, `g` radial: factor `1/4`. -/
theorem gR_diff_attained {e : ℝ} (he : 0 < e) :
    |gR e 1 - gR 0 1| = 3 * e / (4 * L e) := by
  unfold gR
  rw [show R e 1 / 4 - R 0 1 / 4 = (R e 1 - R 0 1) / 4 by ring]
  rw [abs_div]
  norm_num
  rw [R_diff_attained he]
  have hL : 0 < L e := L_pos he
  field_simp [hL.ne']

/-- Equality at `t = 1`, `g` angular: factor `1/4`. -/
theorem gS_diff_attained {e : ℝ} (he : 0 < e) :
    |gS e 1 - gS 0 1| = 3 * e / (4 * L e) := by
  unfold gS
  rw [show S e 1 / 4 - S 0 1 / 4 = (S e 1 - S 0 1) / 4 by ring]
  rw [abs_div]
  norm_num
  rw [S_diff_attained he]
  have hL : 0 < L e := L_pos he
  field_simp [hL.ne']

#check @R_upper_slack
#check @R_lower_slack
#check @S_upper_slack
#check @S_lower_slack
#check @R_diff_abs_le
#check @S_diff_abs_le
#check @gR_diff_abs_le
#check @gS_diff_abs_le
#check @R_diff_attained
#check @S_diff_attained
#check @gR_diff_attained
#check @gS_diff_attained

#print axioms R_upper_slack
#print axioms R_lower_slack
#print axioms S_upper_slack
#print axioms S_lower_slack
#print axioms R_diff_abs_le
#print axioms S_diff_abs_le
#print axioms gR_diff_abs_le
#print axioms gS_diff_abs_le
#print axioms R_diff_attained
#print axioms S_diff_attained
#print axioms gR_diff_attained
#print axioms gS_diff_attained

end

end MonopoleA3
