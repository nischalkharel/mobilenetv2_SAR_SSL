"""A:M5, B:W3, C:M10, C:M13 from the raw ATRNet-STAR test .xml boxes and the raw eval_test/predictions.csv files."""
import csv, re, glob, os, statistics, sys
from pathlib import Path
import aud
from aud import r1, mean, ROOT
S, extra, FR = aud.load_raw()
base = Path("C:/Users/nisch/Documents/SHREC/2026_2027/ATRNet-STAR/Ground_Range/Amplitude_8bit")
soc = [d / "SOC_40classes" for d in base.iterdir() if (d / "SOC_40classes").exists()][0]
def preds(method, b, s):
    p = extra[(("atr", "ft", method, b), s)]["run"] + "/eval_test/predictions.csv"
    return {r["relative_path"]: int(r["correct"]) for r in csv.DictReader(open(p, encoding="utf-8"))}
P = preds("S1", 1, 1); names = sorted(P)
cc = {}; area = {}; sizes = set()
for n in names:
    xml = (soc / n).with_suffix(".xml").read_text(encoding="utf-8", errors="replace")
    b = {k: int(re.search(rf"<{k}>(-?\d+)</{k}>", xml).group(1)) for k in ("xmin", "ymin", "xmax", "ymax")}
    w = re.search(r"<width>(\d+)</width>", xml); h = re.search(r"<height>(\d+)</height>", xml)
    W = int(w.group(1)) if w else 128; H = int(h.group(1)) if h else 128; sizes.add((W, H))
    x1, y1, x2, y2 = max(b["xmin"], 0), max(b["ymin"], 0), min(b["xmax"] + 1, W), min(b["ymax"] + 1, H)
    cc[n] = (x1 <= W / 2 <= x2) and (y1 <= H / 2 <= y2); area[n] = (x2 - x1) * (y2 - y1) / (W * H)
print("test chips:", len(names), "chip sizes in xml:", sorted(sizes)[:5], len(sizes))
print("box covers chip center: %.2f %%" % (100 * mean([cc[n] for n in names])), "; median box area share %.2f %%, mean %.2f %%" % (100 * statistics.median(area.values()), 100 * mean(list(area.values()))))
for pool in "SF":
    for grp, sel in (("box covers center", [n for n in names if cc[n]]), ("box does NOT cover center", [n for n in names if not cc[n]])):
        A = []; B = []
        for s in (1, 2, 3):
            pa, pb = preds(pool + "2", 1, s), preds(pool + "1", 1, s)
            A.append(100 * mean([pa[n] for n in sel])); B.append(100 * mean([pb[n] for n in sel]))
        print(f"fine-tuned 1% SSL on {pool}, {grp} (n={len(sel)}): brightness {r1(mean(A)):.1f} vs random {r1(mean(B)):.1f} ({sum(1 for x, y in zip(A, B) if x > y)}/3)")
