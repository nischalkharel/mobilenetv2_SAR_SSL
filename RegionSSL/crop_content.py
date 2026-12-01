"""What do the crops the network trains on actually show?  Plain DINO's crops vs the brightness-rule object windows
(object-only RegionDINO) vs their size-matched random windows, on the whole SARDet-100K SSL pool.  (CPU only, no training)

Verification item of 2026-12-01. Question: does the brightness rule raise the share of crops that show a real object,
compared with plain DINO cutting crops from the whole image?

Exact replay, not a re-implementation. The training datasets run unchanged:
    plain DINO      SARDet/shared/ssl_data.py SSLPoolDataset with DINO_SARDet's view plan (2 global 224 px + 8 local 96 px)
    object windows  RegionSSL/rssl/region_data.py RegionViewDataset with RegionDINO_object/config_ssl.json
    random control  the same with RegionDINO_object/config_ssl_random.json
Only the two functions that choose a window (ssl_data.random_window and region_data.object_window) are wrapped so
every window (x0, y0, side) is recorded on its way through; images, random streams (seed "split-1", per epoch, per
image) and augmentations are exactly the training ones. Annotations are read only here, to describe the crops.

Every crop gets exactly one of five labels (they add up to 100 %), checked in this order:
    object_centre      the crop's centre lies inside an annotated object box ("object in the middle")
    object_whole       not centred, but at least half of some annotated box lies inside the crop
    object_part        only a smaller piece (under half) of an annotated box is inside
    bright_no_object   no annotated object in the crop, but it holds a bright cluster (see below): real structure
                       SARDet-100K does not label (buildings, lights, docks, unlabeled vehicles) or strong clutter
    background         no annotated object and no bright cluster: water, fields, plain speckle
Bright cluster (independent of the brightness rule): pixels above the IMAGE's own 99th intensity percentile, grouped
into 4-connected clusters; clusters of at least MIN_CLUSTER (16) pixels count (isolated speckle peaks do not), and a
crop is "bright" if at least MIN_CLUSTER of its pixels belong to such clusters. Sensitivity: the same split with 8 and
32 px is stored in the JSON. All sizes are in the 512-px working frame (the longer image side scaled to 512, as the
detector and every SSL run do); a 256-px source image is upscaled 2x, so 16 frame px = 4 original pixels there.

Run (repository root, the repo's .venv; about 30 to 60 minutes on 16 processes for the whole pool):
    python RegionSSL/crop_content.py --limit 200            # quick look
    python RegionSSL/crop_content.py                        # all 94,034 pool scenes, seed 0, epoch 0
    python RegionSSL/crop_content.py --figures-only         # just the example figures
Writes RegionSSL/outputs/crop_content/crop_content.json, crop_content.md, and example_<scene>.png per example scene.
"""
import argparse
import json
import os
import random
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from scipy import ndimage

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO / "SARDet"))
from shared import ssl_data as SD  # noqa: E402  (read-only; one function wrapped below)
from rssl import pools  # noqa: E402
from rssl import region_data as RD  # noqa: E402  (read-only; one function wrapped below)
from rssl.regions import RegionStore  # noqa: E402

OUT_DIR = Path(os.environ.get("CROP_CONTENT_OUT", HERE / "outputs" / "crop_content"))
MIN_CLUSTER = 16
SENS = (8, 16, 32)
CATS = ["object_centre", "object_whole", "object_part", "bright_no_object", "background"]
PLAIN_CAT = {"object_centre": "object in the middle", "object_whole": "whole object, off-center",
             "object_part": "part of an object only", "bright_no_object": "bright structure, no labeled object",
             "background": "plain background"}
METHODS = ["dino", "rule", "random"]
PLAIN_METHOD = {"dino": "plain DINO crops", "rule": "brightness-rule object windows", "random": "random windows, same sizes"}
EXAMPLES = ["0000042.jpg", "0000110.jpg", "0000312.jpg"]   # HRSID ship at sea, HRSID harbor, SAR-AIRcraft airport

# ---- record every window the training code chooses (the training functions themselves run unchanged) ----------
REC = []
_random_window, _object_window = SD.random_window, RD.object_window


def _rec_random_window(w, h, out, zoom_range, rng):
    x0, y0, side = _random_window(w, h, out, zoom_range, rng)
    REC.append(("global" if out == 224 else "local", x0, y0, side, out))
    return x0, y0, side


