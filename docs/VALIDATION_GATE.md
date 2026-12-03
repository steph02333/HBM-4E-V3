# Validation gates — Prof Lim instruction tracker

**Status: G01 PASS (2026-11-01); G02 OPEN; later gates BLOCKED.** Date initiated: 2026-11-01.

| Gate | Required evidence | Exit test | Status |
|---|---|---|---|
| G01 Analytical benchmark | Nine ideal Cu/SiO2/Cu reference-coax cases, raw Q3D matrices, convergence histories | All 9 absolute errors 0.776–1.668%, below 5% preliminary target; each final CG delta <0.5%. Ideal-coax-only scope explicitly stated. | PASS (2026-11-01) |
| G02 Mesh + physical consistency | Multi-TSV C matrix plus mesh-pass history, symmetry, physical trends, passivity/charge bookkeeping, domain-size sensitivity | Converged self and mutual capacitance to <1% under further refinement, remaining checks documented | OPEN |
| G03 Domain sensitivity | Increase simulation domain with identical physical test geometry | Boundary influence quantified, acceptable tolerance documented | BLOCKED |
| G04 Independent solver | 10–20 representative matched geometries in Maxwell/COMSOL or other independent field solver | ~2–5% agreement as target; define exact metrics/limitations before execution | BLOCKED |
| G05 Physical model revision | Evidence-backed dimensions D=3–6, P=10–20, H=25–50, tox=0.1–0.5 µm; Si resistivity 1/10/100 Ω·cm (10 nominal); GSG/GSSG/GSGSG arrangements | Geometry/material/net/return-path conventions justified; silicon conductivity conversion checked; sensitivity study complete | BLOCKED |
| G06 Sentaurus pilot | Selected representative cases with matched physics, voltage-dependent Cself and Cmutual | Quantify bias effect relative to solver uncertainty; decide whether voltage is necessary as ML input | BLOCKED |
| G07 Final simulation + ML | Only after preceding gates and documented scope approval: new versioned DOE, labels, QA, splits, models and independent Q3D optimum checks | Approved reference model, reproducible experiments and verified predictions | BLOCKED |

**Notes on ordering:** G05 is required *before* trusting final reference model or starting Sentaurus. G02–G04 should be run on a properly specified geometry; revisions may require repeating numerical validation and cross-solver checks. This tracker represents validation obligations, not a claim that all gates can be completed in a single linear pass.

### Exit protocol (all gates)
1. Freeze and version geometry, material, boundary conditions, sources and scripts.
2. Reproduce from a clean project with unique run identifiers.
3. Save raw exports + numerical pass histories + machine/software settings under the local results root.
4. Publish small result tables, figures, residual plots and a written failure analysis in Git.
5. Mark **PASS** only after checking criteria; record the reviewer, date and evidence links.
6. If a physical model changes after a gate passes, mark affected downstream gates **REVALIDATION REQUIRED**.

No previous CA2 dataset is admissible as a V3 gate result.

## G01 subcase progress (2026-11-01)

| Subcase | Numerical outcome | Decision |
|---|---|---|
| B01 | Analytic 84.045449519 fF; Q3D 84.875579314 fF; error 0.987715%; 6 CG passes; final delta 0.18624% (<0.5% solver target) | Numeric agreement favorable; evidence inspected; **G01 still OPEN** |
| B02–B09 | No new V3 evidence reviewed | NOT STARTED |

Traceability: [B01 evidence review](../results/g01/B01_20261101_175942_4a2c83_review.md) and [B01 numeric CSV](../results/g01/B01_review_metrics.csv).

A single reference-grounded coax capacitor is not evidence for 3x3 mutual coupling. It cannot establish the validity of the final TSV substrate model. Complete B02–B09 within G01 first.

## G01 closure decision — 2026-11-01
The new V3 bundle `20261101_180629_c27de8` was inspected directly: nine raw Q3D C matrices agree with the analytical coaxial Cu/SiO2/ground result, largest relative error 1.66823%. All nine CG convergence histories report final delta <0.5%. **G01 passes only as an ideal coaxial benchmark.** It does not independently validate doped Si, coupling, bias, or end-effect causality. The systematic positive offset may include end fringing; it remains an interpretation, not a proven cause.

**G02 OPEN:** first establish a representative multi-conductor geometry/net/reference specification. Do not interpret matrix row sums as unconditional zero where reference conductors are eliminated; the energy criterion requires the correct Maxwell coefficient convention.

