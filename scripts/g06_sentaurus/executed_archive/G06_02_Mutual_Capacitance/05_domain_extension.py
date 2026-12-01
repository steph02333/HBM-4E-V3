import csv
import re
import subprocess
import time
from pathlib import Path

root = Path.cwd()
batch = root / (
    "domain_extension_" + time.strftime("%Y%m%d_%H%M%S")
)
batch.mkdir()

geometry = (root / "01_gssg_geometry.scm").read_text()

cases = [
    ("V05_DOMAIN45_COMMON", "domain45", "common"),
    ("V06_DOMAIN45_SINGLE", "domain45", "single"),
    ("V07_DOMAIN60_COMMON", "domain60", "common"),
    ("V08_DOMAIN60_SINGLE", "domain60", "single"),
]

configs = {
    "common": {
        "directory": root,
        "cmd": "02_gssg_common_des.cmd",
        "parser": "03_analyse_gssg_common.py",
        "csv": "G06_02_GSSG_COMMON_RESULTS.csv"
    },
    "single": {
        "directory": root / "single_ended",
        "cmd": "02_gssg_single_des.cmd",
        "parser": "03_analyse_gssg_single.py",
        "csv": "G06_02_GSSG_SINGLE_RESULTS.csv"
    }
}

def replace_once(s, old, new):
    pattern = r"\s+".join(
        re.escape(x) for x in old.split()
    )
    result, count = re.subn(
        pattern, lambda m: new, s
    )
    assert count == 1, (old, count)
    return result

def read_csv(path):
    with path.open() as f:
        return [
            {k: float(v) for k, v in r.items()}
            for r in csv.DictReader(f)
        ]

def progress(index, stage, fraction=0):
    p = (index + fraction) / len(cases)
    n = int(p * 30)

    bar = "#" * n + "-" * (30-n)

    print(
        f"\r[{bar}] {p*100:5.1f}% "
        f"| {stage:<35}",
        end="", flush=True
    )

def run_command(cmd, directory, log, index, name):
    start = time.time()

    with (directory / log).open("w") as out:

        process = subprocess.Popen(
            cmd,
            cwd=directory,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            universal_newlines=True,
            bufsize=1
        )

        target = 0.0

        for line in process.stdout:
            out.write(line)

            match = re.search(
                r"Computing step from.*?to t=([\d.eE+-]+)",
                line
            )

            if match:
                target = float(match.group(1))

            if "Computing frequency" in line and "OK" in line:
                progress(
                    index,
                    f"{name} | AC {target*100:.0f}%",
                    min(0.95, 0.1+0.85*target)
                )

        rc = process.wait()

    if rc != 0:
        print(f"\nFAILED: {name}, exit code {rc}")
        print(
            (directory/log).read_text()[-4000:]
        )
        raise RuntimeError(name)

    return time.time()-start

def compare(base, test, case):

    assert len(base) == len(test) == 13

    keys = [
        "CAA_fF",
        "CBB_fF",
        "CAB_fF",
        "CBA_fF"
    ]

    for a,b in zip(base,test):
        assert abs(a["VA_V"]-b["VA_V"]) < 1e-6
        assert abs(a["VB_V"]-b["VB_V"]) < 1e-6

    output = []

    for key in keys:

        errors = [
            abs(b[key]-a[key])
            for a,b in zip(base,test)
        ]

        pct = [
            100*err/max(abs(a[key]),1e-12)
            for err,a in zip(errors,base)
        ]

        base_delta = base[-1][key]-base[0][key]
        test_delta = test[-1][key]-test[0][key]

        output.append({
            "case": case,
            "coefficient": key,
            "max_difference_fF": max(errors),
            "max_difference_pct": max(pct),
            "baseline_bias_delta_fF": base_delta,
            "validation_bias_delta_fF": test_delta,
            "bias_delta_difference_fF":
                abs(test_delta-base_delta),
            "pointwise_screen":
                "PASS_LT1" if max(pct)<1 else "REVIEW"
        })

    return output

summary = []
failed = []

print("===== G06.2 VALIDATION BATCH =====")
print("Cases:", len(cases))
print("Output:", batch)

for index,(name,kind,mode) in enumerate(cases):

    directory = batch / name
    directory.mkdir()

    config = configs[mode]
    srcdir = config["directory"]

    try:
        g = geometry

        if kind == "fine":

            g = replace_once(
                g,
                "1.0 1.0",
                "0.5 0.5"
            )

            g = replace_once(
                g,
                "0.02 0.02",
                "0.01 0.01"
            )

            g = replace_once(
                g,
                '"Silicon" "Oxide" 0.02',
                '"Silicon" "Oxide" 0.01'
            )

        elif kind in ("domain45", "domain60"):

            g = replace_once(
                g,
                "(define Margin 15.0)",
                "(define Margin {}.0)".format(kind[6:])
            )

        (directory/"geometry.scm").write_text(g)

        for key in ["cmd","parser"]:
            filename = config[key]
            (directory/filename).write_bytes(
                (srcdir/filename).read_bytes()
            )

        progress(index, name+" | Mesh")

        mesh_time = run_command(
            ["sde","-nowait","-e","-l","geometry.scm"],
            directory,
            "geometry.log",
            index,
            name
        )

        assert (directory/"gssg_msh.tdr").exists()

        progress(index, name+" | Solver",0.1)

        solver_time = run_command(
            ["sdevice","--exit-on-failure",config["cmd"]],
            directory,
            "solver_console.log",
            index,
            name
        )

        run_command(
            ["python3",config["parser"]],
            directory,
            "analysis.log",
            index,
            name
        )

        base = read_csv(srcdir/config["csv"])
        test = read_csv(directory/config["csv"])

        results = compare(base,test,name)
        summary.extend(results)

        print(
            f"\n{name}: COMPLETE | "
            f"mesh {mesh_time:.1f}s | "
            f"solver {solver_time:.1f}s"
        )

        for r in results:
            print(
                f'  {r["coefficient"]}: '
                f'{r["max_difference_pct"]:.4f}% '
                f'| bias delta difference '
                f'{r["bias_delta_difference_fF"]:.6f} fF '
                f'| {r["pointwise_screen"]}'
            )

    except Exception as e:
        failed.append(name)
        print(f"\n{name}: FAILED: {e}")

    if summary:
        with (batch/"VALIDATION_SUMMARY.csv").open("w") as f:
            w = csv.DictWriter(
                f,fieldnames=list(summary[0])
            )
            w.writeheader()
            w.writerows(summary)

    progress(index,name+" | Finished",1)

print("\n\n===== FINAL VALIDATION SUMMARY =====")

for r in summary:
    if r["coefficient"] in ["CAA_fF","CBB_fF","CAB_fF"]:
        print(
            f'{r["case"]:<20} '
            f'{r["coefficient"]:<8} '
            f'max diff={r["max_difference_pct"]:8.4f}% '
            f'bias diff={r["bias_delta_difference_fF"]:.6f} fF '
            f'{r["pointwise_screen"]}'
        )

print("Successful cases:",len(cases)-len(failed))
print("Failed cases:",failed)
print("Evidence directory:",batch)

if failed:
    raise SystemExit(1)
