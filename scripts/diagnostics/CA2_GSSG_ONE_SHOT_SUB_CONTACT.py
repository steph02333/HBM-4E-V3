# -*- coding: utf-8 -*-
r"""
ONE-SHOT CA2 DIAGNOSTIC — REVISION 2 (UNEXECUTED)
GSSG 3D geometry + explicit OUTER-SIDE silicon contact proxy + all 5 terminal nets.

This revision fixes the 2026-12-03 source/sink error by running CG only.\nThis is NOT a change to the frozen G02/V63 production model.
It is NOT a validated ohmic silicon-substrate contact, and NOT an independent
proof of global charge conservation. See the output README.

Target environment: Windows / AEDT Student 2025 R2 / PyAEDT 1.9.x.
Usage: py -3.13 CA2_GSSG_ONE_SHOT_SUB_CONTACT.py

Expected outputs in C:\CA2 result V2\GSSG_SUB_CONTACT_<timestamp>\ :
 *.aedt, Original_5net_Maxwell_C.txt/.csv, RUN_MANIFEST.txt, RUN_LOG.txt
"""
from __future__ import annotations

import datetime
import os
import traceback
from pathlib import Path

# ----- Frozen V63 representative geometry / materials -----
D = 4.55362             # um, Cu TSV diameter
P = 15.14774            # um, nearest-neighbour centre-to-centre pitch
H = 37.67700            # um, Cu/oxide/Si height
TOX = 0.29933           # um, annular oxide thickness
MARGIN = 25.0           # um from outermost oxide boundary
RHO = 10.0              # ohm*cm; Si sigma = 10 S/m
FREQ = "1GHz"           # specified setup frequency; audit export metadata separately
SIDE_CONTACT_T = 0.20  # um, NEW conducting contact proxy outside Si

# All conductors labelled Signal so the Original matrix RETAINS the G and SUB
# rows. During each Q3D unit-voltage excitation, other conductor nets are 0 V.
# Thus a column gives Q at ALL five retained terminals for that excitation.
TERMINALS = [
    ("GROUND_L", -1.5*P),
    ("SIG_A",    -0.5*P),
    ("SIG_B",    +0.5*P),
    ("GROUND_R", +1.5*P),
]

root = Path(r"C:\CA2 result V2")
if not root.is_dir():
    root = Path.home() / "Desktop"
tag = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
out = root / ("GSSG_SUB_CONTACT_" + tag)
out.mkdir(parents=True, exist_ok=False)
project = out / ("GSSG_ONE_SHOT_SUB_CONTACT_" + tag + ".aedt")
log_path = out / "RUN_LOG.txt"

def log(*items):
    line = " ".join(map(str, items))
    print(line, flush=True)
    with log_path.open("a", encoding="utf-8") as fp:
        fp.write(line + "\n")

xwidth = 3*P + D + 2*TOX + 2*MARGIN
ywidth = D + 2*TOX + 2*MARGIN
xmin = -xwidth/2
xmax = +xwidth/2
ymin = -ywidth/2
r_cu = D/2
r_ox = r_cu + TOX

