"""Load every clean score from RAW sources. Read-only.
fine-tuned: raw run folders (metrics.json), located through the tracker's 'run' field, then cross-checked
against the folder's own config (method, budget, split).
frozen: CropPlacement/outputs/frozen_probe/frozen_probe.csv
"""
import json, csv, re, os
from pathlib import Path
ROOT = Path("C:/Users/nisch/Documents/SHREC/2026_2027/mobilenetv2_SAR_SSL")
BUD = ["1pct", "3pct", "10pct"]
SPL = ["1", "2", "3"]

def rj(p): return json.load(open(p))

def load_ft():
    """returns ft[test][model][budget] = [s1,s2,s3] in percent (raw precision); model in base,S1..V4"""
    out = {}; maxdiff = 0.0; n = 0; problems = []
    spec = [("atrnet", "classification", "x_cp_", "x_cp_base", "eval_test", "overall_accuracy", "acc", 100),
            ("sardet_chips", "chips", "c_cp_", "c_base", "eval_test_clean", "mean_per_class_accuracy", "acc", 100),
            ("fair_chips", "fair_chips", "f_cp_", "f_base", "eval_test_clean", "mean_per_class_accuracy", "acc", 100),
            ("detection", "detection", "d_cp_", "d_base", "eval_best_test", "map", "map", 100)]
    for test, fn, pre, base, evd, key, tkey, mult in spec:
        d = rj(ROOT / "tracker/data" / f"{fn}.json")
        out[test] = {}
        for m in d["methods"]:
            if m["id"] == base: name = "base"
            elif m["id"].startswith(pre) and m["id"] != base: name = m["id"][len(pre):]
            else: continue
            out[test][name] = {}
            for b in BUD:
                vals = []
                for s in SPL:
                    c = m["cells"].get(f"{b}/{s}")
                    if c is None: problems.append((test, name, b, s, "missing cell")); vals.append(None); continue
                    run = ROOT / c["run"]
                    met = rj(run / evd / "metrics.json")
                    raw = met[key] * mult
                    trk = c[tkey] * (100 if tkey == "map" else 1)
                    maxdiff = max(maxdiff, abs(raw - trk)); n += 1
                    # consistency of folder with the cell
                    rn = run.name
                    bud_in = "10pct" if "10pct" in rn else ("1pct" if "1pct" in rn else ("3pct" if "3pct" in rn else "3pct(default)"))
                    sp_in = re.search(r"split(\d)", rn); sp_in = sp_in.group(1) if sp_in else "1(default)"
                    if not bud_in.startswith(b) or not sp_in.startswith(s): problems.append((test, name, b, s, rn))
                    if name != "base" and test != "detection" and f"cp_{name}" not in rn: problems.append((test, name, b, s, rn))
                    if name != "base" and test == "detection" and not rn.split("_")[1] == name: problems.append((test, name, b, s, rn))
                    if name != "base":
                        sr = c.get("ssl_run") or ""
                        if f"_{name}_" not in sr or f"split{s}" not in sr: problems.append((test, name, b, s, "ssl_run " + sr))
                    vals.append(raw)
                out[test][name][b] = vals
    return out, maxdiff, n, problems

def load_frozen():
    """fz[test][model][budget] = [s1,s2,s3] percent; atrnet -> test_accuracy, chips -> mean per class"""
    out = {}
    for r in csv.DictReader(open(ROOT / "CropPlacement/outputs/frozen_probe/frozen_probe.csv")):
        t = r["test"]; m = r["model"]; m = "base" if m == "imagenet" else m.replace("cp_", "")
        col = "test_accuracy" if t == "atrnet" else "test_mean_per_class_accuracy"
        out.setdefault(t, {}).setdefault(m, {}).setdefault(r["budget"], [None] * 3)[int(r["split"]) - 1] = float(r[col]) * 100
    return out

def mean(v): return sum(v) / len(v)
def r1(x): return f"{round(x + 1e-9, 1):.1f}"   # plain rounding to 1 decimal
def wins(a, b): return sum(1 for x, y in zip(a, b) if x > y)
def cmp(tab, test, a, b, bud):
    A, B = tab[test][a][bud], tab[test][b][bud]
    return f"{r1(mean(A))} vs {r1(mean(B))} ({wins(A,B)}/3)  [means {mean(A):.3f} vs {mean(B):.3f}; diffs " + ", ".join(f"{x-y:+.2f}" for x, y in zip(A, B)) + "]"
