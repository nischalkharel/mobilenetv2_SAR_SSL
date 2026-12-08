import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from core import *
import csv, glob
# ---- SSL final DINO loss
loss = {}
for d in sorted(glob.glob(str(ROOT / "CropPlacement/outputs/ssl/*"))):
    nm = Path(d).name; row = nm.split("_")[1]; sp = int(re.search(r"split(\d)", nm).group(1))
    h = list(csv.DictReader(open(Path(d) / "history.csv")))
    loss.setdefault("_ep", {})[nm] = h[-1]["epoch"]
    loss.setdefault(row, {})[sp] = float(h[-1]["loss"])
ep = loss.pop("_ep"); print("SSL runs:", sum(len(v) for v in loss.values()), "last epochs:", sorted(set((k.split("_")[1][0], v) for k, v in ep.items())))
for r in sorted(loss): print(r, "final loss mean %.3f" % mean(list(loss[r].values())), {k: round(v, 3) for k, v in sorted(loss[r].items())})
lower = sum(loss[P + f][s] < loss[P + "1"][s] for P in "SFV" for f in "234" for s in (1, 2, 3))
print("placed final loss lower than random of same repeat:", lower, "of 27")
# ---- fine-tune validation curves, ATRNet, from raw history.csv
d = rj(ROOT / "tracker/data/classification.json")
M = {m["id"]: m for m in d["methods"]}
def curve(mid, b):
    cs = []
    for s in SPL:
        run = ROOT / M[mid]["cells"][f"{b}/{s}"]["run"]
        h = list(csv.DictReader(open(run / "history.csv")))
        cs.append([100 * float(r["val_acc"]) for r in h])
    return cs
for P in "SFV":
    for b in BUD:
        a, c = curve(f"x_cp_{P}2", b), curve(f"x_cp_{P}1", b)
        ep = lambda cs, e: mean([x[e - 1] for x in cs])
        line = f"{P} {b} brightness vs random val acc: " + "; ".join(f"ep{e} {ep(a,e):.2f} vs {ep(c,e):.2f}" for e in (1, 3, 5, 12, 20, 30))
        lead = lambda lo, hi: mean([ep(a, e) - ep(c, e) for e in range(lo, hi + 1)])
        print(line, f"| lead 1-5 {lead(1,5):+.1f}, 6-15 {lead(6,15):+.1f}, 16-30 {lead(16,30):+.1f}", "epochs", [len(x) for x in a])
# val/train sizes from run manifests
for b in BUD:
    for s in SPL:
        run = ROOT / M["x_cp_S1"]["cells"][f"{b}/{s}"]["run"]
        mf = rj(run / "manifests.json")
        print("ATRNet", b, "split", s, "train", mf["train"]["num_images"], "val", mf["val"]["num_images"], end=" | ")
    print()
# ---- looks
rows = list(csv.DictReader(open(ROOT / "CropPlacement/outputs/analysis/looks_per_model.csv")))
print(rows[0].keys())
for t in ("atrnet", "sardet", "fair"):
    for P in "SFV":
        g = lambda f, col: [float(r[col]) for r in sorted(rows, key=lambda r: r["split"]) if r["test"] == t and r["pool"] == P and r["finder"] == str(f)]
        for f in (2, 3, 4):
            pk, pk1 = g(f, "peak_in_box_pct"), g(1, "peak_in_box_pct"); ms, ms1 = g(f, "mass_in_boxes_pct"), g(1, "mass_in_boxes_pct")
            print(f"{t} {P}{f} peak in box {mean(pk):.1f} vs {mean(pk1):.1f} ({wins(pk,pk1)}/3) | mass in boxes {mean(ms):.2f} vs {mean(ms1):.2f} ({wins(ms,ms1)}/3)")
tot = {2: 0, 3: 0, 4: 0}
for t in ("atrnet", "sardet", "fair"):
    for P in "SFV":
        for f in (2, 3, 4):
            for s in "123":
                a = [float(r["mass_in_boxes_pct"]) for r in rows if r["test"] == t and r["pool"] == P and r["finder"] == str(f) and r["split"] == s]
                b = [float(r["mass_in_boxes_pct"]) for r in rows if r["test"] == t and r["pool"] == P and r["finder"] == "1" and r["split"] == s]
                tot[f] += a[0] > b[0]
print("mass in boxes higher than random partner (of 27 each):", tot)
