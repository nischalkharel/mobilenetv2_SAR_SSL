"""What the spots and the crops actually hold, for every row of one pool: a clear, re-runnable record (CPU only).

    python CropPlacement/measure.py --pool sardet                 # all 94,034 scenes, rows S1-S4 (about 10-15 min, 8 processes)
    python CropPlacement/measure.py --pool sardet --limit 2000    # quick look
    python CropPlacement/measure.py --pool atrnet                 # split 1 chips, rows V1-V4
    python CropPlacement/measure.py --pool fair_tiles             # on CRC (crc/measure.sbatch): the FAIR-CSAR pictures live there
Writes CropPlacement/outputs/measure/<pool>[_limitN].json and .md, and example_<pool>_<picture>.png figures.

Annotation boxes are read ONLY here, to describe; no run ever reads them. Everything is in original picture pixels.

A. Spots (per finder file): pictures with 0 / 1 / ... / 5 spots; share of spots whose point lies on a labeled object;
   share of labeled objects that got at least one spot; per source.
B. Crops (per row, exact replay): each row's real dataset (crop_data.PlacedCropDataset with the row's own config, seed 0 =
   split 1, epoch 0) is asked for every picture; the 10 crops it cuts are recorded on their way out (last_crops) and each
   gets ONE of five labels, which add up to 100 %:
       object in the middle        the crop's centre lies inside a labeled object box
       whole object, off-centre    at least half of some labeled box is inside the crop, not centred
       part of an object only      only a smaller piece of a labeled box is inside
       bright, no labeled object   no labeled object, but a bright cluster: >= 16 connected pixels above the picture's
                                   own 99th percentile (independent of every finder; 8 and 32 px kept as sensitivity)
       plain background            none of the above
   Reported for the 2 global and 8 local crops separately and together, with crop side quantiles (original pixels).
"""
import argparse
import json
import os
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from scipy import ndimage

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "RegionSSL"))
sys.path.insert(0, str(HERE.parent / "SARDet"))
from crop_data import PlacedCropDataset  # noqa: E402
from pictures import get_pool, gt_boxes_original, load_original  # noqa: E402
from spots import SpotStore  # noqa: E402

OUT = Path(os.environ.get("CROPPLACEMENT_MEASURE_DIR", HERE / "outputs" / "measure"))
SPOTS = Path(os.environ.get("CROPPLACEMENT_SPOTS_DIR", HERE / "outputs" / "spots"))
CATS = ["object_centre", "object_whole", "object_part", "bright_no_object", "background"]
PLAIN = {"object_centre": "object in the middle", "object_whole": "whole object, off-center", "object_part": "part of an object only",
         "bright_no_object": "bright, no labeled object", "background": "plain background"}
SENS = (8, 16, 32)
KINDS = ("global", "local")
ROWS = {"sardet": ["S1_dino_sardet", "S2_brightness_sardet", "S3_sarmae_sardet", "S4_dinosar_sardet"],
        "fair_tiles": ["F1_dino_fair_tiles", "F2_brightness_fair_tiles", "F3_sarmae_fair_tiles", "F4_dinosar_fair_tiles"],
        "atrnet": ["V1_dino_atrnet", "V2_brightness_atrnet", "V3_sarmae_atrnet", "V4_dinosar_atrnet"]}   # split 1 pool (65,387 chips)
FINDER_PLAIN = {"dino": "plain DINO (random placement)", "brightness": "brightness rule", "sarmae": "SARMAE attention", "dinosar": "DINOSAR map"}
SEA = {"Shipdataset", "HRSID", "SSDD", "AIR_SARShip"}


def row_config(rid):
    return json.loads((HERE / "configs" / f"{rid}.json").read_text(encoding="utf-8"))


def integral(a):
    return np.pad(a.astype(np.int64).cumsum(0).cumsum(1), ((1, 0), (1, 0)))


