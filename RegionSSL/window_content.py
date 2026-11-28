"""What do the object-only training windows actually contain, per region finder?  (no training; a few minutes on a PC)

The puzzle (2026-11-28): the brightness rule proposes many small boxes on sea speckle (only ~7 % of its regions sit
on an annotated object in SARDet-100K), the SARMAE attention finder and the DINOSAR gradient-map finder are more
precise (~13 % and ~24 %), yet object-only SSL on SARDet-100K with the rule ties them on the ATRNet-STAR chip test
(27.2 vs 25.3 vs 26.6 at 1 % labels), while size-matched random windows reach only 18 to 21. Region COUNTS are not
what training sees: training draws K = 3 regions per image with weight sqrt(box area) after dropping regions smaller
than min_object_px, and cuts zoomed windows around them. This script replays exactly that sampling and measures the
windows themselves.

How: for each finder (brightness rule, SARMAE attention, DINOSAR gradient map), its size-matched random-window
control, and an oracle reference (the annotated boxes used as regions; never trained), it builds the method's own
RegionViewDataset (rssl/region_data.py) with the method's own config (RegionDINO_object / TeacherRegions /
GradientRegions config_ssl[_random].json) and replays __getitem__ with the training seeds (seed = split - 1 = 0, 1, 2)
and epochs 0..E-1, recording every window (x0, y0, side) instead of only the cropped pixels. The augmentation is
still applied to each crop so the random stream is consumed exactly as in training. Labels are read only here, to
describe the windows.

Measured per window (object-global views and object-local views separately):
    gt_centre_in        an annotated object's box centre lies inside the window
    gt_half_in          >= 50 % of some annotated box's area lies inside the window
    centred_on_object   the window's own centre lies inside an annotated box
    object_area_frac    share of the window covered by annotated boxes
    frac_above_p90/p99  share of window pixels above the IMAGE's 90th / 99th intensity percentile
    bright_structure    frac_above_p99 >= 2 % (at least twice the image-wide rate: a concentrated bright scatterer)
    near_empty          frac_above_p99 < 0.2 % and frac_above_p90 < 5 % (no strong scatterer, below-average texture)
    rule_bg_only        < 1 % of the window covered by usable brightness-rule regions (RegionSSL/pool_hit_rate.py's
                        "background-only view"; defined by the rule, so it is circular for the rule's own windows)
    mean_ratio          window mean intensity / image mean
    cv                  window standard deviation / window mean (local contrast)
    edge_ratio          window mean gradient magnitude / image mean gradient magnitude (edge density)
    four-way split      object + bright, object only, bright but no object, plain background (object = gt_centre_in)
plus the side length of every window (to confirm the random control matches the finder's sizes), and per finder the
share of sampling WEIGHT (sqrt box area, usable regions only) that sits on regions centred on annotated objects,
next to the unweighted share of region COUNT. 95 % intervals are image-level (mean of per-image values +- 1.96 SE).

Data. SARDet-100K: the first 300 pool scenes, the only scenes for which all three region files exist on the PC
(TeacherRegions/outputs/regions_cls/regions_limit300.npz, GradientRegions/outputs/regions_sardet/regions_limit300.npz,
and the full rule file RegionSSL/regions/regions.npz). When a finder's full regions.npz is present it is used
instead (the random control then draws sizes from the whole pool, as in training; with only the 300-scene file the
control's size distribution comes from those 300 scenes). FAIR-CSAR tiles: the 48 smoke tiles that all three finders
cover (full FAIR region files live on CRC only). A second SARDet sample (--rule-sample N random scenes) checks the
rule and its control on scenes beyond the first 300, where only the rule file exists.

Paths come from the region-store helpers and these environment variables (defaults in brackets):
    REGIONSSL_REGIONS_DIR      brightness-rule region files       [RegionSSL/regions]
    TEACHERREGIONS_DIR_SARDET  SARMAE region folder for SARDet    [TeacherRegions/outputs/regions_cls]
    TEACHERREGIONS_DIR_FAIR    SARMAE region folder for FAIR      [TeacherRegions/outputs/regions_cls_fair_tiles]
    GRADIENTREGIONS_DIR_SARDET gradient-map folder for SARDet     [GradientRegions/outputs/regions_sardet]
    GRADIENTREGIONS_DIR_FAIR   gradient-map folder for FAIR       [GradientRegions/outputs/regions_fair_tiles]
    WINDOW_CONTENT_OUT         output folder                      [RegionSSL/outputs/window_content]

Run (from the repository root, the repo's .venv):
    python RegionSSL/window_content.py                     # SARDet 300 scenes + FAIR 48 tiles + 1,500-scene rule check + pictures
    python RegionSSL/window_content.py --epochs 1 --rule-sample 0 --no-fair     # quicker
Writes window_content_sardet300.json, window_content_fair48.json, window_content_sardet_rule_sample.json and
windows_<scene>.png (30 object-global windows per finder, i.e. 5 epochs x 3 regions x 2 views, seed 0).
"""
import argparse
import json
import os
import random
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO / "SARDet"))
from rssl import pools  # noqa: E402
from rssl.region_data import RegionViewDataset, augment, object_window  # noqa: E402  (read-only: the method's own sampler)
from rssl.regions import RegionStore  # noqa: E402

