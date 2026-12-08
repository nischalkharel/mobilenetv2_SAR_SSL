import sys, csv, numpy as np
sys.path.insert(0, "C:/Users/nisch/Documents/SHREC/2026_2027/mobilenetv2_SAR_SSL/research_notes/Paper case 2026-12-07/scratch/why")
from load import *
ft, cells = finetuned()
def hist(c):
    return list(csv.DictReader(open(REPO / c["run"] / "history.csv", encoding="utf-8")))
EP = [1, 2, 3, 5, 8, 12, 20, 30]
print("ATRNet-STAR fine-tune learning curves (history.csv of each run; mean of 3 repeats). val = 800 validation chips.")
for b in BUD:
    for p in "SFV":
        H = {f: [hist(cells[("atrnet", p, f, s, b)]) for s in (1, 2, 3)] for f in (1, 2)}
        n = min(len(h) for f in H for h in H[f])
        for col, scale in (("val_acc", 100), ("train_acc", 100), ("train_loss", 1)):
            line = f" {b:5s} SSL on {POOLN[p]:11s} {col:10s} epoch:"
            for e in EP:
                if e > n: continue
                r = np.mean([scale * float(h[e - 1][col]) for h in H[1]]); a = np.mean([scale * float(h[e - 1][col]) for h in H[2]])
                line += f"  e{e}: {r:.1f}->{a:.1f}" if scale == 100 else f"  e{e}: {r:.2f}->{a:.2f}"
            print(line + "   (random -> brightness)")
        # mean val gap early vs late
        gap = np.mean([[100 * (float(H[2][s][e][ 'val_acc']) - float(H[1][s][e]['val_acc'])) for e in range(n)] for s in range(3)], 0)
        print(f"       val gap (brightness - random): epochs 1-5 mean {gap[:5].mean():+.1f}, epochs 6-15 {gap[5:15].mean():+.1f}, epochs 16-30 {gap[15:].mean():+.1f}; lr epoch1 {H[1][0][0]['lr']}")
c = cells[("atrnet", "S", 2, 1, "10pct")]
import json
print(json.dumps(json.load(open(REPO / c["run"] / "config.json"))["train"]))
