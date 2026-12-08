"""Shared loaders for the 'where' notes. Read-only on repo data."""
import csv, json, math
from pathlib import Path
ROOT = Path("C:/Users/nisch/Documents/SHREC/2026_2027/mobilenetv2_SAR_SSL")
BUD = ["1pct", "3pct", "10pct"]
BUDN = {"1pct": "1 %", "3pct": "3 %", "10pct": "10 %"}
POOL = {"S": "SARDet-100K", "F": "FAIR-CSAR", "V": "ATRNet-STAR"}
FIND = {1: "random crops (plain DINO)", 2: "brightness rule", 3: "SARMAE", 4: "DINOSAR map"}
def r1(v): return math.floor(v * 10 + 0.5) / 10
def mean(a): return sum(a) / len(a)
_T = {}
def tracker(name):
    if name not in _T: _T[name] = json.load(open(ROOT / "tracker/data" / f"{name}.json", encoding="utf-8"))
    return _T[name]
FT = {"atrnet": ("classification", "x", "acc", 1.0, "x_cp_base"), "sardet_chips": ("chips", "c", "acc", 1.0, "c_base"),
      "fair_chips": ("fair_chips", "f", "acc", 1.0, "f_base"), "detection": ("detection", "d", "map", 100.0, "d_base")}
TESTNAME = {"atrnet": "ATRNet-STAR test (overall accuracy)", "sardet_chips": "SARDet-100K chip test (mean per-class accuracy)",
            "fair_chips": "FAIR-CSAR chip test (mean per-class accuracy)", "detection": "SARDet-100K detection (mAP)"}
def ft(test, mid, b):
    """Fine-tuned scores of the 3 repeats (list) or None."""
    f, pre, key, mul, base = FT[test]
    m = [x for x in tracker(f)["methods"] if x["id"] == mid]
    if not m: return None
    out = []
    for s in (1, 2, 3):
        c = m[0]["cells"].get(f"{b}/{s}")
        if not c or c.get("status") != "completed" or c.get(key) is None: return None
        out.append(c[key] * mul)
    return out
def ft_cp(test, pool, k, b): return ft(test, f"{FT[test][1]}_cp_{pool}{k}", b)
def ft_base(test, b): return ft(test, FT[test][4], b)
_FZ = None
FZKEY = {"atrnet": "test_accuracy", "sardet_chips": "test_mean_per_class_accuracy", "fair_chips": "test_mean_per_class_accuracy"}
def fz(test, model, b):
    global _FZ
    if _FZ is None:
        _FZ = {}
        for r in csv.DictReader(open(ROOT / "CropPlacement/outputs/frozen_probe/frozen_probe.csv", encoding="utf-8")):
            _FZ[(r["test"], r["model"], r["budget"], int(r["split"]))] = r
    if test not in FZKEY: return None
    out = []
    for s in (1, 2, 3):
        r = _FZ.get((test, model, b, s))
        if r is None: return None
        out.append(100 * float(r[FZKEY[test]]))
    return out
def fz_cp(test, pool, k, b): return fz(test, f"cp_{pool}{k}", b)
def cmp3(A, R):
    if A is None or R is None: return None
    a, r = r1(mean(A)), r1(mean(R)); d = [x - y for x, y in zip(A, R)]
    return {"a": a, "r": r, "diff": r1(a - r), "up": sum(x > 0 for x in d), "d": d, "raw": mean(A) - mean(R)}
def say(c): return "not run" if c is None else f"{c['a']:.1f} vs {c['r']:.1f} ({c['up']}/3)"
