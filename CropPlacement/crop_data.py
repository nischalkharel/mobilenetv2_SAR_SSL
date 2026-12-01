"""Published DINO's multi-crop, with ONE optional change: where each crop is placed.

Published DINO (github.com/facebookresearch/dino, main_dino.py, DataAugmentationDINO) cuts from the picture itself:
    2 global crops  RandomResizedCrop(224, scale=(0.4, 1.0), ratio=(3/4, 4/3), bicubic)   -> teacher and student
    8 local crops   RandomResizedCrop(96,  scale=(0.05, 0.4), ratio=(3/4, 4/3), bicubic)  -> student only
RandomResizedCrop draws a crop AREA as a share of the picture and an aspect ratio (up to 10 attempts, else a centre
crop), then a position uniformly over all positions where the crop fits, crops, and resizes to the square output size.
`rrc_params` below is that algorithm line by line (torchvision.transforms.RandomResizedCrop.get_params), drawing from a
seeded Python RNG instead of torch's global RNG so that every image's crops are reproducible and resume is exact
(the engine's rule: one RNG per (seed, epoch, image)). tests.py checks the port against torchvision.

placement "random": the position is drawn exactly as published (plain DINO, rows S1 / F1).
placement "spots":  the crop SIZE is drawn exactly as published; only the position changes: one of the picture's spots
                    (spot file, at most 5) is chosen with probability proportional to its strength, and the crop is placed so
                    the spot lies in the middle part of it (offset uniform in 25-75 % of the crop's width and height), then
                    shifted inward if it would leave the picture (the spot stays inside). A picture without spots, and
                    torchvision's rare centre-crop fallback, keep the published placement.
After the crop: the augmentations of our earlier DINO runs (shared/ssl_common.json: flip 0.5, brightness / contrast 0.4
with p 0.8, Gaussian blur p 1.0 / 0.1 / 0.5 for global 1 / global 2 / local, radius 0.1-2.0, no solarization: it
inverts SAR scatterers). Grayscale pictures: DINO's saturation / hue jitter and grayscale step have nothing to act on.
"""
import math
import random

import torch
from PIL import Image
from torch.utils.data import Dataset

from rssl.region_data import augment                 # read-only: the shared flip / jitter / blur after the crop
from shared.ssl_data import load_common_config       # read-only

from pictures import load_original

DEFAULTS = {"global_crops_scale": [0.4, 1.0], "local_crops_scale": [0.05, 0.4], "crop_ratio": [3 / 4, 4 / 3],
            "global_crop_size": 224, "local_crop_size": 96, "spot_offset_range": [0.25, 0.75]}


def rrc_params(W, H, scale, ratio, rng):
    """torchvision RandomResizedCrop.get_params, ported: -> (i, j, h, w, found). found False = the centre-crop fallback."""
    area = H * W
    log_ratio = (math.log(ratio[0]), math.log(ratio[1]))
    for _ in range(10):
        target_area = area * rng.uniform(scale[0], scale[1])
        aspect_ratio = math.exp(rng.uniform(log_ratio[0], log_ratio[1]))
        w = int(round(math.sqrt(target_area * aspect_ratio)))
        h = int(round(math.sqrt(target_area / aspect_ratio)))
        if 0 < w <= W and 0 < h <= H:
            i = rng.randint(0, H - h)
            j = rng.randint(0, W - w)
            return i, j, h, w, True
    in_ratio = float(W) / float(H)
    if in_ratio < min(ratio):
        w = W
        h = int(round(w / min(ratio)))
    elif in_ratio > max(ratio):
        h = H
        w = int(round(h * max(ratio)))
    else:
        w, h = W, H
    return (H - h) // 2, (W - w) // 2, h, w, False


def place_on_spot(W, H, h, w, points, strength, offset_range, rng):
    """Top-left (i, j) of an h x w crop that holds one strength-weighted spot in its middle part; -> (i, j, spot index)."""
    k = rng.choices(range(len(points)), weights=[float(s) for s in strength], k=1)[0]
    x, y = float(points[k][0]), float(points[k][1])
    j = int(round(x - rng.uniform(*offset_range) * w))
    i = int(round(y - rng.uniform(*offset_range) * h))
    return min(max(i, 0), H - h), min(max(j, 0), W - w), k


class PlacedCropDataset(Dataset):
    """One picture -> 2 global + 8 local uint8 crops (1, S, S), returned in the RegionSSL engine's batch layout
    ((scene crops, no object crops, meta), index). meta = (number of spots used, 1 if this picture fell back to random)."""

    def __init__(self, rows, pool, plan, crop_cfg, store=None, seed=0):
        self.rows, self.pool, self.plan, self.store, self.seed = rows, pool, plan, store, seed
        self.c = {**DEFAULTS, **{k: v for k, v in crop_cfg.items() if v is not None}}
        self.placement = crop_cfg["placement"]
        if self.placement not in ("random", "spots"):
            raise ValueError("placement must be random or spots")
        if (self.placement == "spots") != (store is not None):
            raise ValueError("placement spots needs a spot file, placement random must not have one")
        self.cfg = load_common_config()["views"]       # flip / jitter / blur settings (the zoom and size keys are unused here)
        self.epoch = 0
        self.views_per_image = sum(n for _, n, _ in plan)
        self.last_crops = []                            # (kind, i, j, h, w, spot index or -1, fallback) of the last __getitem__

    def __len__(self):
        return len(self.rows)

    def set_epoch(self, epoch):
        self.epoch = epoch

    def plan_description(self):
        return {"recipe": "published DINO multi-crop (main_dino.py)", "plan": self.plan, "placement": self.placement, **self.c}

    def view_coverage(self):
        return {"note": "crop content is measured by CropPlacement/measure_crops.py on the whole pool (exact replay), not here"}

    def __getitem__(self, idx):
        r = self.rows[idx]
        rng = random.Random(f"{self.seed}-{self.epoch}-{idx}")
        im = load_original(self.pool, r)
        W, H = im.size
        pts, st = (self.store.get(r["file_name"]) if self.store is not None else ((), ()))
        use_spots = len(pts) > 0
        views, crops = [], []
        for kind, count, blur_p in self.plan:
            out = self.c[f"{kind}_crop_size"]
            scale = self.c[f"{kind}_crops_scale"]
            for _ in range(count):
                i, j, h, w, found = rrc_params(W, H, scale, self.c["crop_ratio"], rng)
                k = -1
                if use_spots and found:
                    i, j, k = place_on_spot(W, H, h, w, pts, st, self.c["spot_offset_range"], rng)
                v = im.crop((j, i, j + w, i + h)).resize((out, out), Image.BICUBIC)
                views.append(augment(v, out, self.cfg, blur_p, rng))
                crops.append((kind, i, j, h, w, k, not found))
        self.last_crops = crops
        meta = torch.tensor([len(pts), int(self.placement == "spots" and not use_spots)], dtype=torch.long)
        return (views, [], meta), idx
