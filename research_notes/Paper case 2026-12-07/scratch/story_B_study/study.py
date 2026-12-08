"""Read-only: rebuild the study matrix from tracker/data/*.json and frozen_probe.csv.
Run from the repo root. Prints means (rounded 1 decimal), x/3 and per-repeat differences."""
import json, csv, sys, itertools, math
from collections import defaultdict

B = ["1pct", "3pct", "10pct"]
S = [1, 2, 3]
POOLS = {"S": "SARDet-100K", "F": "FAIR-CSAR", "V": "ATRNet-STAR"}
PL = {1: "random crops (plain DINO)", 2: "brightness rule", 3: "SARMAE", 4: "DINOSAR map"}

def load_ft():
    out = {}
    spec = {"atr": ("classification", "x_cp_", "x_cp_base", "acc"),
            "sardet_chips": ("chips", "c_cp_", "c_base", "acc"),
            "fair_chips": ("fair_chips", "f_cp_", "f_base", "acc"),
            "det": ("detection", "d_cp_", "d_base", "map")}
    extra = {}
    for test, (fn, pre, base, key) in spec.items():
        d = json.load(open(f"tracker/data/{fn}.json"))
        for m in d["methods"]:
            mid = m["id"]
            if mid == base:
                name = "none"
            elif mid.startswith(pre) and len(mid) == len(pre) + 2:
                name = mid[-2:]
            else:
                continue
            for b in B:
                for s in S:
                    c = m["cells"].get(f"{b}/{s}")
                    if c is None or c.get(key) is None:
                        continue
                    v = c[key] * (100 if key == "map" else 1)
                    out[("ft", test, name, b, s)] = v
                    extra[("ft", test, name, b, s)] = c
    return out, extra

def load_fr():
    out = {}
    tmap = {"atrnet": ("atr", "test_accuracy"), "sardet_chips": ("sardet_chips", "test_mean_per_class_accuracy"),
            "fair_chips": ("fair_chips", "test_mean_per_class_accuracy")}
    rows = list(csv.DictReader(open("CropPlacement/outputs/frozen_probe/frozen_probe.csv")))
    tests = sorted(set(r["test"] for r in rows))
    models = sorted(set(r["model"] for r in rows))
    print("frozen csv: rows", len(rows), "tests", tests, "models", models[:20])
    for r in rows:
        t = r["test"]
        if t not in tmap:
            # try to guess
            raise SystemExit("unknown test " + t)
        test, col = tmap[t]
        m = r["model"]
        name = "none" if m == "imagenet" else m[-2:]
        out[("fr", test, name, r["budget"], int(r["split"]))] = 100 * float(r[col])
    return out

def mean1(xs, raw=False):
    if raw:
        return round(sum(xs) / len(xs) + 1e-9, 1)
    return round(sum(round(x, 2) for x in xs) / len(xs), 1)

def get(D, mode, test, name, b):
    xs = [D.get((mode, test, name, b, s)) for s in S]
    if any(x is None for x in xs):
        return None
    return xs

def cmp(D, mode, test, a, bname, b):
    xa, xb = get(D, mode, test, a, b), get(D, mode, test, bname, b)
    if xa is None or xb is None:
        return "not run"
    d = [round(x, 2) - round(y, 2) for x, y in zip(xa, xb)]
    up = sum(1 for z in d if z > 0)
    return f"{mean1(xa, mode=='fr'):.1f} vs {mean1(xb, mode=='fr'):.1f} ({up}/3; " + ", ".join(f"{z:+.2f}" for z in d) + ")"