class Content:
    def __init__(self, a, gt):
        p99 = np.percentile(a, 99)
        m = (a > p99) if p99 < a.max() else (a >= p99)
        lab, _ = ndimage.label(m)
        sizes = np.bincount(lab.ravel())
        sizes[0] = 0
        self.I = {k: integral(sizes[lab] >= k) for k in SENS}
        self.gt = gt.astype(np.float64)
        g = self.gt
        self.area = np.maximum((g[:, 2] - g[:, 0]) * (g[:, 3] - g[:, 1]), 1e-6) if len(g) else np.zeros(0)

    def label(self, i, j, h, w, k):
        g = self.gt
        if len(g):
            cx, cy = j + w / 2, i + h / 2
            if ((cx >= g[:, 0]) & (cx < g[:, 2]) & (cy >= g[:, 1]) & (cy < g[:, 3])).any():
                return 0
            iw = np.clip(np.minimum(g[:, 2], j + w) - np.maximum(g[:, 0], j), 0, None)
            ih = np.clip(np.minimum(g[:, 3], i + h) - np.maximum(g[:, 1], i), 0, None)
            frac = iw * ih / self.area
            if (frac >= 0.5).any():
                return 1
            if (frac > 0).any():
                return 2
        I = self.I[k]
        return 3 if int(I[i + h, j + w] - I[i, j + w] - I[i + h, j] + I[i, j]) >= k else 4


G = {}


def init(pool_name, rids, limit):
    pool = get_pool(pool_name)
    rows = pool.rows()
    G.update(pool=pool, rows=rows, ds={}, finders={})
    plan = [("global", 1, 1.0), ("global", 1, 0.1), ("local", 8, 0.5)]
    for rid in rids:
        cfg = row_config(rid)
        crop = {k: v for k, v in cfg["crops"].items() if not k.startswith("_")}
        store = SpotStore(SPOTS / crop["spots_file"]) if crop["placement"] == "spots" else None
        G["ds"][rid] = PlacedCropDataset(rows, pool, plan, crop, store, seed=0)
        if store is not None:
            G["finders"][rid.split("_")[1]] = store


def work(i):
    pool, r = G["pool"], G["rows"][i]
    a = np.asarray(load_original(pool, r), dtype=np.float32)
    gt = gt_boxes_original(pool, r)
    c = Content(a, gt)
    res = {"src": r.get("source", pool.name), "n_gt": len(gt), "rows": {}, "spots": {}}
    for rid, ds in G["ds"].items():
        ds[i]
        counts = np.zeros((len(KINDS), len(SENS), len(CATS)), np.int32)
        sides = []
        for kind, ci, cj, h, w, k, fb in ds.last_crops:
            for s, kk in enumerate(SENS):
                counts[KINDS.index(kind), s, c.label(ci, cj, h, w, kk)] += 1
            sides.append((KINDS.index(kind), int(round((h * w) ** 0.5))))
        res["rows"][rid] = (counts, sides)
    for f, st in G["finders"].items():
        pts, _ = st.get(r["file_name"])
        on = [bool(len(gt) and ((gt[:, 0] <= x) & (x < gt[:, 2]) & (gt[:, 1] <= y) & (y < gt[:, 3])).any()) for x, y in pts]
        covered = sum(any(b[0] <= x < b[2] and b[1] <= y < b[3] for x, y in pts) for b in gt)
        res["spots"][f] = (len(pts), sum(on), covered)
    return res


def summarise(results, rids, finders):
    def crop_table(sel):
        out = {}
        for rid in rids:
            C = sum(r["rows"][rid][0] for r in sel)
            sides = np.array([s for r in sel for s in r["rows"][rid][1]])
            t = {}
            for name, ks in (("global", [0]), ("local", [1]), ("all", [0, 1])):
                n = int(C[ks, 1].sum())
                t[name] = {"crops": n, "share": {cat: float(C[ks, 1, j].sum() / max(n, 1)) for j, cat in enumerate(CATS)},
                           "sensitivity": {str(k): {cat: float(C[ks, s, j].sum() / max(n, 1)) for j, cat in enumerate(CATS)} for s, k in enumerate(SENS)},
                           "side_px": {f"q{q}": float(np.quantile(sides[np.isin(sides[:, 0], ks), 1], q / 100)) for q in (5, 50, 95)} if len(sides) else {}}
            out[rid] = t
        return out

    def spot_table(sel):
        out = {}
        for f in finders:
            n = np.array([r["spots"][f][0] for r in sel])
            on = sum(r["spots"][f][1] for r in sel)
            cov = sum(r["spots"][f][2] for r in sel)
            obj = sum(r["n_gt"] for r in sel)
            out[f] = {"pictures_by_spot_count": {str(k): int((n == k).sum()) for k in range(6)}, "spots": int(n.sum()),
                      "spots_on_labeled_object": float(on / max(n.sum(), 1)), "labeled_objects_with_a_spot": float(cov / max(obj, 1)),
                      "labeled_objects": int(obj)}
        return out

    srcs = sorted({r["src"] for r in results})
    groups = {"all": results}
    if any(s in SEA for s in srcs):
        groups["sea_sources"] = [r for r in results if r["src"] in SEA]
        groups["land_sources"] = [r for r in results if r["src"] not in SEA]
    for s in srcs:
        groups[f"source:{s}"] = [r for r in results if r["src"] == s]
    return {g: {"pictures": len(sel), "pictures_without_labeled_object": int(sum(r["n_gt"] == 0 for r in sel)),
                "crops": crop_table(sel), "spots": spot_table(sel)} for g, sel in groups.items() if sel}


