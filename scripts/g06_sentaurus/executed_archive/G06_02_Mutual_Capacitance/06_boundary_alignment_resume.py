import csv
import math
import re
import time
import subprocess
from pathlib import Path

ROOT = Path.cwd()

OUT = ROOT / "boundary_alignment_20261201_022444"

assert OUT.exists()

D = 4.55362
P = 15.14774
H = 37.677
TOX = 0.29933

MARGIN = 25.0 + D/2.0 + TOX
FREQ = 1e9
OMEGA = 2 * math.pi * FREQ

GEOM = (
    ROOT / "01_gssg_geometry.scm"
).read_text()

COMMON = (
    ROOT / "02_gssg_common_des.cmd"
).read_text()

SINGLE = (
    ROOT / "single_ended" /
    "02_gssg_single_des.cmd"
).read_text()

def replace(s, old, new):
    pattern = r"\s+".join(
        re.escape(v) for v in old.split()
    )

    result, n = re.subn(
        pattern, lambda m: new, s
    )

    if n != 1:
        raise RuntimeError(
            "Replacement failed: {} count={}"
            .format(old,n)
        )

    return result

def run(cmd, folder, logfile, label):

    start = time.time()
    print("\nSTART:",label,flush=True)

    with (folder/logfile).open("w") as log:

        p = subprocess.Popen(
            cmd,
            cwd=str(folder),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            universal_newlines=True,
            bufsize=1
        )

        target = 0.0

        for line in p.stdout:

            log.write(line)
            log.flush()

            match = re.search(
                r"Computing step from.*?to t=([\d.eE+-]+)",
                line
            )

            if match:
                target = float(match.group(1))

            if (
                "Computing frequency" in line
                and "OK" in line
            ):
                n = min(30,int(target*30))

                print(
                    "\r{} [{}] {:5.1f}% | {:.0f}s"
                    .format(
                        label,
                        "#"*n+"-"*(30-n),
                        target*100,
                        time.time()-start
                    ),
                    end="",flush=True
                )

        rc = p.wait()

    print(
        "\n{}: exit={} elapsed={:.1f}s"
        .format(label,rc,time.time()-start)
    )

    if rc != 0:
        print(
            (folder/logfile).read_text()[-3000:]
        )
        raise RuntimeError(label)

def parse_ac(folder,nodes):

    files = list(folder.glob("*_ac_des.plt"))

    if len(files) != 1:
        raise RuntimeError(
            "Unexpected AC files: {}".format(files)
        )

    txt = files[0].read_text()

    header = re.search(
        r"datasets\s*=\s*\[(.*?)\]",
        txt,re.S
    )

    assert header is not None

    names = re.findall(
        r'"([^"]+)"',header.group(1)
    )

    data = re.search(
        r"\bData\s*\{(.*?)\}",
        txt,re.S
    )

    assert data is not None

    values = [
        float(x.replace("D","E").replace("d","e"))
        for x in re.findall(
            r"[-+]?(?:\d+\.?\d*|\.\d+)"
            r"(?:[EeDd][-+]?\d+)?",
            data.group(1)
        )
    ]

    width = len(names)
    assert width > 0
    assert len(values)%width == 0

    rows = []

    for i in range(0,len(values),width):

        r = dict(zip(
            names,values[i:i+width]
        ))

        assert all(
            math.isfinite(v) for v in r.values()
        )

        assert abs(r["frequency"]-FREQ)<1

        for a in nodes:
            for b in nodes:

                assert "a({},{})".format(a,b) in r
                assert "c({},{})".format(a,b) in r

        rows.append(r)

    rows.sort(key=lambda r:r["v(1)"])

    assert len(rows)==13

    for i,r in enumerate(rows):
        assert abs(r["v(1)"]-i*0.1)<1e-5

    return rows

def Y(r,a,b):

    return complex(
        r["a({},{})".format(a,b)],
        OMEGA*r["c({},{})".format(a,b)]
    )

