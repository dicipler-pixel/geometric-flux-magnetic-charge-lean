import Mathlib

/-!
Kernel-checked arithmetic used by the transport-law audit.
This file deliberately does not formalize knots or Spin^c geometry.
`n` is an integer linking number and `w` is an integer representative of
frame winding; only their classes in `ZMod 2` enter the advertised sign.
-/

namespace TransportAudit

/-- The parity class entering a sign. -/
def bit (n : ℤ) : ZMod 2 := (n : ZMod 2)

/-- The exponent class in the advertised transport sign. -/
def transportBit (w n : ℤ) : ZMod 2 := bit w + bit n

private theorem two_zmod_two : (2 : ZMod 2) = 0 := by decide

@[simp] theorem bit_add_two (n : ℤ) : bit (n + 2) = bit n := by
  simp only [bit, Int.cast_add, Int.cast_ofNat, two_zmod_two, add_zero]

@[simp] theorem bit_neg (n : ℤ) : bit (-n) = bit n := by
  simp [bit]

@[simp] theorem transportBit_add_two (w n : ℤ) :
    transportBit w (n + 2) = transportBit w n := by
  simp [transportBit]

@[simp] theorem transportBit_reverse (w n : ℤ) :
    transportBit w (-n) = transportBit w n := by
  simp [transportBit]

/-- Reversing an oriented meridian does not change its parity. -/
theorem meridian_orientation_independent (w : ℤ) :
    transportBit w 1 = transportBit w (-1) := by
  rw [← transportBit_reverse w 1]

/-- Either orientation of a meridian gives exponent parity `w+1`. -/
theorem meridian_bit {n : ℤ} (hn : n = 1 ∨ n = -1) (w : ℤ) :
    transportBit w n = bit w + 1 := by
  rcases hn with rfl | rfl <;> simp [transportBit, bit]

/-- A change of the frame-winding representative flips the sign bit. -/
theorem frame_twist_flips (w n : ℤ) :
    transportBit (w + 1) n = transportBit w n + 1 := by
  simp only [transportBit, bit, Int.cast_add, Int.cast_one]
  ring


end TransportAudit

#print axioms TransportAudit.bit_add_two
#print axioms TransportAudit.bit_neg
#print axioms TransportAudit.transportBit_add_two
#print axioms TransportAudit.transportBit_reverse
#print axioms TransportAudit.meridian_bit
#print axioms TransportAudit.frame_twist_flips
