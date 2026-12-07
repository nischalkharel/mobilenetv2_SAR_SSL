"""Frozen-feature (linear probe) version of the three classification fine-tune tests. Trains no backbone.

    python CropPlacement/analysis/frozen_probe.py --device cuda                                   # CRC: everything
    python CropPlacement/analysis/frozen_probe.py --tests atrnet --pools S --device cuda          # one test, SSL on SARDet-100K only
    python CropPlacement/analysis/frozen_probe.py --device cpu --limit 64                         # PC smoke test (separate folder)

Why: the fine-tunes change every backbone weight, so they measure "a good starting point for training". A frozen probe
measures what the SSL model already knows: the backbone is never updated, and only a straight-line classifier is trained
on its features. Reporting both for every SSL model tells apart "SSL learned useful features" from "SSL gave a start
that fine-tuning can use".

What is done, for every model, test, repeat (split) and label amount (1 %, 3 %, 10 %):
  1. Features: MobileNetV2 backbone (model.features) -> global average pool -> 1280 numbers per image, exactly what
     MobileNetV2 hands to its classifier. Every image goes through the fine-tune's EVALUATION transform (no
     augmentation): data.build_transform(<that test's config_finetune.json "data">, train=False). BatchNorm in eval mode
     (the running statistics stored with the SSL model).
  2. Classifier: multinomial logistic regression (softmax + cross-entropy, one weight vector per class, L2 penalty on
     the weights, not on the biases), fit full-batch with L-BFGS on the labeled training images. Features are
     standardized with the TRAINING images' mean and spread only, so one L2 grid suits every model.
  3. L2 strength: one of L2_GRID, chosen by the score on the same validation set the fine-tune used to pick its epoch,
     with the same rule (ATRNet-STAR: accuracy; the two chip tests: mean per-class accuracy). Ties go to the stronger L2.
  4. The chosen classifier is scored once on the test set: accuracy and mean per-class accuracy, same definitions as
     the fine-tune scoring (ATRNet-STAR: Experiments/mobileNetv2_DINO/evaluate.py, averaged over all 40 classes; chips:
     finetune_chips.per_class_metrics, averaged over the classes present in the test set).

Same images as the fine-tunes (read with their own code):
  atrnet        ATRNet-STAR SOC-40, SARDet_to_ATR/finetune_atr.py -> Experiments/mobileNetv2_DINO/train_supervised.py.
                train = preprocessing_dataset[/split<k>]/labeled_set_1pct.csv | labeled_set.csv (3 %) | labeled_set_10pct.csv,
                validation = validation.csv of that split, test = the official SOC-40 test folder (data.test_manifest).
  sardet_chips  SARDet-100K chips, SARDet_chips/finetune_chips.py: chip_data.records("train" | "select" | "test_clean").
  fair_chips    FAIR-CSAR chips, FAIR_chips/finetune_chips.py: fair_chip_data.records("train" | "select" | "test_clean").
Models: the ImageNet start (no SSL; the IMAGENET1K_V2 weights through model.build_model, as every no-SSL fine-tune) and
the CropPlacement SSL models cp_<S|F|V><1-4> of repeats 1-3, found with SARDet_to_ATR/find_backbone.find exactly as the
fine-tunes find them; repeat k's model is paired with repeat k's labeled set. A model that is not finished is listed,
not fatal. Features are computed once per (test, model) for all images that model needs and kept in memory.

Writes into --out (default CropPlacement/outputs/frozen_probe; with --limit always a separate smoke folder):
  frozen_probe.csv   one row per (test, model, split, label amount)
  frozen_probe.md    mean over the repeats for each test x label amount x SSL images x crop placement, ImageNet start first
"""
import argparse
import csv
import importlib.util
import json
import os
import sys
import time
from datetime import datetime
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F
from torch.utils.data import DataLoader, Subset

HERE = Path(__file__).resolve().parent
CP = HERE.parent
REPO = CP.parent
DINO_DIR = REPO / "Experiments" / "mobileNetv2_DINO"       # the ATRNet fine-tune code (read-only reuse)
sys.path.insert(0, str(DINO_DIR))
import paths as atr_paths  # noqa: E402  Experiments/mobileNetv2_DINO/paths.py (ATRNET_GROUND_RANGE, MOBILENETV2_IMAGENET_WEIGHTS env vars)
from data import SARDataset, build_transform, load_class_names, read_manifest, test_manifest  # noqa: E402
from model import FEATURE_DIM, build_model  # noqa: E402
from utils import sha256_file  # noqa: E402

