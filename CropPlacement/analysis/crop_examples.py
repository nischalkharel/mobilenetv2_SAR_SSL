"""Example pictures for the crop-content finding: the exact small SSL training crops of each crop style on real pool pictures,
drawn together with the dataset's own labeled boxes and with what each crop finder looks at. A few seconds per picture;
the SARMAE map needs one forward pass of SARMAE per picture (GPU, or --device cpu, slower).

    python CropPlacement/analysis/crop_examples.py --pool sardet --n 12
    python CropPlacement/analysis/crop_examples.py --pool atrnet --n 12
    python CropPlacement/analysis/crop_examples.py --pool fair_tiles --n 12      # uses the pool tiles that are on this machine

Nothing new is invented here: the crops come from CropPlacement/measure.py's own replay (its init(), the same
PlacedCropDataset with each row's config, seed 0 = repeat 1, epoch 0) and each crop's group from measure.py's Content.label,
so every crop drawn is one that the table on the page counted. Two groups: "on an object" (the crop's center is on a
labeled box, or at least half of some box is inside) and "little or no object" (everything else). The finder maps are
recomputed with make_spots.py's own map functions and spots.py's rule; every picture records whether the recomputed spots
equal the spot file that training used. Labeled boxes are read only to draw and sort.

Picture choice (fixed, seed 0): pool pictures with at least one labeled box. SARDet-100K: spread over its source datasets.
FAIR-CSAR: only tiles whose picture file is on this machine. Labeled objects are numbered top to bottom, left to right.
Writes
  tracker/web/findings/img/<pool>/<k>_gt.jpg            the picture with only its numbered labeled boxes (ground truth)
  tracker/web/findings/img/<pool>/<k>_map_<finder>.jpg  the finder's map, its top 2 % pixels, kept and dropped spots
  tracker/web/findings/img/<pool>/<k>_<row>.jpg         the picture, labeled boxes, finder spots and the 8 numbered small crops
  tracker/web/findings/img/<pool>/<k>_<row>_c<m>.jpg    small crop m as the network receives it (96 x 96, shown enlarged
                                                        to 192 px) with the part of each labeled box that falls inside it
  tracker/web/findings/crop_examples_<pool>.json        pictures, finder spot accounting, each crop's group and the share
                                                        of each labeled box inside it (the same overlap measure.py uses),
                                                        counts, and the full-pool table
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
import make_spots as MS  # noqa: E402  (the three finder maps, exactly as the spot files were made)
import spots as SP  # noqa: E402  (the spot rule constants)
from scipy import ndimage  # noqa: E402
from pictures import gt_boxes_original, load_original  # noqa: E402

OUT = REPO / "tracker" / "web" / "findings"
GROUPS = ["on an object", "little or no object"]
COLORS = [(0, 212, 255), (170, 176, 184)]                                      # same order as GROUPS
TOP = (255, 159, 28)                                                           # a finder map's top 2 % pixels
OVER = (255, 77, 109)                                                          # would be a spot, but beyond the limit of 5
FAINT = (255, 226, 102)                                                        # stands out, but weaker than 20 % of the strongest
FINDERS = ["brightness", "sarmae", "dinosar"]
BOX = (61, 213, 109)                                                           # labeled boxes: green, dashed
STYLE = {"dino": "Random (plain DINO)", "brightness": "Brightness rule", "sarmae": "SARMAE", "dinosar": "DINOSAR map"}
SHOW = 360                                                                     # smallest drawn width of the picture, px
SHOW_MAX = 640                                                                 # big scenes are drawn up to this width so zooming shows small objects
NET = 96                                                                       # small-crop size the network receives
TILE = 192                                                                     # the 96 px crop drawn enlarged 2x so box outlines stay readable
FONT = ImageFont.load_default(size=13)


def group_of(label):
    """measure.py's five labels -> the two groups on the page. 0 on an object: the crop's center is on a labeled box
    (label 0) or at least half of some box is inside (label 1). 1 little or no object: less than half of every box it
    touches (label 2), or no box (labels 3 bright-but-unlabeled and 4 plain background)."""
    return 0 if label <= 1 else 1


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
    order = sorted(range(len(crops)), key=lambda m: -crops[m][4])      # "little or no object" first, "on an object" on top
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


def explain_spots(m):
    """spots.find_spots, step for step, but keeping every top-2 % patch that passed the size test with what happened to
    it, so the page can show why a picture got the spots it got. main() asserts that the kept spots equal find_spots'."""
    sm = ndimage.gaussian_filter(m.astype(np.float32), SP.SMOOTH_SIGMA)
    H, W = sm.shape
    thr = np.quantile(sm, 1 - SP.TOP_Q)
    mask = sm >= thr
    if thr >= sm.max():
        mask[:] = False
    lab, n = ndimage.label(mask, structure=np.ones((3, 3), bool))
    why = {"candidates": int(n), "small": 0, "weak": 0, "inside_stronger": 0, "relatively_weak": 0, "beyond_max": 0}
    cand = []
    for c, sl in enumerate(ndimage.find_objects(lab), 1):
        if sl is None:
            continue
        y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
        comp = lab[sl] == c
        area, ext = int(comp.sum()), max(x1 - x0, y1 - y0)
        if ext < SP.MIN_EXTENT or area < SP.MIN_AREA:
            why["small"] += 1
            continue
        pad = max(SP.RING_MIN, ext // 2)
        X0, Y0, X1, Y1 = max(0, x0 - pad), max(0, y0 - pad), min(W, x1 + pad), min(H, y1 + pad)
        ring = np.ones((Y1 - Y0, X1 - X0), bool)
        ring[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0] = False
        rv = sm[Y0:Y1, X0:X1][ring]
        if rv.size < 8:
            why["weak"] += 1
            continue
        z = float((sm[sl][comp].mean() - rv.mean()) / (rv.std() + 1e-6 * (float(sm.max() - sm.min()) + 1e-12)))
        if z < SP.STANDOUT_K:
            why["weak"] += 1
            continue
        py, px = np.unravel_index(np.argmax(np.where(comp, sm[sl], -np.inf)), comp.shape)
        cand.append({"strength": float(np.sqrt(area) * z), "point": (int(px + x0), int(py + y0)), "box": (x0, y0, x1, y1)})
    cand.sort(key=lambda t: -t["strength"])
    kept = []
    for s in cand:
        if any(b["box"][0] <= s["point"][0] < b["box"][2] and b["box"][1] <= s["point"][1] < b["box"][3] for b in kept):
            s["status"] = "inside_stronger"
        elif kept and s["strength"] < SP.RELATIVE_MIN * kept[0]["strength"]:
            s["status"] = "relatively_weak"
        elif len(kept) >= SP.MAX_SPOTS:
            s["status"] = "beyond_max"
        else:
            s["status"] = "kept"
            kept.append(s)
        if s["status"] != "kept":
            why[s["status"]] += 1
    return sm, mask, cand, why


def draw_map(sm, mask, cand, gt, scale):
    """The finder's map (contrast stretched, gray), its top-2 % pixels in amber, the kept spots (white box, rank, circle on
    the spot point), patches dropped only for the limit of 5 (red, dashed) or for being under 20 % of the strongest
    (yellow, dashed), and the labeled boxes (green, dashed)."""
    H, W = sm.shape
    g = stretch(sm)
    rgb = np.stack([g] * 3, -1).astype(np.float32)
    rgb[mask] = 0.45 * rgb[mask] + 0.55 * np.array(TOP, np.float32)
    im = Image.fromarray(rgb.astype(np.uint8)).resize((round(W * scale), round(H * scale)), Image.BILINEAR)
    d = ImageDraw.Draw(im)
    for b in gt:
        dashed_rect(d, b[0] * scale, b[1] * scale, b[2] * scale, b[3] * scale, BOX, width=2)
    for s in cand:
        x0, y0, x1, y1 = (v * scale for v in s["box"])
        if s["status"] == "beyond_max":
            dashed_rect(d, x0, y0, x1, y1, OVER, width=2, dash=4)
        elif s["status"] == "relatively_weak":
            dashed_rect(d, x0, y0, x1, y1, FAINT, width=2, dash=4)
    rank = 0
    for s in cand:
        if s["status"] != "kept":
            continue
        rank += 1
        x0, y0, x1, y1 = (v * scale for v in s["box"])
        d.rectangle([x0, y0, x1, y1], outline=(255, 255, 255), width=2)
        x, y, r = s["point"][0] * scale, s["point"][1] * scale, 6
        d.ellipse([x - r, y - r, x + r, y + r], outline=(255, 255, 255), width=2)
        tag(d, x0, y0 - 18, str(rank), (255, 255, 255), im.size)
    return im


def full_table(pool_name, rids):
    S = json.loads((CP / "outputs" / "measure" / f"{pool_name}.json").read_text(encoding="utf-8"))["summary"]["all"]
    t, detail = {}, {}
    for rid in rids:
        sh = S["crops"][rid]["local"]["share"]
        t[rid] = [sh["object_centre"] + sh["object_whole"], sh["object_part"] + sh["bright_no_object"] + sh["background"]]
        detail[rid] = {k: sh[k] for k in ("object_centre", "object_whole", "object_part", "bright_no_object", "background")}
    spots = {}                                                       # how often each finder found a spot (no spot = random crops)
    for rid in rids:
        f = S.get("spots", {}).get(rid.split("_")[1])
        if f:
            by = f["pictures_by_spot_count"]
            spots[rid] = {"pictures_with_a_spot": 1 - by["0"] / S["pictures"], "spots_on_labeled_object": f["spots_on_labeled_object"]}
    return {"pictures": S["pictures"], "small_crops_per_row": S["crops"][rids[0]]["local"]["crops"], "shares": t,
            "shares_detail": detail, "spots": spots}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pool", required=True, choices=sorted(M.ROWS))
    ap.add_argument("--n", type=int, default=12)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--device", default="cuda", help="for the SARMAE map only (inference on 1-12 pictures)")
    a = ap.parse_args()
    rids = M.ROWS[a.pool]
    M.init(a.pool, rids, 0)
    pool, rows = M.G["pool"], M.G["rows"]
    img_dir = OUT / "img" / a.pool
    img_dir.mkdir(parents=True, exist_ok=True)
    maps = {"brightness": lambda g, r: MS.brightness_map(g), "dinosar": lambda g, r: MS.dinosar_map(g)}
    sarmae = MS.SarmaeMap(a.device)
    maps["sarmae"] = lambda g, r: sarmae(g, pool, r)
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
                           for m, b in enumerate(gt)], "finders": {}, "rows": {}}
        gray = load_original(pool, r)
        for finder in FINDERS:
            sm, mask, cand, why = explain_spots(maps[finder](gray, r))
            mine = np.array([c["point"] for c in cand if c["status"] == "kept"], np.int64).reshape(-1, 2)
            file_pts = M.G["finders"][finder].get_all(r["file_name"])["points"].astype(np.int64).reshape(-1, 2)
            draw_map(sm, mask, cand, gt, scale).save(img_dir / f"{n:02d}_map_{finder}.jpg", quality=90)
            rec["finders"][finder] = {"img": f"findings/img/{a.pool}/{n:02d}_map_{finder}.jpg", "kept": int(len(mine)), **why,
                                      "kept_on_labeled_object": int(sum(any(b[0] <= x < b[2] and b[1] <= y < b[3] for b in gt) for x, y in mine)),
                                      "matches_spot_file": bool(mine.shape == file_pts.shape and (mine == file_pts).all()),
                                      "spot_file_points": file_pts.tolist(), "recomputed_points": mine.tolist()}
        for rid in rids:
            ds = M.G["ds"][rid]
            ds[k]                                                      # replays this picture's crops into ds.last_crops
            small4 = [(ci, cj, h, w, content.label(ci, cj, h, w, 16)) for kind, ci, cj, h, w, s, fb in ds.last_crops if kind == "local"]
            small = [(ci, cj, h, w, group_of(l)) for ci, cj, h, w, l in small4]
            finder = rid.split("_")[1]
            spots = M.G["finders"][finder].get(r["file_name"])[0] if finder in M.G["finders"] else []
            draw_picture(a8, gt, small, spots, scale).save(img_dir / f"{n:02d}_{rid}.jpg", quality=90)
            tiles = []
            for m, c in enumerate(small):
                draw_tile(a8, gt, c, m + 1).save(img_dir / f"{n:02d}_{rid}_c{m + 1}.jpg", quality=90)
                objs, centre = inside(gt, c)
                l4 = small4[m][4]                                      # the caption must agree with measure.py's label
                if l4 < 3:
                    assert objs and (l4 != 0 or centre) and (l4 != 1 or (not centre and objs[0][1] >= 0.5)) and (l4 != 2 or (not centre and objs[0][1] < 0.5)), (r["file_name"], rid, m)
                else:
                    assert not objs, (r["file_name"], rid, m)
                objs = [[o, np.floor(f * 1e4) / 1e4] for o, f in objs]   # rounded down: 0.49999 must not read as half
                tiles.append({"group": c[4], "img": f"findings/img/{a.pool}/{n:02d}_{rid}_c{m + 1}.jpg",
                              "box_px": [int(c[3]), int(c[2])], "objects": objs, "centre_on": centre})
            rec["rows"][rid] = {"style": STYLE[finder], "groups": [c[4] for c in small],
                                "counts": [sum(c[4] == g for c in small) for g in range(len(GROUPS))], "spots": len(spots),
                                "img": f"findings/img/{a.pool}/{n:02d}_{rid}.jpg", "crops": tiles}
        pics.append(rec)
        print(f"  {n + 1}/{a.n} {r['file_name']} ({rec['source']}): " +
              "; ".join(f"{STYLE[rid.split('_')[1]]} {rec['rows'][rid]['counts']}" for rid in rids) + " | spots match file: " +
              ", ".join(f"{f} {rec['finders'][f]['matches_spot_file']}" for f in FINDERS), flush=True)
    out = {"pool": a.pool, "rows": rids, "styles": {rid: STYLE[rid.split("_")[1]] for rid in rids}, "groups": GROUPS,
           "colors": ["#%02x%02x%02x" % c for c in COLORS], "box_color": "#%02x%02x%02x" % BOX,
           "replay": "CropPlacement/measure.py init + Content.label, seed 0 (repeat 1), epoch 0, the 8 small crops",
           "finder_maps": "CropPlacement/make_spots.py maps + spots.py rule, recomputed here and compared with the spot files",
           "full_pool": full_table(a.pool, rids), "pictures": pics}
    (OUT / f"crop_examples_{a.pool}.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(f"wrote {OUT / f'crop_examples_{a.pool}.json'} and {len(pics) * (1 + len(FINDERS) + len(rids) * 9)} pictures in {img_dir}")
    print("finder spots recomputed here equal the spot file used in training: " +
          ", ".join(f"{f} {sum(p['finders'][f]['matches_spot_file'] for p in pics)}/{len(pics)}" for f in FINDERS))


if __name__ == "__main__":
    main()