def _rec_object_window(box, zoom_range, out, max_magnification, W, H, rng, centre_mode):
    x0, y0, side = _object_window(box, zoom_range, out, max_magnification, W, H, rng, centre_mode)
    REC.append(("wide" if centre_mode == "jitter" else "closeup", x0, y0, side, out))
    return x0, y0, side


SD.random_window = _rec_random_window
RD.object_window = _rec_object_window


def build_datasets(rows, seed, epoch):
    dino_cfg = json.loads((REPO / "SARDet" / "DINO_SARDet" / "config_ssl.json").read_text(encoding="utf-8"))
    dv = dino_cfg["dino_views"]
    bp = dv["blur_p"]
    plan = [("global", 1, bp[0]), ("global", 1, bp[1]), ("local", int(dv["local_crops_number"]), bp[2])]
    pool = pools.get("sardet")
    store = RegionStore(pool.regions_file(False), pool.region_scale)
    o_rule = json.loads((HERE / "RegionDINO_object" / "config_ssl.json").read_text(encoding="utf-8"))["object_views"]
    o_rand = json.loads((HERE / "RegionDINO_object" / "config_ssl_random.json").read_text(encoding="utf-8"))["object_views"]
    ds = {"dino": SD.SSLPoolDataset(rows, plan, seed=seed),
          "rule": RD.RegionViewDataset(rows, [], store, o_rule, seed=seed, pool=pool),
          "random": RD.RegionViewDataset(rows, [], store, o_rand, seed=seed, pool=pool)}
    for d in ds.values():
        d.set_epoch(epoch)
    return pool, store, ds, {"dino_view_plan": plan, "region_file": str(store.path), "region_file_sha256": store.sha256,
                             "object_views_rule": o_rule, "object_views_random": o_rand}


def windows_of(ds, i):
    REC.clear()
    ds[i]
    return list(REC)


# ---- what is inside a window ---------------------------------------------------------------------------------
def integral(a):
    return np.pad(a.astype(np.int64).cumsum(0).cumsum(1), ((1, 0), (1, 0)))


def wsum(I, x0, y0, s):
    return int(I[y0 + s, x0 + s] - I[y0, x0 + s] - I[y0 + s, x0] + I[y0, x0])


class Content:
    def __init__(self, im, gt):
        a = np.asarray(im, dtype=np.float32)
        self.H, self.W = a.shape
        p99 = np.percentile(a, 99)
        m = (a > p99) if p99 < a.max() else (a >= p99)
        lab, n = ndimage.label(m)
        sizes = np.bincount(lab.ravel())
        sizes[0] = 0
        self.I = {k: integral(sizes[lab] >= k) for k in SENS}
        self.n_clusters = {k: int((sizes >= k).sum()) for k in SENS}
        self.gt = gt.reshape(-1, 4).astype(np.float64)
        g = self.gt
        self.gt_area = np.maximum((g[:, 2] - g[:, 0]) * (g[:, 3] - g[:, 1]), 1e-6) if len(g) else np.zeros(0)

    def label(self, x0, y0, s, k=MIN_CLUSTER):
        g = self.gt
        if len(g):
            cx, cy = x0 + s / 2, y0 + s / 2
            if ((cx >= g[:, 0]) & (cx < g[:, 2]) & (cy >= g[:, 1]) & (cy < g[:, 3])).any():
                return "object_centre"
            iw = np.clip(np.minimum(g[:, 2], x0 + s) - np.maximum(g[:, 0], x0), 0, None)
            ih = np.clip(np.minimum(g[:, 3], y0 + s) - np.maximum(g[:, 1], y0), 0, None)
            frac = iw * ih / self.gt_area
            if (frac >= 0.5).any():
                return "object_whole"
            if (frac > 0).any():
                return "object_part"
        return "bright_no_object" if wsum(self.I[k], x0, y0, s) >= k else "background"


# ---- worker ---------------------------------------------------------------------------------------------------
G = {}


def init_worker(seed, epoch):
    rows = pools.get("sardet").rows()
    pool, store, ds, _ = build_datasets(rows, seed, epoch)
    G.update(rows=rows, pool=pool, store=store, ds=ds)