OUT_DIR = Path(os.environ.get("WINDOW_CONTENT_OUT", HERE / "outputs" / "window_content"))
FINDER_DIRS = {
    ("sarmae", "sardet"): Path(os.environ.get("TEACHERREGIONS_DIR_SARDET", REPO / "TeacherRegions" / "outputs" / "regions_cls")),
    ("sarmae", "fair_tiles"): Path(os.environ.get("TEACHERREGIONS_DIR_FAIR", REPO / "TeacherRegions" / "outputs" / "regions_cls_fair_tiles")),
    ("gradient", "sardet"): Path(os.environ.get("GRADIENTREGIONS_DIR_SARDET", REPO / "GradientRegions" / "outputs" / "regions_sardet")),
    ("gradient", "fair_tiles"): Path(os.environ.get("GRADIENTREGIONS_DIR_FAIR", REPO / "GradientRegions" / "outputs" / "regions_fair_tiles")),
}
CONFIG_DIRS = {"rule": HERE / "RegionDINO_object", "sarmae": REPO / "TeacherRegions", "gradient": REPO / "GradientRegions"}
PLAIN = {"rule": "brightness rule", "rule_random": "random windows, rule sizes",
         "sarmae": "SARMAE attention", "sarmae_random": "random windows, SARMAE sizes",
         "gradient": "DINOSAR gradient map", "gradient_random": "random windows, gradient-map sizes",
         "oracle": "oracle: annotated boxes (reference, never trained)"}
BRIGHT_P99 = 0.02
EMPTY_P99, EMPTY_P90 = 0.002, 0.05
RULE_BG = 0.01
DEFAULT_SCENES = ["0000042.jpg", "0000110.jpg", "0000312.jpg"]   # ship at sea (HRSID), harbor ships (HRSID), airport (SAR-AIRcraft)


# ---- region stores ---------------------------------------------------------------------------------------------
def store_path(finder, pool):
    """The finder's region file for this pool: the full file if present on this machine, else the subset file."""
    if finder == "rule":
        cands = [pool.regions_file(False), pool.regions_file(True)]
    else:
        stem = pool.regions_file(False).stem            # regions (sardet) or regions_fair_tiles
        d = FINDER_DIRS[(finder, pool.name)]
        cands = [d / f"{stem}.npz", d / f"{stem}_limit300.npz", d / f"{stem}_smoke.npz"]
    for c in cands:
        if c.exists():
            return c
    raise FileNotFoundError(f"no region file for {finder} / {pool.name}; looked for {[str(c) for c in cands]}")


