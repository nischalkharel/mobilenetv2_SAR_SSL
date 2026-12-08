"""Extras: per-repeat differences of the key pairs, link to 'mass in boxes', gain per point of waste removed, convergence of the scene pools."""
import sys, json, csv, statistics as st; sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from common import *
from scipy.stats import spearmanr
print("### Per-repeat differences (finder minus random crops, same repeat), ATRNet-STAR test\n")
print("| Mode | SSL on | Finder | 1 %: repeats 1, 2, 3 | 3 % | 10 % |"); print("|---|---|---|---|---|---|")
for mode in ("frozen probe", "fine-tuned"):
    for p in "SFV":
        for k in (2, 3, 4):
            row = []
            for b in BUD:
                c = cmp3(fz_cp("atrnet", p, k, b), fz_cp("atrnet", p, 1, b)) if mode == "frozen probe" else cmp3(ft_cp("atrnet", p, k, b), ft_cp("atrnet", p, 1, b))
                row.append(", ".join(f"{d:+.1f}" for d in c["d"]))
            print(f"| {mode} | {POOL[p]} | {FIND[k]} | " + " | ".join(row) + " |")
print("\n### Spread of the 3 repeats of the SAME model kind (standard deviation over repeats, points), to judge what size of difference is noise\n")
print("| Test | Mode | SD of random-crop scores over repeats (pools SARDet-100K / FAIR-CSAR / ATRNet-STAR), 1 % | 3 % | 10 % |"); print("|---|---|---|---|---|")
for test in ("atrnet", "sardet_chips", "fair_chips", "detection"):
    for mode in ("frozen probe", "fine-tuned"):
        if mode == "frozen probe" and test == "detection": continue
        row = []
        for b in BUD:
            v = []
            for p in "SFV":
                x = fz_cp(test, p, 1, b) if mode == "frozen probe" else ft_cp(test, p, 1, b)
                v.append("n/a" if x is None else f"{st.stdev(x):.2f}")
            row.append(" / ".join(v))
        print(f"| {TESTNAME[test]} | {mode} | " + " | ".join(row) + " |")
print("\n### Spread of the paired differences (brightness rule minus random crops; SD over the 3 repeats)\n")
print("| Test | Mode | SSL on | 1 %: mean diff (SD) | 3 % | 10 % |"); print("|---|---|---|---|---|---|")
for test in ("atrnet", "sardet_chips", "fair_chips", "detection"):
    for mode in ("frozen probe", "fine-tuned"):
        if mode == "frozen probe" and test == "detection": continue
        for p in "SFV":
            row = []
            for b in BUD:
                c = cmp3(fz_cp(test, p, 2, b), fz_cp(test, p, 1, b)) if mode == "frozen probe" else cmp3(ft_cp(test, p, 2, b), ft_cp(test, p, 1, b))
                row.append("not run" if c is None else f"{c['raw']:+.2f} ({st.stdev(c['d']):.2f})")
            print(f"| {TESTNAME[test]} | {mode} | {POOL[p]} | " + " | ".join(row) + " |")
# convergence of the two scene pools
print("\n### Do the two scene pools converge once crops are placed? ATRNet-STAR test, frozen probe and fine-tuned (mean of 3 repeats)\n")
print("| Mode | Label amount | random crops: SSL on FAIR-CSAR vs SSL on SARDet-100K | brightness rule: FAIR-CSAR vs SARDet-100K | DINOSAR map: FAIR-CSAR vs SARDet-100K |"); print("|---|---|---|---|---|")
for mode in ("frozen probe", "fine-tuned"):
    g = fz_cp if mode == "frozen probe" else ft_cp
    for b in BUD:
        print(f"| {mode} | {BUDN[b]} | " + " | ".join(f"{r1(mean(g('atrnet','F',k,b))):.1f} vs {r1(mean(g('atrnet','S',k,b))):.1f}" for k in (1, 2, 4)) + " |")
# looks link
L = list(csv.DictReader(open(ROOT / "CropPlacement/outputs/analysis/looks_per_model.csv", encoding="utf-8")))
def look(test, p, k, col):
    v = [float(r[col]) for r in L if r["test"] == test and r["pool"] == p and r["finder"] == str(k)]
    return v if len(v) == 3 else None
pts = json.load(open(__import__("pathlib").Path(__file__).parent / "dose_points.json"))
print("\n### Link to what the frozen models look at (ATRNet-STAR test chips, 1000 pictures): change in 'mass in boxes' vs frozen gain, 9 points\n")
print("| SSL pool | Finder | drop in plain-background small crops | mass in boxes, finder vs random (x/3) | frozen gain at 3 % labels (points) |"); print("|---|---|---|---|---|")
xs, ys, zs = [], [], []
for r in pts:
    a, b_ = look("atrnet", r["pool"], r["k"], "mass_in_boxes_pct"), look("atrnet", r["pool"], 1, "mass_in_boxes_pct")
    d = mean(a) - mean(b_); up = sum(x > y for x, y in zip(a, b_))
    xs.append(r["drop"]); ys.append(d); zs.append(r["frozen|3pct"])
    print(f"| {POOL[r['pool']]} | {FIND[r['k']]} | {r['drop']:.1f} | {mean(a):.1f} vs {mean(b_):.1f} ({up}/3) | {r['frozen|3pct']:+.1f} |")
print(f"\nSpearman, 9 points: drop in plain background vs change in mass in boxes {spearmanr(xs, ys)[0]:+.2f} (p {spearmanr(xs, ys)[1]:.3f}); change in mass in boxes vs frozen gain at 3 % {spearmanr(ys, zs)[0]:+.2f} (p {spearmanr(ys, zs)[1]:.3f}).")
print("\n### Gain per point of plain-background crops removed (frozen probe, ATRNet-STAR test; raw mean gain / drop)\n")
print("| SSL pool | Finder | drop | 1 % | 3 % | 10 % |"); print("|---|---|---|---|---|---|")
for r in pts:
    print(f"| {POOL[r['pool']]} | {FIND[r['k']]} | {r['drop']:.1f} | " + " | ".join(f"{r['frozen|'+b]:+.2f} / {r['drop']:.1f} = {r['frozen|'+b]/r['drop']:+.3f}" for b in BUD) + " |")
