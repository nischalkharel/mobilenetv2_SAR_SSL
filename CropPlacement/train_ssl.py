"""SSL runs S1-S4 / F1-F4: published DINO, unchanged, where only the placement of its crops differs.

    python CropPlacement/train_ssl.py --config CropPlacement/configs/S1_dino_sardet.json            # full run
    python CropPlacement/train_ssl.py --config CropPlacement/configs/S2_brightness_sardet.json --smoke   # 48 pictures, 2 epochs
    python CropPlacement/train_ssl.py --resume <run folder>

Training core = the RegionSSL engine with RegionDINO in "scene" mode, i.e. DINO: MobileNetV2 student from ImageNet,
EMA teacher, DINO head and loss, teacher on the 2 global crops, student on all 10, AdamW + cosine schedules, exact
resume, teacher backbone exported in the shared format. The only thing this file adds is the data: crop_data.py's
published multi-crop with placement random (S1 / F1) or spots (S2-S4 / F2-F4, spot file from make_spots.py).
Run folders: CropPlacement/outputs/ssl/<stamp>_<run_name>_split<s>_seed<s-1>/  (split from $SAR_SPLIT, seed = split - 1)
"""
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO / "RegionSSL"))
sys.path.insert(0, str(REPO / "SARDet"))
from rssl import region_engine  # noqa: E402
from rssl.regiondino import RegionDINOMethod  # noqa: E402

from crop_data import PlacedCropDataset  # noqa: E402
from pictures import get_pool  # noqa: E402
from spots import SpotStore  # noqa: E402

CROP_KEYS = ("placement", "spots_file", "global_crops_scale", "local_crops_scale", "crop_ratio", "global_crop_size",
             "local_crop_size", "spot_offset_range")


def spots_path(name):
    """A config names the spot file by its file name; it lives in $CROPPLACEMENT_SPOTS_DIR (default outputs/spots)."""
    return Path(os.environ.get("CROPPLACEMENT_SPOTS_DIR", HERE / "outputs" / "spots")) / name


class PlacedDINOMethod(RegionDINOMethod):
    name = "dino_published_placed"
    mode = "scene"

    def make_dataset(self, rows, args, smoke):
        pool = get_pool(self.pool_name)
        crop = {k: getattr(args, k, None) for k in CROP_KEYS}
        store = None
        if crop["placement"] == "spots":
            store = SpotStore(spots_path(crop["spots_file"]))
            cov = store.coverage([r["file_name"] for r in rows])
            if cov["pool_images_missing"]:
                raise FileNotFoundError(f"{cov['pool_images_missing']} of {len(rows)} pictures have no entry in {store.path}: "
                                        "run make_spots.py over the whole pool first")
        ds = PlacedCropDataset(rows, pool, self.scene_plan(args), crop, store, seed=args.seed)
        self.store, self.n_scene, self.n_obj_slots, self.K = None, ds.views_per_image, 0, 0
        ds.manifest_info = {"pool": pool.name, "placement": crop["placement"], "sha256": store.sha256 if store else None,
                            "spot_file": str(store.path) if store else None,
                            "spot_file_summary": str(store.path.with_name(store.path.stem + "_summary.json")) if store else None,
                            "crop_recipe": ds.plan_description()}
        return ds

    def describe(self, args):
        return (f"  crops         : published DINO multi-crop, 2 x {args.global_crop_size} px (area {args.global_crops_scale}) + "
                f"{args.local_crops_number} x {args.local_crop_size} px (area {args.local_crops_scale}), ratio {args.crop_ratio}, "
                f"placement {args.placement}{' (' + args.spots_file + ')' if args.placement == 'spots' else ''}; pool {self.pool_name}\n"
                + super().describe(args).split("\n", 1)[1])


if __name__ == "__main__":
    region_engine.cli(PlacedDINOMethod, HERE)