def work(i):
    rows, pool, ds = G["rows"], G["pool"], G["ds"]
    r = rows[i]
    im = pool.load(r)
    gt = pool.gt_boxes(r).reshape(-1, 4)
    c = Content(im, gt)
    res = {"i": i, "source": r["source"], "n_gt": len(gt), "W": c.W, "H": c.H, "clusters16": c.n_clusters[16],
           "gt_long_side": [float(max(b[2] - b[0], b[3] - b[1])) for b in gt]}
    b = G["store"].get(r["file_name"])
    ext = np.maximum(b[:, 2] - b[:, 0], b[:, 3] - b[:, 1]) if len(b) else np.zeros(0)
    res["rule_spots"], res["rule_usable"] = int(len(b)), int((ext >= 12).sum())
    for m in METHODS:
        wins = windows_of(ds[m], i)
        res[m] = [(kind, side, {k: c.label(x0, y0, side, k) for k in SENS}) for kind, x0, y0, side, out in wins]
    return res


# ---- summary --------------------------------------------------------------------------------------------------
SEA = {"Shipdataset", "HRSID", "SSDD", "AIR_SARShip"}


def summarise(results):
    def split_table(sel):
        out = {}
        for m in METHODS:
            kinds = sorted({k for r in sel for k, _, _ in r[m]})
            out[m] = {}
            for kind in kinds + ["all"]:
                labs = {k: [lab[k] for r in sel for kd, _, lab in r[m] if kind == "all" or kd == kind] for k in SENS}
                sides = [s for r in sel for kd, s, _ in r[m] if kind == "all" or kd == kind]
                n = len(labs[MIN_CLUSTER])
                # image-level 95 % interval of the object-in-the-middle and background shares
                per_img = {cat: [] for cat in ("object_centre", "background")}
                for r in sel:
                    L = [lab[MIN_CLUSTER] for kd, _, lab in r[m] if kind == "all" or kd == kind]
                    if L:
                        for cat in per_img:
                            per_img[cat].append(sum(x == cat for x in L) / len(L))
                ci = {cat: float(1.96 * np.std(v, ddof=1) / np.sqrt(len(v))) if len(v) > 1 else 0.0 for cat, v in per_img.items()}
                out[m][kind] = {"crops": n,
                                "share": {cat: sum(x == cat for x in labs[MIN_CLUSTER]) / max(n, 1) for cat in CATS},
                                "share_ci95_image_level": ci,
                                "sensitivity": {str(k): {cat: sum(x == cat for x in labs[k]) / max(n, 1) for cat in CATS} for k in SENS},
                                "side_px": {"mean": float(np.mean(sides)), **{f"q{q}": float(np.quantile(sides, q / 100)) for q in (5, 25, 50, 75, 95)}}}
        return out

    gts = [len(r["gt_long_side"]) for r in results]
    longs = np.array([s for r in results for s in r["gt_long_side"]])
    by_source = {}
    for src in sorted({r["source"] for r in results}):
        sel = [r for r in results if r["source"] == src]
        by_source[src] = {"images": len(sel), "crops": split_table(sel)}
    return {
        "images": len(results),
        "images_without_annotated_object": int(sum(g == 0 for g in gts)),
        "objects_per_image": {"mean": float(np.mean(gts)), "median": float(np.median(gts)), "max": int(np.max(gts))},
        "object_long_side_px_frame": {f"q{q}": float(np.quantile(longs, q / 100)) for q in (5, 25, 50, 75, 95)},
        "rule_spots_per_image": {"all_mean": float(np.mean([r["rule_spots"] for r in results])),
                                 "usable_median": float(np.median([r["rule_usable"] for r in results])),
                                 "images_without_usable_spot": int(sum(r["rule_usable"] == 0 for r in results))},
        "bright_clusters_per_image_median": float(np.median([r["clusters16"] for r in results])),
        "all": split_table(results),
        "sea_sources": split_table([r for r in results if r["source"] in SEA]),
        "land_sources": split_table([r for r in results if r["source"] not in SEA]),
        "by_source": by_source,
    }


