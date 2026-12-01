"""Finder maps and the ONE rule that turns any map into at most 5 crop targets ("spots"), in original picture pixels.

Approved 2026-12-01 (research_notes/verification_2026-12-01/, rows S2-S4 / F2-F4). Every finder delivers a map of the
picture at its ORIGINAL size; the same spot rule then runs on every map, so the finders differ only in the map:

    brightness   the picture's own intensity                                     (CPU; label-free)
    dinosar      DINOSAR's ratio-gradient content map, GradientRegions/content_map.py, run on the original picture (CPU)
    sarmae       SARMAE ViT-B/16 last-block CLS attention, TeacherRegions/teacher_saliency.py (zoom 2), computed on the
                 512-px frame the earlier studies used and resized back to the original size (GPU)

Spot rule (fixed in advance, NOT tuned on labels; the constants below are the whole rule):
    1. smooth the map with a Gaussian of sigma 1 original pixel (single speckle grains average away)
    2. candidates = 8-connected components of the map's top 2 % pixels (the q the earlier finder studies used)
    3. size test, in ORIGINAL pixels: extent (longer side of the component's box) >= 6 px and area >= 16 px
       (the old rule's 12 px were 512-frame pixels, i.e. 6 original pixels on the 2x-enlarged 256-px pictures, and
       counted single bright speckle clumps; a 16-px area is about 4 x 4 original pixels)
    4. stand-out test (the cell-averaging CFAR idea of SAR target detection): the component's mean map value must exceed
       the mean of a surrounding ring by at least 3 ring standard deviations; ring = the component's box grown by
       max(4, extent / 2) px on each side, minus the box
    5. strength = sqrt(area) x stand-out; spots whose peak falls inside a stronger kept spot's box are dropped
    6. relative test: a spot weaker than 20 % of the picture's strongest spot is dropped ("one clear object -> just that
       one"). ADDED 2026-12-01 after looking at example pictures (with their annotation boxes drawn) of the first rule
       version: on full-resolution sea scenes (HRSID) the ship scored 378 and four water speckle clumps 17 to 22, while in
       harbor / airport scenes the weaker real spots sit at 50 to 90 % of the strongest. Not tuned on any number.
    7. keep the 5 strongest. The spot point is the component's map maximum.
A picture with no spot keeps plain DINO's random crops.

Spot file (.npz, written by make_spots.py): names (N,), offsets (N+1,), points (M, 2) x, y; boxes (M, 4) x1, y1, x2, y2;
areas (M,); standout (M,); strength (M,), all in original picture pixels; plus a summary json with the rule constants,
the map provenance and counts.
"""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy import ndimage

SMOOTH_SIGMA = 1.0
TOP_Q = 0.02
MIN_EXTENT = 6
MIN_AREA = 16
RING_MIN = 4
STANDOUT_K = 3.0
MAX_SPOTS = 5
RELATIVE_MIN = 0.2
RULE = {"smooth_sigma_px": SMOOTH_SIGMA, "top_fraction": TOP_Q, "min_extent_px": MIN_EXTENT, "min_area_px": MIN_AREA,
        "ring_px": f"max({RING_MIN}, extent / 2)", "standout_sigmas": STANDOUT_K, "max_spots": MAX_SPOTS,
        "relative_min_strength": RELATIVE_MIN,
        "strength": "sqrt(area) x standout", "point": "map maximum inside the component", "units": "original picture pixels"}