class GTStore:
    """The annotated boxes posing as a region file (oracle reference; same interface as RegionStore)."""

    def __init__(self, pool, rows):
        self.by_name = {}
        for r in rows:
            g = pool.gt_boxes(r)
            self.by_name[r["file_name"]] = np.round(g).astype(np.int32).reshape(-1, 4)
        b = np.concatenate(list(self.by_name.values())) if self.by_name else np.zeros((0, 4), np.int32)
        self.boxes = b
        self.extents = np.maximum(b[:, 2] - b[:, 0], b[:, 3] - b[:, 1]).astype(np.int32)
        self.aspects = (b[:, 3] - b[:, 1]).astype(np.float32) / np.maximum(1, b[:, 2] - b[:, 0])
        self.path, self.sha256 = Path("annotations"), ""

    def get(self, file_name):
        return self.by_name.get(file_name, np.zeros((0, 4), np.int32))

    def __contains__(self, file_name):
        return file_name in self.by_name


class WindowRecorder(RegionViewDataset):
    """The method's dataset, replayed: same region choice, same windows, same random stream; returns the windows."""

    def object_views(self, im, box, rng):
        W, H = im.size
        out = []
        for slot, count, blur_p in self.obj_slots:
            size, zoom = self.o[f"{slot}_size"], self.o[f"{slot}_zoom"]
            mode = "inside" if slot == "obj_local" else "jitter"
            for _ in range(count):
                x0, y0, side = object_window(box, zoom, size, self.o["max_magnification"], W, H, rng, mode)
                augment(im.crop((x0, y0, x0 + side, y0 + side)), size, self.cfg, blur_p, rng)   # consumes rng as training does
                out.append((slot, x0, y0, side))
        return out

    def windows(self, i, im):
        """Replays __getitem__(i) for the current seed / epoch (object-only: no scene views) -> (boxes, windows, fallback)."""
        rng = random.Random(f"{self.seed}-{self.epoch}-{i}")
        boxes, _, fallback = self.choose_boxes(self.rows[i]["file_name"], im.size[0], im.size[1], rng)
        wins = []
        for k, b in enumerate(boxes):
            wins += [(k,) + w for w in self.object_views(im, b, rng)]
        return boxes, wins, fallback


def load_opts(finder, control):
    cfg = json.loads((CONFIG_DIRS[finder] / ("config_ssl_random.json" if control else "config_ssl.json")).read_text(encoding="utf-8"))
    return cfg["object_views"]


# ---- per-image measurements -------------------------------------------------------------------------------------
def integral(a):
    return np.pad(a.astype(np.float64).cumsum(0).cumsum(1), ((1, 0), (1, 0)))


def wsum(I, x0, y0, s):
    return I[y0 + s, x0 + s] - I[y0, x0 + s] - I[y0 + s, x0] + I[y0, x0]


