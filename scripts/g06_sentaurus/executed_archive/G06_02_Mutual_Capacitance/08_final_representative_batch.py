import csv
import math
import re
import time
import subprocess
import json
import shutil
from pathlib import Path

ROOT = Path.cwd()

OUT = ROOT / "G06_03_FINAL_REPRESENTATIVE"
OUT.mkdir(exist_ok=True)

D = 4.55362
P = 15.14774
H = 37.677
TOX = 0.29933
FREQ = 1e9
W = 2*math.pi*FREQ

DOPING = {
    1: 1.5e16,
    10: 1.4e15,
    100: 1.4e14
}

CASES = [
    ("R01","GSG",1,TOX),
    ("R02","GSG",10,TOX),
    ("R03","GSG",100,TOX),
    ("R04","GSSG",1,TOX),
    ("R05","GSSG",10,TOX),
    ("R06","GSSG",100,TOX),
    ("R07","GSGSG",1,TOX),
    ("R08","GSGSG",10,TOX),
    ("R09","GSGSG",100,TOX),
    ("R10","GSGSG",100,0.10127),
    ("R11","GSGSG",100,0.49972)
]

OLD = ROOT / "boundary_alignment_20261201_022444"

TOPOLOGIES = {
    "GSG": ["G1","A","G2"],
    "GSSG": ["G1","A","B","G2"],
    "GSGSG": ["G1","A","G2","B","G3"]
}

ALL = []
SUMMARY = []
FAILED = []

def write_csv(path, rows):
    if rows:
        with path.open("w") as f:
            w = csv.DictWriter(
                f,fieldnames=list(rows[0])
            )
            w.writeheader()
            w.writerows(rows)

def save_all():
    write_csv(OUT/"ALL_AC_RECORDS.csv",ALL)
    write_csv(OUT/"FINAL_SUMMARY.csv",SUMMARY)

def run(cmd,folder,logname,label):

    start = time.time()

    print("\nSTART:",label,flush=True)

    with (folder/logname).open("w") as log:

        proc = subprocess.Popen(
            cmd,
            cwd=str(folder),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            universal_newlines=True,
            bufsize=1
        )

        target = 0.0

        for line in proc.stdout:

            log.write(line)
            log.flush()

            m = re.search(
                r"Computing step from.*?to t=([\d.eE+-]+)",
                line
            )

            if m:
                target = float(m.group(1))

            if "Computing frequency" in line and "OK" in line:

                n = max(0,min(30,int(target*30)))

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

        rc = proc.wait()

    print(
        "\n{} | exit={} | {:.1f}s".format(
            label,rc,time.time()-start
        )
    )

    if rc != 0:
        print(
            (folder/logname).read_text()[-2500:]
        )
        raise RuntimeError(label)

def geometry(top,rho,tox):

    nets = TOPOLOGIES[top]

    rcu = D/2
    rox = rcu+tox
    margin = rox+25

    centers = [
        (i-(len(nets)-1)/2)*P
        for i in range(len(nets))
    ]

    xmin = centers[0]-margin
    xmax = centers[-1]+margin
    ymin = -margin
    ymax = margin

    assert P > 2*rox

    s = [
        '(sde:clear)',
        '(sdegeo:set-default-boolean "ABA")',
        '(sdegeo:create-rectangle '
        '(position %.8f %.8f 0) '
        '(position %.8f %.8f 0) '
        '"Silicon" "R.Silicon")'
        %(xmin,ymin,xmax,ymax)
    ]

    # Create oxide cylinders and remove temporary
    # metal bodies to form ideal metal contacts.

    for i,(x,net) in enumerate(zip(centers,nets)):

        s.append(
            '(sdegeo:create-circle '
            '(position %.8f 0 0) %.8f '
            '"Oxide" "R.Oxide%d")'
            %(x,rox,i)
        )

        s.append(
            '(define Cu%d '
            '(sdegeo:create-circle '
            '(position %.8f 0 0) %.8f '
            '"Copper" "R.Cu%d"))'
            %(i,x,rcu,i)
        )

        s.append(
            '(sdegeo:define-contact-set '
            '"%s" 4 (color:rgb 1 0 0) "##")'
            %net
        )

        s.append(
            '(sdegeo:set-contact Cu%d "%s" "remove")'
            %(i,net)
        )

    s.append(
        '(sdegeo:define-contact-set '
        '"substrate" 4 (color:rgb 0 0 1) "##")'
    )

    for x,y in [
        (0,ymin),(0,ymax),(xmin,0),(xmax,0)
    ]:
        s.append(
            '(sdegeo:set-contact '
            '(find-edge-id (position %.8f %.8f 0)) '
            '"substrate")'%(x,y)
        )

    s.extend([
        '(sdedr:define-constant-profile '
        '"Doping.Si" "BoronActiveConcentration" %.8e)'
        %DOPING[rho],

        '(sdedr:define-constant-profile-region '
        '"Placement.Doping" "Doping.Si" "R.Silicon")',

        '(sdedr:define-refeval-window '
        '"Window.Global" "Rectangle" '
        '(position %.8f %.8f 0) '
        '(position %.8f %.8f 0))'
        %(xmin,ymin,xmax,ymax),

        '(sdedr:define-refinement-size '
        '"Ref.Global" 1.0 1.0 0.02 0.02)',

        '(sdedr:define-refinement-placement '
        '"Place.Global" "Ref.Global" "Window.Global")',

        '(sdedr:define-refinement-function '
        '"Ref.Global" "MaxLenInt" '
        '"Silicon" "Oxide" 0.02 1.5 "DoubleSide")',

        '(sde:build-mesh "" "representative")'
    ])

    return "\n".join(s)+"\n"

