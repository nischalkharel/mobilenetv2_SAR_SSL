"""RegionDINO object-only with regions from DINOSAR's ratio-gradient content map, SARDet-100K pool. See DESIGN.md.

    python GradientRegions/train_ssl.py                       # full run, config_ssl.json, region file outputs/regions_sardet/regions.npz
    python GradientRegions/train_ssl.py --config GradientRegions/config_ssl_random.json   # the gradient-size random control
    python GradientRegions/train_ssl.py --smoke               # 48 images, 2 epochs (needs outputs/regions_sardet/regions_smoke.npz: make_regions.py --smoke)
    python GradientRegions/train_ssl.py --resume <run folder>
    CRC: cd SARDet && sbatch --job-name=rog_s1 crc/ssl.sbatch ../GradientRegions 1 config_ssl.json

The only difference from RegionSSL/RegionDINO_object/train_ssl.py is where the region file comes from: this script
points REGIONSSL_REGIONS_DIR at GradientRegions/outputs/regions_sardet unless the variable is already set, then runs
the same object-only method. Run folders: GradientRegions/outputs/ssl/<stamp>_regiondino_o_gradient[_random]_ssl_mobilenetv2_split<s>_seed<s-1>/
"""
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _regions_dir_from_config(argv):
    """A config (or a resumed run's config.json) may name "regions_dir" (relative to the repository root), as the ATRNet-STAR
    configs do (grid fill 2026-11-29); it then wins over the default folder. Read before rssl is imported (the pools read
    REGIONSSL_REGIONS_DIR at import)."""
    import argparse
    import json
    pre = argparse.ArgumentParser(add_help=False)
    pre.add_argument("--config"); pre.add_argument("--resume")
    a, _ = pre.parse_known_args(argv)
    p = Path(a.config) if a.config else Path(a.resume) / "config.json" if a.resume else None
    if p and p.exists():
        rd = json.loads(p.read_text(encoding="utf-8")).get("regions_dir")
        if rd:
            os.environ["REGIONSSL_REGIONS_DIR"] = str((HERE.parent / rd).resolve())


_regions_dir_from_config(sys.argv[1:])
os.environ.setdefault("REGIONSSL_REGIONS_DIR", str(HERE / "outputs" / "regions_sardet"))
sys.path.insert(0, str(HERE.parent / "RegionSSL"))
from rssl import region_engine  # noqa: E402
from rssl.regiondino import RegionDINOMethod  # noqa: E402


class GradientRegionMethod(RegionDINOMethod):
    name = "regiondino_object"
    mode = "object"


if __name__ == "__main__":
    print(f"region file folder: {os.environ['REGIONSSL_REGIONS_DIR']}", flush=True)
    region_engine.cli(GradientRegionMethod, HERE)