class ImageStats:
    def __init__(self, im, gt, rule_boxes):
        a = np.asarray(im, dtype=np.float32)
        H, W = a.shape
        self.W, self.H = W, H
        p90, p99 = np.percentile(a, 90), np.percentile(a, 99)
        top = a.max()
        above90 = (a > p90) if p90 < top else (a >= p90)
        above99 = (a > p99) if p99 < top else (a >= p99)
        gy, gx = np.gradient(a)
        g = np.hypot(gx, gy)
        self.I_sum, self.I_sq, self.I_g = integral(a), integral(a * a), integral(g)
        self.I_90, self.I_99 = integral(above90), integral(above99)
        self.mean, self.gmean = float(a.mean()) + 1e-6, float(g.mean()) + 1e-6
        gm = np.zeros((H, W), np.uint8)
        for x1, y1, x2, y2 in np.round(gt).astype(int):
            gm[max(y1, 0):min(y2, H), max(x1, 0):min(x2, W)] = 1
        self.I_gt = integral(gm)
        rm = np.zeros((H, W), np.uint8)
        for x1, y1, x2, y2 in rule_boxes:
            rm[max(y1, 0):min(y2, H), max(x1, 0):min(x2, W)] = 1
        self.I_rule = integral(rm)
        self.gt = gt
        self.gt_area = np.maximum((gt[:, 2] - gt[:, 0]) * (gt[:, 3] - gt[:, 1]), 1e-6) if len(gt) else np.zeros(0)

    def window(self, x0, y0, s):
        n = float(s * s)
        m = wsum(self.I_sum, x0, y0, s) / n
        var = max(wsum(self.I_sq, x0, y0, s) / n - m * m, 0.0)
        f90, f99 = wsum(self.I_90, x0, y0, s) / n, wsum(self.I_99, x0, y0, s) / n
        gt = self.gt
        if len(gt):
            cx, cy = (gt[:, 0] + gt[:, 2]) / 2, (gt[:, 1] + gt[:, 3]) / 2
            c_in = bool(((cx >= x0) & (cx < x0 + s) & (cy >= y0) & (cy < y0 + s)).any())
            iw = np.clip(np.minimum(gt[:, 2], x0 + s) - np.maximum(gt[:, 0], x0), 0, None)
            ih = np.clip(np.minimum(gt[:, 3], y0 + s) - np.maximum(gt[:, 1], y0), 0, None)
            half = bool(((iw * ih) / self.gt_area >= 0.5).any())
            wx, wy = x0 + s / 2, y0 + s / 2
            centred = bool(((wx >= gt[:, 0]) & (wx < gt[:, 2]) & (wy >= gt[:, 1]) & (wy < gt[:, 3])).any())
        else:
            c_in = half = centred = False
        bright = f99 >= BRIGHT_P99
        return {"side": s, "gt_centre_in": c_in, "gt_half_in": half, "centred_on_object": centred,
                "object_area_frac": wsum(self.I_gt, x0, y0, s) / n, "frac_above_p90": f90, "frac_above_p99": f99,
                "bright_structure": bright, "near_empty": (f99 < EMPTY_P99) and (f90 < EMPTY_P90),
                "rule_bg_only": wsum(self.I_rule, x0, y0, s) / n < RULE_BG, "mean_ratio": m / self.mean,
                "cv": float(np.sqrt(var)) / (m + 1e-6), "edge_ratio": (wsum(self.I_g, x0, y0, s) / n) / self.gmean,
                "obj_and_bright": c_in and bright, "obj_not_bright": c_in and not bright,
                "bright_no_obj": bright and not c_in, "plain_background": (not c_in) and (not bright)}


SHARE_KEYS = ["gt_centre_in", "gt_half_in", "centred_on_object", "bright_structure", "near_empty", "rule_bg_only",
              "obj_and_bright", "obj_not_bright", "bright_no_obj", "plain_background"]
MEAN_KEYS = ["object_area_frac", "frac_above_p90", "frac_above_p99", "mean_ratio", "cv", "edge_ratio"]


def summarise(per_image):
    """per_image: list (one per image) of lists of window dicts -> shares / means with image-level 95 % intervals."""
    per_image = [w for w in per_image if w]
    out = {"windows": int(sum(len(w) for w in per_image)), "images": len(per_image)}
    for k in SHARE_KEYS + MEAN_KEYS:
        img_means = np.array([np.mean([float(x[k]) for x in w]) for w in per_image])
        pooled = float(np.mean([float(x[k]) for w in per_image for x in w]))
        se = float(img_means.std(ddof=1) / np.sqrt(len(img_means))) if len(img_means) > 1 else 0.0
        out[k] = {"pooled": pooled, "image_mean": float(img_means.mean()), "ci95": 1.96 * se}
        if k in MEAN_KEYS:
            out[k]["median"] = float(np.median([float(x[k]) for w in per_image for x in w]))
    sides = np.array([x["side"] for w in per_image for x in w], dtype=np.float64)
    out["side_px"] = {"mean": float(sides.mean()), **{f"q{q}": float(np.quantile(sides, q / 100)) for q in (5, 25, 50, 75, 95)}}
    return out