(out / "RUN_MANIFEST.txt").write_text(
    "CA2 ONE-SHOT CONTACT DIAGNOSTIC; NOT EXECUTED/VALIDATED IN GITHUB\n"
    f"D={D} um, P={P} um, H={H} um, tox={TOX} um, rho={RHO} ohm-cm\n"
    f"Silicon dimensions = {xwidth:.8f} x {ywidth:.8f} x {H:.8f} um\n"
    f"Si x limits = [{xmin:.8f}, {xmax:.8f}] um\n"
    f"Cu centers = {[(a,round(x,8)) for a,x in TERMINALS]}\n"
    "Silicon conductivity = 10 S/m, eps_r = 11.7; oxide eps_r=3.9\n"
    "Original Cu/SiO2/Si solids remain V63-equivalent geometrically.\n"
    f"NEW side-face Cu contact sheet: x=[{xmax:.8f},{xmax+SIDE_CONTACT_T:.8f}] um, "
    "full y and z extent, touching the right exterior Si face.\n"
    "CONTACT IS A MODELLING HYPOTHESIS: CONTACTING LOSSY Si AS AN OHMIC "
    "TERMINAL IS NOT YET VERIFIED IN THE Q3D CG FORMULATION.\n"
    "Five net names: GROUND_L, SIG_A, SIG_B, GROUND_R, SUB_CONTACT.\n"
    "All five are designated Signal to retain the unreduced 5x5 Maxwell matrix.\n"
    "To evaluate SIG_A=1V, other terminals=0V: Q_i[fC]=C_iA[fF].\n"
    "Sum these five entries: Q_sum5=sum_i C_iA. It need NOT be 0 because "
    "Q3D retains an exterior/infinity reference.\n"
    "Defining Q_inf=-Q_sum5 is a bookkeeping inference, NOT independent "
    "charge-conservation validation. Independent exterior flux/current "
    "measurement would be required to close the physical gate.\n"
    "This script performs ONE 3D Q3D solve, no DOE, no ML, no original-file changes.\n",
    encoding="utf-8"
)