## G02 V2.5 mesh-subcriterion result (2026-11-01)
New run 20261101_213418_7fcbd5: 10/10 solved; independently distinct mesh sizes 4388, 4780 and 7152 elements. Comparison 4780->7152: Cself_A 0.05717%, Cself_B 0.21037%, |Cmutual_AB| 0.17733%. Internal adaptive convergence final delta 0.34847% after six passes. Thus **nominal simplified dielectric-fixture mesh stability <1% is demonstrated**. These changes do not rigorously bound continuum discretization error; the 7152-element result is the *finest observed* mesh, not a proven maximum Student capability. G02 remains OPEN because physical charge balance and domain independence have not passed, and a realistic finite-resistivity Si final model requires fresh mesh/corner revalidation. See [detailed V2.5 audit](../results/g02/G02_V25_mesh_search_audit_20261101.md).

## 2026-11-04 — G02 V6.3: recovered per-pass Cself/Cmutual validation (new evidence)

**Direct original MCAP evidence now available.** Researcher supplied all five `G02_Chunk{1..5}_Adaptive_C_MCAP_asol.zip` archives plus the 900-run collection manifest. Extracted 4,225 individually mapped adaptive-pass Maxwell capacitance matrices from 898 successful R3/R5 solutions, plus 11 partial matrices from two license-failed DOE0447 runs. All 4,225 successful-run pass matrices match the prior `convergenceCG.txt` pass history by DOE/run/pass; 698 original final-matrix text exports from Chunks 2–5 match corresponding recovered last-pass values. Every native SD declares `Frequency=1000000000` Hz, although old exported text headers say `1kHz` (header mismatch still needs explanation).

For each successful run with >=2 adaptive passes, compute the last-pass relative change in each applicable Maxwell coefficient (GSG: CAA; GSSG and GSGSG: CAA,CBB,CAB). **817 of 897 evaluable runs** satisfy <1% for every entry, while **80 runs** exceed 1% for **CAB only**. DOE0402 R3 has one pass only; DOE0447 R3/R5 failed surface-license limits. Among 450 original DOE points: **380** have R3 and R5 both <1%, **56** have exactly one of R3/R5 <1%, **12** have neither <1%, **1** has missing adjacent-pass evidence, **1** has license failure. Actual median last-pass triangle growth ~3.264925% (897 evaluable runs).

**Decision correction:** Previous 374/75/1 grouping used two independently computed *final* matrices (R3 versus R5) and was not the professor's direct "further adaptive mesh refinement" check. Retire the 2% provisional ML-eligibility and 76-point follow-up plan; preserve historical R3/R5 differences as a separate sensitivity measure. Q3D matrix Delta C <0.5% does NOT imply small mutual coefficient relative changes (80 counterexamples). Despite new numerical evidence, **G02 remains OPEN** until representative coefficient-specific convergence, domain, symmetry/passivity, boundary conditions and physical model gate criteria are adjudicated; no blanket ML-label qualification.

Links: [full 450-point MCAP audit](../results/g02/G02_V63_450POINT_PASSWISE_CSELF_CMUTUAL_AUDIT_20261104.md); [all 450 DOE worst per-run final-pass coefficient percentages](../results/g02/G02_V63_ALL450_DOE_FINAL_PASS_WORST_COEFFICIENTS_20261104.csv).

## 2026-11-05 — G02 targeted Phase B R2/R4/R6 results

Current Phase B [36-run native MCAP audit](../results/g02/G02_V65_PHASEB_R246_12DOE_36SOLVE_PASSWISE_AUDIT_20261105.md): all 36 new Q3D solves succeeded, with 12 of 36 new runs meeting strict <1% last-pass Cself/Cmutual coefficient changes. Of the 12 original DOE whose R3/R5 both failed this coefficient screen, **8** now have a passing run. Overall **445/450** DOE now have at least one successful run whose final two adaptive passes change every C coefficient by <1%. Remaining four CAB stability outliers: **DOE0099, DOE0100, DOE0233, DOE0321**; **DOE0447** is still blocked by the Student 8000-surface-element cap. 

**G02 remains OPEN**: this is an adaptive-pass numerical stability screen, not an independent-mesh error bound or physical-model validation. Preserve all R outputs and continue domain/physics/frequency QA.

## 2026-11-05 — Phase C V6.7 FINAL R1/DOE0447 update (supersedes earlier 445/450 status)

**All 7 Phase C Q3D R1 simulations SOLVED; full native MCAP adaptive-pass matrices and 7/7 final text exports cross-checked.** Original four outstanding CAB DOE: DOE0100 now passes (R1 last-pass max delta **0.537153%**), while DOE0099 (**1.156310%**, best R1), DOE0233 (**1.243862%**, best old R4) and DOE0321 (**1.249977%**, best R1) remain above 1%. **DOE0447, previously blocked by Student 8000-surface-element license, now SOLVED under R1 with 6/8/10um oxide seeds, all last-pass coefficient <1%; selected R1, original 8um seed, worst delta 0.022070%.**

