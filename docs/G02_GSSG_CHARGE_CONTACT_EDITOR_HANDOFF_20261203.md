# Handoff for CA2 slide/report editing — supplementary GSSG charge-contact diagnostic (2026-12-03)

## Read these first (priority order)
1. [Full, auditable experiment and limitations](../results/g02/charge_contact_one_shot_20261203/README.md)
2. [Unmodified uploaded 5-terminal C/G export](../results/g02/charge_contact_one_shot_20261203/Original_5net_Maxwell_C_default.txt)
3. [Recalculated 5-terminal charge sums](../results/g02/charge_contact_one_shot_20261203/FIVE_TERMINAL_CHARGE_SUMS.csv)
4. [Executed Python source version](../scripts/diagnostics/CA2_GSSG_ONE_SHOT_SUB_CONTACT.py) (prior fix commit `ed78ec0`; no new simulation here)
5. [Execution log](../results/g02/charge_contact_one_shot_20261203/RUN_LOG.txt) and [geometry/net manifest](../results/g02/charge_contact_one_shot_20261203/RUN_MANIFEST.txt)
6. [Original gate tracker](VALIDATION_GATE.md): G02 remains OPEN.

## Why this material exists

The main 2026-12-02 CA2 slides/report said complete charge/reference closure remained OPEN because exported ML matrices retain signals only (GSSG: CAA,CBB,CAB). On **2026-12-03**, a **single** fresh CG-only Q3D exploratory run with the nominal GSSG geometry + externally attached side-face silicon-contact *proxy* yielded an unreduced five-net Maxwell C/G export. This makes the individual retained conductor response visible without inferring all ground charge from the 2x2 signal matrix. It does NOT complete the physical-validation gate.

## Final ready-to-insert factual text (scientific English)

> A supplementary one-shot GSSG diagnostic (3 December 2026) retained both signal TSVs, both ground TSVs and an added outer-face silicon-contact proxy in an unreduced 5×5 Q3D Maxwell capacitance matrix. The capacitance/conductance solve completed successfully, and the extracted capacitance matrix was reciprocal at the reported precision. For a 1 V Signal A excitation, the five retained terminal responses were +42.622400 fC (A), −13.469341 fC (B), −18.388855 fC (left ground), −7.063276 fC (right ground), and −2.614619 fC (substrate-contact proxy), leaving a five-terminal algebraic sum of +1.086309 fC (2.55% of the A diagonal response). The residual is **not** an independently measured charge-conservation error, because the exterior reference response was not separately evaluated and the proxy's ohmic contact equivalence remains unverified. Accordingly, full charge/reference closure remains an open physical-validation task.

This is supplementary **post-CA2** evidence. Do not pretend it was included in the frozen 2026-12-02 report or 450 DOE.

## What to change in the 25-slide CA2 presentation

- **Slide 10 — Charge Accounting:** keep `Global reference-charge closure — OPEN`. If editing a dated revision, append a short line or callout: `3 Dec supplementary diagnostic: five-terminal C/G matrix solved; 1 V Signal A five-terminal sum +1.0863 fC; full exterior-charge closure not established.` This should not displace the existing “matrix checks completed vs full charge closure open” distinction.
- **Slide 11 — Substrate Grounding and Domain Sensitivity:** optional one-sentence note: `An exploratory Cu contact proxy on the outer silicon face is a different boundary-value problem from the production no-contact Q3D H0 model.` Do not replace the H0 no-contact description.
- **Appendix (preferred over crowding Slide 10):** add one supplementary slide with five bars/rows showing terminal response for Signal A. Exact values are in the primary report. Caption: `Exploratory five-terminal accounting; other terminals held at 0 V for a 1 V Signal A basis excitation; 3 Dec 2026; not global conservation validation.`
- **Slide 25:** do NOT move full charge closure from OPEN to completed.

## What to change in the 37-page CA2 report

- Add a small supplementary paragraph/table to the charge/matrix-validation discussion in Chapter 4, or an expressly dated appendix / post-submission addendum.
- Include model differences: nominal GSSG, D=4.55362 um, P=15.14774 um, H=37.677 um, tox=0.29933 um, rho=10 ohm-cm; 0.20 um Cu side-contact proxy on right exterior Si face; five retained nets as Signals for the *Original* extraction; CG-only solve.
- Include the Signal A charges and +1.086309 fC five-net sum; optionally give the five column sums: +1.168357, +0.699733, +1.086309, +0.919689, **−1.759522** fC (respectively G_L, G_R, A, B, SUB).
- Keep all existing physical caveats: the side Cu block is **not verified to be a physical ohmic silicon contact**; Q3D exterior-reference contribution was not independently extracted; this is not matched H0-versus-contacted evidence; no independent mesh error bound for this new run; G02 OPEN.
- Provide the GitHub links as provenance. Avoid changing existing core results, original figure numbers, 450 DOE statistics, 24.78% verification result, ML metrics or Sentaurus conclusions solely because of this new one-shot.

## Stronger 15-second oral defence

> After completing CA2, I ran one additional GSSG charge-accounting diagnostic. Instead of exporting only the two signal coefficients, I retained all four copper TSV nets and a substrate-contact proxy. The original five-net Q3D matrix was symmetric, and a one-volt Signal A excitation left about 1.09 femtocoulombs in the algebraic five-terminal sum. This makes the ground-terminal contributions explicit, but it does not yet prove global conservation because the exterior reference was not independently included.

## Things the editor must NEVER say

- `The silicon substrate was successfully grounded at zero volts everywhere.`
- `The Q3D model is physically validated by adding a copper contact.`
- `97.45% charge conservation achieved` or `2.55% charge-conservation error`.
- `Charge conservation passed; update G02 to PASS.`
- `The copper contact is a verified ohmic contact to semiconductor Si.`
- `The original 450 DOE was rerun with grounded silicon.`
- `All five TSVs` (there are **four TSVs + one external silicon-side contact**).
- `1 GHz independently established for this new run by native metadata` (the setup requested it; raw text export header shows 1 Hz, and the run-specific native matrix provenance was not independently inspected).
- `A missing infinity charge is proven to equal minus the row sum` (that equality would be a **definition**, not an independent measurement).

## Source-of-truth hierarchy

**Observed:** uploaded exported tables, log, manifest and code; recalculated arithmetic.

**Interpretation, explicitly conditional:** five-terminal accounting visibility and residual; possible unrepresented exterior term.

**Not observed:** true full-charge closure, genuine ohmic substrate terminal, independent external flux, measured HBM performance improvement.

Respect this hierarchy throughout. The CA2 scientific narrative becomes stronger through transparency, not by claiming this new diagnostic closes the long-standing physical reference gate.
