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


def init(pool_name):
    pool = get_pool(pool_name)
    rows = pool.rows()
    G.update(pool=pool, rows=rows, ds={})
    for rid, _, kind, cfg_name, force in rows_for(pool_name):
        G["ds"][rid] = make_dataset(pool, rows, pool_name, kind, cfg_name, force)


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
        sides = []
        patches = np.zeros(len(PATCH_CATS), np.int64)
        for kind, ci, cj, h, w, _k, _fb in ds.last_crops:
            counts[kind][c.label(ci, cj, h, w, BRIGHT)] += 1
            sides.append(int(round((h * w) ** 0.5)))
            if spark:
                patches += np.bincount(patch_labels(c, ci, cj, h, w).ravel(), minlength=len(PATCH_CATS))
        res["rows"][rid] = (counts, sides, patches)
    return res


def summarise(results, pool_name):
    out = {}
    for rid, name, *_ in rows_for(pool_name):
        t = {"name": name}
        for kind in ("global", "local", "all"):
            C = sum((r["rows"][rid][0]["global"] if kind != "local" else 0) + (r["rows"][rid][0]["local"] if kind != "global" else 0) for r in results)
            n = int(np.sum(C))
            if n:
                t[kind] = {"crops": n, "share": {cat: float(C[k] / n) for k, cat in enumerate(CATS)}}
        sides = np.array([s for r in results for s in r["rows"][rid][1]])
        t["crop_side_px"] = {f"q{q}": float(np.quantile(sides, q / 100)) for q in (5, 50, 95)}
        Pc = sum(r["rows"][rid][2] for r in results)
        if int(np.sum(Pc)):
            t["patches"] = {"patches": int(np.sum(Pc)), "share": {cat: float(Pc[k] / np.sum(Pc)) for k, cat in enumerate(PATCH_CATS)}}
        out[rid] = t
    return out


def markdown(S, pool_name, meta):
    pct = lambda v: f"{100 * v:.1f} %"   # noqa: E731
    L = [f"# What each method's crops show, pool {pool_name} ({meta['pictures']:,} pictures, seed 0 = split 1, epoch 0)", "",
         f"Written {meta['written']} by SSLMethods/measure.py. Labeled boxes are read only here. Pictures without a labeled object: "
         f"{meta['pictures_without_labeled_object']:,}. Shares add to 100 % in every line.", "",
         "| Method, crop placement | Crops | " + " | ".join(PLAIN[c] for c in CATS) + " | crop side px 5 / 50 / 95 % |", "|---|---|" + "---|" * (len(CATS) + 1)]
    for rid, t in S.items():
        for kind, label in (("local", "small crops (96 px)"), ("global", "large crops (224 px)"), ("all", "all crops")):
            if kind not in t or (kind == "all" and "local" not in t):
                continue
            L.append(f"| {t['name']} | {label}, {t[kind]['crops']:,} | " + " | ".join(pct(t[kind]["share"][c]) for c in CATS)
                     + f" | {' / '.join(f'{x:.0f}' for x in t['crop_side_px'].values()) if kind != 'local' or 'global' not in t else ''} |")
    L += ["", "SparK only: what its 49 patches per crop show (it must redraw a random 60 % of them):", "",
          "| Method, crop placement | Patches | " + " | ".join(PATCH_PLAIN[c] for c in PATCH_CATS) + " |", "|---|---|---|---|---|"]
    for rid, t in S.items():
        if "patches" in t:
            L.append(f"| {t['name']} | {t['patches']['patches']:,} | " + " | ".join(pct(t["patches"]["share"][c]) for c in PATCH_CATS) + " |")
    return "\n".join(L) + "\n"


def figure(pool_name, name, out_png):
    """One picture: the crops each method trains on (seed 0, epoch 0), frame color = content; SparK's crop with its patch grid."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    if "ds" not in G:
        init(pool_name)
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
    gs = fig.add_gridspec(1 + len(show), 10, height_ratios=[2.8] + [1] * len(show), hspace=0.5, wspace=0.08)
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
            ax.set_title(f"{w} x {h} px -> {224 if kind == 'global' else 96}\n{PLAIN[CATS[lab]]}", fontsize=7, color=col[lab])
            if j == 0:
                ax.set_ylabel(label.replace(", ", "\n"), fontsize=9, weight="bold")
    fig.suptitle("The exact crops each method trains on for this picture (seed 0, epoch 0). Crop title: crop size in original pixels -> size the "
                 "network receives. SparK row: the grid shows its 49 patches (green = touches an object, orange = bright, gray = plain).", fontsize=10)
    fig.savefig(out_png, dpi=75, bbox_inches="tight")
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pool", required=True, choices=sorted(LETTER))
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--figures", nargs="*", default=None, help="picture names to draw (default: a fixed set per pool)")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    rows = get_pool(a.pool).rows()
    idx = list(range(a.limit or len(rows)))
    t0 = time.time()
    results = []
    with Pool(a.workers, initializer=init, initargs=(a.pool,)) as p:
        for n, res in enumerate(p.imap_unordered(work, idx, chunksize=32), 1):
            results.append(res)
            if n % 10000 == 0 or n == len(idx):
                print(f"  {n:,}/{len(idx):,} pictures, {time.time() - t0:.0f} s", flush=True)
    S = summarise(results, a.pool)
    meta = {"pool": a.pool, "pictures": len(idx), "pictures_without_labeled_object": int(sum(r["n_gt"] == 0 for r in results)),
            "seed": 0, "epoch": 0, "bright_cluster_px": BRIGHT, "seconds": round(time.time() - t0),
            "written": time.strftime("%Y-%m-%dT%H:%M:%S"), "categories": PLAIN, "patch_categories": PATCH_PLAIN,
            "rows": {rid: {"name": name, "config": (("CropPlacement/configs/" if kind == "dino" else "SSLMethods/configs/") + cfg + ".json"),
                           "placement_forced_for_measurement": force} for rid, name, kind, cfg, force in rows_for(a.pool)}}
    tag = f"{a.pool}{f'_limit{a.limit}' if a.limit else ''}"
    (OUT / f"{tag}.json").write_text(json.dumps({"meta": meta, "summary": S}, indent=1), encoding="utf-8")
    md = markdown(S, a.pool, meta)
    (OUT / f"{tag}.md").write_text(md, encoding="utf-8")
    print(md)
    names = a.figures if a.figures is not None else (
        ["0000006.jpg", "0000042.jpg", "0000110.jpg", "0000312.jpg"] if a.pool == "sardet" else [rows[k]["file_name"] for k in (0, 500, 5000) if k < len(rows)])
    for nm in names:
        figure(a.pool, nm, OUT / f"example_{a.pool}_{Path(nm).stem.replace('#', '_')}.png")
        print("figure", nm, flush=True)


if __name__ == "__main__":
    main()
