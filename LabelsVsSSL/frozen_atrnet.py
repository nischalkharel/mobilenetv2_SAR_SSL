"""Frozen ATRNet-STAR test of every backbone of the study: the backbone is never trained again; a straight-line
classifier (logistic regression) is trained on its features with 1 %, 3 % or 10 % of the ATRNet-STAR labels.

    python LabelsVsSSL/frozen_atrnet.py --device cuda                 # CRC: every finished backbone
    python LabelsVsSSL/frozen_atrnet.py --device cpu --limit 64 --smoke-backbones     # PC pipeline check (separate folder)

Comparable by construction: this script does not contain a test of its own. It imports the functions that produced the
frozen scores of the SSL models (CropPlacement/analysis/frozen_probe.py: atrnet_test, extract, probe) and runs them on
more backbones. So the pictures, the evaluation transform, the 1280 features, the classifier, the L2 grid, the choice
of L2 on the ATRNet-STAR validation set and the scoring are the same code for every line of the result.

Backbones scored:
  no SSL            the ImageNet start (the start of every other backbone)
  SSL               the finished SSL runs with the published DINO crop recipe and random crops: cp_S1 (SSL on
                    SARDet-100K) and cp_F1 (SSL on FAIR-CSAR), found with SARDet_to_ATR/find_backbone.find exactly as
                    the earlier frozen test found them. --ssl adds others (for example cp_S2,cp_F2: brightness rule).
  labeled training  every completed run in LabelsVsSSL/outputs/train (chips or boxes, each share, each repeat)
Pairing: repeat k of a backbone is scored with ATRNet-STAR label set k (the rule of the SSL runs).
Which labeled-training backbone (--checkpoint): "last" (default, the main result) = after the last epoch, the rule of the
SSL runs, no label beyond the labeled share; "best" = the epoch picked on the source's selection set; "quarter" / "half" =
after 1/4 and 1/2 of the epochs (100 % runs only). Each choice writes its own folder (frozen_atrnet, frozen_atrnet_best, ...).

Writes LabelsVsSSL/outputs/frozen_atrnet/frozen_atrnet.csv (one row per backbone, repeat and label amount) and
check_against_cropplacement.json: the SSL and no-SSL rows next to the same rows of
CropPlacement/outputs/frozen_probe/frozen_probe.csv (they must agree, since the code and the model files are the same;
the job ends with an error when they differ by more than 0.2 points, a model file differs, or a row is missing).
Rows already in the csv with the same backbone file hash are kept, so the job can be run again as runs finish.
A real run (no --limit) stops at once when a requested SSL run is not found.
"""
import argparse
import csv
import json
import os
import sys
import time
from datetime import datetime
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import study  # noqa: E402

fz = study.load_by_path("cp_frozen_probe", study.REPO / "CropPlacement" / "analysis" / "frozen_probe.py")   # sets up its own imports

SSL_NAMES = {"cp_S1": ("sardet", "SSL, random crops (plain DINO)"), "cp_F1": ("fair", "SSL, random crops (plain DINO)"),
             "cp_S2": ("sardet", "SSL, brightness rule"), "cp_F2": ("fair", "SSL, brightness rule"),
             "cp_S3": ("sardet", "SSL, SARMAE"), "cp_F3": ("fair", "SSL, SARMAE"),
             "cp_S4": ("sardet", "SSL, DINOSAR map"), "cp_F4": ("fair", "SSL, DINOSAR map")}
FIELDS = ["kind", "source", "training", "model", "share_pct", "labeled_pictures", "labeled_objects", "repeat", "atrnet_labels",
          "test_accuracy", "test_mean_per_class_accuracy", "val_accuracy", "val_mean_per_class_accuracy", "chosen_l2",
          "n_train", "n_val", "n_test", "backbone", "backbone_sha256"]


K1_LIMIT = 0.002                       # accuracy, = 0.2 points: the check K1 of PREDICTIONS_2026-12-08.md