def markdown(S, pool, rids, meta):
    L = [f"# Spots and crops, pool {pool} ({S['all']['pictures']:,} pictures, seed 0 = split 1, epoch 0)", "",
         f"Written {meta['written']} by CropPlacement/measure.py. Labeled boxes read only here. Pictures without a labeled object: "
         f"{S['all']['pictures_without_labeled_object']:,}.", ""]
    for g, v in S.items():
        if g.startswith("source:") and g != "all":
            continue
        L += [f"## {g.replace('_', ' ')} ({v['pictures']:,} pictures)", "", "Spots:", "",
              "| finder | pictures with 0 / 1 / 2 / 3 / 4 / 5 spots | spots on a labeled object | labeled objects with a spot |", "|---|---|---|---|"]
        for f, s in v["spots"].items():
            L.append(f"| {FINDER_PLAIN[f]} | {' / '.join(f'{s['pictures_by_spot_count'][str(k)]:,}' for k in range(6))} | "
                     f"{100 * s['spots_on_labeled_object']:.1f} % | {100 * s['labeled_objects_with_a_spot']:.1f} % |")
        L += ["", "Crops (shares add to 100 %):", "", "| row, crops | " + " | ".join(PLAIN[c] for c in CATS) + " | side px 5/50/95 % |",
              "|---|" + "---|" * (len(CATS) + 1)]
        for rid in rids:
            for kind in ("all", "global", "local"):
                t = v["crops"][rid][kind]
                L.append(f"| {rid} {FINDER_PLAIN[rid.split('_')[1]]}, {kind} | " + " | ".join(f"{100 * t['share'][c]:.1f} %" for c in CATS)
                         + f" | {' / '.join(f'{x:.0f}' for x in t['side_px'].values())} |")
        L.append("")
    L += ["## Per source, all crops: middle / off-center / part / bright no object / background (%)", "",
          "| source | pictures | " + " | ".join(rids) + " |", "|---|---|" + "---|" * len(rids)]
    for g, v in S.items():
        if g.startswith("source:"):
            L.append(f"| {g[7:]} | {v['pictures']:,} | " + " | ".join(
                " / ".join(f"{100 * v['crops'][rid]['all']['share'][c]:.0f}" for c in CATS) for rid in rids) + " |")
    return "\n".join(L) + "\n"


