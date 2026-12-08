import re, csv, json, statistics
from pathlib import Path
from collections import Counter
ROOT = Path("C:/Users/nisch/Documents/SHREC/2026_2027/mobilenetv2_SAR_SSL")
base = Path("C:/Users/nisch/Documents/SHREC/2026_2027/ATRNet-STAR/Ground_Range/Amplitude_8bit")
top = [d for d in base.iterdir() if (d / "SOC_50classes").exists()][0]
s50 = top / "SOC_50classes"
for part in sorted(p for p in s50.iterdir() if p.is_dir()):
    hb = [f for f in part.rglob("HB*.tif")]
    alltif = [f for f in part.rglob("*.tif")]
    cls = Counter(f.parent.name for f in hb)
    print(part.name, "HB*.tif:", len(hb), "all tif:", len(alltif), "folders with HB files:", len(cls), dict(cls))
    allcls = Counter(f.parent.name for f in alltif)
    print("   class folders total:", len(allcls))
# vehicle box share of the chip, ATRNet SOC-40 official test, from the XML next to each test chip
d = json.load(open(ROOT / "tracker/data/classification.json"))
M = {m["id"]: m for m in d["methods"]}
run = ROOT / M["x_cp_S1"]["cells"]["1pct/1"]["run"]
names = sorted(r["relative_path"] for r in csv.DictReader(open(run / "eval_test" / "predictions.csv", encoding="utf-8")))
soc = top / "SOC_40classes"
area = []; sizes = Counter()
for n in names:
    xml = (soc / n).with_suffix(".xml").read_text(encoding="utf-8", errors="replace")
    b = {k: int(re.search(rf"<{k}>(-?\d+)</{k}>", xml).group(1)) for k in ("xmin", "ymin", "xmax", "ymax")}
    w = re.search(r"<width>(\d+)</width>", xml); h = re.search(r"<height>(\d+)</height>", xml)
    W, H = (int(w.group(1)), int(h.group(1))) if w and h else (128, 128)
    sizes[(W, H)] += 1
    x1, y1, x2, y2 = max(b["xmin"], 0), max(b["ymin"], 0), min(b["xmax"] + 1, W), min(b["ymax"] + 1, H)
    area.append(100 * (x2 - x1) * (y2 - y1) / (W * H))
print("test chips:", len(names), "chip sizes:", dict(sizes))
print("vehicle box share of chip: median %.2f %%, mean %.2f %%" % (statistics.median(area), statistics.mean(area)))