def weight_shares(ds, rows_idx, rows, pool):
    """Unweighted (count) vs sampling-weight (sqrt box area) share of usable regions centred on annotated objects."""
    n_on, n_all, w_on, w_all, per_img, counts = 0, 0, 0.0, 0.0, [], []
    for i in rows_idx:
        r = rows[i]
        b, w = ds.usable_boxes(r["file_name"])
        gt = pool.gt_boxes(r)
        if len(b) == 0:
            continue
        cx, cy = (b[:, 0] + b[:, 2]) / 2, (b[:, 1] + b[:, 3]) / 2
        on = np.zeros(len(b), bool)
        for x1, y1, x2, y2 in gt:
            on |= (cx >= x1) & (cx < x2) & (cy >= y1) & (cy < y2)
        n_on += int(on.sum())
        n_all += len(b)
        w_on += float(w[on].sum())
        w_all += float(w.sum())
        per_img.append(float(w[on].sum() / w.sum()))
        counts.append(len(b))
    counts, per_img_a = np.array(counts), np.array(per_img)
    top = counts >= np.quantile(counts, 0.9) if len(counts) else counts.astype(bool)
    many = counts > np.median(counts) if len(counts) else counts.astype(bool)
    return {"region_share_from_top10pct_images": float(counts[top].sum() / max(counts.sum(), 1)),
            "first_draw_on_object_images_with_many_regions": float(per_img_a[many].mean()) if many.any() else 0.0,
            "first_draw_on_object_images_with_few_regions": float(per_img_a[~many].mean()) if (~many).any() else 0.0,
            "median_usable_regions_per_image": float(np.median(counts)) if len(counts) else 0.0,
            "usable_regions": n_all, "count_share_on_object": n_on / max(n_all, 1),
            "weight_share_on_object_pooled": w_on / max(w_all, 1e-9),
            "first_draw_on_object_mean_over_images": float(np.mean(per_img)) if per_img else 0.0,
            "usable_regions_per_image": n_all / max(len(rows_idx), 1)}


def analyse(pool, rows, rows_idx, methods, seeds, epochs, label):
    """methods: {name: (store, opts)}; returns the result dict for these images."""
    t0 = time.time()
    rule_store = methods["rule"][0] if "rule" in methods else None
    datasets = {}
    for name, (store, opts) in methods.items():
        datasets[name] = {s: WindowRecorder(rows, [], store, opts, seed=s, pool=pool) for s in seeds}
    acc = {name: {"obj_global": [], "obj_local": [], "draw_on_object": [], "fallback": 0, "calls": 0} for name in methods}
    for n, i in enumerate(rows_idx):
        r = rows[i]
        im = pool.load(r)
        gt = pool.gt_boxes(r).reshape(-1, 4)
        rb = rule_store.get(r["file_name"]).astype(np.int32) if rule_store is not None else np.zeros((0, 4), np.int32)
        if len(rb):
            rb = rb[np.maximum(rb[:, 2] - rb[:, 0], rb[:, 3] - rb[:, 1]) >= 12]
        st = ImageStats(im, gt, rb)
        for name in methods:
            wg, wl, draws = [], [], []
            for s in seeds:
                ds = datasets[name][s]
                for e in range(epochs):
                    ds.set_epoch(e)
                    boxes, wins, fb = ds.windows(i, im)
                    acc[name]["fallback"] += fb
                    acc[name]["calls"] += 1
                    for b in boxes:
                        bcx, bcy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
                        draws.append(bool(len(gt) and ((bcx >= gt[:, 0]) & (bcx < gt[:, 2]) & (bcy >= gt[:, 1]) & (bcy < gt[:, 3])).any()))
                    for k, slot, x0, y0, side in wins:
                        (wg if slot == "obj_global" else wl).append(st.window(x0, y0, side))
            acc[name]["obj_global"].append(wg)
            acc[name]["obj_local"].append(wl)
            acc[name]["draw_on_object"].append(float(np.mean(draws)) if draws else 0.0)
        if (n + 1) % 50 == 0:
            print(f"  [{label}] {n + 1}/{len(rows_idx)} images, {time.time() - t0:.0f} s", flush=True)
    res = {"label": label, "pool": pool.name, "images": len(rows_idx), "seeds": seeds, "epochs": epochs, "methods": {}}
    for name, (store, opts) in methods.items():
        a = acc[name]
        d = np.array(a["draw_on_object"])
        m = {"plain_name": PLAIN[name], "region_file": str(getattr(store, "path", "")), "region_file_sha256": getattr(store, "sha256", ""),
             "region_source": opts["region_source"], "fallback_share": a["fallback"] / max(a["calls"], 1),
             "sampled_regions_on_object": {"image_mean": float(d.mean()), "ci95": float(1.96 * d.std(ddof=1) / np.sqrt(len(d)))},
             "object_global": summarise(a["obj_global"]), "object_local": summarise(a["obj_local"])}
        if opts["region_source"] != "random":
            m["region_weights"] = weight_shares(datasets[name][seeds[0]], rows_idx, rows, pool)
        res["methods"][name] = m
    res["seconds"] = round(time.time() - t0, 1)
    return res