**Updated count: 447/450 DOE have at least one fully solved run with all Cself/Cmutual last-two-adaptive-pass changes <1%. Exactly 3 DOE remain unresolved: DOE0099, DOE0233, DOE0321.** Older 445/450, 4 CAB + 1 license statistics refer to historical V6.5 *before* Phase C and are superseded. Selected-R ML label candidates **MUST** use the final CAA/CBB/CAB matrix from precisely the selected run. The 3 failures have provisional best-available matrices but are **not** <1% certified and must be excluded from a strict-pass training subset. See [Phase C native 7-solve report](../results/g02/G02_V67_PHASEC_R1_FOUR_CAB_OUTLIERS_DOE0447_7SOLVE_AUDIT_20261105.md). **G02 remains OPEN** due to physical/domain and further numerical validation, and the contradictory 1GHz native-vs-1kHz textual frequency header still requires explanation.


## 2026-12-02 — research-cycle completion vs physical-validation gate status (additive clarification)

The gate summary table above dates from the V3 planning/early validation workflow, and several rows still say BLOCKED. These entries are preserved as historical *validation-gate status*; they do **not** imply that the corresponding later **descriptive research activities** were never executed.

- **G06 activity occurred:** G06.1 single-TSV, G06.2 GSSG domain/boundary and G06.3 final 11-configuration/494-derived-record Sentaurus campaigns were executed and their scripts/data imported as described by [G06.3 decision](../results/g06/G06_03_FINAL_REPRESENTATIVE_DECISION_20261201.md) and [source/curve QA](../results/g06/G06_03_ARCHIVE_QA_20261201.md).
- **The G06 physical-equivalence validation criterion is not met:** contacted TCAD substrate (grounded or AC-floating) has not been proven the same boundary-value problem as Q3D H0 without an explicit substrate electrode. Resistivity/doping mobility calibration, representative mesh and carrier-field checks remain open.
- **G02 numerical findings are narrower than G02 physical validation:** 447/450 selected runs have a final-two-native-pass per-coefficient <1% stability screen, not an absolute discretization error bound or physical validation. Unresolved DOE0099, DOE0233, DOE0321 and native 1 GHz / text-header 1 kHz discrepancy remain documented.
- **G04 independent field-solver check is not documented as completed.** Do not call Sentaurus an independently matched Q3D validation merely because it provides semiconductor physics; current electrical boundaries and dimensional abstractions differ.
- **G07 final ML research occurred** (450 labels; 315/67/68 evaluation; Section 13 checks), but a research activity having been performed does not automatically satisfy every upstream validation gate. Section 13 found serious optimizer-selected predictive errors and one not-executed physical candidate.
- **No voltage-conditioned ML retraining was executed** in G06.3. The recorded decision is conditional feasibility, not label merging or a full physical-acceptance PASS.

See [CA1-to-V3 cycle and provenance](CA1_TO_V3_RESEARCH_CYCLE_EVIDENCE_20261202.md) and [original evidence recovery register](V3_SOURCE_AND_RAW_EVIDENCE_RECOVERY_20261202.md). These clarifications are additive; no historical gate verdict or simulated result has been replaced.

## Supplementary charge-accounting diagnostic — 2026-12-03 (G02 remains OPEN)

[Full source/data/evaluation record](../results/g02/charge_contact_one_shot_20261203/README.md) and [slide/report editor instructions](G02_GSSG_CHARGE_CONTACT_EDITOR_HANDOFF_20261203.md).

**Outcome:** One fresh CG-only Q3D GSSG solve successfully exported an unreduced 5×5 capacitance/conductance matrix retaining both signal TSVs, both ground TSVs and a 0.20 um Cu outer-side silicon-contact *proxy*; five-net C symmetry holds to reported digits. For a 1 V SIG_A basis excitation, the retained other-terminal charge sum was -41.536091313 fC versus +42.622400264 fC on A, leaving +1.086308951 fC unclosed within these five terminals. All five excitation-column sums and the original unmodified text export are committed.

**Gate decision: NO CHANGE — G02 OPEN.** The copper contact is not verified as a physical ohmic silicon tie; the model differs from production no-contact H0; full exterior/infinity response, true silicon conduction/charge boundary behaviour and independent current/flux closure remain unmeasured. Nonzero column sums are **not** evidence of lost charge, and the ratio 2.5487% is **not** a measured conservation error. This after-report diagnostic does not requalify the frozen 450-design dataset. The one-shot setup requested 1 GHz, but this run's text export has a 1 Hz header; native one-shot solution metadata have not been independently inspected here (the researcher reports an earlier known export-header issue).