if __name__ == "__main__":
    ft, extra = load_ft()
    fr = load_fr()
    D = {}
    D.update(ft); D.update(fr)
    print("fine-tuned scores:", len(ft), " frozen scores:", len(fr))
    names = ["none"] + [p + str(k) for p in "SFV" for k in (1, 2, 3, 4)]
    def lab(n):
        return "no SSL (ImageNet start)" if n == "none" else f"SSL on {POOLS[n[0]]}, {PL[int(n[1])]}"
    for mode in ("fr", "ft"):
        for test in ("atr", "sardet_chips", "fair_chips", "det"):
            if mode == "fr" and test == "det":
                continue
            print(f"\n=== {mode} {test}: means 1/3/10 %")
            for n in names:
                ms = []
                for b in B:
                    xs = get(D, mode, test, n, b)
                    ms.append("  -  " if xs is None else f"{mean1(xs, mode=='fr'):5.1f}")
                print(f"  {lab(n):50s} " + " / ".join(ms))
            print("  -- plain DINO vs no SSL")
            for p in "SFV":
                print(f"  {POOLS[p]:12s} " + " | ".join(cmp(D, mode, test, p + "1", "none", b) for b in B))
            print("  -- pool vs pool with random crops (plain DINO)")
            for a, c in (("V", "S"), ("V", "F"), ("F", "S")):
                print(f"  {POOLS[a]} vs {POOLS[c]}: " + " | ".join(cmp(D, mode, test, a + "1", c + "1", b) for b in B))
            print("  -- finder vs random, same pool")
            for p in "SFV":
                for k in (2, 3, 4):
                    print(f"  {POOLS[p]:12s} {PL[k]:16s} " + " | ".join(cmp(D, mode, test, f"{p}{k}", p + "1", b) for b in B))
            print("  -- best finder model vs no SSL")
            for p in "SFV":
                for k in (2, 4):
                    print(f"  {POOLS[p]:12s} {PL[k]:16s} " + " | ".join(cmp(D, mode, test, f"{p}{k}", "none", b) for b in B))
    # fine-tuned vs frozen for same model
    print("\n=== fine-tuned higher than frozen? count over models x budgets x splits")
    for test in ("atr", "sardet_chips", "fair_chips"):
        n = k = 0
        for nm in names:
            for b in B:
                for s in S:
                    a, c = D.get(("ft", test, nm, b, s)), D.get(("fr", test, nm, b, s))
                    if a is None or c is None: continue
                    n += 1; k += a > c
        print(test, k, "of", n)
    # SSL-vs-no-SSL tally
    print("\n=== tally plain DINO vs no SSL")
    for mode in ("fr", "ft"):
        cnt = defaultdict(int); tot = 0
        for test in ("atr", "sardet_chips", "fair_chips", "det"):
            for p in "SFV":
                for b in B:
                    xa, xb = get(D, mode, test, p + "1", b), get(D, mode, test, "none", b)
                    if xa is None or xb is None: continue
                    up = sum(1 for x, y in zip(xa, xb) if round(x, 2) > round(y, 2))
                    cnt[up] += 1; tot += 1
        print(mode, dict(cnt), "total", tot)
    # rank correlation frozen vs fine-tuned across the 13 models (means)
    def spearman(x, y):
        def rk(v):
            o = sorted(range(len(v)), key=lambda i: v[i]); r = [0] * len(v)
            i = 0
            while i < len(o):
                j = i
                while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]: j += 1
                for t in range(i, j + 1): r[o[t]] = (i + j) / 2 + 1
                i = j + 1
            return r
        a, b_ = rk(x), rk(y); n = len(x)
        ma, mb = sum(a) / n, sum(b_) / n
        num = sum((p - ma) * (q - mb) for p, q in zip(a, b_))
        den = math.sqrt(sum((p - ma) ** 2 for p in a) * sum((q - mb) ** 2 for q in b_))
        return num / den
    print("\n=== Spearman frozen mean vs fine-tuned mean over 13 models (unrounded means)")
    for test in ("atr", "sardet_chips", "fair_chips"):
        res = []
        for b in B:
            x = [sum(get(D, "fr", test, n, b)) / 3 for n in names]
            y = [sum(get(D, "ft", test, n, b)) / 3 for n in names]
            res.append(f"{spearman(x, y):+.2f}")
        print(test, res)
    # label equivalent (log interpolation on no-SSL fine-tuned ATR scores)
    print("\n=== label equivalent on ATRNet-STAR fine-tuned (log-linear interpolation of the no-SSL means)")
    base = {b: sum(get(D, "ft", "atr", "none", b)) / 3 for b in B}
    pts = [(1, base["1pct"]), (3, base["3pct"]), (10, base["10pct"])]
    def equiv(v):
        for (l0, v0), (l1, v1) in zip(pts, pts[1:]):
            if v0 <= v <= v1:
                return l0 * (l1 / l0) ** ((v - v0) / (v1 - v0))
        return None
    for n in ("S1", "S2", "F1", "F2", "V1"):
        for b in ("1pct", "3pct"):
            v = sum(get(D, "ft", "atr", n, b)) / 3
            e = equiv(v)
            print(f"  {lab(n)} at {b}: {v:.1f} = no SSL at about {e:.1f} % labels" if e else f"  {lab(n)} at {b}: {v:.1f} outside range")
    # costs
    print("\n=== fine-tune minutes (mean over cp models), and SSL gpu hours")
    for test in ("atr", "sardet_chips", "fair_chips", "det"):
        for b in B:
            xs = [c.get("train_minutes") for (m, t, n, bb, s), c in extra.items() if t == test and bb == b and n != "none" and c.get("train_minutes") is not None]
            if xs: print(f"  {test} {b}: n={len(xs)} mean {sum(xs)/len(xs):.1f} min, min {min(xs):.1f}, max {max(xs):.1f}")
    hrs = sorted(set((n, round(c.get("ssl_gpu_hours"), 2)) for (m, t, n, bb, s), c in extra.items() if t == "det" and c.get("ssl_gpu_hours")))
    print("  ssl_gpu_hours in detection.json:", hrs)
