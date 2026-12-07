"""Collect every frozen-model result of the clean CropPlacement study into one file for tracker/web/frozen.html.

    python CropPlacement/analysis/frozen_tables.py

Frozen = the SSL model is used as it is after SSL, with no fine-tuning. Three sources, read only:
  1. CropPlacement/outputs/analysis/looks_per_model.csv   (looks.py: where the model looks, object vs empty probes)
  2. CropPlacement/outputs/probes/<row>_mobilenetv2_split<k>/probe_results.json   (SARDet/shared/probes.py on 4,000
     SARDet-100K validation images; made by the detection jobs before fine-tuning) and the no-SSL reference
     SARDet/baseline_SARDet/outputs/probes/baseline_imagenet_split<k>/probe_results.md
  3. CropPlacement/outputs/frozen_probe/frozen_probe.csv   (frozen_probe.py: linear classifier on frozen features,
     same labeled images and tests as the fine-tunes), when it exists
Every SSL backbone used is checked against the clean SSL run of the same row and split (sha256 in its run_info.json).
Writes tracker/web/findings/frozen.json.
"""
import csv
import json
import re
from collections import defaultdict
from pathlib import Path

CP = Path(__file__).resolve().parents[1]
REPO = CP.parent
OUT = REPO / "tracker" / "web" / "findings" / "frozen.json"
POOLS = {"S": "SARDet-100K", "F": "FAIR-CSAR", "V": "ATRNet-STAR"}
STYLES = {1: "random crops (plain DINO)", 2: "brightness rule", 3: "SARMAE", 4: "DINOSAR map"}
ROWNAME = {1: "dino", 2: "brightness", 3: "sarmae", 4: "dinosar"}
POOLFILE = {"S": "sardet", "F": "fair_tiles", "V": "atrnet"}


def clean_ssl():
    """(pool letter, finder, split) -> {folder, sha256} of the finished clean SSL runs."""
    out = {}
    for d in sorted((CP / "outputs" / "ssl").glob("*")):
        m = re.match(r"^\d{8}-\d{6}_([SFV])(\d)_\w+?_ssl_mobilenetv2_split(\d)_seed\d$", d.name)
        info = d / "run_info.json"
        if not m or not info.exists():
            continue
        j = json.loads(info.read_text(encoding="utf-8"))
        if j.get("status") != "completed":
            continue
        shas = re.findall(r'"\w*sha256"\s*:\s*"([0-9a-f]{64})"', json.dumps(j))   # every file hash the run recorded, the exported backbone among them
        out[(m[1], int(m[2]), int(m[3]))] = {"folder": d.name, "all_sha": set(shas)}
    return out


def mean(a):
    a = [x for x in a if x is not None]
    return sum(a) / len(a) if a else None


def looks(ssl):
    p = CP / "outputs" / "analysis" / "looks_per_model.csv"
    if not p.exists():
        return None
    rows = list(csv.DictReader(p.open(encoding="utf-8")))
    cols = [("mass_in_boxes_pct", "Share of the model's response inside labeled boxes (%)"),
            ("peak_in_box_pct", "Pictures whose strongest response falls inside a labeled box (%)"),
            ("object_vs_empty_pct", "Object crop vs empty crop, linear probe accuracy (%)"),
            ("object_vs_bright_empty_pct", "Object crop vs bright empty crop, linear probe accuracy (%)")]
    num = lambda s: float(s) if s not in ("", None) else None
    by = defaultdict(dict)        # (test, pool, finder) -> split -> row
    tests = {}
    for r in rows:
        by[(r["test"], r["pool"], int(r["finder"]))][int(r["split"])] = r
        tests.setdefault(r["test"], {"pictures": int(r["pictures"]), "box_area": num(r["box_area_pct"])})
    out = []
    for test in tests:
        lines = []
        base = by.get((test, "-", 0), {}).get(0)
        if base:
            lines.append({"ssl": "none (ImageNet start)", "style": "-", "values": {c: num(base[c]) for c, _ in cols}, "wins": {}, "repeats": 1})
        for pool in "SFV":
            for f in (1, 2, 3, 4):
                reps = by.get((test, pool, f))
                if not reps:
                    continue
                ref = by.get((test, pool, 1), {})
                vals, wins = {}, {}
                for c, _ in cols:
                    xs = [num(reps[s][c]) for s in sorted(reps)]
                    vals[c] = mean(xs)
                    if f > 1 and vals[c] is not None:
                        pairs = [(num(reps[s][c]), num(ref[s][c])) for s in reps if s in ref and num(reps[s][c]) is not None]
                        wins[c] = [sum(a > b for a, b in pairs), len(pairs)]
                lines.append({"ssl": POOLS[pool], "style": STYLES[f], "values": vals, "wins": wins, "repeats": len(reps),
                              "splits": sorted(reps)})
        out.append({"test": test, **tests[test], "lines": lines})
    return {"source": "CropPlacement/outputs/analysis/looks_per_model.csv (CropPlacement/analysis/looks.py, CRC job 4893412)",
            "columns": [{"key": c, "label": l} for c, l in cols], "tests": out}


def parse_md_probe(p):
    vals = {}
    for line in p.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\| ([^|]+?) \| ([0-9.]+) \|", line)
        if m:
            vals[m[1].strip()] = float(m[2])
    return vals


