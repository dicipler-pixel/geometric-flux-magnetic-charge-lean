import Mathlib

open Real

namespace FlatTorusQ1

/-- The radial part of the spectrum stated in the programme. -/
noncomputable def radius (m n : ℤ) (a b : ℝ) : ℝ :=
  Real.sqrt (((m : ℝ) + a)^2 + ((n : ℝ) + b)^2)

noncomputable def eigPlus (m n : ℤ) (a b : ℝ) : ℝ :=
  2 * Real.pi * radius m n a b

noncomputable def eigMinus (m n : ℤ) (a b : ℝ) : ℝ :=
  -eigPlus m n a b

lemma radius_nonneg (m n : ℤ) (a b : ℝ) : 0 ≤ radius m n a b := by
  exact Real.sqrt_nonneg _

lemma eigPlus_nonneg (m n : ℤ) (a b : ℝ) : 0 ≤ eigPlus m n a b := by
  unfold eigPlus
  exact mul_nonneg (mul_nonneg (by norm_num) Real.pi_pos.le) (radius_nonneg m n a b)

lemma eigMinus_nonpos (m n : ℤ) (a b : ℝ) : eigMinus m n a b ≤ 0 := by
  unfold eigMinus
  linarith [eigPlus_nonneg m n a b]

/-- The programme's two labels are an exact sign pair, not two unrelated lists. -/
lemma eigMinus_eq_neg (m n : ℤ) (a b : ℝ) :
    eigMinus m n a b = -eigPlus m n a b := rfl

lemma radius_eq_zero_iff (m n : ℤ) (a b : ℝ) :
    radius m n a b = 0 ↔ (m : ℝ) + a = 0 ∧ (n : ℝ) + b = 0 := by
  have hs : 0 ≤ ((m : ℝ) + a)^2 + ((n : ℝ) + b)^2 := by positivity
  constructor
  · intro h
    have hsq : ((m : ℝ) + a)^2 + ((n : ℝ) + b)^2 = 0 := by
      calc
        ((m : ℝ) + a)^2 + ((n : ℝ) + b)^2 = (radius m n a b)^2 :=
          (Real.sq_sqrt hs).symm
        _ = 0 := by rw [h]; ring
    constructor <;> nlinarith [sq_nonneg ((m : ℝ) + a), sq_nonneg ((n : ℝ) + b)]
  · rintro ⟨hm, hn⟩
    simp [radius, hm, hn]

/-- A holonomy has a zero mode iff both coordinates are integral. -/
def ZeroSet (a b : ℝ) : Prop := ∃ m n : ℤ, radius m n a b = 0

theorem zeroSet_iff_integers (a b : ℝ) :
    ZeroSet a b ↔ ∃ p q : ℤ, a = (p : ℝ) ∧ b = (q : ℝ) := by
  constructor
  · rintro ⟨m, n, h⟩
    have hz := (radius_eq_zero_iff m n a b).mp h
    refine ⟨-m, -n, ?_, ?_⟩ <;> push_cast <;> linarith [hz.1, hz.2]
  · rintro ⟨p, q, rfl, rfl⟩
    refine ⟨-p, -q, (radius_eq_zero_iff (-p) (-q) (p : ℝ) (q : ℝ)).mpr ?_⟩
    constructor <;> push_cast <;> ring

lemma eigPlus_ne_zero {m n : ℤ} {a b : ℝ} (h : radius m n a b ≠ 0) :
    eigPlus m n a b ≠ 0 :=
  mul_ne_zero (mul_ne_zero (by norm_num) Real.pi_ne_zero) h

lemma eigMinus_ne_zero {m n : ℤ} {a b : ℝ} (h : radius m n a b ≠ 0) :
    eigMinus m n a b ≠ 0 :=
  neg_ne_zero.mpr (eigPlus_ne_zero h)

/-- Off the zero set neither signed label can vanish, so neither can change sign. -/
theorem signed_labels_cannot_cross {A B : ℝ → ℝ}
    (h : ∀ t, ¬ ZeroSet (A t) (B t)) (t : ℝ) (m n : ℤ) :
    eigPlus m n (A t) (B t) ≠ 0 ∧ eigMinus m n (A t) (B t) ≠ 0 := by
  have hr : radius m n (A t) (B t) ≠ 0 := by
    intro hz
    exact h t ⟨m, n, hz⟩
  exact ⟨eigPlus_ne_zero hr, eigMinus_ne_zero hr⟩

/-- At equal absolute magnitude, the two eta summands cancel exactly. -/
lemma eta_pair_cancels (x w : ℝ) :
    Real.sign x * w + Real.sign (-x) * w = 0 := by
  rw [Real.sign_neg]
  ring

/-- On the fundamental unit square the only zero-mode holonomy is the origin. -/
theorem zeroSet_on_unit_square {a b : ℝ}
    (ha0 : 0 ≤ a) (ha1 : a < 1) (hb0 : 0 ≤ b) (hb1 : b < 1)
    (h : ZeroSet a b) : a = 0 ∧ b = 0 := by
  obtain ⟨p, q, hp, hq⟩ := (zeroSet_iff_integers a b).mp h
  have hp0r : (0 : ℝ) ≤ (p : ℝ) := by rw [← hp]; exact ha0
  have hp1r : (p : ℝ) < 1 := by rw [← hp]; exact ha1
  have hq0r : (0 : ℝ) ≤ (q : ℝ) := by rw [← hq]; exact hb0
  have hq1r : (q : ℝ) < 1 := by rw [← hq]; exact hb1
  have hp0 : 0 ≤ p := by exact_mod_cast hp0r
  have hp1 : p < 1 := by exact_mod_cast hp1r
  have hq0 : 0 ≤ q := by exact_mod_cast hq0r
  have hq1 : q < 1 := by exact_mod_cast hq1r
  have hpz : p = 0 := by omega
  have hqz : q = 0 := by omega
  constructor <;> simp [hp, hq, hpz, hqz]

end FlatTorusQ1
