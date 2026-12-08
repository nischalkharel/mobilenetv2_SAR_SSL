"""Crop-content, spot, looks, situations, SSL-run, fine-tune-time, curve and probe numbers from the raw files."""
import csv, glob, json, math, os, re, statistics
import aud
from aud import r1, mean, ROOT, J

S, extra, FR = aud.load_raw()
BUDS = (1, 3, 10)
pc = lambda x: f"{100 * x:.1f}%"

print("==== MEASURE files (CropPlacement/outputs/measure/*.json)")
ME = {p: J(f"{ROOT}/CropPlacement/outputs/measure/{f}.json") for p, f in (("S", "sardet"), ("F", "fair_tiles"), ("V", "atrnet"))}
bg = {}
for p, d in ME.items():
    a = d["summary"]["all"]
    print(f"-- pool {p}: pictures {a['pictures']}, without labeled object {a['pictures_without_labeled_object']}, seed {d['meta']['seed']}, epoch {d['meta']['epoch']}, bright_cluster_px {d['meta']['bright_cluster_px']}")
    for row, c in a["crops"].items():
        k = re.match(r"[SFV](\d)", row).group(1)
        lo, gl = c["local"]["share"], c["global"]["share"]
        bg[(p, k)] = dict(bg=100 * lo["background"], centre=100 * lo["object_centre"], whole=100 * lo["object_whole"], part=100 * lo["object_part"], bright=100 * lo["bright_no_object"], gbg=100 * gl["background"])
        print(f"   {row}: small crops background {pc(lo['background'])}, object centre {pc(lo['object_centre'])}, whole off-centre {pc(lo['object_whole'])}, part {pc(lo['object_part'])}, bright no object {pc(lo['bright_no_object'])}; large crops background {pc(gl['background'])}; n small crops {c['local']['crops']}")
        if "sensitivity" in c["local"]:
            print("      sensitivity small-crop background:", {px: pc(v["background"]) for px, v in c["local"]["sensitivity"].items()})
    for f, sp in a["spots"].items():
        n = a["pictures"]; cnt = sp["pictures_by_spot_count"]
        print(f"   spots {f}: 0 spots {pc(cnt['0'] / n)} ({cnt['0']}), 5 spots {pc(cnt['5'] / n)}, with >=1 spot {pc(1 - cnt['0'] / n)}, spots on labeled object {pc(sp['spots_on_labeled_object'])}, labeled objects with a spot {pc(sp['labeled_objects_with_a_spot'])}")
print("ratios A:D1: 40.7/12.3 = %.2f ; 34.7/12.3 = %.2f" % (bg[("S", "1")]["bg"] / bg[("V", "1")]["bg"], bg[("F", "1")]["bg"] / bg[("V", "1")]["bg"]))
print("ATR points removed (random - brightness): %.1f" % (bg[("V", "1")]["bg"] - bg[("V", "2")]["bg"]))

print("\n==== rank correlation: crop change vs frozen gain on ATR test, 9 variants (A:M3, B:W2, C:M4)")
def rank(a):
    o = sorted(range(len(a)), key=lambda i: a[i]); r = [0] * len(a); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and abs(a[o[j + 1]] - a[o[i]]) < 1e-12: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2 + 1
        i = j + 1
    return r
def pear(x, y):
    mx, my = mean(x), mean(y)
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))
def spear(x, y): return pear(rank(x), rank(y))
V9 = [(p, k) for p in "SFV" for k in "234"]
drop = [bg[(p, "1")]["bg"] - bg[(p, k)]["bg"] for p, k in V9]
obj_cw = [(bg[(p, k)]["centre"] + bg[(p, k)]["whole"]) - (bg[(p, "1")]["centre"] + bg[(p, "1")]["whole"]) for p, k in V9]
obj_c = [bg[(p, k)]["centre"] - bg[(p, "1")]["centre"] for p, k in V9]
obj_any = [(bg[(p, k)]["centre"] + bg[(p, k)]["whole"] + bg[(p, k)]["part"]) - (bg[(p, "1")]["centre"] + bg[(p, "1")]["whole"] + bg[(p, "1")]["part"]) for p, k in V9]
print("drop in plain-background (points):", {p + k: round(x, 1) for (p, k), x in zip(V9, drop)})
for b in BUDS:
    gain = [mean(S[("atr", "fr", p + k, b)]) - mean(S[("atr", "fr", p + "1", b)]) for p, k in V9]
    sc = [i for i, (p, k) in enumerate(V9) if p in "SF"]
    print(f" {b}% labels: gains {[round(g, 2) for g in gain]}")
    print(f"   Spearman drop-vs-gain 9 variants {spear(drop, gain):+.3f}; 6 scene variants {spear([drop[i] for i in sc], [gain[i] for i in sc]):+.3f}; "
          f"rise centre+whole {spear(obj_cw, gain):+.3f}; rise centre only {spear(obj_c, gain):+.3f}; rise centre+whole+part {spear(obj_any, gain):+.3f}")
    # C:M5 gain per point removed for brightness + DINOSAR on the two scene pools
    per = {p + k: round(gain[V9.index((p, k))] / drop[V9.index((p, k))], 3) for p in "SF" for k in "24"}
    print("   gain per point removed (brightness, DINOSAR; scene pools):", per)
    for b2 in ():
        pass
