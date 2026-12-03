"""Checks that protect the comparison (CPU, a minute or two). Writes outputs/tests_report.json and prints PASS / FAIL.

    python CropPlacement/tests.py

1. The ported RandomResizedCrop (crop_data.rrc_params) draws the same crops as torchvision's: 200,000 draws each on
   three picture shapes, compared on crop area share, aspect ratio and position (two-sample KS tests and means).
2. Spot placement: every crop placed on a spot really holds that spot in its middle part or (border shift) inside it,
   and its SIZE distribution equals the random-placement size distribution (placement does not change sizes).
3. The dataset gives 2 x (1, 224, 224) + 8 x (1, 96, 96) uint8 crops, identical when asked twice for the same
   (seed, epoch, picture), different for another epoch.
4. The spot files cover every pool picture and hold at most 5 spots each.
"""
import json
import math
import random
import sys
from pathlib import Path

import numpy as np
import torch
from scipy import stats
from torchvision import transforms as T

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "RegionSSL"))
sys.path.insert(0, str(HERE.parent / "SARDet"))
from crop_data import DEFAULTS, PlacedCropDataset, place_on_spot, rrc_params  # noqa: E402
from pictures import get_pool, spot_rows  # noqa: E402
from spots import MAX_SPOTS, SpotStore  # noqa: E402

R = {}


def check(name, ok, detail):
    R[name] = {"pass": bool(ok), **detail}
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}", flush=True)


def draws_port(W, H, scale, n, seed=0):
    rng = random.Random(seed)
    out = np.array([rrc_params(W, H, scale, DEFAULTS["crop_ratio"], rng)[:4] for _ in range(n)], np.float64)
    return out


def draws_torchvision(W, H, scale, n, seed=0):
    torch.manual_seed(seed)
    img = torch.zeros(1, H, W)
    return np.array([T.RandomResizedCrop.get_params(img, list(scale), list(DEFAULTS["crop_ratio"])) for _ in range(n)], np.float64)


def describe(d, W, H):
    i, j, h, w = d.T
    return {"area": h * w / (W * H), "ratio": w / h, "cx": (j + w / 2) / W, "cy": (i + h / 2) / H}


def test_port(n=200_000):
    for W, H in ((128, 128), (256, 256), (800, 800), (500, 323)):
        for kind in ("global", "local"):
            scale = DEFAULTS[f"{kind}_crops_scale"]
            a, b = describe(draws_port(W, H, scale, n), W, H), describe(draws_torchvision(W, H, scale, n), W, H)
            ks = {k: float(stats.ks_2samp(a[k], b[k]).statistic) for k in a}
            means = {k: [round(float(a[k].mean()), 4), round(float(b[k].mean()), 4)] for k in a}
            # with 200,000 draws each, two samples of the same distribution give KS statistics below about 0.006
            check(f"port_equals_torchvision_{W}x{H}_{kind}", max(ks.values()) < 0.006, {"ks": ks, "means_port_vs_torchvision": means})


def test_placement(n=100_000):
    rng = random.Random(1)
    W, H = 512, 384
    pts = np.array([[20, 30], [500, 370], [256, 192]])
    st = np.array([3.0, 1.0, 2.0])
    inside, middle, sizes_spot, sizes_rand, picks = 0, 0, [], [], np.zeros(3)
    for _ in range(n):
        scale = DEFAULTS["local_crops_scale"] if rng.random() < 0.8 else DEFAULTS["global_crops_scale"]
        i, j, h, w, found = rrc_params(W, H, scale, DEFAULTS["crop_ratio"], rng)
        sizes_rand.append(h * w)
        if not found:
            continue
        i, j, k = place_on_spot(W, H, h, w, pts, st, DEFAULTS["spot_offset_range"], rng)
        x, y = pts[k]
        picks[k] += 1
        sizes_spot.append(h * w)
        inside += (j <= x < j + w + 1) and (i <= y < i + h + 1)
        middle += (j + 0.25 * w - 1 <= x <= j + 0.75 * w + 1) and (i + 0.25 * h - 1 <= y <= i + 0.75 * h + 1)
    m = len(sizes_spot)
    check("spot_always_inside_its_crop", inside == m, {"crops": m, "inside": inside, "in_middle_part": round(middle / m, 4),
                                                        "note": "the middle part is missed only where the border shift moved the crop (spots at the picture corners)"})
    check("spot_choice_follows_strength", abs(picks[0] / m - 0.5) < 0.01 and abs(picks[2] / m - 1 / 3) < 0.01,
          {"picked_share": (picks / m).round(4).tolist(), "expected": [0.5, 0.1667, 0.3333]})
    ks = float(stats.ks_2samp(sizes_spot, sizes_rand).statistic)
    check("placement_does_not_change_sizes", ks < 0.01, {"ks_crop_area": ks})


def test_dataset(pool_name="sardet"):
    pool = get_pool(pool_name)
    rows = pool.rows()[:6]
    plan = [("global", 1, 1.0), ("global", 1, 0.1), ("local", 8, 0.5)]
    store_path = HERE / "outputs" / "spots" / f"brightness_{pool_name}.npz"
    for placement, store in (("random", None), ("spots", SpotStore(store_path) if store_path.exists() else None)):
        if placement == "spots" and store is None:
            check(f"dataset_spots_{pool_name}", False, {"missing": str(store_path)})
            continue
        ds = PlacedCropDataset(rows, pool, plan, {"placement": placement, "spots_file": None}, store, seed=0)
        (v1, o1, m1), _ = ds[3]
        c1 = list(ds.last_crops)
        (v2, _, _), _ = ds[3]
        ds.set_epoch(1)
        (v3, _, _), _ = ds[3]
        shapes = [tuple(v.shape) for v in v1]
        ok = (shapes == [(1, 224, 224)] * 2 + [(1, 96, 96)] * 8 and all(v.dtype == torch.uint8 for v in v1) and o1 == []
              and all(torch.equal(a, b) for a, b in zip(v1, v2)) and not all(torch.equal(a, b) for a, b in zip(v1, v3)))
        check(f"dataset_{placement}" + ("" if pool_name == "sardet" else f"_{pool_name}"), ok, {"shapes": shapes[:3] + ["..."], "same_twice": True, "epoch_changes_crops": True,
                                           "meta": m1.tolist(), "crops_on_spots": sum(c[5] >= 0 for c in c1)})


def test_spot_files():
    for pool_name in ("sardet", "atrnet"):
        names = [r["file_name"] for r in spot_rows(get_pool(pool_name))]
        for f in sorted((HERE / "outputs" / "spots").glob(f"*_{pool_name}.npz")):
            st = SpotStore(f)
            cov = st.coverage(names)
            counts = np.diff(st.offsets)
            check(f"spot_file_{f.stem}", cov["pool_images_missing"] == 0 and counts.max() <= MAX_SPOTS,
                  {"pictures": len(names), "missing": cov["pool_images_missing"], "max_spots": int(counts.max()), "sha256": st.sha256[:16]})


if __name__ == "__main__":
    test_port()
    test_placement()
    test_dataset()
    test_dataset("atrnet")
    test_spot_files()
    out = HERE / "outputs" / "tests_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(R, indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o)), encoding="utf-8")
    bad = [k for k, v in R.items() if not v["pass"]]
    print(f"\n{len(R) - len(bad)} of {len(R)} checks passed" + (f"; FAILED: {bad}" if bad else ""))
    sys.exit(1 if bad else 0)
