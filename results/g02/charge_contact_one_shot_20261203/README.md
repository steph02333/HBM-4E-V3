# G02 addendum — one-shot GSSG five-terminal / silicon-side-contact diagnostic (2026-12-03)

**Scientific status: SOLVED exploratory diagnostic; NOT a full charge-conservation PASS.** This experiment was conducted **after** the 2026-12-02 CA2 report/presentation snapshot. It is not one of the original 450 DOE cases and does not modify frozen ML, optimization, or previously reported convergence statistics.

## 1. Source and actual research-run evidence

| Artifact | What it provides |
|---|---|
| [Executed diagnostic script](../../../scripts/diagnostics/CA2_GSSG_ONE_SHOT_SUB_CONTACT.py) | PyAEDT one-shot geometry, five nets, CG-only setup, export and failure gate; version committed before this run |
| [RUN_LOG.txt](RUN_LOG.txt) | Researcher-uploaded concise run log, 2026-12-03 15:51:08 Singapore; five nets, setup flags, solve result, export selectors |
| [RUN_MANIFEST.txt](RUN_MANIFEST.txt) | Researcher-uploaded geometry, materials, net semantics and explicit caveats |
| [Original_5net_Maxwell_C_default.txt](Original_5net_Maxwell_C_default.txt) | **Raw researcher-uploaded** original/unreduced five-terminal capacitance **and conductance** tables |
| [FIVE_TERMINAL_CHARGE_SUMS.csv](FIVE_TERMINAL_CHARGE_SUMS.csv) | Independent arithmetic reparse of the above raw C table; five 1-V unit-excitation column sums |

These text outputs were supplied in the research chat after successful execution. They have been preserved as text rather than reconstructed from an assumed capacitance model. **The local .aedt project, .aedtresults, native pass histories, full Desktop Message Manager and original binary solver result files are not committed**; keep the actual Windows run directory intact:

