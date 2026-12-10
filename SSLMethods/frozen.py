"""Frozen test of the LeJEPA and SparK backbones (rows 5-7), next to the DINO rows 1-2 and the ImageNet start.

    python SSLMethods/frozen.py --device cuda                              # CRC: every finished backbone, three tests
    python SSLMethods/frozen.py --tests atrnet --limit 64 --smoke-backbones    # PC pipeline check (separate folder)

Comparable by construction: this script has no test of its own. It imports the functions that produced the frozen scores
of the clean DINO runs (CropPlacement/analysis/frozen_probe.py: atrnet_test, chip_test, extract, probe) and runs them on
more backbones: same pictures, same evaluation transform, same 1280 features, same classifier, same L2 grid chosen on the
validation set, same scoring. The backbone is never trained; only a straight-line classifier on its features is.

Backbones: no SSL (the ImageNet start); for each SSL picture set S (SARDet-100K), F (FAIR-CSAR), V (ATRNet-STAR chips):
  1 DINO random crops, 2 DINO brightness rule   (CropPlacement runs, scored again here as a check)
  5 LeJEPA random crops, 6 LeJEPA brightness rule, 7 SparK random crops   (SSLMethods runs)
Writes SSLMethods/outputs/frozen/frozen.csv, frozen.md, and check_against_cropplacement.json: the no-SSL and DINO rows
next to the same rows of CropPlacement/outputs/frozen_probe/frozen_probe.csv. Same code and same model files, so they
must agree; the job ends with an error when they differ by more than 0.2 points or a model file has another hash.
"""
import argparse
import csv
import importlib.util
import json
import os
import time
from datetime import datetime
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
REPO = HERE.parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


fz = _load("cp_frozen_probe", REPO / "CropPlacement" / "analysis" / "frozen_probe.py")    # sets up its own imports
ROWS = {1: "DINO, random crops", 2: "DINO, brightness rule", 5: "LeJEPA, random crops", 6: "LeJEPA, brightness rule", 7: "SparK, random crops"}
LIMIT = 0.002          # accuracy (0.2 points): largest allowed difference to the earlier frozen test for the same model file


def model_list(pools, smoke):
    out = [("imagenet", "-", 0, None, {"type": "imagenet", "backbone_checkpoint": None}, Path(fz.atr_paths.MOBILENETV2_IMAGENET_WEIGHTS))]
    missing = []
    if smoke:          # pipeline check: any exported smoke backbone of this folder, labeled by its config row
        for run in sorted((HERE / "outputs" / "smoke").glob("*_SMOKE")):
            f = sorted(run.glob("backbone_epoch*.pth"))
            row = run.name.split("_")[1]
            if f and row[0] in pools and row[1:].isdigit():
                out.append((f"cp_{row}", row[0], int(row[1:]), 1, {"type": "backbone_checkpoint", "backbone_checkpoint": str(f[-1])}, f[-1]))
        return out, missing
    for p in pools:
        for k in ROWS:
            for s in fz.SPLITS:
                try:
                    path = fz.find(f"cp_{p}{k}", s)           # the lookup of every fine-tune (raises SystemExit if not finished)
                except SystemExit:
                    missing.append(f"cp_{p}{k} repeat {s}")
                    continue
                out.append((f"cp_{p}{k}", p, k, s, {"type": "backbone_checkpoint", "backbone_checkpoint": str(path)}, Path(path)))
    return out, missing


def read_rows(path):
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(rows):
    ref_file = REPO / "CropPlacement" / "outputs" / "frozen_probe" / "frozen_probe.csv"
    if not ref_file.exists():
        return {"status": "not checked", "reason": f"{ref_file} not found"}
    ref = {(r["test"], r["model"], r["split"], r["budget"]): r for r in read_rows(ref_file)}
    pairs, bad_hash, expected = [], [], 0
    for r in rows:
        if r["model"] != "imagenet" and r["model"][-1] not in "12":
            continue
        expected += 1
        q = ref.get((r["test"], r["model"], str(r["split"]), r["budget"]))
        if q is None:
            continue
        if q["backbone_sha256"] != r["backbone_sha256"]:
            bad_hash.append(f"{r['model']} repeat {r['split']}")
        pairs.append(abs(float(r["test_accuracy"]) - float(q["test_accuracy"])))
    ok = pairs and len(pairs) == expected and max(pairs) <= LIMIT and not bad_hash
    return {"status": "passed" if ok else "FAILED", "rows_expected": expected, "rows_compared": len(pairs), "limit_in_accuracy": LIMIT,
            "largest_difference_in_accuracy": round(max(pairs), 5) if pairs else None, "model_files_with_a_different_hash": sorted(set(bad_hash))}


