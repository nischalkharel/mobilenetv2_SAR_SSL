"""Labeled training, form "boxes": a detector (MobileNetV2 from the ImageNet start + FPN + Faster R-CNN) learns to find
and name the boxed objects in the labeled share of one source dataset's whole pictures. The MobileNetV2 inside the
detector is exported for the frozen ATRNet-STAR test: after the last epoch (the main result; the rule of the SSL runs, no
label beyond the labeled share) and at the best checkpoint on the selection pictures (side check).

    python LabelsVsSSL/train_boxes.py --source sardet --share 10 --repeat 1
    python LabelsVsSSL/train_boxes.py --source fair --share 100 --repeat 3
    python LabelsVsSSL/train_boxes.py --source sardet --share 1 --repeat 1 --smoke 8 --device cpu    # pipeline check only

What is the same as the detection suite (SARDet/shared), whose code is imported, not copied:
  detector     shared.detector.build_detector with shared/finetune_config.json (512-px input, anchors, BatchNorm trained)
  training     shared.finetune's loop: AdamW 1e-4, weight decay 0.05, 1 warm-up epoch, cosine, batch 8, flip only, fp32
  selection    the checkpoint with the highest mAP on the source's own selection pictures, checked every 2 epochs; the
               target dataset (ATRNet-STAR) is never seen here
SARDet-100K: pictures and boxes through shared.coco_data (as the suite). With seed 0, repeat 1 at 1, 3 and 10 % is the
same run as the suite's "no SSL" detector. FAIR-CSAR: the SSL tiles of the labeled slices with their boxes
(fair_boxes.py), 22 classes, so the detector's last layer is rebuilt for 22 classes; everything else is unchanged.
What is new: the labeled pictures come from LabelsVsSSL/lists; the training seed is repeat - 1; the number of epochs
follows study.box_epochs (60 / 40 / 24 as in the suite, then 16 and 12 for larger sets).

Run folder: LabelsVsSSL/outputs/train/<stamp>_<source>_boxes_<share>pct_split<k>_seed<k-1>/
    config.json, run_info.json, history.csv, best.pt, backbone_last.pth (last epoch, the main result), backbone.pth (best
    checkpoint on the selection pictures), eval_best_test_clean/ (SARDet-100K only); 100 % runs also backbone_quarter.pth
    and backbone_half.pth (after 1/4 and 1/2 of the epochs)
FAIR-CSAR caution: its selection tiles lie in the same scenes as the training tiles and mostly at the same positions
(README, limits), so "best" is a weak check there; the last epoch does not depend on it.
"""
import argparse
import csv
import math
import sys
import time
import traceback
from datetime import datetime
from pathlib import Path

import torch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import study  # noqa: E402

study.add_code_paths()
import fair_boxes  # noqa: E402
import fair_paths  # noqa: E402  FAIR_chips/fair_paths.py
from shared import finetune as ft  # noqa: E402  SARDet/shared: the suite's training loop pieces
from shared import manifests, paths  # noqa: E402
from shared.backbone import export_backbone, imagenet_weights_record  # noqa: E402
from shared.coco_data import DetectionDataset, build_loader, load_annotations  # noqa: E402
from shared.detector import backbone_features_of, build_detector, count_parameters, load_finetune_config  # noqa: E402
from shared.evaluate import coco_metrics, evaluate_subset, run_detector, sources_from_metadata  # noqa: E402
from shared.run_record import environment_info, git_info, sha256_of_file, write_json  # noqa: E402


