# G06.2 / G06.2C — GSSG bias and substrate-reference investigation (2026-12-01)
Status: executed preliminary TCAD study; physical cross-solver equivalence OPEN. Do not alter frozen Q3D 450 DOE, ML labels, or optimization results.

## Provenance and scope
Numerical results below are researcher-pasted terminal outputs, not an independent reparse of HPC raw files. Sentaurus V-2023.09, landauer46, 4 threads, Python 3.6.8. Working directory `~/FYP_Sentaurus/G06_02_Mutual_Capacitance`. 2D planar transverse GSSG, AreaFactor=37.677 (height scaling assumption; independently verify 2D units), D=4.55362, P=15.14774, H=37.677, tox=0.29933 µm; p-type BoronActiveConcentration=1.4e15 cm^-3 nominal 10 ohm cm (not calibrated); T=300 K, workfunction 4.65 eV assumed, Fermi, doping-dependent mobility, SRH, coupled Poisson/electron/hole. No verified interface traps/fixed oxide charge. Ground TSVs at 0 V. 13 points 0–1.2 V at 0.1 V intervals, 1 GHz small-signal; this voltage range is an investigation assumption, not established HBM operating bias. Common VA=VB; single VA swept, VB=0. Signed C_AB retained; Cm here means negative average off-diagonal, not a universal electrostatic mutual at finite frequency.

## Original Q3D H0 recovery — direct source evidence
Two researcher-uploaded ZIPs contain identical 54,787-byte G02_V63_H0_production_DOE_chunk_runner_SAFE_RESUME.py, SHA256 1a4e5f16efcfa6ad5230eaa6dd487ed477a57377f0ad4b7447bcb4a3819b1a9b (rechecked from ZIPs this turn).
- G02_SECTION13_Q3D_VERIFICATION_READY_20261105.zip: original V63 source under Section13_Q3D_Verification/, fresh per-candidate runner, manifest/provenance, build_manifest.py, four dry-run logs and README.
- G02_SECTION13_ONE_SHOT_ALL_FOUR_20261105.zip: identical V63 source at root, G02_SECTION13_FRESH_Q3D_VERIFY.py, G02_SECTION13_RUN_ALL.py, RUN_ALL_FOUR_Q3D.bat, build_manifest.py, reconstructed four-case manifest CSV/provenance JSON and READMEs. Priority recovery package.
- SECTION13_ALL_FOUR_EVIDENCE_20261105_132314.zip: ALL_RUNS summary JSON and four launcher logs; PER_CANDIDATE nested evidence ZIPs for OPT03671, OPT01697, OPT02901, OPT00662. Historical verification evidence, not new TCAD data.
- G02_V67_FINAL_RESULTS.zip: 137 archive entries, case result JSON, native matrix exports, convergence, profiles and messages for final targeted refinement; not the full 450 DOE raw archive or source.
Local Windows root documented in README: C:\CA2 result V2; Section 13 launcher documented at C:\CA2 result V2\SECTION13_VERIFY\G02_SECTION13_RUN_ALL.py. Exact location of uploaded ZIP backups on Windows not verified. ZIPs not uploaded to Git by this documentation commit. Historical source recovery still needed for V64–V67 and full ML notebook/manifest/split. Do not infer all executed scripts exist in Git.

Source lines 112–119: topology_centers uses centered 1D coordinates x=(i-(N-1)/2)P, y=0. GSG: -P,0,+P = GROUND_L,SIG_A,GROUND_R; GSSG: -1.5P,-.5P,+.5P,+1.5P = GROUND_L,SIG_A,SIG_B,GROUND_R; GSGSG: -2P,-P,0,+P,+2P = GROUND_L,SIG_A,GROUND_M,SIG_B,GROUND_R. Lines 172–179: margin=25 µm, threshold=10000 S/m, si_explicit_net=False, backside_contact=False, contact_variant=none, contact_gap=0, Higher/Iterative, per_error=.5%, max_pass=22, frequency=1000 MHz. Lines 223–246: xmin=xfirst-D/2-tox-25; xmax=xlast+D/2+tox+25; ylim=D/2+tox+25; Lx=(N-1)P+D+2tox+50, Ly=D+2tox+50, Lz=H. Silicon, annular oxide and Cu all z=0..H. Vacuum boolean cutters removed. No final air box/pads/additional dielectric in H0. Only Cu cores assigned nets; lines 247–265 conditional Si net and backside patch branches disabled. Silicon eps_r=11.7, oxide eps_r=3.9 and sigma=0, Cu built-in; Si sigma=100/rho(ohm cm) S/m. H0 finite lossy dielectric with Q3D infinity reference, NOT grounded Si surfaces and NOT automatically an isolated semiconductor. Exact solver exterior BVP not established by Python. Native 1 GHz matrix metadata reported previously; text export 1 kHz header discrepancy remains open.
References: docs/G02_MODEL_FREEZE_RESEARCH_MAXWELL_V40_PLAN_20261102.md, docs/G02_V43_HEIGHT_TOPOLOGY_PILOT_PROTOCOL_20261103.md, results/g02/G02_V63_450POINT_PASSWISE_CSELF_CMUTUAL_AUDIT_20261104.md, results/optimization/G02_SECTION13_RUNNER_READINESS_20261105.md.

