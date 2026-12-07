"""Example pictures for the crop-content finding: the exact small SSL training crops of each crop style on real pool pictures,
drawn together with the dataset's own labeled boxes. CPU only, a few seconds per picture.

    python CropPlacement/analysis/crop_examples.py --pool sardet --n 12
    python CropPlacement/analysis/crop_examples.py --pool atrnet --n 12
    python CropPlacement/analysis/crop_examples.py --pool fair_tiles --n 12      # uses the pool tiles that are on this machine

Nothing new is invented here: the crops come from CropPlacement/measure.py's own replay (its init(), the same
PlacedCropDataset with each row's config, seed 0 = repeat 1, epoch 0) and each crop's group from measure.py's Content.label,
so every crop drawn is one that the chart on the results page counted. Labeled boxes are read only to draw and sort.

Picture choice (fixed, seed 0): pool pictures with at least one labeled box. SARDet-100K: spread over its source datasets.
FAIR-CSAR: only tiles whose picture file is on this machine. Labeled objects are numbered top to bottom, left to right.
Writes
  tracker/web/findings/img/<pool>/<k>_gt.jpg            the picture with only its numbered labeled boxes (ground truth)
  tracker/web/findings/img/<pool>/<k>_<row>.jpg         the picture, labeled boxes, finder spots and the 8 numbered small crops
  tracker/web/findings/img/<pool>/<k>_<row>_c<m>.jpg    small crop m as the network receives it (96 x 96, shown enlarged
                                                        to 192 px) with the part of each labeled box that falls inside it
  tracker/web/findings/crop_examples_<pool>.json        pictures, each crop's group and the share of each labeled box
                                                        inside it (the same overlap measure.py's groups use), counts, and
                                                        the full-pool table
"""
import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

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
NET = 96                                                                       # small-crop size the network receives
TILE = 192                                                                     # the 96 px crop drawn enlarged 2x so box outlines stay readable
FONT = ImageFont.load_default(size=13)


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


def tag(d, x, y, text, color, limit=None):
    """A small filled number tag with its top-left at (x, y), kept inside limit=(W, H) if given."""
    x0, y0, x1, y1 = d.textbbox((0, 0), text, font=FONT)
    tw, th = x1 - x0 + 6, y1 - y0 + 4
    if limit:
        x, y = min(max(x, 0), limit[0] - tw), min(max(y, 0), limit[1] - th)
    d.rectangle([x, y, x + tw, y + th], fill=color)
    d.text((x + 3 - x0, y + 2 - y0), text, fill=(0, 0, 0), font=FONT)


def draw_gt(a8, gt, scale):
    """The picture with only its labeled boxes, numbered (ground truth)."""
    H, W = a8.shape
    im = Image.fromarray(a8).convert("RGB").resize((round(W * scale), round(H * scale)), Image.BILINEAR)
    d = ImageDraw.Draw(im)
    for b in gt:
        dashed_rect(d, b[0] * scale, b[1] * scale, b[2] * scale, b[3] * scale, BOX, width=2)
    for n, b in enumerate(gt):
        tag(d, b[0] * scale, b[1] * scale - 18, str(n + 1), BOX, im.size)
    return im


def draw_picture(a8, gt, crops, spots, scale):
    """a8: stretched uint8 picture. crops: [(i, j, h, w, group)] in replay order, numbered 1-8. Returns an RGB picture
    scale times the original size."""
    H, W = a8.shape
    im = Image.fromarray(a8).convert("RGB").resize((round(W * scale), round(H * scale)), Image.BILINEAR)
    d = ImageDraw.Draw(im)
    for b in gt:
        dashed_rect(d, b[0] * scale, b[1] * scale, b[2] * scale, b[3] * scale, BOX, width=2)
    order = sorted(range(len(crops)), key=lambda m: -crops[m][4])      # "no object" first, "object in the center" on top
    for m in order:
        i, j, h, w, g = crops[m]
        d.rectangle([j * scale, i * scale, (j + w) * scale - 1, (i + h) * scale - 1], outline=COLORS[g], width=2)
    for m in order:
        i, j, h, w, g = crops[m]
        tag(d, j * scale + 2, i * scale + 2, str(m + 1), COLORS[g], im.size)
    for x, y in spots:
        x, y, r = x * scale, y * scale, 6
        d.ellipse([x - r, y - r, x + r, y + r], outline=(255, 255, 255), width=2)
        d.line([(x - 2, y), (x + 2, y)], fill=(255, 255, 255), width=1)
    return im


def draw_tile(a8, gt, crop, num):
    """One small crop as the network receives it (resized to 96 x 96), enlarged to 192 px for display, framed in its
    group's color, with the part of every labeled box that falls inside it (dashed green, numbered)."""
    i, j, h, w, g = crop
    t = Image.fromarray(a8[i:i + h, j:j + w]).convert("RGB").resize((NET, NET), Image.BILINEAR).resize((TILE, TILE), Image.BILINEAR)
    d = ImageDraw.Draw(t)
    sx, sy = TILE / w, TILE / h
    for n, b in enumerate(gt):
        x0, y0, x1, y1 = (b[0] - j) * sx, (b[1] - i) * sy, (b[2] - j) * sx, (b[3] - i) * sy
        if x1 <= 0 or y1 <= 0 or x0 >= TILE or y0 >= TILE:
            continue
        dashed_rect(d, x0, y0, x1, y1, BOX, width=2)                    # lines outside the tile are clipped by PIL
        tag(d, x0 + 2, y0 + 2, str(n + 1), BOX, (TILE, TILE))
    tag(d, 0, 0, f"crop {num}", COLORS[g])
    d.rectangle([0, 0, TILE - 1, TILE - 1], outline=COLORS[g], width=4)
    return t