gmean = [mean([mean(S[("atr", "fr", p + k, b)]) - mean(S[("atr", "fr", p + "1", b)]) for b in BUDS]) for p, k in V9]
print(" gain averaged over label amounts:", [round(g, 2) for g in gmean], "Spearman drop", f"{spear(drop, gmean):+.3f}", "centre+whole", f"{spear(obj_cw, gmean):+.3f}")

print("\n==== LOOKS (CropPlacement/outputs/analysis/looks_per_model.csv)")
LK = list(csv.DictReader(open(f"{ROOT}/CropPlacement/outputs/analysis/looks_per_model.csv", encoding="utf-8")))
def lk(test, pool, finder, col):
    rows = sorted([r for r in LK if r["test"] == test and r["pool"] == pool and r["finder"] == str(finder)], key=lambda r: int(r["split"]))
    return [float(r[col]) for r in rows]
for r in LK:
    if r["pool"] == "-":
        print(" ImageNet", r["test"], "mass", r["mass_in_boxes_pct"], "box area", r["box_area_pct"], "peak", r["peak_in_box_pct"], "pictures", r["pictures"], "probe pictures", r["probe_pictures"])
for test in ("atrnet", "sardet", "fair"):
    for pool in "SFV":
        for col in ("mass_in_boxes_pct", "peak_in_box_pct", "object_vs_empty_pct"):
            if test == "atrnet" and col == "object_vs_empty_pct": continue
            B = lk(test, pool, 1, col)
            row = []
            for f in (2, 3, 4):
                A = lk(test, pool, f, col)
                row.append(f"f{f} {r1(mean(A)):.1f} vs {r1(mean(B)):.1f} ({sum(1 for x, y in zip(A, B) if x > y)}/3)")
            print(f" {test} SSL on {pool} {col}: " + " ; ".join(row))
cnt = {2: 0, 3: 0, 4: 0}
for test in ("atrnet", "sardet", "fair"):
    for pool in "SFV":
        B = lk(test, pool, 1, "mass_in_boxes_pct")
        for f in (2, 3, 4):
            A = lk(test, pool, f, "mass_in_boxes_pct"); cnt[f] += sum(1 for x, y in zip(A, B) if x > y)
print(" C:M2 mass in boxes higher than random-crop partner, of 27 pairs:", cnt)

print("\n==== SITUATIONS (CropPlacement/outputs/analysis/situations.json)")
SI = J(f"{ROOT}/CropPlacement/outputs/analysis/situations.json")
A = SI["tests"]["ATRNet-STAR"]["situations"]
def sit(node, pool, finder, b):
    return [node[pool][str(finder)][f"{b}pct"][str(s)] for s in (1, 2, 3)]
for pool in "SFV":
    n = n3 = n0 = 0; not3 = []
    for grp, items in A.items():
        if grp in ("All test pictures", "Vehicle type"): continue
        for name, node in items.items():
            a, b_ = sit(node, pool, 2, 1), sit(node, pool, 1, 1)
            up = sum(1 for x, y in zip(a, b_) if x > y); n += 1; n3 += up == 3; n0 += up == 0
            if up != 3: not3.append(f"{grp}/{name} {up}/3")
    print(f" ATR ft 1% brightness vs random, SSL on {pool}: 3/3 in {n3} of {n} condition groups, 0/3 in {n0}; not 3/3: {not3}")
