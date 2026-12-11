import Mathlib

open Matrix
open Complex

noncomputable section

/-- The Fourier symbol of the operator exactly as printed, with
`A = α + 2π i m` and `B = β + 2π i n`. -/
def lit (a b : ℂ) : Matrix (Fin 2) (Fin 2) ℂ :=
  !![0, I * a + b; I * a - b, 0]

/-- The self-adjoint symbol after the standard repair. Here `u,v` are
real and equal to `2π(m+α), 2π(n+β)` on a Fourier mode. -/
def corr (u v : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  !![0, (u : ℂ) - I * (v : ℂ); (u : ℂ) + I * (v : ℂ), 0]

lemma lit_sq (a b : ℂ) :
    lit a b * lit a b = -(a ^ 2 + b ^ 2) • (1 : Matrix (Fin 2) (Fin 2) ℂ) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [lit, Matrix.mul_apply, Fin.sum_univ_two] <;> ring_nf <;>
    simp [Complex.I_sq]

lemma lit_hermitian_iff (a b : ℂ) :
    (lit a b)ᴴ = lit a b ↔ a.re = 0 ∧ b.re = 0 := by
  constructor
  · intro h
    have h01 := congrFun (congrFun h (0 : Fin 2)) (1 : Fin 2)
    have hr := congrArg Complex.re h01
    have hi := congrArg Complex.im h01
    simp [lit, Matrix.conjTranspose_apply, Complex.sub_re, Complex.sub_im,
      Complex.add_re, Complex.add_im, Complex.mul_re, Complex.mul_im] at hr hi
    exact ⟨by linarith, by linarith⟩
  · rintro ⟨ha, hb⟩
    have ha' : a = I * (a.im : ℂ) := by
      apply Complex.ext <;> simp [ha]
    have hb' : b = I * (b.im : ℂ) := by
      apply Complex.ext <;> simp [hb]
    rw [ha', hb']
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [lit, Matrix.conjTranspose_apply] <;> ring

lemma corr_hermitian (u v : ℝ) : (corr u v)ᴴ = corr u v := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [corr, Matrix.conjTranspose_apply] <;> ring

lemma corr_sq (u v : ℝ) :
    corr u v * corr u v = (((u : ℂ) ^ 2 + (v : ℂ) ^ 2)) •
      (1 : Matrix (Fin 2) (Fin 2) ℂ) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [corr, Matrix.mul_apply, Fin.sum_univ_two] <;> ring_nf <;>
    simp [Complex.I_sq]

/-- A completely explicit counterexample to self-adjointness of the
literal operator at any nonzero real α (already in the zero Fourier mode). -/
lemma literal_zero_mode_not_hermitian {α : ℝ} (hα : α ≠ 0) :
    (lit (α : ℂ) 0)ᴴ ≠ lit (α : ℂ) 0 := by
  intro h
  have hz := (lit_hermitian_iff (α : ℂ) 0).mp h
  exact hα hz.1

#print axioms lit_sq
#print axioms lit_hermitian_iff
#print axioms corr_hermitian
#print axioms corr_sq
#print axioms literal_zero_mode_not_hermitian
