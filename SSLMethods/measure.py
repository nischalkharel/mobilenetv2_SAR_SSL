"""What the crops of each SSL method actually show, per dataset (CPU only, no training, no network).

    python SSLMethods/measure.py --pool sardet                # all 94,034 SARDet-100K pictures (about 20-30 min, 8 processes)
    python SSLMethods/measure.py --pool atrnet                # the split-1 ATRNet-STAR chips
    python SSLMethods/measure.py --pool sardet --limit 2000   # quick look (separate file name)
    python SSLMethods/measure.py --pool fair_tiles            # on CRC (crc/measure_fair.sbatch): the FAIR-CSAR pictures live there
Writes SSLMethods/outputs/measure/<pool>[_limitN].json and .md, and example_<pool>_<picture>.png.

Question: DINO's small crops often show only plain background on scene pictures (CropPlacement/measure.py). Is that also
true for LeJEPA and SparK, which cut larger crops?

How: for every picture, each row's real training dataset (the same class and settings the run uses, seed 0 = split 1,
epoch 0) is asked for its crops, and each crop gets ONE of the five labels of CropPlacement/measure.py (same code, the
shares add up to 100 %): object in the middle / whole object, off-center / part of an object only / bright, no labeled
object / plain background. Labeled boxes are read ONLY here, to describe; no run reads them.

Two-way count (the headline, added 2026-12-10): for each crop, take every labeled box of the picture and compute the
share of THAT box's area that lies inside the crop. The crop's score is the LARGEST of these shares (one object at a
time; shares of different objects are never added). Then
    "at least 50 % of a box"         the largest share is 50 % or more (one object is mostly in view)
    "less than 50 % of every box"    some box overlaps the crop, but none reaches 50 %
    "no labeled object"              no box overlaps the crop at all
So 10 % of object A plus 41 % of object B counts as "less than 50 %" (best single object 41 %); two objects at 55 % each
count as ONE crop with "at least 50 %" (the count of such crops with two or more objects is reported too). A crop that
lies inside an object larger than itself (a harbor, a bridge) holds less than 50 % of that box although the object
fills it; these are reported as "crop center on an object" within the "less than 50 %" group.
The crop draws depend only on (repeat seed, epoch, picture), never on the network, so any epoch gives the same shares
up to sampling noise; --epoch N measures another epoch to show it.

SparK hides 60 % of the 7 x 7 patches of its one crop and learns to redraw them, so for SparK the 49 patches of the crop
are labeled too (touches a labeled object / bright, no labeled object / plain background). The hidden patches are drawn
at random, so the share over all patches is the share of what SparK is asked to redraw.

Rows: DINO random and DINO brightness (CropPlacement rows 1 and 2, replayed with CropPlacement's own code, as a
reference that must reproduce its published numbers), LeJEPA random (row 5), LeJEPA brightness (row 6), SparK random
(row 7), and SparK brightness (NOT a run: measured only, to see whether placing SparK's one large crop could matter).
"""
import argparse
import importlib.util
import json
import os
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))
from train_ssl import build_dataset  # noqa: E402  (also puts CropPlacement, RegionSSL, SARDet on sys.path)

from crop_data import PlacedCropDataset  # noqa: E402
from pictures import get_pool, gt_boxes_original, load_original  # noqa: E402
from spots import SpotStore  # noqa: E402


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


CPM = _load("cp_measure", REPO / "CropPlacement" / "measure.py")     # Content (the five labels), CATS, PLAIN: read-only reuse
CATS, PLAIN = CPM.CATS, CPM.PLAIN
COVER = ["ge50", "lt50", "none", "lt50_center_on_object", "two_or_more_ge50"]     # first three add to 100 %
COVER_PLAIN = {"ge50": "at least 50 % of a box", "lt50": "less than 50 % of every box", "none": "no labeled object",
               "lt50_center_on_object": "crop center on an object, yet under 50 % of its box", "two_or_more_ge50": "two or more objects at 50 % or more"}
PATCH_CATS = ["object", "bright_no_object", "background"]
PATCH_PLAIN = {"object": "touches a labeled object", "bright_no_object": "bright, no labeled object", "background": "plain background"}
OUT = Path(os.environ.get("SSLMETHODS_MEASURE_DIR", HERE / "outputs" / "measure"))
LETTER = {"sardet": "S", "fair_tiles": "F", "atrnet": "V"}
BRIGHT = 16          # connected bright pixels that count as "bright, no labeled object" (CropPlacement's main setting)
GRID = 7             # SparK: 224 px crop / 32 px patches


