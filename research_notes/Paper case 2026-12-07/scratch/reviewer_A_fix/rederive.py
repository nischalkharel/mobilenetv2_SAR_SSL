# Reviewer A: independent re-derivation from raw files. Read-only.
import csv, json, glob, os, re, sys, itertools
import numpy as np
ROOT = "C:/Users/nisch/Documents/SHREC/2026_2027/mobilenetv2_SAR_SSL"
B = ["1pct", "3pct", "10pct"]

def r1(x): return f"{x:.1f}"

# ---------- A. frozen probe ----------
fp = {}
rows = list(csv.DictReader(open(f"{ROOT}/CropPlacement/outputs/frozen_probe/frozen_probe.csv")))
for r in rows:
    fp[(r["test"], r["model"], r["budget"], int(r["split"]))] = r
def F(test, model, b, col=None):
    if col is None:
        col = "test_accuracy" if test == "atrnet" else "test_mean_per_class_accuracy"
    return np.array([100 * float(fp[(test, model, b, s)][col]) for s in (1, 2, 3)])
def cmp(a, b):
    d = a - b
    return f"{a.mean():.1f} vs {b.mean():.1f} ({int((d>0).sum())}/3; " + ", ".join(f"{x:+.2f}" for x in d) + ")"
print("=== A. FROZEN PROBE (raw csv) ===")
for pool in "SFV":
    for k, name in [(2, "brightness"), (3, "SARMAE"), (4, "DINOSAR")]:
        print(f"atrnet frozen, SSL pool {pool}, {name} vs random:", " | ".join(cmp(F("atrnet", f"cp_{pool}{k}", b), F("atrnet", f"cp_{pool}1", b)) for b in B))
    print(f"atrnet frozen, pool {pool}, brightness vs DINOSAR:", " | ".join(cmp(F("atrnet", f"cp_{pool}2", b), F("atrnet", f"cp_{pool}4", b)) for b in B))
    print(f"atrnet frozen, pool {pool}, random vs imagenet:", " | ".join(cmp(F("atrnet", f"cp_{pool}1", b), F("atrnet", "imagenet", b)) for b in B))
print("validation (atrnet), brightness vs random:")
for pool in "SF":
    print(pool, " | ".join(cmp(F("atrnet", f"cp_{pool}2", b, "val_accuracy"), F("atrnet", f"cp_{pool}1", b, "val_accuracy")) for b in B))
print("atrnet mean per-class, brightness vs random:")
for pool in "SF":
    print(pool, " | ".join(cmp(F("atrnet", f"cp_{pool}2", b, "test_mean_per_class_accuracy"), F("atrnet", f"cp_{pool}1", b, "test_mean_per_class_accuracy")) for b in B))
# gap closed
for pool in "SF":
    out = []
    for b in B:
        rnd, br, ind = F("atrnet", f"cp_{pool}1", b).mean(), F("atrnet", f"cp_{pool}2", b).mean(), F("atrnet", "cp_V1", b).mean()
        out.append(f"{100*(br-rnd)/(ind-rnd):.0f}%")
    print("gap closed", pool, out)
# 6-pair means
for pool in "SF":
    d = np.mean([F("atrnet", f"cp_{pool}2", b) - F("atrnet", f"cp_{pool}1", b) for b in B], axis=0)
    print("frozen per-SSL-pair mean diff over budgets", pool, np.round(d, 2))
allp = np.concatenate([np.mean([F("atrnet", f"cp_{pool}2", b) - F("atrnet", f"cp_{pool}1", b) for b in B], axis=0) for pool in "SF"])
print("mean of 6:", allp.mean().round(2))
# chip tests
print("--- chip tests frozen, brightness vs random ---")
tally = {"up3": 0, "down3": 0, "n": 0}; alld = []
for test in ("sardet_chips", "fair_chips"):
    for pool in "SFV":
        line = []
        for b in B:
            a, c = F(test, f"cp_{pool}2", b), F(test, f"cp_{pool}1", b)
            d = a - c; alld += list(d)
            tally["n"] += 1; tally["up3"] += int((d > 0).sum() == 3); tally["down3"] += int((d > 0).sum() == 0)
            line.append(cmp(a, c))
        print(test, pool, " | ".join(line))