def fair_selection_score(model, dataset, gt, batch_size, num_workers, device):
    m = coco_metrics(gt, run_detector(model, dataset, batch_size, num_workers, device, log_every=0))
    return m["map"], m["map50"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source", required=True, choices=list(study.SOURCES))
    ap.add_argument("--share", type=int, required=True, choices=list(study.SHARES), help="%% of the source's SSL pictures that are labeled")
    ap.add_argument("--repeat", type=int, required=True, choices=list(study.REPEATS))
    ap.add_argument("--smoke", type=int, default=0, help="use only N training and N selection pictures, 1 epoch; pipeline check only")
    ap.add_argument("--device", default=None)
    ap.add_argument("--no-source-test", action="store_true", help="skip scoring the SARDet-100K test pictures at the end")
    ap.add_argument("--force", action="store_true", help="train even if a completed run of this source, share and repeat exists")
    a = ap.parse_args()
    done = study.find_run(a.source, "boxes", a.share, a.repeat)
    if done and not a.smoke and not a.force:
        print(f"already done: {done}")
        return

    cfg = load_finetune_config()
    det_cfg, tr = cfg["detector"], cfg["train"]
    seed = study.seed_of(a.repeat)
    device = torch.device(a.device or ("cuda" if torch.cuda.is_available() else "cpu"))
    num_workers = 0 if a.smoke else tr["num_workers"]
    names = study.picture_names(a.source, a.repeat, a.share)

    # ---- pictures: the labeled share for training, the source's own selection pictures ------------------------------
    ft.set_seed(seed)
    if a.source == "sardet":
        audit = manifests.quick_audit(a.repeat)                                    # the suite's leak check for this repeat
        select_names = [r["file_name"] for r in manifests.read(paths.VAL_SELECT_CSV)]
        if a.smoke:
            names, select_names = names[:a.smoke], select_names[:a.smoke]
        train_set = DetectionDataset("train", names, train=True, hflip_p=tr["hflip_p"], seed=seed)
        select_set = DetectionDataset("val", select_names, train=False)
        ann = load_annotations("train")
        n_classes, n_boxes = len(paths.CLASS_NAMES), sum(len(ann["anns"].get(ann["images"][f]["id"], [])) for f in names)
        score = lambda model: ft.selection_score(model, select_set, det_cfg, tr["batch_size"], num_workers, device)   # noqa: E731
    else:
        audit = None
        train_tiles, select_tiles = fair_boxes.pool_tiles(names), fair_boxes.all_tiles(fair_boxes.select_slices())
        if set(names) & set(fair_boxes.select_slices()):
            raise AssertionError("a labeled slice is also a selection slice")
        if a.smoke:                                                                  # the PC holds only a few FAIR-CSAR pictures
            have = lambda t: fair_paths.png_path("trainval", t[0]).exists()         # noqa: E731
            train_tiles, select_tiles = [t for t in train_tiles if have(t)][:a.smoke], [t for t in select_tiles if have(t)][:a.smoke]
            if not train_tiles or not select_tiles:
                raise SystemExit("smoke test: none of the listed FAIR-CSAR pictures is on this machine (try a larger --share)")
        train_set = fair_boxes.TileDetection(train_tiles, train=True, hflip_p=tr["hflip_p"], seed=seed)
        select_set = fair_boxes.TileDetection(select_tiles, train=False)
        select_gt = fair_boxes.coco_ground_truth(select_set)
        n_classes, n_boxes = len(fair_paths.CLASS_NAMES), train_set.count_boxes()
        score = lambda model: fair_selection_score(model, select_set, select_gt, tr["batch_size"], num_workers, device)   # noqa: E731
    epochs = 1 if a.smoke else study.same_epochs_in_every_repeat(a.source, "boxes", a.share)
    if not a.smoke and epochs != study.box_epochs(len(train_set)):
        raise ValueError(f"{len(train_set)} training pictures do not match the committed counts of this list")
    mid = study.mid_epochs(epochs) if a.share == 100 else {}                        # 100 % runs: also export after 1/4 and 1/2 of the epochs

    # ---- detector: the suite's, from the ImageNet start ----------------------------------------------------------------
    model = build_detector(det_cfg, None, head_seed=seed)
    if a.source == "fair":                                                           # 22 classes + background instead of 6 + background
        from torchvision.models.detection.faster_rcnn import FastRCNNPredictor
        torch.manual_seed(seed)
        model.roi_heads.box_predictor = FastRCNNPredictor(model.roi_heads.box_predictor.cls_score.in_features, n_classes + 1)
    model.to(device)
    start = {"kind": "imagenet", **imagenet_weights_record()}

    # ---- run folder and record -----------------------------------------------------------------------------------------
    parent = study.SMOKE_DIR if a.smoke else study.TRAIN_DIR
    parent.mkdir(parents=True, exist_ok=True)
    run_dir = parent / f"{datetime.now():%Y%m%d-%H%M%S}_{study.run_name(a.source, 'boxes', a.share, a.repeat)}"
    run_dir.mkdir(exist_ok=False)
    order_file = study.order_csv(a.source, a.repeat)
    full_cfg = {"study": "LabelsVsSSL", "source": study.SOURCES[a.source], "form": "boxes", "share_pct": a.share, "repeat": a.repeat,
                "seed": seed, "epochs": epochs, "lr": tr["lr"], "shared_finetune_config": cfg, "n_classes": n_classes, "smoke": a.smoke,
                "labeled_list": {"file": str(order_file.relative_to(study.REPO)), "sha256": sha256_of_file(order_file)}}
    write_json(run_dir / "config.json", full_cfg)
    steps_per_epoch = math.ceil(len(train_set) / tr["batch_size"])
    total_steps = steps_per_epoch * epochs
    warmup_steps = min(total_steps, steps_per_epoch * tr["warmup_epochs"])
    info = {"status": "running", "started": datetime.now().isoformat(timespec="seconds"), "kind": "labeled_training_boxes",
            "source": study.SOURCES[a.source], "form": "boxes", "share_pct": a.share, "repeat": a.repeat, "seed": seed, "smoke": a.smoke,
            "labeled_pictures": len(study.picture_names(a.source, a.repeat, a.share)), "training_pictures": len(train_set),
            "labeled_objects": n_boxes, "selection_pictures": len(select_set), "epochs": epochs, "steps": total_steps,
            "audit": audit, "initialization": start, "parameters": count_parameters(model),
            "environment": environment_info(), "git": git_info(), "command": " ".join(sys.argv)}
    write_json(run_dir / "run_info.json", info)
    print(f"{'SMOKE RUN (pipeline check only)' if a.smoke else 'Labeled training (boxes)'}: {run_dir.name}\n"
          f"  source  : {study.SOURCES[a.source]}, {a.share} % of the SSL pictures labeled, repeat {a.repeat}\n"
          f"  pictures: {len(train_set)} for training, {len(select_set)} for selection\n"
          f"  settings: {epochs} epochs = {total_steps} steps, batch {tr['batch_size']}, lr {tr['lr']}, seed {seed}, device {device}, ImageNet start", flush=True)

    optimizer = torch.optim.AdamW(ft.param_groups(model, tr["weight_decay"]), lr=tr["lr"])
    history, best, step, t_start = [], {"map": float("-inf"), "epoch": None}, 0, time.time()   # -inf: the first scored checkpoint is always kept
    meta = {"study": "LabelsVsSSL", "kind": "labeled_training_boxes", "source": study.SOURCES[a.source], "share_pct": a.share,
            "repeat": a.repeat, "seed": seed, "run_dir": run_dir.name}
    try:
        for epoch in range(1, epochs + 1):
            t0 = time.time()
            train_set.set_epoch(epoch)
            ft.set_seed(seed + epoch)
            loader = build_loader(train_set, tr["batch_size"], shuffle=True, num_workers=num_workers, seed=seed + epoch)
            losses, step = ft.train_one_epoch(model, loader, optimizer, device, step, total_steps, warmup_steps, tr["lr"],
                                              tr["min_lr_factor"], tr["grad_clip_norm"])
            row = {"epoch": epoch, "lr": optimizer.param_groups[0]["lr"], **losses, "select_map": "", "select_map50": ""}
            if epoch % tr["eval_every"] == 0 or epoch == epochs:
                m, m50 = score(model)
                row.update(select_map=m, select_map50=m50)
                if m > best["map"]:
                    best = {"map": m, "epoch": epoch}
                    ft.save_checkpoint(run_dir / "best.pt", model, epoch, m, full_cfg, start)
            for name, e in mid.items():
                if e == epoch:
                    export_backbone(backbone_features_of(model).state_dict(), run_dir / study.CHECKPOINT_FILES[name], {**meta, "epoch": epoch, "checkpoint": name})
            row["seconds"] = round(time.time() - t0, 1)
            history.append(row)
            with open(run_dir / "history.csv", "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=list(history[0].keys()))
                w.writeheader()
                w.writerows(history)
            sel = f"  selection mAP {row['select_map']:.4f}" if row["select_map"] != "" else ""
            print(f"epoch {epoch:3d}/{epochs}  loss {losses['loss']:.3f}  lr {row['lr']:.2e}{sel}{'  *best' if best['epoch'] == epoch else ''}  ({row['seconds']} s)", flush=True)
        train_minutes = round((time.time() - t_start) / 60, 2)
        # the main result: the last epoch, as the SSL runs export theirs; no label beyond the labeled share is used
        exported_last = export_backbone(backbone_features_of(model).state_dict(), run_dir / "backbone_last.pth", {**meta, "epoch": epochs, "checkpoint": "last"})

        # ---- the selected checkpoint: score the source's own test pictures once (SARDet-100K), then export its backbone ----
        model.load_state_dict(torch.load(run_dir / "best.pt", map_location="cpu", weights_only=False)["model_state_dict"])
        source_test = None
        if a.source == "sardet" and not a.no_source_test:
            test_names = manifests.eval_subsets()["test_clean"]
            if a.smoke:
                test_names = test_names[:a.smoke]
            m = evaluate_subset(model, "test", test_names, run_dir / "eval_best_test_clean", det_cfg, tr["batch_size"], num_workers,
                                device, "best_test_clean", sources_from_metadata())
            source_test = {k: m[k] for k in ("map", "map50", "n_images")}
        exported = export_backbone(backbone_features_of(model).state_dict(), run_dir / "backbone.pth", {**meta, "epoch": int(best["epoch"]), "checkpoint": "best"})
        info.update(status="completed", finished=datetime.now().isoformat(timespec="seconds"), train_minutes=train_minutes,
                    best_epoch=best["epoch"], best_select_map=best["map"], source_test_clean=source_test,
                    backbone={"file": "backbone.pth", "file_sha256": exported["file_sha256"], "state_sha256": exported["state_sha256"]},
                    backbone_last={"file": "backbone_last.pth", "file_sha256": exported_last["file_sha256"], "state_sha256": exported_last["state_sha256"]},
                    mid_exports=mid,
                    selection_labels={"pictures": len(select_set), "note": "boxes of the source's selection pictures pick the checkpoint of backbone.pth; backbone_last.pth (the main result) uses none"})
        write_json(run_dir / "run_info.json", info)
        print(f"\nDone in {train_minutes} min: best selection mAP {best['map']:.4f} at epoch {best['epoch']}"
              + (f", source test (clean) mAP {source_test['map']:.4f}" if source_test else "") + f"\n  backbone (last epoch, main): {run_dir / 'backbone_last.pth'}")
    except BaseException as e:
        info.update(status="failed", error="".join(traceback.format_exception(type(e), e, e.__traceback__)))
        write_json(run_dir / "run_info.json", info)
        raise


if __name__ == "__main__":
    main()
