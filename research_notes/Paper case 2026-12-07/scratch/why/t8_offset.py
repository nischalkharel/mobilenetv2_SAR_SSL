"""Fine-tuned ATRNet-STAR test accuracy by where the vehicle sits in the chip (center-prior test), from predictions.csv."""
import sys, csv, re, numpy as np
sys.path.insert(0, "C:/Users/nisch/Documents/SHREC/2026_2027/mobilenetv2_SAR_SSL/research_notes/Paper case 2026-12-07/scratch/why")
from load import *
from pathlib import Path
ft, cells = finetuned()
base = Path("C:/Users/nisch/Documents/SHREC/2026_2027/ATRNet-STAR/Ground_Range/Amplitude_8bit")
soc = [d / "SOC_40classes" for d in base.iterdir() if (d / "SOC_40classes").exists()][0]
cache = Path(sys.argv[1])
def preds(c):
    p = REPO / c["run"] / "eval_test" / "predictions.csv"
    return {r["relative_path"]: int(r["correct"]) for r in csv.DictReader(open(p, encoding="utf-8"))}
P0 = preds(cells[("atrnet", "S", 1, 1, "1pct")])
names = sorted(P0)
if cache.exists():
    g = np.load(cache)
    off, area, cc = g["off"], g["area"], g["cc"]
else:
    off, area, cc = [], [], []
    for n in names:
        xml = (soc / n).with_suffix(".xml").read_text(encoding="utf-8", errors="replace")
        b = {k: int(re.search(rf"<{k}>(-?\d+)</{k}>", xml).group(1)) for k in ("xmin", "ymin", "xmax", "ymax")}
        x1, y1, x2, y2 = max(b["xmin"], 0), max(b["ymin"], 0), min(b["xmax"] + 1, 128), min(b["ymax"] + 1, 128)
        off.append(np.hypot((x1 + x2) / 2 - 64, (y1 + y2) / 2 - 64)); area.append((x2 - x1) * (y2 - y1) / 128 ** 2); cc.append(x1 <= 64 <= x2 and y1 <= 64 <= y2)
    off, area, cc = np.array(off), np.array(area), np.array(cc)
    np.savez(cache, off=off, area=area, cc=cc)
print(f"ATRNet-STAR test, {len(names)} chips: vehicle box center offset from chip center, px of 128: 5/25/50/75/95 pct {np.percentile(off,[5,25,50,75,95]).round(1)}; box covers chip center: {100*cc.mean():.1f} %; box area share 5/50/95 pct {np.percentile(100*area,[5,50,95]).round(1)} %")
q = np.quantile(off, [1/3, 2/3]); g = np.digitize(off, q)
groups = [("offset low (<= %.0f px)" % q[0], g == 0), ("offset mid", g == 1), ("offset high (> %.0f px)" % q[1], g == 2), ("box covers chip center", cc), ("box does NOT cover chip center", ~cc)]
for b in BUD:
    for pool in "SFV":
        for f in (2, 4):
            if ("atrnet", pool, f, 1, b) not in cells: continue
            acc = {}
            for ff in (1, f):
                for s in (1, 2, 3):
                    p = preds(cells[("atrnet", pool, ff, s, b)])
                    acc[(ff, s)] = np.array([p[n] for n in names])
            line = f"fine-tuned {b:5s} SSL on {POOLN[pool]:11s} random -> {FN[f][:10]:10s}:"
            for gn, m in groups:
                a = [100 * acc[(f, s)][m].mean() for s in (1, 2, 3)]; r = [100 * acc[(1, s)][m].mean() for s in (1, 2, 3)]
                line += f"\n      {gn:32s} n={m.sum():5d}: {np.mean(r):5.1f} -> {np.mean(a):5.1f} ({sum(x>y for x,y in zip(a,r))}/3)"
            print(line)