alld = np.array(alld)
print("tally brightness chip frozen:", tally, "; all 54 paired diffs: mean %.2f, negative %d of %d" % (alld.mean(), (alld < 0).sum(), len(alld)))
# all finders tally
t3 = {"up3": 0, "down3": 0, "n": 0}; d3 = []
for test in ("sardet_chips", "fair_chips"):
    for pool in "SFV":
        for k in (2, 3, 4):
            for b in B:
                d = F(test, f"cp_{pool}{k}", b) - F(test, f"cp_{pool}1", b); d3 += list(d)
                t3["n"] += 1; t3["up3"] += int((d > 0).sum() == 3); t3["down3"] += int((d > 0).sum() == 0)
d3 = np.array(d3)
print("tally all finders chip frozen:", t3, "; mean %.2f, negative %d of %d" % (d3.mean(), (d3 < 0).sum(), len(d3)))
# chosen L2
from collections import Counter
for m in ("cp_S1", "cp_S2", "cp_F1", "cp_F2"):
    print("chosen_l2 atrnet", m, Counter((r["budget"], r["chosen_l2"]) for r in rows if r["test"] == "atrnet" and r["model"] == m))

# ---------- B. raw ATRNet fine-tunes ----------
print("\n=== B. FINE-TUNED ATRNet (raw run folders) ===")
ft = {}; curves = {}
for d in glob.glob(f"{ROOT}/SARDet_to_ATR/outputs/finetune/*"):
    name = os.path.basename(d)
    m = re.search(r"_(X[AFIN])_(cp_[SFV]\d|imagenet)_", name)
    if not m or (m.group(1) == "XN" and not name.startswith("202612")): continue
    if not name.startswith("202612"): continue
    try:
        cfg = json.load(open(d + "/config.json")); met = json.load(open(d + "/eval_test/metrics.json")); ri = json.load(open(d + "/run_info.json"))
    except Exception as e:
        print("skip", name, e); continue
    if ri.get("status") != "completed": print("not completed", name); continue
    tc = cfg["data"]["train_csv"]
    bud = "1pct" if "1pct" in tc else ("10pct" if "10pct" in tc else "3pct")
    sm = re.search(r"split(\d)", name); split = int(sm.group(1)) if sm else 1
    key = (m.group(2), bud, split)
    if key in ft: print("DUP", key, name)
    ft[key] = 100 * met["overall_accuracy"]
    h = list(csv.DictReader(open(d + "/history.csv")))
    curves[key] = np.array([100 * float(x["val_acc"]) for x in h])
print("runs read:", len(ft))
def T(model, b): return np.array([ft[(model, b, s)] for s in (1, 2, 3)])
for pool in "SFV":
    for k, name in [(2, "brightness"), (3, "SARMAE"), (4, "DINOSAR")]:
        print(f"atrnet fine-tuned, pool {pool}, {name} vs random:", " | ".join(cmp(T(f"cp_{pool}{k}", b), T(f"cp_{pool}1", b)) for b in B))
    print(f"atrnet fine-tuned, pool {pool}, random vs imagenet:", " | ".join(cmp(T(f"cp_{pool}1", b), T("imagenet", b)) for b in B))
for pool in "SF":
    d = np.mean([T(f"cp_{pool}2", b) - T(f"cp_{pool}1", b) for b in B], axis=0)
    print("fine-tuned per-SSL-pair mean diff over budgets", pool, np.round(d, 2))
d10 = np.concatenate([T(f"cp_{p}2", "10pct") - T(f"cp_{p}1", "10pct") for p in "SFV"])
print("fine-tuned 10%% brightness-random, 9 diffs: %s mean %.2f, negative %d/9" % (np.round(d10, 2), d10.mean(), (d10 < 0).sum()))
d10all = np.concatenate([T(f"cp_{p}{k}", "10pct") - T(f"cp_{p}1", "10pct") for p in "SFV" for k in (2, 3, 4)])
print("fine-tuned 10%% all finders - random, 27 diffs: mean %.2f, negative %d/27" % (d10all.mean(), (d10all < 0).sum()))
# brightness scene vs in-domain random
for b in B:
    print(b, "brightness from SARDet %.1f, from FAIR %.1f, random in-domain (SSL on ATRNet) %.1f, no SSL %.1f" % (T("cp_S2", b).mean(), T("cp_F2", b).mean(), T("cp_V1", b).mean(), T("imagenet", b).mean()))