print(" groups counted:", {g: len(v) for g, v in A.items()})
vs = A["Vehicle size (share of the chip)"]
for name, node in vs.items():
    a, b_ = sit(node, "S", 2, 1), sit(node, "S", 1, 1)
    print(f" C:M14 {name}: {r1(mean(a)):.1f} vs {r1(mean(b_)):.1f} ({sum(1 for x, y in zip(a, b_) if x > y)}/3)")
P5 = SI["tests"]["SARDet-100K"]["situations"]["Crop waste of the source (note 3, P5)"]
for name, node in P5.items():
    a, b_ = sit(node, "S", 2, 1), sit(node, "S", 1, 1)
    print(f" P5 {name}: {r1(mean(a)):.1f} vs {r1(mean(b_)):.1f} ({sum(1 for x, y in zip(a, b_) if x > y)}/3) per repeat {[round(x - y, 2) for x, y in zip(a, b_)]} mean gain {mean(a) - mean(b_):+.2f}; pictures {SI['tests']['SARDet-100K']['pictures']['Crop waste of the source (note 3, P5)'][name]}")

print("\n==== SSL runs (CropPlacement/outputs/ssl/*/run_info.json, history.csv)")
runs = sorted(glob.glob(f"{ROOT}/CropPlacement/outputs/ssl/*"))
info = {}
for d in runs:
    n = os.path.basename(d); m = re.search(r"_([SFV])([1-4])_.*_split(\d)_seed(\d)$", n)
    ri = J(f"{d}/run_info.json"); h = list(csv.DictReader(open(f"{d}/history.csv")))
    info[(m.group(1), m.group(2), int(m.group(3)))] = dict(status=ri["status"], steps=ri["cost"]["optimizer_steps"], epochs=ri["cost"]["epochs_done"], gpu_h=ri["cost"]["gpu_hours"], train_min=ri["cost"]["train_minutes"],
        wall=ri["wall_minutes"], peak=ri["peak_gpu_memory_gb"], loss=float(h[-1]["loss"]), nep=len(h), gpu=ri["environment"]["gpu"], seed=int(m.group(4)),
        bs=ri["config"]["common"]["batch_size"], head=json.dumps(ri["config"].get("dino", {}))[:400], views=json.dumps(ri.get("view_plan", {}))[:300])
print(" runs:", len(info), "completed:", sum(1 for v in info.values() if v["status"] == "completed"))
for p in "SFV":
    st = sorted({v["steps"] for (pp, k, s), v in info.items() if pp == p}); ep = sorted({v["epochs"] for (pp, k, s), v in info.items() if pp == p})
    print(f" pool {p}: steps {st}, epochs {ep}")
w = [v["wall"] for v in info.values()]; g = [v["gpu_h"] for v in info.values()]; t = [v["train_min"] for v in info.values()]
print(f" wall minutes {min(w):.2f} to {max(w):.2f} ({min(w) / 60:.2f} to {max(w) / 60:.2f} h); cost.gpu_hours {min(g):.3f} to {max(g):.3f}, sum {sum(g):.1f}; cost.train_minutes {min(t):.1f} to {max(t):.1f}; sum wall hours {sum(w) / 60:.1f}")
print(" peak GPU GB:", sorted({v["peak"] for v in info.values()}), "gpu types:", sorted({v["gpu"] for v in info.values()}), "batch:", sorted({v["bs"] for v in info.values()}), "seeds by split:", sorted({(s, v['seed']) for (p, k, s), v in info.items()}))
print(" dino config (one run):", info[("S", "1", 1)]["head"]); print(" view plan:", info[("S", "1", 1)]["views"])
lower = 0; tot = 0
for p in "SFV":
    for k in "1234":
        L = [info[(p, k, s)]["loss"] for s in (1, 2, 3)]
        print(f"  final loss {p}{k}: mean {mean(L):.3f} {[round(x, 3) for x in L]}")
    for k in "234":
        for s in (1, 2, 3):
            tot += 1; lower += info[(p, k, s)]["loss"] < info[(p, "1", s)]["loss"]
print(" placed runs with lower final loss than the same-repeat random-crop run:", lower, "of", tot)

