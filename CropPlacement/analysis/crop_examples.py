"""Example pictures for the crop-content finding: the exact small SSL training crops of each crop style on real pool pictures,
drawn together with the dataset's own labeled boxes. CPU only, a few seconds per picture.

    python CropPlacement/analysis/crop_examples.py --pool sardet --n 12
    python CropPlacement/analysis/crop_examples.py --pool atrnet --n 12
    python CropPlacement/analysis/crop_examples.py --pool fair_tiles --n 12      # uses the pool tiles that are on this machine

Nothing new is invented here: the crops come from CropPlacement/measure.py's own replay (its init(), the same
PlacedCropDataset with each row's config, seed 0 = repeat 1, epoch 0) and each crop's group from measure.py's Content.label,
so every crop drawn is one that the chart on the results page counted. Labeled boxes are read only to draw and sort.

Picture choice (fixed, seed 0): pool pictures with at least one labeled box. SARDet-100K: spread over its source datasets.
FAIR-CSAR: only tiles whose picture file is on this machine. Writes
  tracker/web/findings/img/<pool>/<k>_<row>.jpg        the picture, labeled boxes, finder spots and the 8 small crops
  tracker/web/findings/img/<pool>/<k>_<row>_crops.jpg  the 8 small crops as the network receives them (96 x 96)
  tracker/web/findings/crop_examples_<pool>.json       pictures, each crop's group, counts, and the full-pool table
"""
import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
CP = HERE.parent
REPO = CP.parent
sys.path.insert(0, str(CP))
import measure as M  # noqa: E402  (init, G, Content, ROWS: the same replay and labels as the full-pool count)
from pictures import gt_boxes_original, load_original  # noqa: E402

OUT = REPO / "tracker" / "web" / "findings"
GROUPS = ["object in the center", "at least half an object", "less than half an object", "no object"]
COLORS = [(0, 212, 255), (164, 120, 255), (255, 159, 28), (170, 176, 184)]      # same order as GROUPS
BOX = (61, 213, 109)                                                           # labeled boxes: green, dashed
STYLE = {"dino": "Random (plain DINO)", "brightness": "Brightness rule", "sarmae": "SARMAE", "dinosar": "DINOSAR map"}
SHOW = 360                                                                     # smallest drawn width of the picture, px
SHOW_MAX = 640                                                                 # big scenes are drawn up to this width so zooming shows small objects


def group_of(label):
    """measure.py's five labels -> the four groups on the page (bright-but-unlabeled and plain background = no object)."""
    return min(label, 3)


def stretch(a):
    lo, hi = np.percentile(a, 1), np.percentile(a, 99.7)
    return np.clip((a - lo) / max(hi - lo, 1e-6) * 255, 0, 255).astype(np.uint8)


