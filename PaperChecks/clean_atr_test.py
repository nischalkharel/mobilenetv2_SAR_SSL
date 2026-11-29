"""Re-score every ATRNet-STAR fine-tune on test chips that have no near-copy in the training pictures.

Why: the official SOC-40 split was random per image, so most test vehicles also appear in the official
train folder at the same angle. SSL on the ATRNet-STAR chips has seen those training pictures (without
labels), so its test numbers may be partly "seen before". The scene pools (SARDet-100K, FAIR-CSAR) never
saw any ATRNet-STAR picture. This script needs no training: it reads the per-chip predictions every
fine-tune already saved (eval_test/predictions.csv) and scores them again on three tiers of test chips.

Tiers (each test chip lands in exactly one):
  near_copy   its acquisition group (vehicle, band, depression, azimuth, scene) has a training picture:
              same spot, same angle, only the polarization or the pass differs (similarity about 0.70)
  same_pose   its pose group (vehicle, band, depression, azimuth) has a training picture, but only in a
              different scene (similarity about 0.47)
  unseen      no training picture of that vehicle at that band, depression and azimuth

"Training pictures" = the whole official train folder (68,091), a superset of every SSL pool and labeled
set of all three splits, so "unseen" is clean for every method and split.

Run:  python PaperChecks/clean_atr_test.py
Out:  PaperChecks/outputs/atr_test_tiers.csv   one row per test chip with its tier
      PaperChecks/outputs/atr_clean_scores.json  accuracy per method, budget, split and tier
"""
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
import paths  # noqa: E402

OUT = REPO / "PaperChecks" / "outputs"
SCENE_RE = re.compile(r"<scene_name>(.*?)</scene_name>")


def list_chips(split_dir):
    """One record per .tif: relative path, pose group and acquisition group (scene read from the .xml)."""
    rows = []
    for class_dir in sorted(p for p in split_dir.iterdir() if p.is_dir()):
        for tif in sorted(class_dir.glob("*.tif")):
            band, pol, dep, az, _ = tif.stem.split("_")
            m = SCENE_RE.search(tif.with_suffix(".xml").read_text(encoding="utf-8"))
            if not m:
                sys.exit(f"ERROR: no <scene_name> in {tif.with_suffix('.xml')}")
            pose = f"{class_dir.name}|{band}|{dep}|{az}"
            rows.append({"relative_path": f"{split_dir.name}/{class_dir.name}/{tif.name}",
                         "pose_group": pose, "acquisition_group": f"{pose}|{m.group(1)}"})
    return rows


def build_tiers():
    tier_file = OUT / "atr_test_tiers.csv"
    if tier_file.exists():  # reading 97k .xml files takes a few minutes; reuse the table
        with open(tier_file, newline="", encoding="utf-8") as f:
            return {r["relative_path"]: r["tier"] for r in csv.DictReader(f)}
    # The train side is already in the split-1 CSVs: validation + excluded near-copies + SSL pool = all 68,091
    # official train images, each with its pose_group and acquisition_group (preprocessing_dataset.py).
    train_pose, train_acq, n_train = set(), set(), 0
    for name in ("validation.csv", "excluded_near_duplicates.csv", "ssl_training_data.csv"):
        with open(REPO / "preprocessing_dataset" / name, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                train_pose.add(r["pose_group"])
                train_acq.add(r["acquisition_group"])
                n_train += 1
    if n_train != 68091:
        sys.exit(f"ERROR: the split-1 CSVs list {n_train} train images, expected 68,091")
    print("Reading the test .xml files (scene names) ...")
    test = list_chips(paths.SOC40_TEST_DIR)
    for r in test:
        r["tier"] = ("near_copy" if r["acquisition_group"] in train_acq
                     else "same_pose" if r["pose_group"] in train_pose else "unseen")
    OUT.mkdir(parents=True, exist_ok=True)
    with open(tier_file, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["relative_path", "pose_group", "acquisition_group", "tier"])
        w.writeheader()
        w.writerows(test)
    return {r["relative_path"]: r["tier"] for r in test}


def score(pred_file, tiers):
    """Overall accuracy (%) on all chips and on each tier."""
    hit, n = Counter(), Counter()
    with open(pred_file, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            t = tiers[r["relative_path"]]
            c = int(r["correct"])
            for key in ("all", t, "not_near_copy" if t != "near_copy" else None):
                if key:
                    hit[key] += c
                    n[key] += 1
    return {k: round(100 * hit[k] / n[k], 2) for k in n}, dict(n)


def main():
    tiers = build_tiers()
    counts = Counter(tiers.values())
    print("Test chips per tier:", dict(counts), "of", len(tiers))
    data = json.loads((REPO / "tracker" / "data" / "classification.json").read_text(encoding="utf-8"))
    methods, n_chips = {}, None
    for m in data["methods"]:
        cells = {}
        for key, cell in m["cells"].items():
            acc, n = score(REPO / cell["run"] / "eval_test" / "predictions.csv", tiers)
            if abs(acc["all"] - cell["acc"]) > 0.01:
                sys.exit(f"ERROR: {m['id']} {key}: recomputed {acc['all']} but the tracker says {cell['acc']}")
            cells[key] = acc
            n_chips = n
        means = {}
        for b in data["budgets"]:
            per = [cells[f"{b}/{s}"] for s in data["splits"] if f"{b}/{s}" in cells]
            if per:
                means[b] = {t: round(sum(p[t] for p in per) / len(per), 2) for t in per[0]} | {"reps": len(per)}
        methods[m["id"]] = {"label": m["label"], "ssl": m["ssl"], "family": m["family"], "ref": m.get("ref"),
                            "control": bool(m.get("control")), "cells": cells, "mean": means}
    out = {"tier_counts": dict(counts), "chips_per_tier": n_chips,
           "tiers": {"near_copy": "same vehicle, band, depression, azimuth and scene has a training picture",
                     "same_pose": "same vehicle, band, depression and azimuth in training, other scene only",
                     "unseen": "no training picture of that vehicle at that band, depression and azimuth",
                     "not_near_copy": "same_pose + unseen"},
           "metric": "overall accuracy (%), eval_test/predictions.csv of each tracker fine-tune",
           "methods": methods}
    (OUT / "atr_clean_scores.json").write_text(json.dumps(out, indent=1), encoding="utf-8")

    base = methods["a0"]["mean"]
    print(f"\n{'method':16s} {'pool':10s}  1 % labels: all / near-copy / same pose / unseen   (gain over no SSL)")
    for mid, m in methods.items():
        if "1pct" not in m["mean"]:
            continue
        r = m["mean"]["1pct"]
        g = {t: r[t] - base["1pct"][t] for t in ("all", "near_copy", "same_pose", "unseen")}
        print(f"{mid:16s} {m['ssl']:10s}  {r['all']:5.1f} / {r['near_copy']:5.1f} / {r['same_pose']:5.1f} / "
              f"{r['unseen']:5.1f}   ({g['all']:+5.1f} / {g['near_copy']:+5.1f} / {g['same_pose']:+5.1f} / {g['unseen']:+5.1f})")


if __name__ == "__main__":
    main()
