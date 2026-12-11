import Mathlib

open scoped Matrix BigOperators Complex

noncomputable section

namespace TorusDiracAudit

/-- The constant Fourier block of the operator printed in the source. -/
def constantBlock (a b : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  !![0, (b : ℂ) + Complex.I * a;
     Complex.I * a - (b : ℂ), 0]

/-- The block of i σ₁ (∂x + 2πiα) + i σ₂ (∂y + 2πiβ), after
removing its positive factor 2π and writing x=m+α, y=n+β. -/
def repairedBlock (x y : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  !![0, -(x : ℂ) + Complex.I * y;
     -(x : ℂ) - Complex.I * y, 0]

/-- In particular the printed operator cannot be self-adjoint at a
nonzero real holonomy: its constant block is skew-adjoint. -/
theorem constantBlock_conjTranspose (a b : ℝ) :
    (constantBlock a b).conjTranspose = -constantBlock a b := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [constantBlock, Matrix.conjTranspose_apply] <;> ring

/-- The missing i in the connection repairs self-adjointness. -/
theorem repairedBlock_conjTranspose (x y : ℝ) :
    (repairedBlock x y).conjTranspose = repairedBlock x y := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [repairedBlock, Matrix.conjTranspose_apply] <;> ring

/-- Exact symmetric spectrum: the two eigenvalues square to x²+y². -/
theorem repairedBlock_sq (x y : ℝ) :
    repairedBlock x y * repairedBlock x y =
      (((x ^ 2 + y ^ 2 : ℝ) : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [repairedBlock, Matrix.mul_apply, Fin.sum_univ_two] <;>
    ring_nf <;> simp [Complex.I_sq]

/-- Along α=t, β=0, one analytic eigenbranch has eigenvalue -2πt. -/
theorem path_eigenbranch_neg (t : ℝ) :
    repairedBlock (2 * Real.pi * t) 0 *ᵥ (![1, 1] : Fin 2 → ℂ) =
      (((-(2 * Real.pi * t) : ℝ) : ℂ) • ![1, 1]) := by
  ext i
  fin_cases i <;>
    simp [repairedBlock, Matrix.mulVec, dotProduct, Fin.sum_univ_two] <;> ring

/-- The other analytic eigenbranch has eigenvalue +2πt, so their signed
zero-crossing slopes cancel. -/
theorem path_eigenbranch_pos (t : ℝ) :
    repairedBlock (2 * Real.pi * t) 0 *ᵥ (![1, -1] : Fin 2 → ℂ) =
      (((2 * Real.pi * t : ℝ) : ℂ) • ![1, -1]) := by
  ext i
  fin_cases i <;>
    simp [repairedBlock, Matrix.mulVec, dotProduct, Fin.sum_univ_two] <;> ring

end TorusDiracAudit
