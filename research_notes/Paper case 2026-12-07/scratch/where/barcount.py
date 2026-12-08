"""Counts of sub-groups passing each bar, with the number expected from coin-flip noise."""
import sys, json; sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from common import *
D = json.load(open(ROOT / "CropPlacement/outputs/analysis/situations.json", encoding="utf-8"))["tests"]
def cell(T, s, g, p, k, b):
    try:
        c = D[T]["situations"][s][g][p]
        return cmp3([c[str(k)][b][str(i)] for i in (1, 2, 3)], [c["1"][b][str(i)] for i in (1, 2, 3)])
    except KeyError: return None
NAME = {"ATRNet-STAR": "ATRNet-STAR test", "SARDet-100K": "SARDet-100K chip test", "FAIR-CSAR": "FAIR-CSAR chip test", "SARDet-100K detection": "SARDet-100K detection"}
print("| Test | Finder | sub-groups | (A) group-and-label-amount cases higher 3/3 in BOTH scene pools / lower in both / expected by chance each | (B) sub-groups higher 3/3 at 2+ label amounts, SSL on SARDet-100K / FAIR-CSAR; lower; expected by chance per pool | (C) sub-groups passing A at 2+ label amounts: higher / lower |")
print("|---|---|---|---|---|---|")
tot = 0
for T in D:
    sits = D[T]["situations"]; groups = [(s, g) for s in sits if s != "All test pictures" for g in sits[s]]
    tot += len(groups)
    for k in (2, 3, 4):
        c = {(s, g, p, b): cell(T, s, g, p, k, b) for s, g in groups for p in "SF" for b in BUD}
        Aup = sum(all(c[(s, g, p, b)]["up"] == 3 for p in "SF") for s, g in groups for b in BUD)
        Adn = sum(all(c[(s, g, p, b)]["up"] == 0 for p in "SF") for s, g in groups for b in BUD)
        Bup = [sum(sum(c[(s, g, p, b)]["up"] == 3 for b in BUD) >= 2 for s, g in groups) for p in "SF"]
        Bdn = [sum(sum(c[(s, g, p, b)]["up"] == 0 for b in BUD) >= 2 for s, g in groups) for p in "SF"]
        Cup = [f"{s} / {g}" for s, g in groups if sum(all(c[(s, g, p, b)]["up"] == 3 for p in "SF") for b in BUD) >= 2]
        Cdn = [f"{s} / {g}" for s, g in groups if sum(all(c[(s, g, p, b)]["up"] == 0 for p in "SF") for b in BUD) >= 2]
        print(f"| {NAME[T]} | {FIND[k]} | {len(groups)} | {Aup} / {Adn} / {len(groups)*3/64:.1f} | {Bup[0]} / {Bup[1]}; {Bdn[0]} / {Bdn[1]}; {len(groups)*0.043:.1f} | {len(Cup)} ({'; '.join(Cup) or 'none'}) / {len(Cdn)} ({'; '.join(Cdn) or 'none'}) |")
print(f"\nTotal sub-groups looked at: {tot} (ATRNet-STAR 66 = 26 condition groups + 40 vehicle types).")