def model_list(ssl_names, train_root, backbone_file):
    """[(row fields, repeat or None for every repeat, init config, backbone file)] and the SSL runs that are not finished."""
    out = [({"kind": "none", "source": "-", "training": "no SSL (ImageNet start)", "model": "imagenet"}, None,
            {"type": "imagenet", "backbone_checkpoint": None}, Path(fz.atr_paths.MOBILENETV2_IMAGENET_WEIGHTS))]
    missing, start_sha = [], fz.sha256_file(out[0][3])
    for name in ssl_names:
        source, label = SSL_NAMES[name]
        for k in study.REPEATS:
            try:
                path = fz.find(name, k)                       # raises SystemExit when the run is not finished
            except SystemExit:
                missing.append(f"{name} repeat {k}")
                continue
            out.append(({"kind": "ssl", "source": study.SOURCES[source], "training": label, "model": name}, k,
                        {"type": "backbone_checkpoint", "backbone_checkpoint": str(path)}, Path(path)))
    for source in study.SOURCES:
        for form in study.FORMS:
            for share in study.SHARES:
                for k in study.REPEATS:
                    run = study.find_run(source, form, share, k, train_root)
                    if run is None or not (run / backbone_file).exists():
                        continue
                    info = json.loads((run / "run_info.json").read_text(encoding="utf-8"))
                    if info["initialization"]["sha256"] != start_sha:
                        raise SystemExit(f"{run.name} did not start from the ImageNet file scored as 'no SSL'")
                    out.append(({"kind": "labeled", "source": study.SOURCES[source], "training": f"labels: {form}",
                                 "model": f"{source}_{form}_{share}pct", "share_pct": share, "labeled_pictures": info.get("labeled_pictures"),
                                 "labeled_objects": info.get("labeled_objects")}, k,
                                {"type": "backbone_checkpoint", "backbone_checkpoint": str(run / backbone_file)}, run / backbone_file))
    return out, missing


