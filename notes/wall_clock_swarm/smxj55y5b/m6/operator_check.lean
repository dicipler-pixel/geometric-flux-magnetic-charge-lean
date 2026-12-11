import Mathlib

open Matrix
open scoped Complex

noncomputable section

/-- The (m,n)=(0,0), (alpha,beta)=(1,0) Fourier block of the displayed operator. -/
def badBlock : Matrix (Fin 2) (Fin 2) ℂ := !![0, Complex.I; Complex.I, 0]

def sigma3 : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; 0, -1]

/-- Chiral anticommutation does not repair self-adjointness. -/
theorem badBlock_chiral : sigma3 * badBlock + badBlock * sigma3 = 0 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [sigma3, badBlock, Matrix.mul_apply, Fin.sum_univ_two]

/-- The displayed block is not Hermitian. -/
theorem badBlock_not_hermitian : badBlockᴴ ≠ badBlock := by
  intro h
  have h01 := congrFun (congrFun h (0 : Fin 2)) (1 : Fin 2)
  norm_num [badBlock, Matrix.conjTranspose_apply] at h01
  have him := congrArg Complex.im h01
  norm_num at him

/-- Its eigenvalues square to -1, rather than (2*pi)^2. -/
theorem badBlock_sq : badBlock * badBlock = -1 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [badBlock, Matrix.mul_apply, Fin.sum_univ_two]

/-- An explicit eigenvector with eigenvalue i. -/
theorem badBlock_has_eigenvalue_i :
    badBlock.mulVec ![1, 1] = Complex.I • ![1, 1] := by
  ext i
  fin_cases i <;>
    norm_num [badBlock, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

/-- The arithmetic behind the zero locus: m+alpha=0 forces alpha to be integral. -/
theorem integral_of_int_add_eq_zero {alpha : ℝ}
    (h : ∃ m : ℤ, (m : ℝ) + alpha = 0) : ∃ k : ℤ, alpha = (k : ℝ) := by
  obtain ⟨m, hm⟩ := h
  refine ⟨-m, ?_⟩
  push_cast
  linarith

/-- If a repaired Fourier mode is zero, both holonomies are integral.
On the holonomy torus (R/Z)^2 this is the unique class (0,0). -/
theorem zero_mode_requires_integral_holonomies {alpha beta : ℝ}
    (h : ∃ m n : ℤ, (m : ℝ) + alpha = 0 ∧ (n : ℝ) + beta = 0) :
    (∃ k : ℤ, alpha = (k : ℝ)) ∧ (∃ l : ℤ, beta = (l : ℝ)) := by
  obtain ⟨m, n, hm, hn⟩ := h
  exact ⟨integral_of_int_add_eq_zero ⟨m, hm⟩,
    integral_of_int_add_eq_zero ⟨n, hn⟩⟩

#print axioms badBlock_chiral
#print axioms badBlock_not_hermitian
#print axioms badBlock_sq
#print axioms badBlock_has_eigenvalue_i
#print axioms zero_mode_requires_integral_holonomies
