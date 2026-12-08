"""Audit loader. Reads RAW sources only (run folders, frozen_probe.csv); the tracker json is used
only to locate the no-SSL reference run folders and for a cross-check.
Usage: import aud; S = aud.load()   ->  S[(test, mode, method, budget)] = [v_split1, v_split2, v_split3]
tests: atr, sd, fair, det ; mode: ft / fr ; method: base, S1..S4, F1..F4, V1..V4 ; budget: 1,3,10
"""
import csv, glob, json, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 and os.path.isdir(sys.argv[1]) else "C:/Users/nisch/Documents/SHREC/2026_2027/mobilenetv2_SAR_SSL"
J = lambda p: json.load(open(p, encoding="utf-8"))
BUD = {"1pct": 1, "3pct": 3, "10pct": 10}


def r1(v):
    # same as the pages: Math.round(v*10)/10 (round half up for positives)
    import math
    return math.floor(v * 10 + 0.5) / 10


def mean(a):
    return sum(a) / len(a)


def load_raw():
    S = {}
    extra = {}  # other raw fields: fair overall, val curves, train minutes, run dir
    def put(key, split, value, **kw):
        S.setdefault(key, [None, None, None])
        assert S[key][split - 1] is None, ("duplicate", key, split)
        S[key][split - 1] = value
        extra[(key, split)] = kw
    # ---- ATRNet-STAR fine-tunes (raw folders)
    for d in sorted(glob.glob(f"{ROOT}/SARDet_to_ATR/outputs/finetune/*")):
        n = os.path.basename(d)
        m = re.search(r"_(XA|XF|XI)_cp_([SFV][1-4])_", n)
        base = "_XN_imagenet_" in n
        if not (m or base):
            continue
        if not os.path.exists(f"{d}/eval_test/metrics.json"):
            continue
        cfg = J(f"{d}/config.json"); ri = J(f"{d}/run_info.json")
        if ri.get("status") != "completed" or cfg.get("smoke"):
            continue
        tc = cfg["data"]["train_csv"]
        b = {"labeled_set_1pct.csv": 1, "labeled_set.csv": 3, "labeled_set_3pct.csv": 3, "labeled_set_10pct.csv": 10}[tc]
        sm = re.search(r"_split(\d)_", n); split = int(sm.group(1)) if sm else 1
        if m:
            rec = ri["initialization"]["ssl_record"]
            assert rec["split"] == split, (n, rec["split"])
            assert f"{m.group(2)}_" in os.path.basename(rec["ssl_run_dir"]), n
        met = J(f"{d}/eval_test/metrics.json")
        method = m.group(2) if m else "base"
        put(("atr", "ft", method, b), split, 100 * met["overall_accuracy"], run=d, minutes=ri.get("train_minutes"),
            n_images=met["num_images"], params=ri.get("num_parameters"))
    # ---- chip tests
    for test, folder, tag in (("sd", "SARDet_chips", "S1"), ("fair", "FAIR_chips", "F1")):
        for d in sorted(glob.glob(f"{ROOT}/{folder}/outputs/finetune/*_{tag}_cp_*")):
            ri = J(f"{d}/run_info.json")
            if ri.get("status") != "completed" or ri.get("smoke"):
                continue
            method = ri["method"].replace("cp_", ""); b = BUD[ri["budget"]]; split = ri["split"]
            assert f"split{split}" in os.path.basename(ri["initialization"]["ssl_run_dir"]), d
            assert f"{method}_" in os.path.basename(ri["initialization"]["ssl_run_dir"]), d
            met = J(f"{d}/eval_test_clean/metrics.json")
            put((test, "ft", method, b), split, 100 * met["mean_per_class_accuracy"], run=d, minutes=ri.get("train_minutes"),
                overall=100 * met["overall_accuracy"], n=met["num_chips"])
    # ---- detection
    for d in sorted(glob.glob(f"{ROOT}/CropPlacement/outputs/finetune/*")):
        n = os.path.basename(d)
        m = re.search(r"_([SFV][1-4])_\w+_mobilenetv2_(\d+pct)_split(\d)_seed0$", n)
        if not m or not os.path.exists(f"{d}/eval_best_test/metrics.json"):
            continue
        ri = J(f"{d}/run_info.json")
        if ri.get("status") != "completed":
            continue
        met = J(f"{d}/eval_best_test/metrics.json")
        put(("det", "ft", m.group(1), BUD[m.group(2)]), int(m.group(3)), 100 * met["map"], run=d, minutes=ri.get("train_minutes"))
    # ---- no-SSL references for chips / detection: located through the tracker's run path, value from the raw folder
    for test, file, mid in (("sd", "chips", "c_base"), ("fair", "fair_chips", "f_base"), ("det", "detection", "d_base")):
        T = J(f"{ROOT}/tracker/data/{file}.json")
        mm = [x for x in T["methods"] if x["id"] == mid][0]
        for k, c in mm["cells"].items():
            b, s = k.split("/"); d = f"{ROOT}/{c['run']}"
            if test == "det":
                p = f"{d}/eval_best_test/metrics.json"
                if os.path.exists(p):
                    put((test, "ft", "base", BUD[b]), int(s), 100 * J(p)["map"], run=d, src="raw")
                else:
                    put((test, "ft", "base", BUD[b]), int(s), 100 * c["map"], run=d, src="tracker-only")
            else:
                p = f"{d}/eval_test_clean/metrics.json"
                if os.path.exists(p):
                    met = J(p)
                    put((test, "ft", "base", BUD[b]), int(s), 100 * met["mean_per_class_accuracy"], run=d, src="raw", overall=100 * met["overall_accuracy"])
                else:
                    put((test, "ft", "base", BUD[b]), int(s), c["acc"], run=d, src="tracker-only", overall=c.get("overall"))
    # ---- frozen probe
    FR = list(csv.DictReader(open(f"{ROOT}/CropPlacement/outputs/frozen_probe/frozen_probe.csv", encoding="utf-8")))
    tmap = {"atrnet": "atr", "sardet_chips": "sd", "fair_chips": "fair"}
    for r in FR:
        t = tmap[r["test"]]
        method = "base" if r["model"] == "imagenet" else r["model"].replace("cp_", "")
        key = "test_accuracy" if t == "atr" else "test_mean_per_class_accuracy"
        put((t, "fr", method, BUD[r["budget"]]), int(r["split"]), 100 * float(r[key]),
            val=100 * float(r["val_accuracy"]), valmpc=100 * float(r["val_mean_per_class_accuracy"]) if r["val_mean_per_class_accuracy"] else None,
            n_train=int(r["n_train"]), n_val=int(r["n_val"]), n_test=int(r["n_test"]), l2=r["chosen_l2"], overall=100 * float(r["test_accuracy"]),
            sha=r["backbone_sha256"], backbone=r["backbone"])
    return S, extra, FR