def rows_for(pool):
    """[(row id, plain name, kind)], kind: 'dino' (CropPlacement config) or 'method' (this folder's config, maybe changed)."""
    P = LETTER[pool]
    return [(f"{P}1", "DINO, random crops", "dino", f"{P}1_dino_{pool}", None),
            (f"{P}2", "DINO, brightness rule", "dino", f"{P}2_brightness_{pool}", None),
            (f"{P}5", "LeJEPA, random crops", "method", f"{P}5_lejepa_{pool}", None),
            (f"{P}6", "LeJEPA, brightness rule", "method", f"{P}6_lejepa_brightness_{pool}", None),
            (f"{P}7", "SparK, random crops", "method", f"{P}7_spark_{pool}", None),
            (f"{P}7b", "SparK, brightness rule (measured only, not a run)", "method", f"{P}7_spark_{pool}", "spots")]


def make_dataset(pool, rows, pool_name, kind, cfg_name, force_placement):
    if kind == "dino":
        cfg = json.loads((REPO / "CropPlacement" / "configs" / f"{cfg_name}.json").read_text(encoding="utf-8"))
        crop = {k: v for k, v in cfg["crops"].items() if not k.startswith("_")}
        store = SpotStore(CPM.SPOTS / crop["spots_file"]) if crop["placement"] == "spots" else None
        plan = [("global", 1, 1.0), ("global", 1, 0.1), ("local", 8, 0.5)]            # as CropPlacement/measure.py
        return PlacedCropDataset(rows, pool, plan, crop, store, seed=0), False
    cfg = json.loads((HERE / "configs" / f"{cfg_name}.json").read_text(encoding="utf-8"))
    crop = {k: v for k, v in cfg["crops"].items() if not k.startswith("_")}
    if force_placement == "spots":
        crop.update(placement="spots", spots_file=f"brightness_{pool_name}.npz")
    spark = "spark" in cfg
    plan = [("global", 1, cfg["spark_views"]["blur_p"])] if spark else [("global", cfg["lejepa_views"]["n_global_views"], cfg["lejepa_views"]["blur_p"])]
    aug = {"color_jitter_p": cfg.get("overrides", {}).get("color_jitter_p", 0.8)}
    ds, _ = build_dataset(rows, pool, plan, crop, aug, seed=0)
    return ds, spark


G = {}


def init(pool_name, epoch=0):
    pool = get_pool(pool_name)
    rows = pool.rows()
    G.update(pool=pool, rows=rows, ds={})
    for rid, _, kind, cfg_name, force in rows_for(pool_name):
        G["ds"][rid] = make_dataset(pool, rows, pool_name, kind, cfg_name, force)
        G["ds"][rid][0].set_epoch(epoch)


def box_cover(c, i, j, h, w):
    """(largest share of one labeled box inside the crop, number of boxes with >= 50 % inside, crop center inside a box)."""
    g = c.gt
    if not len(g):
        return 0.0, 0, False
    iw = np.clip(np.minimum(g[:, 2], j + w) - np.maximum(g[:, 0], j), 0, None)
    ih = np.clip(np.minimum(g[:, 3], i + h) - np.maximum(g[:, 1], i), 0, None)
    frac = iw * ih / c.area                                   # one value per object: share of ITS box inside the crop
    cx, cy = j + w / 2, i + h / 2
    return float(frac.max()), int((frac >= 0.5).sum()), bool(((cx >= g[:, 0]) & (cx < g[:, 2]) & (cy >= g[:, 1]) & (cy < g[:, 3])).any())


def cover_counts(c, i, j, h, w):
    best, n, center = box_cover(c, i, j, h, w)
    return np.array([best >= 0.5, 0 < best < 0.5, best == 0, 0 < best < 0.5 and center, n >= 2], np.int64)


