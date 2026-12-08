import json, glob, re, numpy as np
from pathlib import Path
R = Path("C:/Users/nisch/Documents/SHREC/2026_2027/mobilenetv2_SAR_SSL/CropPlacement/outputs/probes")
rows = {}
keys = None
for d in sorted(R.iterdir()):
    m = re.match(r"([SF])(\d)_.*_split(\d)", d.name)
    j = json.load(open(d / "probe_results.json"))
    if keys is None:
        print(json.dumps(j)[:1500]); keys = 1
    rows[(m.group(1), int(m.group(2)), int(m.group(3)))] = j
def get(j, path):
    for p in path: j = j[p]
    return j
print()
FN = {1: "random", 2: "brightness", 3: "SARMAE", 4: "DINOSAR"}
for key in ("effective_rank", "feature_cosine_mean", "feature_std_mean", "class_presence_mean_ap", "source_probe_acc", "knn10_source_agreement", "knn10_classset_agreement", "shipdataset_polarization_probe_acc"):
    print("==", key, "(SARDet-100K val images, 4000; mean of 3 repeats [per repeat]; wins vs random)")
    for p in "SF":
        base = [rows[(p, 1, s)][key] for s in (1, 2, 3)]
        for f in (1, 2, 3, 4):
            v = [rows[(p, f, s)][key] for s in (1, 2, 3)]
            w = sum(a > b for a, b in zip(v, base))
            print(f"   pool {p} {FN[f]:10s} {np.mean(v):9.4f} {['%.4f' % x for x in v]} {'' if f == 1 else str(w) + '/3 higher'}")
