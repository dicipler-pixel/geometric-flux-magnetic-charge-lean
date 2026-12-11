import Mathlib

open Real

noncomputable section

namespace WallClock

/-- Laps per second for transport at speed `v` around length `L`. -/
def lapsPerSecond (v L : ℝ) : ℝ := v / L

/-- Signed spectral-flow winding `q` times the number of driven cycles per second. -/
def sfRate (q : ℤ) (ν : ℝ) : ℝ := (q : ℝ) * ν

/-- Unsigned event count `N` times the number of driven cycles per second. -/
def eventRate (N : ℕ) (ν : ℝ) : ℝ := (N : ℝ) * ν

/-- For transport drive, wall/SF counting and the well formula differ only by `q`. -/
theorem sfRate_transport (q : ℤ) (v L : ℝ) :
    sfRate q (lapsPerSecond v L) = (q : ℝ) * (v / L) := rfl

/-- At fixed `q` and `v`, doubling loop length halves the wall/SF line rate. -/
theorem sfRate_double_length (q : ℤ) (v L : ℝ) (hL : L ≠ 0) :
    sfRate q (lapsPerSecond v (2 * L)) = sfRate q (lapsPerSecond v L) / 2 := by
  simp only [sfRate, lapsPerSecond]
  field_simp

/-- With unit winding, the wall/SF formula is exactly the well formula. -/
theorem sfRate_one_eq_well (v L : ℝ) :
    sfRate 1 (lapsPerSecond v L) = lapsPerSecond v L := by
  simp [sfRate]

/-- A constant two-arm intensity record, used for static open or closed DC paths. -/
def staticRecord (A B φ : ℝ) (_t : ℝ) : ℝ := A + B * cos φ

theorem staticRecord_independent_of_time (A B φ t : ℝ) :
    staticRecord A B φ t = staticRecord A B φ 0 := rfl

/-- Spectral flow is signed whereas an event count is unsigned: these are not the same rate. -/
example : |(-1 : ℤ) + 1 + 1| = 1 ∧ |-1| + |1| + |1| = 3 := by norm_num
example : |(-1 : ℤ) + 1| = 0 ∧ |-1| + |1| = 2 := by norm_num

end WallClock
#print axioms WallClock.sfRate_transport
#print axioms WallClock.sfRate_double_length
#print axioms WallClock.sfRate_one_eq_well
#print axioms WallClock.staticRecord_independent_of_time