def table(rows, tests, missing, limit):
    pct = lambda v: f"{100 * v:.1f}"   # noqa: E731
    L = ["# Frozen test: LeJEPA and SparK next to DINO (straight-line classifier on frozen features)", ""]
    if limit:
        L += [f"**PIPELINE CHECK (at most {limit} pictures per set, smoke backbones): NOT A RESULT.**", ""]
    L += ["Made by `SSLMethods/frozen.py` with the functions of `CropPlacement/analysis/frozen_probe.py`. Each cell: test accuracy / "
          "mean per-class accuracy in %, mean over the repeats (number of repeats in brackets).", ""]
    if missing:
        L += [f"Not finished yet (left out): {', '.join(missing)}", ""]
    for t in tests:
        tr = [r for r in rows if r["test"] == t.name]
        if not tr:
            continue
        L += [f"## Test: {fz.TEST_TITLES[t.name]}", "", "| SSL pictures | Method, crop placement | " + " | ".join(f"{b[:-3]} % labels" for b in fz.BUDGETS) + " |",
              "|---|---|" + "---|" * len(fz.BUDGETS)]
        groups = [("none (ImageNet start)", "-", "imagenet")] + [(fz.POOLS[p], ROWS[k], f"cp_{p}{k}") for p in fz.POOLS for k in ROWS]
        for pool_name, row_name, model in groups:
            cells = []
            for b in fz.BUDGETS:
                rr = [r for r in tr if r["model"] == model and r["budget"] == b]
                cells.append(f"{pct(np.mean([float(r['test_accuracy']) for r in rr]))} / {pct(np.mean([float(r['test_mean_per_class_accuracy']) for r in rr]))} ({len(rr)})" if rr else "")
            if any(cells):
                L.append(f"| {pool_name} | {row_name} | " + " | ".join(cells) + " |")
        L.append("")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tests", default="atrnet,sardet_chips,fair_chips")
    ap.add_argument("--pools", default="S,F,V")
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    ap.add_argument("--limit", type=int, default=0, help="pipeline check: at most N pictures per set; writes to the smoke folder")
    ap.add_argument("--smoke-backbones", action="store_true", help="pipeline check: score this folder's smoke-run backbones (needs --limit)")
    ap.add_argument("--workers", type=int, default=0 if os.name == "nt" else min(8, os.cpu_count() or 1))
    a = ap.parse_args()
    if a.smoke_backbones and not a.limit:
        raise SystemExit("--smoke-backbones is a pipeline check and needs --limit")
    out = HERE / "outputs" / ("smoke/frozen_limit%d" % a.limit if a.limit else "frozen")     # never next to real results
    out.mkdir(parents=True, exist_ok=True)
    device = torch.device(a.device)
    torch.manual_seed(0)
    models, missing = model_list([p for p in a.pools.split(",") if p], a.smoke_backbones)
    print(f"{datetime.now():%Y-%m-%d %H:%M:%S}  device {device}, {len(models)} backbones; not finished: {', '.join(missing) or 'none'}\n  output: {out}", flush=True)
    rows, done_tests, skipped = [], [], []
    for tname in [t for t in a.tests.split(",") if t]:
        print(f"\n==== {fz.TEST_TITLES[tname]} ====", flush=True)
        try:
            t = fz.atrnet_test(a.limit) if tname == "atrnet" else fz.chip_test(tname, a.limit)
        except fz.DataMissing as e:
            print(f"ERROR: {e}; this test is skipped", flush=True)
            skipped.append(str(e))
            continue
        done_tests.append(t)
        for model, pool, k, split, init, file in models:
            t1 = time.time()
            splits = fz.SPLITS if split is None else (split,)
            pos = np.unique(np.concatenate([t.sets[s][w] for s in splits for w in (*fz.BUDGETS, "val", "test")]))
            backbone = fz.build_model(init, num_classes=t.n_classes).features.to(device).eval()     # strict load, as every fine-tune
            feats = torch.full((len(t.items), fz.FEATURE_DIM), float("nan"))
            feats[pos] = fz.extract(backbone, t.dataset, pos, device, a.workers)
            del backbone
            sha = fz.sha256_file(file)
            for s in splits:
                for b in fz.BUDGETS:
                    res = fz.probe(feats, t, s, b, device)
                    rows.append({"test": tname, "model": model, "ssl_images": fz.POOLS.get(pool, "none (ImageNet start)"),
                                 "crop_placement": ROWS.get(k, "-"), "split": s, "budget": b, **res, "backbone": str(file), "backbone_sha256": sha})
                    print(f"  {model:8s} repeat {s} {b:5s}: test accuracy {100 * res['test_accuracy']:.1f} %  (L2 {res['chosen_l2']:g})", flush=True)
            print(f"  {model} done in {time.time() - t1:.0f} s", flush=True)
            fz.write_csv(rows, out / "frozen.csv")
    fz.write_csv(rows, out / "frozen.csv")
    (out / "frozen.md").write_text(table(rows, done_tests, missing, a.limit), encoding="utf-8")
    c = {"status": "not checked", "reason": "pipeline check with --limit"} if a.limit else check(rows)
    (out / "check_against_cropplacement.json").write_text(json.dumps(c, indent=1), encoding="utf-8")
    print(f"\nwrote {out / 'frozen.csv'} ({len(rows)} rows) and frozen.md; check against the earlier frozen test: {c['status']}"
          + (f", {c['rows_compared']} of {c['rows_expected']} rows, largest difference {c['largest_difference_in_accuracy']}" if "rows_compared" in c else ""))
    if skipped:
        raise SystemExit(f"{len(skipped)} test(s) skipped because their data is missing: {'; '.join(skipped)}")
    if c["status"] == "FAILED":
        raise SystemExit("the no-SSL / DINO rows do not reproduce the earlier frozen test: find the cause before reading any result")


if __name__ == "__main__":
    main()
