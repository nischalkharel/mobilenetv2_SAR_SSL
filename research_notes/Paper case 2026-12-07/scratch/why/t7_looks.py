"""Per-picture analysis of looks_per_picture.csv joined with box geometry (annotations read only for geometry)."""
import csv, json, re, sys
import numpy as np
from pathlib import Path
REPO = Path("C:/Users/nisch/Documents/SHREC/2026_2027/mobilenetv2_SAR_SSL")
FN = {0: "ImageNet", 1: "random", 2: "brightness", 3: "SARMAE", 4: "DINOSAR"}
rows = list(csv.DictReader(open(REPO / "CropPlacement/outputs/analysis/looks_per_picture.csv", encoding="utf-8")))
D = {}   # (test, pool, finder, split) -> {picture: (mass, peak)}
for r in rows:
    D.setdefault((r["test"], r["pool"], int(r["finder"]), int(r["split"])), {})[r["picture"]] = (float(r["mass_in_boxes"]), float(r["peak_in_box"]))
rng = np.random.default_rng(0)
def boot(x, n=2000):
    x = np.asarray(x); idx = rng.integers(0, len(x), (n, len(x)))
    m = x[idx].mean(1); return np.percentile(m, [2.5, 97.5])
def paired(test, pool, f, pics=None, col=0):
    """mean over the 3 repeats per picture of (finder - random); returns array over pictures"""
    names = sorted(D[(test, pool, 1, 1)]) if pics is None else pics
    a = np.mean([[D[(test, pool, f, s)][n][col] for n in names] for s in (1, 2, 3)], 0)
    b = np.mean([[D[(test, pool, 1, s)][n][col] for n in names] for s in (1, 2, 3)], 0)
    return a, b
print("### A. Per-picture paired comparison, mean of 3 repeats per picture, finder vs random crops (same SSL pool)")
for test in ("atrnet", "sardet", "fair"):
    for pool in "SFV":
        for f in (2, 3, 4):
            a, b = paired(test, pool, f)
            d = a - b; lo, hi = boot(d)
            pa, pb = paired(test, pool, f, col=1)
            print(f" test {test:6s} pool {pool} {FN[f]:10s}: mass in boxes {100*b.mean():5.2f} -> {100*a.mean():5.2f} % (diff {100*d.mean():+.2f}, 95% CI over pictures [{100*lo:+.2f}, {100*hi:+.2f}]); share of pictures higher {100*(d>0).mean():.1f} %; peak in box {100*pb.mean():.1f} -> {100*pa.mean():.1f} %")

# ---------- geometry ----------
print("\n### B. ATRNet-STAR test chips: box geometry of the 1000 pictures")
soc = None
base = Path("C:/Users/nisch/Documents/SHREC/2026_2027/ATRNet-STAR/Ground_Range/Amplitude_8bit")
for d in base.iterdir():
    if (d / "SOC_40classes").exists(): soc = d / "SOC_40classes"
names = sorted(D[("atrnet", "S", 1, 1)])
geo = {}
for n in names:
    xml = (soc / n).with_suffix(".xml").read_text(encoding="utf-8", errors="replace")
    b = {k: int(re.search(rf"<{k}>(-?\d+)</{k}>", xml).group(1)) for k in ("xmin", "ymin", "xmax", "ymax")}
    x1, y1, x2, y2 = max(b["xmin"], 0), max(b["ymin"], 0), min(b["xmax"] + 1, 128), min(b["ymax"] + 1, 128)
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    geo[n] = dict(area=(x2 - x1) * (y2 - y1) / 128 ** 2, off=float(np.hypot(cx - 64, cy - 64)), covers_center=(x1 <= 64 <= x2 and y1 <= 64 <= y2))
area = np.array([geo[n]["area"] for n in names]); off = np.array([geo[n]["off"] for n in names]); cc = np.array([geo[n]["covers_center"] for n in names])
print(f" box area share: mean {100*area.mean():.2f} %, 5/50/95 pct {np.percentile(100*area,[5,50,95]).round(1)}; center offset px (of 128): 5/50/95 pct {np.percentile(off,[5,50,95]).round(1)}, max {off.max():.1f}; box covers the chip center in {100*cc.mean():.1f} % of pictures")
print(" -> by box size tercile and by offset tercile: mass in boxes random -> brightness (pool S and F), and enrichment = mass / box area")
for pool in "SFV":
    a, b = paired("atrnet", pool, 2)
    for label, key in (("box area", area), ("center offset", off)):
        q = np.quantile(key, [1/3, 2/3])
        g = np.digitize(key, q)
        for gi, gname in enumerate(("low", "mid", "high")):
            m = g == gi
            pa, pb = paired("atrnet", pool, 2, col=1)
            print(f"   pool {pool} {label:13s} {gname:4s} (n={m.sum()}, mean {key[m].mean():.3f}): mass {100*b[m].mean():5.2f} -> {100*a[m].mean():5.2f} %; enrichment {b[m].mean()/area[m].mean():.2f} -> {a[m].mean()/area[m].mean():.2f}; peak in box {100*pb[m].mean():.1f} -> {100*pa[m].mean():.1f} %")

print("\n### C. SARDet-100K test scenes: do boxes away from the picture center also gain? (center-prior test)")
ann = json.load(open("C:/Users/nisch/Documents/SHREC/2026_2027/SARDet-work/Dataset_SARDet/SARDet_100K/test.json", encoding="utf-8"))
img = {i["file_name"]: i for i in ann["images"]}
byimg = {}
for a_ in ann["annotations"]:
    byimg.setdefault(a_["image_id"], []).append(a_["bbox"])
names = sorted(D[("sardet", "S", 1, 1)])
miss = [n for n in names if n not in img]
print(" pictures:", len(names), "not found in test.json:", len(miss), miss[:3])
names = [n for n in names if n in img]
cen = []  # share of box-mask area that lies in the central window (middle 50 % of width and height)
boxshare = []
for n in names:
    i = img[n]; W, H = i["width"], i["height"]
    m = np.zeros((H, W), bool)
    for x, y, w, h in byimg.get(i["id"], []):
        m[int(np.floor(y)):int(np.ceil(y + h)), int(np.floor(x)):int(np.ceil(x + w))] = True
    c = m[H // 4: H - H // 4, W // 4: W - W // 4].sum()
    cen.append(c / max(m.sum(), 1)); boxshare.append(m.mean())
cen = np.array(cen); boxshare = np.array(boxshare)
print(f" share of box area inside the central window: mean {cen.mean():.3f} (a uniform layout gives about 0.25); pictures with NO box pixel in the central window: {(cen==0).sum()}, all box pixels central: {(cen==1).sum()}")
for pool in "SFV":
    for f in (2, 4):
        a, b = paired("sardet", pool, f, pics=names)
        pa, pb = paired("sardet", pool, f, pics=names, col=1)
        for gname, m in (("no box in center window", cen == 0), ("partly central", (cen > 0) & (cen < 1)), ("all boxes in center window", cen == 1)):
            d = (a - b)[m]; lo, hi = boot(d)
            print(f"   pool {pool} {FN[f]:10s} {gname:26s} n={m.sum():4d}: mass in boxes {100*b[m].mean():5.2f} -> {100*a[m].mean():5.2f} % (diff CI [{100*lo:+.2f}, {100*hi:+.2f}]); peak in box {100*pb[m].mean():.1f} -> {100*pa[m].mean():.1f} %")
