"""DINO on MobileViT-XS: the same DINO runs as the MobileNetV2 ones, with only the network exchanged.

    python MobileViT_DINO/train_ssl.py --config MobileViT_DINO/configs/S1_dino_sardet.json            # full run (CRC)
    python MobileViT_DINO/train_ssl.py --config MobileViT_DINO/configs/S2_brightness_sardet.json --smoke   # 48 pictures, 2 epochs
    python MobileViT_DINO/train_ssl.py --resume <run folder>

What is the same code as the MobileNetV2 runs (imported from its folders, never edited):
    the pictures and the crops        CropPlacement/crop_data.py: original DINO crops (2 large 224 px + 8 small 96 px),
                                      placed at random or on the bright spots of CropPlacement/outputs/spots/
    the DINO method                   SARDet/DINO_SARDet/dino.py: head, loss, centering, schedules (copied from the DINO repository)
                                      RegionSSL/rssl/regiondino.py: student + slowly averaged teacher, AdamW, one training epoch
    the run machinery                 RegionSSL/rssl/region_engine.py: records, checkpoint each epoch, exact resume, export
What differs: the network. The method and the engine were written when there was one network and refer to it by three
names. This file points those three names at MobileViT_DINO/backbone.py, and nothing else:
    regiondino.MobileNetV2Backbone          the network DINO builds for the student and the teacher
    region_engine.export_backbone           how the trained network is saved at the end
    region_engine.imagenet_weights_record   which starting file the run writes into its records
The swap happens inside this process only; the MobileNetV2 scripts never see it.

Run folders: MobileViT_DINO/outputs/ssl/<stamp>_<run_name>_split<s>_seed<s-1>/  (repeat from $SAR_SPLIT, seed = repeat - 1)
The exported file is the TEACHER's backbone after the last epoch, as in every DINO run of this project.
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))
import backbone as B  # noqa: E402  this folder's model file


def _load(name, path):
    """Import a script from another folder under its own name (that folder also has a train_ssl.py)."""
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# CropPlacement/train_ssl.py: the DINO method with original crops and optional bright-spot placement. Importing it also
# puts RegionSSL/, SARDet/ and CropPlacement/ on the import path (read-only use).
cp = _load("cropplacement_train_ssl", REPO / "CropPlacement" / "train_ssl.py")
from rssl import region_engine, regiondino  # noqa: E402

# ---- the only change: which network ------------------------------------------------------------------------------------
regiondino.MobileNetV2Backbone = B.Backbone
region_engine.export_backbone = B.export_backbone
region_engine.imagenet_weights_record = B.imagenet_weights_record


class DINOOnThisModel(cp.PlacedDINOMethod):
    name = "dino_published_placed_" + B.ARCH

    def __init__(self, args):
        if getattr(args, "architecture", None) != B.ARCH:      # a config of another folder must not run here by mistake
            raise ValueError(f"this folder trains {B.ARCH}; the config says architecture = {getattr(args, 'architecture', None)!r}")
        super().__init__(args)

    def build(self, args, rows, n_steps, device):
        super().build(args, rows, n_steps, device)             # RegionDINOMethod.build, unchanged
        for net in (self.student.backbone, self.teacher.backbone):
            if not isinstance(net, B.Backbone):
                raise RuntimeError("the network swap did not take effect; refusing to train another model")

    def describe(self, args):
        n = sum(p.numel() for p in self.student.backbone.features.parameters())
        return (f"  network       : {B.TITLE} ({n:,} backbone parameters, {B.FEATURE_DIM} features), start: {B.IMAGENET_NAME}\n"
                + super().describe(args))


if __name__ == "__main__":
    region_engine.cli(DINOOnThisModel, HERE)
