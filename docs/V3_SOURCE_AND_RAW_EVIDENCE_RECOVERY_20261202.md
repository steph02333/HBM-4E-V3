# V3 original-source and raw-evidence recovery register
Date: 2026-12-02. Status vocabulary: **GitHub-inspected**, **historical record**, **user-uploaded in chat / not yet independently checksum-verified**, **external**. This document is an inventory and custody checklist, NOT confirmation of successful GitHub storage of files that have not actually been committed.

## Repository-backed and inspected evidence
- `README.md`: current G06.3 source recovery / 494-record dataset and frozen G02 ML study.
- `results/g06/G06_SOURCE_AND_DATA_GITHUB_READY.zip`: previously imported ZIP, 250 members CRC32/length checked according to [G06 QA](../results/g06/G06_03_ARCHIVE_QA_20261201.md). Its contained SHA256 entries were **not** independently recomputed in that audit.
- `scripts/g06_sentaurus/executed_archive/`: curated executed scripts committed as separate files.
- `results/g06/ALL_AC_RECORDS.csv`, `CASE_MANIFEST.csv`, `FINAL_SUMMARY.csv`, `FAILED.json`, `G06_SOURCE_SHA256_MANIFEST.txt`: directly GitHub-accessible.
- `results/ml/G02_ML_FINAL_450DOE_20261105.md` and accompanying numeric CSVs: report-facing final ML results; historically noted original notebook, full input and exact split were not yet uploaded at the time of that audit.
- `results/g02/`: V63 native pass audit and V65/V67 summary tables.
- `results/optimization/`: Sections 12A–13 audits and selected CSV results.
- `docs/VALIDATION_GATE.md`: original gate checklist. Some *initial* BLOCKED statuses persist despite later G06 descriptive studies; do not replace them with physical-validation PASS automatically. Distinguish a study being executed from its validation gate passing.

## Researcher-provided local original files (uploaded in 2026-12-02 conversation)
The following are **exact user-provided filenames**. A received-file name does not prove its bytes have been inspected or committed in this GitHub repository. The original uploads must be preserved until hash, parsing and archival verification.

| Original filename | Purpose | Proposed long-term repository path | Action status |
|---|---|---|---|
| `ML (11).ipynb` | Executed Section 1–10 final 450 DOE ML notebook | `notebooks/g02_ml_final/ML (11).ipynb` | **Not yet committed in this recovery** |
| `ML (13).ipynb` | Section 11B physical sensitivity | `notebooks/g02_ml_final/ML (13).ipynb` | **Not yet committed** |
| `ML (14).ipynb` | Section 12A Pareto optimization | `notebooks/g02_ml_final/ML (14).ipynb` | **Not yet committed** |
| `G02_FINAL_ML_450_ALL_SELECTED_R.csv` | Frozen final selected-run 450 DOE ML table | `data/g02_ml_final/G02_FINAL_ML_450_ALL_SELECTED_R.csv` | **Not yet committed** |
| `FYP_ML_FRESH_SPLIT_2026.csv` | 315/67/68 split membership | `data/g02_ml_final/FYP_ML_FRESH_SPLIT_2026.csv` | **Not yet committed** |
| `G02_V65_PhaseB_RESULTS.zip` | Raw 36-run V65 Phase B execution results | `archive/g02_original_evidence/` or durable external archive plus checksum | **Not yet committed** |
| `G06_COMPLETE_SENTAURUS_EVIDENCE_20261201.tar.gz` | Full 251 MB Sentaurus TDR, meshes, fields and raw execution evidence | Durable external archive, GitHub pointer/checksum only | **External; no full binary commit** |
| `CA1 final Tianchi.pptx` | Historical CA1 presentation | `archive/ca1_historical/` if publication appropriate | **Not yet committed** |
| `Tianchi CA1 report.pdf` | Historical CA1 submitted research report | `archive/ca1_historical/` if publication appropriate | **Not yet committed** |
| `Mail - Fang Tianchi - Outlook.pdf` | Sep 25–26 supervisor/consultant research feedback | Prefer concise paraphrase in `docs/`, keep original correspondence private | **Do not publish private email automatically** |

