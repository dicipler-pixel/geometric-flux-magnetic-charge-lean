import Mathlib

open scoped Real

/-!
The advertised spectrum as a function of boundary holonomy, decorated by
arbitrary data describing a knot interior. The point of the theorem is that
`interior` can even change its type without affecting any spectral value.
-/

structure DecoratedBoundary (K : Type) where
  interior : K
  alpha : ℝ
  beta : ℝ

noncomputable def radius {K : Type} (d : DecoratedBoundary K) (m n : ℤ) : ℝ :=
  Real.sqrt (((m : ℝ) + d.alpha) ^ 2 + ((n : ℝ) + d.beta) ^ 2)

noncomputable def SignedSpectrum {K : Type} (d : DecoratedBoundary K) : Set ℝ :=
  {x | ∃ (m n : ℤ),
    x = 2 * Real.pi * radius d m n ∨ x = -(2 * Real.pi * radius d m n)}

/-- Equal holonomies give literally equal signed spectra, irrespective of the
knot/interior decorations. -/
theorem signedSpectrum_eq_of_holonomy_eq
    {K L : Type} (d : DecoratedBoundary K) (e : DecoratedBoundary L)
    (ha : d.alpha = e.alpha) (hb : d.beta = e.beta) :
    SignedSpectrum d = SignedSpectrum e := by
  ext x
  simp only [SignedSpectrum, Set.mem_setOf_eq, radius, ha, hb]

/-- The concrete CN-decorated trefoil/figure-eight comparison. -/
theorem cn3_cn4_same_signed_spectrum (a b : ℝ) :
    SignedSpectrum (⟨3, a, b⟩ : DecoratedBoundary ℕ) =
      SignedSpectrum (⟨4, a, b⟩ : DecoratedBoundary ℕ) := by
  apply signedSpectrum_eq_of_holonomy_eq <;> rfl
