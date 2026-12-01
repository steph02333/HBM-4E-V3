import csv
import math
from pathlib import Path

src = Path("sweep_tsv_ac_ac_des.plt")
rows = []

for line in src.read_text().splitlines():
    parts = line.split()
    if len(parts) != 4:
        continue
    try:
        f, v, g, c = map(float, parts)
    except ValueError:
        continue
    rows.append((f, v, g, c * 1e15))

assert len(rows) == 204, "Unexpected data count"
assert all(math.isfinite(x) for r in rows for x in r)

eps0 = 8.8541878128e-12
r = 2.27681e-6
tox = 0.29933e-6
h = 37.677e-6

cox = (
    2 * math.pi * eps0 * 3.9 * h
    / math.log((r + tox) / r)
) * 1e15

with open("G06_01_CV_results.csv", "w") as f:
    w = csv.writer(f)
    w.writerow(["frequency_Hz", "bias_V",
                "conductance_S", "capacitance_fF"])
    w.writerows(rows)

print(f"Analytical Cox = {cox:.6f} fF")
print(f"Total AC records = {len(rows)}")

def interpolate(data, v):
    for a, b in zip(data, data[1:]):
        if a[1] <= v <= b[1]:
            t = (v-a[1])/(b[1]-a[1])
            return a[3]+t*(b[3]-a[3])
    raise ValueError("Voltage outside sweep")

for freq in [1e6, 1e9]:
    data = sorted(
        [r for r in rows
         if math.isclose(r[0], freq, rel_tol=1e-8)],
        key=lambda r:r[1]
    )

    assert len(data) == 102
    assert all(r[3] > 0 for r in data)
    assert all(a[1] < b[1]
               for a,b in zip(data,data[1:]))

    cmax = max(data, key=lambda r:r[3])
    cmin = min(data, key=lambda r:r[3])
    c0 = interpolate(data, 0)

    print(f"\n===== {freq:.0e} Hz =====")
    print(f"Points: {len(data)}")
    print(f"Cmax: {cmax[3]:.6f} fF at {cmax[1]:.4f} V")
    print(f"Cmin: {cmin[3]:.6f} fF at {cmin[1]:.4f} V")
    print(f"Cox difference at -5V: "
          f"{100*(data[0][3]-cox)/cox:.4f}%")

    for v in [-5,-3,-1,0,0.5,1,1.2,1.5,2,3,5]:
        c = interpolate(data,v)
        delta = 100*(c-c0)/c0
        print(f"V={v:5.1f}  C={c:9.4f} fF"
              f"  Delta_vs_0V={delta:+8.3f}%")

print("\nDATA QA PASSED")
print("CSV: G06_01_CV_results.csv")