def find_spots(m: np.ndarray, k=STANDOUT_K, min_extent=MIN_EXTENT, min_area=MIN_AREA, max_spots=MAX_SPOTS):
    """map (H, W) float -> dict of arrays (points, boxes, areas, standout, strength), strongest first, at most max_spots.
    Also returns the candidate count and why candidates were dropped (for the measurement report)."""
    m = ndimage.gaussian_filter(m.astype(np.float32), SMOOTH_SIGMA)
    H, W = m.shape
    thr = np.quantile(m, 1 - TOP_Q)
    mask = m >= thr
    if thr >= m.max():                          # flat map: nothing stands out
        mask[:] = False
    lab, n = ndimage.label(mask, structure=np.ones((3, 3), bool))
    drop = {"small": 0, "weak": 0, "inside_stronger": 0, "relatively_weak": 0, "beyond_max": 0}
    cand = []
    for c, sl in enumerate(ndimage.find_objects(lab), 1):
        if sl is None:
            continue
        y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
        comp = lab[sl] == c
        area = int(comp.sum())
        ext = max(x1 - x0, y1 - y0)
        if ext < min_extent or area < min_area:
            drop["small"] += 1
            continue
        pad = max(RING_MIN, ext // 2)
        X0, Y0, X1, Y1 = max(0, x0 - pad), max(0, y0 - pad), min(W, x1 + pad), min(H, y1 + pad)
        ring = np.ones((Y1 - Y0, X1 - X0), bool)
        ring[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0] = False
        rv = m[Y0:Y1, X0:X1][ring]
        if rv.size < 8:                          # component fills the picture: no surroundings to compare with
            drop["weak"] += 1
            continue
        inside = m[sl][comp]
        z = float((inside.mean() - rv.mean()) / (rv.std() + 1e-6 * (float(m.max() - m.min()) + 1e-12)))
        if z < k:
            drop["weak"] += 1
            continue
        py, px = np.unravel_index(np.argmax(np.where(comp, m[sl], -np.inf)), comp.shape)
        cand.append((np.sqrt(area) * z, px + x0, py + y0, (x0, y0, x1, y1), area, z))
    cand.sort(key=lambda t: -t[0])
    kept = []
    for s in cand:
        if any(b[0] <= s[1] < b[2] and b[1] <= s[2] < b[3] for _, _, _, b, _, _ in kept):
            drop["inside_stronger"] += 1
            continue
        if kept and s[0] < RELATIVE_MIN * kept[0][0]:
            drop["relatively_weak"] += 1
            continue
        if len(kept) >= max_spots:
            drop["beyond_max"] += 1
            continue
        kept.append(s)
    out = {"points": np.array([[s[1], s[2]] for s in kept], np.int32).reshape(-1, 2),
           "boxes": np.array([s[3] for s in kept], np.int32).reshape(-1, 4),
           "areas": np.array([s[4] for s in kept], np.int32),
           "standout": np.array([s[5] for s in kept], np.float32),
           "strength": np.array([s[0] for s in kept], np.float32)}
    return out, {"candidates": int(n), **drop}


# ---- spot files ---------------------------------------------------------------------------------------------------
def sha256_of_file(p, chunk=1 << 20):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(chunk), b""):
            h.update(b)
    return h.hexdigest()


def save(path: Path, per_image: dict, extra: dict):
    """per_image: name -> find_spots() output. Writes path (.npz) and path_summary.json; returns the summary."""
    path.parent.mkdir(parents=True, exist_ok=True)
    names = sorted(per_image)
    counts = np.array([len(per_image[n]["points"]) for n in names], np.int64)
    offsets = np.concatenate([[0], np.cumsum(counts)])
    cat = {k: np.concatenate([per_image[n][k] for n in names]) if names else np.zeros(0)
           for k in ("points", "boxes", "areas", "standout", "strength")}
    tmp = path.with_suffix(".tmp.npz")
    np.savez_compressed(tmp, names=np.array(names), offsets=offsets, **cat)
    tmp.replace(path)
    hist = np.bincount(counts, minlength=MAX_SPOTS + 1)
    summary = {"file": path.name, "sha256": sha256_of_file(path), "images": len(names), "spots_total": int(counts.sum()),
               "images_by_spot_count": {str(i): int(hist[i]) for i in range(len(hist))},
               "spots_per_image_mean": float(counts.mean()) if len(counts) else 0.0, "rule": RULE, **extra}
    path.with_name(path.stem + "_summary.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    return summary


class SpotStore:
    """Read-only access to a spot file: get(name) -> (points (k,2), strength (k,)), both possibly empty."""

    def __init__(self, path):
        self.path = Path(path)
        d = np.load(self.path, allow_pickle=False)
        self.names = d["names"]
        self.offsets = d["offsets"]
        self.points, self.boxes, self.strength = d["points"], d["boxes"], d["strength"]
        self.areas, self.standout = d["areas"], d["standout"]
        self.index = {str(n): i for i, n in enumerate(self.names)}
        self.sha256 = sha256_of_file(self.path)

    def __contains__(self, name):
        return name in self.index

    def get(self, name):
        i = self.index[name]
        a, b = self.offsets[i], self.offsets[i + 1]
        return self.points[a:b], self.strength[a:b]

    def get_all(self, name):
        i = self.index[name]
        a, b = self.offsets[i], self.offsets[i + 1]
        return {"points": self.points[a:b], "boxes": self.boxes[a:b], "areas": self.areas[a:b],
                "standout": self.standout[a:b], "strength": self.strength[a:b]}

    def coverage(self, names):
        missing = [n for n in names if n not in self.index]
        return {"spot_file": str(self.path), "sha256": self.sha256, "pool_images": len(names), "pool_images_missing": len(missing)}
