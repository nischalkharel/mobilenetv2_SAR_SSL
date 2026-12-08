"""(b) spot coverage per finder and pool, from CropPlacement/outputs/measure/*.json."""
import sys, json, csv; sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from common import *
from scipy.stats import spearmanr
MF = {"S": "sardet", "F": "fair_tiles", "V": "atrnet"}
M = {p: json.load(open(ROOT / f"CropPlacement/outputs/measure/{MF[p]}.json", encoding="utf-8")) for p in MF}
FN = {"brightness": "brightness rule", "sarmae": "SARMAE", "dinosar": "DINOSAR map"}
def line(p, group, label):
    g = M[p]["summary"][group]; out = []
    for f in ("brightness", "sarmae", "dinosar"):
        s = g["spots"][f]; n = g["pictures"]; c = s["pictures_by_spot_count"]
        with_spot = 100 * (n - c["0"]) / n; five = 100 * c["5"] / n; one = 100 * c["1"] / n
        out.append(f"| {label} | {n:,} | {FN[f]} | {with_spot:.1f} | {one:.1f} | {five:.1f} | {s['spots']/n:.2f} | {100*s['spots_on_labeled_object']:.1f} | {100*s['labeled_objects_with_a_spot']:.1f} | {s['spots']*s['spots_on_labeled_object']/n:.2f} |")
    return out
print("| SSL pool (group) | pictures | Finder | pictures with at least 1 spot (%) | exactly 1 spot (%) | 5 spots, the cap (%) | mean spots per picture | spots on a labeled object (%) | labeled objects with a spot (%) | mean spots on a labeled object per picture |")
print("|" + "---|" * 10)
for p, grp, lab in (("S", "all", "SARDet-100K, all"), ("S", "sea_sources", "SARDet-100K, sea sources"), ("S", "land_sources", "SARDet-100K, land sources"), ("F", "all", "FAIR-CSAR, all"), ("V", "all", "ATRNet-STAR, all")):
    print("\n".join(line(p, grp, lab)))
print(f"\nFAIR-CSAR pictures without any labeled object: {M['F']['summary']['all']['pictures_without_labeled_object']:,} of {M['F']['summary']['all']['pictures']:,}; SARDet-100K: {M['S']['summary']['all']['pictures_without_labeled_object']}; ATRNet-STAR: {M['V']['summary']['all']['pictures_without_labeled_object']}.")
# per source SARDet: waste drop and spot precision
RID = ["S1_dino_sardet", "S2_brightness_sardet", "S3_sarmae_sardet", "S4_dinosar_sardet"]
print("\n### SARDet-100K per source: plain-background share of small crops, random -> brightness rule / SARMAE / DINOSAR map; share of brightness spots on a labeled object\n")
print("| Source | pictures | random | brightness rule | SARMAE | DINOSAR map | brightness spots on an object (%) | SARMAE spots on an object (%) | DINOSAR spots on an object (%) |"); print("|" + "---|" * 9)
for k, g in M["S"]["summary"].items():
    if not k.startswith("source:"): continue
    bg = [100 * g["crops"][r]["local"]["share"]["background"] for r in RID]
    print(f"| {k[7:]} | {g['pictures']:,} | " + " | ".join(f"{x:.1f}" for x in bg) + " | " + " | ".join(f"{100*g['spots'][f]['spots_on_labeled_object']:.1f}" for f in ("brightness", "sarmae", "dinosar")) + " |")
# looks: mass in boxes on ATRNet test chips vs frozen gain (9 points)
L = list(csv.DictReader(open(ROOT / "CropPlacement/outputs/analysis/looks_per_model.csv", encoding="utf-8")))
print("\nlooks_per_model.csv columns:", list(L[0].keys())); print("tests:", sorted(set(r["test"] for r in L)), "pools:", sorted(set(r["pool"] for r in L)), "finders:", sorted(set(r["finder"] for r in L)))