def figure(pool_name, rids, name, out_png):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    init(pool_name, rids, 0)
    pool, rows = G["pool"], G["rows"]
    i = next(k for k, r in enumerate(rows) if r["file_name"] == name)
    r = rows[i]
    a = np.asarray(load_original(pool, r), dtype=np.float32)
    gt = gt_boxes_original(pool, r)
    c = Content(a, gt)
    lo, hi = np.percentile(a, 1), np.percentile(a, 99.7)
    col = ["#2e9e44", "#1f8fb3", "#d9a400", "#e8590c", "#8a8f98"]
    fig = plt.figure(figsize=(20, 3.2 + 2.3 * len(rids)))
    gs = fig.add_gridspec(1 + len(rids), 12, height_ratios=[2.6] + [1] * len(rids), hspace=0.45, wspace=0.08)
    ax = fig.add_subplot(gs[0, 0:3])
    ax.imshow(a, cmap="gray", vmin=lo, vmax=hi)
    for b in gt:
        ax.add_patch(Rectangle((b[0], b[1]), b[2] - b[0], b[3] - b[1], fill=False, ec="#33d17a", ls="--", lw=1.4))
    marks = {"brightness": ("#22d3ee", "o"), "sarmae": ("#c084fc", "s"), "dinosar": ("#ff6b6b", "^")}
    for f, st in G["finders"].items():
        pts, _ = st.get(name)
        for x, y in pts:
            ax.plot(x, y, marks[f][1], mfc="none", mec=marks[f][0], ms=9, mew=1.6)
    ax.set_title(f"{name} ({r.get('source', pool_name)}), original {a.shape[1]}x{a.shape[0]} px\ngreen dashed = labeled objects; spots: "
                 + ", ".join(f"{FINDER_PLAIN[f]} {marks[f][1]}" for f in G["finders"]), fontsize=8)
    ax.axis("off")
    for row, rid in enumerate(rids, 1):
        G["ds"][rid][i]
        for j, (kind, ci, cj, h, w, k, fb) in enumerate(G["ds"][rid].last_crops):
            lab = c.label(ci, cj, h, w, 16)
            ax = fig.add_subplot(gs[row, j])
            out = 224 if kind == "global" else 96
            crop = a[ci:ci + h, cj:cj + w]
            ax.imshow(crop, cmap="gray", vmin=lo, vmax=hi, aspect="auto")
            for sp in ax.spines.values():
                sp.set_edgecolor(col[lab]), sp.set_linewidth(3)
            ax.set_xticks([]), ax.set_yticks([])
            ax.set_title(f"{kind} {w}x{h}->{out}\n{PLAIN[CATS[lab]]}", fontsize=6, color=col[lab])
            if j == 0:
                ax.set_ylabel(f"{rid.split('_')[0]}\n{FINDER_PLAIN[rid.split('_')[1]]}", fontsize=8, weight="bold")
    fig.suptitle(f"The exact 10 crops each row trains on for this picture (seed 0, epoch 0). Crop titles: crop width x height in original "
                 "pixels -> size the network receives; frame colour = content. Augmentation not shown; display contrast stretched.", fontsize=9)
    fig.savefig(out_png, dpi=75, bbox_inches="tight")
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pool", required=True, choices=sorted(ROWS))
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--rows", nargs="*", help="subset of the pool's rows (default all four; a row whose spot file is missing must be left out)")
    ap.add_argument("--figures", nargs="*", default=None, help="picture names to draw (default: a fixed set per pool)")
    a = ap.parse_args()
    rids = a.rows or ROWS[a.pool]
    OUT.mkdir(parents=True, exist_ok=True)
    pool = get_pool(a.pool)
    rows = pool.rows()
    idx = list(range(a.limit or len(rows)))
    t0 = time.time()
    results = []
    with Pool(a.workers, initializer=init, initargs=(a.pool, rids, a.limit)) as p:
        for n, res in enumerate(p.imap_unordered(work, idx, chunksize=32), 1):
            results.append(res)
            if n % 10000 == 0 or n == len(idx):
                print(f"  {n:,}/{len(idx):,} pictures, {time.time() - t0:.0f} s", flush=True)
    finders = [r.split("_")[1] for r in rids if row_config(r)["crops"]["placement"] == "spots"]
    S = summarise(results, rids, finders)
    meta = {"pool": a.pool, "rows": rids, "pictures": len(idx), "seed": 0, "epoch": 0, "seconds": round(time.time() - t0),
            "written": time.strftime("%Y-%m-%dT%H:%M:%S"), "categories": PLAIN, "bright_cluster_px": 16, "sensitivity_px": list(SENS),
            "spot_files": {f: {"file": str(SPOTS / row_config(r)['crops']['spots_file']), "sha256": SpotStore(SPOTS / row_config(r)['crops']['spots_file']).sha256}
                           for r, f in zip([x for x in rids if row_config(x)['crops']['placement'] == 'spots'], finders)},
            "configs": {r: row_config(r) for r in rids}}
    tag = f"{a.pool}{f'_limit{a.limit}' if a.limit else ''}"
    (OUT / f"{tag}.json").write_text(json.dumps({"meta": meta, "summary": S}, indent=1), encoding="utf-8")
    (OUT / f"{tag}.md").write_text(markdown(S, a.pool, rids, meta), encoding="utf-8")
    print(markdown(S, a.pool, rids, meta))
    names = a.figures if a.figures is not None else (
        ["0000006.jpg", "0000042.jpg", "0000110.jpg", "0000312.jpg", "0000003.jpg", "0000002.png"] if a.pool == "sardet" else [rows[k]["file_name"] for k in (0, 500, 5000)])
    for nm in names:
        figure(a.pool, rids, nm, OUT / f"example_{a.pool}_{Path(nm).stem.replace('#', '_')}.png")
        print("figure", nm, flush=True)


if __name__ == "__main__":
    main()