PROBE_KEYS = [("class_presence_mean_ap", "class presence mean AP", "Which object types are in the image: mean AP of 6 linear probes (x100)", 100),
              ("source_probe_acc", "source dataset accuracy", "Which of the source datasets the image comes from: linear probe accuracy (%)", 100),
              ("knn10_source_agreement", "10-NN same source", "10 nearest neighbors from the same source dataset (%)", 100),
              ("knn10_classset_agreement", "10-NN same class set", "10 nearest neighbors with the same set of object types (%)", 100),
              ("shipdataset_satellite_probe_acc", "Shipdataset satellite accuracy", "Shipdataset images: which satellite, linear probe accuracy (%)", 100),
              ("shipdataset_polarization_probe_acc", "Shipdataset polarization accuracy", "Shipdataset images: which polarization, linear probe accuracy (%)", 100),
              ("effective_rank", "effective rank", "Effective rank of the features (of 1280; higher = more spread out)", 1),
              ("feature_cosine_mean", "mean pairwise cosine", "Mean cosine similarity between image features (lower = less collapsed)", 1)]


def probes(ssl):
    base = []
    for k in (1, 2, 3):
        p = REPO / "SARDet" / "baseline_SARDet" / "outputs" / "probes" / f"baseline_imagenet_split{k}" / "probe_results.md"
        if p.exists():
            base.append(parse_md_probe(p))
    lines, checks = [], []
    if base:
        lines.append({"ssl": "none (ImageNet start)", "style": "-", "repeats": len(base), "wins": {},
                      "values": {key: mean([b.get(md) for b in base]) * (s if key not in ("effective_rank", "feature_cosine_mean") else 1)
                                 if mean([b.get(md) for b in base]) is not None else None for key, md, _, s in PROBE_KEYS}})
    raw = {}
    for pool in "SFV":
        for f in (1, 2, 3, 4):
            reps = {}
            for k in (1, 2, 3):
                p = CP / "outputs" / "probes" / f"{pool}{f}_{ROWNAME[f]}_{POOLFILE[pool]}_mobilenetv2_split{k}" / "probe_results.json"
                if not p.exists():
                    continue
                j = json.loads(p.read_text(encoding="utf-8"))
                bb = j.get("backbone") or {}
                c = ssl.get((pool, f, k))
                ok = bool(c) and bb.get("file_sha256") in c["all_sha"] and c["folder"] in (bb.get("file") or "")
                checks.append({"model": f"{POOLS[pool]}, {STYLES[f]}, repeat {k}", "file": bb.get("file"), "clean": ok})
                reps[k] = {key: (j.get(key) * s if j.get(key) is not None else None) for key, _, _, s in PROBE_KEYS}
            if not reps:
                continue
            raw[(pool, f)] = reps
    for (pool, f), reps in raw.items():
        ref = raw.get((pool, 1), {})
        vals = {key: mean([reps[k][key] for k in reps]) for key, *_ in PROBE_KEYS}
        wins = {}
        if f > 1:
            for key, *_ in PROBE_KEYS:
                pairs = [(reps[k][key], ref[k][key]) for k in reps if k in ref]
                wins[key] = [sum(a > b for a, b in pairs), len(pairs)]
        lines.append({"ssl": POOLS[pool], "style": STYLES[f], "values": vals, "wins": wins, "repeats": len(reps)})
    return {"source": "CropPlacement/outputs/probes/*/probe_results.json and SARDet/baseline_SARDet/outputs/probes/baseline_imagenet_split*/ (SARDet/shared/probes.py)",
            "pictures": 4000, "columns": [{"key": k, "label": l} for k, _, l, _ in PROBE_KEYS], "lines": lines, "checks": checks}


def linear(ssl):
    p = CP / "outputs" / "frozen_probe" / "frozen_probe.csv"
    if not p.exists():
        return None
    rows = list(csv.DictReader(p.open(encoding="utf-8")))
    checks = {}   # every SSL backbone the probe read must be the exported model of the clean run of that row and repeat
    for r in rows:
        m = re.match(r"^cp_([SFV])(\d)$", r["model"])
        if not m:
            continue
        c = ssl.get((m[1], int(m[2]), int(r["split"])))
        ok = bool(c) and r["backbone_sha256"] in c["all_sha"] and c["folder"] in r["backbone"]
        checks[(r["model"], r["split"])] = {"model": f"{POOLS[m[1]]}, {STYLES[int(m[2])]}, repeat {r['split']}", "file": r["backbone"], "clean": ok}
    return {"source": "CropPlacement/outputs/frozen_probe/frozen_probe.csv (CropPlacement/analysis/frozen_probe.py)", "rows": rows,
            "checks": list(checks.values())}


def main():
    ssl = clean_ssl()
    out = {"looks": looks(ssl), "probes": probes(ssl), "linear": linear(ssl),
           "clean_ssl_runs": len(ssl)}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    pc = out["probes"]["checks"]
    print(f"wrote {OUT}: looks {'yes' if out['looks'] else 'no'}, probe models {len(pc)} "
          f"({sum(c['clean'] for c in pc)} match a clean SSL run), linear probe {'yes' if out['linear'] else 'not run yet'}")
    lc = (out["linear"] or {}).get("checks", [])
    print(f"linear probe models {len(lc)} ({sum(c['clean'] for c in lc)} match a clean SSL run)")
    for c in pc + lc:
        if not c["clean"]:
            print("  NOT CLEAN:", c)


if __name__ == "__main__":
    main()
