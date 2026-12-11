# m4 — implementation and data-lineage audit

## Outcome

The supplied code does not implement a map from element data to a knot, a Dirac holonomy/path, or the spectral-flow integer `n`. It implements three separate constructions:

1. **Elements:** measured bulk optical constants `N(λ)=n(λ)+ik(λ)`, followed by an optional, externally specified thin film. See `scripts/ri_load.py`, `cknot_common.py:22-32`, and `colknot_a2_film_winding.py` in the extracted VOTKP archive.
2. **Knot colours:** KnotInfo Jones polynomials, filtered to positive hyperbolic volume, with no element labels. See `colknot_b1_knot_colours.py:17-24`.
3. **Knot walls:** KnotInfo `signature_function` and Alexander roots, i.e. Levine–Tristram/signature walls, not the boundary Dirac operator. See `silent_walls_01.py:14-30` and `branch_cut_01.py:4`.

A common Smith-disk plotting coordinate is not a map between these domains. VOTKP §9 itself says **“What is not yet joined.”** I found tuning against hyperbolic volume, not evidence of a concealed fit to the periodic table; the more basic problem is that no element-to-knot/Dirac rule exists to fit.

Primary-source anchors (all paths relative to the repository root):

- `attachments/our-chat-we-are-yjfr/The_Dirac_Origin_v1.md`: Dirac operator and `n` at lines 119–154, trefoil recognition at 217–227, and the acknowledged `CN=0` hole at 239–245.
- `.scratch/att/v1/votkp_vacuum_disk_v1/source/votkp_vacuum_disk_v1.md`: torus roots at 199–211, optical elements at 264–281, and the six-knot chemistry test with its `4_1` exception at 300–319.
- `.scratch/att/v5/votkp_vacuum_disk_v5/scripts/`: executable lineage audited here. The v1 and v5 copies of B1 and SILENT-WALLS are identical.
- The named primary HTML was also searched directly: `hydrogen`, `positron`, `periodic table`, `spectral flow`, and `wall-crossing signature` each occur zero times.

## Claim-by-claim verdicts

Statuses below concern the supplied documents and implementation, not every conceivable future theory.

| Claim | Status | Evidence |
|---|---|---|
| The implementation gives a fixed function from `(Z,A,spin,mass,charge,handedness)` to an operator/spectral family. | **refuted** | The relevant scripts accept either optical `N(λ)` files or KnotInfo rows. None accepts the six element-data fields or joins an element to a knot/holonomy/path. `ri_load.py:24-26` selects the file of greatest wavelength span, a data-availability rule, not the requested physical function. |
| The proposed but otherwise unspecified “wall-crossing signature” re-ranking lifts the `CN=0` collapse. | **unfalsifiable** | No rule is given which returns the three required signatures. Absence of output must not be misreported as three zeroes. A strengthening that specifies the Dirac family can of course be tested separately. |
| The optical-film winding is an integer invariant of an element alone. | **refuted** | Direct use of the archived formula gives, for unchanged `N=3` at `d=1000 nm`, `W=3,4,0` for `n_f=1.2,1.5,2.0`. At fixed `n_f=1.2`, `W=1,2,3` at `d=250,500,1000 nm`. See `optical_parameter_audit.py` and its log. |
| The implemented winding gives an injective element ladder. | **refuted** | The independent A2B grid rerun has only `{4:3591, 0:69}` values on 3660 substrates. The archived A2 output (not independently regenerated; see limitation below) assigns the same `W=4` to 40 of 41 elements at 1000 nm, Se alone having `W=0`; the 40 share `W=1,2` at 250 and 500 nm. |
| Jones colour determines the signed knot wall signature. | **refuted** | Exact collisions below: identical Jones strings and colours can have different ordinary knot signatures. This refutes a deterministic colour→signature rule, not a claimed statistical correlation. |
| The principal absolute-value Jones-colour maps detect handedness. | **refuted** | Real-coefficient Jones strings obey `V(e^{-iθ})=conj(V(e^{iθ}))`, so `|V|` is unchanged by reversal. M1–M3 are functions of `|V|`; the rerun gives forward/reverse Lab differences only at floating-error scale (`10^-13`). M4–M6 are different, phase-bearing conventions. |
| “The knots that assemble themselves in chemistry are exactly [torus knots].” | **refuted** | VOTKP §11 lists six privileged molecular knots and expressly says only five are torus knots; the exception is hyperbolic `4_1`. It also calls the law untested beyond six. These are molecular-strand topologies, not a knot assignment to chemical elements. |
| The raw optical-element calculation can be regenerated from the supplied `code_and_data` archive alone. | **refuted** | The ZIP contains no refractive-index YAML database. `ri_load.py:4` requires `/home/claude/data_ri/ri/database/data/main`. The exact A2B rerun completes its synthetic grid and then exits 1 with `FileNotFoundError` at the element stage. |

## Exact numerical obstruction: Jones and colour collisions

I ran the unmodified COLKNOT-B1/B2 scripts using `database-knotinfo 2026.12.7` and `colour-science 0.4.7`. B1 again selects 2970 hyperbolic knots through 12 crossings. The additional audit `audit/collision_audit.py` applies exactly its filter and M1–M6 formulas.

