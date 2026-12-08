"""Read-only check of every number used in story_A_fix.md.

Reads: CropPlacement/outputs/frozen_probe/frozen_probe.csv, tracker/data/*.json,
CropPlacement/outputs/measure/*.json, CropPlacement/outputs/analysis/looks_per_model.csv,
CropPlacement/outputs/ssl/*/history.csv and run_info.json.
Convention (project pages): score = mean of the 3 repeats rounded to 1 decimal; printed change = difference of
the two rounded means; x/3 = repeats (same split) in which the first score is higher.
Run from the repo root:  .venv/Scripts/python.exe "research_notes/Paper case 2026-12-07/scratch/story_A_fix/verify_claims.py"
"""
import csv
import glob
import json
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
BUD = ["1pct", "3pct", "10pct"]
POOLS = {"S": "SARDet-100K", "F": "FAIR-CSAR", "V": "ATRNet-STAR"}
FIND = {1: "random crops (plain DINO)", 2: "brightness rule", 3: "SARMAE", 4: "DINOSAR map"}


def r1(x):
    return round(x + 1e-9, 1)


def mean(v):
    return sum(v) / len(v)


# ---------- frozen probe ----------
frozen = {}  # (test, pool, finder, budget) -> {split: (acc, mpca, val_acc)}
with open(os.path.join(ROOT, "CropPlacement/outputs/frozen_probe/frozen_probe.csv"), newline="") as f:
    rows = list(csv.DictReader(f))
print("frozen rows:", len(rows))
models = sorted(set(r["model"] for r in rows))
print("frozen model ids:", models)


def fkey(model):
    if model == "imagenet":
        return ("-", 0)
    # expected like S1 / F2 / V4 somewhere in the id
    for p in "SFV":
        for k in "1234":
            if model.endswith(p + k) or (p + k) in model.split("_"):
                return (p, int(k))
    raise ValueError(model)


for r in rows:
    p, k = fkey(r["model"])
    frozen.setdefault((r["test"], p, k, r["budget"]), {})[int(r["split"])] = (
        100 * float(r["test_accuracy"]),
        100 * float(r["test_mean_per_class_accuracy"]),
        100 * float(r["val_accuracy"]),
    )


def fro(test, p, k, b, col):
    d = frozen[(test, p, k, b)]
    return [d[s][col] for s in (1, 2, 3)]


# ---------- fine-tuned ----------
def load_tracker(name, prefix, base, field, scale=1.0):
    d = json.load(open(os.path.join(ROOT, f"tracker/data/{name}.json")))
    out = {}
    for m in d["methods"]:
        mid = m["id"]
        if mid == base:
            key = ("-", 0)
        elif mid.startswith(prefix + "_cp_") and mid[-2] in "SFV":
            key = (mid[-2], int(mid[-1]))
        else:
            continue
        for b in BUD:
            vals = []
            for s in (1, 2, 3):
                c = m["cells"].get(f"{b}/{s}")
                vals.append(None if c is None or c.get(field) is None else scale * c[field])
            out[key + (b,)] = vals
        out[key + ("cells",)] = m["cells"]
    return out


ft = {
    "atrnet": load_tracker("classification", "x", "x_cp_base", "acc"),
    "sardet_chips": load_tracker("chips", "c", "c_base", "acc"),
    "fair_chips": load_tracker("fair_chips", "f", "f_base", "acc"),
    "fair_chips_overall": load_tracker("fair_chips", "f", "f_base", "overall"),
    "detection": load_tracker("detection", "d", "d_base", "map", 100.0),
}


def cmp_line(a, b):
    """a, b lists of 3 per-repeat scores; returns text 'A vs B (x/3; d1, d2, d3)'."""
    if a is None or b is None or None in a or None in b:
        return "not run"
    d = [x - y for x, y in zip(a, b)]
    x3 = sum(1 for v in d if v > 0)
    return f"{r1(mean(a)):.1f} vs {r1(mean(b)):.1f} ({x3}/3; " + ", ".join(f"{v:+.2f}" for v in d) + ")"


def block(title, getter, pools, finders, ref_finder=1):
    print("\n## " + title)
    for p in pools:
        for k in finders:
            line = []
            for b in BUD:
                a = getter(p, k, b)
                ref = getter(p, ref_finder, b) if ref_finder else getter("-", 0, b)
                line.append(cmp_line(a, ref))
            print(f"SSL on {POOLS[p]:12s} | {FIND[k]:26s} | " + " | ".join(line))


frozen_test_names = sorted(set(k[0] for k in frozen))
print("frozen tests:", frozen_test_names)
T_ATR = [t for t in frozen_test_names if "atr" in t][0]
T_SAR = [t for t in frozen_test_names if "sardet" in t or t == "chips"][0]
T_FAIR = [t for t in frozen_test_names if "fair" in t][0]

