"""Clean LeJEPA and SparK runs: each method with its published crop recipe, cut from the original picture, in the same
engine, on the same pictures and for the same number of steps as the clean DINO runs (CropPlacement rows 1-4).

    python SSLMethods/train_ssl.py --config SSLMethods/configs/S5_lejepa_sardet.json            # full run (CRC)
    python SSLMethods/train_ssl.py --config SSLMethods/configs/S7_spark_sardet.json --smoke     # 48 pictures, 2 epochs
    python SSLMethods/train_ssl.py --resume <run folder>

Rows (S = SSL on SARDet-100K, F = FAIR-CSAR tiles, V = ATRNet-STAR chips; rows 1-4 are the DINO rows of CropPlacement):
    5  LeJEPA, random crop positions        8 crops of 30-100 % of the picture's area, resized to 224 px
    6  LeJEPA, crops placed on brightness spots (the same spot files as DINO row 2; only the positions change)
    7  SparK, random crop positions         1 crop of 67-100 % of the picture's area, resized to 224 px, flip only

What is reused unchanged:
    the methods      SARDet/LeJEPA_SARDet and SARDet/SparK_SARDet train_ssl.py (network, loss, optimizer, schedule, export),
                     through FAIR_chips/scene_ssl_methods.py, which runs them in the RegionSSL engine on any pool
    the crops        CropPlacement/crop_data.py PlacedCropDataset: torchvision's RandomResizedCrop on the ORIGINAL picture
                     (no 512-px step), placement "random" or "spots"; here with each method's own number of crops and area
    the engine       RegionSSL/rssl/region_engine.py (records, exact resume, export of the final-epoch backbone)
The only new code is make_dataset below: it hands the method's view plan and the config's crop settings to
PlacedCropDataset, and applies the run's flip / jitter settings (SparK's published recipe has no brightness jitter).
Run folders: SSLMethods/outputs/ssl/<stamp>_<run_name>_split<s>_seed<s-1>/  (split from $SAR_SPLIT, seed = split - 1)
"""
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
for p in (REPO / "FAIR_chips", REPO / "CropPlacement", REPO / "SARDet", REPO / "RegionSSL"):
    sys.path.insert(0, str(p))
from rssl import region_engine  # noqa: E402

from crop_data import PlacedCropDataset  # noqa: E402  CropPlacement/crop_data.py (read-only reuse)
from pictures import get_pool  # noqa: E402            CropPlacement/pictures.py
from spots import SpotStore  # noqa: E402              CropPlacement/spots.py

CROP_KEYS = ("placement", "spots_file", "global_crops_scale", "crop_ratio", "global_crop_size", "spot_offset_range")
AUG_KEYS = ("hflip_p", "color_jitter_p", "brightness", "contrast", "blur_sigma")
METHOD_CLASS = {"lejepa_published_placed": "PlacedLeJEPA", "spark_published_placed": "PlacedSparK"}


def spots_path(name):
    """A config names its spot file by file name; the files are CropPlacement's (the ones that were measured there)."""
    return Path(os.environ.get("CROPPLACEMENT_SPOTS_DIR", REPO / "CropPlacement" / "outputs" / "spots")) / name


class MethodCropDataset(PlacedCropDataset):
    """PlacedCropDataset with this study's record of the recipe (the crop code itself is unchanged)."""

    def plan_description(self):
        return {"recipe": "the method's published crop recipe: torchvision RandomResizedCrop on the original picture "
                          "(CropPlacement/crop_data.py), all crops at the global size",
                "plan": self.plan, "placement": self.placement,
                **{k: self.c[k] for k in ("global_crops_scale", "crop_ratio", "global_crop_size", "spot_offset_range")}}


def build_dataset(rows, pool, plan, crop, aug, seed):
    """One picture -> the method's crops, cut by PlacedCropDataset. Shared with measure.py, so the measurement replays
    exactly the crops training cuts. crop: the config's "crops" section; aug: flip / jitter settings of the run."""
    if crop["placement"] not in ("random", "spots"):
        raise ValueError("placement must be random or spots")
    store = SpotStore(spots_path(crop["spots_file"])) if crop["placement"] == "spots" else None
    ds = MethodCropDataset(rows, pool, plan, {**crop, "local_crops_scale": None, "local_crop_size": None}, store, seed=seed)
    ds.cfg = {**ds.cfg, **aug}          # PlacedCropDataset reads the shared file; a run's overrides (SparK: no jitter) apply here
    return ds, store


class PlacedCrops:
    """make_dataset for a scene-only method: its own view plan, cut from the original picture, random or on spots."""

    def make_dataset(self, rows, args, smoke):
        self.pool = pool = get_pool(args.pool)
        crop = {k: getattr(args, k) for k in CROP_KEYS}
        if crop["global_crop_size"] != args.global_size:
            raise ValueError(f"crops.global_crop_size ({crop['global_crop_size']}) must equal the shared global_size ({args.global_size})")
        plan = self.view_plan(args)
        if any(kind != "global" for kind, _, _ in plan):
            raise ValueError("these methods use global views only")
        ds, store = build_dataset(rows, pool, plan, crop, {k: getattr(args, k) for k in AUG_KEYS}, args.seed)
        if store is not None:
            cov = store.coverage([r["file_name"] for r in rows])
            if cov["pool_images_missing"]:
                raise FileNotFoundError(f"{cov['pool_images_missing']} of {len(rows)} pictures have no entry in {store.path}")
        ds.manifest_info = {"pool": pool.name, "placement": crop["placement"], "sha256": store.sha256 if store else None,
                            "spot_file": str(store.path) if store else None, "crop_recipe": ds.plan_description(),
                            "augmentation_after_crop": {k: ds.cfg[k] for k in AUG_KEYS}}
        return ds


def method_class(config_path=None, resume_dir=None):
    cfg = json.loads((Path(config_path) if config_path else Path(resume_dir) / "config.json").read_text(encoding="utf-8"))
    m = cfg.get("method")
    if m not in METHOD_CLASS:
        raise SystemExit(f"config 'method' must be one of {sorted(METHOD_CLASS)}, got {m!r}")
    import scene_ssl_methods as SM          # FAIR_chips: LeJEPAMethod / SparKMethod in the RegionSSL engine (loads both methods' code)

    class PlacedLeJEPA(PlacedCrops, SM.PoolLeJEPA):
        name = "lejepa_published_placed"

    class PlacedSparK(PlacedCrops, SM.PoolSparK):
        name = "spark_published_placed"

    return {"PlacedLeJEPA": PlacedLeJEPA, "PlacedSparK": PlacedSparK}[METHOD_CLASS[m]]


if __name__ == "__main__":
    import argparse
    pre = argparse.ArgumentParser(add_help=False)
    pre.add_argument("--config"); pre.add_argument("--resume")
    a, _ = pre.parse_known_args()
    if not a.config and not a.resume:
        raise SystemExit("give --config <json> or --resume <run folder>")
    region_engine.cli(method_class(a.config, a.resume), HERE)
