"""FAIR-CSAR pictures with boxes for the detector: the same 512-px tiles at 1 m that the SSL runs saw.

A FAIR-CSAR slice is 1024 x 1024 px; the SSL pool is its 2 x 2 tiles with duplicates removed (FAIR_chips/data/ssl_tiles.csv,
19,036 tiles). Here a tile of a labeled slice becomes one detection picture, so with every slice labeled the detector
trains on exactly the SSL pictures, now with their boxes.

Boxes: the slice's own annotation file (FAIR_chips/fair_annotations.objects). FAIR-CSAR boxes are oriented; the detector
of this repository predicts upright boxes, so each object's upright extent (x0, y0, x1, y1 of its four corners) is used.
An object belongs to a tile when at least half of that extent lies inside the tile; the box is cut at the tile edge.
Labels are class index + 1 (0 = background), as in SARDet/shared/coco_data.py. A tile may hold no object.
"""
import csv
import random
import sys
from functools import lru_cache
from pathlib import Path

import torch
from PIL import Image
from torch.utils.data import Dataset

sys.path.insert(0, str(Path(__file__).resolve().parent))
import study  # noqa: E402

study.add_code_paths()
import fair_annotations as fa  # noqa: E402  FAIR_chips/fair_annotations.py
import fair_paths as fp  # noqa: E402  FAIR_chips/fair_paths.py

TILE = 512
MIN_INSIDE = 0.5          # an object counts for a tile when at least this share of its upright extent is inside
MIN_SIDE = 2.0            # px; a cut box thinner than this is dropped


def pool_tiles(slice_names) -> list:
    """[(slice, tile index 0..3)]: the unique SSL tiles (ssl_tiles.csv) that belong to the given slices, in file order."""
    keep = set(slice_names)
    with open(fp.SSL_TILES_CSV, newline="", encoding="utf-8") as f:
        return [(t["slice"], int(t["tile"])) for t in csv.DictReader(f) if t["slice"] in keep]


def all_tiles(slice_names) -> list:
    """All four tiles of every given slice (used for the selection slices, which are not in the SSL pool)."""
    return [(s, k) for s in sorted(slice_names) for k in range(4)]


def select_slices() -> list:
    with open(fp.SELECT_CSV, newline="", encoding="utf-8") as f:
        return [r["slice"] for r in csv.DictReader(f)]


@lru_cache(maxsize=None)       # small text files; every slice is read once
def _objects(split: str, slice_name: str) -> tuple:
    return tuple(fa.objects(split, slice_name))


def tile_boxes(split: str, slice_name: str, k: int):
    """Boxes (N, 4) xyxy in tile pixels and labels (N,) of one tile."""
    ox, oy = (k % 2) * TILE, (k // 2) * TILE
    boxes, labels = [], []
    for o in _objects(split, slice_name):
        x0, y0, x1, y1 = max(o["x0"], ox), max(o["y0"], oy), min(o["x1"], ox + TILE), min(o["y1"], oy + TILE)
        full = max(o["x1"] - o["x0"], 1e-6) * max(o["y1"] - o["y0"], 1e-6)
        if x1 - x0 < MIN_SIDE or y1 - y0 < MIN_SIDE or (x1 - x0) * (y1 - y0) < MIN_INSIDE * full:
            continue
        boxes.append([x0 - ox, y0 - oy, x1 - ox, y1 - oy])
        labels.append(o["label"] + 1)
    return torch.tensor(boxes, dtype=torch.float32).reshape(-1, 4), torch.tensor(labels, dtype=torch.int64)


class TileDetection(Dataset):
    """(image, target) per tile, the interface of SARDet/shared/coco_data.DetectionDataset (so the suite's training
    loop and run_detector work unchanged). image: (3, 512, 512) float in [0, 1], the SAR channel three times."""

    def __init__(self, tiles, split: str = "trainval", train: bool = False, hflip_p: float = 0.5, seed: int = 0):
        self.tiles, self.split = list(tiles), split
        self.file_names = [f"{s}#{k}" for s, k in self.tiles]
        self.train, self.hflip_p, self.seed = train, hflip_p, seed

    def __len__(self):
        return len(self.tiles)

    def __getitem__(self, i):
        slice_name, k = self.tiles[i]
        ox, oy = (k % 2) * TILE, (k // 2) * TILE
        with Image.open(fp.png_path(self.split, slice_name)) as im:
            if im.size != (fp.SLICE_SIZE, fp.SLICE_SIZE):
                raise ValueError(f"{slice_name}: slice is {im.size}, expected {fp.SLICE_SIZE} px")
            gray = im.convert("L").crop((ox, oy, ox + TILE, oy + TILE))
            t = torch.frombuffer(bytearray(gray.tobytes()), dtype=torch.uint8).view(TILE, TILE)
        img = t.unsqueeze(0).expand(3, -1, -1).float().div_(255.0)
        boxes, labels = tile_boxes(self.split, slice_name, k)
        if self.train and self.hflip_p > 0:
            rng = random.Random(hash((self.seed, i)))          # depends only on (seed, epoch, index), as in the suite
            if rng.random() < self.hflip_p:
                img = img.flip(-1)
                boxes = boxes.clone()
                boxes[:, [0, 2]] = TILE - boxes[:, [2, 0]]
        return img, {"boxes": boxes, "labels": labels, "image_id": i}

    def set_epoch(self, epoch: int):
        self.seed = (self.seed * 1000003 + epoch) & 0xFFFFFFFF

    def count_boxes(self) -> int:
        return sum(len(tile_boxes(self.split, s, k)[1]) for s, k in self.tiles)


def coco_ground_truth(dataset: TileDetection):
    """pycocotools COCO object holding the boxes of every tile of the dataset (image id = position in the dataset)."""
    import contextlib
    import io

    from pycocotools.coco import COCO
    images, anns = [], []
    for i, (s, k) in enumerate(dataset.tiles):
        images.append({"id": i, "file_name": dataset.file_names[i], "width": TILE, "height": TILE})
        boxes, labels = tile_boxes(dataset.split, s, k)
        for (x0, y0, x1, y1), lab in zip(boxes.tolist(), labels.tolist()):
            anns.append({"id": len(anns) + 1, "image_id": i, "category_id": lab - 1, "bbox": [x0, y0, x1 - x0, y1 - y0],
                         "area": (x1 - x0) * (y1 - y0), "iscrowd": 0})
    coco = COCO()
    coco.dataset = {"images": images, "annotations": anns, "categories": [{"id": j, "name": c} for j, c in enumerate(fp.CLASS_NAMES)]}
    with contextlib.redirect_stdout(io.StringIO()):
        coco.createIndex()
    return coco