block("FROZEN, ATRNet-STAR test (overall acc), finder vs random crops", lambda p, k, b: fro(T_ATR, p, k, b, 0), "SFV", (2, 3, 4))
block("FROZEN, ATRNet-STAR test, each model vs no SSL", lambda p, k, b: fro(T_ATR, p, k, b, 0), "SFV", (1, 2, 4), ref_finder=0)
print("\n## FROZEN, ATRNet-STAR test, brightness rule vs DINOSAR map")
for p in "SFV":
    print(POOLS[p], " | ".join(cmp_line(fro(T_ATR, p, 2, b, 0), fro(T_ATR, p, 4, b, 0)) for b in BUD))
print("\n## FROZEN, ATRNet-STAR VALIDATION (800 chips), brightness vs random")
for p in "SF":
    print(POOLS[p], " | ".join(cmp_line(fro(T_ATR, p, 2, b, 2), fro(T_ATR, p, 1, b, 2)) for b in BUD))
block("FROZEN, SARDet-100K chip test (mean per-class acc), finder vs random", lambda p, k, b: fro(T_SAR, p, k, b, 1), "SFV", (2, 4))
block("FROZEN, FAIR-CSAR chip test (mean per-class acc), finder vs random", lambda p, k, b: fro(T_FAIR, p, k, b, 1), "SFV", (2, 4))
print("\n## FROZEN no SSL means")
for t, c in ((T_ATR, 0), (T_SAR, 1), (T_FAIR, 1)):
    print(t, [r1(mean(fro(t, "-", 0, b, c))) for b in BUD])

block("FINE-TUNED, ATRNet-STAR test, finder vs random", lambda p, k, b: ft["atrnet"][(p, k, b)], "SFV", (2, 3, 4))
block("FINE-TUNED, ATRNet-STAR test, each model vs no SSL", lambda p, k, b: ft["atrnet"][(p, k, b)], "SFV", (1, 2), ref_finder=0)
block("FINE-TUNED, SARDet-100K chip test, finder vs random", lambda p, k, b: ft["sardet_chips"][(p, k, b)], "SFV", (2, 4))
block("FINE-TUNED, FAIR-CSAR chip test (mean per-class), finder vs random", lambda p, k, b: ft["fair_chips"][(p, k, b)], "SFV", (2, 4))
block("FINE-TUNED, FAIR-CSAR chip test (OVERALL acc), finder vs random", lambda p, k, b: ft["fair_chips_overall"][(p, k, b)], "SF", (2, 4))
block("FINE-TUNED, SARDet-100K detection (mAP x100), finder vs random", lambda p, k, b: ft["detection"].get((p, k, b)), "SF", (2, 3, 4))
block("FINE-TUNED, SARDet-100K detection, random vs no SSL", lambda p, k, b: ft["detection"].get((p, k, b)), "SF", (1,), ref_finder=0)
print("\n## FINE-TUNED no SSL means")
for t in ("atrnet", "sardet_chips", "fair_chips", "detection"):
    print(t, [r1(mean(ft[t][("-", 0, b)])) for b in BUD])

# ---------- gap closed (frozen, ATRNet-STAR test) ----------
print("\n## Share of the frozen gap to SSL on ATRNet-STAR (random crops) closed by placement")
for p in "SF":
    for k in (2, 4):
        out = []
        for b in BUD:
            rnd = mean(fro(T_ATR, p, 1, b, 0)); pl = mean(fro(T_ATR, p, k, b, 0)); ind = mean(fro(T_ATR, "V", 1, b, 0))
            out.append(f"{100 * (pl - rnd) / (ind - rnd):.0f} %")
        print(POOLS[p], FIND[k], out)

# ---------- pooled 6 pairs ----------
print("\n## 6 SSL-model pairs (2 scene pools x 3 repeats), mean over label amounts, brightness minus random")
for name, getter in (("frozen", lambda p, k, b: fro(T_ATR, p, k, b, 0)), ("fine-tuned", lambda p, k, b: ft["atrnet"][(p, k, b)])):
    pm = []
    for p in "SF":
        for s in range(3):
            pm.append(mean([getter(p, 2, b)[s] - getter(p, 1, b)[s] for b in BUD]))
    print(name, "pairs higher:", sum(v > 0 for v in pm), "of 6; mean", f"{mean(pm):+.2f}", ["%+.2f" % v for v in pm])