def deck(top,bias):

    nets = TOPOLOGIES[top]
    dual = "B" in nets

    electrodes = "\n".join(
        '{{ Name="{}" Voltage=0 Workfunction=4.65 }}'
        .format(n)
        for n in nets
    )

    electrodes += '\n{ Name="substrate" Voltage=0 }'

    connections = []

    for n in nets:
        node = 1 if n=="A" else 2 if n=="B" else 0
        connections.append('"{}"={}'.format(n,node))

    connections.append('"substrate"=3')

    sources = [
        "Vsource_pset Va (1 0) {dc=0}",
        "Vsource_pset Vs (3 0) {dc=0}"
    ]

    if dual:
        sources.append(
            "Vsource_pset Vb (2 0) {dc=0}"
        )

    goals = [
        "Goal {Parameter=Va.dc Value=1.2}"
    ]

    if dual and bias=="COMMON":
        goals.append(
            "Goal {Parameter=Vb.dc Value=1.2}"
        )

    nodes = "1 2 3" if dual else "1 3"
    exclude = "Va Vb Vs" if dual else "Va Vs"

    return r'''
Device TSV {
 Electrode {
  %s
 }
 File {
  Grid="representative_msh.tdr"
  Current="rep"
  Plot="rep_fields"
 }
 Physics {
  AreaFactor=%.8f
  Temperature=300
  Fermi
  Mobility(DopingDependence)
  Recombination(SRH)
 }
 Plot {
  Potential ElectricField/Vector
  eDensity hDensity Doping SpaceCharge
  eMobility hMobility
 }
}
File {
 Output="rep"
 ACextract="rep_ac"
}
Math {
 Extrapolate
 RelErrControl
 Digits=5
 Iterations=30
 NumberOfThreads=4
 Method=Blocked
 SubMethod=ParDiSo
}
System {
 TSV C (%s)
 %s
}
Solve {
 NewCurrentFile="init_"
 Coupled(Iterations=100) {Poisson}
 Coupled(Iterations=100) {Poisson Electron Hole}
 Plot(FilePrefix="equilibrium")
 NewCurrentFile="sweep_"
 Quasistationary(
  InitialStep=0.0833333333
  MaxStep=0.0833333333
  MinStep=1e-7
  %s
 ){
  ACCoupled(
   StartFrequency=1e9
   EndFrequency=1e9
   NumberOfPoints=1
   Node(%s)
   Exclude(%s)
  ){Poisson Electron Hole}
 }
 Plot(FilePrefix="biased_1p2V")
}
''' % (
        electrodes,H,
        " ".join(connections),
        "\n".join(sources),
        "\n".join(goals),
        nodes,exclude
    )

def parse_ac(folder,dual,bias):

    files = list(folder.glob("*_ac_des.plt"))
    assert len(files)==1,files

    txt = files[0].read_text()

    header = re.search(
        r"datasets\s*=\s*\[(.*?)\]",txt,re.S
    )

    data = re.search(
        r"\bData\s*\{(.*?)\}",txt,re.S
    )

    assert header and data

    names = re.findall(
        r'"([^"]+)"',header.group(1)
    )

    values = [
        float(v.replace("D","E").replace("d","e"))
        for v in re.findall(
            r"[-+]?(?:\d+\.?\d*|\.\d+)"
            r"(?:[EeDd][-+]?\d+)?",
            data.group(1)
        )
    ]

    assert names
    assert len(values)%len(names)==0

    rows = [
        dict(zip(names,values[i:i+len(names)]))
        for i in range(0,len(values),len(names))
    ]

    rows.sort(key=lambda r:r["v(1)"])

    assert len(rows)==13

    nodes = [1,2,3] if dual else [1,3]

    for i,r in enumerate(rows):

        assert all(
            math.isfinite(v) for v in r.values()
        )

        assert abs(r["frequency"]-FREQ)<1
        assert abs(r["v(1)"]-i*0.1)<1e-5
        assert abs(r["v(3)"])<1e-6

        if dual:
            expected = (
                r["v(1)"] if bias=="COMMON" else 0
            )
            assert abs(r["v(2)"]-expected)<1e-6

        for a in nodes:
            for b in nodes:
                assert "a({},{})".format(a,b) in r
                assert "c({},{})".format(a,b) in r

    return rows