def dashed_rect(d, x0, y0, x1, y1, color, width=2, dash=6):
    for (ax, ay, bx, by) in ((x0, y0, x1, y0), (x1, y0, x1, y1), (x1, y1, x0, y1), (x0, y1, x0, y0)):
        n = max(1, int(np.hypot(bx - ax, by - ay) // dash))
        for k in range(0, n, 2):
            t0, t1 = k / n, min(1, (k + 1) / n)
            d.line([(ax + (bx - ax) * t0, ay + (by - ay) * t0), (ax + (bx - ax) * t1, ay + (by - ay) * t1)], fill=color, width=width)


def draw_picture(a8, gt, crops, spots, scale):
    """a8: stretched uint8 picture. crops: [(i, j, h, w, group)]. Returns an RGB picture scale times the original size."""
    H, W = a8.shape
    im = Image.fromarray(a8).convert("RGB").resize((round(W * scale), round(H * scale)), Image.BILINEAR)
    d = ImageDraw.Draw(im)
    for b in gt:
        dashed_rect(d, b[0] * scale, b[1] * scale, b[2] * scale, b[3] * scale, BOX, width=2)
    for i, j, h, w, g in sorted(crops, key=lambda c: -c[4]):          # "no object" first, "object in the center" on top
        d.rectangle([j * scale, i * scale, (j + w) * scale - 1, (i + h) * scale - 1], outline=COLORS[g], width=2)
    for x, y in spots:
        x, y, r = x * scale, y * scale, 6
        d.ellipse([x - r, y - r, x + r, y + r], outline=(255, 255, 255), width=2)
        d.line([(x - 2, y), (x + 2, y)], fill=(255, 255, 255), width=1)
    return im


def draw_crops(a8, crops, side=96, gap=6, per_row=4):
    """The 8 small crops resized to 96 x 96 as the network receives them, each framed in its group's color."""
    rows = (len(crops) + per_row - 1) // per_row
    sheet = Image.new("RGB", (per_row * (side + gap) + gap, rows * (side + gap) + gap), (24, 26, 30))
    for n, (i, j, h, w, g) in enumerate(crops):
        tile = Image.fromarray(a8[i:i + h, j:j + w]).convert("RGB").resize((side, side), Image.BILINEAR)
        x, y = gap + (n % per_row) * (side + gap), gap + (n // per_row) * (side + gap)
        sheet.paste(tile, (x, y))
        ImageDraw.Draw(sheet).rectangle([x - 3, y - 3, x + side + 2, y + side + 2], outline=COLORS[g], width=3)
    return sheet


def choose(pool, rows, n, rng):
    if pool.name == "fair_tiles":
        fp, _ = pool._fp()
        cand = [k for k, r in enumerate(rows) if fp.png_path(r["official_split"], r["slice"]).exists() and len(pool.gt_boxes(r))]
        return sorted(rng.choice(cand, min(n, len(cand)), replace=False).tolist())
    by_src = defaultdict(list)
    for k in rng.permutation(len(rows)):
        by_src[rows[k].get("source", pool.name)].append(int(k))
    picked, srcs = [], sorted(by_src)
    while len(picked) < n and any(by_src.values()):                 # one from each source in turn (SARDet-100K); plain random otherwise
        for s in srcs:
            while by_src[s]:
                k = by_src[s].pop()
                if len(gt_boxes_original(pool, rows[k])):
                    picked.append(k)
                    break
            if len(picked) == n:
                break
    return sorted(picked)


def full_table(pool_name, rids):
    S = json.loads((CP / "outputs" / "measure" / f"{pool_name}.json").read_text(encoding="utf-8"))["summary"]["all"]
    t = {}
    for rid in rids:
        sh = S["crops"][rid]["local"]["share"]
        t[rid] = [sh["object_centre"], sh["object_whole"], sh["object_part"], sh["bright_no_object"] + sh["background"]]
    spots = {}                                                       # how often each finder found a spot (no spot = random crops)
    for rid in rids:
        f = S.get("spots", {}).get(rid.split("_")[1])
        if f:
            by = f["pictures_by_spot_count"]
            spots[rid] = {"pictures_with_a_spot": 1 - by["0"] / S["pictures"], "spots_on_labeled_object": f["spots_on_labeled_object"]}
    return {"pictures": S["pictures"], "small_crops_per_row": S["crops"][rids[0]]["local"]["crops"], "shares": t, "spots": spots}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pool", required=True, choices=sorted(M.ROWS))
    ap.add_argument("--n", type=int, default=12)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    rids = M.ROWS[a.pool]
    M.init(a.pool, rids, 0)
    pool, rows = M.G["pool"], M.G["rows"]
    img_dir = OUT / "img" / a.pool
    img_dir.mkdir(parents=True, exist_ok=True)
    pics = []
    for n, k in enumerate(choose(pool, rows, a.n, np.random.default_rng(a.seed))):
        r = rows[k]
        arr = np.asarray(load_original(pool, r), dtype=np.float32)
        gt = gt_boxes_original(pool, r)
        content = M.Content(arr, gt)
        a8, scale = stretch(arr), max(SHOW, min(arr.shape[1], SHOW_MAX)) / arr.shape[1]
        rec = {"name": r["file_name"], "source": r.get("source", ""), "size": [int(arr.shape[1]), int(arr.shape[0])],
               "labeled_boxes": int(len(gt)), "rows": {}}
        for rid in rids:
            ds = M.G["ds"][rid]
            ds[k]                                                      # replays this picture's crops into ds.last_crops
            small = [(ci, cj, h, w, group_of(content.label(ci, cj, h, w, 16))) for kind, ci, cj, h, w, s, fb in ds.last_crops if kind == "local"]
            finder = rid.split("_")[1]
            spots = M.G["finders"][finder].get(r["file_name"])[0] if finder in M.G["finders"] else []
            draw_picture(a8, gt, small, spots, scale).save(img_dir / f"{n:02d}_{rid}.jpg", quality=90)
            draw_crops(a8, small).save(img_dir / f"{n:02d}_{rid}_crops.jpg", quality=90)
            rec["rows"][rid] = {"style": STYLE[finder], "groups": [c[4] for c in small],
                                "counts": [sum(c[4] == g for c in small) for g in range(4)], "spots": len(spots),
                                "img": f"findings/img/{a.pool}/{n:02d}_{rid}.jpg", "crops_img": f"findings/img/{a.pool}/{n:02d}_{rid}_crops.jpg"}
        pics.append(rec)
        print(f"  {n + 1}/{a.n} {r['file_name']} ({rec['source']}): " +
              "; ".join(f"{STYLE[rid.split('_')[1]]} {rec['rows'][rid]['counts']}" for rid in rids), flush=True)
    out = {"pool": a.pool, "rows": rids, "styles": {rid: STYLE[rid.split("_")[1]] for rid in rids}, "groups": GROUPS,
           "colors": ["#%02x%02x%02x" % c for c in COLORS], "box_color": "#%02x%02x%02x" % BOX,
           "replay": "CropPlacement/measure.py init + Content.label, seed 0 (repeat 1), epoch 0, the 8 small crops",
           "full_pool": full_table(a.pool, rids), "pictures": pics}
    (OUT / f"crop_examples_{a.pool}.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(f"wrote {OUT / f'crop_examples_{a.pool}.json'} and {len(pics) * len(rids) * 2} pictures in {img_dir}")


if __name__ == "__main__":
    main()