# ---------- learning curves ----------
print("\n## Fine-tune validation curve, ATRNet-STAR, SSL on SARDet-100K, random vs brightness (mean of 3 repeats, %)")
for b in BUD:
    cur = {}
    for k in (1, 2):
        cells = ft["atrnet"][("S", k, "cells")]
        curves = [cells[f"{b}/{s}"]["val_curve"] for s in (1, 2, 3)]
        cur[k] = [100 * mean([c[e] for c in curves]) for e in range(len(curves[0]))]
    pick = [1, 3, 5, 12, 20, 30]
    print(b, "; ".join(f"ep{e}: {cur[1][e-1]:.1f} vs {cur[2][e-1]:.1f}" for e in pick))
    lead = [cur[2][e] - cur[1][e] for e in range(30)]
    print("   lead ep1-5 %+.1f, ep6-15 %+.1f, ep16-30 %+.1f" % (mean(lead[:5]), mean(lead[5:15]), mean(lead[15:])))

# ---------- crop contents ----------
print("\n## Crop contents (seed 0, epoch 0): share of crops, %")
for fn, pool in (("sardet", "SARDet-100K"), ("fair_tiles", "FAIR-CSAR"), ("atrnet", "ATRNet-STAR")):
    d = json.load(open(os.path.join(ROOT, f"CropPlacement/outputs/measure/{fn}.json")))
    a = d["summary"]["all"]
    print(pool, "pictures", a["pictures"], "without labeled object", a["pictures_without_labeled_object"])
    for cfg, v in a["crops"].items():
        lo, gl = v["local"]["share"], v["global"]["share"]
        print(f"  {cfg:28s} small: plain bg {100*lo['background']:.1f}, centre {100*lo['object_centre']:.1f}, whole {100*lo['object_whole']:.1f}, "
              f"part {100*lo['object_part']:.1f}, bright-no-object {100*lo['bright_no_object']:.1f} | large: plain bg {100*gl['background']:.1f}")
    for finder, sp in a["spots"].items():
        c = sp["pictures_by_spot_count"]; n = sum(c.values())
        print(f"  spots {finder:10s}: no spot {100*c.get('0',0)/n:.1f} %, exactly 1 {100*c.get('1',0)/n:.1f} %, 5 spots {100*c.get('5',0)/n:.1f} %, "
              f"mean {sp['spots']/n:.2f}, on labeled object {100*sp['spots_on_labeled_object']:.1f} %, labeled objects with a spot {100*sp['labeled_objects_with_a_spot']:.1f} %")

# ---------- looks ----------
print("\n## Where frozen models respond (looks_per_model.csv), mean of repeats")
lk = {}
with open(os.path.join(ROOT, "CropPlacement/outputs/analysis/looks_per_model.csv"), newline="") as f:
    for r in csv.DictReader(f):
        lk.setdefault((r["test"], r["pool"], r["finder"]), {})[r["split"]] = (float(r["mass_in_boxes_pct"]), float(r["peak_in_box_pct"]), float(r["box_area_pct"]))
for test in ("atrnet", "sardet"):
    print(test, "ImageNet start:", lk[(test, "-", "0")])
    for p in "SFV":
        for k in ("1", "2", "4"):
            d = lk[(test, p, k)]
            m = [d[s][0] for s in ("1", "2", "3")]; pk = [d[s][1] for s in ("1", "2", "3")]
            ref = lk[(test, p, "1")]
            x3m = sum(d[s][0] > ref[s][0] for s in ("1", "2", "3")); x3p = sum(d[s][1] > ref[s][1] for s in ("1", "2", "3"))
            print(f"  SSL on {POOLS[p]:12s} {FIND[int(k)]:26s} mass in boxes {mean(m):.1f} ({x3m}/3 vs random) peak in box {mean(pk):.1f} ({x3p}/3)")

# ---------- SSL cost and loss ----------
print("\n## SSL runs: GPU hours, peak memory, final loss")
agg = {}
for rd in sorted(glob.glob(os.path.join(ROOT, "CropPlacement/outputs/ssl/*/"))):
    name = os.path.basename(os.path.dirname(rd))
    tag = name.split("_")[1]
    try:
        info = json.load(open(os.path.join(rd, "run_info.json")))
    except Exception as e:
        info = {}
    with open(os.path.join(rd, "history.csv"), newline="") as f:
        h = list(csv.DictReader(f))
    losskey = [c for c in h[-1].keys() if "loss" in c.lower()][0]
    agg.setdefault(tag, []).append((float(h[-1][losskey]), info))
hours_keys = None
for tag, lst in sorted(agg.items()):
    info = lst[0][1]
    if hours_keys is None:
        hours_keys = [k for k in info.keys() if any(w in k.lower() for w in ("hour", "minute", "second", "mem", "gpu", "time"))]
        print("run_info keys of interest:", hours_keys)
    print(tag, "final loss mean %.2f" % mean([l for l, _ in lst]), "n", len(lst), {k: [i.get(k) for _, i in lst] for k in hours_keys if not isinstance(info.get(k), (dict, list))})
