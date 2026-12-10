"""Arm A of the cross-dataset study: fine-tune a SARDet-100K-pretrained backbone on an ATRNet-STAR labeled set.

    python SARDet_to_ATR/finetune_atr.py --method dino --backbone <SARDet SSL run>/backbone_epoch100.pth [--train-csv labeled_set_1pct.csv] [--smoke]

This is a thin wrapper: the training itself is Experiments/mobileNetv2_DINO/train_supervised.py (the A1/A2/A3
fine-tune code, byte-identical across those folders) with SARDet_to_ATR/config_finetune.json, which equals the
A1 config except for the run name. Nothing in Experiments/ is modified. Run folders land in
SARDet_to_ATR/outputs/finetune/<stamp>_XA_<method>_sardetssl_mobilenetv2[_<budget>][_split<s>]_seed0/ (XI_..._atrssl_
for the atr_* methods, XF_..._fairssl_ for the fair_* methods = the FAIR_chips 500-epoch backbones) and are
scored with Experiments/mobileNetv2_DINO/evaluate.py --run <folder> --split validation|test.
The split (which ATRNet labeled draw) comes from the environment variable SAR_SPLIT, as for every ATRNet run.
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
DINO_DIR = REPO / "Experiments" / "mobileNetv2_DINO"
sys.path.insert(0, str(DINO_DIR))          # train_supervised imports its neighbours (paths, data, model, engine)
import train_supervised  # noqa: E402

METHODS = ("imagenet",      # no SSL, through this same script (the reference of the CropPlacement rows; run names XN_imagenet_...)
           "dino", "lejepa", "spark", "regiondino_so", "regiondino_so_random", "regiondino_o", "regiondino_o_random",
           # arm I: SSL on the ATRNet pool with the RegionSSL engine (run names XI_<method>_atrssl_...)
           "atr_dino", "atr_regiondino_so", "atr_regiondino_so_random", "atr_regiondino_o", "atr_regiondino_o_random",
           # ViewScale sweep: fixed-size random windows (run names XA_viewscale_e<k>_sardetssl_...)
           "viewscale_e32", "viewscale_e64", "viewscale_e128", "viewscale_e256", "viewscale_e512",
           # TeacherRegions: SARMAE-proposed regions and the teacher-size random control
           "regiondino_o_teacher", "regiondino_o_teacher_random",
           # GradientRegions: DINOSAR-style ratio-gradient content regions and the gradient-size random control
           "regiondino_o_gradient", "regiondino_o_gradient_random",
           # PoolComposition: plain DINO on SARDet subsets (run names XA_dino_<subset>_sardetssl_...), paired against XA DINO on the whole pool
           "dino_land", "dino_sea", "dino_dense", "dino_sparse", "dino_random",
           # arm F: the FAIR_chips 500-epoch backbones (SSL on FAIR-CSAR 1 m tiles), run names XF_<m>_fairssl_...
           "fair_dino_tiles500", "fair_ro_tiles500", "fair_ror_tiles500", "fair_rot_tiles500", "fair_rotr_tiles500", "fair_rog_tiles500", "fair_rogr_tiles500",
           # grid fill (2026-11-29): LeJEPA / SparK on FAIR-CSAR (XF_...), the finders on the ATRNet pool (XI_...)
           "fair_lejepa_tiles500", "fair_spark_tiles500",
           "atr_regiondino_o_teacher", "atr_regiondino_o_teacher_random", "atr_regiondino_o_gradient", "atr_regiondino_o_gradient_random",
           # CropPlacement: published DINO, only the crop positions differ (run names XA_cp_S<k>_sardetssl_... / XF_cp_F<k>_fairssl_...)
           "cp_S1", "cp_S2", "cp_S3", "cp_S4", "cp_F1", "cp_F2", "cp_F3", "cp_F4",
           "cp_V1", "cp_V2", "cp_V3", "cp_V4",      # SSL on the ATRNet-STAR chips (run names XI_cp_V<k>_atrssl_...)
           # SSLMethods (2026-12-10): 5 = LeJEPA random crops, 6 = LeJEPA brightness-placed crops, 7 = SparK random crops (same run-name rules as rows 1-4)
           *(f"cp_{p}{k}" for p in "SFV" for k in "567"))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--method", required=True, choices=METHODS, help="which SARDet SSL method produced the backbone")
    ap.add_argument("--backbone", type=Path, help="exported SSL backbone (backbone_epoch<N>.pth); not for --method imagenet")
    ap.add_argument("--train-csv", help="labeled_set_1pct.csv / labeled_set_10pct.csv (default labeled_set.csv = 3 %%)")
    ap.add_argument("--smoke", action="store_true", help="a few images per class, 2 epochs; pipeline check only")
    ap.add_argument("--device", help='override train.device: "cuda", "cpu" or "auto"')
    args = ap.parse_args()
    if (args.method == "imagenet") != (args.backbone is None):
        raise SystemExit("give --backbone for every method except imagenet")
    if args.backbone is not None and not args.backbone.exists():
        raise SystemExit(f"backbone file not found: {args.backbone}")
    cfg = json.loads((HERE / "config_finetune.json").read_text(encoding="utf-8"))
    cfg["run_name"] = cfg["run_name"].replace("METHOD", args.method)
    if args.method == "imagenet":
        cfg["run_name"] = "XN_imagenet_mobilenetv2"
        cfg["init"] = {"type": "imagenet", "backbone_checkpoint": None}
        cfg["cross_dataset"] = {"ssl_dataset": "none", "downstream_dataset": "ATRNet-STAR SOC-40", "arm": "no SSL, same script as every SSL row", "ssl_method": "none"}
    else:
        cfg["init"] = {"type": "backbone_checkpoint", "backbone_checkpoint": str(args.backbone.resolve())}
    if args.method.startswith("atr_"):       # arm I: the SSL pool is ATRNet's own (in-domain), run names XI_<method>_atrssl_...
        cfg["run_name"] = cfg["run_name"].replace("XA_atr_", "XI_").replace("_sardetssl_", "_atrssl_")
        cfg["cross_dataset"] = {"ssl_dataset": "ATRNet-STAR SOC-40 train (the split's SSL pool)", "downstream_dataset": "ATRNet-STAR SOC-40",
                                "arm": "I (in-domain: RegionSSL engine on the ATRNet pool)", "ssl_method": args.method}
    elif args.method.startswith("fair_"):    # arm F: SSL on the FAIR-CSAR tiles (FAIR_chips study), run names XF_<method>_fairssl_...
        cfg["run_name"] = cfg["run_name"].replace("XA_fair_", "XF_").replace("_sardetssl_", "_fairssl_")
        cfg["cross_dataset"] = {"ssl_dataset": "FAIR-CSAR-V1.0 SL trainval tiles (FAIR_chips pool fair_tiles, 500 epochs)", "downstream_dataset": "ATRNet-STAR SOC-40",
                                "arm": "F (SSL on FAIR-CSAR scenes, a second scene archive)", "ssl_method": args.method}
    elif args.method.startswith("cp_"):      # CropPlacement rows: S = SSL on SARDet-100K, F = SSL on the FAIR-CSAR tiles, V = SSL on the ATRNet-STAR chips
        fair = args.method.startswith("cp_F")
        if fair:
            cfg["run_name"] = cfg["run_name"].replace("XA_cp_", "XF_cp_").replace("_sardetssl_", "_fairssl_")
        if args.method.startswith("cp_V"):
            cfg["run_name"] = cfg["run_name"].replace("XA_cp_", "XI_cp_").replace("_sardetssl_", "_atrssl_")
        cfg["cross_dataset"] = {"ssl_dataset": ("FAIR-CSAR-V1.0 SL trainval tiles (500 epochs)" if fair else "ATRNet-STAR SOC-40 train (the split's SSL pool, 144 epochs)"
                                                if args.method.startswith("cp_V") else "SARDet-100K official train scenes (100 epochs)"),
                                "downstream_dataset": "ATRNet-STAR SOC-40", "ssl_method": args.method,
                                "arm": {"5": "SSLMethods (LeJEPA, published crop recipe, random crop positions)",
                                        "6": "SSLMethods (LeJEPA, published crop recipe, crops placed on brightness spots)",
                                        "7": "SSLMethods (SparK, published crop recipe, random crop positions)"}.get(
                                            args.method[-1], "CropPlacement (published DINO, only the crop positions differ)")}
    elif args.method.startswith("dino_"):    # PoolComposition: plain DINO on a fixed subset of the SARDet pool (run names XA_dino_<subset>_sardetssl_...)
        subset = args.method.removeprefix("dino_")
        cfg["cross_dataset"] = {"ssl_dataset": f"SARDet-100K, {subset} subset only (PoolComposition/data/pool_{subset}.csv, matched steps)",
                                "downstream_dataset": "ATRNet-STAR SOC-40", "arm": "A (SARDet SSL, pool subset)", "ssl_method": args.method}
    elif args.method != "imagenet":
        cfg["cross_dataset"] = {"ssl_dataset": "SARDet-100K", "downstream_dataset": "ATRNet-STAR SOC-40", "arm": "A (SARDet SSL as run)",
                                "ssl_method": args.method}
    if args.device:
        cfg["train"]["device"] = args.device
    if args.train_csv:
        cfg["data"]["train_csv"] = args.train_csv
        cfg["run_name"] += "_" + Path(args.train_csv).stem
    out_root = HERE / "outputs" / ("smoke" if args.smoke else "finetune")
    run_dir = train_supervised.run(cfg, smoke=args.smoke, output_root=out_root)
    print(f"\nscore it with:\n  python {DINO_DIR.relative_to(REPO) / 'evaluate.py'} --run \"{run_dir}\" --split validation\n"
          f"  python {DINO_DIR.relative_to(REPO) / 'evaluate.py'} --run \"{run_dir}\" --split test")


if __name__ == "__main__":
    main()
