import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from core import *
import glob, csv
ft, md, n, prob = load_ft()
print("P1 V2-V1 ft 1%:", cmp(ft, "atrnet", "V2", "V1", "1pct"))
print("P2 V4-V1 ft 1%:", cmp(ft, "atrnet", "V4", "V1", "1pct"))
print("P3 V3-V1 ft 1%:", cmp(ft, "atrnet", "V3", "V1", "1pct"))
print("P4 det S2-S1 1%:", cmp(ft, "detection", "S2", "S1", "1pct"))
# P5: SARDet chip test, SSL on SARDet, 1 %, per-source groups, share of chips right, clean test
d = rj(ROOT / "tracker/data/chips.json"); M = {m["id"]: m for m in d["methods"]}
big = ["HRSID", "Shipdataset", "MSAR", "SSDD"]; small = ["SADD", "SAR-AIRcraft", "SIVED", "OGSOD"]
def grp(mid, s, names, evd="eval_test_clean"):
    c = M[mid]["cells"][f"1pct/{s}"]; run = ROOT / c["run"]
    rows = list(csv.DictReader(open(run / evd / "predictions.csv", encoding="utf-8")))
    return rows
r = grp("c_cp_S1", "1", big); print("prediction columns:", list(r[0].keys()))
met = rj(ROOT / M["c_cp_S1"]["cells"]["1pct/1"]["run"] / "eval_test_clean" / "metrics.json")
print("metrics keys:", list(met.keys()))
def acc(mid, names):
    out = []
    for s in SPL:
        met = rj(ROOT / M[mid]["cells"][f"1pct/{s}"]["run"] / "eval_test_clean" / "metrics.json")
        a = met["per_source_accuracy"]; cnt = met.get("per_source_count") or M[mid]["cells"][f"1pct/{s}"]["per_source_n"]
        out.append(100 * sum(a[k] * cnt[k] for k in names) / sum(cnt[k] for k in names))
    return out
for nm, g in (("big-drop", big), ("small-drop", small)):
    a, b = acc("c_cp_S2", g), acc("c_cp_S1", g)
    print("P5", nm, f"{mean(a):.2f} vs {mean(b):.2f} gain {mean(a)-mean(b):+.2f} ({wins(a,b)}/3)")
# P6 from looks_per_model.csv
rows = list(csv.DictReader(open(ROOT / "CropPlacement/outputs/analysis/looks_per_model.csv")))
g = lambda f, col: [float(r[col]) for r in sorted(rows, key=lambda r: r["split"]) if r["test"] == "sardet" and r["pool"] == "S" and r["finder"] == str(f)]
print("P6a mass", g(2, "mass_in_boxes_pct"), g(1, "mass_in_boxes_pct"), "P6b obj vs empty", mean(g(2, "object_vs_empty_pct")), mean(g(1, "object_vs_empty_pct")))
# SSL V finish times; V fine-tune start times
for dd in sorted(glob.glob(str(ROOT / "CropPlacement/outputs/ssl/*_V*"))):
    ri = rj(Path(dd) / "run_info.json"); print(Path(dd).name[:35], ri.get("started"), ri.get("finished"), ri.get("status"))
c = rj(ROOT / "tracker/data/classification.json"); MC = {m["id"]: m for m in c["methods"]}
st = sorted(MC[f"x_cp_V{k}"]["cells"][f"{b}/{s}"]["started"] for k in "1234" for b in BUD for s in SPL)
print("V fine-tunes (ATRNet test) started:", st[0], "to", st[-1])
# P5 runs finish
fin = sorted(M[f"c_cp_S{k}"]["cells"][f"1pct/{s}"]["finished"] for k in "12" for s in SPL)
print("P5 six fine-tunes finished:", fin)
# ---- older runs
for mid in ("xa_dino", "xa_ro", "xa_ror", "a0", "x_cp_base", "xa_rso", "xa_rsor"):
    m = MC[mid]; line = []
    for b in BUD:
        vals = []
        for s in SPL:
            cell = m["cells"].get(f"{b}/{s}")
            if not cell: vals.append(None); continue
            raw = rj(ROOT / cell["run"] / "eval_test" / "metrics.json")["overall_accuracy"] * 100
            vals.append(raw)
        ok = [v for v in vals if v is not None]
        line.append(f"{b}: {r1(mean(ok))} (n={len(ok)}; {[round(v,2) for v in ok]})")
    print(mid, "|", m["label"], "|", m.get("ssl"), "|", " ; ".join(line))
    print("     note:", m.get("note", "")[:300])