`C:\CA2 result V2\GSSG_SUB_CONTACT_20261203_155108\`

The generated manifest's first sentence says `NOT EXECUTED/VALIDATED IN GITHUB`, because the versioned script emitted that static pre-run header; it is **not** an up-to-date execution status. Actual run success is supported by `RUN_LOG.txt` (`analyze_setup returned: True`) and the nonempty original exported C/G matrices. Do not silently edit this raw manifest.

## 2. Exact model and deliberate change relative to production V63 H0

GSSG horizontal centres (um): GROUND_L -22.72161; SIG_A -7.57387; SIG_B +7.57387; GROUND_R +22.72161. D 4.55362 um; P 15.14774 um; H 37.677 um; tox 0.29933 um; Si margin 25 um from outer oxide edge; rho 10 ohm-cm; Si sigma 10 S/m and eps_r 11.7; oxide eps_r 3.9 and sigma 0. Frozen H0 three-dimensional Cu/oxide/Si geometry dimensions preserved: **100.59550 x 55.15228 x 37.677 um**.

**Experimental addition:** a 0.20 um thick copper block `SUB_CONTACT_PROXY` at the RIGHT OUTER silicon face (x from 50.29775 to 50.49775 um) spanning the silicon face in y and z. Its presence makes this a **new contact hypothesis**, not the unaltered V63 H0 boundary-value problem. A touching Cu block is **not yet demonstrated to be an ohmic contact to lossy silicon in Q3D**. Neither the silicon interior nor the external reference was assigned a physically verified ground terminal.

All five copper objects (`GROUND_L`, `SIG_A`, `SIG_B`, `GROUND_R`, `SUB_CONTACT`) were assigned Q3D **Signal** nets for purposes of retaining a full 5x5 `Original` capacitance matrix. This DOES NOT mean all five simultaneously carry active signals: for interpreting a unit excitation of one column, the other ideal terminal potentials are zero. It also means that the per-object Q3D reference/net setup differs from H0; no direct H0-versus-contacted numeric comparison was performed.

CG-only setup flags reported as `True False False` for (capacitance/conductance, DC R/L, AC R/L). `analyze_setup` returned `True`; explicit 1 GHz export selector returned `False`, default selector returned `True`. The setup requested 1 GHz; raw text header says `Frequency: 1Hz`. The researcher regards the export text header as a previously investigated bug, but native solution-frequency provenance **for this exact one-shot run was not independently inspected**. Preserve both facts and do not claim verified frequency-dependent physical correctness from this diagnostic.

## 3. Raw-extraction facts and arithmetic checks

Raw export order: `GROUND_L, GROUND_R, SIG_A, SIG_B, SUB_CONTACT`.
C units: femtofarads; G units: milliSiemens. This is the **Original**, not the reduced 2x2 signal matrix.

All 25 C entries are symmetric at the exported precision: **max |C_ij-C_ji| = 0 fF**. The C matrix has positive diagonal values, but **this does NOT establish** full electromagnetic passivity, physical substrate contact equivalence or charge conservation. The G matrix is present as separate data; no full complex-admittance current-conservation reconstruction or boundary-flux integral was made.

For one-voltage unit-column interpretation, `Q_i [fC] = C_ij [fF] * V_j [V]`, with `V_j = 1 V` and the other four terminals set to zero.

### Signal A excitation

| Retained terminal | Q (fC) |
|---|---:|
| SIG_A | +42.622400263670 |
| SIG_B | -13.469341312068 |
| GROUND_L | -18.388855152437 |
| GROUND_R | -7.063275528163 |
| SUB_CONTACT | -2.614619320404 |
| **Sum of four non-A terminals** | **-41.536091313072** |
| **Five-terminal algebraic sum** | **+1.086308950598** |
| **Absolute sum / SIG_A diagonal** | **2.54868084%** |

The magnitude of charge on the other four retained terminals is 97.45131916% of the 42.622400 fC diagonal response for this excitation. **Do not call 97.45% “charge conservation verified.”** It is a ratio of modelled retained-terminal charge contributions in the extracted C table.

### Every one-volt terminal excitation

| Excited net | Diagonal C (fF) | Five-terminal sum for 1 V (fC) | |sum| / diagonal |
|---|---:|---:|---:|
| GROUND_L | 35.883790559 | +1.168357243 | 3.25594711% |
| GROUND_R | 49.007741476 | +0.699733199 | 1.42780136% |
| SIG_A | 42.622400264 | +1.086308951 | 2.54868084% |
| SIG_B | 45.858244856 | +0.919689271 | 2.00550473% |
| SUB_CONTACT | 36.586930683 | **-1.759521740** | 4.80915373% |

The **negative** sum for the SUB_CONTACT column is an important warning against naively interpreting each sum as an independently measured, nonnegative capacitance to infinity.

## 4. Interpretation: what passed, what did NOT

**Established here:** one fresh Q3D CG-only solve on a contact-modified nominal GSSG geometry; export of unreduced five-net C/G tables; numerical symmetry at displayed precision; explicit conductor-by-conductor charge-column arithmetic; nonzero column sums quantified for all five excitations. This directly improves **terminal bookkeeping visibility**, compared to relying only on the original signal-reduced 2x2 matrix.

**Not established:** global free-charge conservation; independent exterior charge/flux; independent terminal-current closure `Y = G + j omega C`; a physically justified ohmic substrate contact; full 1 GHz solution provenance for this run; mesh convergence or cross-solver equivalence for this **new** contact model; proof that real HBM silicon is grounded like this. The nonzero column sums **must not** be called a 1–5% physical charge-conservation error. Defining `Q_infinity = -sum(Q_terminal)` merely closes an identity by construction.

**Physical status:** existing [validation gate](../../../docs/VALIDATION_GATE.md) **G02 OPEN**; no changes to the original 450 DOE, its models/labels, and no retrospective acceptance of the new contact boundary. This is a supplementary *exploratory diagnostic*, not a replacement production model.

## 5. Recommendations for report/slide editors

See [complete agent handoff](../../../docs/G02_GSSG_CHARGE_CONTACT_EDITOR_HANDOFF_20261203.md). If the supervisor permits an addition to the already dated Dec 2 CA2 material, label it **“Supplementary one-shot diagnostic, 3 December 2026”** and describe matrix visibility/residuals, not “verified full charge conservation.” Prefer one appendix paragraph/table plus a one-line oral update on charge accounting. Preserve the original date of the CA2 results and do not quietly backdate this follow-up.

## 6. If a future investigator explicitly wishes to close conservation

Requires an independently evaluated complete **charge/flux or complex-terminal current** balance with the actual material classification, well-specified exterior/reference boundary and independently collected terminal/reference contribution; contact physics and matched solver setup must be justified. No further simulations are requested as part of this one-shot record.