sys.path.insert(0, str(REPO / "SARDet_to_ATR"))
from find_backbone import find  # noqa: E402


def _load_by_path(name, file):
    """Import a script under a unique module name (both chip studies have a finetune_chips.py; neither is edited)."""
    spec = importlib.util.spec_from_file_location(name, file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# SARDet_chips/finetune_chips.py: its per_class_metrics (the chip tests' mean per-class accuracy). Importing it also puts
# SARDet_chips/ (chip_paths, chip_data) on sys.path. FAIR_chips/finetune_chips.per_class_metrics is the same function
# with n fixed to 22 classes.
sardet_ft = _load_by_path("sardet_finetune_chips", REPO / "SARDet_chips" / "finetune_chips.py")
per_class_metrics = sardet_ft.per_class_metrics
import chip_data  # noqa: E402  SARDet_chips/chip_data.py
import chip_paths  # noqa: E402  SARDet_chips/chip_paths.py (SARDET_CHIPS_ROOT env var)
sys.path.append(str(REPO / "FAIR_chips"))                  # appended: nothing already imported is shadowed
import fair_chip_data  # noqa: E402  FAIR_chips/fair_chip_data.py
import fair_paths  # noqa: E402  FAIR_chips/fair_paths.py (FAIR_CHIPS_ROOT env var)

SPLITS = (1, 2, 3)
BUDGETS = ("1pct", "3pct", "10pct")
# Decades from strong to weak. The penalty is l2 * sum(W^2) added to the MEAN cross-entropy on standardized features;
# 1e-1 nearly flattens the classifier, 1e-6 is almost unregularized. Strongest first so that ties pick the simpler model.
L2_GRID = (1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6)
LBFGS_MAX_ITER = 1000
POOLS = {"S": "SARDet-100K", "F": "FAIR-CSAR", "V": "ATRNet-STAR"}
CROPS = {1: "random crops (plain DINO)", 2: "brightness rule", 3: "SARMAE", 4: "DINOSAR map"}
TEST_TITLES = {"atrnet": "ATRNet-STAR", "sardet_chips": "SARDet-100K chips", "fair_chips": "FAIR-CSAR chips"}


class DataMissing(Exception):
    pass


# ---- the three tests: one dataset over every image any repeat needs, and index lists per repeat and set ----------------
class Test:
    """images: a Dataset (eval transform) over the union of all needed images; labels: their labels;
    sets[split] = {"1pct" | "3pct" | "10pct" | "val" | "test": np.array of positions in that union}."""

    def __init__(self, name, n_classes, select_on, mean_over, note):
        self.name, self.n_classes, self.select_on, self.mean_over, self.note = name, n_classes, select_on, mean_over, note
        self.keys, self.items, self.sets, self.full_sizes = {}, [], {s: {} for s in SPLITS}, {s: {} for s in SPLITS}

    def add(self, split, which, items, key, limit):
        """Register one set (list of records/rows). With --limit keep a fixed random subset of at most `limit`."""
        self.full_sizes[split][which] = len(items)
        if limit and len(items) > limit:
            keep = np.sort(np.random.default_rng(0).choice(len(items), limit, replace=False))   # same subset every time
            items = [items[i] for i in keep]
        pos = []
        for it in items:
            k = key(it)
            if k not in self.keys:
                self.keys[k] = len(self.items)
                self.items.append(it)
            pos.append(self.keys[k])
        self.sets[split][which] = np.array(pos, dtype=np.int64)

    def check_disjoint(self):
        for s in SPLITS:
            tr = set(self.sets[s]["10pct"]) | set(self.sets[s]["3pct"]) | set(self.sets[s]["1pct"])
            if tr & set(self.sets[s]["val"]) or tr & set(self.sets[s]["test"]) or set(self.sets[s]["val"]) & set(self.sets[s]["test"]):
                raise ValueError(f"{self.name} split {s}: training, validation and test images overlap")


def atr_split_dir(split):
    # The rule of Experiments/mobileNetv2_DINO/paths.py (SPLITS_DIR): split 1 = preprocessing_dataset/, k = .../split<k>/.
    # Written out here because paths.SPLITS_DIR is fixed by SAR_SPLIT at import, and this script needs all three splits.
    d = atr_paths.REPO_ROOT / "preprocessing_dataset"
    return d if split == 1 else d / f"split{split}"


def atrnet_test(limit):
    data_cfg = json.loads((REPO / "SARDet_to_ATR" / "config_finetune.json").read_text(encoding="utf-8"))["data"]
    if not atr_paths.SOC40_TEST_DIR.exists():
        raise DataMissing(f"ATRNet-STAR test folder not found: {atr_paths.SOC40_TEST_DIR} (set ATRNET_GROUND_RANGE)")
    # Training CSV per label amount: SARDet_to_ATR/crc.sbatch runs labeled_set_1pct, labeled_set (= 3 %), labeled_set_10pct.
    csvs = {"1pct": "labeled_set_1pct.csv", "3pct": "labeled_set.csv", "10pct": "labeled_set_10pct.csv"}
    class_names = load_class_names(atr_split_dir(1))
    # train_supervised.py picks best.pt by validation ACCURACY; evaluate.py averages per-class accuracy over all classes.
    t = Test("atrnet", len(class_names), "accuracy", "all classes",
             "train = labeled_set_1pct.csv / labeled_set.csv / labeled_set_10pct.csv of the split, validation = validation.csv, "
             "test = official SOC-40 test folder")
    test_records = test_manifest(class_names)                                    # evaluate.py --split test
    for s in SPLITS:
        d = atr_split_dir(s)
        if load_class_names(d) != class_names:
            raise ValueError(f"class_mapping.csv of split {s} differs from split 1")
        for b, name in csvs.items():
            t.add(s, b, read_manifest(name, class_names, d), key=lambda r: r[0], limit=limit)
        t.add(s, "val", read_manifest(data_cfg["val_csv"], class_names, d), key=lambda r: r[0], limit=limit)
        t.add(s, "test", test_records, key=lambda r: r[0], limit=limit)
    t.check_disjoint()
    print(f"  reading {len(t.items)} ATRNet-STAR chips into memory ...", flush=True)
    t.dataset = SARDataset(t.items, build_transform(data_cfg, train=False), cache_in_memory=True)
    t.labels = torch.tensor([lab for _, lab in t.items])
    t.data_cfg = data_cfg
    return t


def chip_test(name, limit):
    if name == "sardet_chips":   # SARDet_chips/finetune_chips.py main(): load_chip_rows(root), records(k, rows, split, budget, root)
        cfg_file, root, n = REPO / "SARDet_chips" / "config_finetune.json", chip_paths.CHIPS_ROOT, len(chip_paths.CLASS_NAMES)
        load_rows = chip_data.load_chip_rows
        get = lambda kind, rows, s, b: chip_data.records(kind, rows, s, b, root)["rows"]          # noqa: E731
        note = "train = chips of SARDet/data/split<k>/labeled_<budget>.csv images, validation = val_select.csv chips, test = test_clean"
    else:                        # FAIR_chips/finetune_chips.py main(): load_chip_rows(root), records(k, rows, split, budget)
        cfg_file, root, n = REPO / "FAIR_chips" / "config_finetune.json", fair_paths.CHIPS_ROOT, len(fair_paths.CLASS_NAMES)
        load_rows = fair_chip_data.load_chip_rows
        get = lambda kind, rows, s, b: fair_chip_data.records(kind, rows, s, b)["rows"]           # noqa: E731
        note = "train = chips of FAIR_chips/data/split<k>/labeled_<budget>.csv slices, validation = select.csv chips, test = test_clean"
    if not (Path(root) / "chips_u8.npy").exists():
        raise DataMissing(f"{TEST_TITLES[name]}: chips_u8.npy not found in {root}")
    data_cfg = json.loads(cfg_file.read_text(encoding="utf-8"))["data"]
    rows, _ = load_rows(root)
    # both chip fine-tunes pick best.pt by MEAN PER-CLASS accuracy on the selection chips (config "selection")
    t = Test(name, n, "mean per-class accuracy", "classes present", note)
    for s in SPLITS:
        for b in BUDGETS:
            t.add(s, b, get("train", rows, s, b), key=lambda r: r["idx"], limit=limit)
        t.add(s, "val", get("select", rows, s, "3pct"), key=lambda r: r["idx"], limit=limit)       # select / test_clean do not depend on split or budget
        t.add(s, "test", get("test_clean", rows, s, "3pct"), key=lambda r: r["idx"], limit=limit)
    t.check_disjoint()
    print(f"  reading {len(t.items)} chips of {TEST_TITLES[name]} into memory ...", flush=True)
    t.dataset = chip_data.ChipDataset(t.items, build_transform(data_cfg, train=False), root=root)   # the class both chip fine-tunes use
    t.labels = torch.tensor([r["label"] for r in t.items])
    t.data_cfg = data_cfg
    return t


# ---- models ------------------------------------------------------------------------------------------------------------
def model_list(pool_keys):
    """[(model name, pool key, crop number, split or None for every split, init config)], plus the unfinished ones."""
    out = [("imagenet", "-", 0, None, {"type": "imagenet", "backbone_checkpoint": None})]
    missing = []
    for p in pool_keys:
        for k in CROPS:
            for s in SPLITS:
                try:
                    path = find(f"cp_{p}{k}", s)            # same lookup as finetune_atr / finetune_chips (raises SystemExit if not ready)
                except SystemExit:
                    missing.append(f"cp_{p}{k} split {s}")
                    continue
                out.append((f"cp_{p}{k}", p, k, s, {"type": "backbone_checkpoint", "backbone_checkpoint": str(path)}))
    return out, missing


@torch.no_grad()
def extract(backbone, dataset, positions, device, workers, batch_size=256):
    """1280 features per image: backbone feature map averaged over its positions (MobileNetV2's own pooling)."""
    loader = DataLoader(Subset(dataset, positions.tolist()), batch_size=batch_size, shuffle=False,
                        num_workers=workers, pin_memory=device.type == "cuda")
    out = []
    for x, _ in loader:
        out.append(backbone(x.to(device, non_blocking=True)).mean(dim=(2, 3)).float().cpu())
    return torch.cat(out) if out else torch.zeros(0, FEATURE_DIM)


# ---- linear probe -----------------------------------------------------------------------------------------------------
def fit_logreg(X, y, n_classes, l2):
    """Multinomial logistic regression: mean cross-entropy + l2 * ||W||^2 (biases not penalized), L-BFGS from zero.
    The problem is convex, so the start does not matter; float64 keeps L-BFGS stable at weak L2."""
    W = torch.zeros(X.shape[1], n_classes, dtype=X.dtype, device=X.device, requires_grad=True)
    b = torch.zeros(n_classes, dtype=X.dtype, device=X.device, requires_grad=True)
    opt = torch.optim.LBFGS([W, b], lr=1, max_iter=LBFGS_MAX_ITER, history_size=20, tolerance_grad=1e-7,
                            tolerance_change=1e-10, line_search_fn="strong_wolfe")

    def closure():
        opt.zero_grad()
        loss = F.cross_entropy(X @ W + b, y) + l2 * (W ** 2).sum()
        loss.backward()
        return loss
    opt.step(closure)
    return W.detach(), b.detach()


def scores(pred, y, n_classes, mean_over):
    """Accuracy and mean per-class accuracy with the fine-tune's definitions (see the module docstring)."""
    _, per_class, mean_present = per_class_metrics(y.cpu(), pred.cpu(), n_classes)
    mean_pc = sum(per_class) / n_classes if mean_over == "all classes" else mean_present
    return float((pred == y).double().mean()), float(mean_pc)


def probe(feats, t, split, budget, device):
    """feats: features for every position of t's union (NaN where not computed). Returns the result fields of one row."""
    idx = {w: t.sets[split][w] for w in (budget, "val", "test")}
    X = {w: feats[i].to(device, torch.float64) for w, i in idx.items()}
    y = {w: t.labels[i].to(device) for w, i in idx.items()}
    if any(torch.isnan(x).any() for x in X.values()):
        raise RuntimeError("features missing for some images (internal error)")
    # standardize with the training images only (validation and test never shape the classifier)
    mu, sd = X[budget].mean(0), X[budget].std(0).clamp_min(1e-6) if len(X[budget]) > 1 else torch.ones_like(X[budget][0])
    X = {w: (x - mu) / sd for w, x in X.items()}
    best = None
    for l2 in L2_GRID:
        W, b = fit_logreg(X[budget], y[budget], t.n_classes, l2)
        acc, mpc = scores((X["val"] @ W + b).argmax(1), y["val"], t.n_classes, t.mean_over)
        key = acc if t.select_on == "accuracy" else mpc
        if best is None or key > best[0]:                     # strict: ties keep the stronger L2
            best = (key, l2, W, b, acc, mpc)
    _, l2, W, b, val_acc, val_mpc = best
    test_acc, test_mpc = scores((X["test"] @ W + b).argmax(1), y["test"], t.n_classes, t.mean_over)
    return {"test_accuracy": round(test_acc, 5), "test_mean_per_class_accuracy": round(test_mpc, 5),
            "val_accuracy": round(val_acc, 5), "val_mean_per_class_accuracy": round(val_mpc, 5),
            "l2_chosen_on": f"validation {t.select_on}", "chosen_l2": l2,
            "n_train": len(idx[budget]), "n_val": len(idx["val"]), "n_test": len(idx["test"])}


# ---- outputs ----------------------------------------------------------------------------------------------------------
FIELDS = ["test", "model", "ssl_images", "crop_placement", "split", "budget", "test_accuracy", "test_mean_per_class_accuracy",
          "val_accuracy", "val_mean_per_class_accuracy", "l2_chosen_on", "chosen_l2", "n_train", "n_val", "n_test",
          "backbone", "backbone_sha256"]


def write_csv(rows, path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)


def summary(rows, tests, missing, skipped, settings, limit):
    pct = lambda v: f"{100 * v:.1f}"   # noqa: E731
    L = ["# Frozen-feature scores (linear probe) of the CropPlacement SSL models", ""]
    if limit:
        L += [f"**SMOKE TEST (at most {limit} images per set): NOT A RESULT.**", ""]
    L += ["Made by `CropPlacement/analysis/frozen_probe.py`. The backbone is never trained: each image's 1280 frozen features "
          "(fine-tune evaluation transform, no augmentation) feed a straight-line classifier (logistic regression) trained "
          "on the same labeled images as the fine-tunes. Its L2 strength is chosen on the fine-tune's validation set with "
          "the fine-tune's rule, then the test set is scored once.",
          "Each cell: test accuracy / mean per-class accuracy in %, mean over the repeats (number of repeats in brackets). "
          "The ImageNet start (no SSL) is the reference; the fine-tuned scores of the same models are in the fine-tune results.",
          "", f"Settings: L2 grid {', '.join(f'{v:g}' for v in L2_GRID)}; {settings}", ""]
    if missing:
        L += [f"Models not finished yet (left out): {', '.join(missing)}", ""]
    if skipped:
        L += [f"Tests not run (data missing): {'; '.join(skipped)}", ""]
    for t in tests:
        trows = [r for r in rows if r["test"] == t.name]
        if not trows:
            continue
        n_test = sorted({r["n_test"] for r in trows})
        L += [f"## {TEST_TITLES[t.name]} (test: {', '.join(map(str, n_test))} images; L2 chosen by validation {t.select_on})", "",
              "| SSL images | Crops placed by | " + " | ".join(f"{b[:-3]} % labels" for b in BUDGETS) + " |",
              "|---|---|" + "---|" * len(BUDGETS)]
        groups = [("none (ImageNet start)", "-", "imagenet")] + [(POOLS[p], CROPS[k], f"cp_{p}{k}") for p in POOLS for k in CROPS]
        for pool_name, crop_name, model in groups:
            cells, any_row = [], False
            for b in BUDGETS:
                rr = [r for r in trows if r["model"] == model and r["budget"] == b]
                any_row |= bool(rr)
                cells.append(f"{pct(np.mean([r['test_accuracy'] for r in rr]))} / {pct(np.mean([r['test_mean_per_class_accuracy'] for r in rr]))} ({len(rr)})"
                             if rr else "")
            if any_row:
                L.append(f"| {pool_name} | {crop_name} | " + " | ".join(cells) + " |")
        L += ["", f"Images: {t.note}.", ""]
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tests", default="atrnet,sardet_chips,fair_chips")
    ap.add_argument("--pools", default="S,F,V", help="SSL images of the CropPlacement models (the ImageNet start is always included)")
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    ap.add_argument("--limit", type=int, default=0, help="smoke test: at most N images per set; writes to a separate smoke folder")
    ap.add_argument("--workers", type=int, default=0 if os.name == "nt" else min(8, os.cpu_count() or 1),
                    help="data-loader processes for the evaluation transform (default 0 on Windows, up to 8 elsewhere)")
    ap.add_argument("--out", default=str(CP / "outputs" / "frozen_probe"))
    a = ap.parse_args()
    tests = [t for t in a.tests.split(",") if t]
    bad = [t for t in tests if t not in TEST_TITLES]
    if bad:
        raise SystemExit(f"unknown test(s) {bad}; choose from {list(TEST_TITLES)}")
    out = Path(a.out)
    if a.limit:   # never next to (or instead of) real results
        out = CP / "outputs" / "smoke" / f"frozen_probe_limit{a.limit}" if a.out == ap.get_default("out") else out / f"smoke_limit{a.limit}"
    out.mkdir(parents=True, exist_ok=True)
    device = torch.device(a.device)
    torch.manual_seed(0)

    models, missing = model_list([p for p in a.pools.split(",") if p])
    print(f"{datetime.now():%Y-%m-%d %H:%M:%S}  device {device}, {len(models)} models (ImageNet start + {len(models) - 1} SSL); "
          f"not finished: {', '.join(missing) or 'none'}\n  output: {out}", flush=True)
    sha = {}

    def file_sha(p):
        if p not in sha:
            sha[p] = sha256_file(Path(p))
        return sha[p]

    rows, done_tests, skipped = [], [], []
    for tname in tests:
        t0 = time.time()
        print(f"\n==== {TEST_TITLES[tname]} ====", flush=True)
        try:
            t = atrnet_test(a.limit) if tname == "atrnet" else chip_test(tname, a.limit)
        except DataMissing as e:
            print(f"ERROR: {e}; this test is skipped", flush=True)
            skipped.append(str(e))
            continue
        done_tests.append(t)
        for s in SPLITS:
            sizes = ", ".join(f"{w} {len(t.sets[s][w])}" + (f" of {t.full_sizes[s][w]}" if a.limit else "") for w in (*BUDGETS, "val", "test"))
            print(f"  split {s}: {sizes}", flush=True)
        print(f"  data ready in {time.time() - t0:.0f} s", flush=True)

        for model, pool, crop, split, init in models:
            t1 = time.time()
            splits = SPLITS if split is None else (split,)           # the ImageNet start serves every repeat
            pos = np.unique(np.concatenate([t.sets[s][w] for s in splits for w in (*BUDGETS, "val", "test")]))
            backbone = build_model(init, num_classes=t.n_classes).features.to(device).eval()   # model.py: ImageNet or SSL weights, strict load
            feats = torch.full((len(t.items), FEATURE_DIM), float("nan"))
            feats[pos] = extract(backbone, t.dataset, pos, device, a.workers)
            del backbone
            t2 = time.time()
            file = atr_paths.MOBILENETV2_IMAGENET_WEIGHTS if init["type"] == "imagenet" else Path(init["backbone_checkpoint"])
            for s in splits:
                for b in BUDGETS:
                    res = probe(feats, t, s, b, device)
                    rows.append({"test": tname, "model": model, "ssl_images": POOLS.get(pool, "none (ImageNet start)"),
                                 "crop_placement": CROPS.get(crop, "-"), "split": s, "budget": b, **res,
                                 "backbone": str(file), "backbone_sha256": file_sha(str(file))})
                    r = rows[-1]
                    print(f"  {model:8s} split {s} {b:5s}: test acc {100 * r['test_accuracy']:.1f} %, mean per-class "
                          f"{100 * r['test_mean_per_class_accuracy']:.1f} %  (L2 {r['chosen_l2']:g}, train {r['n_train']})", flush=True)
            print(f"  {model} {'all splits' if split is None else f'split {split}'}: features of {len(pos)} images in "
                  f"{t2 - t1:.0f} s, probes in {time.time() - t2:.0f} s", flush=True)
            write_csv(rows, out / "frozen_probe.csv")                   # rewritten after every model: a stopped job keeps its rows

    settings = (f"features = global average pool of model.features (1280); standardized with the training images; "
                f"L-BFGS up to {LBFGS_MAX_ITER} iterations, float64; device {device}; written {datetime.now():%Y-%m-%d %H:%M}")
    write_csv(rows, out / "frozen_probe.csv")
    (out / "frozen_probe.md").write_text(summary(rows, done_tests, missing, skipped, settings, a.limit), encoding="utf-8")
    print(f"\nwrote {out / 'frozen_probe.csv'} ({len(rows)} rows) and {out / 'frozen_probe.md'}", flush=True)
    if skipped:
        raise SystemExit(f"{len(skipped)} test(s) skipped because their data is missing: {'; '.join(skipped)}")


if __name__ == "__main__":
    main()
