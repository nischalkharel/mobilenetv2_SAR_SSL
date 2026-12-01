"""Pool pictures at their ORIGINAL size (published DINO crops the picture itself; no 512-px resizing step).

SARDet-100K: the source JPG/PNG as stored (224 to 1000 px). FAIR-CSAR tiles: the native 512-px tile at 1 m (the pool's
load() already returns it unscaled). Annotation boxes are converted to the same original pixels; they are read only by
the measurement script, never by training.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
for p in (REPO / "RegionSSL", REPO / "SARDet"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))
from rssl import pools  # noqa: E402


def get_pool(name):
    if name not in ("sardet", "fair_tiles"):
        raise ValueError(f"pool must be sardet or fair_tiles, got {name!r}")
    return pools.get(name)


def frame_scale(pool, row) -> float:
    """Factor from original pixels to the pool's working frame (where pool.gt_boxes and the old region files live)."""
    if pool.name == "sardet":
        w, h = int(row["width"]), int(row["height"])
        return min(512 / min(w, h), 512 / max(w, h))
    return 1.0


def load_original(pool, row) -> Image.Image:
    if pool.name == "sardet":
        from shared import paths
        with Image.open(paths.image_path(row["official_split"], row["file_name"])) as im:
            return im.convert("L")
    return pool.load(row)


def gt_boxes_original(pool, row) -> np.ndarray:
    """Annotated boxes (x1, y1, x2, y2) in original pixels. DIAGNOSTIC ONLY."""
    return pool.gt_boxes(row).reshape(-1, 4) / frame_scale(pool, row)