def y(r,a,b):
    return complex(
        r["a({},{})".format(a,b)],
        W*r["c({},{})".format(a,b)]
    )

def reduce(r,a,b,floating):

    value = y(r,a,b)

    if floating:
        y33 = y(r,3,3)
        assert abs(y33)>1e-20
        value -= y(r,a,3)*y(r,3,b)/y33

    return value

def analyse(case,top,rho,tox,bias,raw):

    dual = top!="GSG"

    for floating in [False,True]:

        ref = "AC_FLOAT" if floating else "GROUNDED"

        rows = []

        for r in raw:

            aa = reduce(r,1,1,floating)

            row = {
                "case":case,
                "topology":top,
                "rho_nominal":rho,
                "NA_cm3":DOPING[rho],
                "D_um":D,
                "P_um":P,
                "H_um":H,
                "tox_um":tox,
                "bias_mode":bias,
                "reference":ref,
                "frequency_Hz":FREQ,
                "VA_V":r["v(1)"],
                "VB_V":r["v(2)"] if dual else "",
                "CAA_fF":aa.imag/W*1e15,
                "CBB_fF":"",
                "CAB_fF":"",
                "CBA_fF":"",
                "negative_offdiag_fF":"",
                "GAA_S":aa.real,
                "GBB_S":"",
                "GAB_S":"",
                "GBA_S":""
            }

            if dual:

                bb = reduce(r,2,2,floating)
                ab = reduce(r,1,2,floating)
                ba = reduce(r,2,1,floating)

                row.update({
                    "CBB_fF":bb.imag/W*1e15,
                    "CAB_fF":ab.imag/W*1e15,
                    "CBA_fF":ba.imag/W*1e15,
                    "negative_offdiag_fF":
                        -(ab.imag+ba.imag)/W*0.5e15,
                    "GBB_S":bb.real,
                    "GAB_S":ab.real,
                    "GBA_S":ba.real
                })

            rows.append(row)

        ALL.extend(rows)

        metrics = ["CAA_fF"]

        if dual:
            metrics += [
                "CBB_fF","CAB_fF","CBA_fF",
                "negative_offdiag_fF"
            ]

        for key in metrics:

            c0 = rows[0][key]
            c1 = rows[-1][key]

            delta = c1-c0

            pct = (
                100*delta/abs(c0)
                if abs(c0)>1e-12
                else float("nan")
            )

            max_delta = max(
                abs(r[key]-c0) for r in rows
            )

            SUMMARY.append({
                "case":case,
                "topology":top,
                "rho_nominal":rho,
                "tox_um":tox,
                "bias_mode":bias,
                "reference":ref,
                "metric":key,
                "at_0V_fF":c0,
                "at_1p2V_fF":c1,
                "signed_delta_fF":delta,
                "signed_pct":pct,
                "max_abs_delta_fF":max_delta
            })

            if key in [
                "CAA_fF","CBB_fF",
                "negative_offdiag_fF"
            ]:
                print(
                    "{} {} {} {}: "
                    "{:.6f} -> {:.6f} fF "
                    "| {:+.3f}%"
                    .format(
                        case,bias,ref,key,c0,c1,pct
                    )
                )

        if dual:

            asym = max(
                abs(r["CAB_fF"]-r["CBA_fF"])
                for r in rows
            )

            print(
                "Max off-diagonal asymmetry:",
                asym,"fF"
            )

        print(
            "Positive CAA:",
            all(r["CAA_fF"]>0 for r in rows)
        )

        save_all()

# Preflight all configurations.
for case,top,rho,tox in CASES:
    assert top in TOPOLOGIES
    assert rho in DOPING
    assert P>D+2*tox

assert OLD.exists()

for bias in ["COMMON","SINGLE"]:
    assert (
        OLD/("THREE_TERMINAL_"+bias)/
        "FULL_3X3_RAW.csv"
    ).exists()

print("===== FINAL REPRESENTATIVE CAMPAIGN =====")
print("Physical cases:",len(CASES))
print("Output:",OUT)
print("New sweeps planned: 17")
print("R05 will reuse existing results.")
print("[PASS] Preflight")