def reduce_matrix(r,floating):

    matrix = {}

    for a in [1,2]:
        for b in [1,2]:

            y = Y(r,a,b)

            if floating:

                ybb = Y(r,3,3)

                assert abs(ybb)>1e-20

                y -= (
                    Y(r,a,3)*Y(r,3,b)/ybb
                )

            matrix[a,b] = y

    return matrix

def record(case,r,matrix):

    c = {
        k:v.imag/OMEGA*1e15
        for k,v in matrix.items()
    }

    return {
        "case":case,
        "VA_V":r["v(1)"],
        "VB_V":r["v(2)"],
        "CAA_fF":c[1,1],
        "CBB_fF":c[2,2],
        "CAB_fF":c[1,2],
        "CBA_fF":c[2,1],
        "negative_offdiag_average_fF":
            -(c[1,2]+c[2,1])/2,
        "GAA_S":matrix[1,1].real,
        "GBB_S":matrix[2,2].real,
        "GAB_S":matrix[1,2].real,
        "GBA_S":matrix[2,1].real
    }

def save(path,rows):

    if not rows:
        return

    with path.open("w") as f:
        w = csv.DictWriter(
            f,fieldnames=list(rows[0])
        )
        w.writeheader()
        w.writerows(rows)

print("===== G06.2C BOUNDARY ALIGNMENT =====")
print("Margin from center:",MARGIN)
print("Silicon X:",3*P+2*MARGIN)
print("Silicon Y:",2*MARGIN)
print("Height:",H)
print("Frequency:",FREQ)
print("Output:",OUT)

geometry = replace(
    GEOM,
    "(define Margin 15.0)",
    "(define Margin {:.8f})".format(MARGIN)
)

all_records = []
summary = []
failures = []

def report(case,rows):

    a,b = rows[0],rows[-1]
    key = "negative_offdiag_average_fF"

    c0,c1 = a[key],b[key]
    delta = c1-c0

    pct = (
        100*delta/abs(c0)
        if abs(c0)>1e-12
        else float("nan")
    )

    summary.append({
        "case":case,
        "CAA_0V_fF":a["CAA_fF"],
        "CAA_1p2V_fF":b["CAA_fF"],
        "CBB_0V_fF":a["CBB_fF"],
        "CBB_1p2V_fF":b["CBB_fF"],
        "offdiag_neg_0V_fF":c0,
        "offdiag_neg_1p2V_fF":c1,
        "delta_fF":delta,
        "delta_pct":pct,
        "max_abs_delta_fF":max(
            abs(r[key]-c0) for r in rows
        ),
        "max_CAB_CBA_diff_fF":max(
            abs(r["CAB_fF"]-r["CBA_fF"])
            for r in rows
        ),
        "positive_diagonals":all(
            r["CAA_fF"]>0 and r["CBB_fF"]>0
            for r in rows
        ),
        "nonpositive_offdiagonals":all(
            r["CAB_fF"]<=0 and r["CBA_fF"]<=0
            for r in rows
        )
    })

    all_records.extend(rows)

    save(OUT/"ALL_RECORDS.csv",all_records)
    save(OUT/"SUMMARY.csv",summary)

    print(
        "{}: -offdiag {:.6f} -> {:.6f} fF"
        " | delta={:+.6f} fF | {:+.3f}%"
        .format(case,c0,c1,delta,pct)
    )

def make_deck(deck,mode):

    deck = re.sub(
        r"gssg_(common|single)",
        "aligned",
        deck
    )

    if mode=="three_terminal":

        deck = replace(
            deck,
            '"substrate"=0',
            '"substrate"=3'
        )

        deck = replace(
            deck,
            "Vsource_pset Vb (2 0) {dc=0}",
            "Vsource_pset Vb (2 0) {dc=0}\n"
            " Vsource_pset Vs (3 0) {dc=0}"
        )

        deck = replace(
            deck,
            "Node(1 2)",
            "Node(1 2 3)"
        )

        deck = replace(
            deck,
            "Exclude(Va Vb)",
            "Exclude(Va Vb Vs)"
        )

    elif mode=="contactless":

        deck = replace(
            deck,
            '{ Name="substrate" Voltage=0.0 }',
            ""
        )

        deck = replace(
            deck,
            '"substrate"=0',
            ""
        )

    return deck