def markdown(S, meta):
    L = [f"# Crop content on the SARDet-100K SSL pool ({S['images']:,} scenes, seed {meta['seed']}, epoch {meta['epoch']})", "",
         f"Images with no annotated object: {S['images_without_annotated_object']:,}; objects per image mean "
         f"{S['objects_per_image']['mean']:.2f} (median {S['objects_per_image']['median']:.0f}). Object longest side in the "
         f"512-px frame, 5 / 25 / 50 / 75 / 95 %: " + " / ".join(f"{v:.0f}" for v in S["object_long_side_px_frame"].values()) + " px.", ""]
    for title, T in (("All scenes", S["all"]), ("Sea sources (Shipdataset, HRSID, SSDD, AIR_SARShip)", S["sea_sources"]),
                     ("Land sources (MSAR, OGSOD, SAR-AIRcraft, SIVED, SADD)", S["land_sources"])):
        L += [f"## {title}", "", "| crops | " + " | ".join(PLAIN_CAT[c] for c in CATS) + " | window side px, median (5-95 %) | crops |",
              "|---|" + "---|" * (len(CATS) + 2)]
        for m in METHODS:
            for kind, v in T[m].items():
                s = v["share"]
                L.append(f"| {PLAIN_METHOD[m]}, {kind} | " + " | ".join(f"{100 * s[c]:.1f} %" for c in CATS) +
                         f" | {v['side_px']['q50']:.0f} ({v['side_px']['q5']:.0f}-{v['side_px']['q95']:.0f}) | {v['crops']:,} |")
        L.append("")
    return "\n".join(L)


# ---- example figures ------------------------------------------------------------------------------------------
COL = {"object_centre": "#2e9e44", "object_whole": "#1f8fb3", "object_part": "#d9a400", "bright_no_object": "#e8590c", "background": "#8a8f98"}
TAG = {"object_centre": "object, middle", "object_whole": "object, off-center", "object_part": "part of object", "bright_no_object": "bright, unlabeled", "background": "background"}