Output in `audit/collision-audit.log`:

- 2970 rows have only 2465 distinct Jones-vector strings.
- 912 rows occur in 407 nontrivial Jones collision classes.
- 31 collision classes contain knots with different ordinary knot signatures.
- `4_1` and `11n_19` have the identical vector `[-2,2,1,-1,1,-1,1]`, but signatures `0` and `4`.
- `5_2` and `12n_475` have the identical vector `[1,6,1,-1,2,-1,1,-1]`, but signatures `-2` and `2`.
- For both pairs, every M1–M6 reflectance and Lab coordinate, in both forward and reversed orientation, has exactly `0.0` difference on the 81 samples.

This is stronger than saying colour is a lossy compression: even retention of the entire sampled Jones string cannot recover the signature in these examples. Adding a separate signature label would be new input, not a prediction of the colour map.

The same log checks `0_1` and `3_1`: neither is included in B1. In particular, the trefoil has archived KnotInfo volume `0` and is removed by `vol<=0`; its listed ordinary signature is `-2`, which must not silently be identified with the separate Dirac claim `|n|=1`.

## Required H / electron / positron values

Under the **implemented optical rule**: all three are **undefined**, not zero. Hydrogen is absent from the archived 41-material table; electrons and positrons are not bulk optical substrates. The saved A2 list contains no H, e−, or e+.

Under the **implemented knot-colour rule**: all three are **undefined**, because no particle/element→knot assignment is supplied in these scripts. Independently, `3_1` is filtered out. Assigning the unknot and mirror trefoils now would be a new axiom; absolute-value colours still cannot distinguish the mirrors.

Under the **Dirac wall-crossing proposal as stated in this thread**: all three are **not computable**, because the particle/element→holonomy **and path** rule is absent. The audit does not replace this by invented values.

## Reproduction record and limitation

The original copied scripts and outputs are in `audit/`:

- `b1-rerun.log`: B1 completed, 2970 knots; M1–M3 mirror blindness and M1–M6 convention freedom are visible.
- `b2-rerun.log`: B2 completed; alternative colour maps have materially different correlations with volume.
- `silent-walls-rerun.log`: completed in 46 s; 575 double unit-circle Alexander roots, `494` silent and `81` jump-4 cases. This is knot signature data, not a Dirac-spectral-flow calculation.
- `a2b-rerun.log`: synthetic winding grid completed with zero threshold mismatches; element stage failed because the external database is absent.
- `collision-audit.log`, `optical-parameter-audit.log`: completed custom audits using the stated formulas.

Dependencies were installed only under `audit/.deps`; no repository source was changed. The exact original optical 41-element outputs quoted above are the archive's saved `outputs/colknot_a2.txt` and `colknot_a2b.txt`. **I did not independently regenerate that element table**, because the required raw data are missing. The winding dependence, non-injectivity grid, Jones collisions, and B1/B2/silent-walls results were rerun here.

## Strongest defensible repair (builder phase)

1. **Give the integers different names and types.** Reserve `n_Dirac` for spectral flow, `σ_K(ω)` for Levine–Tristram signature, `n_film(N,n_f,d,λmin,λmax)` for optical interference order, and an index for gluing-equation solutions. None currently implies another.
2. **Keep the optical result in its valid domain.** It is a legitimate film-winding/fringe-order computation after fixing film material, thickness, wavelength protocol, sample phase, and optical-data provenance. It is not an intrinsic periodic-table rung.
3. **Add the missing typed map before claiming a ranking.** A candidate must specify, from the six input fields alone, a unique admissible space/operator and a basepoint/oriented path (or a different, explicitly defined integer invariant). Include boundary conventions and treatment of zero modes. No knot label, film thickness, holonomy path, or map M1–M8 may be selected after inspecting the desired ordering.
4. **Preregister a kill line.** The re-ranking fails if any of H, e−, e+ has no defined value, if two that it claims to separate collide, or if changing a non-input convention changes their order. A genuine table prediction should then be tested on isotopes and ions not used to choose the map.
5. **Treat the shared disk as visualization only.** A physical identification needs a theorem or an independently testable map, not proximity in an overlay.

The observations the repaired claim must forbid are concrete: undefined H/e± values; an e−/e+ tie under a claimed handedness-sensitive rule; different signatures assigned to `4_1`/`11n_19` from colour alone; or a chemical “exactly torus” list retaining `4_1` without qualification.

## Files

- Main report: `.ultramath/smxj55iyk/m4/report.md`
- Jones audit: `.ultramath/smxj55iyk/m4/audit/collision_audit.py`, `.ultramath/smxj55iyk/m4/audit/collision-audit.log`
- Optical parameter audit: `.ultramath/smxj55iyk/m4/audit/optical_parameter_audit.py`, `.ultramath/smxj55iyk/m4/audit/optical-parameter-audit.log`
- End-to-end rerun: `.ultramath/smxj55iyk/m4/audit/reproduce.sh`; expected missing-data status: `.ultramath/smxj55iyk/m4/audit/a2b-exit-status.txt`
- Original-script reruns and logs: `.ultramath/smxj55iyk/m4/audit/`
