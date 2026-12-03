# CA1 → V3 reproducibility and evidence (2026-12-02)


## 2026-12-03 — One-shot GSSG five-terminal charge-accounting diagnostic (post-CA2 supplement)

**Executed and documented:** [full evidence, raw five-net C/G matrix, 1-V charge column sums and limitations](results/g02/charge_contact_one_shot_20261203/README.md) · [exact slide/report editing instructions for another agent](docs/G02_GSSG_CHARGE_CONTACT_EDITOR_HANDOFF_20261203.md) · [executed PyAEDT source](scripts/diagnostics/CA2_GSSG_ONE_SHOT_SUB_CONTACT.py).

This supplemental CG-only GSSG solve retained two signals, two ground TSVs and a newly added outer-face copper substrate-contact **proxy** in an unreduced 5×5 matrix. All 25 capacitance entries are symmetric to exported precision. For 1 V on SIG_A, the retained charge-column sum is **+1.086308951 fC** out of **+42.622400264 fC** on SIG_A (algebraic ratio **2.5487%**). **This is NOT a 2.55% conservation error and NOT full charge-closure validation:** infinity/reference charge was not independently extracted, and the copper-on-lossy-Si contact is not shown to be a genuine ohmic substrate terminal. Production H0, 450 DOE, frozen ML and [G02 validation gate](docs/VALIDATION_GATE.md) remain unchanged/OPEN.

---

- [CA1 → V3 research-cycle rationale, professor requirements, stage-by-stage provenance and scientific limitations](docs/CA1_TO_V3_RESEARCH_CYCLE_EVIDENCE_20261202.md)
- [Original-source and raw-evidence recovery register: exact original filenames, missing artifacts, custody/checksum checks](docs/V3_SOURCE_AND_RAW_EVIDENCE_RECOVERY_20261202.md)

**CA1 120-design/9×9/GPR and V3 450-design/1×1-or-2×2/ML are different experimental cycles.** Historic CA1 labels must not be pooled with V3. The new recovery inventory is documentation only; it does **not** imply that locally uploaded notebook, ZIP or TAR bytes have been committed or independently verified.

---

# G06 SOURCE ARCHIVE AND DATA QA COMPLETE — 2026-12-01

The researcher-uploaded [source and data ZIP](results/g06/G06_SOURCE_AND_DATA_GITHUB_READY.zip) has been retrieved: all 250 entries decompressed and checked against ZIP CRC32 and uncompressed size. [Principal executed scripts](scripts/g06_sentaurus/executed_archive/), [all 494 derived AC records](results/g06/ALL_AC_RECORDS.csv), [case manifest](results/g06/CASE_MANIFEST.csv), [final summary](results/g06/FINAL_SUMMARY.csv), [SHA256 manifest](results/g06/G06_SOURCE_SHA256_MANIFEST.txt) and [independent curve QA](results/g06/G06_03_ARCHIVE_QA_20261201.md) are now directly accessible. 38 groups x 13 bias points, all positive diagonals and positive 2x2 C determinants, no reported failures. Physical validation remains OPEN; full 251 MB archive with meshes/fields remains external. [Final decision](results/g06/G06_03_FINAL_REPRESENTATIVE_DECISION_20261201.md): no more broad TCAD sweeps, conditional GO for voltage-aware feasibility only, no direct Q3D/TCAD label merger or retraining of frozen ML.

---

# G06 FINAL REPRESENTATIVE CAMPAIGN — 2026-12-01

[Final G06.3 results, full reported endpoint table, professor requirements and ML decision](results/g06/G06_03_FINAL_REPRESENTATIVE_DECISION_20261201.md). All 11 configurations and 19 sweeps (17 new, 2 reused) completed; 494 derived records, no reported failures. Voltage dependence is conditional on nominal resistivity, topology and substrate reference. At nominal 10 ohm cm, common-mode mutual changes reach 3.758934 fF (GSSG) and 2.401771 fF (GSGSG), above prior ML MAE scales. High-resistivity GSGSG can show opposite direction. Recommend conditional voltage-aware extension feasibility, freeze existing Q3D/ML; physical equivalence remains OPEN. Source ZIP and principal executed scripts now imported; full mesh/field archive remains external. See archive QA above. No more broad TCAD sweeps planned.

