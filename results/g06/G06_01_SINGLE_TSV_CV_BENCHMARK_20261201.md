# G06.1 — Single cylindrical TSV MOS C–V benchmark
2026-12-01 SGT; run rerun_03. Execution and basic data QA PASS; physical validation OPEN. Archived at user-directed transition to G06.2. Existing Q3D/DOE/ML results unchanged.

## Objective
Prof Lim's September 26 advice: test bias dependence of self and mutual capacitance on representative cases, extend ML only if mutual bias sensitivity is significant. This single TSV measures substrate capacitance, not TSV-to-TSV mutual coupling.

## Model
Geometry from Section 11B training medians, not necessarily an existing DOE row: D=4.55362, H=37.677, tox=0.29933 µm; upstream P=15.14774 µm (not applicable here). Rcu=2.27681, Rox=2.57614, outer Si radius=15 µm. x axial, y radial, Cylindrical(yAxis=0). Cu represented by ideal inner oxide electrode; outer radial silicon contact grounded, no explicit axial-end contacts. Uniform p-type BoronActiveConcentration=1.4e15 cm^-3 (estimated nominal 10 ohm cm, NOT calibrated). T=300 K, assumed work function 4.65 eV. Fermi, doping-dependent mobility, SRH, Poisson Electron Hole. No explicit interface traps/fixed oxide charge. 4 threads, Blocked/ParDiSo, Digits=5. Equilibrium then 0 to -5 V prebias then -5 to +5 V with AC at 1 MHz and 1 GHz; Node(1), Exclude(Vg). Diagnostic voltages not verified HBM operating voltages.

## Scripts and execution
[Executed scripts](../../scripts/g06_sentaurus/G06_01/) reconstructed from conversation; not independently hash-compared with HPC files. SDE exit 0, 4 s, mesh 9752 vertices/19136 triangles, two materials, four mesh regions reported, conformal, bbox (0,2.27681) to (37.677,15), oxide planar area 11.2779 µm², min angle 0.22 degrees (quality concern). SVisual screenshot showed expected silicon/oxide and net p-type doping. SDevice completed 01:06:56, wallclock 346.44 s, CPU 525.64 s, peak memory 456 MB, exit 0, 102 successful AC evaluations per frequency. Python standard library extraction passed count, finite, positive C, strictly increasing voltage checks; non-sampled report voltages linearly interpolated.
HPC: login node schrodinger01, compute landauer46, Slurm allocation 2117 (4 CPU, 8 GB, 4 h). On compute node run /apps/containers/scripts/sentaurus/version/loadSentaurusTCADEnv_v1_2.sh --shell; tcsh; module load local; module use /usr/local/modulefiles/eda; module load synopsys/license; module load synopsys/sentaurus/V-2023.09; bash. The short module names resolve prerequisite mismatch; no system changes. Use Bash for quoted heredocs. Workbench GUI opened but Save As failed, so direct CLI workflow. Earlier interrupted runs retained locally; Ctrl+C interrupts solver, use mouse selection to copy. SSH disconnect released old allocation; reconnect and check squeue on login host, not inside container. Run SDE with sde -nowait -e -l 01_geometry.scm; SDevice with sdevice --exit-on-failure 02_cv_des.cmd; python3 03_analyse_cv.py. Use unique run directories, preserve logs; prior awk progress bar reports per-ramp target, not total progress.

## Results
Analytical ideal cylindrical Cox = 2*pi*eps0*3.9*H/ln((r+tox)/r) = 66.182541 fF.
| Metric | 1 MHz | 1 GHz |
|---|---:|---:|
| C(-5 V) fF | 65.509262 | 59.661655 |
| Cmin fF | 39.277343 | 38.046485 |
| V at min | 4.3478 | 4.2478 |
| C(+5 V) fF | 39.2806 | 38.0504 |
| C(0 V) fF | 56.8718 | 52.8732 |
| C(1.2 V) fF | 44.4587 | 42.6018 |
| Delta 0 to 1.2 V | -21.826% | -19.426% |
| C(-5 V) vs Cox | -1.0173% | -9.8529% |

[Reported 11-point CSV](G06_01_CV_reported_points_20261201.csv). 1 GHz 0-to-1.2 V difference 10.2714 fF, larger than prior typical self ML MAE, but unmatched geometry so not a direct ML validation. C-V shape consistent with p-type MOS accumulation/depletion/high-frequency inversion response; carrier field verification pending. 1 MHz is not necessarily quasi-static. Frequency dependence includes silicon transport and series resistance; mechanisms not separated. No claim about mutual capacitance or voltage necessity for ML.

## Raw evidence inventory
HPC ~/FYP_Sentaurus/G06_01_Single_TSV_CV/01_geometry.scm, 01_geometry.log, tsv_single_msh.tdr, tsv_single_bnd.tdr, tsv_single_msh.cmd/log. Successful run ~/FYP_Sentaurus/G06_01_Single_TSV_CV/rerun_03/: 02_cv_des.cmd, 02_cv_console.log, tsv_cv_des.log, sweep_tsv_ac_ac_des.plt (204 records, 20K), sweep_C_tsv_cv_des.plt, init_C_tsv_cv_des.plt, state_equilibrium_C_des.tdr, state_negative5V_C_des.tdr, state_positive5V_C_des.tdr and matching circuit sav files, C_tsv_fields_des.tdr, 03_analyse_cv.py, G06_01_CV_results.csv (14K, full 204 records). Raw files not accessible through GitHub connector and not yet uploaded. Only reported points are committed; do not fabricate missing records. Preserve full raw files locally and obtain hashes when transferred.

## Remaining checks and handoff
Mesh refinement and domain sensitivity, calibrated rho from carrier/mobility, carrier distributions, model assumptions (doping type/work function), AC units/convention and operating bias justification. G06.1 preliminary execution accepted for progression, not full validation. G06.2 work directory ~/FYP_Sentaurus/G06_02_Mutual_Capacitance created. Need reproduce actual Q3D net layout and reference boundary, use non-axisymmetric cross-section with verified height scaling or 3D; extract CAA,CBB,CAB,CBA and distinguish substrate contribution. Compare common-mode and single-ended bias with fixed frequency; use absolute and relative variations versus numerical uncertainty and engineering tolerance, with ML error as context only. G06.2 scripts not yet accepted; do not commit iterative prototypes. Existing G02 validation gate stays unchanged and open.