def build_methods(pool, rows_scope, with_oracle=True, finders=("rule", "sarmae", "gradient")):
    methods, files = {}, {}
    for f in finders:
        p = store_path(f, pool)
        store = RegionStore(p, pool.region_scale)
        files[f] = str(p)
        methods[f] = (store, load_opts(f, False))
        methods[f"{f}_random"] = (store, load_opts(f, True))
    if with_oracle:
        methods["oracle"] = (GTStore(pool, rows_scope), load_opts("rule", False))
    return methods, files


# ---- pictures ------------------------------------------------------------------------------------------------
def picture(pool, rows, i, methods, out_png, n_epochs=5, seed=0):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    r = rows[i]
    im = pool.load(r)
    gt = pool.gt_boxes(r).reshape(-1, 4)
    order = [m for m in ("rule", "sarmae", "gradient", "rule_random", "sarmae_random", "gradient_random") if m in methods]
    fig, axes = plt.subplots(2, 3, figsize=(15, 11))
    for ax, name in zip(axes.ravel(), order):
        store, opts = methods[name]
        ds = WindowRecorder(rows, [], store, opts, seed=seed, pool=pool)
        wins = []
        for e in range(n_epochs):
            ds.set_epoch(e)
            wins += [w for w in ds.windows(i, im)[1] if w[1] == "obj_global"]
        ax.imshow(np.asarray(im), cmap="gray", vmin=0, vmax=255)
        st = ImageStats(im, gt, np.zeros((0, 4), np.int32))
        hit = 0
        for k, slot, x0, y0, s in wins:
            on = st.window(x0, y0, s)["gt_centre_in"]
            hit += int(on)
            ax.add_patch(Rectangle((x0, y0), s, s, fill=False, lw=1.1, ec="#ff8c1a" if on else "#e8336b", alpha=0.85))
        for x1, y1, x2, y2 in gt:
            ax.add_patch(Rectangle((x1, y1), x2 - x1, y2 - y1, fill=False, lw=1.6, ec="#33d17a", ls="--"))
        ax.set_title(f"{PLAIN[name]}\n{len(wins)} training windows, {hit} contain an annotated object", fontsize=10)
        ax.axis("off")
    fig.suptitle(f"SARDet-100K scene {r['file_name']} ({r['source']}): the object-global windows training cuts "
                 f"(seed 0, epochs 0-{n_epochs - 1}, 3 regions x 2 views per epoch)\n"
                 "green dashed = annotated objects (not seen by training); orange = window holds an object centre; pink = it does not",
                 fontsize=11)
    fig.subplots_adjust(left=0.01, right=0.99, bottom=0.01, top=0.88, wspace=0.04, hspace=0.16)
    fig.savefig(out_png, dpi=90)
    plt.close(fig)