manifest = []

for case,top,rho,tox in CASES:

    manifest.append({
        "case":case,
        "topology":top,
        "rho_nominal":rho,
        "NA_cm3":DOPING[rho],
        "D_um":D,
        "P_um":P,
        "H_um":H,
        "tox_um":tox,
        "margin_from_oxide_um":25
    })

write_csv(OUT/"CASE_MANIFEST.csv",manifest)

for index,(case,top,rho,tox) in enumerate(CASES,1):

    dual = top!="GSG"

    biases = (
        ["COMMON","SINGLE"] if dual
        else ["SINGLE"]
    )

    print("\n"+"="*60)
    print(
        "CASE {}/{} | {} | {} | rho={} | tox={}"
        .format(index,len(CASES),case,top,rho,tox)
    )
    print("="*60,flush=True)

    if case=="R05":

        for bias in biases:

            folder = OLD/("THREE_TERMINAL_"+bias)

            try:
                raw = parse_ac(folder,True,bias)

                analyse(
                    case,top,rho,tox,bias,raw
                )

                print("[REUSED] R05",bias)

            except Exception as e:
                FAILED.append(
                    (case,bias,repr(e))
                )

        continue

    case_dir = OUT/case
    case_dir.mkdir(exist_ok=True)

    meshdir = case_dir/"mesh"
    meshdir.mkdir(exist_ok=True)

    mesh = meshdir/"representative_msh.tdr"

    try:

        if not (meshdir/"MESH_OK").exists():

            (meshdir/"geometry.scm").write_text(
                geometry(top,rho,tox)
            )

            run(
                ["sde","-nowait","-e","-l",
                 "geometry.scm"],
                meshdir,"geometry.log",
                case+" MESH"
            )

            assert mesh.exists()
            assert mesh.stat().st_size>0

            (meshdir/"MESH_OK").write_text("OK\n")

        assert mesh.exists()

    except Exception as e:

        FAILED.append((case,"MESH",repr(e)))
        print("MESH FAILED:",repr(e))
        continue

    for bias in biases:

        folder = case_dir/bias

        try:

            # Resume only verified completed cases.
            if (folder/"SOLVE_OK").exists():

                raw = parse_ac(folder,dual,bias)

                print("[RESUME]",case,bias)

            else:

                if folder.exists():

                    backup = case_dir/(
                        bias+"_INCOMPLETE_"+
                        time.strftime("%Y%m%d_%H%M%S")
                    )

                    folder.rename(backup)

                folder.mkdir()

                shutil.copy2(
                    str(mesh),
                    str(folder/"representative_msh.tdr")
                )

                (folder/"rep_des.cmd").write_text(
                    deck(top,bias)
                )

                run(
                    ["sdevice","--exit-on-failure",
                     "rep_des.cmd"],
                    folder,"solver.log",
                    case+" "+bias
                )

                raw = parse_ac(folder,dual,bias)

                write_csv(
                    folder/"FULL_RAW_MATRIX.csv",
                    raw
                )

                (folder/"SOLVE_OK").write_text("OK\n")

            analyse(
                case,top,rho,tox,bias,raw
            )

        except Exception as e:

            FAILED.append(
                (case,bias,repr(e))
            )

            print("FAILED:",repr(e))

        (OUT/"FAILED.json").write_text(
            json.dumps(FAILED,indent=2)
        )

    print(
        "\nOverall case progress: {:.1f}%"
        .format(index/len(CASES)*100),
        flush=True
    )

save_all()

(OUT/"FAILED.json").write_text(
    json.dumps(FAILED,indent=2)
)

print("\n===== FINAL RESULTS =====")

for r in SUMMARY:

    if r["metric"] not in [
        "CAA_fF","CBB_fF",
        "negative_offdiag_fF"
    ]:
        continue

    print(
        "{:<4} {:<6} rho={:<3} "
        "{:<7} {:<9} {:<21} "
        "{:9.4f} -> {:9.4f} fF "
        "{:+8.3f}%"
        .format(
            r["case"],r["topology"],
            r["rho_nominal"],
            r["bias_mode"],r["reference"],
            r["metric"],
            r["at_0V_fF"],r["at_1p2V_fF"],
            r["signed_pct"]
        )
    )

print("\n===== BATCH STATUS =====")
print("Derived records:",len(ALL))
print("Expected records: 494")
print("Failed:",FAILED)
print("Evidence directory:",OUT)
print("Summary:",OUT/"FINAL_SUMMARY.csv")

if FAILED or len(ALL)!=494:
    raise SystemExit(1)

print("CAMPAIGN EXTRACTION COMPLETE")
print("Physical validation remains open.")
