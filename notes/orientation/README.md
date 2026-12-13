# What the two-level metric determines

The entire metric of an analytic two-level family on the sphere fixes the absolute flux. At a particular analytic metric that loses rank on the equator, arbitrarily small errors can change that answer from one to zero. The energy gap stays open.

1. [The smooth fold](Fold.md) gives an exact equal-metric pair. This construction does not meet the analytic hypothesis.
2. [The analytic construction](Builder.md) fixes one analytic reference and exhibits a sequence with different absolute flux. It also gives a different, finite-query obstruction for exact projector jets.
3. [The regularity review](Critic.md) finds the old fourth-derivative failure and states sufficient regularity conditions for stability. The fourth derivative in the old example remains 54 even as the metric error tends to zero.
4. [Sampling](../sampling) gives a sufficient angular accuracy and mesh condition when there is a certified global derivative bound.

## The part that can be checked algebraically

With $t=z^2$ and $e>0$, the two eigenvalues of the difference in the round frame are $(R_e-R_0)/4$ and $(S_e-S_0)/4$. Each has absolute value at most $3e/[4(1+e)]$ for $0\le t\le1$. Both attain that magnitude at $t=1$. This gives the exact supremum in the operator norm. The derivation of these coefficients from the sphere maps is in Builder.md.

The initial automated review bounded the coefficients separately. This left their **difference** unproved. The corrected [Sharp.lean](Sharp.lean) proves both sides of both differences including the quarter factor and endpoint equality. Its two quantities are entries in a round orthonormal frame. The comments using coordinate labels in the original file should be read in this sense. The earlier session filenames in its header refer to preliminary work superseded for this calculation. The file contains no sphere, degree, bundle or physical charge theorem.

The source above is the original Open Math output from this project. The [log](sharp-lean.log) records its Lean 4.35.0 check with one unused-variable warning and 12 axiom reports. Source SHA-256 is `6a3238ebaf4d0191774dcec927d8f08514e6987c9e6ab84ee14eca18fba94ac8`. The [separate integration commit](https://github.com/dicipler-pixel/geometric-flux-magnetic-charge-lean/commit/aa57196d59e36ea3a1473ca000efae463b328c8e) adjusts only comments in this proof, adds two deliberately false half-bounds and registers 28 adjacent declarations for the repository’s Lean 4.34.1 check. The ordinary build on this notes branch does not compile notes.

## Replay

Run `python Fold.py`, `python BuilderCheck.py`, `python critic_check.py` and `python slacks.py`. The last one independently maps the half-open unit interval to the nonnegative line and checks polynomial coefficient signs and the remaining endpoint. It also refutes both half-bounds, universal radial decrease and a larger interval. See checks.txt, BuilderCheck.txt, critic_check.txt and slacks.txt.

Research direction by Jeromie Beasley. GPT developed the comparison, corrections and independent checks. Open Math developed the Lean proof from the requested difference certificates. The earlier paper credits Jeromie Beasley, GPT and Claude.

Copyright © 2026 Jeromie Beasley. [CC BY 4.0](../../LICENSE-CC-BY-4.0.md) for prose, [MIT](../../LICENSE) for code, proofs and test records. See [licensing](../../LICENSING.md).
