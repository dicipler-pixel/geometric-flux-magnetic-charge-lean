# Wall-clock swarm — member working files

Working files of three Ultramath swarms run against one cluster of claims:

- the **wall-clock law** (`f = (wall crossings)/t`, one tick per zero-mode crossing, size-invariant
  and topology-locked), and its three predictions P1–P3;
- the **moment ladder** (`n ∈ ℤ` as the rung count, `Δn = ±1` per rung);
- the **peel / periodic table** thread (elements as rungs, peeling as `Δn = −1`, a proposed
  re-ranking by wall-crossing signature to lift the `CN = 0` collapse of H, e⁻, e⁺);
- **Count Me as One** (`|n| = 1 = SF = 1 =` one wall `=` one tick `=` the electron).

The verdicts are **not** in this directory. They are in
[`../Session_Record_Wall_Clock_v1.md`](../Session_Record_Wall_Clock_v1.md), Part 2, as a
claim-by-claim table with each item marked proved / refuted / unfalsifiable / open. Every figure
quoted there was re-derived by the verifier, not copied from these files.

## Layout

| Directory | Thread |
|---|---|
| `smxj555vy/` | the wall is the clock — operator, spectral flow, rate law, measurement model |
| `smxj55iyk/` | peel and the periodic table — additivity, host geometry, ontology, implementation |
| `smxj55y5b/` | Count Me as One — spectral flow versus linking, transport law, clock, sources |

Each of the three has `m1`–`m6`. In every swarm `m1`–`m3` opened as builder-authors and `m4`–`m6`
as breaker-critics, with a role swap at roughly half the run. Each member's directory holds its
own report plus the exact sources and run output it cites.

## What these files are not

- **Not part of the audited chain.** The Lean files here were checked with `lean <file>` against the
  Lean 4.35.0 toolchain and prebuilt Mathlib installed on the machine
  (`LEAN_PATH=/opt/mathlib`…), **not** against this repository's pinned toolchain in
  `lean-toolchain` (`leanprover/lean4:v4.34.1`) and not through `lake build`. They are therefore
  outside `scripts/verify.py`, outside the `FluxCharge` library, and outside the axiom audit that
  certifies the project. The `#print axioms` lines in the logs are per-file output only.
- **Not a substitute for the project's certification.** A green `lean file.lean` here says one
  standalone lemma elaborated. It does not say anything about `FluxCharge/`.
- **Not the raw transcripts.** Each member's model transcript (a few hundred KB of `.jsonl` per
  member) is deliberately excluded; only the authored reports, sources and outputs are kept.

Excluded on purpose: Python package dependencies installed inside a member directory to query the
KnotInfo database (~270 MB), `__pycache__`, and two third-party PDFs and their extracted text that a
member downloaded for a topology citation (Purcell, *Hyperbolic Knot Theory*; Vafa–Witten). Those
sources are cited in the reports by name rather than redistributed here.

## Reproducing a check

From any member directory, e.g.

```sh
cd notes/wall_clock_swarm/smxj555vy/m1
lean flat_torus_q1.lean        # ~3 s once Mathlib is page-cached
python3 check_q1.py
```

The scripts use Python 3 with numpy and sympy. One member's audit additionally needs
`database-knotinfo` and `colour-science`; its `audit/reproduce.sh` installs them into a local
`.deps` directory if they are missing.
