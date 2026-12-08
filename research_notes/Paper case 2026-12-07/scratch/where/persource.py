"""Within SARDet-100K: per-source drop in plain-background crops vs per-source gain (chip test and detection), SSL on SARDet-100K."""
import sys, json; sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from common import *
from scipy.stats import spearmanr
M = json.load(open(ROOT / "CropPlacement/outputs/measure/sardet.json", encoding="utf-8"))["summary"]
D = json.load(open(ROOT / "CropPlacement/outputs/analysis/situations.json", encoding="utf-8"))["tests"]
RID = {1: "S1_dino_sardet", 2: "S2_brightness_sardet", 3: "S3_sarmae_sardet", 4: "S4_dinosar_sardet"}
src = [k[7:] for k in M if k.startswith("source:")]
def drop(s, k): return 100 * (M["source:" + s]["crops"][RID[1]]["local"]["share"]["background"] - M["source:" + s]["crops"][RID[k]]["local"]["share"]["background"])
def cell(T, s, p, k, b):
    c = D[T]["situations"]["Source dataset"][s][p]
    return cmp3([c[str(k)][b][str(i)] for i in (1, 2, 3)], [c["1"][b][str(i)] for i in (1, 2, 3)])
print("| Source | drop in plain-background small crops, brightness rule (points) | chip test 1 % | chip test 3 % | chip test 10 % | detection AP 1 % | detection AP 3 % | detection AP 10 % |"); print("|" + "---|" * 8)
for s in sorted(src, key=lambda s: -drop(s, 2)):
    print(f"| {s} | {drop(s,2):.1f} | " + " | ".join(say(cell(T, s, "S", 2, b)) for T in ("SARDet-100K", "SARDet-100K detection") for b in BUD) + " |")
print("\nSpearman over the 9 sources, per-source drop vs per-source gain (SSL on SARDet-100K):\n")
print("| Finder | Test | 1 % | 3 % | 10 % |"); print("|---|---|---|---|---|")
for k in (2, 3, 4):
    for T, nm in (("SARDet-100K", "chip test (share right)"), ("SARDet-100K detection", "detection AP")):
        print(f"| {FIND[k]} | {nm} | " + " | ".join("%+.2f (p %.2f)" % spearmanr([drop(s, k) for s in src], [cell(T, s, "S", k, b)["raw"] for s in src]) for b in BUD) + " |")