def patch_labels(c, i, j, h, w):
    """Labels of the GRID x GRID patches of one crop (original pixels): 0 object, 1 bright no object, 2 plain background."""
    ys = np.round(i + np.arange(GRID + 1) * h / GRID).astype(int)
    xs = np.round(j + np.arange(GRID + 1) * w / GRID).astype(int)
    out = np.zeros((GRID, GRID), np.int8)
    for a in range(GRID):
        for b in range(GRID):
            ph, pw = max(ys[a + 1] - ys[a], 1), max(xs[b + 1] - xs[b], 1)
            lab = c.label(int(ys[a]), int(xs[b]), int(ph), int(pw), min(BRIGHT, int(ph * pw)))
            out[a, b] = 0 if lab <= 2 else lab - 2
    return out


def work(i):
    pool, r = G["pool"], G["rows"][i]
    a = np.asarray(load_original(pool, r), dtype=np.float32)
    gt = gt_boxes_original(pool, r)
    c = CPM.Content(a, gt)
    res = {"src": r.get("source", pool.name), "n_gt": len(gt), "rows": {}}
    for rid, (ds, spark) in G["ds"].items():
        ds[i]
        counts = {"global": np.zeros(len(CATS), np.int64), "local": np.zeros(len(CATS), np.int64)}
        cover = {"global": np.zeros(len(COVER), np.int64), "local": np.zeros(len(COVER), np.int64)}
        sides = []
        patches = np.zeros(len(PATCH_CATS), np.int64)
        for kind, ci, cj, h, w, _k, _fb in ds.last_crops:
            counts[kind][c.label(ci, cj, h, w, BRIGHT)] += 1
            cover[kind] += cover_counts(c, ci, cj, h, w)
            sides.append(int(round((h * w) ** 0.5)))
            if spark:
                patches += np.bincount(patch_labels(c, ci, cj, h, w).ravel(), minlength=len(PATCH_CATS))
        res["rows"][rid] = (counts, sides, patches, cover)
    return res


def summarise(results, pool_name):
    out = {}
    for rid, name, *_ in rows_for(pool_name):
        t = {"name": name}
        for kind in ("global", "local", "all"):
            C = sum((r["rows"][rid][0]["global"] if kind != "local" else 0) + (r["rows"][rid][0]["local"] if kind != "global" else 0) for r in results)
            V = sum((r["rows"][rid][3]["global"] if kind != "local" else 0) + (r["rows"][rid][3]["local"] if kind != "global" else 0) for r in results)
            n = int(np.sum(C))
            if n:
                t[kind] = {"crops": n, "share": {cat: float(C[k] / n) for k, cat in enumerate(CATS)},
                           "box_cover": {cat: float(V[k] / n) for k, cat in enumerate(COVER)}}
        sides = np.array([s for r in results for s in r["rows"][rid][1]])
        t["crop_side_px"] = {f"q{q}": float(np.quantile(sides, q / 100)) for q in (5, 50, 95)}
        Pc = sum(r["rows"][rid][2] for r in results)
        if int(np.sum(Pc)):
            t["patches"] = {"patches": int(np.sum(Pc)), "share": {cat: float(Pc[k] / np.sum(Pc)) for k, cat in enumerate(PATCH_CATS)}}
        out[rid] = t
    return out


