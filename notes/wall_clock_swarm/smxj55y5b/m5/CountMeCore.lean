import Mathlib

/-!
Small kernel-checked algebraic cores for the Count-Me-as-One audit.
The topology (meridian disk intersection and knot Seifert surfaces) is proved
separately in the report; these declarations do not pretend to formalize it.
-/

/-- The determinant-transport phase for an arbitrary integer linking number. -/
noncomputable def phaseZ (n : ℤ) : ℂ := (-1 : ℂ) ^ n

/-- The sign forgets every even change in linking number. -/
theorem phaseZ_add_two_mul (n k : ℤ) : phaseZ (n + 2*k) = phaseZ n := by
  unfold phaseZ
  rw [zpow_add₀ (by norm_num : (-1 : ℂ) ≠ 0), zpow_mul]
  norm_num

/-- Meridian determinant phase, in the orientation with linking number +1. -/
theorem meridian_determinant_phase : phaseZ 1 = -1 := by
  norm_num [phaseZ]

/-- Full transport is negative only for even frame winding. -/
theorem meridian_full_phase_even_frame : phaseZ (0 + 1) = -1 := by
  norm_num [phaseZ]

theorem meridian_full_phase_odd_frame : phaseZ (1 + 1) = 1 := by
  norm_num [phaseZ]

/-- Reversing orientation changes an odd linking number's sign, not its phase. -/
theorem reverse_meridian_determinant_phase : phaseZ (-1) = -1 := by
  norm_num [phaseZ]

/-- The two-by-two Pauli matrices used in the explicit torus Fourier block. -/
def s1 : Matrix (Fin 2) (Fin 2) ℝ := !![0, 1; 1, 0]
def s3 : Matrix (Fin 2) (Fin 2) ℝ := !![1, 0; 0, -1]

/-- Chirality of the full one-parameter crossing, not just its central matrix. -/
theorem chiral_along_whole_path (t : ℝ) :
    s3 * (t • s1) + (t • s1) * s3 = 0 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [s1, s3, Matrix.mul_apply, Fin.sum_univ_two] <;> ring

/-- The signed contributions of the two analytic eigenbranches cancel exactly. -/
theorem paired_crossing_net_flow : (1 : ℤ) + (-1) = 0 := by
  norm_num

/-- A single upward crossing and its time reversal have opposite counts. -/
theorem single_crossing_reversal : (1 : ℤ) ≠ -1 := by
  norm_num

#print axioms phaseZ_add_two_mul
#print axioms meridian_determinant_phase
#print axioms meridian_full_phase_even_frame
#print axioms meridian_full_phase_odd_frame
#print axioms reverse_meridian_determinant_phase
#print axioms chiral_along_whole_path
#print axioms paired_crossing_net_flow
#print axioms single_crossing_reversal
