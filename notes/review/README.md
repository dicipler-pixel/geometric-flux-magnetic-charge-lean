# When do measurements determine geometric flux?

**Jeromie Beasley · Research record · 13 December 2026**

The same observable can answer different questions depending on dimension, regularity and sampling. The target here is normalized Berry flux on an oriented parameter sphere. No experiment identifying it with a magnetic field is supplied.

| Information available | What it fixes | Where it fails |
|---|---|---|
| Full analytic two-level metric | Absolute flux, by analytic continuation | [Near a fixed rank-losing metric](../orientation), the difference can be arbitrarily small for fluxes 1 and 0. Smooth equality alone also fails. |
| Finite oriented projector samples | [Degree with a certified mesh and angular bound](../sampling) | An analytic degree-zero map can match any finite deterministic transcript of local derivatives of the identity. |
| One three-level band metric | [A separate example has a perfect two-point discriminator](https://github.com/dicipler-pixel/geometric-flux-magnetic-charge-lean/tree/143d6b0fc2978af40d611741962b3d5f573092b0/notes/three-level) | [Even the positive half-round metric](../round-three) permits absolute fluxes 2 and 0. Two latitudes conceal the difference for every pair within either circle. |
| All labeled pair probabilities in a four-level model | [Every band metric](../four-level) | The lowest flux can be 2 or 0. An ordered triple distinguishes this particular pair. |
| Exact qubit overlap raised to an integer power | [Candidate classification](../power-kernel) using the active complex span for magnitude and one designed triangle for sign | Padding changes the ambient dimension. A fixed triangle can alias distinct charges. The proof assumes the kernel at every pair. |

## How to check this record

Run `python notes/review/replay.py --strict` from the repository root. It checks file hashes, runs nine scripts in a temporary directory and compares every output with the recorded text. Tested with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and Matplotlib 3.10.8. Without `--strict`, output differences are shown separately because versions and floating-point arithmetic can change the last digits. A failed assertion always stops the run.

The [pinned-toolchain proof check](https://github.com/dicipler-pixel/geometric-flux-magnetic-charge-lean/actions/runs/49113547537) is on a separate branch. It concerns the sharp rational inequalities and equality cases. The default check on the present branch covers the existing Lean project. The additional Python experiments and ordinary mathematical arguments are outside that check. No branch here replaces the published paper.

## Credit and provenance

Jeromie Beasley directed the research. The preceding flux paper credits Beasley, GPT and Claude. GPT developed the additional arguments, test designs and independent replays with builder and critic reviews. Open Math (DeepSeek V4.1 Flash with Kimi K3.1 Pro subagents) supplied the round phase construction, formal work and additional adversarial and literature review. Assistant reports are evidence to investigate. The linked notes specify the checks and limitations. Earlier geometry by Gorodski and spin comparisons by Gisin and Popescu are credited at the relevant constructions. No originality determination is made.

Copyright © 2026 Jeromie Beasley. [CC BY 4.0](../../LICENSE-CC-BY-4.0.md) for written material and figures, [MIT](../../LICENSE) for scripts, proofs and generated checks under the [repository policy](../../LICENSING.md). External publications and dependencies remain subject to their own terms.