def table(res):
    lines = [f"\n{res['label']}: {res['images']} images, seeds {res['seeds']}, epochs {res['epochs']}  ({res['seconds']} s)",
             "| method | object-global: object centre in / >=50 % of box in / bright structure / bright, no object / near-empty | "
             "local: object centre in / bright | global side median (q5-q95) | edge ratio | sampled regions on object | weight share on object (count share) |",
             "|---|---|---|---|---|---|---|"]
    for name, m in res["methods"].items():
        g, l = m["object_global"], m["object_local"]
        w = m.get("region_weights")
        ws = f"{w['weight_share_on_object_pooled']:.1%} ({w['count_share_on_object']:.1%})" if w else "-"
        lines.append(f"| {m['plain_name']} | {g['gt_centre_in']['pooled']:.1%} / {g['gt_half_in']['pooled']:.1%} / {g['bright_structure']['pooled']:.1%} / "
                     f"{g['bright_no_obj']['pooled']:.1%} / {g['near_empty']['pooled']:.1%} | {l['gt_centre_in']['pooled']:.1%} / {l['bright_structure']['pooled']:.1%} | "
                     f"{g['side_px']['q50']:.0f} ({g['side_px']['q5']:.0f}-{g['side_px']['q95']:.0f}) | {g['edge_ratio']['pooled']:.2f} | "
                     f"{m['sampled_regions_on_object']['image_mean']:.1%} | {ws} |")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--epochs", type=int, default=2, help="epochs replayed per seed (each = 3 regions x (2 global + 4 local) windows per image)")
    ap.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2], help="SSL seeds (split - 1)")
    ap.add_argument("--limit", type=int, default=300, help="SARDet: first N pool scenes (all three finders' files cover the first 300)")
    ap.add_argument("--rule-sample", type=int, default=1500, help="SARDet: extra random scenes for the rule and its control only (0 = skip)")
    ap.add_argument("--no-fair", action="store_true")
    ap.add_argument("--scenes", nargs="*", default=DEFAULT_SCENES, help="SARDet scenes to draw")
    a = ap.parse_args()
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # SARDet-100K, first N scenes, every finder
    pool = pools.get("sardet")
    rows = pool.rows()
    idx = list(range(min(a.limit, len(rows))))
    methods, files = build_methods(pool, [rows[i] for i in idx])
    for f in ("rule", "sarmae", "gradient"):
        st = methods[f][0]
        miss = [rows[i]["file_name"] for i in idx if rows[i]["file_name"] not in st]
        if miss:
            raise ValueError(f"{f}: {len(miss)} of the {len(idx)} scenes have no entry in {files[f]}")
    res = analyse(pool, rows, idx, methods, a.seeds, a.epochs, f"SARDet-100K first {len(idx)} scenes")
    res["region_files"] = files
    res["written"] = time.strftime("%Y-%m-%dT%H:%M:%S")
    res["definitions"] = {"bright_structure": f"frac_above_p99 >= {BRIGHT_P99}", "near_empty": f"frac_above_p99 < {EMPTY_P99} and frac_above_p90 < {EMPTY_P90}",
                          "rule_bg_only": f"< {RULE_BG} of the window covered by usable brightness-rule boxes", "object": "annotated box centre inside the window"}
    (OUT_DIR / "window_content_sardet300.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(table(res))
    for sc in a.scenes:
        i = next((j for j in idx if rows[j]["file_name"] == sc), None)
        if i is None:
            print(f"scene {sc} not in the first {len(idx)} scenes; skipped")
            continue
        picture(pool, rows, i, methods, OUT_DIR / f"windows_{Path(sc).stem}_{rows[i]['source']}.png")

    # SARDet-100K, random scenes beyond the first 300: the rule and its control only (the other files are not local)
    if a.rule_sample:
        rng = random.Random(0)
        idx2 = sorted(rng.sample(range(len(idx), len(rows)), a.rule_sample))
        m2, f2 = build_methods(pool, [rows[i] for i in idx2], finders=("rule",))
        res2 = analyse(pool, rows, idx2, m2, a.seeds[:1], a.epochs, f"SARDet-100K {len(idx2)} random scenes (rule only)")
        res2["region_files"] = f2
        (OUT_DIR / "window_content_sardet_rule_sample.json").write_text(json.dumps(res2, indent=1), encoding="utf-8")
        print(table(res2))

    # FAIR-CSAR tiles covered by all three finders' local files
    if not a.no_fair:
        fpool = pools.get("fair_tiles")
        frows = fpool.rows()
        fm, ff = build_methods(fpool, [], with_oracle=False)
        names = set.intersection(*[set(fm[f][0].names.tolist()) for f in ("rule", "sarmae", "gradient")])
        fidx = [j for j, r in enumerate(frows) if r["file_name"] in names]
        fm["oracle"] = (GTStore(fpool, [frows[j] for j in fidx]), load_opts("rule", False))
        res3 = analyse(fpool, frows, fidx, fm, a.seeds, a.epochs, f"FAIR-CSAR {len(fidx)} tiles")
        res3["region_files"] = ff
        (OUT_DIR / "window_content_fair48.json").write_text(json.dumps(res3, indent=1), encoding="utf-8")
        print(table(res3))
    print(f"\nwrote {OUT_DIR}")


if __name__ == "__main__":
    main()
