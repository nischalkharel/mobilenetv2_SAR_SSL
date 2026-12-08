"""Robustness: the same pair table in the OTHER metric (chip tests: overall accuracy; ATRNet-STAR: mean per-class accuracy; detection: AP50, AP small/medium/large)."""
import sys, csv; sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from common import *
def ftk(file, mid, b, key, mul=1.0):
    m = [x for x in tracker(file)["methods"] if x["id"] == mid]
    if not m: return None
    out = []
    for s in (1, 2, 3):
        c = m[0]["cells"].get(f"{b}/{s}")
        if not c or c.get(key) is None: return None
        out.append(c[key] * mul)
    return out
FZ = {}
for r in csv.DictReader(open(ROOT / "CropPlacement/outputs/frozen_probe/frozen_probe.csv", encoding="utf-8")):
    FZ[(r["test"], r["model"], r["budget"], int(r["split"]))] = r
def fzk(test, model, b, key):
    try: return [100 * float(FZ[(test, model, b, s)][key]) for s in (1, 2, 3)]
    except KeyError: return None
print("| Mode | SSL on | Test, metric | Finder | 1 % | 3 % | 10 % |"); print("|---|---|---|---|---|---|---|")
rows = [("fine-tuned", "classification", "x", "mean_class_acc", 1, "ATRNet-STAR test, mean per-class accuracy"),
        ("fine-tuned", "chips", "c", "overall", 1, "SARDet-100K chip test, overall accuracy"),
        ("fine-tuned", "fair_chips", "f", "overall", 1, "FAIR-CSAR chip test, overall accuracy"),
        ("fine-tuned", "detection", "d", "map50", 100, "SARDet-100K detection, AP50"),
        ("fine-tuned", "detection", "d", "map75", 100, "SARDet-100K detection, AP75"),
        ("fine-tuned", "detection", "d", "map_small", 100, "SARDet-100K detection, AP small objects"),
        ("fine-tuned", "detection", "d", "map_medium", 100, "SARDet-100K detection, AP medium objects"),
        ("fine-tuned", "detection", "d", "map_large", 100, "SARDet-100K detection, AP large objects")]
for mode, f, pre, key, mul, nm in rows:
    for p in "SFV":
        for k in (2, 3, 4):
            cs = [cmp3(ftk(f, f"{pre}_cp_{p}{k}", b, key, mul), ftk(f, f"{pre}_cp_{p}1", b, key, mul)) for b in BUD]
            if cs[0] is None: continue
            print(f"| {mode} | {POOL[p]} | {nm} | {FIND[k]} | " + " | ".join(say(c) for c in cs) + " |")
for test, key, nm in (("atrnet", "test_mean_per_class_accuracy", "ATRNet-STAR test, mean per-class accuracy"), ("sardet_chips", "test_accuracy", "SARDet-100K chip test, overall accuracy"), ("fair_chips", "test_accuracy", "FAIR-CSAR chip test, overall accuracy")):
    for p in "SFV":
        for k in (2, 3, 4):
            cs = [cmp3(fzk(test, f"cp_{p}{k}", b, key), fzk(test, f"cp_{p}1", b, key)) for b in BUD]
            print(f"| frozen probe | {POOL[p]} | {nm} | {FIND[k]} | " + " | ".join(say(c) for c in cs) + " |")
