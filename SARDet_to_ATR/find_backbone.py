"""Print the path of the SSL backbone (SARDet pool, or the ATRNet pool for the atr_* methods) to use for one method and one ATRNet split.

    python SARDet_to_ATR/find_backbone.py dino 2      ->  SARDet/DINO_SARDet/outputs/ssl/<run>_split2_seed1/backbone_epoch100.pth

Pairing rule (fixed in advance): ATRNet split s uses the SARDet SSL run of split s, i.e. SSL seed s - 1. The
SARDet SSL pool is the same for all three runs, so the three pairs vary the SSL seed and the ATRNet labeled
draw together, exactly as the A1/A2/A3 rows did (one SSL run per split). The newest COMPLETED run is used; its
file SHA-256 is recorded by the fine-tune in run_info.json (init.sha256).
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
FOLDERS = {"dino": ("SARDet/DINO_SARDet", "dino_ssl_mobilenetv2"), "lejepa": ("SARDet/LeJEPA_SARDet", "lejepa_ssl_mobilenetv2"),
           "spark": ("SARDet/SparK_SARDet", "spark_ssl_mobilenetv2"),
           # RegionDINO (RegionSSL study): scene + object, object only, and their random-window controls
           "regiondino_so": ("RegionSSL/RegionDINO_scene_object", "regiondino_so_ssl_mobilenetv2"),
           "regiondino_so_random": ("RegionSSL/RegionDINO_scene_object", "regiondino_so_random_ssl_mobilenetv2"),
           "regiondino_o": ("RegionSSL/RegionDINO_object", "regiondino_o_ssl_mobilenetv2"),
           "regiondino_o_random": ("RegionSSL/RegionDINO_object", "regiondino_o_random_ssl_mobilenetv2"),
           # ViewScale sweep (ViewScale/): DINO on random square windows of one fixed extent, SARDet pool
           **{f"viewscale_e{e}": ("ViewScale", f"viewscale_e{e}_ssl_mobilenetv2") for e in (32, 64, 128, 256, 512)},
           # TeacherRegions: regions proposed by the frozen SARMAE teacher, and the size-matched random control
           "regiondino_o_teacher": ("TeacherRegions", "regiondino_o_teacher_ssl_mobilenetv2"),
           "regiondino_o_teacher_random": ("TeacherRegions", "regiondino_o_teacher_random_ssl_mobilenetv2"),
           # GradientRegions: regions from DINOSAR's ratio-gradient content map, and the size-matched random control
           "regiondino_o_gradient": ("GradientRegions", "regiondino_o_gradient_ssl_mobilenetv2"),
           "regiondino_o_gradient_random": ("GradientRegions", "regiondino_o_gradient_random_ssl_mobilenetv2"),
           # PoolComposition: plain DINO (suite recipe) on fixed subsets of the SARDet pool, matched steps (land / sea by source; dense / sparse by bright area)
           **{f"dino_{s}": ("PoolComposition", f"dino_{s}_ssl_mobilenetv2") for s in ("land", "sea", "dense", "sparse", "random")},
           # FAIR_chips study: the same engine on the FAIR-CSAR pools (tiles = native 2 x 2 tiles, down = downsampled slices);
           # fair_dino = plain DINO of that engine (paired reference), fair_ro = object-only, fair_ror = its random control
           **{f"fair_{m}_{arm}": ("FAIR_chips", f"fair_{m}_{arm}_ssl_mobilenetv2") for arm in ("tiles", "down") for m in ("dino", "ro", "ror")},
           # the 500-epoch tiles runs (matched steps); fair_rot = teacher (SARMAE) regions, fair_rotr = teacher-size random control
           **{f"fair_{m}_tiles500": ("FAIR_chips", f"fair_{m}_tiles500_ssl_mobilenetv2") for m in ("dino", "ro", "ror", "rot", "rotr", "rog", "rogr")},
           # grid fill (2026-11-29): LeJEPA and SparK on the same FAIR-CSAR tiles pool and engine as fair_dino_tiles500
           **{f"fair_{m}_tiles500": ("FAIR_chips", f"fair_{m}_tiles500_ssl_mobilenetv2") for m in ("lejepa", "spark")},
           # grid fill (2026-11-29): the two finders on the ATRNet-STAR pool (same recipe as atr_regiondino_o), and their size-matched controls
           "atr_regiondino_o_teacher": ("TeacherRegions", "regiondino_o_teacher_atr_ssl_mobilenetv2"),
           "atr_regiondino_o_teacher_random": ("TeacherRegions", "regiondino_o_teacher_atr_random_ssl_mobilenetv2"),
           "atr_regiondino_o_gradient": ("GradientRegions", "regiondino_o_gradient_atr_ssl_mobilenetv2"),
           "atr_regiondino_o_gradient_random": ("GradientRegions", "regiondino_o_gradient_atr_random_ssl_mobilenetv2"),
           # CropPlacement (2026-12-02): published DINO, only the crop positions differ; S = SARDet-100K (100 epochs), F = FAIR-CSAR tiles (500 epochs)
           **{f"cp_{r}": ("CropPlacement", f"{r}_{m}_ssl_mobilenetv2") for r, m in (
               ("S1", "dino_sardet"), ("S2", "brightness_sardet"), ("S3", "sarmae_sardet"), ("S4", "dinosar_sardet"),
               ("F1", "dino_fair_tiles"), ("F2", "brightness_fair_tiles"), ("F3", "sarmae_fair_tiles"), ("F4", "dinosar_fair_tiles"),
               ("V1", "dino_atrnet"), ("V2", "brightness_atrnet"), ("V3", "sarmae_atrnet"), ("V4", "dinosar_atrnet"))},   # V = ATRNet-STAR chips (144 epochs)
           # SSLMethods (2026-12-10): LeJEPA and SparK with their published crop recipes, same pictures and steps as cp_<S|F|V>1-4;
           # 5 = LeJEPA random crops, 6 = LeJEPA crops on brightness spots, 7 = SparK random crops
           **{f"cp_{p}{k}": ("SSLMethods", f"{p}{k}_{m}_{pool}_ssl_mobilenetv2") for p, pool in (("S", "sardet"), ("F", "fair_tiles"), ("V", "atrnet"))
              for k, m in ((5, "lejepa"), (6, "lejepa_brightness"), (7, "spark"))},
           # arm I: the same engine on the ATRNet-STAR SSL pool (in-domain); atr_dino = plain DINO of that engine, the paired reference
           "atr_dino": ("RegionSSL/DINO_reference", "dino_suite_atr_ssl_mobilenetv2"),
           "atr_regiondino_so": ("RegionSSL/RegionDINO_scene_object", "regiondino_so_atr_ssl_mobilenetv2"),
           "atr_regiondino_so_random": ("RegionSSL/RegionDINO_scene_object", "regiondino_so_atr_random_ssl_mobilenetv2"),
           "atr_regiondino_o": ("RegionSSL/RegionDINO_object", "regiondino_o_atr_ssl_mobilenetv2"),
           "atr_regiondino_o_random": ("RegionSSL/RegionDINO_object", "regiondino_o_atr_random_ssl_mobilenetv2")}


# The original ATRNet-STAR SSL backbones (A1 DINO, A2 LeJEPA, A3 SparK): older run naming (no _split1 suffix, seed 0 for
# every split), so they are pinned to the exact files the A1/A2/A3 ATRNet fine-tunes used (their run_info.json), not searched.
PINNED = {
    "atr_a_dino": {1: "Experiments/mobileNetv2_DINO/outputs/ssl/20261018-192425_A1_dino_ssl_mobilenetv2_seed0/backbone_teacher_epoch100.pth",
                   2: "Experiments/mobileNetv2_DINO/outputs/ssl/20261028-170414_A1_dino_ssl_mobilenetv2_split2_seed0/backbone_teacher_epoch100.pth",
                   3: "Experiments/mobileNetv2_DINO/outputs/ssl/20261028-190646_A1_dino_ssl_mobilenetv2_split3_seed0/backbone_teacher_epoch100.pth"},
    "atr_a_lejepa": {1: "Experiments/mobileNetv2_LeJEPA/outputs/ssl/20261018-200757_A2_lejepa_ssl_mobilenetv2_seed0/backbone_epoch100.pth",
                     2: "Experiments/mobileNetv2_LeJEPA/outputs/ssl/20261028-170313_A2_lejepa_ssl_mobilenetv2_split2_seed0/backbone_epoch100.pth",
                     3: "Experiments/mobileNetv2_LeJEPA/outputs/ssl/20261028-195146_A2_lejepa_ssl_mobilenetv2_split3_seed0/backbone_epoch100.pth"},
    "atr_a_spark": {1: "Experiments/mobileNetv2_SparK/outputs/ssl/20261027-153237_A3_spark_ssl_mobilenetv2_seed0/backbone_epoch100.pth",
                    2: "Experiments/mobileNetv2_SparK/outputs/ssl/20261028-170302_A3_spark_ssl_mobilenetv2_split2_seed0/backbone_epoch100.pth",
                    3: "Experiments/mobileNetv2_SparK/outputs/ssl/20261028-205550_A3_spark_ssl_mobilenetv2_split3_seed0/backbone_epoch100.pth"},
}


def find(method: str, split: int) -> Path:
    if method in PINNED:
        file = REPO / PINNED[method][split]
        if not file.exists():
            raise SystemExit(f"pinned backbone for {method} split {split} not found: {file}")
        return file
    folder, run_name = FOLDERS[method]
    pattern = f"*_{run_name}_split{split}_seed{split - 1}"
    runs = sorted((REPO / folder / "outputs" / "ssl").glob(pattern), reverse=True)
    for run in runs:
        info = json.loads((run / "run_info.json").read_text(encoding="utf-8"))
        file = run / f"backbone_epoch{info['config']['common']['epochs']}.pth"
        if info.get("status") == "completed" and file.exists():
            return file
    raise SystemExit(f"no completed SARDet SSL run with an exported backbone for {method} split {split} ({pattern})")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in (*FOLDERS, *PINNED) or sys.argv[2] not in ("1", "2", "3"):
        raise SystemExit(f"usage: find_backbone.py {'|'.join((*FOLDERS, *PINNED))} 1|2|3")
    print(find(sys.argv[1], int(sys.argv[2])))