print("\n==== fine-tune minutes (run_info.json train_minutes of the raw runs of the 36 SSL models)")
for test in ("atr", "sd", "fair", "det"):
    row = []
    for b in BUDS:
        v = [extra[(k, s)]["minutes"] for (k, s) in extra if k[0] == test and k[1] == "ft" and k[2] != "base" and k[3] == b and extra[(k, s)].get("minutes") is not None]
        row.append(f"{mean(v):.2f} (n={len(v)}, median {statistics.median(v):.2f})")
    print(" ", test, " / ".join(row))
T = J(f"{ROOT}/tracker/data/classification.json")
tm = {}
for m in T["methods"]:
    if re.fullmatch(r"x_cp_[SFV][1-4]", m["id"]) or m["id"] == "x_cp_base":
        for k, c in m["cells"].items():
            tm.setdefault((k.split("/")[0], m["id"] == "x_cp_base"), []).append(c["train_minutes"])
print("  tracker train_minutes ATR, SSL models:", {k[0]: round(mean(v), 2) for k, v in tm.items() if not k[1]}, "incl. base:", {b: round(mean(tm[(b, False)] + tm[(b, True)]), 2) for b in ("1pct", "3pct", "10pct")})
ps = sorted({(k[0], e.get("params")) for (k, s), e in extra.items() if k[1] == "ft" and e.get("params")})
print("  ATR classifier parameters:", ps)
d = glob.glob(f"{ROOT}/CropPlacement/outputs/finetune/*S1_dino_sardet_mobilenetv2_10pct_split1_seed0")[0]
ri = J(f"{d}/run_info.json")
print("  detection run_info parameter fields:", {k: v for k, v in ri.items() if "param" in k.lower()}, {k: v for k, v in ri.get("model", {}).items() if "param" in k.lower()} if isinstance(ri.get("model"), dict) else "")

print("\n==== validation curves during fine-tuning (raw history.csv, val_acc), ATR")
def curve(method, b):
    out = []
    for s in (1, 2, 3):
        h = list(csv.DictReader(open(extra[(("atr", "ft", method, b), s)]["run"] + "/history.csv")))
        out.append([100 * float(r["val_acc"]) for r in h])
    return [mean([out[s][e] for s in range(3)]) for e in range(len(out[0]))]
for p in "SF":
    for b in BUDS:
        a, r = curve(p + "2", b), curve(p + "1", b); lead = [x - y for x, y in zip(a, r)]
        print(f" SSL on {p}, {b}%: epoch1 {a[0]:.1f} vs {r[0]:.1f} (lead {a[0] - r[0]:.1f}); epoch12 {a[11]:.1f} vs {r[11]:.1f}; epoch30 {a[29]:.1f} vs {r[29]:.1f}; mean lead e1-5 {mean(lead[:5]):+.2f}, e6-15 {mean(lead[5:15]):+.2f}, e16-30 {mean(lead[15:]):+.2f}; epochs {len(a)}")

print("\n==== source-dataset probe (CropPlacement/outputs/probes/*/probe_results.json), C:M12")
for p in "SF":
    A = []; B = []
    for s in (1, 2, 3):
        for k, L in (("2", A), ("1", B)):
            d = glob.glob(f"{ROOT}/CropPlacement/outputs/probes/{p}{k}_*_split{s}")[0]
            pr = J(f"{d}/probe_results.json"); L.append(100 * pr["source_probe_acc"]); nimg = pr["n_images"]
    print(f" SSL on {p}: brightness {r1(mean(A)):.1f} vs random {r1(mean(B)):.1f} ({sum(1 for x, y in zip(A, B) if x > y)}/3) {[round(x, 2) for x in A]} {[round(x, 2) for x in B]} n_images {nimg}")
print(" probe folders:", len(glob.glob(f"{ROOT}/CropPlacement/outputs/probes/*")))

print("\n==== chip_rule fields")
for f in ("chips", "fair_chips"):
    print(" ", f, J(f"{ROOT}/tracker/data/{f}.json")["chip_rule"])

print("\n==== H1 older runs in tracker/data/classification.json (background only)")
for mid in ("xa_dino", "a0"):
    m = [x for x in T["methods"] if x["id"] == mid][0]
    row = []
    for b in ("1pct", "3pct", "10pct"):
        v = [m["cells"][f"{b}/{s}"]["acc"] for s in (1, 2, 3) if f"{b}/{s}" in m["cells"]]
        row.append(f"{r1(mean(v)):.1f} (n={len(v)}, mean {mean(v):.3f})")
    print(" ", mid, m["label"], " / ".join(row))