def inside(gt, crop):
    """Share of each labeled box's area inside the crop, as measure.py's Content.label computes it, plus the boxes that
    hold the crop's center point. Returns ([[object number, share], ...] largest first, only shares > 0, [numbers])."""
    i, j, h, w, _ = crop
    if not len(gt):
        return [], []
    g = gt.astype(np.float64)
    area = np.maximum((g[:, 2] - g[:, 0]) * (g[:, 3] - g[:, 1]), 1e-6)
    iw = np.clip(np.minimum(g[:, 2], j + w) - np.maximum(g[:, 0], j), 0, None)
    ih = np.clip(np.minimum(g[:, 3], i + h) - np.maximum(g[:, 1], i), 0, None)
    frac = iw * ih / area
    cx, cy = j + w / 2, i + h / 2
    centre = [int(n + 1) for n in np.nonzero((cx >= g[:, 0]) & (cx < g[:, 2]) & (cy >= g[:, 1]) & (cy < g[:, 3]))[0]]
    objs = sorted(([int(n + 1), float(frac[n])] for n in np.nonzero(frac > 0)[0]), key=lambda o: (-o[1], o[0]))
    return objs, centre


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
        gt = np.asarray(gt_boxes_original(pool, r), dtype=np.float64).reshape(-1, 4)
        gt = gt[np.lexsort((gt[:, 0], gt[:, 1]))]                     # number objects top to bottom, then left to right
        content = M.Content(arr, gt)
        a8, scale = stretch(arr), max(SHOW, min(arr.shape[1], SHOW_MAX)) / arr.shape[1]
        draw_gt(a8, gt, scale).save(img_dir / f"{n:02d}_gt.jpg", quality=90)
        rec = {"name": r["file_name"], "source": r.get("source", ""), "size": [int(arr.shape[1]), int(arr.shape[0])],
               "labeled_boxes": int(len(gt)), "gt_img": f"findings/img/{a.pool}/{n:02d}_gt.jpg",
               "objects": [{"n": m + 1, "w": round(float(b[2] - b[0]), 1), "h": round(float(b[3] - b[1]), 1),
                            "picture_share": round(float((b[2] - b[0]) * (b[3] - b[1]) / (arr.shape[0] * arr.shape[1])), 5)}
                           for m, b in enumerate(gt)], "rows": {}}
        for rid in rids:
            ds = M.G["ds"][rid]
            ds[k]                                                      # replays this picture's crops into ds.last_crops
            small = [(ci, cj, h, w, group_of(content.label(ci, cj, h, w, 16))) for kind, ci, cj, h, w, s, fb in ds.last_crops if kind == "local"]
            finder = rid.split("_")[1]
            spots = M.G["finders"][finder].get(r["file_name"])[0] if finder in M.G["finders"] else []
            draw_picture(a8, gt, small, spots, scale).save(img_dir / f"{n:02d}_{rid}.jpg", quality=90)
            tiles = []
            for m, c in enumerate(small):
                draw_tile(a8, gt, c, m + 1).save(img_dir / f"{n:02d}_{rid}_c{m + 1}.jpg", quality=90)
                objs, centre = inside(gt, c)
                if c[4] < 3:                                           # the caption must agree with measure.py's group
                    assert objs and (c[4] != 0 or centre) and (c[4] != 1 or objs[0][1] >= 0.5) and (c[4] != 2 or objs[0][1] < 0.5), (r["file_name"], rid, m)
                else:
                    assert not objs, (r["file_name"], rid, m)
                objs = [[o, np.floor(f * 1e4) / 1e4] for o, f in objs]   # rounded down: 0.49999 must not read as half
                tiles.append({"group": c[4], "img": f"findings/img/{a.pool}/{n:02d}_{rid}_c{m + 1}.jpg",
                              "box_px": [int(c[3]), int(c[2])], "objects": objs, "centre_on": centre})
            rec["rows"][rid] = {"style": STYLE[finder], "groups": [c[4] for c in small],
                                "counts": [sum(c[4] == g for c in small) for g in range(4)], "spots": len(spots),
                                "img": f"findings/img/{a.pool}/{n:02d}_{rid}.jpg", "crops": tiles}
        pics.append(rec)
        print(f"  {n + 1}/{a.n} {r['file_name']} ({rec['source']}): " +
              "; ".join(f"{STYLE[rid.split('_')[1]]} {rec['rows'][rid]['counts']}" for rid in rids), flush=True)
    out = {"pool": a.pool, "rows": rids, "styles": {rid: STYLE[rid.split("_")[1]] for rid in rids}, "groups": GROUPS,
           "colors": ["#%02x%02x%02x" % c for c in COLORS], "box_color": "#%02x%02x%02x" % BOX,
           "replay": "CropPlacement/measure.py init + Content.label, seed 0 (repeat 1), epoch 0, the 8 small crops",
           "full_pool": full_table(a.pool, rids), "pictures": pics}
    (OUT / f"crop_examples_{a.pool}.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(f"wrote {OUT / f'crop_examples_{a.pool}.json'} and {len(pics) * (1 + len(rids) * 9)} pictures in {img_dir}")


if __name__ == "__main__":
    main()