def figure(i, out_png, seed=0, epoch=0):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch, Rectangle
    rows = pools.get("sardet").rows()
    pool, store, ds, _ = build_datasets(rows, seed, epoch)
    r = rows[i]
    im = pool.load(r)
    a = np.asarray(im)
    gt = pool.gt_boxes(r).reshape(-1, 4)
    c = Content(im, gt)
    spots = store.get(r["file_name"])
    usable = spots[np.maximum(spots[:, 2] - spots[:, 0], spots[:, 3] - spots[:, 1]) >= 12] if len(spots) else spots
    wins = {m: windows_of(ds[m], i) for m in METHODS}
    lo, hi = np.percentile(a, 1), np.percentile(a, 99.7)      # display stretch only (dark SAR scenes); training sees raw values
    NC = 12
    crop_rows = {m: (len(wins[m]) + NC - 1) // NC for m in METHODS}
    n_crop_rows = sum(crop_rows.values())
    fig = plt.figure(figsize=(1.55 * NC, 5.2 + 1.75 * n_crop_rows))
    gs = fig.add_gridspec(1 + n_crop_rows, NC, height_ratios=[3.4] + [1.0] * n_crop_rows, hspace=0.62, wspace=0.10)
    s = 512 / max(int(r["width"]), int(r["height"]))

    def base(ax, title):
        ax.imshow(a, cmap="gray", vmin=lo, vmax=hi)
        for x1, y1, x2, y2 in gt:
            ax.add_patch(Rectangle((x1, y1), x2 - x1, y2 - y1, fill=False, lw=1.6, ec="#33d17a", ls="--"))
        ax.set_title(title, fontsize=9)
        ax.set_xticks([]), ax.set_yticks([])

    ax = fig.add_subplot(gs[0, 0:3])
    base(ax, f"original {r['width']}x{r['height']} px -> {c.W}x{c.H} frame (x{s:.2f})\n"
             f"green dashed: {len(gt)} labeled object(s)\ncyan: {len(usable)} rule spot(s) >= 12 px")
    for x1, y1, x2, y2 in usable:
        ax.add_patch(Rectangle((x1, y1), x2 - x1, y2 - y1, fill=False, lw=0.8, ec="#22d3ee"))
    for col, m in zip((3, 6, 9), METHODS):
        ax = fig.add_subplot(gs[0, col:col + 3])
        base(ax, f"{PLAIN_METHOD[m]}: {len(wins[m])} crops (one epoch)\nsolid = large / wide, dotted = small / close-up")
        for kind, x0, y0, side, out in wins[m]:
            lab = c.label(x0, y0, side)
            ax.add_patch(Rectangle((x0, y0), side, side, fill=False, lw=1.5 if kind in ("global", "wide") else 0.9,
                                   ec=COL[lab], ls="-" if kind in ("global", "wide") else ":"))
    row0 = 1
    for m in METHODS:
        for j, (kind, x0, y0, side, out) in enumerate(wins[m]):
            ax = fig.add_subplot(gs[row0 + j // NC, j % NC])
            crop = im.crop((x0, y0, x0 + side, y0 + side)).resize((out, out))
            lab = c.label(x0, y0, side)
            ax.imshow(np.asarray(crop), cmap="gray", vmin=lo, vmax=hi)
            for sp in ax.spines.values():
                sp.set_edgecolor(COL[lab]), sp.set_linewidth(3)
            ax.set_xticks([]), ax.set_yticks([])
            name = {"global": "large", "local": "small", "wide": "wide", "closeup": "close-up"}[kind]
            ax.set_title(f"{name}: {side}->{out} px\n{TAG[lab]}", fontsize=6.5, color=COL[lab])
            if j == 0:
                ax.set_ylabel(PLAIN_METHOD[m].replace(" ", "\n", 1), fontsize=9, weight="bold")
        row0 += crop_rows[m]
    handles = [Patch(facecolor="none", edgecolor=COL[k], lw=2, label=PLAIN_CAT[k]) for k in CATS]
    fig.legend(handles=handles, loc="lower center", ncol=5, fontsize=9, frameon=False, bbox_to_anchor=(0.5, -0.01))
    fig.suptitle(f"SARDet-100K scene {r['file_name']} ({r['source']}): the exact crops training cuts (seed {seed}, epoch {epoch}).  "
                 "Crop titles: window side in the 512-px frame -> size the network receives.\n"
                 "Display contrast stretched for visibility; flip / brightness / blur augmentation not shown.", fontsize=10)
    fig.savefig(out_png, dpi=80, bbox_inches="tight")
    plt.close(fig)


# ---- main -----------------------------------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--limit", type=int, default=0, help="first N pool scenes only (0 = all)")
    ap.add_argument("--seed", type=int, default=0, help="SSL seed (split - 1)")
    ap.add_argument("--epoch", type=int, default=0)
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--figures-only", action="store_true")
    ap.add_argument("--examples", nargs="*", default=None, help="scene file names to draw (default: three fixed + one per large source)")
    a = ap.parse_args()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = pools.get("sardet").rows()

    names = a.examples
    if names is None:
        names = list(EXAMPLES)
        for src in ("Shipdataset", "MSAR", "OGSOD"):        # first scene of each large 256-px source with an annotated object
            names.append(next(r["file_name"] for r in rows if r["source"] == src))
    for n in names:
        i = next(j for j, r in enumerate(rows) if r["file_name"] == n)
        figure(i, OUT_DIR / f"example_{Path(n).stem}_{rows[i]['source']}.png", a.seed, a.epoch)
        print("figure", n, flush=True)
    if a.figures_only:
        return

    idx = list(range(a.limit or len(rows)))
    t0 = time.time()
    results = []
    with Pool(a.workers, initializer=init_worker, initargs=(a.seed, a.epoch)) as p:
        for n, res in enumerate(p.imap_unordered(work, idx, chunksize=64), 1):
            results.append(res)
            if n % 5000 == 0 or n == len(idx):
                print(f"  {n:,}/{len(idx):,} scenes, {time.time() - t0:.0f} s", flush=True)
    _, _, _, meta = build_datasets(rows[:1], a.seed, a.epoch)
    S = summarise(results)
    meta.update(seed=a.seed, epoch=a.epoch, scenes=len(idx), min_cluster_px=MIN_CLUSTER, seconds=round(time.time() - t0),
                written=time.strftime("%Y-%m-%dT%H:%M:%S"), categories=PLAIN_CAT)
    tag = f"_limit{a.limit}" if a.limit else ""
    (OUT_DIR / f"crop_content{tag}.json").write_text(json.dumps({"meta": meta, "summary": S}, indent=1, default=str), encoding="utf-8")
    (OUT_DIR / f"crop_content{tag}.md").write_text(markdown(S, meta), encoding="utf-8")
    print(markdown(S, meta))


if __name__ == "__main__":
    main()