---

# CURRENT SENTAURUS / G06 HANDOFF — 2026-12-01

[**G06.2 GSSG bias, domain and V63 boundary alignment: detailed evidence and recovery index**](results/g06/G06_02_GSSG_BIAS_BOUNDARY_ALIGNMENT_20261201.md)

G06.2: ten contacted sweeps (130 AC points), fixed-domain mesh max CAB difference 0.2444%, strong domain dependence. G06.2C: V63 lateral geometry matched; two three-terminal sweeps (26 raw points, 52 derived records). Grounded common/single reductions 44.416%/24.953%; AC-floating 28.165%/15.272%. AC-floating remains DC-grounded, contactless deferred. H0 no explicit substrate electrode; 25 um from oxide outer edge, corresponding TCAD center margin 27.57614 um. Physical equivalence OPEN. No Q3D or ML changes.

Key local recovery ZIPs: `G02_SECTION13_Q3D_VERIFICATION_READY_20261105.zip`, `G02_SECTION13_ONE_SHOT_ALL_FOUR_20261105.zip`, `SECTION13_ALL_FOUR_EVIDENCE_20261105_132314.zip`, `G02_V67_FINAL_RESULTS.zip`. First two contain identical original V63 source; exact hash and provenance in linked report. Raw HPC evidence and original source uploads to Git still pending. Read report before further simulations.

---

# FINAL ML RESULTS — 2026-11-05 (G02, 450 DOE)

**Latest completed ML evidence (supersedes V1/V2 ML experiment as the report baseline):**
- [Full executed-study report, exact final metrics, methods, limitations](results/ml/G02_ML_FINAL_450DOE_20261105.md)
- [Report and slide authoring guide](docs/G02_ML_FINAL_REPORT_SLIDE_GUIDE_20261105.md)
- [Section 12A Pareto optimization: 36,828 predictions and physical-validity caveats](results/optimization/G02_SECTION12A_PARETO_AUDIT_20261105.md)
- [Section 12A selected verification candidates CSV](results/optimization/G02_SECTION12A_SELECTED_CANDIDATES_20261105.csv)
- [Section 11B physical-sensitivity findings and flagged CAB anomaly](results/ml/G02_ML_SECTION11B_PHYSICAL_SENSITIVITY_20261105.md)
- [Final test per-topology results CSV](results/ml/G02_ML_FINAL_TEST_TOPOLOGY_METRICS_20261105.csv)
- [Final test per-component results CSV](results/ml/G02_ML_FINAL_TEST_COMPONENT_METRICS_20261105.csv)
- [Topology pooled-vs-specific fixed-parameter CV](results/ml/G02_ML_ARCHITECTURE_CV_COMPARISON_20261105.csv)
- [Research decisions and methodological caveats](docs/DECISION_LOG.md)

450 Q3D selected-R designs; new stratified **315 train / 67 validation / 68 held-out test** (seed 2026). Pooled target-wise SVR uses **three per-output models, not one three-output estimator**. Observed held-out GSG MLP ensemble NMAE 0.059548, GSSG pooled SVR 0.067763, GSGSG pooled SVR 0.050801; selection after reading test must be disclosed. The full 4.3 MB executed notebook, exact input CSV and frozen split are preserved in the separate reproducibility ZIP and **are not yet committed to GitHub**.

---

## 2026-11-04 G02 evidence update

The original 450-point G02 V6.3 campaign (449 paired DOE; 898 successful Q3D solves) has now been **re-analysed using native successive Adaptive Pass Maxwell C matrices**. Of 897 runs with adjacent-pass evidence, **817 meet <1% for all individual Cself/Cmutual terms, and 80 fail on Cmutual (CAB)**. At DOE level, **380 both R3 and R5 meet the <1% pass-level criterion**, 56 one run meets it, 12 neither, 1 lacks two passes, and DOE0447 failed Student license. These are *numerical last-pass stability observations*; G02 and physics validation gates remain OPEN.

Old 374-retain/75-remediate R3-vs-R5 final-matrix screen and V6.4 76-point rerun plan are retired as convergence/ML decisions. See [full G02 MCAP audit](results/g02/G02_V63_450POINT_PASSWISE_CSELF_CMUTUAL_AUDIT_20261104.md) and [all 450 point-level statuses](results/g02/G02_V63_ALL450_DOE_FINAL_PASS_WORST_COEFFICIENTS_20261104.csv). The complete 900-run and 4,236-pass local analysis artifacts are kept separately; historical documents are marked as superseded.