def read_rows(path: Path) -> list:
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_rows(rows, path: Path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def check_against_cropplacement(rows) -> dict:
    """The no-SSL and SSL rows against the earlier frozen test's file. Same code, same model files: they must agree
    (status "passed": every row found there, none differs by more than K1_LIMIT, no model file has another hash)."""
    ref_file = study.REPO / "CropPlacement" / "outputs" / "frozen_probe" / "frozen_probe.csv"
    if not ref_file.exists():
        return {"status": "not checked", "reason": f"{ref_file} not found"}
    ref = {(r["model"], r["split"], r["budget"]): r for r in read_rows(ref_file) if r["test"] == "atrnet"}
    pairs, diffs, hash_mismatch, expected = [], [], [], 0
    for r in rows:
        if r["kind"] not in ("none", "ssl"):
            continue
        expected += 1
        q = ref.get((r["model"], str(r["repeat"]), r["atrnet_labels"]))
        if q is None:
            continue
        d = abs(float(r["test_accuracy"]) - float(q["test_accuracy"]))
        diffs.append(d)
        if r["backbone_sha256"] != q["backbone_sha256"]:
            hash_mismatch.append(f"{r['model']} repeat {r['repeat']}")
        pairs.append({"model": r["model"], "repeat": r["repeat"], "atrnet_labels": r["atrnet_labels"],
                      "here": float(r["test_accuracy"]), "cropplacement": float(q["test_accuracy"]), "difference": round(d, 5)})
    ok = pairs and len(pairs) == expected and max(diffs) <= K1_LIMIT and not hash_mismatch
    return {"status": "passed" if ok else "FAILED", "rows_expected": expected, "rows_compared": len(pairs),
            "limit_in_accuracy": K1_LIMIT, "largest_difference_in_accuracy": round(max(diffs), 5) if diffs else None,
            "model_files_with_a_different_hash": sorted(set(hash_mismatch)), "pairs": pairs}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ssl", default="cp_S1,cp_F1", help=f"SSL runs to score as reference lines, from {', '.join(SSL_NAMES)}")
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    ap.add_argument("--limit", type=int, default=0, help="pipeline check: at most N pictures per set; writes to the smoke folder")
    ap.add_argument("--smoke-backbones", action="store_true", help="pipeline check: score the smoke-run backbones (outputs/smoke) instead of real runs")
    ap.add_argument("--checkpoint", choices=list(study.CHECKPOINT_FILES), default=study.MAIN_CHECKPOINT,
                    help="labeled-training backbones: last = the last epoch (default, the main result; no selection labels); best = the "
                         "checkpoint picked on the source's selection set; quarter / half = after 1/4 and 1/2 of the epochs (100 %% runs)")
    ap.add_argument("--workers", type=int, default=0 if os.name == "nt" else min(8, os.cpu_count() or 1))
    a = ap.parse_args()
    ssl_names = [n for n in a.ssl.split(",") if n]
    bad = [n for n in ssl_names if n not in SSL_NAMES]
    if bad:
        raise SystemExit(f"unknown SSL run(s) {bad}; choose from {list(SSL_NAMES)}")
    if a.smoke_backbones and not a.limit:
        raise SystemExit("--smoke-backbones is a pipeline check and needs --limit")
    out = study.SMOKE_DIR / f"{study.frozen_dir(a.checkpoint).name}_limit{a.limit}" if a.limit else study.frozen_dir(a.checkpoint)   # never next to real results
    out.mkdir(parents=True, exist_ok=True)
    device = torch.device(a.device)
    torch.manual_seed(0)

    models, missing = model_list(ssl_names, study.SMOKE_DIR if a.smoke_backbones else study.TRAIN_DIR, study.CHECKPOINT_FILES[a.checkpoint])
    if missing and not a.limit:
        raise SystemExit(f"SSL run(s) not found: {', '.join(missing)}. Without them there is no SSL line to compare with; "
                         f"check the output folders that SARDet_to_ATR/find_backbone.py searches.")
    print(f"{datetime.now():%Y-%m-%d %H:%M:%S}  device {device}; checkpoint '{a.checkpoint}'; {len(models)} backbones "
          f"({sum(m[0]['kind'] == 'labeled' for m in models)} from labeled training); SSL runs not finished: {', '.join(missing) or 'none'}\n"
          f"  output: {out}", flush=True)
    t = fz.atrnet_test(a.limit)
    for k in study.REPEATS:
        print(f"  repeat {k}: " + ", ".join(f"{w} {len(t.sets[k][w])}" for w in (*fz.BUDGETS, "val", "test")), flush=True)

    old_rows = read_rows(out / "frozen_atrnet.csv")
    old = {(r["model"], r["repeat"], r["atrnet_labels"], r["backbone_sha256"]): r for r in old_rows}
    rows = []

    def save():
        """The rows scored so far, plus earlier rows this run has not replaced (a stopped job loses nothing)."""
        have = {(r["model"], str(r["repeat"]), r["atrnet_labels"]) for r in rows}
        write_rows(rows + [r for r in old_rows if (r["model"], r["repeat"], r["atrnet_labels"]) not in have], out / "frozen_atrnet.csv")
    for fields, repeat, init, file in models:
        repeats = study.REPEATS if repeat is None else (repeat,)
        sha = fz.sha256_file(file)
        kept = [old.get((fields["model"], str(k), b, sha)) for k in repeats for b in fz.BUDGETS]
        if all(kept):                                                               # scored before with this exact file
            rows.extend(kept)
            continue
        t1 = time.time()
        pos = np.unique(np.concatenate([t.sets[k][w] for k in repeats for w in (*fz.BUDGETS, "val", "test")]))
        backbone = fz.build_model(init, num_classes=t.n_classes).features.to(device).eval()       # strict load, as every fine-tune
        feats = torch.full((len(t.items), fz.FEATURE_DIM), float("nan"))
        feats[pos] = fz.extract(backbone, t.dataset, pos, device, a.workers)
        del backbone
        for k in repeats:
            for b in fz.BUDGETS:
                res = fz.probe(feats, t, k, b, device)
                rows.append({**{f: "" for f in FIELDS}, **fields, "repeat": k, "atrnet_labels": b,
                             **{f: res[f] for f in FIELDS if f in res},
                             "backbone": str(file.relative_to(study.REPO)) if study.REPO in file.parents else str(file), "backbone_sha256": sha})
                r = rows[-1]
                print(f"  {fields['model']:22s} repeat {k} {b:5s}: test accuracy {100 * r['test_accuracy']:.1f} %  (L2 {r['chosen_l2']:g})", flush=True)
        print(f"  {fields['model']} done in {time.time() - t1:.0f} s", flush=True)
        save()
    save()
    rows = read_rows(out / "frozen_atrnet.csv")
    check = {"status": "not checked", "reason": "pipeline check with --limit"} if a.limit else check_against_cropplacement(rows)
    (out / "check_against_cropplacement.json").write_text(json.dumps(check, indent=1), encoding="utf-8")
    print(f"\nwrote {out / 'frozen_atrnet.csv'} ({len(rows)} rows)")
    if "rows_compared" in check:
        d = check["largest_difference_in_accuracy"]
        print(f"check against the earlier frozen test: {check['status']}; {check['rows_compared']} of {check['rows_expected']} rows compared, "
              f"largest difference in accuracy {'none' if d is None else f'{100 * d:.2f} points'}; model files with a different hash: "
              f"{', '.join(check['model_files_with_a_different_hash']) or 'none'}")
        if check["status"] != "passed":
            raise SystemExit("the SSL / no-SSL rows do not reproduce the earlier frozen test: find the cause before reading any result")
    else:
        print(f"check against the earlier frozen test: {check['status']} ({check.get('reason', 'no matching rows')})")


if __name__ == "__main__":
    main()
