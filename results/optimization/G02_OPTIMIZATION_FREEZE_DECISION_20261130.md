# G02 optimization outcome — provisional research freeze (2026-11-30)

**Decision:** Freeze the current 450-DOE source data, reported ML models, and Q3D-verified optimization results for FYP reporting. No further ML tuning, candidate search, or additional training DOE are required for the current milestone. This is an evidence-scoped research freeze, **not** proof of global optimality or complete HBM electrical validity.

## Matched baseline comparisons
Baseline is the **lowest original Q3D-extracted target among 50 DOE** in the identical topology and ρ=10 Ω·cm stratum, computed from `G02_FINAL_ML_450_ALL_SELECTED_R.csv`. Fresh optimized candidates were evaluated using independent Ansys Q3D R5. Reduced coupling for GSSG/GSGSG uses absolute negative off-diagonal Maxwell CAB.

| Topology | Objective | Baseline original DOE | Original Q3D baseline fF | New candidate | Fresh Q3D R5 fF | Improvement relative to observed best | Footprint proxy difference |
| --- | --- | --- | ---: | --- | ---: | ---: | --- |
| GSG | CAA | DOE0250 | 16.768236 | OPT03671 | 15.528313 | -7.39% | -69.81% |
| GSSG | abs(CAB) | DOE0351 | 5.990910 | OPT01697 | 5.361015 | -10.51% | -40.14% |
| GSGSG | abs(CAB) | DOE0414 | 4.161170 | OPT02901 | 3.961198 | -4.81% | +54.55% |

Percent improvement is (new - baseline)/baseline ×100, so negative = reduced target. Footprint proxy is P², not actual HBM package footprint.

## Essential qualifications — preserve in report
1. Optimized point surrogate relative errors versus Q3D: OPT03671 CAA ~4.85%; OPT01697 [CAA,CBB,CAB] ~[12.46%,11.94%,10.23%]; OPT02901 ~[11.03%,13.25%,24.78%]. A good prior held-out random R² is insufficient to infer uniformly accurate optimizer-selected predictions.
2. Section 12A produced 83 physical matrix validity failures in new geometries, with GSGSG rho100 concentrated failures; Section 12B OPT00662 had 4/9 local positive-CAB violations. OPT00662 Q3D attempt failed in PyAEDT design initialization, thus no physical CAB result. Do not report it as confirmed/disproved.
3. Successful R3/R5 mesh-policy component differences ~0.020–0.300%, but native consecutive-pass audit and 1 GHz request vs 1 kHz matrix-header discrepancy not resolved by these comparisons. Q3D simulation is the reference, not vendor/measurement ground truth.
4. These three fresh successes show improvements over the **best 50 previously observed Q3D cases in corresponding group**, not mathematical global optimality, not a statistically representative optimization generalization rate, and not a power/performance-area signoff result.
5. Separate `LOCAL_GP_9_UNVERIFIED_PROPOSALS.csv` contains new local GP proposals, **not Q3D-validated results**. Do not mix them with three verified optimized designs; no further tuning or verification is planned at this freeze.
6. No alteration of any of the 450 source labels or removal of original convergence exceptions.

## Final report positioning
'Within a fixed 450-design Q3D reference dataset, surrogate-guided optimization generated three geometries independently evaluated by Q3D. Compared with the lowest simulated objective in each corresponding 50-design topology/resistivity subgroup, the Q3D-confirmed reductions were 7.39% (GSG self), 10.51% (GSSG mutual), and 4.81% (GSGSG mutual). The first two also reduced a P² compactness proxy, while the third required greater footprint. This establishes several improved designs relative to the sampled DOE baseline, while acknowledging large surrogate errors at selected extrema and a fourth unresolved candidate.'

**Status as of freeze:** Acceptable FYP research milestone; do not adjust results post hoc to conceal failure modes. Existing remaining work is clear report writing/figures/provenance—not additional ML or DOE.