# HBM-4E-V3 — CA2 Research Reboot

NUS FYP: validation-led modelling of HBM-relevant TSV interconnect parasitics using Ansys Q3D as a **reference EM solver** (not experimental ground truth).

## Non-negotiable research policy
- **All prior CA2 simulation labels, DOE datasets, ML results and optima are excluded from V3 validation.** Prior work provides lessons only.
- **One task at a time.** A stage can advance only after its evidence, quantitative checks, documented limitations, and review sign-off are recorded in `docs/VALIDATION_GATE.md`.
- No DOE / ML / optimization before Prof Lim's validation and fidelity requirements have been addressed.
- Every run must have a unique ID, configuration, source code version, solver version, outputs, and QA result.
- Do not claim experiments have passed until new solver evidence has been inspected.
- Keep scripts, documentation, summaries and small curated outputs in Git; retain heavy Ansys projects and raw solver files locally.

## Local results root (Windows)
`C:\CA2 result V2`

This is a **path on the researcher's computer**, not a directory GitHub or ChatGPT can directly access. Set it as the output root in future scripts. Never hard-code another machine's user profile or desktop folders.

Proposed local structure:
```text
C:\CA2 result V2\
  01_analytical_benchmark\
    configs\
    ansys_projects\
    raw_exports\
    analysis\
    reports\
  02_numerical_convergence\
  03_independent_solver\
  04_material_topology\
  05_sentaurus_pilot\
  06_final_doe_ml\
```

## Current research gate
**GATE 01: Analytical benchmark — PASSED (ideal coax only); GATE 02: numerical/physical consistency — OPEN**

First reproduce the simple cylindrical Cu/SiO2 capacitor benchmark at multiple radius, height and oxide-thickness combinations. Distinguish an ideal coaxial test from real Cu/SiO2/semiconductor TSV capacitance. Compare identical geometries and electrical boundary conditions.

See:
- [Validation roadmap](docs/VALIDATION_GATE.md)
- [Analytical benchmark specification](docs/01_ANALYTICAL_BENCHMARK.md)
- [Decisions and evidence log](docs/DECISION_LOG.md)

## Source direction
Prof Lim's 25–26 September 2026 email: analytical benchmark; adaptive-mesh convergence and matrix sanity checks; domain sensitivity; independent-solver comparison; then realistic Si resistivity and GSG/GSSG/GSGSG layouts; finally Sentaurus pilot to determine whether voltage is justified as an ML input.

Literature (CA1): Wang et al., *Microelectronics Journal* 45 (2014), 205–210, cylindrical TSV oxide capacitance equation (Eq. 5) and MOS-effect discussion. The paper's <5% agreement is its **published finding**, not our own V3 result.

## Latest G02 V6.5 targeted refinement (2026-11-05)

[Audited Phase B: 36 new R2/R4/R6 solves](results/g02/G02_V65_PHASEB_R246_12DOE_36SOLVE_PASSWISE_AUDIT_20261105.md). **36/36** solved, **8/12** previously unresolved DOE found individual last-pass Cself/Cmutual <1% solutions. In total **445/450** DOE have at least one successful run meeting this *numerical stability screen*. Remaining: DOE0099, DOE0100, DOE0233, DOE0321 and Student-license DOE0447. G02 physical/numerical validation remains OPEN.

## CURRENT G02 V6.7 status (2026-11-05; supersedes Phase B 445/450)

**Phase C 7/7 solved; 447/450 DOE have at least one last-pass all-coefficient <1% run. DOE0447 was recovered with R1 original 8um mesh seed. The three remaining CAB numerical stability outliers are DOE0099, DOE0233 and DOE0321.** The prior 445/450 from Phase B remains a historical count, not the latest. Every ML label candidate C matrix must be sourced from its selected R and selected case. [Detailed V6.7 audit](results/g02/G02_V67_PHASEC_R1_FOUR_CAB_OUTLIERS_DOE0447_7SOLVE_AUDIT_20261105.md). Physical validation G02 OPEN.