## G06.1 benchmark context
Single TSV cylindrical MOS, 1 GHz C(0)=52.8732 fF, C(1.2)=42.6018 fF, reduction 19.426%; 1 MHz reduction 21.826%. Ideal Cox=66.182541 fF. See G06_01_SINGLE_TSV_CV_BENCHMARK_20261201.md. Carrier mechanism, doping calibration and domain convergence remain open.

## G06.2 original contacted geometry
Four outer silicon edges tied to substrate=0 DC and AC. Margin from outer TSV CENTER, not oxide edge; initial 15 µm. Mesh 30,949 vertices / 60,618 triangles reported. Baseline common solver 73.06 s, single 71.43 s, both exit 0. CAA 51.638256->41.958900 fF (common -18.7445%); single 51.638256->41.961008 (-18.7405%); CBB common 51.638705->41.955665 (-18.7515%); single 51.638705->51.626677 (-0.0233%). Both report reciprocal CAB/CBA, positive diagonals/determinant, nonpositive offdiagonals and nonnegative row sums. These checks are not sufficient physical validation of finite-frequency Y.

| Center margin / mesh | Bias | Cm(0) fF | Cm(1.2) fF | signed delta fF | reduction % |
|---|---|---:|---:|---:|---:|
|15 original|common|1.820948|0.940505|-0.880443|48.3508|
|15 original|single|1.820948|1.319707|-0.501241|27.5264|
|15 fine|common|1.8202|0.9428|-0.877395|48.2033|
|15 fine|single|1.8202|1.3208|-0.499407|27.4369|
|30 original settings|common|4.7473|2.6641|-2.083182|43.8817|
|30 original settings|single|4.7473|3.5795|-1.167743|24.5982|

Rounded endpoints for fine and 30 µm from console; deltas retain reported precision. Fine mesh max pointwise differences CAA/CBB/CAB: common .0539/.0520/.2444%, single .0544/.0500/.0822%; bias delta differences CAB .003048/.001834 fF. All eight coefficient screens <1% including CBA; only fixed 15 µm mesh sensitivity, not universal convergence proof. 30 µm max pointwise CAB difference 183.2612% common, 171.2362% single; CAA 6.9629% both; CBB 6.9662/7.0593%. Domain enlargement moves a physical grounded contact; not merely numerical boundary truncation. 45 and 60 µm cases also all solved:
| Margin | mode | max CAB difference vs 15 (%) | abs bias delta difference vs 15 (fF) | solver s |
|---|---|---:|---:|---:|
|30|common|183.2612|1.202739|90.2|
|30|single|171.2362|0.666503|89.3|
|45|common|302.3834|1.803670|226.6|
|45|single|276.9239|0.993017|224.6|
|60|common|382.4917|2.102013|218.3|
|60|single|344.7522|1.149647|216.8|
45/60 absolute endpoints and signed deltas not supplied in console yet; no invented values. All 10 sweeps (130 raw AC points) completed; stop expanding domain. Initial validation_20261201_013123 failed before solves due exact whitespace match and Python text=True; v2 repaired with whitespace regex/universal_newlines. Successful validation_20261201_013205 and domain_extension_20261201_014258; preserve failed batch. Scripts 01_gssg_geometry.scm, 02_gssg_common_des.cmd, 03_analyse_gssg_common.py, single_ended/02_gssg_single_des.cmd, single_ended/03_analyse_gssg_single.py, 04_validate_gssg.py, 04_validate_gssg_v2.py, 05_domain_extension.py. G06_02_DOMAIN_DIAGNOSTIC.csv reported saved. G06_02_ALL130_AC_RECORDS.csv, G06_02_ALL10_CASE_SUMMARY.csv and ~/FYP_Sentaurus/G06_02_EVIDENCE_20261201.tar.gz were proposed archive outputs; creation not confirmed.