def markdown(S, pool_name, meta):
    pct = lambda v: f"{100 * v:.1f} %"   # noqa: E731
    kinds = (("local", "small crops (96 px)"), ("global", "large crops (224 px)"), ("all", "all crops"))
    L = [f"# What each method's crops show, pool {pool_name} ({meta['pictures']:,} pictures, seed 0 = split 1, epoch {meta['epoch']})", "",
         f"Written {meta['written']} by SSLMethods/measure.py. Pictures processed: {meta['pictures']:,} ({'limited trial run' if meta.get('limit') else 'every picture of the pool'}); "
         f"pictures without any labeled object: {meta['pictures_without_labeled_object']:,}. Labeled boxes are read only here.", "",
         "## Two-way count: is at least half of one labeled object in the crop?", "",
         "Per crop: the largest share of ONE labeled box that lies inside the crop (shares of different objects are never added). "
         "The first two number columns add to 100 %; the next two split the second one.", "",
         f"| Method, crop placement | Pictures | Crops | {COVER_PLAIN['ge50']} | less than 50 % of every box, or no object | of which: {COVER_PLAIN['lt50']} | "
         f"of which: {COVER_PLAIN['none']} | {COVER_PLAIN['lt50_center_on_object']} | {COVER_PLAIN['two_or_more_ge50']} |", "|---|---|---|---|---|---|---|---|---|"]
    for rid, t in S.items():
        for kind, label in kinds:
            if kind not in t or (kind == "all" and "local" not in t):
                continue
            b = t[kind]["box_cover"]
            L.append(f"| {t['name']} | {meta['pictures']:,} | {label}, {t[kind]['crops']:,} | {pct(b['ge50'])} | {pct(b['lt50'] + b['none'])} | {pct(b['lt50'])} | "
                     f"{pct(b['none'])} | {pct(b['lt50_center_on_object'])} | {pct(b['two_or_more_ge50'])} |")
    L += ["", "## Five-way label (the earlier measurement; shares add to 100 % in every line)", "",
          "Checked in this order: crop center inside a labeled box = object in the middle; else at least 50 % of one box inside = whole object, "
          "off-center; else any overlap with a box = part of an object only; else (no box touched) a bright cluster of 16 or more pixels = bright, "
          "no labeled object; else plain background. So plain background means no labeled box touched at all and nothing bright.", "",
         "| Method, crop placement | Crops | " + " | ".join(PLAIN[c] for c in CATS) + " | crop side px 5 / 50 / 95 % |", "|---|---|" + "---|" * (len(CATS) + 1)]
    for rid, t in S.items():
        for kind, label in kinds:
            if kind not in t or (kind == "all" and "local" not in t):
                continue
            L.append(f"| {t['name']} | {label}, {t[kind]['crops']:,} | " + " | ".join(pct(t[kind]["share"][c]) for c in CATS)
                     + f" | {' / '.join(f'{x:.0f}' for x in t['crop_side_px'].values()) if kind != 'local' or 'global' not in t else ''} |")
    L += ["", "## SparK only: what its 49 patches per crop show (it must redraw a random 60 % of them)", "",
          "| Method, crop placement | Patches | " + " | ".join(PATCH_PLAIN[c] for c in PATCH_CATS) + " |", "|---|---|---|---|---|"]
    for rid, t in S.items():
        if "patches" in t:
            L.append(f"| {t['name']} | {t['patches']['patches']:,} | " + " | ".join(pct(t["patches"]["share"][c]) for c in PATCH_CATS) + " |")
    return "\n".join(L) + "\n"