def tracker_scores():
    T = {}
    for test, file, pre, base in (("atr", "classification", "x", "x_cp_base"), ("sd", "chips", "c", "c_base"), ("fair", "fair_chips", "f", "f_base"), ("det", "detection", "d", "d_base")):
        D = J(f"{ROOT}/tracker/data/{file}.json")
        for m in D["methods"]:
            if m["id"] == base:
                meth = "base"
            elif re.fullmatch(pre + r"_cp_[SFV][1-4]", m["id"]):
                meth = m["id"][-2:]
            else:
                continue
            for k, c in m["cells"].items():
                b, s = k.split("/")
                v = 100 * c["map"] if test == "det" else c["acc"]
                T.setdefault((test, "ft", meth, BUD[b]), [None] * 3)[int(s) - 1] = v
    return T


def cmp(S, a, b):
    """a, b = keys; returns (round mean a, round mean b, x/3, per-repeat diffs)"""
    A, B = S[a], S[b]
    d = [x - y for x, y in zip(A, B)]
    return r1(mean(A)), r1(mean(B)), sum(1 for x in d if x > 0), d


def fmt(S, a, b):
    am, bm, up, d = cmp(S, a, b)
    return f"{am:.1f} vs {bm:.1f} ({up}/3; " + ", ".join(f"{x:+.2f}" for x in d) + ")"


if __name__ == "__main__":
    S, extra, FR = load_raw()
    T = tracker_scores()
    print("raw keys", len(S), "values", sum(1 for v in S.values() for x in v if x is not None))
    inc = [k for k, v in S.items() if None in v]
    print("incomplete keys:", inc)
    # cross-check with tracker
    mx = 0; nmis = 0; ncmp = 0
    for k, v in T.items():
        if k not in S:
            print("tracker has, raw lacks", k); continue
        for i in range(3):
            if v[i] is None or S[k][i] is None:
                print("None", k, i); continue
            ncmp += 1
            dd = abs(v[i] - S[k][i]); mx = max(mx, dd)
            if dd > 0.0051: nmis += 1; print("MISMATCH", k, i, v[i], S[k][i])
    print("compared", ncmp, "max abs diff raw vs tracker", round(mx, 5), "mismatches >0.005:", nmis)
    src = {}
    for (k, s), e in extra.items():
        if k[2] == "base" and k[1] == "ft":
            src.setdefault((k[0], e.get("src", "raw")), 0); src[(k[0], e.get("src", "raw"))] += 1
    print("no-SSL reference sources:", src)
    n_ft = sum(1 for k, v in S.items() if k[1] == "ft" for x in v if x is not None)
    n_fr = sum(1 for k, v in S.items() if k[1] == "fr" for x in v if x is not None)
    print("fine-tune scores", n_ft, "frozen scores", n_fr)
