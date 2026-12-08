import sys, csv, json, re, numpy as np
sys.path.insert(0, "C:/Users/nisch/Documents/SHREC/2026_2027/mobilenetv2_SAR_SSL/research_notes/Paper case 2026-12-07/scratch/why")
from load import *
from scipy.stats import spearmanr
fz, _, _ = frozen(); ft, _ = finetuned()
L = {}
for r in csv.DictReader(open(REPO / "CropPlacement/outputs/analysis/looks_per_model.csv", encoding="utf-8")):
    L[(r["test"], r["pool"], int(r["finder"]), int(r["split"]))] = r
PR = {}
for d in (REPO / "CropPlacement/outputs/probes").iterdir():
    m = re.match(r"([SF])(\d)_.*_split(\d)", d.name)
    PR[(m.group(1), int(m.group(2)), int(m.group(3)))] = json.load(open(d / "probe_results.json"))
print("### Across the 12 models of a pool (4 placements x 3 repeats): Spearman between a model measure and frozen ATRNet-STAR accuracy at 10 % labels")
for p in "SFV":
    keys = [(p, f, s) for f in (1, 2, 3, 4) for s in (1, 2, 3)]
    y = [fz[("atrnet", p, f, s, "10pct")] for p, f, s in keys]
    out = []
    for name, fn in (("mass in boxes, ATRNet chips", lambda k: float(L[("atrnet",) + k]["mass_in_boxes_pct"])),
                     ("peak in a box, ATRNet chips", lambda k: float(L[("atrnet",) + k]["peak_in_box_pct"])),
                     ("mass in boxes, SARDet scenes", lambda k: float(L[("sardet",) + k]["mass_in_boxes_pct"])),
                     ("mass in boxes, FAIR tiles", lambda k: float(L[("fair",) + k]["mass_in_boxes_pct"])),
                     ("object vs empty, SARDet", lambda k: float(L[("sardet",) + k]["object_vs_empty_pct"]))):
        out.append(f"{name}: rho {spearmanr([fn(k) for k in keys], y)[0]:+.2f}")
    if p in "SF":
        for name in ("effective_rank", "source_probe_acc", "feature_std_mean"):
            out.append(f"{name} (SARDet val scenes): rho {spearmanr([PR[k][name] for k in keys], y)[0]:+.2f}")
    print(f" SSL on {POOLN[p]}: " + "; ".join(out))
print("\n### Placement-level table (mean of 3 repeats): share of local crops with an object in the middle or whole (measure/*.md), mass in boxes on ATRNet chips, frozen ATRNet 10 %")
meas = {"S": {1: (4.5, 28.5, 40.7), 2: (15.5, 55.8, 7.3), 3: (9.5, 40.7, 27.3), 4: (14.4, 57.2, 8.3)},
        "F": {1: (2.5, 8.0, 34.7), 2: (4.9, 14.3, 16.4), 3: (2.9, 10.4, 29.7), 4: (4.9, 14.5, 16.5)},
        "V": {1: (40.4, 14.3, 12.3), 2: (63.8, 9.7, 3.8), 3: (49.9, 10.1, 11.6), 4: (54.0, 13.1, 6.5)}}
for p in "SFV":
    for f in (1, 2, 3, 4):
        mass = np.mean([float(L[("atrnet", p, f, s)]["mass_in_boxes_pct"]) for s in (1, 2, 3)])
        peak = np.mean([float(L[("atrnet", p, f, s)]["peak_in_box_pct"]) for s in (1, 2, 3)])
        a = np.mean([fz[("atrnet", p, f, s, "10pct")] for s in (1, 2, 3)]); a1 = np.mean([fz[("atrnet", p, f, s, "1pct")] for s in (1, 2, 3)])
        print(f"  SSL on {POOLN[p]:11s} {FN[f]:26s} local crops: object in middle {meas[p][f][0]:5.1f} %, whole object off-center {meas[p][f][1]:5.1f} %, plain background {meas[p][f][2]:5.1f} % | ATRNet chips mass in boxes {mass:.1f} %, peak in box {peak:.1f} % | frozen ATRNet 1 % {a1:.1f}, 10 % {a:.1f}")