# curves
print("--- val curves, SSL on SARDet, brightness vs random ---")
for b in B:
    a = np.mean([curves[("cp_S2", b, s)] for s in (1, 2, 3)], axis=0); c = np.mean([curves[("cp_S1", b, s)] for s in (1, 2, 3)], axis=0)
    print(b, "ep1 %.1f vs %.1f; ep12 %.1f vs %.1f; ep30 %.1f vs %.1f; lead 1-5 %+.1f, 6-15 %+.1f, 16-30 %+.1f" % (a[0], c[0], a[11], c[11], a[29], c[29], (a - c)[:5].mean(), (a - c)[5:15].mean(), (a - c)[15:].mean()))
for b in B:
    a = np.mean([curves[("cp_F2", b, s)] for s in (1, 2, 3)], axis=0); c = np.mean([curves[("cp_F1", b, s)] for s in (1, 2, 3)], axis=0)
    print("FAIR", b, "ep1 %.1f vs %.1f; ep30 %.1f vs %.1f; lead 1-5 %+.1f, 6-15 %+.1f, 16-30 %+.1f" % (a[0], c[0], a[29], c[29], (a - c)[:5].mean(), (a - c)[5:15].mean(), (a - c)[15:].mean()))

# ---------- C. detection raw ----------
print("\n=== C. DETECTION (raw run folders) ===")
det = {}
for d in glob.glob(f"{ROOT}/CropPlacement/outputs/finetune/*"):
    name = os.path.basename(d)
    m = re.match(r"\d+-\d+_([SF]\d)_\w+?_mobilenetv2_(\d+pct)_split(\d)_seed0", name)
    if not m: print("?", name); continue
    try: met = json.load(open(d + "/eval_best_test/metrics.json"))
    except Exception as e: print("skip", name); continue
    det[(m.group(1), m.group(2), int(m.group(3)))] = 100 * met["map"]
print("det runs:", len(det))
def D(model, b): return np.array([det[(model, b, s)] for s in (1, 2, 3)])
for pool in "SF":
    print("detection, pool", pool, "brightness vs random:", " | ".join(cmp(D(f"{pool}2", b), D(f"{pool}1", b)) for b in B))

# ---------- H. chip tests raw fine-tuned ----------
print("\n=== H. CHIP TESTS fine-tuned (raw) ===")
for folder, tag, label in [("SARDet_chips", "S1", "sardet chips"), ("FAIR_chips", "F1", "fair chips")]:
    ch = {}; ov = {}
    for d in glob.glob(f"{ROOT}/{folder}/outputs/finetune/*_{tag}_cp_*"):
        name = os.path.basename(d)
        m = re.search(rf"_{tag}_(cp_[SFV]\d)_mobilenetv2_(\d+pct)_split(\d)_seed0", name)
        if not m: print("?", name); continue
        try: met = json.load(open(d + "/eval_test_clean/metrics.json"))
        except Exception: print("skip", name); continue
        key = (m.group(1), m.group(2), int(m.group(3)))
        if key in ch: print("DUP", key)
        ch[key] = 100 * met["mean_per_class_accuracy"]; ov[key] = 100 * met["overall_accuracy"]
    print(label, "runs", len(ch))
    def C(model, b, dd=ch): return np.array([dd[(model, b, s)] for s in (1, 2, 3)])
    al = []
    for pool in "SFV":
        print(label, "pool", pool, "brightness vs random (mean per-class):", " | ".join(cmp(C(f"cp_{pool}2", b), C(f"cp_{pool}1", b)) for b in B))
        al += [C(f"cp_{pool}2", b) - C(f"cp_{pool}1", b) for b in B]
    al = np.concatenate(al); print("   27 diffs mean %.2f, negative %d/27" % (al.mean(), (al < 0).sum()))
    print(label, "pool S overall acc:", " | ".join(cmp(C("cp_S2", b, ov), C("cp_S1", b, ov)) for b in B))