# Preflight all electrical deck transformations.
prepared = {}

for mode in ["three_terminal","contactless"]:
    for bias,deck in [
        ("COMMON",COMMON),
        ("SINGLE",SINGLE)
    ]:
        prepared[mode,bias] = make_deck(
            deck,mode
        )

print("[PASS] Deck preflight")

# Mesh with original substrate contact retained.

meshdir = OUT/"mesh_contacted"
mesh = meshdir/"gssg_msh.tdr"

assert mesh.exists()
assert mesh.stat().st_size > 0

print("[RESUME] Reusing completed mesh")

for bias in ["COMMON","SINGLE"]:

    folder = OUT/("THREE_TERMINAL_"+bias)

    if bias == "SINGLE" and folder.exists():
        backup = OUT / (
            "INTERRUPTED_SINGLE_" +
            time.strftime("%Y%m%d_%H%M%S")
        )
        folder.rename(backup)
        print("[RESUME] Interrupted files saved:", backup)

    folder.mkdir(exist_ok=True)

    try:

        if bias == "COMMON":
            assert (folder/"FULL_3X3_RAW.csv").exists()
            print("[RESUME] Reusing completed COMMON results")
        else:
            (folder/"gssg_msh.tdr").write_bytes(
                mesh.read_bytes()
            )

            (folder/"aligned_des.cmd").write_text(
                prepared["three_terminal",bias]
            )

            run(
                ["sdevice","--exit-on-failure",
                 "aligned_des.cmd"],
                folder,"solver.log",
                "THREE_TERMINAL_"+bias
            )

        raw = parse_ac(folder,[1,2,3])
        save(folder/"FULL_3X3_RAW.csv",raw)

        for r in raw:
            expected = (
                r["v(1)"] if bias=="COMMON"
                else 0.0
            )
            assert abs(r["v(2)"]-expected)<1e-6
            assert abs(r["v(3)"])<1e-6

        for floating in [False,True]:

            case = (
                "AC_FLOAT_"+bias if floating
                else "GROUNDED_"+bias
            )

            rows = [
                record(
                    case,r,
                    reduce_matrix(r,floating)
                )
                for r in raw
            ]

            report(case,rows)

    except Exception as e:

        failures.append(
            "THREE_TERMINAL_"+bias
        )

        print("FAILED:",repr(e))

# Contactless mesh and exploratory experiments.
# Remove the substrate-contact SDE commands only.
# Fail closed if automatic identification is ambiguous.

try:

    matches = re.findall(
        r'\(sdegeo:define-contact-set\s+'
        r'"substrate"[^)]*\)',
        geometry
    )

    # Keep this stage explicit:
    # an unused contact on the mesh must not
    # silently be interpreted as an insulated edge.

    print("\n===== CONTACTLESS PREFLIGHT =====")

    for i,line in enumerate(
        geometry.splitlines(),1
    ):
        if (
            "substrate" in line.lower()
            or "find-edge-id" in line
        ):
            print("{:4d}: {}".format(i,line))

    print(
        "CONTACTLESS STAGE DEFERRED: "
        "requires confirmed SDE contact removal "
        "and isolated-semiconductor DC formulation."
    )

    (OUT/"CONTACTLESS_REVIEW.txt").write_text(
        "Do not interpret AC-floating terminal as "
        "contactless silicon or Q3D infinity reference.\n"
        "Confirm contactless geometry and carrier "
        "charge constraints before solving.\n"
    )

except Exception as e:
    print("CONTACTLESS PREFLIGHT:",repr(e))

print("\n===== FINAL SUMMARY =====")

for r in summary:
    print(
        "{:<24} {:10.6f} {:10.6f} "
        "{:+10.6f} {:+9.3f}%"
        .format(
            r["case"],
            r["offdiag_neg_0V_fF"],
            r["offdiag_neg_1p2V_fF"],
            r["delta_fF"],
            r["delta_pct"]
        )
    )

print("Result configurations:",len(summary))
print("AC records:",len(all_records))
print("Failed runs:",failures)
print("Evidence directory:",OUT)

if failures:
    raise SystemExit(1)
