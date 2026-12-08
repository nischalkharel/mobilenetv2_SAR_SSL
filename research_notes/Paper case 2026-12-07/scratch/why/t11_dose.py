import sys, numpy as np
sys.path.insert(0, "C:/Users/nisch/Documents/SHREC/2026_2027/mobilenetv2_SAR_SSL/research_notes/Paper case 2026-12-07/scratch/why")
from load import *
from scipy.stats import spearmanr
fz, _, _ = frozen(); ft, _ = finetuned()
# plain-background share of local crops, from CropPlacement/outputs/measure/{sardet,fair_tiles,atrnet}.md (rows "... local")
bg = {"S": {1: 40.7, 2: 7.3, 3: 27.3, 4: 8.3}, "F": {1: 34.7, 2: 16.4, 3: 29.7, 4: 16.5}, "V": {1: 12.3, 2: 3.8, 3: 11.6, 4: 6.5}}
# object in the middle + whole object off-center, local crops
ob = {"S": {1: 33.0, 2: 71.3, 3: 50.2, 4: 71.6}, "F": {1: 10.5, 2: 19.2, 3: 13.3, 4: 19.4}, "V": {1: 54.7, 2: 73.5, 3: 60.0, 4: 67.1}}
pts = []
for p in "SFV":
    for f in (2, 3, 4):
        drop = bg[p][1] - bg[p][f]
        row = [p, FN[f], drop, ob[p][f] - ob[p][1]]
        for b in BUD:
            row.append(np.mean([fz[("atrnet", p, f, s, b)] - fz[("atrnet", p, 1, s, b)] for s in (1, 2, 3)]))
        row.append(np.mean([ft[("atrnet", p, f, s, "1pct")] - ft[("atrnet", p, 1, s, "1pct")] for s in (1, 2, 3)]))
        pts.append(row)
        print(f"SSL on {POOLN[p]:11s} {FN[f]:16s}: plain-background local crops {bg[p][1]} -> {bg[p][f]} % (drop {drop:.1f}); object crops change {row[3]:+.1f}; frozen ATRNet gain (unrounded mean of per-repeat differences) 1/3/10 %: {row[4]:+.2f} / {row[5]:+.2f} / {row[6]:+.2f}; fine-tuned 1 %: {row[7]:+.2f}")
d = np.array([r[2] for r in pts]); o = np.array([r[3] for r in pts])
for i, name in ((4, "frozen 1 %"), (5, "frozen 3 %"), (6, "frozen 10 %"), (7, "fine-tuned 1 %")):
    g = np.array([r[i] for r in pts])
    print(f" Spearman, drop in plain-background crops vs gain ({name}): all 9 variants rho {spearmanr(d, g)[0]:+.2f}; the 6 scene-pool variants rho {spearmanr(d[:6], g[:6])[0]:+.2f} | change in object crops vs gain: all 9 rho {spearmanr(o, g)[0]:+.2f}; 6 scene rho {spearmanr(o[:6], g[:6])[0]:+.2f}")
