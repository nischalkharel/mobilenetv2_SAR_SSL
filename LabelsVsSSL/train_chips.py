"""Labeled training, form "chips": MobileNetV2 from the ImageNet start learns to classify the object chips cut from the
labeled share of one source dataset. The backbone is exported for the frozen ATRNet-STAR test: after the last epoch
(the main result; the rule of the SSL runs, no label beyond the labeled share) and at the best epoch (side check).

    python LabelsVsSSL/train_chips.py --source sardet --share 10 --repeat 1
    python LabelsVsSSL/train_chips.py --source fair --share 100 --repeat 3
    python LabelsVsSSL/train_chips.py --source sardet --share 1 --repeat 1 --smoke --device cpu      # pipeline check only

What is the same as the two chip studies (SARDet_chips, FAIR_chips), whose code is imported, not copied:
  chips        the same chip array and chip table (one chip per labeled object, 128 px, read into memory)
  recipe       their config_finetune.json "data" and "train" (input 224, flip + shift, AdamW 5e-4, cosine, batch 64)
  model        Experiments/mobileNetv2_DINO/model.build_model with the ImageNet start (the start of every SSL run too)
  selection    the epoch with the highest mean per-class accuracy on the source's own selection chips; the target
               dataset (ATRNet-STAR) is never seen here
What is new: the labeled pictures come from LabelsVsSSL/lists (1 to 100 % of the SSL pictures); the training seed is
repeat - 1 (the old chip runs used seed 0 for every repeat; repeat 1 is therefore the same run as the old "no SSL" chip
fine-tune at 1, 3 and 10 %); the number of epochs follows study.chip_epochs (30 up to 30,000 chips, as before, then
fewer); sets above 30,000 chips are read with 8 loader workers; above 10 % an incomplete last batch is dropped (a batch
of 1 to 3 chips would otherwise be the last update of the BatchNorm statistics before the export; 1, 3 and 10 % keep the
old recipe unchanged so repeat 1 stays a replication).

Run folder: LabelsVsSSL/outputs/train/<stamp>_<source>_chips_<share>pct_split<k>_seed<k-1>/
    config.json, manifests.json, run_info.json, history.csv, best.pt, backbone_last.pth (last epoch, the main result),
    backbone.pth (best epoch on the selection chips), eval_test_clean/metrics.json; 100 % runs also
    backbone_quarter.pth and backbone_half.pth (after 1/4 and 1/2 of the epochs)
"""
import argparse
import csv
import json
import os
import sys
import time
import traceback
from collections import Counter
from datetime import datetime
from pathlib import Path

import torch
from torch.utils.data import DataLoader

sys.path.insert(0, str(Path(__file__).resolve().parent))
import study  # noqa: E402

study.add_code_paths()
import chip_data  # noqa: E402  SARDet_chips/chip_data.py
import chip_paths  # noqa: E402  SARDet_chips/chip_paths.py
import fair_chip_data  # noqa: E402  FAIR_chips/fair_chip_data.py
import fair_paths  # noqa: E402  FAIR_chips/fair_paths.py
from data import build_transform  # noqa: E402  Experiments/mobileNetv2_DINO/data.py
from engine import predict, train_one_epoch  # noqa: E402
import model as model_module  # noqa: E402  Experiments/mobileNetv2_DINO/model.py
from model import build_model  # noqa: E402
from shared.backbone import export_backbone  # noqa: E402  SARDet/shared/backbone.py (the SSL runs' export format)
from utils import environment_info, git_info, resolve_device, save_json, set_seed, sha256_file  # noqa: E402

# the chip studies' own mean per-class accuracy (one definition for selection and scoring)
per_class_metrics = study.load_by_path("sardet_finetune_chips", study.REPO / "SARDet_chips" / "finetune_chips.py").per_class_metrics

SMOKE_PER_CLASS, SMOKE_EPOCHS = 12, 2
WORKERS_ABOVE_OLD_RECIPE = 8          # loader workers for sets larger than any the old recipe trained on (speed only)


def source_data(source: str, chips_root):
    """Everything that differs between the two sources: chip table, recipe file, class names, selection and test chips."""
    if source == "sardet":
        root = Path(chips_root or chip_paths.CHIPS_ROOT)
        rows, meta = chip_data.load_chip_rows(root)
        return {"root": root, "rows": rows, "meta": meta, "class_names": list(chip_paths.CLASS_NAMES), "train_split": "train",
                "recipe": study.REPO / "SARDet_chips" / "config_finetune.json",
                "select": chip_data.records("select", rows, root=root), "test_clean": chip_data.records("test_clean", rows, root=root)}
    root = Path(chips_root or fair_paths.CHIPS_ROOT)
    rows, meta = fair_chip_data.load_chip_rows(root)
    return {"root": root, "rows": rows, "meta": meta, "class_names": list(fair_paths.CLASS_NAMES), "train_split": "trainval",
            "recipe": study.REPO / "FAIR_chips" / "config_finetune.json",
            "select": fair_chip_data.records("select", rows), "test_clean": fair_chip_data.records("test_clean", rows)}


