# G02 ML V3 — Optimization-aware surrogate redesign protocol (2026-11-30)

**Status: study design only. ML V3 is NOT yet trained and has no claimed results.** Existing ML V2/fresh-2026 models and independent Section 13 verification results remain preserved as completed evidence, including unfavourable results.

## Motivation from observed evidence
Original selected-R source CSV inspected: `G02_FINAL_ML_450_ALL_SELECTED_R.csv` has **450 rows, 30 columns**; topology GSG/GSSG/GSGSG, substrate rho=1/10/100 ohm-cm, exactly **50 cases in each of nine strata**. Physical geometry span: D 3.01077–5.98836 µm, P 10.04155–19.96818 µm, H 25.01409–49.91207 µm, tox 0.10119–0.49972 µm.
- Original new-split 68-case holdout: strong interpolation results (~0.97–0.99 per-topology mean R² for tested candidates).
- Prior Section 12A 36,828 model predictions: **83 tested matrix validity failures**, 82 in GSGSG/rho100 and 1 in GSSG/rho100, despite zero at original 450 points.
- Prior Section 12B test: OPT00662 expected CAB -0.003095 fF with 4/9 local sign-invalid perturbations. Q3D did **not solve this case** (PyAEDT design-initialization failure); cannot call physically disproved.
- Fresh Section 13 Q3D R5: OPT03671 CAA relative error 4.85%; OPT01697 CAA/CBB/CAB 12.46/11.94/10.23%; OPT02901 CAA/CBB/CAB 11.03/13.25/**24.78%**. R3–R5 differences <=0.30%, so solver mesh-policy differences observed are smaller than ML error.
- Some new candidate nearest *same topology/rho* training neighbors are at normalized 4D geometry distances 0.3958–0.4873 (heuristic, not calibrated uncertainty). At the old train split, only about 35 cases per 9-stratum group. These observations suggest **distribution shift / sparse coverage and optimizer exploiting errors**, but neither is definitively established as the sole cause.
- Original simulator/exports requested 1GHz while some native matrix text headers show 1kHz; frequency provenance requires separate resolution. Do not silently assert this is settled.

## Versioned goals
G1: Learn capacitance coefficients with reliable interpolative accuracy.
G2: Bound errors near geometry edges and model-selected minima; prevent Maxwell-inconsistent predictions.
G3: Validate *optimization utility*, not merely regression R², via previously unobserved Q3D evaluations and matched baselines.

## Required design before new training
1. Archive source 450 selected-R labels and QA, previous notebook, exact original split and all negative verification results; enforce read-only or immutable copy.
2. Data audit by topology/rho, target sign, component units and magnitudes, selected-R passwise convergence. Keep all 450 original points with 3 explicitly flagged <1%-criterion exceptions as published; predeclare both 450 and 447 sensitivity analyses, do not selectively remove points to improve scores.
3. Compare models in a modest predeclared matrix: existing pooled target-wise SVR baseline, topology-specific SVR, GPR (with calibrated uncertainty), and structurally constrained coefficient parameterization (e.g. predict log positive diagonals and log negative mutual magnitude, then check determinant/row-sum margin). Avoid claiming parameterization enforces full positive definiteness unless explicitly implemented and tested.
4. Geometry-blocked evaluation **within each topology x rho** (e.g. held-out geometric clusters/space-filling blocks) alongside existing random stratified splits, with preprocessing fitted *inside training folds*. Track target-wise MAE fF, normalized MAE, worst-case error, errors versus nearest same-group DOE distance and at domain boundaries, fraction of matrix violations, learning curves. Geometry blocks must be predeclared; no tuning on evaluation blocks.
5. Assess training-data coverage. If optimizer-selected designs have inadequate local support, acquire **new Q3D training data around these regions** via an independent active-learning/batch plan, separating training acquisition from a newly frozen external verification set. Additional data may be more valuable than architecture-only tuning.
6. Optimization-stage evaluation: objective and constraints frozen before search, physically credible Pareto fronts and guard against near-zero CAB zero-crossing; record every attempted design and invalid prediction. Compare every verified Q3D result to a matching same-topology/rho Q3D baseline.
7. **Evaluation independence:** Three previously verified optimizer-selected cases are ALREADY SEEN and influenced redesign. They may be used diagnostically, but cannot be advertised as a newly untouched unbiased V3 test. OPT00662 attempted but Q3D absent; retain it and evaluate only after solving initialization. A *new pre-registered independent Q3D test* will be necessary for unbiased post-redesign optimization claims.
8. Do not report V3 as an improvement until rerun metrics and fresh verification exist. If it fails, preserve failure with reason.

## Recommended immediate first task
Produce V3 Section 0 audit notebook (read-only dataset QC + split/coverage geometry + original candidate distance analysis) before selecting hyperparameters. Decide architecture or additional DOE based on results rather than assuming another grid search will fix spatial coverage.

Upstream [final 450-DOE ML record](G02_ML_FINAL_450DOE_20261105.md), [Section 13 validation failures](../optimization/G02_SECTION13_ALL_FOUR_VERIFICATION_AUDIT_20261105.md), [Section 12A optimization anomaly](../optimization/G02_SECTION12A_PARETO_AUDIT_20261105.md).