## G06.2C exact lateral geometry and AC reference
M_center=25+D/2+tox=27.57614 µm, X=100.59550, Y=55.15228, H=37.677 µm. X bounds ±50.29775, Y ±27.57614. Matches V63 lateral cross-section, NOT full 3D end fields or BVP. Retain contacted geometry; substrate terminal node3 with Vs=0 DC; ground TSV nodes0; signals nodes1/2. Extract 3x3 Y=G+jωC with Node(1 2 3) Exclude(Va Vb Vs). Grounded case Yss; AC floating terminal imposes small-signal I3=0 by Schur complement Yeff=Yss-Ys3*Y33^-1*Y3s; Ceff=Im(Yeff)/ω. DC substrate still grounded in both cases. Never equate this metal/ohmic contacted AC floating terminal to no-contact silicon or infinity reference.

| configuration | -offdiag(0) fF | -offdiag(1.2) fF | signed delta fF | change % |
|---|---:|---:|---:|---:|
|GROUNDED_COMMON|4.370321|2.429197|-1.941124|-44.416|
|AC_FLOAT_COMMON|13.346055|9.587121|-3.758934|-28.165|
|GROUNDED_SINGLE|4.370321|3.279783|-1.090538|-24.953|
|AC_FLOAT_SINGLE|13.346055|11.307880|-2.038175|-15.272|

2 successful sweeps (26 original operating points, 52 derived records), no failed runs in resumed final summary. Mesh 10.3 s, common 92.7 s, single 90.8 s. First single interrupted by Ctrl+C, preserved in INTERRUPTED_SINGLE_20261201_022716; resume reused mesh and completed common. Scripts 06_boundary_alignment.py and 06_boundary_alignment_resume.py. Evidence directory ~/FYP_Sentaurus/G06_02_Mutual_Capacitance/boundary_alignment_20261201_022444; mesh_contacted/gssg_msh.tdr; THREE_TERMINAL_COMMON and THREE_TERMINAL_SINGLE each FULL_3X3_RAW.csv, raw AC .plt, deck, solver.log; ALL_RECORDS.csv, SUMMARY.csv. Raw files not independently inspected this turn. Contactless preflight printed geometry lines 61–80: substrate contact set and four find-edge-id assignments at Ymin/Ymax/Xmin/Xmax. Contactless stage intentionally deferred; CONTACTLESS_REVIEW.txt. No contactless solve completed. Full matrix diagnostics and reduction residuals still need raw review; exit 0 alone not physical approval.

## Interpretation and stop rules
Bias effect persists across tested grounded margins and both contacted AC references. In nominal 15/30 µm grounded cases common fractional drop ~44–48%, single ~25–28%; matched geometry AC floating fractional drop smaller but absolute drop larger. Baseline CAA dominated by own bias, not adjacent bias in tested case. MOS depletion/carrier response plausible, not confirmed by field/carrier plots. GSSG previous held-out CAB MAE .782475 fF: original common .880443/MAE=1.1252, single .501241/MAE=.6406; aligned grounded and AC-floating absolute changes exceed MAE, but not matched Q3D prediction errors and not sufficient to decide retraining. Need compare exact 0 V Q3D reference at matched geometry, effective resistivity and boundary/observable. No claim universal trend across geometry/topology or bias, no extrapolation to real HBM die. No ML retraining now.
Next: verify raw 3x3 complex Y and Schur residual, investigate contactless DC carrier constraints and exterior electrostatic boundary with small pilot (do not just delete electrode and call equivalent), calibrate rho via bulk mobility/conductivity, check actual operating voltage, field/carrier profiles and representative mesh; then limited GSSG/GSGSG rho=1/10/100 and geometry cases, decide voltage feature only after scope/uncertainty review. No further arbitrary domain expansion. If equivalence not achievable, report separate boundary hypotheses and limitations. G02 physics gate remains OPEN; G06 physical validation OPEN.
