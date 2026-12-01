import csv
import math
import re
from pathlib import Path

# Locate AC output
files = sorted(Path(".").glob("*gssg_common_ac*plt"))

assert len(files) == 1, (
    f"Expected one AC output, found: {files}"
)

src = files[0]
text = src.read_text()

# Parse DF-ISE dataset names
header = re.search(
    r"datasets\s*=\s*\[(.*?)\]",
    text, re.S
)

assert header, "Missing datasets header"

names = re.findall(r'"([^"]+)"', header.group(1))

# Parse data across multiple lines
block = re.search(
    r"\bData\s*\{(.*?)\}",
    text, re.S
)

assert block, "Missing Data block"

values = [float(x) for x in block.group(1).split()]
width = len(names)

assert len(values) % width == 0
assert all(math.isfinite(x) for x in values)

rows = [
    dict(zip(names, values[i:i+width]))
    for i in range(0, len(values), width)
]

required = [
    "frequency", "v(1)", "v(2)",
    "c(1,1)", "c(1,2)",
    "c(2,1)", "c(2,2)",
    "a(1,1)", "a(1,2)",
    "a(2,1)", "a(2,2)"
]

assert all(k in names for k in required)

rows.sort(key=lambda r: r["v(1)"])

results = []

for r in rows:

    f = r["frequency"]
    va = r["v(1)"]
    vb = r["v(2)"]

    caa = r["c(1,1)"] * 1e15
    cab = r["c(1,2)"] * 1e15
    cba = r["c(2,1)"] * 1e15
    cbb = r["c(2,2)"] * 1e15

    cm = -(cab+cba)/2

    asym = (
        100*abs(cab-cba)
        / max(abs(cab),abs(cba),1e-12)
    )

    det = caa*cbb-cab*cba

    assert math.isclose(f,1e9,rel_tol=1e-8)
    assert abs(va-vb) < 1e-6

    results.append({
        "frequency_Hz": f,
        "VA_V": va,
        "VB_V": vb,
        "CAA_fF": caa,
        "CBB_fF": cbb,
        "CAB_fF": cab,
        "CBA_fF": cba,
        "Cmutual_signed_average_fF": -cm,
        "Cmutual_neg_offdiag_average_fF": cm,
        "offdiag_asymmetry_pct": asym,
        "Cmatrix_determinant_fF2": det,
        "GAA_S": r["a(1,1)"],
        "GAB_S": r["a(1,2)"],
        "GBA_S": r["a(2,1)"],
        "GBB_S": r["a(2,2)"]
    })

assert len(results) >= 2
assert abs(results[0]["VA_V"]) < 1e-6
assert abs(results[-1]["VA_V"]-1.2) < 1e-6

assert all(
    a["VA_V"] < b["VA_V"]
    for a,b in zip(results,results[1:])
)

out = Path("G06_02_GSSG_COMMON_RESULTS.csv")

with out.open("w") as f:
    w = csv.DictWriter(
        f, fieldnames=list(results[0])
    )
    w.writeheader()
    w.writerows(results)

base = results[0]

def change(value, reference):
    if abs(reference) < 1e-12:
        return float("nan")
    return 100*(value-reference)/abs(reference)

print("\n===== G06.2 DATA EXTRACTION =====")
print("Source:", src)
print("Records:", len(results))
print("Frequency: 1 GHz")
print("Bias range: 0 to 1.2 V")
print("Height scaling already applied in SDevice")

print("\n===== CAPACITANCE MATRIX (fF) =====")
print(" VA(V)      CAA       CBB       CAB       CBA        Cm")

for r in results:
    print(
        f'{r["VA_V"]:6.3f} '
        f'{r["CAA_fF"]:9.4f} '
        f'{r["CBB_fF"]:9.4f} '
        f'{r["CAB_fF"]:9.4f} '
        f'{r["CBA_fF"]:9.4f} '
        f'{r["Cmutual_neg_offdiag_average_fF"]:9.4f}'
    )

print("\n===== VOLTAGE SENSITIVITY =====")

for key in [
    "CAA_fF",
    "CBB_fF",
    "CAB_fF",
    "CBA_fF",
    "Cmutual_neg_offdiag_average_fF"
]:
    c0 = base[key]
    c1 = results[-1][key]

    max_delta = max(
        abs(r[key]-c0) for r in results
    )

    print(f"\n{key}")
    print(f"  At 0 V:       {c0:.6f}")
    print(f"  At 1.2 V:     {c1:.6f}")
    print(f"  Signed delta: {c1-c0:+.6f} fF")
    print(f"  Signed pct:   {change(c1,c0):+.4f}%")
    print(f"  Max deviation:{max_delta:.6f} fF")

print("\n===== MATRIX DIAGNOSTICS =====")

max_asym = max(
    r["offdiag_asymmetry_pct"] for r in results
)

print(f"Max CAB/CBA asymmetry: {max_asym:.6f}%")

print("Positive diagonals:", all(
    r["CAA_fF"] > 0 and r["CBB_fF"] > 0
    for r in results
))

print("Nonpositive offdiagonals:", all(
    r["CAB_fF"] <= 0 and r["CBA_fF"] <= 0
    for r in results
))

print("Positive determinant:", all(
    r["Cmatrix_determinant_fF2"] > 0
    for r in results
))

print("Nonnegative row sums:", all(
    r["CAA_fF"]+r["CAB_fF"] >= 0 and
    r["CBB_fF"]+r["CBA_fF"] >= 0
    for r in results
))

print("\n===== ML ERROR SCALE COMPARISON =====")

ml_mae = 0.782475

cm0 = base["Cmutual_neg_offdiag_average_fF"]

cm_delta = max(
    abs(r["Cmutual_neg_offdiag_average_fF"]-cm0)
    for r in results
)

print(f"Max mutual bias variation: {cm_delta:.6f} fF")
print(f"Previous GSSG ML CAB MAE:  {ml_mae:.6f} fF")
print(f"Variation / MAE:          {cm_delta/ml_mae:.4f}")

print("\nDATA EXTRACTION QA PASSED")
print("Physical validation remains open.")
print("CSV:", out)