def counts(sel, class_names):
    c = Counter(r["class_name"] for r in sel)
    return {k: c.get(k, 0) for k in class_names}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source", required=True, choices=list(study.SOURCES))
    ap.add_argument("--share", type=int, required=True, choices=list(study.SHARES), help="%% of the source's SSL pictures that are labeled")
    ap.add_argument("--repeat", type=int, required=True, choices=list(study.REPEATS))
    ap.add_argument("--smoke", action="store_true", help=f"{SMOKE_PER_CLASS} chips per class, {SMOKE_EPOCHS} epochs; pipeline check only")
    ap.add_argument("--device", help='override the recipe\'s device: "cuda", "cpu" or "auto"')
    ap.add_argument("--chips-root", type=Path, help="folder with chips_u8.npy and chips.csv (default: the chip study's folder)")
    ap.add_argument("--force", action="store_true", help="train even if a completed run of this source, share and repeat exists")
    a = ap.parse_args()
    done = study.find_run(a.source, "chips", a.share, a.repeat)
    if done and not a.smoke and not a.force:
        print(f"already done: {done}")
        return

    src = source_data(a.source, a.chips_root)
    key, class_names, n_classes = study.PICTURE_KEY[a.source], src["class_names"], len(src["class_names"])
    recipe = json.loads(src["recipe"].read_text(encoding="utf-8"))
    data_cfg, train_cfg = recipe["data"], recipe["train"]
    seed = study.seed_of(a.repeat)
    if a.device:
        train_cfg["device"] = a.device

    # ---- chips: the labeled share for training, the source's own selection and test chips ----------------------
    names = set(study.picture_names(a.source, a.repeat, a.share))
    sets = {"train": [r for r in src["rows"] if r["official_split"] == src["train_split"] and r[key] in names],
            "select": src["select"]["rows"], "test_clean": src["test_clean"]["rows"]}
    if a.smoke:
        for k in sets:
            keep, seen = [], Counter()
            for r in sets[k]:
                if seen[r["label"]] < SMOKE_PER_CLASS:
                    keep.append(r); seen[r["label"]] += 1
            sets[k] = keep
    train_pictures = {r[key] for r in sets["train"]}
    for k in ("select", "test_clean"):
        if not sets[k]:
            raise ValueError(f"{k} is empty")
        if train_pictures & {r[key] for r in sets[k]}:
            raise ValueError(f"a picture is in both the labeled set and {k}")
        if any(r["official_split"] == src["train_split"] and a.source == "sardet" for r in sets[k]):
            raise ValueError(f"{k} contains training-split chips")
    if a.source == "fair":                                    # the checks of FAIR_chips/finetune_chips.py
        with open(fair_paths.SSL_POOL_CSV, newline="", encoding="utf-8") as f:
            pool = {r["slice"] for r in csv.DictReader(f)}
        if not names <= pool:
            raise ValueError("a labeled slice is outside the SSL pool")
        if {r["slice"] for r in sets["select"]} & pool or {r["slice"] for r in sets["test_clean"]} & pool:
            raise ValueError("selection or test chips come from SSL-pool slices")
        if any(r["official_split"] != "test" for r in sets["test_clean"]):
            raise ValueError("test chips must be test-split chips")
    if not sets["train"]:
        raise ValueError("the labeled set holds no chip")
    epochs = SMOKE_EPOCHS if a.smoke else study.same_epochs_in_every_repeat(a.source, "chips", a.share)
    if not a.smoke and epochs != study.chip_epochs(len(sets["train"])):
        raise ValueError(f"{len(sets['train'])} training chips do not match the committed counts of this list")
    mid = study.mid_epochs(epochs) if a.share == 100 else {}  # 100 % runs: also export after 1/4 and 1/2 of the epochs
    drop_last = a.share > 10                                  # see the module text; 1, 3, 10 % = the old recipe exactly
    old_recipe_size = len(sets["train"]) <= 30000
    workers = data_cfg["num_workers"] if old_recipe_size or os.name == "nt" else WORKERS_ABOVE_OLD_RECIPE
    set_seed(seed)
    device = resolve_device(train_cfg["device"])

    # ---- run folder and records ---------------------------------------------------------------------------------
    parent = study.SMOKE_DIR if a.smoke else study.TRAIN_DIR
    parent.mkdir(parents=True, exist_ok=True)
    run_dir = parent / f"{datetime.now():%Y%m%d-%H%M%S}_{study.run_name(a.source, 'chips', a.share, a.repeat)}"
    run_dir.mkdir(exist_ok=False)
    cfg = {"study": "LabelsVsSSL", "source": study.SOURCES[a.source], "form": "chips", "share_pct": a.share, "repeat": a.repeat,
           "seed": seed, "epochs": epochs, "loader_workers": workers, "drop_last": drop_last, "init": {"type": "imagenet", "backbone_checkpoint": None},
           "recipe_file": str(src["recipe"].relative_to(study.REPO)), "data": data_cfg, "train": {**train_cfg, "seed": seed, "epochs": epochs},
           "main_checkpoint": "last epoch (backbone_last.pth), no selection labels",
           "selection": "backbone.pth: epoch with the highest mean per-class accuracy on the source's selection chips (earliest on ties)", "smoke": a.smoke}
    save_json(cfg, run_dir / "config.json")
    order_file = study.order_csv(a.source, a.repeat)
    save_json({"labeled_list": {"file": str(order_file.relative_to(study.REPO)), "sha256": sha256_file(order_file), "share_pct": a.share,
                                "pictures_in_list": len(names), "pictures_with_a_chip": len(train_pictures)},
               "chips": {"root": str(src["root"]), "chips_csv_sha256": src["meta"]["chips_csv_sha256"],
                         "chips_npy_sha256": src["meta"]["chips_npy_sha256"], "n_chips": src["meta"]["n_chips"]},
               **{k: {"chips": len(v), "per_class": counts(v, class_names), "content_hash": chip_data.content_hash(v)} for k, v in sets.items()}},
              run_dir / "manifests.json")
    start_file = model_module.paths.MOBILENETV2_IMAGENET_WEIGHTS                     # the file build_model loads
    run_info = {"status": "running", "started": datetime.now().isoformat(timespec="seconds"), "kind": "labeled_training_chips",
                "source": study.SOURCES[a.source], "form": "chips", "share_pct": a.share, "repeat": a.repeat, "seed": seed, "smoke": a.smoke,
                "labeled_pictures": len(names), "labeled_objects": len(sets["train"]), "epochs": epochs,
                "steps": epochs * (len(sets["train"]) // train_cfg["batch_size"] if drop_last else -(-len(sets["train"]) // train_cfg["batch_size"])),
                "environment": environment_info(device), "git": git_info(study.REPO),
                "initialization": {"type": "imagenet", "file": str(start_file), "sha256": sha256_file(start_file)}}
    save_json(run_info, run_dir / "run_info.json")
    print(f"{'SMOKE RUN (pipeline check only)' if a.smoke else 'Labeled training (chips)'}: {run_dir.name}\n"
          f"  source  : {study.SOURCES[a.source]}, {a.share} % of the SSL pictures labeled = {len(names)} pictures, repeat {a.repeat}\n"
          + "".join(f"  {k:10}: {len(v):6d} chips  {counts(v, class_names)}\n" for k, v in sets.items())
          + f"  settings: {epochs} epochs, batch {train_cfg['batch_size']}, {train_cfg['optimizer']} lr {train_cfg['lr']}, "
          f"{train_cfg['scheduler']}, seed {seed}, device {device}, ImageNet start", flush=True)

    try:
        t_load = time.time()
        train_ds = chip_data.ChipDataset(sets["train"], build_transform(data_cfg, train=True), root=src["root"])
        select_ds = chip_data.ChipDataset(sets["select"], build_transform(data_cfg, train=False), root=src["root"])
        print(f"  chips in memory in {time.time() - t_load:.1f} s", flush=True)
        bs = train_cfg["batch_size"]
        train_loader = DataLoader(train_ds, batch_size=bs, shuffle=True, drop_last=drop_last, num_workers=workers,
                                  generator=torch.Generator().manual_seed(seed), pin_memory=device.type == "cuda",
                                  persistent_workers=workers > 0)
        select_loader = DataLoader(select_ds, batch_size=bs, shuffle=False, num_workers=0)

        set_seed(seed)
        model = build_model(cfg["init"], num_classes=n_classes).to(device)
        decay, no_decay = [], []
        for _, p in model.named_parameters():
            (no_decay if p.ndim <= 1 else decay).append(p)
        optimizer = torch.optim.AdamW([{"params": decay, "weight_decay": train_cfg["weight_decay"]},
                                       {"params": no_decay, "weight_decay": 0.0}], lr=train_cfg["lr"])
        if train_cfg["scheduler"] != "cosine":
            raise ValueError("the chip recipe uses the cosine schedule")
        scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=epochs)

        hist = run_dir / "history.csv"
        with open(hist, "w", newline="") as f:
            csv.writer(f).writerow(["epoch", "lr", "train_loss", "train_acc", "select_loss", "select_acc", "select_mean_class_acc", "seconds"])
        best, best_epoch, t_start = -1.0, None, time.time()
        meta = {"study": "LabelsVsSSL", "kind": "labeled_training_chips", "source": study.SOURCES[a.source], "share_pct": a.share,
                "repeat": a.repeat, "seed": seed, "run_dir": run_dir.name}
        for epoch in range(1, epochs + 1):
            t0 = time.time(); lr = optimizer.param_groups[0]["lr"]
            tr = train_one_epoch(model, train_loader, optimizer, device, train_cfg.get("log_every_batches", 0), tag="train")
            va = predict(model, select_loader, device, 0, tag="select")
            _, _, va_mean = per_class_metrics(va["labels"], va["preds"], n_classes)
            scheduler.step()
            secs = time.time() - t0
            with open(hist, "a", newline="") as f:
                csv.writer(f).writerow([epoch, f"{lr:.6g}", f"{tr['loss']:.5f}", f"{tr['acc']:.5f}", f"{va['loss']:.5f}", f"{va['acc']:.5f}", f"{va_mean:.5f}", f"{secs:.1f}"])
            improved = va_mean > best
            if improved:
                best, best_epoch = va_mean, epoch
                torch.save({"model_state_dict": model.state_dict(), "epoch": epoch, "select_acc": va["acc"], "select_mean_class_acc": va_mean,
                            "class_names": class_names, "config": cfg}, run_dir / "best.pt")
            for name, e in mid.items():
                if e == epoch:
                    export_backbone(model.features.state_dict(), run_dir / study.CHECKPOINT_FILES[name], {**meta, "epoch": epoch, "checkpoint": name})
            elapsed = time.time() - t_start
            print(f"  epoch {epoch:3d}/{epochs}  train loss {tr['loss']:.4f} acc {tr['acc']:.4f}  select acc {va['acc']:.4f} "
                  f"mean-class {va_mean:.4f}  {secs:.0f}s{'  *best' if improved else ''}   elapsed {elapsed / 60:.1f} min, "
                  f"about {elapsed / epoch * (epochs - epoch) / 60:.1f} min left", flush=True)
        train_minutes = round((time.time() - t_start) / 60, 2)
        # the main result: the last epoch, as the SSL runs export theirs; no label beyond the labeled share is used
        exported_last = export_backbone(model.features.state_dict(), run_dir / "backbone_last.pth", {**meta, "epoch": epochs, "checkpoint": "last"})

        # ---- the selected epoch: score the source's own test chips once, then export its backbone ----------------
        ckpt = torch.load(run_dir / "best.pt", map_location="cpu", weights_only=False)
        model.load_state_dict(ckpt["model_state_dict"]); model.to(device)
        test_ds = chip_data.ChipDataset(sets["test_clean"], build_transform(data_cfg, train=False), root=src["root"])
        te = predict(model, DataLoader(test_ds, batch_size=bs, shuffle=False, num_workers=0), device, 0, tag="test_clean")
        _, per_class, te_mean = per_class_metrics(te["labels"], te["preds"], n_classes)
        test = {"num_chips": len(sets["test_clean"]), "overall_accuracy": te["acc"], "mean_per_class_accuracy": te_mean,
                "per_class_accuracy": {c: per_class[i] for i, c in enumerate(class_names)}}
        (run_dir / "eval_test_clean").mkdir(exist_ok=True)
        save_json(test, run_dir / "eval_test_clean" / "metrics.json")
        exported = export_backbone(model.features.state_dict(), run_dir / "backbone.pth", {**meta, "epoch": int(best_epoch), "checkpoint": "best"})
        run_info.update(status="completed", finished=datetime.now().isoformat(timespec="seconds"), train_minutes=train_minutes,
                        best_epoch=best_epoch, best_select_mean_class_acc=best,
                        source_test_clean={k: test[k] for k in ("num_chips", "overall_accuracy", "mean_per_class_accuracy")},
                        backbone={"file": "backbone.pth", "file_sha256": exported["file_sha256"], "state_sha256": exported["state_sha256"]},
                        backbone_last={"file": "backbone_last.pth", "file_sha256": exported_last["file_sha256"], "state_sha256": exported_last["state_sha256"]},
                        mid_exports=mid,
                        selection_labels={"chips": len(sets["select"]), "note": "labels of the source's selection chips pick the epoch of backbone.pth; backbone_last.pth (the main result) uses none"})
        save_json(run_info, run_dir / "run_info.json")
        print(f"\nDone in {train_minutes} min: best epoch {best_epoch}, source test (clean) accuracy {te['acc']:.4f}, "
              f"mean per-class {te_mean:.4f}\n  backbone (last epoch, main): {run_dir / 'backbone_last.pth'}")
    except BaseException:
        run_info.update(status="failed", error=traceback.format_exc(limit=3))
        save_json(run_info, run_dir / "run_info.json")
        raise


if __name__ == "__main__":
    main()