### Previously uploaded Section 13 source and Q3D proof
- `G02_SECTION13_Q3D_VERIFICATION_READY_20261105.zip` — previous source package reported to contain the unmodified V63 original production solver `G02_V63_H0_production_DOE_chunk_runner_SAFE_RESUME.py`.
- `G02_SECTION13_ONE_SHOT_ALL_FOUR_20261105.zip` — additional one-shot source package.
- `SECTION13_ALL_FOUR_EVIDENCE_20261105_132314.zip` — 6 successful / 2 pre-solve failed R3/R5 cases, actual Section 13 evidence.
- `G02_V67_FINAL_RESULTS.zip` — R1 Phase C raw results.
- Historical V63 source SHA256 recorded by the separate 2026-12-01 G06.2 recovery discussion: `1a4e5f16efcfa6ad5230eaa6dd487ed477a57377f0ad4b7447bcb4a3819b1a9b`. This value has **not been recomputed from the uploaded ZIP by this GitHub-only recovery register**; keep it labeled reported provenance pending independent binary verification.
- **Priority:** commit the exact original V63 `.py` to a new immutable provenance location once available via binary-safe transfer; do not manually rewrite `run_case` or replace the production methodology.

## Verification checklist before promoting any upload to 'archived'
1. Inspect ZIP/TAR entries and validate CRC/size, record SHA256 of both outer container and each deposited original artifact.
2. Validate notebook JSON; verify notebook source cell counts and notebook execution state WITHOUT running or retraining.
3. Check 450 CSV unique DOE IDs, parameter units, label columns, selected-run traceability; compare to historical ML audit.
4. Check frozen split shape and 315/67/68 membership, exact DOE set and no overlap.
5. For raw Q3D results compare manifests and original code hashes; preserve *unsuccessful* cases and warnings.
6. For raw G06 TAR verify SHA256 with historical reported `212eb3e3858df554653b5f38837514139ecedcf7fd2ae96c2a6d102d43e7ddb3`, then verify TDR/fields if a physically based claim depends on them. Never call a reported checksum independently checked unless calculated from source bytes.
7. If large blobs are not practical for regular GitHub commits, keep originals in a stable researcher-controlled archive and record exact paths, hashes, sizes, provenance and restoration instructions in Git.
8. Do not rewrite/overwrite previously executed methods or outputs. Add corrections as new audit records, with explicit supersession links.
9. Never publish private correspondence, secrets, full personal email addresses, license credentials or machine-specific confidential data without deliberate review.

## Known methodological gaps that must remain visible in CA2
- G02 full physical/domain validation OPEN; independently matched field-solver checks not demonstrated completed.
- Q3D's native 1 GHz metadata versus textual 1 kHz export header discrepancy remains OPEN.
- G02 nominal H0 lossy-Si body without explicit ohmic contact is not exactly matched by G06 contacted AC-floating or AC-grounded substrate.
- G06 2D planar AreaFactor approximation neglects 3D end fields; doping-to-rho mobility calibration remains OPEN; bias range not established as HBM operating voltage.
- Section 13 optimizer-selected designs have larger errors than held-out interpolation; OPT00662 has no valid Q3D verification due to initialization failures.
- No new voltage-conditioned ML model has been executed: report as motivated conditional future work rather than completed step 3.

## Next archival write priorities (not yet completed)
1. Source-identical V63 `.py` and three uploaded ML `.ipynb` originals.
2. Frozen ML input and split CSVs.
3. Stable pointer/checksum/restore index for original V65/V67 Q3D ZIPs and 251 MB Sentaurus archive.
4. README index link and additive updated status cross-reference in `docs/VALIDATION_GATE.md` only after checking file-level evidence.
