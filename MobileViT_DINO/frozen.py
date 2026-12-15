"""Frozen test of the MobileViT-XS backbones on ATRNet-STAR: the network is never trained, one linear layer is.

    python MobileViT_DINO/frozen.py --device cuda                       # CRC: the ImageNet start + every finished SSL run
    python MobileViT_DINO/frozen.py --limit 64 --smoke-backbones        # PC pipeline check (separate folder, not a result)

The test itself is the MobileNetV2 frozen test's own code (CropPlacement/analysis/frozen_probe.py), imported, not copied:
    atrnet_test   the same chips: 1 %, 3 %, 10 % labeled sets, validation set and the 29,284-chip SOC-40 test set of each repeat,
                  each chip through the fine-tune's evaluation transform (224 px, no augmentation)
    probe         logistic regression on the frozen features (standardized with the training chips), L2 strength chosen on the
                  validation set, scored once on the test set: accuracy and mean per-class accuracy
What differs: the features come from this folder's network (384 numbers per chip; MobileNetV2 gives 1280).
Writes MobileViT_DINO/outputs/frozen/frozen.csv and frozen.md.
"""
import argparse
import csv
import importlib.util
import os
import sys
import time
from datetime import datetime
from pathlib import Path

import numpy as np
import torch
from torch.utils.data import DataLoader, Subset

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))
import backbone as B  # noqa: E402
import runs  # noqa: E402


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


fz = _load("cp_frozen_probe", REPO / "CropPlacement" / "analysis" / "frozen_probe.py")     # sets up its own imports
FIELDS = ["architecture", *fz.FIELDS]


def model_list(smoke):
    """[(name, picture-set letter, crop digit, repeat or None for all repeats, init config, weights file)], not finished"""
    out = [("imagenet", "-", "-", None, {"type": "imagenet", "backbone_checkpoint": None}, B.IMAGENET_WEIGHTS)]
    missing = []
    for key in runs.ROWS:
        for r in ((1,) if smoke else runs.REPEATS):
            try:
                f = runs.find_backbone(key, r, smoke=smoke)
            except FileNotFoundError:
                missing.append(f"{key} repeat {r}")
                continue
            out.append((key, key[0], key[1], r, {"type": "backbone_checkpoint", "backbone_checkpoint": str(f)}, f))
    return out, missing


@torch.no_grad()
def extract(net, dataset, positions, device, workers, batch_size=128):
    """One feature vector per chip from the frozen network in evaluation mode (stored BatchNorm statistics)."""
    loader = DataLoader(Subset(dataset, positions.tolist()), batch_size=batch_size, shuffle=False,
                        num_workers=workers, pin_memory=device.type == "cuda")
    out = [net(x.to(device, non_blocking=True)).float().cpu() for x, _ in loader]
    return torch.cat(out) if out else torch.zeros(0, B.FEATURE_DIM)


def table(rows, missing, limit):
    pct = lambda v: f"{100 * v:.1f}"   # noqa: E731
    L = [f"# Frozen test on ATRNet-STAR: {B.TITLE} (one linear layer on frozen features)", ""]
    if limit:
        L += [f"**PIPELINE CHECK (at most {limit} chips per set, smoke backbones): NOT A RESULT.**", ""]
    L += [f"Made by `{HERE.name}/frozen.py` with the functions of `CropPlacement/analysis/frozen_probe.py`. Each cell: test accuracy / "
          "mean per-class accuracy in %, mean over the repeats (number of repeats in brackets).", ""]
    if missing:
        L += [f"SSL runs not finished (left out): {', '.join(missing)}", ""]
    L += ["| SSL pictures | Crops | " + " | ".join(f"{b[:-3]} % labels" for b in fz.BUDGETS) + " |", "|---|---|" + "---|" * len(fz.BUDGETS)]
    groups = [("none (ImageNet start)", "-", "imagenet")] + [(runs.POOLS[k[0]], runs.CROPS[k[1]], k) for k in runs.ROWS]
    for pool, crops, model in groups:
        cells = []
        for b in fz.BUDGETS:
            rr = [r for r in rows if r["model"] == model and r["budget"] == b]
            cells.append(f"{pct(np.mean([r['test_accuracy'] for r in rr]))} / {pct(np.mean([r['test_mean_per_class_accuracy'] for r in rr]))} ({len(rr)})" if rr else "")
        if any(cells):
            L.append(f"| {pool} | {crops} | " + " | ".join(cells) + " |")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    ap.add_argument("--limit", type=int, default=0, help="pipeline check: at most N chips per set; writes to the smoke folder")
    ap.add_argument("--smoke-backbones", action="store_true", help="pipeline check: score this folder's smoke SSL runs (needs --limit)")
    ap.add_argument("--workers", type=int, default=0 if os.name == "nt" else min(8, os.cpu_count() or 1))
    a = ap.parse_args()
    if a.smoke_backbones and not a.limit:
        raise SystemExit("--smoke-backbones is a pipeline check and needs --limit")
    out = HERE / "outputs" / (f"smoke/frozen_limit{a.limit}" if a.limit else "frozen")      # never next to real results
    out.mkdir(parents=True, exist_ok=True)
    device = torch.device(a.device)
    torch.manual_seed(0)
    models, missing = model_list(a.smoke_backbones)
    print(f"{datetime.now():%Y-%m-%d %H:%M:%S}  {B.TITLE}, device {device}, {len(models)} backbones; not finished: {', '.join(missing) or 'none'}\n  output: {out}", flush=True)
    t = fz.atrnet_test(a.limit)
    rows = []
    for model, pool, crop, repeat, init, file in models:
        t1 = time.time()
        repeats = fz.SPLITS if repeat is None else (repeat,)        # the ImageNet start serves every repeat
        pos = np.unique(np.concatenate([t.sets[s][w] for s in repeats for w in (*fz.BUDGETS, "val", "test")]))
        net = B.build_backbone(init).to(device).eval()              # strict load of the ImageNet or SSL weights
        feats = torch.full((len(t.items), B.FEATURE_DIM), float("nan"))
        feats[pos] = extract(net, t.dataset, pos, device, a.workers)
        del net
        sha = B.file_sha256(file)
        for s in repeats:
            for b in fz.BUDGETS:
                res = fz.probe(feats, t, s, b, device)
                rows.append({"architecture": B.ARCH, "test": "atrnet", "model": model, "ssl_images": runs.POOLS.get(pool, "none (ImageNet start)"),
                             "crop_placement": runs.CROPS.get(crop, "-"), "split": s, "budget": b, **res, "backbone": str(file), "backbone_sha256": sha})
                print(f"  {model:8s} repeat {s} {b:5s}: test accuracy {100 * res['test_accuracy']:.1f} %  (L2 {res['chosen_l2']:g})", flush=True)
        print(f"  {model} done in {time.time() - t1:.0f} s", flush=True)
        with open(out / "frozen.csv", "w", newline="", encoding="utf-8") as f:      # rewritten after every model
            w = csv.DictWriter(f, fieldnames=FIELDS)
            w.writeheader()
            w.writerows(rows)
    (out / "frozen.md").write_text(table(rows, missing, a.limit), encoding="utf-8")
    print(f"\nwrote {out / 'frozen.csv'} ({len(rows)} rows) and frozen.md")


if __name__ == "__main__":
    main()
