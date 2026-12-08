"""Cross-check situations.json 'All test pictures' against tracker/data (independent collection of the same runs)."""
import sys, json; sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from common import *
D = json.load(open(ROOT / "CropPlacement/outputs/analysis/situations.json", encoding="utf-8"))["tests"]
MAP = {"ATRNet-STAR": ("classification", "x", "acc", 1), "SARDet-100K": ("chips", "c", "overall", 1), "FAIR-CSAR": ("fair_chips", "f", "overall", 1), "SARDet-100K detection": ("detection", "d", "map", 100)}
for T, (f, pre, key, mul) in MAP.items():
    n = bad = miss = 0; worst = 0
    for p in "SFV":
        for k in (1, 2, 3, 4):
            m = [x for x in tracker(f)["methods"] if x["id"] == f"{pre}_cp_{p}{k}"]
            for b in BUD:
                for s in (1, 2, 3):
                    tv = m[0]["cells"].get(f"{b}/{s}", {}).get(key) if m else None
                    sv = D[T]["situations"]["All test pictures"]["all"].get(p, {}).get(str(k), {}).get(b, {}).get(str(s))
                    if tv is None and sv is None: continue
                    if tv is None or sv is None: miss += 1; print("  only in", "tracker" if sv is None else "situations", T, p, k, b, s); continue
                    n += 1; d = abs(tv * mul - sv); worst = max(worst, d); bad += d > 0.011
    print(f"{T}: {n} runs compared, {bad} differ by more than 0.01, largest difference {worst:.3f}, {miss} present in only one file")
