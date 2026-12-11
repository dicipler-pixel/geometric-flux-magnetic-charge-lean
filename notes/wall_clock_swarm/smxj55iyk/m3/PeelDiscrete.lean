import Mathlib

open Set Topology

/-- Any integer-valued quantity varying continuously over the whole real-boost
parameter interval is constant.  This does not rule out a discrete Jordan type
at an isolated wall; it rules out reading such a continuous quantity as a
nonconstant ladder without extra discontinuous/index input. -/
theorem no_nonconstant_integer_rung_on_peel_interval
    {f : ℝ → ℤ}
    (hf : ContinuousOn f (Set.Ioo (-1 / 2) (1 / 2)))
    {x y : ℝ}
    (hx : x ∈ Set.Ioo (-1 / 2) (1 / 2))
    (hy : y ∈ Set.Ioo (-1 / 2) (1 / 2)) : f x = f y :=
  isPreconnected_Ioo.constant hf hx hy

#print axioms no_nonconstant_integer_rung_on_peel_interval
