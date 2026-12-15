"""Fine-tune MobileViT-XS on an ATRNet-STAR labeled set and score it on validation and test.

    python MobileViT_DINO/finetune.py --start imagenet --labels 1pct        # no SSL: straight from the ImageNet weights
    python MobileViT_DINO/finetune.py --start S1 --labels 3pct              # from this repeat's finished S1 SSL run
    python MobileViT_DINO/finetune.py --start V2 --labels 10pct --smoke     # pipeline check (uses a smoke SSL run)

The training and the scoring are the MobileNetV2 fine-tune's own code and settings, not copies:
    Experiments/mobileNetv2_DINO/train_supervised.py   whole network trained, 30 epochs, AdamW lr 0.0005, weight decay 0.01,
                                                       cosine schedule, batch 64, 224 px, epoch chosen by validation accuracy
    Experiments/mobileNetv2_DINO/evaluate.py           accuracy and mean per-class accuracy on validation and on the SOC-40 test set
    SARDet_to_ATR/config_finetune.json                 the settings file (read here at run time, so it cannot drift)
Those scripts get their network from two names; this file points them at MobileViT_DINO/backbone.py:
    train_supervised.build_model  -> backbone.build_classifier     (and train_supervised.init_provenance for the run record)
    evaluate.load_finetuned       -> backbone.load_finetuned
Which repeat: environment variable SAR_SPLIT (1, 2 or 3), as for every ATRNet-STAR run. Repeat k uses repeat k's labeled
set and repeat k's SSL run. One fine-tune seed (0), as in every run of this project so far.
Run folders: MobileViT_DINO/outputs/finetune/<stamp>_FT_<start>_mobilevit_xs_<labels>[_split<k>]_seed0/
"""
import argparse
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
DINO_DIR = REPO / "Experiments" / "mobileNetv2_DINO"          # the fine-tune code of the MobileNetV2 runs (read-only)
sys.path.insert(0, str(HERE))
import backbone as B  # noqa: E402
import runs  # noqa: E402

sys.path.insert(0, str(DINO_DIR))                              # train_supervised imports its neighbours (paths, data, engine, ...)
import evaluate  # noqa: E402
import train_supervised  # noqa: E402

# ---- the only change: which network ------------------------------------------------------------------------------------
train_supervised.build_model = B.build_classifier
train_supervised.init_provenance = B.init_provenance
evaluate.load_finetuned = B.load_finetuned

LABELS = {"1pct": "labeled_set_1pct.csv", "3pct": "labeled_set.csv", "10pct": "labeled_set_10pct.csv"}
REPEAT = int(os.environ.get("SAR_SPLIT", "1"))


def finished_run(name: str, root: Path):
    """A completed and test-scored run of this name for this repeat, if there is one."""
    tag = "" if REPEAT == 1 else f"_split{REPEAT}"
    for run in sorted(root.glob(f"*_{name}{tag}_seed0"), reverse=True):
        if (run / "eval_test" / "metrics.json").exists():
            return run
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--start", required=True, choices=["imagenet", *runs.ROWS], help="imagenet (no SSL) or the key of an SSL run")
    ap.add_argument("--labels", required=True, choices=list(LABELS), help="share of labeled ATRNet-STAR training chips")
    ap.add_argument("--smoke", action="store_true", help="a few chips per class, 2 epochs; pipeline check only")
    ap.add_argument("--device", help='override the config: "cuda", "cpu" or "auto"')
    ap.add_argument("--again", action="store_true", help="train even if a scored run of this name exists")
    ap.add_argument("--pc-check", action="store_true", help="full-length run on the PC as a hint only: written to outputs/pc_check, never read as a result")
    a = ap.parse_args()

    cfg = json.loads((REPO / "SARDet_to_ATR" / "config_finetune.json").read_text(encoding="utf-8"))
    cfg["run_name"] = f"FT_{a.start}_{B.ARCH}_{a.labels}"
    cfg["_note"] = (f"{B.TITLE} fine-tune. 'data' and 'train' are SARDet_to_ATR/config_finetune.json unchanged (the MobileNetV2 "
                    "fine-tune settings); only the network and the labeled set named below differ.")
    cfg["architecture"] = B.ARCH
    cfg["data"]["train_csv"] = LABELS[a.labels]
    if a.start == "imagenet":
        cfg["init"] = {"type": "imagenet", "backbone_checkpoint": None}
        cfg["ssl"] = {"ssl_pictures": "none", "crops": "-", "ssl_run": None}
    else:
        file = runs.find_backbone(a.start, REPEAT, smoke=a.smoke)
        cfg["init"] = {"type": "backbone_checkpoint", "backbone_checkpoint": str(file.resolve())}
        cfg["ssl"] = {"ssl_pictures": runs.POOLS[a.start[0]], "crops": runs.CROPS[a.start[1]], "ssl_run": runs.run_name(a.start)}
    if a.device:
        cfg["train"]["device"] = a.device

    out_root = HERE / "outputs" / ("smoke" if a.smoke else "pc_check" if a.pc_check else "finetune")
    done = None if (a.again or a.smoke) else finished_run(cfg["run_name"], out_root)
    if done is not None:
        print(f"already trained and scored: {done}")
        return
    run_dir = train_supervised.run(cfg, smoke=a.smoke, output_root=out_root)
    for split in ("validation", "test"):                       # the test score is recorded, never used to choose anything
        evaluate.evaluate(run_dir, split, cfg["train"]["device"])


if __name__ == "__main__":
    main()
