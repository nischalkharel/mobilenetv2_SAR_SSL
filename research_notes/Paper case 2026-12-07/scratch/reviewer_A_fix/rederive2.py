import csv, json, glob, os, re
import numpy as np
ROOT = "C:/Users/nisch/Documents/SHREC/2026_2027/mobilenetv2_SAR_SSL"
rows = list(csv.DictReader(open(f"{ROOT}/CropPlacement/outputs/analysis/looks_per_model.csv")))
print("looks columns:", list(rows[0].keys()), "n rows", len(rows))
print("tests:", sorted(set(r["test"] for r in rows)), "pools:", sorted(set(r["pool"] for r in rows)), "finders:", sorted(set(r["finder"] for r in rows)))
def L(test, pool, finder, col):
    v = [float(r[col]) for r in rows if r["test"] == test and r["pool"] == pool and r["finder"] == str(finder)]
    s = [int(r["split"]) for r in rows if r["test"] == test and r["pool"] == pool and r["finder"] == str(finder)]
    return np.array([x for _, x in sorted(zip(s, v))])
for r in rows:
    if r["pool"] == "-": print("no-SSL:", r)
for test in sorted(set(r["test"] for r in rows)):
    for pool in sorted(set(r["pool"] for r in rows) - {"-"}):
        for col in ("mass_in_boxes_pct", "peak_in_box_pct", "object_vs_empty_pct"):
            try:
                a = L(test, pool, 2, col); b = L(test, pool, 1, col)
                if len(a) == 3:
                    print(test, pool, col, "brightness vs random: %.1f vs %.1f (%d/3) %s" % (a.mean(), b.mean(), (a > b).sum(), np.round(a - b, 2)))
            except Exception as e: print("err", test, pool, col, e)
print("box area:", sorted(set((r["test"], r["box_area_pct"]) for r in rows)))
# SSL history
print("\n--- SSL final loss, wall minutes ---")
fl = {}; wall = []; mem = []; fb = {}
for d in sorted(glob.glob(f"{ROOT}/CropPlacement/outputs/ssl/*")):
    name = os.path.basename(d); m = re.search(r"_([SFV]\d)_.*split(\d)", name)
    h = list(csv.DictReader(open(d + "/history.csv")))
    ri = json.load(open(d + "/run_info.json"))
    fl[(m.group(1), int(m.group(2)))] = float(h[-1]["loss"]); fb[(m.group(1), int(m.group(2)))] = float(h[-1]["fallback_rate"])
    wall.append(ri.get("wall_minutes")); mem.append(ri.get("peak_gpu_memory_gb"))
    if m.group(2) == "1": print(name, "epochs", len(h), "steps", ri["cost"]["optimizer_steps"], "images_seen", ri["cost"]["images_seen"], "status", ri["status"])
for p in "SFV":
    print(p, {k: round(np.mean([fl[(f"{p}{k}", s)] for s in (1, 2, 3)]), 2) for k in (1, 2, 3, 4)}, "fallback", {k: round(np.mean([fb[(f"{p}{k}", s)] for s in (1, 2, 3)]), 3) for k in (1, 2, 3, 4)})
print("wall min", min(wall), max(wall), "n", len(wall), "mem", set(mem))
