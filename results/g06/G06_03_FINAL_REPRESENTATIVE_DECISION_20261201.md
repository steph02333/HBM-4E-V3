# G06.3 final representative campaign and decision — 2026-12-01
Evidence level: researcher terminal transcript, not independently parsed full raw archive. All 11 configurations, 19 actual sweeps (17 new + 2 reused R05), 247 raw operating points, 494 derived records, FAILED=[] and extraction complete reported. G06 physical validation OPEN. No more broad sweeps recommended.
## Archive recovery
HPC ~/FYP_Sentaurus/G06_COMPLETE_SENTAURUS_EVIDENCE_20261201.tar.gz, reported 251M, SHA256 212eb3e3858df554653b5f38837514139ecedcf7fd2ae96c2a6d102d43e7ddb3, created Dec 1 11:54. User uploaded archive; container access failed this turn, so checksum not independently verified and exact source bytes/full CSV not committed. Do not claim otherwise. Archive contains G06_01_Single_TSV_CV and G06_02_Mutual_Capacitance per tar command. Preserve local original. Working directory ~/FYP_Sentaurus/G06_02_Mutual_Capacitance; executed runner 08_final_representative_batch.py; output G06_03_FINAL_REPRESENTATIVE/ with CASE_MANIFEST.csv (780 B), ALL_AC_RECORDS.csv (131K), FINAL_SUMMARY.csv (24K), FAILED.json, R01–R11 mesh/decks/raw data/fields/markers; R05 reused boundary_alignment_20261201_022444. Earlier run interrupted after seven new sweeps; resumed from MESH_OK/SOLVE_OK, all remaining ten completed. Slurm accounting disabled, cause of interruption unknown. Previous scripts and exact V63 source/ZIP recovery index: [G06.2 report](G06_02_GSSG_BIAS_BOUNDARY_ALIGNMENT_20261201.md).
## Design
Section 11B training-median geometry D4.55362 P15.14774 H37.677 tox.29933 µm, not actual selected DOE IDs. GSG/GSSG/GSGSG x centered, y=0, 25 µm from oxide outer edge; 2D planar AreaFactor H, no 3D end effects. Nominal rho 1/10/100 ohm cm mapped to NA 1.5e16/1.4e15/1.4e14 cm^-3, not mobility-calibrated. 300K, workfunction4.65 assumed, Fermi, Mobility(DopingDependence), SRH. 1 GHz; VA=0–1.2 in .1 V steps; VB=VA common or 0 single; GSG single only. Ground TSVs fixed zero. Substrate outer edges contacted at DC zero, either AC ground or AC floating via full complex Y Schur complement (I_sub=0). Neither is demonstrated equivalent to Q3D H0 no explicit substrate electrode. R10/R11 tox .10127/.49972 at GSGSG rho100, margin maintained from oxide; oxide change also changes physical substrate extent slightly. G06.2 mesh sensitivity passed only at original M15 GSSG rho10. No general mesh proof.
## Full reported endpoint table
Each row: ID/topology/rho/tox/bias/reference; CAA0,C AA1.2; CBB0,CBB1.2; Cm0,Cm1.2 in fF, Cm=-average signed offdiag. NA for GSG. Six decimal transcript precision, not raw CSV.
|ID|Topology|rho|tox|Bias|AC ref|CAA0|CAA1.2|CBB0|CBB1.2|Cm0|Cm1.2|
|---|---|---:|---:|---|---|---:|---:|---:|---:|---:|---:|
|R01|GSG|1|0.29933|S|G|63.689852|61.770988|NA|NA|NA|NA|
|R01|GSG|1|0.29933|S|F|42.540308|41.674398|NA|NA|NA|NA|
|R02|GSG|10|0.29933|S|G|48.522338|40.224159|NA|NA|NA|NA|
|R02|GSG|10|0.29933|S|F|35.8426|30.802359|NA|NA|NA|NA|
|R03|GSG|100|0.29933|S|G|13.984045|13.925659|NA|NA|NA|NA|
|R03|GSG|100|0.29933|S|F|12.554162|12.290148|NA|NA|NA|NA|
|R04|GSSG|1|0.29933|C|G|63.700757|61.748653|63.699566|61.748787|0.106281|0.097073|
|R04|GSSG|1|0.29933|C|F|47.853678|46.6242|47.853077|46.624265|15.953066|15.221561|
|R04|GSSG|1|0.29933|S|G|63.700757|61.748324|63.699566|63.699913|0.106281|0.101581|
|R04|GSSG|1|0.29933|S|F|47.853678|46.742103|47.853077|47.72943|15.953066|15.582436|
|R05|GSSG|10|0.29933|C|G|48.469672|40.159727|48.470543|40.162474|4.370321|2.429197|
|R05|GSSG|10|0.29933|C|F|39.494188|33.002337|39.494559|33.004017|13.346055|9.587121|
|R05|GSSG|10|0.29933|S|G|48.469672|40.173557|48.470543|48.421683|4.370321|3.279783|
|R05|GSSG|10|0.29933|S|F|39.494188|33.531558|39.494559|38.769076|13.346055|11.30788|
|R06|GSSG|100|0.29933|C|G|14.00125|13.777638|14.001498|13.774068|3.988318|3.452977|
|R06|GSSG|100|0.29933|C|F|12.95284|12.573265|12.953082|12.57131|5.036731|4.656542|
|R06|GSSG|100|0.29933|S|G|14.00125|13.954452|14.001498|13.858559|3.988318|3.762895|
|R06|GSSG|100|0.29933|S|F|12.95284|12.760953|12.953082|12.844353|5.036731|4.907587|
|R07|GSGSG|1|0.29933|C|G|63.70995|61.749476|63.710239|61.751376|0.054681|0.050327|
|R07|GSGSG|1|0.29933|C|F|51.03378|49.692178|51.033954|49.693337|12.730908|12.107995|
|R07|GSGSG|1|0.29933|S|G|63.70995|61.749436|63.710239|63.710281|0.054681|0.05246|
|R07|GSGSG|1|0.29933|S|F|51.03378|49.766911|51.033954|50.955319|12.730908|12.415184|
|R08|GSGSG|10|0.29933|C|G|48.471088|40.228481|48.47022|40.2288|1.820243|1.100052|
|R08|GSGSG|10|0.29933|C|F|41.341399|34.780524|41.340655|34.780666|8.949869|6.548098|
|R08|GSGSG|10|0.29933|S|G|48.471088|40.236583|48.47022|48.455849|1.820243|1.420349|
|R08|GSGSG|10|0.29933|S|F|41.341399|34.971868|41.340655|41.099894|8.949869|7.666811|
|R09|GSGSG|100|0.29933|C|G|14.001485|13.954017|14.001708|13.953892|0.446062|0.463647|
|R09|GSGSG|100|0.29933|C|F|13.12342|12.972376|13.12363|12.97212|1.324134|1.445354|
|R09|GSGSG|100|0.29933|S|G|14.001485|13.953712|14.001708|14.003732|0.446062|0.464117|
|R09|GSGSG|100|0.29933|S|F|13.12342|12.962264|13.12363|13.148724|1.324134|1.41206|
|R10|GSGSG|100|0.10127|C|G|14.99603|15.381088|14.995994|15.385761|0.409923|0.46189|
|R10|GSGSG|100|0.10127|C|F|14.136599|14.379308|14.136591|14.383054|1.26934|1.464134|
|R10|GSGSG|100|0.10127|S|G|14.99603|15.379854|14.995994|14.998409|0.409923|0.443118|
|R10|GSGSG|100|0.10127|S|F|14.136599|14.365285|14.136591|14.160694|1.26934|1.38762|
|R11|GSGSG|100|0.49972|C|G|13.137026|12.793192|13.136892|12.793609|0.479393|0.46326|
|R11|GSGSG|100|0.49972|C|F|12.229975|11.8298|12.229856|11.830003|1.386437|1.42676|
|R11|GSGSG|100|0.49972|S|G|13.137026|12.793485|13.136892|13.138164|0.479393|0.477751|
|R11|GSGSG|100|0.49972|S|F|12.229975|11.823196|12.229856|12.249175|1.386437|1.42667|
C=common, S=single, G=AC grounded, F=AC floating (DC grounded). All CAA positive across curves per transcript; max CAB/CBA discrepancy reported 2.8244e-13 fF. Not independent passivity or field validation.
## Objective findings and decision
Nominal rho10 CAA grounded common (GSG single) decreases 17.005–17.145%, ~8.24–8.31 fF; rho1 ~3%, rho100 ~0.34–1.60%. At rho10 common Cm falls GSSG 44.416% grounded/28.165% floating, GSGSG 39.566%/26.836%; single 24.953%/15.272% and 21.969%/14.336%. Absolute common changes 1.941124/3.758934 fF GSSG and .720191/2.401771 GSGSG. Previous CAB MAE .782475 and .476250 fF: largest endpoints ~4.80x/5.04x. Threshold is descriptive error scale, not significance test or matched BVP. R04 grounded change .009208 fF despite 8.664%; R07 floating common .622913 fF exceeds GSGSG MAE even at rho1. R09 rho100 Cm increases with bias under both AC references; thin oxide R10 also increases CAA, so universal decreasing correction invalid. R09/R10/R11 zero-bias Cm increases with tox under both references, qualitative agreement with prior Section11B surrogate anomaly, not same-BVP validation. Common/single comparisons show dependence on both VA/VB. GSG no signal-signal mutual. Substrate AC reference is a dominant uncertainty (e.g. R04 Cm0 .106281 vs15.953066). GSGSG combines greater spacing and ground shielding, not isolated shielding effect.
Prof 1: implemented finite conductivity Q3D and requested topologies; doping not explicitly resolved by Q3D, real substrate boundary/physical validation open. Prof 2: representative TCAD sweep completed under specified hypotheses; 0–1.2 V not proven HBM voltage range. Prof 3: evidence supports conditional voltage feature investigation, not blanket retrain. Freeze old 450 DOE and ML; recommend proceed only with a bounded voltage-dependent feasibility/extension after checking actual voltage range, substrate reference, bulk rho calibration, representative mesh (including high-rho small Cm), field/carrier physics, 2D units and consistent Q3D baseline. Do not merge absolute TCAD and Q3D labels or claim bias correction valid for H0. If thesis scope/time excludes further extension, report voltage dependence as quantified limitation and future work, explicitly not completed Prof step3. No further broad Sentaurus sweep necessary for descriptive conclusions. Exact raw files and executed scripts still pending archive recovery; do not regenerate and label originals.