def figure(pool_name, name, out_png, epoch=0):
    """One picture: the crops each method trains on (seed 0, epoch 0), frame color = content; SparK's crop with its patch grid."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    if "ds" not in G:
        init(pool_name, epoch)
    pool, rows = G["pool"], G["rows"]
    i = next(k for k, r in enumerate(rows) if r["file_name"] == name)
    a = np.asarray(load_original(pool, rows[i]), dtype=np.float32)
    gt = gt_boxes_original(pool, rows[i])
    c = CPM.Content(a, gt)
    lo, hi = np.percentile(a, 1), np.percentile(a, 99.7)
    col = ["#2e9e44", "#1f8fb3", "#d9a400", "#e8590c", "#8a8f98"]
    pcol = ["#2e9e44", "#e8590c", "#8a8f98"]
    show = [x for x in rows_for(pool_name) if not x[0].endswith("b")]
    fig = plt.figure(figsize=(21, 3.4 + 2.2 * len(show)))
    gs = fig.add_gridspec(1 + len(show), 10, height_ratios=[2.8] + [1] * len(show), hspace=0.62, wspace=0.08)
    ax = fig.add_subplot(gs[0, 0:3])
    ax.imshow(a, cmap="gray", vmin=lo, vmax=hi)
    for b in gt:
        ax.add_patch(Rectangle((b[0], b[1]), b[2] - b[0], b[3] - b[1], fill=False, ec="#33d17a", ls="--", lw=1.4))
    ax.set_title(f"{name} ({rows[i].get('source', pool_name)}), original {a.shape[1]} x {a.shape[0]} px; green dashed = labeled objects", fontsize=9)
    ax.axis("off")
    ax = fig.add_subplot(gs[0, 4:10])
    ax.axis("off")
    for k, cat in enumerate(CATS):
        ax.add_patch(Rectangle((0.02, 0.82 - 0.16 * k), 0.03, 0.1, color=col[k], transform=ax.transAxes))
        ax.text(0.07, 0.87 - 0.16 * k, PLAIN[cat], transform=ax.transAxes, va="center", fontsize=11)
    ax.set_title("Frame color = what the crop shows", fontsize=10, loc="left")
    for row, (rid, label, *_rest) in enumerate(show, 1):
        ds, spark = G["ds"][rid]
        ds[i]
        for j, (kind, ci, cj, h, w, _k, _fb) in enumerate(ds.last_crops):
            lab = c.label(ci, cj, h, w, BRIGHT)
            best = box_cover(c, ci, cj, h, w)[0]
            ax = fig.add_subplot(gs[row, j])
            ax.imshow(a[ci:ci + h, cj:cj + w], cmap="gray", vmin=lo, vmax=hi, aspect="auto", extent=(0, w, h, 0))
            if spark:
                pl = patch_labels(c, ci, cj, h, w)
                for p in range(GRID):
                    for q in range(GRID):
                        ax.add_patch(Rectangle((q * w / GRID, p * h / GRID), w / GRID, h / GRID, fill=False, ec=pcol[pl[p, q]], lw=1.2))
            for sp in ax.spines.values():
                sp.set_edgecolor(col[lab]), sp.set_linewidth(3)
            ax.set_xticks([]), ax.set_yticks([])
            ax.set_title(f"{w} x {h} px -> {224 if kind == 'global' else 96}\n{PLAIN[CATS[lab]]}\nmost of one box in view: {100 * best:.0f} %", fontsize=7, color=col[lab])
            if j == 0:
                ax.set_ylabel(label.replace(", ", "\n"), fontsize=9, weight="bold")
    fig.suptitle("The exact crops each method trains on for this picture (seed 0, epoch " + str(epoch) + "). Crop title: crop size in original pixels -> size the "
                 "network receives; third line = largest share of one labeled box inside the crop. SparK row: the grid shows its 49 patches (green = touches an object, orange = bright, gray = plain).", fontsize=10)
    fig.savefig(out_png, dpi=75, bbox_inches="tight")
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pool", required=True, choices=sorted(LETTER))
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--epoch", type=int, default=0, help="which epoch's crop draws to replay (default 0); other epochs write <pool>_epoch<N> files, no figures")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--figures", nargs="*", default=None, help="picture names to draw (default: a fixed set per pool)")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    rows = get_pool(a.pool).rows()
    idx = list(range(a.limit or len(rows)))
    t0 = time.time()
    results = []
    with Pool(a.workers, initializer=init, initargs=(a.pool, a.epoch)) as p:
        for n, res in enumerate(p.imap_unordered(work, idx, chunksize=32), 1):
            results.append(res)
            if n % 10000 == 0 or n == len(idx):
                print(f"  {n:,}/{len(idx):,} pictures, {time.time() - t0:.0f} s", flush=True)
    S = summarise(results, a.pool)
    meta = {"pool": a.pool, "pictures": len(idx), "pictures_without_labeled_object": int(sum(r["n_gt"] == 0 for r in results)),
            "seed": 0, "epoch": a.epoch, "limit": a.limit, "bright_cluster_px": BRIGHT, "box_cover_categories": COVER_PLAIN, "seconds": round(time.time() - t0),
            "written": time.strftime("%Y-%m-%dT%H:%M:%S"), "categories": PLAIN, "patch_categories": PATCH_PLAIN,
            "rows": {rid: {"name": name, "config": (("CropPlacement/configs/" if kind == "dino" else "SSLMethods/configs/") + cfg + ".json"),
                           "placement_forced_for_measurement": force} for rid, name, kind, cfg, force in rows_for(a.pool)}}
    tag = f"{a.pool}{f'_epoch{a.epoch}' if a.epoch else ''}{f'_limit{a.limit}' if a.limit else ''}"
    (OUT / f"{tag}.json").write_text(json.dumps({"meta": meta, "summary": S}, indent=1), encoding="utf-8")
    md = markdown(S, a.pool, meta)
    (OUT / f"{tag}.md").write_text(md, encoding="utf-8")
    print(md)
    names = [] if a.epoch and a.figures is None else a.figures if a.figures is not None else (
        ["0000006.jpg", "0000042.jpg", "0000110.jpg", "0000312.jpg"] if a.pool == "sardet" else [rows[k]["file_name"] for k in (0, 500, 5000) if k < len(rows)])
    for nm in names:
        figure(a.pool, nm, OUT / f"example_{a.pool}_{Path(nm).stem.replace('#', '_')}.png", a.epoch)
        print("figure", nm, flush=True)


if __name__ == "__main__":
    main()
