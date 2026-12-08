"""Shared loaders (read-only). Returns dicts keyed (test, pool, finder, split, budget) -> score in %."""
import csv, json
from pathlib import Path
REPO = Path("C:/Users/nisch/Documents/SHREC/2026_2027/mobilenetv2_SAR_SSL")
BUD = ("1pct", "3pct", "10pct")
POOLN = {"S": "SARDet-100K", "F": "FAIR-CSAR", "V": "ATRNet-STAR"}
FN = {1: "random crops (plain DINO)", 2: "brightness rule", 3: "SARMAE", 4: "DINOSAR map"}
RP = {"SARDet-100K": "S", "FAIR-CSAR": "F", "ATRNet-STAR": "V"}
RF = {v: k for k, v in FN.items()}

def frozen():
    """atrnet -> accuracy; chips -> mean per-class accuracy (the page convention). Also returns the other metric."""
    main, other, extra = {}, {}, {}
    for r in csv.DictReader(open(REPO / "CropPlacement/outputs/frozen_probe/frozen_probe.csv", encoding="utf-8")):
        t = r["test"]
        if r["model"] == "imagenet":
            k = (t, "-", 0, int(r["split"]), r["budget"])
        else:
            k = (t, RP[r["ssl_images"]], RF[r["crop_placement"]], int(r["split"]), r["budget"])
        acc, mpc = 100 * float(r["test_accuracy"]), 100 * float(r["test_mean_per_class_accuracy"])
        main[k] = acc if t == "atrnet" else mpc
        other[k] = mpc if t == "atrnet" else acc
        extra[k] = r
    return main, other, extra

def finetuned():
    out, cells = {}, {}
    for t, f, pre, base in (("atrnet", "classification", "x_cp_", "x_cp_base"), ("sardet_chips", "chips", "c_cp_", "c_base"),
                            ("fair_chips", "fair_chips", "f_cp_", "f_base"), ("detection", "detection", "d_cp_", "d_base")):
        d = json.load(open(REPO / f"tracker/data/{f}.json", encoding="utf-8"))
        for m in d["methods"]:
            if m["id"] == base:
                p, fi = "-", 0
            elif m["id"].startswith(pre) and m["id"][len(pre)] in "SFV" and m["id"][len(pre) + 1:].isdigit():
                p, fi = m["id"][len(pre)], int(m["id"][len(pre) + 1:])
            else:
                continue
            for ck, c in m["cells"].items():
                b, s = ck.split("/")
                if c.get("status") != "completed":
                    continue
                v = 100 * c["map"] if t == "detection" else c["acc"]
                out[(t, p, fi, int(s), b)] = v
                cells[(t, p, fi, int(s), b)] = c
    return out, cells