q = None
try:
    from ansys.aedt.core import Q3d
    log("Starting PyAEDT; output:", out)
    q = Q3d(
        project=str(project), design="GSSG_SUB_CONTACT_DIAGNOSTIC",
        version="2025.2", student_version=True,
        non_graphical=False, new_desktop=True, close_on_exit=False
    )
    q.modeler.model_units = "um"

    # Materials: identical constants to frozen production model.
    si_mat = q.materials.add_material("CA2_SI_10OHMCM")
    si_mat.permittivity = 11.7
    si_mat.conductivity = 100.0/RHO
    ox_mat = q.materials.add_material("CA2_OXIDE")
    ox_mat.permittivity = 3.9
    ox_mat.conductivity = 0.0

    si = q.modeler.create_box(
        [xmin, ymin, 0], [xwidth, ywidth, H],
        name="SILICON", material="CA2_SI_10OHMCM"
    )
    if not si:
        raise RuntimeError("Failed to create silicon volume")

    oxide_objs = []
    cu_objs = []
    for net, x in TERMINALS:
        outer = q.modeler.create_cylinder(
            "Z", [x, 0, 0], r_ox, H,
            name="OX_" + net, material="CA2_OXIDE"
        )
        cu = q.modeler.create_cylinder(
            "Z", [x, 0, 0], r_cu, H,
            name="CU_" + net, material="copper"
        )
        if not (outer and cu):
            raise RuntimeError("Cylinder creation failed for " + net)
        oxide_objs.append(outer)
        cu_objs.append((net, cu))
        if not q.modeler.subtract(outer, cu, keep_originals=True):
            raise RuntimeError("Failed oxide-core Boolean for " + net)
    # Remove BOTH oxide rings and Cu cores from silicon. Subtracting only
    # the annuli would incorrectly leave silicon overlapping the Cu cores.
    si_cutters = oxide_objs + [cu for _, cu in cu_objs]
    if not q.modeler.subtract(si, si_cutters, keep_originals=True):
        raise RuntimeError("Failed silicon/oxide/Cu non-overlap Boolean")

    # CONTACT PROXY: added OUTSIDE right-hand Si face, without touching a TSV.
    # The Si volume itself is intentionally not reclassified as a perfect metal.
    contact = q.modeler.create_box(
        [xmax, ymin, 0], [SIDE_CONTACT_T, ywidth, H],
        name="SUB_CONTACT_PROXY", material="copper"
    )
    if not contact:
        raise RuntimeError("Failed to create substrate side-contact proxy")

    # IMPORTANT: all 5 conductors exported as Signal, not Ground.
    # Q3D's 'Original' matrix then preserves their induced charge rows.
    for net, cu in cu_objs:
        assigned = q.assign_net(cu.name, net_name=net, net_type="Signal")
        if not assigned:
            raise RuntimeError("Failed net assignment: " + net)
    assigned = q.assign_net(
        contact.name, net_name="SUB_CONTACT", net_type="Signal"
    )
    if not assigned:
        raise RuntimeError("Failed SUB_CONTACT net assignment")

    log("Nets:", list(q.net_names))
    required = set([x[0] for x in TERMINALS] + ["SUB_CONTACT"])
    if not required.issubset(set(q.net_names)):
        raise RuntimeError(
            "Net list does not include all 5 diagnostic nets: " +
            str(list(q.net_names))
        )

    # One Q3D extraction; finite Student budget. No production DOE changed.
    setup = q.create_setup("ONE_SHOT")
    setup.props["AdaptiveFreq"] = FREQ
    for section in ("Cap", "CGDataBlock"):
        if section in setup.props:
            s = setup.props[section]
            s["MaxPass"] = 8
            s["MinPass"] = 2
            s["PerRefine"] = 10
            s["PerError"] = 0.5
    setup.update()

    # PyAEDT 1.9.x / AEDT 2025.2: a new Q3D setup enables ALL three
    # solutions by default. RL requires source/sink faces, which this test
    # intentionally does not have. Disable both RL problems, retain CG.
    # These are documented SetupQ3D properties, NOT arbitrary props keys.
    setup.capacitance_enabled = True
    setup.dc_enabled = False
    setup.ac_rl_enabled = False
    setup.update()

    log("Solution selection (CG, DC RL, AC RL):",
        setup.capacitance_enabled, setup.dc_enabled, setup.ac_rl_enabled)
    if (setup.capacitance_enabled is not True or
            setup.dc_enabled is not False or
            setup.ac_rl_enabled is not False):
        raise RuntimeError("Q3D CG-only selection did not persist. "
                           "Inspect ONE_SHOT setup in AEDT; analysis aborted.")

    q.save_project()
    log("AEDT project built:", project)
    log("Running ONE CG-only Q3D solve; do not confuse this with full charge closure.")
    solved = q.analyze_setup(setup.name)
    log("analyze_setup returned:", solved)
    q.save_project()
    if solved is not True:
        raise RuntimeError(
            "ONE_SHOT simulation FAILED; no fresh matrix will be exported. "
            "Review AEDT Message Manager and RUN_LOG.txt."
        )

    # Raw original 5-net Maxwell matrix, never a reduced/grounded matrix.
    # Try explicit frequency first, then nominal/default selector.
    exports = []
    for suffix,extra in [
        ("1GHz", {"freq":FREQ}),
        ("default", {})
    ]:
        filename = out / ("Original_5net_Maxwell_C_" + suffix + ".txt")
        try:
            ok = q.export_matrix_data(
                str(filename), problem_type="C",
                setup=setup.name, reduce_matrix="Original",
                matrix_type="Maxwell", c_unit="fF",
                precision=14, **extra
            )
            log("Matrix export", suffix, "returned:", ok)
            if ok and filename.exists() and filename.stat().st_size > 100:
                exports.append(filename)
                break
        except Exception as exc:
            log("Matrix export failed for", suffix, repr(exc))
    if not exports:
        log("NO VERIFIED MATRIX EXPORT: open Q3D > Results > Solution Data,")
        log("select ORIGINAL Maxwell C, export as a table manually.")
    else:
        log("MATRIX FILE:", exports[0])
    log("DONE: send RUN_LOG.txt, RUN_MANIFEST.txt and original matrix export.")
    log("IMPORTANT: Q_sum5 != 0 does not prove charge non-conservation.")
except Exception as exc:
    log("ERROR:", repr(exc))
    log(traceback.format_exc())
    log("Please send RUN_LOG.txt; do not change original production scripts.")
finally:
    if q is not None:
        try:
            q.save_project()
        except Exception:
            pass
        # Deliberately leave AEDT open for GUI inspection.
        try:
            q.release_desktop(close_projects=False, close_desktop=False)
        except Exception:
            pass
